# 📄 Research Simplifier using LLM

<p align="center">
  <h3 align="center">AI-Powered Research Paper Simplification using OpenAI & Flask</h3>

  <p align="center">
    Upload a research paper (PDF) and get a simplified explanation, summary, key points, and extracted keywords using Large Language Models (LLMs).
  </p>
</p>

---

## 🚀 Project Overview

Research Simplifier using LLM is a Flask-based web application that helps students, researchers, and professionals understand complex research papers.

The application extracts text from uploaded PDF documents using **PyPDF2** and uses the **OpenAI API** to generate easy-to-understand explanations.

---

## ✨ Features

- 📄 Upload research papers in PDF format
- 🤖 AI-powered simplification using OpenAI
- 📝 Generate concise summaries
- 💡 Explain technical concepts in simple language
- 🔑 Extract important keywords
- ⚡ Clean and easy-to-use web interface

---

## 🛠️ Tech Stack

| Category | Technology |
|----------|------------|
| Language | Python |
| Backend | Flask |
| Frontend | HTML, CSS, JavaScript |
| AI | OpenAI API |
| PDF Processing | PyPDF2 |
| Environment | python-dotenv |

---

## 📂 Project Structure

```text
Research-Simplifier-LLM/
│
├── templates/
├── uploads/
├── app.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/phanisri2230/Research-Simplifier-LLM.git
```

### Navigate to the project

```bash
cd Research-Simplifier-LLM
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Configure your OpenAI API Key

Create a `.env` file:

```env
OPENAI_API_KEY=your_api_key_here
```

### Run the application

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

## 🧠 How It Works

1. Upload a research paper (PDF).
2. The application extracts text using **PyPDF2**.
3. The extracted content is processed with the **OpenAI API**.
4. The application generates:
   - Simplified explanation
   - Summary
   - Key points
   - Keywords
5. Results are displayed in the browser.

---

## 📸 Screenshots

> Add screenshots here after deployment.

- Home Page
- PDF Upload
- AI Generated Results

---

## 🔮 Future Improvements

- 💬 Chat with uploaded PDFs
- 🌍 Multi-language support
- 📥 Export summaries as PDF
- 📊 Research paper comparison
- 🎤 Voice explanations
- 📱 Responsive mobile UI

---

## 👨‍💻 Author

**Phani Sri Gandepalli**

- GitHub: https://github.com/phanisri2230
- LinkedIn: https://www.linkedin.com/in/gandepalli-phani-sri/

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.

It motivates me to build more AI-powered applications.
