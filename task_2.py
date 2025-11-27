from collections import deque

def check_palindrome(text: str) -> bool:
    char_deque = deque()
    formated_text = text.lower().replace(" ", "")
    for char in formated_text:
        char_deque.append(char)
    while len(char_deque) > 1:
        left_char = char_deque.popleft()
        rignt_char = char_deque.pop()
        if left_char != rignt_char:
            return False
    return True

def main():
    test_strings = ["А роза упала на лапу Азора", "Кодер"]
    print("Перевірка")
    print("-" * 20)
    for string in test_strings:
        if check_palindrome(string):
            print(f"строка ->{string}<- ПАЛІНДРОМ")
        else:
            print(f"строка ->{string}<- НЕ ПАЛІНДРОМ")

if __name__ == "__main__":
    main()