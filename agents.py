from crewai import Agent
from crewai_tools import PDFSearchTool
import os

def create_info_extractor(pdf_path=None):
    """Create Info Extractor agent with PDF tool only if PDF exists."""
    tools = []
    if pdf_path and os.path.exists(pdf_path):
        tools.append(PDFSearchTool(pdf=pdf_path))

    return Agent(
        role="Info Extractor",
        goal="Extract key product details from PDF, website, or search results including name, brand, price, features, pros, cons, and reviews.",
        backstory="An expert in reading and summarizing product information from different formats.",
        tools=tools,
        verbose=True
    )

comparator = Agent(
    role="Comparator",
    goal="Compare two products based on extracted features, reviews, price, and specifications.",
    backstory="A fair and objective product reviewer who creates side-by-side comparisons.",
    verbose=True
)

recommender = Agent(
    role="Recommender",
    goal="Recommend the best product based on comparison results, prioritizing features, reviews, and value for money.",
    backstory="A helpful shopping assistant who knows what buyers want.",
    verbose=True
)
