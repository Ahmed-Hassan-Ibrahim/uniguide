def create_chunks(items, max_chars=900):
    chunks = []
    current_text = []
    current_section = "General"
    current_length = 0

    for item in items:
        text = item["text"]
        section = item["section"]

        if current_text and (current_length + len(text) > max_chars or section != current_section):
            chunks.append({"text": "\n".join(current_text), "section": current_section})
            current_text = []
            current_length = 0

        if not current_text:
            current_section = section

        while len(text) > max_chars:
            if current_text:
                chunks.append({"text": "\n".join(current_text), "section": current_section})
                current_text = []
                current_length = 0
            chunks.append({"text": text[:max_chars], "section": section})
            text = text[max_chars:]

        if text:
            current_text.append(text)
            current_length += len(text)

    if current_text:
        chunks.append({"text": "\n".join(current_text), "section": current_section})

    return chunks