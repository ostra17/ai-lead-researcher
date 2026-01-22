# AI Lead Researcher 🤖

AI Lead Researcher is a Python-based research automation tool that extracts content from online articles and generates concise summaries and keyword insights.

The project demonstrates practical skills in web scraping, text processing, and optional AI integration using OpenAI.

---

## 🚀 Features

- Fetches article content from blogs, documentation, and news websites
- Cleans and processes raw HTML
- Generates readable summaries
- Extracts key topics and keywords
- Works in **offline mode** (no API key required)
- Optional **AI-powered mode** using OpenAI API
- Simple command-line interface (CLI)

---

## 🛠 Tech Stack

- Python 3
- Requests
- BeautifulSoup4
- dotenv
- OpenAI API (optional)

---

## 📦 Installation

```bash
git clone https://github.com/ostra17/ai-lead-researcher.git
cd ai-lead-researcher
pip install -r requirements.txt

---

▶ Usage

Run the script:
    python main.py

Enter an article URL when prompted:

https://en.wikipedia.org/wiki/Artificial_intelligence

---

🤖 AI Mode (Optional)

This project supports two modes:

Offline Mode (Default)

No external APIs required

Uses basic NLP techniques

Suitable for fast and free processing

AI Mode

Uses OpenAI for higher-quality summaries

To enable AI mode:

Create a .env file in the project root

Add your OpenAI API key:

OPENAI_API_KEY=your_api_key_here


Enable AI mode in main.py

---

📌 Use Cases

Lead research and market analysis

Blog and article summarization

SEO and content research

AI automation prototypes

Freelance and client projects

---

📁 Project Structure
ai-lead-researcher/
├── main.py
├── requirements.txt
├── README.md
├── .env.example
└── .gitignore

---

🔐 Security Notes

API keys are not stored in the repository

.env file is excluded via .gitignore

.env.example is provided as a template

---

👤 Author

Yaroslav Ostroverkh
Freelance Python & AI Developer

Available for:

Web scraping

AI automation

API integrations

Custom Python tools
