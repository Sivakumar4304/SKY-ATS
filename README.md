# SKY-ATS 🚀  
AI-Powered Resume Intelligence Platform

SKY-ATS is an AI-driven resume analyzer designed to evaluate how well a resume matches a given job description from an Applicant Tracking System (ATS) perspective.

The platform provides an ATS compatibility score, executive summary, strengths, gaps, and actionable optimization suggestions using AI-based NLP analysis.

---

## 🔍 Features
- Resume vs Job Description analysis
- ATS match score generation
- Executive summary of candidate fit
- Strengths and gaps identification
- Resume optimization suggestions
- Modern cyber-tech UI

---

## 🛠 Tech Stack

### Frontend
- HTML5  
- CSS3  
- JavaScript  

### Backend
- Python  
- Flask  

### AI / NLP
- Google Gemini (google-genai SDK)

### Other Tools
- PyPDF2 (PDF text extraction)
- Flask-CORS
- Gunicorn
- Render (deployment)

---

## ⚙️ How It Works
1. User uploads a resume (PDF)
2. User enters a job description
3. Resume text is extracted using PyPDF2
4. AI parses resume and job description
5. ATS analysis is generated using Gemini
6. Results are displayed in a structured format

---

## 🚀 Live Demo
🔗 https://sky-ats.onrender.com

---

## 📂 Project Structure
```text
SKY-ATS/
├── templates/
│   └── index.html
├── uploads/
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```
▶️ Run Locally
``` bash
git clone https://github.com/Sivakumar4304/SKY-ATS.git
cd SKY-ATS
pip install -r requirements.txt
python main.py
```

Create a .env file (local only):
```bash
GEMINI_API_KEY=your_api_key_here
```

📌 Future Enhancements

Skill-wise ATS scoring

Resume keyword heatmap

User login & resume history

Async AI processing

Resume improvement PDF export

👨‍💻 Author

Sivakumar Boda
GitHub: https://github.com/Sivakumar4304

LinkedIn: https://www.linkedin.com/in/siva-kumar-boda-463b50324/
