# 📝 Resume-Job Similarity Checker

![Resume Analysis](https://img.icons8.com/fluency/96/000000/analyze.png)

**Unlock your job search potential by discovering how well your resume matches your dream job!**

---

## 🚀 Overview

`Resume-Job Similarity Checker` helps job seekers analyze **how closely their resume matches a specific job**—not just for ATS. This tool compares your resume to the job title and description you want, showing a clear **percentage match** to guide your job hunt and resume optimization efforts.

---

## ✨ Features

- 🔍 **Resume & Job Description Matching:**  
  Compares your resume content with the job title and description.

- 📄 **Multi-Format Support:**  
  Upload PDF or DOC/DOCX resumes with `PyPDF2` and `docx2txt`.

- 🤖 **Smart Analysis:**  
  Extracts keywords, skills, and relevant sections for deep comparison.

- 📊 **Similarity Score:**  
  See a clear percentage showing how well your resume matches the job.

- 💡 **Actionable Feedback:**  
  Get insight to tailor your resume for the role you want.

---

## 🛠️ How It Works

1. **Input**
    - 📎 Upload your resume (**PDF** or **DOC/DOCX**)
    - 🏷️ Enter the job title
    - 📝 Paste the job description

2. **Processing**
    - 🧩 Extracts text from your resume with `PyPDF2` or `docx2txt`
    - 🧠 Compares your resume’s skills, keywords, and content with the job description

3. **Output**
    - 🎯 Displays a **similarity score** (e.g. `76% match`)
    - 📈 Visual feedback to help you improve

---

## 📦 Packages Used

| Package      | Purpose                                |
|--------------|----------------------------------------|
| `PyPDF2`     | Extract text from PDF resumes          |
| `docx2txt`   | Extract text from DOC/DOCX resumes     |
| *(Add more)* | e.g. NLP, similarity metrics           |

---

## 🚩 Installation

```bash
git clone https://github.com/yourusername/resume-job-similarity-checker.git
cd resume-job-similarity-checker
pip install PyPDF2 docx2txt
# Add more dependencies if required
```

---

## 🖥️ Usage

Run the tool as a script:

```bash
python main.py
```

You’ll be prompted to:
- Upload your resume
- Enter job title and description

Then, get your match score!

---

## 🖼️ Example

![Percentage Match](https://img.icons8.com/color/96/000000/percentage.png)

```
Resume Match Score: 78%
Your resume matches 78% of the keywords and requirements in the provided job description.
```

---

## 🤝 Contribution

Got ideas for features or improvements?  
Feel free to fork, raise issues, or submit pull requests!

---

## ⚠️ Disclaimer

> **Note:** This tool does **not** check ATS-friendliness or “ATS Score.”  
> It focuses only on **analyzing similarity** between your resume and a specific job description.

---

## 📄 License

[MIT License](LICENSE)

---

<div align="center">
  <img src="https://img.icons8.com/color/80/000000/job.png" alt="job icon"/><br/>
  <b>Boost your job search with smarter resume targeting!</b>
</div>
