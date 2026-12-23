<div align="center">

# 🧠 CV Classification & Resume Intelligence

### AI-Powered Resume Analysis | Skill Extraction | AI-Generated Text Detection

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white" />
  <img src="https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white" />
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" />
  <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white" />
</p>

<p>
  <img src="https://img.shields.io/badge/Domain-Artificial%20Intelligence-blueviolet?style=flat-square" />
  <img src="https://img.shields.io/badge/Category-Machine%20Learning-00C853?style=flat-square" />
  <img src="https://img.shields.io/badge/Technique-NLP-0078D4?style=flat-square" />
  <img src="https://img.shields.io/badge/Status-Completed-success?style=flat-square" />
</p>

**Transforming unstructured resumes into meaningful, structured insights through Machine Learning and Natural Language Processing.**

[Overview](#-overview) •
[Features](#-features) •
[Architecture](#-system-architecture) •
[Installation](#-installation) •
[Roadmap](#-future-enhancements)

</div>

---

## 📌 Overview

CV Classification & Resume Intelligence is a machine learning-based web application designed to automate resume analysis, extract technical skills and identify potentially AI-generated content.

The application combines Natural Language Processing (NLP), document processing and supervised machine learning to analyze resumes submitted in PDF and DOCX formats.

The project explores how artificial intelligence can simplify resume processing and assist users in understanding the content of professional documents.

---

## 🎯 Problem Statement

Manually reviewing resumes can be time-consuming, especially when documents contain different layouts, technical terminology and writing styles.

The increasing use of generative AI in resume creation also presents new challenges for document analysis.

This project addresses these challenges through:

- Automated extraction of resume content.
- Identification of technical skills.
- Machine learning-based text classification.
- Structured presentation of extracted information.
- Analysis of potentially AI-generated content.

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 📄 Resume Upload | Supports PDF and DOCX documents |
| 🔍 Skill Extraction | Identifies technical skills mentioned in resumes |
| 🤖 AI Text Detection | Classifies text as potentially AI-generated or human-written |
| 🧠 NLP Processing | Processes textual information for machine learning |
| 📊 Feature Engineering | Converts textual data into numerical features using TF-IDF |
| 🌐 Web Interface | Provides a Flask-based interface for resume analysis |
| ⚡ Model Inference | Uses a trained model to generate predictions |

---

## 🏗 System Architecture

```mermaid
flowchart TD
    A[User Uploads Resume] --> B{Document Format}

    B -->|PDF| C[PyMuPDF]
    B -->|DOCX| D[Python DOCX]

    C --> E[Text Extraction]
    D --> E

    E --> F[Text Preprocessing]

    F --> G[Skill Extraction]
    F --> H[TF-IDF Vectorization]

    H --> I[Machine Learning Classifier]

    I --> J[AI Text Prediction]
    G --> K[Extracted Technical Skills]

    J --> L[Analysis Results]
    K --> L

    L --> M[Flask Web Interface]

    style A fill:#6366f1,color:#fff,stroke:#4338ca
    style F fill:#0ea5e9,color:#fff,stroke:#0284c7
    style I fill:#8b5cf6,color:#fff,stroke:#6d28d9
    style L fill:#10b981,color:#fff,stroke:#047857
    style M fill:#059669,color:#fff,stroke:#065f46
```

---

## 🛠 Technology Stack

<div align="center">

| Technology | Purpose |
|:---:|:---|
| 🐍 **Python** | Core programming language |
| 🌐 **Flask** | Backend development and web application |
| 🤖 **Scikit-learn** | Machine learning and text classification |
| 🐼 **Pandas** | Dataset handling and preprocessing |
| 🔢 **NumPy** | Numerical operations |
| 📄 **PyMuPDF** | PDF text extraction |
| 📝 **python-docx** | Word document processing |
| 💾 **Joblib** | Model serialization and loading |
| 🎨 **HTML & CSS** | Frontend interface |

</div>

---

## 🧠 Machine Learning Approach

### 1. Data Collection

A labeled dataset containing human-written and AI-generated text is used to train the classification model.

### 2. Text Preprocessing

Raw textual data is prepared for feature extraction by handling unnecessary content and normalizing text where required.

### 3. Feature Extraction

The project uses **TF-IDF (Term Frequency-Inverse Document Frequency)** to convert textual information into numerical feature vectors.

TF-IDF evaluates the importance of a word within a document relative to a collection of documents.

$$
TFIDF(t,d) = TF(t,d) \times IDF(t)
$$

Where:

- **TF** — Term Frequency
- **IDF** — Inverse Document Frequency
- **t** — Individual term
- **d** — Document

### 4. Model Training

A supervised machine learning classifier learns patterns from labeled text using the extracted numerical features.

### 5. Prediction

The trained model processes new resume content and predicts its likely text category.

```mermaid
flowchart LR
    A[Training Dataset] --> B[Preprocessing]
    B --> C[TF-IDF]
    C --> D[Model Training]
    D --> E[Saved Model]

    style A fill:#2563eb,color:#fff
    style C fill:#9333ea,color:#fff
    style E fill:#16a34a,color:#fff
```

---

## 🚀 Installation

### Prerequisites

- Python 3
- pip
- Git
- VS Code or any preferred code editor

### Step 1 — Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
```

```bash
cd YOUR_REPOSITORY
```

### Step 2 — Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 3 — Activate the Virtual Environment

**Windows PowerShell**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Linux / macOS**

```bash
source .venv/bin/activate
```

### Step 4 — Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5 — Train the Model

Ensure the required training dataset is available at the path configured in the training script.

```bash
python train_model.py
```

### Step 6 — Run the Application

```bash
python app.py
```

Open the local address displayed in your terminal.

The default Flask address is:

```text
http://127.0.0.1:5000
```

---

## 📈 Example Analysis

The following example illustrates the intended output format.

| Parameter | Example Result |
|-----------|----------------|
| Document | Resume.pdf |
| File Format | PDF |
| Skills Identified | Python, Java, SQL, HTML, CSS |
| Total Skills | 5 |
| Text Classification | Potentially Human-Written |

> The above values are illustrative examples and do not represent benchmark results.

---

## 💡 Applications

- Resume screening assistance
- Technical skill identification
- Recruitment support systems
- Academic research in NLP
- Resume content analysis
- Machine learning experimentation
- Document classification

---

## ⚠️ Limitations

- AI-generated text detection is probabilistic and may produce incorrect predictions.
- Model performance depends on the quality and diversity of the training dataset.
- Complex resume layouts may affect text extraction.
- Scanned documents may require additional OCR processing.
- Skill extraction may miss uncommon terminology and contextual variations.

AI-generated text predictions should be treated as experimental indicators and should never be used as the sole basis for recruitment decisions.

---

## 🔮 Future Enhancements

- [ ] Resume and Job Description Matching
- [ ] ATS Compatibility Scoring
- [ ] Intelligent Skill Gap Analysis
- [ ] Personalized Career Recommendations
- [ ] BERT-Based Text Classification
- [ ] OCR Support for Scanned Resumes
- [ ] Multilingual Resume Processing
- [ ] Interactive Analytics Dashboard
- [ ] Resume Improvement Suggestions
- [ ] Cloud Deployment
- [ ] REST API Integration

---

## 📚 Concepts Implemented

- Artificial Intelligence
- Supervised Machine Learning
- Natural Language Processing
- Text Classification
- Feature Engineering
- TF-IDF Vectorization
- Data Preprocessing
- Document Parsing
- Model Serialization
- Full-Stack Web Development

---

## 👨‍💻 Developer

<div align="center">

### Parth Hirani

**Computer Engineering Student | AI & ML Enthusiast**

Marwadi University, Rajkot, Gujarat, India

<a href="https://www.linkedin.com/in/parth-hirani-707b3b280/">
  <img src="https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white" />
</a>
<a href="https://github.com/parthhirani060307">
  <img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white" />
</a>

</div>

---

## 🤝 Contributions

Contributions, suggestions and improvements are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Push your branch.
5. Open a pull request.

---

<div align="center">

### ⭐ Found this project interesting?

Consider giving this repository a star!

**Built with Python, Machine Learning and curiosity.**

</div>
