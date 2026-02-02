from flask import Flask, render_template, request
from src.helpers import download_embeddings
from langchain_pinecone import PineconeVectorStore
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
from src.prompt import system_prompt
import os

app = Flask(__name__)

# Load environment variables
load_dotenv()
PINECONE_API_KEY = os.environ.get("PINECONE_API_KEY")
GOOGLE_API_KEY = os.environ.get("GOOGLE_API_KEY")

# Set envs for SDKs
os.environ["PINECONE_API_KEY"] = PINECONE_API_KEY
os.environ["GOOGLE_API_KEY"] = GOOGLE_API_KEY

# Embeddings (HuggingFace)
embeddings = download_embeddings()

# Must match the index name you used in store_index.py
index_name = "floatchat-research"

docsearch = PineconeVectorStore.from_existing_index(
    index_name=index_name,
    embedding=embeddings
)

# Retriever
retriever = docsearch.as_retriever(search_type="similarity", search_kwargs={"k": 3})

# LLM (Gemini)
chatModel = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash", 
    temperature=0,
)

# Prompt
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", system_prompt + "\n\nContext: {context}"),
        ("human", "{input}"),
    ]
)

# RAG Chain - simplified approach
def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

rag_chain = (
    {"context": retriever | format_docs, "input": RunnablePassthrough()}
    | prompt
    | chatModel
    | StrOutputParser()
)


@app.route("/")
def index():
    return render_template("chat.html")


@app.route("/get", methods=["POST"])
def chat():
    msg = request.form.get("msg") or request.json.get("msg")
    print("User:", msg)

    response = rag_chain.invoke(msg)
    print("Response:", response)

    return str(response)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)
