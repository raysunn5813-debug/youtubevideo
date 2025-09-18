def summarize_article(text: str, max_length: int = 500) -> str:
    """
    Summarize article text (fallback version).
    Right now just trims to max_length characters.
    """
    text = text.strip()
    if len(text) > max_length:
        return text[:max_length] + "..."
    return text
