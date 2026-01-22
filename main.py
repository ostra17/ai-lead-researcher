import os
import requests
from bs4 import BeautifulSoup
from collections import Counter
import re
from dotenv import load_dotenv

# ===== CONFIG =====
USE_AI = False  # <-- поставь True, когда появится баланс
# =================


def fetch_article_text(url: str) -> str:
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0 Safari/537.36"
        )
    }

    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    paragraphs = soup.find_all("p")

    text = "\n".join(
        p.get_text().strip()
        for p in paragraphs
        if p.get_text().strip()
    )

    if not text:
        raise RuntimeError("No article text found.")

    return text


# ===== OFFLINE MODE =====
def generate_summary(text: str, sentences_count: int = 5) -> str:
    sentences = re.split(r'(?<=[.!?]) +', text)
    return " ".join(sentences[:sentences_count])


def extract_keywords(text: str, top_n: int = 10) -> list[str]:
    words = re.findall(r'\b[a-zA-Z]{4,}\b', text.lower())

    stopwords = {
        "that", "with", "this", "from", "which", "their",
        "have", "will", "they", "been", "were", "about",
        "there", "these", "into", "such", "also"
    }

    filtered = [w for w in words if w not in stopwords]
    counter = Counter(filtered)

    return [word for word, _ in counter.most_common(top_n)]


# ===== AI MODE =====
def analyze_with_ai(text: str) -> str:
    from openai import OpenAI

    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        raise RuntimeError("OPENAI_API_KEY not found")

    client = OpenAI(api_key=api_key)

    prompt = f"""
Summarize the following article and extract keywords.

Article:
{text[:6000]}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3
    )

    return response.choices[0].message.content.strip()


def main():
    print("=== AI Lead Researcher ===\n")

    url = input("Enter article URL: ").strip()
    if not url:
        print("URL cannot be empty.")
        return

    try:
        print("\nFetching article...")
        text = fetch_article_text(url)

        if USE_AI:
            print("Analyzing with AI...\n")
            result = analyze_with_ai(text)
            print(result)
        else:
            print("Running in OFFLINE mode...\n")
            summary = generate_summary(text)
            keywords = extract_keywords(text)

            print("Summary:\n")
            print(summary)

            print("\nKeywords:")
            for kw in keywords:
                print(f"- {kw}")

    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
