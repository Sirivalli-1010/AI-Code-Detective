# AI Code Detective

AI Code Detective is an AI-powered programming assistant that helps students and developers understand, debug, and improve their source code.

## Features

- Line-by-line code explanation
- AI-assisted error detection
- Corrected code suggestions
- Time and space complexity estimation
- Heuristic code quality scoring
- Code optimization suggestions
- Support for Python, Java, C, C++, and JavaScript
- Built-in programming templates
- Original and corrected code comparison
- Analysis history using SQLite
- PDF analysis reports

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | Streamlit |
| Backend | Python |
| AI Integration | Google Gemini API |
| Database | SQLite |
| Code Editor | Streamlit Ace |
| PDF Reports | ReportLab |
| Testing | Pytest |

## Project Setup

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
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

### 5. Configure Gemini API

Create a `.env` file in the project root.

Add:

```env
GEMINI_API_KEY=your_actual_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

Never upload your actual API key to GitHub.

### 6. Run the application

```bash
python -m streamlit run app.py
```

Open the local URL displayed in your terminal.

## Run Tests

```bash
python -m pytest tests -v
```

## Project Structure

```text
AI-Code-Detective/
│
├── app.py
├── config.py
├── requirements.txt
├── README.md
├── .env
├── .env.example
│
├── modules/
│   ├── ai_engine.py
│   └── static_validator.py
│
├── components/
│   ├── sidebar.py
│   ├── editor.py
│   ├── results.py
│   ├── comparison.py
│   └── dashboard.py
│
├── database/
│   └── db_manager.py
│
├── utils/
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

## Limitations

- AI-generated explanations and corrected code should be reviewed before use.
- Complexity analysis is an estimate and depends on the algorithm and input assumptions.
- The quality score is based on heuristic checks, not an industry-standard code-quality measurement.
- The application does not execute arbitrary user-submitted programs.

## Future Enhancements

- User authentication
- More programming languages
- GitHub repository analysis
- Advanced static code analysis
- Collaborative code review
- Cloud deployment

## Project Goal

To make programming easier to understand by combining AI-powered explanations, debugging assistance, and code improvement suggestions in one accessible platform.
