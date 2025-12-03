# NationGuard NLP – National Security Threat Detection System (Ongoing)

## Project Overview
NationGuard NLP is a web-based system designed to analyze text for potential national security-related threats. It uses a rule-based detection engine to identify keywords related to terrorism, violence, and intimidation, providing a threat score and level.

**DISCLAIMER:** This is a DEFENSIVE, DETECTION-ONLY tool intended for educational and research purposes. It is a prototype and should not be used as a sole source for critical security decisions.

## Tech Stack
- **Language:** Python 3.11
- **Framework:** Flask
- **Frontend:** HTML5, CSS3, Bootstrap 5 (Cyberpunk/Dark Theme)
- **NLP:** Custom rule-based keyword analysis (extensible to ML/Transformers)

## Project Structure
```
nationguard-nlp/
│
├── app/
│   ├── __init__.py         # Flask App Factory
│   ├── routes.py           # Main Routes
│   ├── threat_model.py     # Threat Detection Logic
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css   # Custom Dark Theme
│   │   └── js/
│   │       └── main.js     # UI Scripts
│   └── templates/
│       ├── base.html       # Base Layout
│       └── index.html      # Main Dashboard
│
├── run.py                  # Application Entry Point
├── requirements.txt        # Python Dependencies
├── README.md               # Documentation
└── .gitignore              # Git Ignore Rules
```

## Local Setup Instructions (Windows + D: Drive)

Follow these steps to set up the project on your local machine.

### 1. Prepare Workspace
Open your Anaconda Prompt or Terminal.

```bash
# Switch to D: drive
D:

# Create projects directory
mkdir Projects
cd Projects

# Clone or copy the nationguard-nlp folder here
# (Assuming you have placed the folder at D:\Projects\nationguard-nlp)
cd nationguard-nlp
```

### 2. Create Virtual Environment
It is recommended to use a fresh environment.

```bash
# Create conda environment
conda create -n nationguard_env python=3.11

# Activate environment
conda activate nationguard_env
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Download NLTK Data (Optional for future use)
```bash
python
>>> import nltk
>>> nltk.download('punkt')
>>> nltk.download('stopwords')
>>> exit()
```

### 5. Run the Application
```bash
python run.py
```

You should see output indicating the server is running (usually `Running on http://127.0.0.1:5000`).

### 6. Access the Dashboard
Open your web browser and navigate to:
[http://127.0.0.1:5000/](http://127.0.0.1:5000/)

## Creating a Standalone Executable (.exe)
If you want to run this as a standalone application without typing python commands every time:

1.  Open the project folder.
2.  Double-click `build_exe.bat`.
3.  Wait for the process to finish.
4.  Go to the `dist` folder.
5.  Run `NationGuardNLP.exe`.
    *   *Note: It will open a terminal window (the server) and you can then open your browser to localhost:5000.*

## Usage
1.  **Input Text:** Paste chat logs, emails, or suspicious text into the main text area.
2.  **Analyze:** Click the "ANALYZE THREAT" button.
3.  **Review Results:**
    - **Threat Score:** 0-100 score indicating risk level.
    - **Threat Level:** Low / Suspicious / High Threat.
    - **Explanation:** Brief summary of findings.
    - **Keywords:** Specific detected terms highlighted.

## Future Work
- **OCR Integration:** Extract text from images using Tesseract.
- **Advanced NLP:** Integrate BERT/Transformer models for context-aware classification.
- **Multilingual Support:** Detect and translate threats in other languages.
- **Database:** Log analysis results for auditing.
- **Auth:** Role-based access control for analysts.
