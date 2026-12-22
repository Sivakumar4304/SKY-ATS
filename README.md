
<h1 align="center">SKY-ATS 🚀</h1>

<h3 align="center">AI-Powered Resume Intelligence Platform</h3>

<p align="center">
  Intelligent resume analysis and personalized optimization using Generative AI.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white"/>
  <img src="https://img.shields.io/badge/Gemini_2.5_Flash-4285F4?style=for-the-badge&logo=googlegemini&logoColor=white"/>
  <img src="https://img.shields.io/badge/Generative_AI-8B5CF6?style=for-the-badge"/>
</p>

<p align="center">
  <a href="https://sky-ats.onrender.com">
    <img src="https://img.shields.io/badge/Live_Demo-000000?style=for-the-badge&logo=render&logoColor=white"/>
  </a>
</p>

---

## 📌 Project Overview

SKY-ATS is an AI-powered resume intelligence platform that evaluates how well a candidate's resume aligns with a specific job description.

It uses Google Gemini 2.5 Flash and a three-stage LLM processing pipeline to analyze resumes, identify skill gaps, estimate ATS compatibility and provide personalized improvement suggestions.

---

## ✨ Key Features

- PDF resume upload and text extraction.
- AI-powered resume parsing.
- Intelligent job description analysis.
- Three-stage LLM processing pipeline.
- Estimated ATS compatibility score.
- Executive summary of candidate suitability.
- Strengths and skill gap identification.
- Personalized resume optimization suggestions.
- Structured JSON response generation.
- Error handling and fallback mechanisms.
- Modern cyber-tech user interface.

---

## 🛠️ Technology Stack

| Layer | Technologies |
|---|---|
| Programming Language | Python |
| Backend | Flask |
| Frontend | HTML5, CSS3, JavaScript |
| Generative AI | Gemini 2.5 Flash |
| AI Integration | Google GenAI SDK |
| PDF Processing | PyPDF2 |
| AI Techniques | Prompt Engineering, NLP |
| API Communication | REST API, JSON |
| Environment Management | Python-dotenv |
| Cross-Origin Support | Flask-CORS |
| Production Server | Gunicorn |
| Deployment | Render |

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[User Interface] --> B[Flask Backend]
    B --> C[PDF Resume]
    B --> D[Job Description]
    C --> E[PyPDF2 Text Extraction]
    E --> F[LLM Stage 1: Resume Parsing]
    D --> G[LLM Stage 2: JD Parsing]
    F --> H[LLM Stage 3: ATS Analysis]
    G --> H
    H --> I[JSON Extraction and Parsing]
    I --> J[Analysis Results]
    J --> A
```

---

## 🤖 Generative AI Processing Pipeline

### Stage 1 — Resume Parsing

Gemini extracts and organizes:

- Core skills
- Professional experience
- Education
- Technical tools

### Stage 2 — Job Description Parsing

Gemini identifies:

- Essential technical skills
- Soft skills
- Primary responsibilities
- Minimum qualifications

### Stage 3 — ATS Analysis

Gemini compares the processed resume and job description to generate:

- Compatibility score
- Executive summary
- Candidate strengths
- Skill gaps
- Improvement recommendations

The final AI response is parsed into a JSON object and returned to the frontend.

---

## 🔄 Application Workflow

1. Upload a resume in PDF format.
2. Enter the target job description.
3. Extract resume text using PyPDF2.
4. Remove the uploaded PDF after text extraction.
5. Process resume content using Gemini.
6. Analyze job requirements using Gemini.
7. Generate ATS compatibility analysis.
8. Parse the structured JSON response.
9. Display the results to the user.

---

## 📊 Sample API Response

```json
{
  "score": 85,
  "summary": "The candidate demonstrates strong alignment with the role.",
  "pros": [
    "Relevant Java and Spring Boot skills",
    "REST API development experience"
  ],
  "cons": [
    "Limited cloud deployment experience"
  ],
  "improvements": [
    "Highlight relevant full-stack projects",
    "Strengthen cloud fundamentals"
  ]
}
```

This is an illustrative response. The score is an AI-generated estimate, not an official employer ATS score.

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Renders the application interface |
| POST | /analyze | Analyzes resume and job description |

The analysis endpoint accepts multipart/form-data with:

- `resume` — Resume PDF file.
- `job_description` — Target job description.

---

## 📁 Project Structure

```text
SKY-ATS/
├── templates/
│   └── index.html
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

An uploads directory is created at runtime for temporary PDF processing.

---

## ⚙️ Getting Started

### Prerequisites

- Python
- pip
- Git
- Gemini API key

### 1. Clone the Repository

```bash
git clone https://github.com/Sivakumar4304/SKY-ATS.git
cd SKY-ATS
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate on Windows:

```bash
venv\Scripts\activate
```

Activate on Linux or macOS:

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a .env file:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Never commit actual API keys to GitHub.

### 5. Run the Application

```bash
python main.py
```

Open:

http://localhost:8080

---

## 🔐 Data Handling

- API credentials are loaded through environment variables.
- Uploaded PDFs are removed after text extraction during normal processing.
- Resume text and job descriptions are sent to Google's Gemini API.
- Basic input validation and exception handling are implemented.

Avoid uploading confidential or sensitive personal information without understanding the external AI service's data handling policies.

---

## 🌐 Live Demo

[Visit SKY-ATS](https://sky-ats.onrender.com)

Deployment platform: Render.

Production server: Gunicorn.

---

## ⚠️ Current Limitations

- Requires an active Gemini API connection.
- Subject to API availability and usage limits.
- OCR for scanned PDFs is not currently implemented.
- AI-generated scores and recommendations may vary.
- Analysis does not guarantee recruitment or interview selection.

---

## 🚀 Future Enhancements

- OCR support for scanned resumes.
- Resume analysis history.
- Advanced skill gap visualization.
- Multiple resume comparison.
- Strict JSON schema validation.
- Prompt injection protection.
- Secure file upload validation.
- API request rate limiting.
- Improved scoring consistency.

---

## 👨‍💻 Developer

**Boda Prasanna Venkata Siva Kumar**

Java Full-Stack Development | Generative AI | Intelligent Software Applications

[![GitHub](https://img.shields.io/badge/GitHub-Sivakumar4304-181717?style=for-the-badge&logo=github)](https://github.com/Sivakumar4304)

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Siva_Kumar_Boda-0077B5?style=for-the-badge&logo=linkedin)](https://www.linkedin.com/in/siva-kumar-boda-463b50324/)

---

<p align="center">
  <b>SKY-ATS — Empowering Careers Through Artificial Intelligence</b>
</p>
