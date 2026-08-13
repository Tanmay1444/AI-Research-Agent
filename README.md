# 🤖 AI Research Agent

An AI-powered research assistant that searches the web, evaluates sources, analyzes information using Google Gemini, and generates structured research reports.

## 🚀 Live Demo

[Open AI Research Agent](https://ai-research-agent-production-4d12.up.railway.app/)

## 🚀 Features

* 🔍 Web search using DuckDuckGo
* 🤖 AI-powered report generation using Google Gemini
* 📚 Source quality evaluation
* 📝 Structured research reports
* 📊 Research history management
* 🔎 Search previous research
* 🗑️ Delete individual research reports
* 🧹 Clear all research history
* 📄 Export reports as Markdown
* 📝 Export reports as Text
* 📕 Export reports as PDF
* ⚠️ Gemini API quota and error handling
* 🎨 Streamlit-based user interface

## 🧠 Research Workflow

```text
User Query
    ↓
Web Search
    ↓
Source Collection
    ↓
Source Quality Evaluation
    ↓
AI Analysis using Gemini
    ↓
Structured Report Generation
    ↓
Save Research History
    ↓
Search / Export / Manage Reports
```

The agent takes a user's research query, collects relevant web information, evaluates the quality of available sources, and uses Google Gemini to analyze the information and generate a structured research report.

## 🛠️ Tech Stack

| Technology    | Purpose                                   |
| ------------- | ----------------------------------------- |
| Python        | Core programming language                 |
| Streamlit     | Web application interface                 |
| Google Gemini | AI-powered analysis and report generation |
| DuckDuckGo    | Web search                                |
| SQLite        | Research history storage                  |
| ReportLab     | PDF report generation                     |
| Railway       | Cloud deployment                          |
| Git & GitHub  | Version control and source management     |

## 📂 Project Structure

```text
AI-Research-Agent/
│
├── agents/
│   ├── research_agent.py
│   └── report_agent.py
│
├── database/
│   └── ...
│
├── app.py
├── test_agent.py
├── requirements.txt
├── README.md
└── .gitignore
```

> Project structure may vary depending on the latest implementation.

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/Tanmay1444/AI-Research-Agent.git
cd AI-Research-Agent
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file and add your Gemini API key:

```text
GEMINI_API_KEY=your_api_key_here
```

Never commit your API key or `.env` file to GitHub.

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 📊 Research Management

The application allows users to:

* Save completed research reports
* View previous research
* Search research history
* Delete individual reports
* Clear research history
* Export reports in multiple formats

## 📤 Report Export

Generated research reports can be exported as:

* Markdown
* Text
* PDF

This makes the research output easy to save, share, and use for further analysis.

## 🛡️ Error Handling

The application includes handling for:

* Gemini API quota limitations
* API errors
* Search failures
* Invalid or incomplete responses
* Other runtime errors

## ☁️ Deployment

The application is deployed using **Railway** and is publicly accessible through the Live Demo link above.

## 🔮 Future Improvements

* Multi-agent research workflow
* Better source ranking and citation handling
* Advanced research planning
* RAG-based knowledge retrieval
* LangGraph-based agent orchestration
* Research result summarization
* User authentication
* Advanced analytics dashboard
* Additional LLM provider support

## 👨‍💻 Author

**Tanmay More**

GitHub: [Tanmay1444](https://github.com/Tanmay1444)

---

⭐ If you find this project useful, consider giving the repository a star!
