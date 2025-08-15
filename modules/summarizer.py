
def summarize_text(text: str):
    # Demo summarization: just returns the first 100 chars
    return text[:100] + "..." if len(text) > 100 else text
