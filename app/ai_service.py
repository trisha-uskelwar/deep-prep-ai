def generate_flashcards(topic: str):
    return {
        "topic": topic,
        "flashcards": [
            {
                "question": f"What is a key concept in {topic}?",
                "answer": f"Core explanation of {topic}"
            },
            {
                "question": f"Why is {topic} important for interviews?",
                "answer": f"It is commonly asked in technical interviews"
            }
        ]
    }