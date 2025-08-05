from crewai import Task

def create_tasks(info_extractor, comparator, recommender):
    task1 = Task(
        description="Extract important product details (brand, model, price, features, pros, cons, average review score) from the given content for both products.",
        agent=info_extractor,
        expected_output="Structured list of product attributes for both products."
    )

    task2 = Task(
        description="Compare the two products based on extracted details and highlight which is better for each category (price, performance, features, reviews).",
        agent=comparator,
        expected_output="Side-by-side comparison table or bullet list."
    )

    task3 = Task(
        description="Recommend the best product overall and explain why it is better.",
        agent=recommender,
        expected_output="Final recommendation with reasoning."
    )

    return task1, task2, task3
