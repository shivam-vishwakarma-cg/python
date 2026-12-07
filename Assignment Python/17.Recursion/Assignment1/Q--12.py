def reverse_text(text: str):
    if len(text) <= 1:
        return text
    return text[-1] + reverse_text(text[:-1])