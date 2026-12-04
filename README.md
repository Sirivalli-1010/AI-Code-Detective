# 🔍 AI Code Detective

### AI-Powered Code Analysis, Debugging & Optimization Assistant

AI Code Detective is an intelligent programming assistant designed to help students and developers understand, debug, and improve their source code. It uses Google Gemini AI to provide code explanations, identify potential errors, suggest corrections, estimate algorithm complexity, and recommend code improvements.

🌐 **Live Demo:** https://ai-code-detective.streamlit.app/

---

## 🚀 Key Features

| Feature | Description |
|---|---|
| 📝 Line-by-Line Explanation | Understand what each line of code does. |
| 🐛 Error Detection | Identify syntax errors and potential programming mistakes. |
| 🔧 Code Correction | Generate corrected code with explanations. |
| ⏱️ Complexity Analysis | Estimate time and space complexity. |
| ⚡ Code Optimization | Receive suggestions to improve code quality. |
| 📊 Code Quality Score | Evaluate code using heuristic quality checks. |
| 💻 Multi-Language Support | Analyze Python, Java, C, C++, and JavaScript. |
| 📚 Code Templates | Start with ready-to-use programming examples. |
| 📂 Analysis History | Save and revisit previous analyses. |
| 🔄 Code Comparison | Compare original and corrected code. |
| 📄 PDF Reports | Download analysis results as PDF documents. |

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Streamlit | Interactive web interface |
| Google Gemini API | AI-powered code analysis |
| SQLite | Analysis history storage |
| Streamlit Ace | Interactive code editor |
| ReportLab | PDF report generation |
| Pytest | Automated testing |

---

## 🏗️ System Architecture

```text
             USER
               |
               v
       STREAMLIT INTERFACE
               |
               v
         CODE EDITOR
               |
               v
        INPUT VALIDATION
               |
               v
        AI ANALYSIS ENGINE
          (Gemini API)
               |
       +-------+-------+
       |       |       |
       v       v       v
   EXPLANATION ERRORS COMPLEXITY
       |       |       |
       +-------+-------+
               |
               v
       CORRECTED CODE
               |
               v
       QUALITY ANALYSIS
               |
        +------+------+
        |             |
        v             v
     SQLITE        PDF REPORT
     HISTORY       GENERATION
```

---

## 📁 Project Structure

```text
AI-Code-Detective/
│
├── app.py
├── config.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
│
├── modules/
│   ├── __init__.py
│   ├── ai_engine.py
│   └── static_validator.py
│
├── components/
│   ├── __init__.py
│   ├── sidebar.py
│   ├── editor.py
│   ├── results.py
│   ├── comparison.py
│   └── dashboard.py
│
├── database/
│   ├── __init__.py
│   └── db_manager.py
│
├── utils/
│   ├── __init__.py
│   ├── code_templates.py
│   ├── quality_scorer.py
│   └── pdf_report.py
│
├── assets/
│   └── style.css
│
└── tests/
    ├── test_ai_engine.py
    ├── test_static_validator.py
    ├── test_quality_scorer.py
    ├── test_database.py
    └── test_code_templates.py
```

---

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Sirivalli-1010/AI-Code-Detective
cd AI-Code-Detective
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure the Gemini API

Create a `.env` file in the root directory.

```env
GEMINI_API_KEY=your_actual_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

Get your API key from:

https://aistudio.google.com/apikey

**Security:** Never upload your `.env` file or expose your API key publicly.

### 6. Run the application

```bash
python -m streamlit run app.py
```

Open the local URL displayed in your terminal.

---

## 🧪 Running Tests

Run the automated test suite:

```bash
python -m pytest tests -v
```

Run tests with a concise summary:

```bash
python -m pytest tests -q
```

---

## 🌐 Deployment

The application is designed for deployment using Streamlit Community Cloud.

1. Push the project to GitHub.
2. Open https://share.streamlit.io/
3. Connect your GitHub repository.
4. Select `app.py` as the main application file.
5. Add `GEMINI_API_KEY` and `GEMINI_MODEL` under Streamlit app secrets.
6. Deploy the application.

Live application:

https://ai-code-detective.streamlit.app/

---

## 🔐 Security Considerations

- API credentials are stored in environment variables or deployment secrets.
- `.env` files must be excluded from Git.
- User-submitted programs are not executed by the application.
- Compiler-based syntax checks are not a secure sandbox.
- AI-generated corrections should be reviewed before use.

---

## ⚠️ Limitations

- AI-generated explanations and corrections may occasionally be inaccurate.
- Complexity analysis is an estimate based on the supplied code and assumptions.
- Code quality scoring uses heuristic checks and is not an industry-standard metric.
- Local compiler validation depends on the required compiler being installed.
- JavaScript does not currently have a dedicated local syntax validator in this implementation.

---

## 🔮 Future Enhancements

- User authentication and personalized dashboards.
- GitHub repository integration.
- Advanced static code analysis.
- Support for additional programming languages.
- Interactive debugging assistance.
- Collaborative code review.
- Cloud-based analysis history.

---

## 🎯 Project Objective

The objective of AI Code Detective is to make programming easier to understand by combining artificial intelligence, debugging assistance, and code optimization in one accessible platform.

It aims to help learners move beyond simply writing code toward understanding how their programs work and how they can improve them.

---

## 📸 Application Preview

### Dashboard
![Dashboard](screenshots/dashboard.png)

### Code Analyzer
![Code Analyzer](screenshots/code-analyzer.png)

### Analysis Results
![Analysis Results](screenshots/analysis-results.png)


## 👩‍💻 Author

Developed as an AI-powered programming assistance project.

**AI Code Detective — Understand. Debug. Optimize.**
