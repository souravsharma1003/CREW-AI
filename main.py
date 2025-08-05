import warnings
warnings.filterwarnings("ignore", category=DeprecationWarning)

import os
import requests
from bs4 import BeautifulSoup
from PyPDF2 import PdfReader
from duckduckgo_search import DDGS
from dotenv import load_dotenv

from crewai import Crew
from agents import create_info_extractor, comparator, recommender
from tasks import create_tasks

load_dotenv()

def search_product_online(product_name):
    with DDGS() as ddgs:
        results = list(ddgs.text(product_name + " site:amazon.in OR site:flipkart.com OR site:walmart.com", max_results=1))
    if results:
        return results[0]["href"], results[0]["body"]
    return None, None

def extract_text_from_link(url):
    try:
        response = requests.get(url, timeout=10)
        soup = BeautifulSoup(response.text, 'html.parser')
        return soup.get_text(separator="\n", strip=True)
    except Exception as e:
        return f"Error fetching {url}: {e}"

def extract_text_from_pdf(file_path):
    try:
        reader = PdfReader(file_path)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
        return text
    except Exception as e:
        return f"Error reading PDF {file_path}: {e}"

def get_product_content(source):
    if source and source.lower().endswith(".pdf") and os.path.exists(source):
        return extract_text_from_pdf(source), source
    elif source and source.startswith("http"):
        return extract_text_from_link(source), None
    elif source:
        link, snippet = search_product_online(source)
        if link:
            return extract_text_from_link(link), None
        return snippet or f"No data found for {source}", None
    return "", None

def run_agents(product1_source, product2_source):
    content1, pdf1 = get_product_content(product1_source)
    content2, pdf2 = get_product_content(product2_source)

    info_extractor = create_info_extractor(pdf1 or pdf2)

    task1, task2, task3 = create_tasks(info_extractor, comparator, recommender)

    task1.description += f"\n\nProduct 1 Content:\n{content1}\n\nProduct 2 Content:\n{content2}"

    crew = Crew(
        agents=[info_extractor, comparator, recommender],
        tasks=[task1, task2, task3],
        verbose=True
    )
    return crew.kickoff()

if __name__ == "__main__":
    p1 = input("Enter Product 1 (name, link, or PDF path): ")
    p2 = input("Enter Product 2 (name, link, or PDF path): ")
    final_result = run_agents(p1, p2)
    print("\n\n🛒 Final Recommendation:\n", final_result)
