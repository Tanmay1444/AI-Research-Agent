# 🔎 AI Research Agent

An AI-powered research agent that searches the web, evaluates source quality, and generates structured research reports using Google Gemini.




## 🚀 Live Demo

[Open AI Research Agent](https://ai-research-agent-production-4d12.up.railway.app)


## 🚀 Features

- 🔍 Web search using DuckDuckGo
- 🤖 AI-powered report generation using Google Gemini
- 📚 Source quality evaluation
- 📝 Structured research reports
- 📊 Research history management
- 🔎 Search previous research
- 🗑️ Delete individual research reports
- 🧹 Clear all research history
- 📄 Export reports as Markdown
- 📝 Export reports as Text
- 📕 Export reports as PDF
- ⚠️ Gemini API quota and error handling
- 🎨 Streamlit-based user interface

## 🧠 Research Workflow

```text
User enters topic
        ↓
Web Search
        ↓
Collect Search Results
        ↓
Evaluate Source Quality
        ↓
Filter & Rank Sources
        ↓
Prepare Web Information
        ↓
Google Gemini
        ↓
Generate Structured Report
        ↓
Display Report
        ↓
Save Research History
        ↓
Export as MD / TXT / PDF

📋 Report Structure

Each research report contains:

Overview
Key Points
Important Facts
Advantages
Challenges
Conclusion
Sources
🛠️ Technologies Used
Python
Streamlit
Google Gemini API
DuckDuckGo Search
ReportLab
JSON
Regular Expressions
Git & GitHub
📁 Project Structure
AI-Research-Agent/
│
├── agents/
│   └── research_agent.py
│
├── backend/
│   └── main.py
│
├── tools/
│   └── search_tool.py
│
├── app.py
├── test_agent.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── research_history.json
├── research_report.md
└── research_report.pdf
⚙️ Installation
1. Clone the repository
git clone https://github.com/Tanmay1444/AI-Research-Agent.git
2. Open the project
cd AI-Research-Agent
3. Create virtual environment
python -m venv .venv
4. Activate virtual environment

Windows:

.venv\Scripts\activate
5. Install dependencies
pip install -r requirements.txt
🔑 Environment Variables

Create a .env file in the project root:

GEMINI_API_KEY=your_gemini_api_key

Do not upload your API key to GitHub.

▶️ Run the Application

Run the Streamlit application:

streamlit run app.py

The application will open in your browser.

🖥️ Application

The application allows users to:

Enter a research topic
Search the web
Generate an AI research report
View source information
Save research history
Search previous reports
Delete research
Export reports
⚠️ API Quota Handling

The application handles Gemini API quota errors gracefully.

If the Gemini API quota is exceeded:

Web search still works
The application displays a clear quota message
The user can retry after the quota resets
The application does not crash
📄 Export Options

Research reports can be exported in:

Markdown (.md)
Text (.txt)
PDF (.pdf)
🔐 Security

The Gemini API key is stored in the .env file and should never be committed to GitHub.

The .gitignore file is used to prevent sensitive files from being uploaded.

🎯 Future Improvements
Multi-agent research architecture
More advanced source credibility scoring
Research citation generation
PDF styling improvements
Research report summarization
RAG-based knowledge retrieval
Vector database integration
LangChain integration
LangGraph agent workflow
Automated research evaluation
👨‍💻 Author

Tanmay More

GitHub:
https://github.com/Tanmay1444

⭐ Project Goal

The goal of this project is to build a practical AI research assistant capable of searching online information, evaluating sources, and generating structured research reports automatically.