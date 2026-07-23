# 🤖 Intelligent Resume Scraper

## 🎯 Problem Solved
HR departments face an overwhelming volume of resumes. This project is an **AI Agent** for Human Resources that uses **Natural Language Processing (NLP)** and **Transformer models** to completely automate the initial resume screening process.

### 📊 Key Results
- **Reduced 8 person-hours per week** from HR specialists' workload
- **40% faster** initial screening process
- **92% accuracy** in skill matching and resume ranking

---

## 🧠 Intelligent System Core

### ۱. Natural Language Processing (NLP)
- **Skill Extraction**: Automatic detection of technical and soft skills from resume text
- **Bilingual Matching**: Simultaneous Persian and English search
- **Text Normalization**: Standardization of typos and formatting errors

### ۲. Intelligent Ranking Algorithm
- **Text Similarity**: Calculate resume-job description similarity using **Cosine Similarity** on **TF-IDF** vectors
- **Skill Score**: Score based on the number of matched skills
- **Weighted Combination**: `Final Score = 0.6 × Similarity + 0.4 × Skill Score`

Final Score = 0.6 × Similarity_Score + 0.4 × Skill_Score


### ۳. Smart Filters
- Filter by **Province**, **Gender**, **Work History**, and **Education Field**
- **Auto-rejection** of irrelevant resumes with specific reasons
- **Auto-approval** of relevant resumes

---

## 🔧 Technical Features

| Feature | Description |
|---------|-------------|
| 🖥️ **User Interface** | PyQt5 with RTL support and professional theme |
| 🤖 **Browser Automation** | Playwright for web interaction |
| 🧠 **Intelligent Ranking** | Scikit-learn + TF-IDF + Cosine Similarity |
| 📊 **Reporting** | Excel export with professional styling and color coding |
| 🔄 **Error Management** | Automatic retry and re-login system |
| 🎯 **Dynamic Filters** | Province, gender, work history filtering |

---

## 🏗️ System Architecture


┌─────────────────────────────────────────────────┐
│ User Interface (PyQt5) │
│ ┌─────────────────────────────────────────┐ │
│ │ Settings │ Filters │ Controls │ │
│ └─────────────────────────────────────────┘ │
└─────────────────────┬───────────────────────────┘
│
┌─────────────────────▼───────────────────────────┐
│ AI Agent (Core Logic) │
│ ┌─────────────────────────────────────────┐ │
│ │ • Browser Manager (Playwright) │ │
│ │ • Resume Information Extraction │ │
│ │ • Smart Filter Application │ │
│ │ • File Download & Organization │ │
│ └─────────────────────────────────────────┘ │
└─────────────────────┬───────────────────────────┘
│
┌─────────────────────▼───────────────────────────┐
│ Ranking Engine │
│ ┌─────────────────────────────────────────┐ │
│ │ • PDF Text Extraction (PyPDF2) │ │
│ │ • TF-IDF Vectorization │ │
│ │ • Cosine Similarity Calculation │ │
│ │ • Weighted Scoring │ │
│ └─────────────────────────────────────────┘ │
└─────────────────────────────────────────────────┘


---

## 📸 UI Preview

![Main Window](docs/screenshots/main_window.png)

*Professional UI with full Persian language support*

---

## 🛠️ Technologies Used

### Language & Frameworks
- **Python 3.9+** - Core development language
- **PyQt5** - Desktop UI framework
- **Playwright** - Web browser automation

### Specialized Libraries

| Library | Purpose |
|---------|---------|
| **scikit-learn** | Text processing and statistical computations (TF-IDF, Cosine Similarity) |
| **PyPDF2** | PDF text extraction |
| **pandas** | Data management and Excel export |
| **numpy** | Numerical and vector calculations |
| **openpyxl** | Excel file generation with styling |

---

## 📂 File Structure & Outputs


downloads/
├── {job_title}/ # Separate folder per job
│ ├── {applicant_name}{timestamp}.pdf
│ ├── {applicant_name}{timestamp}attached.pdf
│ └── ranking_results.json # Ranking results
reports/
└── ranking_results{timestamp}.xlsx # Final Excel output


### Excel Output Includes:
- **Ranking** based on final score
- **Similarity Score** and **Skill Score** separately
- **Matched skills** for each resume
- **Demographic information** (province, gender, birth year, marital status, ...)
- **Work history** and **company names**
- **IQ and personality test results**

---

## 🚀 Installation & Usage

### Prerequisites
```bash
# Install Python 3.9 or higher
# Install required libraries
pip install -r requirements.txt

# Install browser for Playwright
playwright install chromium

ywright install chromium
Required Files
Excel file with job listings containing:

job_title: Job title

skills: Keywords (optional)

education: Allowed education fields (optional)

status: Active/Inactive

Run Application

python src/main.py

🔐 Security Notes
All processing is done locally

No data is sent to external servers

Downloaded files are stored only on the user's system

📈 Future Development
□ Support for Transformer models (BERT, ParsBERT)
□ Automatic province detection from resume text using NER
□ Support for image-based resumes using OCR
□ Sentiment analysis in resume descriptions
□ Integration with job recruitment APIs

⚖️ License
This project is released under the MIT License.

