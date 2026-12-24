"""A reviewed example for previewing the UI without API credentials."""
from study_service import validate_pack

SAMPLE = validate_pack({
    "summary": "Artificial intelligence (AI) refers to computer systems that perform tasks commonly associated with human intelligence, such as recognizing patterns, understanding language and making decisions. Machine learning is a branch of AI in which systems learn patterns from data.",
    "key_points": [
        "Machine learning learns patterns from data rather than requiring every rule to be programmed manually.",
        "Deep learning uses neural networks with multiple layers to learn representations.",
        "Generative AI produces new content such as text or images based on learned patterns.",
        "Supervised learning uses labeled examples to train a model.",
        "AI outputs can be inaccurate, so human review and responsible use remain important."
    ],
    "questions": [
        {"question": "What is artificial intelligence?", "options": ["A programming language", "Computer systems performing tasks associated with human intelligence", "A physical storage device", "A type of computer monitor"], "answer_index": 1, "explanation": "AI enables computers to perform tasks such as recognition, reasoning and language processing."},
        {"question": "Which branch of AI learns patterns from data?", "options": ["Machine learning", "Computer networking", "File compression", "Database indexing"], "answer_index": 0, "explanation": "Machine learning builds models that learn patterns from examples."},
        {"question": "What distinguishes deep learning?", "options": ["It uses no data", "It only stores files", "It relies on multilayer neural networks", "It is always rule-based"], "answer_index": 2, "explanation": "Multiple neural-network layers enable deep learning models to learn complex representations."},
        {"question": "What is a common task for generative AI?", "options": ["Formatting a hard disk", "Measuring network cables", "Installing RAM", "Generating new text or images"], "answer_index": 3, "explanation": "Generative AI creates new content by learning patterns from training data."},
        {"question": "Why should AI-generated study notes be reviewed?", "options": ["They may contain errors", "They never use language", "They cannot produce text", "They are always encrypted"], "answer_index": 0, "explanation": "AI can generate incorrect or misleading information, so students should verify important facts."}
    ]
}, "Artificial Intelligence")
