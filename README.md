# FloatChat AI - ARGO Ocean Data Assistant

FloatChat AI is an advanced conversational AI platform designed for seamless ARGO Ocean Data Discovery and Visualization. Built with Python, LangChain, Pandas, and robust CSV/JSON data handling, it leverages machine learning models to deliver accurate, efficient, and interactive user experiences. FloatChat AI empowers users to intuitively explore, analyze, and visualize complex oceanographic datasets, making data-driven insights more accessible and actionable. Its user-friendly interface ensures that both researchers and enthusiasts can interact with ARGO data effortlessly and efficiently.

---

## 🚀 How to Run This Project (Beginner's Guide)

### Prerequisites
Before you start, make sure you have:
- Python 3.8 or higher installed ([Download Python](https://www.python.org/downloads/))
- Git installed ([Download Git](https://git-scm.com/downloads))
- A Pinecone account ([Sign up free](https://www.pinecone.io/))
- A Google API key for Gemini ([Get API key](https://makersuite.google.com/app/apikey))

### Step 1: Clone the Repository
Open your terminal/command prompt and run:
```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
cd YOUR_REPO_NAME
```

### Step 2: Create a Virtual Environment
This keeps your project dependencies isolated:

**On Windows:**
```bash
python -m venv .venv
.venv\Scripts\activate
```

**On Mac/Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

You should see `(.venv)` at the beginning of your terminal line.

### Step 3: Install Dependencies
Install all required packages:
```bash
pip install -r requirements.txt
```

### Step 4: Set Up Environment Variables
1. Open the `.env` file in the project root
2. Replace the placeholder values with your actual API keys:
   ```
   PINECONE_API_KEY=your_actual_pinecone_api_key_here
   GOOGLE_API_KEY=your_actual_google_api_key_here
   ```
3. Save the file

### Step 5: Create and Populate the Vector Database
Before running the app, you need to index your data:
```bash
python store_index.py
```
This will process the PDF data and store it in Pinecone. Wait for it to complete.

### Step 6: Run the Application
Start the Flask server:
```bash
python app.py
```

### Step 7: Access the Application
Open your web browser and go to:
```
http://localhost:8080
```

You should see the FloatChat AI interface! Start asking questions about ARGO ocean data.

### 🛑 To Stop the Application
Press `Ctrl + C` in the terminal where the app is running.

### 🔄 To Run Again Later
1. Activate the virtual environment (Step 2)
2. Run the app (Step 6)

---

## 🛠️ Tech Stack and Brief Overview

- **Python**  
  The core programming language powering FloatChat AI, enabling robust data processing, AI logic, and integration.

- **LangChain**  
  Framework for building advanced conversational AI workflows, allowing the platform to manage complex interactions and context-aware responses.

- **Pandas**  
  Essential for efficient data manipulation, analysis, and transformation of large oceanographic datasets, especially in CSV and JSON formats.

- **CSV/JSON Data Handling**  
  Supports importing, parsing, and managing ocean data from various sources, ensuring flexibility and compatibility with multiple data formats.

- **Machine Learning Models**  
  Utilized for data analysis, pattern recognition, and generating intelligent insights from oceanographic datasets.

- **Data Visualization Libraries**  
  (e.g., Matplotlib, Plotly, Seaborn) for creating interactive and informative visual representations of ARGO ocean data.

- **APIs and Integration Tools**  
  For connecting to external ARGO datasets and enabling real-time data discovery and updates.

- **User Interface Technologies**  
  (e.g., Streamlit, Flask, or similar) to provide a user-friendly, interactive front end for seamless user engagement.

---

## 📝 Project Structure
```
FloatChat-AI/
├── app.py                 # Main Flask application
├── store_index.py         # Script to create vector database
├── requirements.txt       # Python dependencies
├── .env                   # Environment variables (API keys)
├── data/                  # ARGO ocean data files
├── src/                   # Source code modules
│   ├── helpers.py         # Helper functions
│   └── prompt.py          # System prompts
├── templates/             # HTML templates
│   └── chat.html          # Chat interface
└── static/                # CSS and static files
    └── style.css
```

---

## ❓ Troubleshooting

**Problem: "Module not found" error**
- Solution: Make sure your virtual environment is activated and run `pip install -r requirements.txt` again

**Problem: "API key invalid" error**
- Solution: Double-check your API keys in the `.env` file. Make sure there are no extra spaces.

**Problem: "Port already in use"**
- Solution: Either stop the other application using port 8080, or change the port in `app.py` (line with `app.run`)

**Problem: Can't access http://localhost:8080**
- Solution: Make sure the Flask app is running (you should see output in the terminal). Try `http://127.0.0.1:8080` instead.

---

## 🤝 Contributing
Feel free to fork this project and submit pull requests!

## 📄 License
See LICENSE file for details.

---

**Briefing:**  
FloatChat AI combines state-of-the-art conversational AI with powerful data analysis and visualization tools. By leveraging Python, LangChain, Pandas, and machine learning, the platform allows users to interact with, analyze, and visualize ARGO oceanographic data efficiently. Its modular architecture ensures adaptability and ease of integration with diverse data sources, making ocean data exploration accessible, accurate, and engaging for all users.