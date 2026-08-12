# 🔎 AI Research Agent

An AI-powered research application that searches the web, analyzes available sources, and generates structured research reports using Google Gemini.

## 🚀 Features

- 🔎 Web search using DuckDuckGo
- 🤖 AI-powered report generation using Gemini
- 📚 Source quality checking
- 📝 Structured research reports
- 🕒 Research history
- 🔍 Search previous research
- 🗑️ Delete individual research
- 🧹 Clear all research history
- 📄 Markdown export
- 📝 Text export
- 📕 PDF report generation
- ⚠️ Gemini API quota and error handling

## 🛠️ Technologies Used

- Python
- Streamlit
- Google Gemini API
- DuckDuckGo Search
- ReportLab
- python-dotenv
- JSON

## 📂 Project Structure

```text
AI_Research_Agent/
│
├── app.py
├── requirements.txt
├── README.md
├── research_history.json
├── research_report.md
├── research_report.pdf
├── test_agent.py
│
└── agents/
    ├── research_agent.py
    └── report_agent.py

    ⚙️ Installation

Clone or download the project and open the project folder.

Create and activate a virtual environment:

python -m venv .venv

Activate it on Windows:

.venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt
🔐 Environment Variables

Create a .env file in the project root:

GEMINI_API_KEY=your_api_key_here

Do not share your API key publicly.

▶️ Run the Application
streamlit run app.py

The Streamlit application will open in your browser.

🔄 Application Workflow
User enters research topic
        ↓
DuckDuckGo Web Search
        ↓
Source Quality Check
        ↓
Relevant Sources Selected
        ↓
Web Information Prepared
        ↓
Gemini AI
        ↓
Structured Research Report
        ↓
History + Export
        ↓
Markdown / Text / PDF
📊 Report Sections

The generated report contains:

Overview
Key Points
Important Facts
Advantages
Challenges
Conclusion
Sources
⚠️ API Quota Handling

If the Gemini API quota is exceeded, the application displays a clear message instead of crashing.

The application distinguishes between:

Web search success
Gemini API quota errors
Authentication errors
Other API errors
🎯 Future Improvements
Add multiple AI model support
Add report comparison
Add advanced source ranking
Add user authentication
Add database storage
Add deployment support
Add research charts and visualizations
👨‍💻 Author

Tanmay More