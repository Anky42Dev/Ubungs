def read_note():
    with open("note.txt", "r", encoding="utf-8") as f:
        text = f.read()
        return text
save_note("моя заметка")
assert read_note() == "моя заметка"