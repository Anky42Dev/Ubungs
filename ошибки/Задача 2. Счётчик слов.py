def count_words(text):
    total_words = text.split()
    return len(total_words)
assert count_words("привет как дела") == 3
assert count_words("одно") == 1