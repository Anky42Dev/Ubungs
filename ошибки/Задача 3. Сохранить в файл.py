def save_note(text):
    with open("note.txt", "w", encoding="utf-8") as f:
        f.write(text)