letters = "abcdefghijklmnopqrstuvwxyz"

def decrypt(text, shift):
    result = ""

    for char in text:
        if char in letters:
            index = letters.index(char)
            new_index = (index + shift) % 26
            result += letters[new_index]
        else:
            result += char

    return result
def encrypt(text, shift):
    result = ""
    for char in text:
        if char in letters:
            index = letters.index(char)
            new_index = (index - shift) % 26
            result += letters[new_index]
        else:
            result += char


print(decrypt("hello", 3))   # khoor
print(encrypt("khoor", 3))  # hello