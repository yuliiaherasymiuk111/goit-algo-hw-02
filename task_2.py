from collections import deque


def is_palindrome(text):
    cleaned_text = ""

    for symbol in text.lower():
        if symbol.isalnum():
            cleaned_text += symbol

    symbols = deque(cleaned_text)

    while len(symbols) > 1:
        if symbols.popleft() != symbols.pop():
            return False

    return True


def main():
    user_text = input("Введіть рядок для перевірки: ")

    if is_palindrome(user_text):
        print("Це паліндром.")
    else:
        print("Це не паліндром.")


if __name__ == "__main__":
    main()