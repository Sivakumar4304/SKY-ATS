
<h1 align="center">SKY-ATS 🚀</h1>

<h3 align="center">AI-Powered Resume Intelligence Platform</h3>

<p align="center">
  Intelligent resume analysis, job compatibility scoring and personalized optimization using Generative AI.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white"/>
  <img src="https://img.shields.io/badge/Gemini_2.5_Flash-4285F4?style=for-the-badge&logo=googlegemini&logoColor=white"/>
  <img src="https://img.shields.io/badge/Generative_AI-8B5CF6?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/NLP-007ACC?style=for-the-badge"/>
</p>

<p align="center">
  <a href="https://sky-ats.onrender.com">
    <img src="https://img.shields.io/badge/Live_Demo-000000?style=for-the-badge&logo=render&logoColor=white"/>
  </a>
</p>

---

## 📌 Project Overview

SKY-ATS is an AI-powered resume intelligence platform that evaluates how well a candidate's resume aligns with a specific job description.

The application uses Google Gemini 2.5 Flash and a multi-stage LLM processing pipeline to extract relevant information, identify skill gaps, estimate ATS compatibility and provide actionable resume improvement suggestions.

The platform helps students, fresh graduates and job seekers better understand their suitability for specific job opportunities.

---

## 🎯 Problem Statement

Job seekers often struggle to understand why their resumes do not match specific job requirements.

Traditional keyword-based resume analysis may overlook contextual information, relevant experience and relationships between technical skills.

SKY-ATS uses Generative AI to analyze resume content and job requirements in context, providing structured and personalized feedback.

---

## ✨ Key Features

- PDF resume upload and text extraction.
- AI-powered resume parsing.
- Intelligent job description analysis.
- Three-stage LLM processing pipeline.
- Estimated ATS compatibility score.
- Executive summary of candidate suitability.
- Identification of candidate strengths.
- Skill gap and requirement analysis.
- Actionable resume optimization suggestions.
- Structured JSON response generation.
- Error handling and fallback mechanisms.
- Modern cyber-tech user interface.

---

## 🛠️ Technology Stack

| Layer | Technologies |
|-------|-------------|
| Programming Language | Python |
| Backend Framework | Flask |
| Frontend | HTML5, CSS3, JavaScript |
| Generative AI | Google Gemini 2.5 Flash |
| AI Integration | Google GenAI SDK |
| PDF Processing | PyPDF2 |
| AI Techniques | Prompt Engineering, NLP |
| API Communication | REST API, JSON |
| Environment Management | Python-dotenv |
| Cross-Origin Support | Flask-CORS |
| Production Server | Gunicorn |
| Deployment | Render |
| Version Control | Git, GitHub |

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
    I --> J[Structured Analysis Results]
    J --> A
```

---

## 🤖 Generative AI Processing Pipeline

SKY-ATS uses three dedicated LLM processing stages with Gemini 2.5 Flash.

### Stage 1 — Resume Parsing

Extracts and organizes relevant candidate information:

- Core skills.
- Professional experience highlights.
- Educational qualifications.
- Technical tools.

### Stage 2 — Job Description Parsing

Identifies important job requirements:

- Essential technical skills.
- Soft skills and leadership requirements.
- Primary responsibilities.
- Minimum qualifications.

### Stage 3 — ATS Compatibility Analysis

Compares the processed resume with the processed job description and generates:

- Estimated compatibility score.
- Executive summary.
- Candidate strengths.
- Skill gaps.
- Improvement recommendations.

The final response is extracted and parsed into a JSON object before being returned to the frontend.

---

## 🔄 Application Workflow

1. User uploads a resume in PDF format.
2. User enters the target job description.
3. PyPDF2 extracts text from the resume.
4. The uploaded file is removed after text extraction.
5. Gemini processes the extracted resume text.
6. Gemini identifies important job requirements.
7. Gemini compares the processed resume and job description.
8. The backend extracts and parses the JSON response.
9. Analysis results are returned to the frontend.

---

## 📊 Sample Analysis Output

The following is an illustrative API response:

```json
{
  "score": 85,
  "summary": "The candidate demonstrates strong alignment with the technical requirements of the role.",
  "pros": [
    "Relevant Java and Spring Boot skills",
    "Experience with REST API development"
  ],
  "cons": [
    "Limited cloud deployment experience",
    "Missing containerization skills"
  ],
  "improvements": [
    "Highlight relevant full-stack projects",
    "Include measurable project achievements",
    "Strengthen Docker and cloud fundamentals"
  ]
}
```

The compatibility score is an AI-generated estimate and does not represent an official employer ATS score or guarantee selection.

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Renders the application interface |
| POST | /analyze | Processes resume and job description |

### POST /analyze

Content Type: multipart/form-data

Required fields:

- `resume` — Resume PDF file.
- `job_description` — Target job description.

The endpoint returns structured analysis results in JSON format.

---

## 📁 Project Structure

```text
SKY-ATS/
│
├── templates/
│   └── index.html
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

The application creates an `uploads/` directory at runtime for temporary PDF processing.

---

## 🔐 Configuration and Data Handling

- Gemini API credentials are loaded through environment variables.
- API keys should never be committed to version control.
- Uploaded PDF files are removed after text extraction during normal processing.
- Resume text and job description content are sent to Google's Gemini API for analysis.
- Basic input validation and exception handling are implemented.
- Fallback responses are provided when AI processing fails.

Users should avoid uploading confidential or sensitive personal information without understanding the external AI service's data handling policies.

---

## ⚙️ Getting Started

### Prerequisites

- Python
- pip
- Git
- Google Gemini API key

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

Create a `.env` file in the project root.

```env
GEMINI_API_KEY=your_gemini_api_key
```

Ensure the `.env` file is excluded from version control.

### 5. Run the Application

```bash
python main.py
```

Open the application in your browser:

```text
http://localhost:8080
```

---

## 🌐 Deployment

The application is configured to use Gunicorn as a production server.

Example production start command:

```bash
gunicorn main:app
```

Deployment platform: Render.

[Visit SKY-ATS](https://sky-ats.onrender.com)

---

## ⚠️ Current Limitations

- Requires an active Gemini API connection.
- API availability and usage depend on Google's service limits.
- Scanned or image-based PDFs may require OCR, which is not currently implemented.
- AI-generated scores and recommendations may vary.
- Resume analysis does not guarantee recruitment or interview selection.

---

## 🚀 Future Enhancements

- OCR support for scanned resumes.
- Resume analysis history.
- Improved structured output validation.
- Advanced skill gap visualization.
- Multiple resume comparison.
- Prompt injection protection.
- Secure file upload validation and request rate limiting.
- Improved scoring consistency and evaluation.

---

## 👨‍💻 Developer

**Boda Prasanna Venkata Siva Kumar**

Passionate about Java Full-Stack Development, Generative AI and intelligent software applications.

[![GitHub](https://img.shields.io/badge/GitHub-Sivakumar4304-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Sivakumar4304)

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Siva_Kumar_Boda-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/siva-kumar-boda-463b50324/)

---

<p align="center">
  <b>SKY-ATS — Empowering Careers Through Artificial Intelligence</b>
</p>
