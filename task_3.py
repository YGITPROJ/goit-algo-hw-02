
def check_symmetry(string: str)->bool:
    # stack
    stack = []

    dict_of_symbol = {
        ')': '(',
        ']': '[',
        '}': '{'
    }

    opening_symbols = "({["
    closing_symbols = ")}]"

    for char in string:
        if char in opening_symbols:
            stack.append(char)
        elif char in closing_symbols:
            if not stack:
                return False
            last_openened = stack.pop()
            if last_openened != dict_of_symbol[char]:
                return False
    if not stack:
        return True
    else:
        return False
    
def main():
    test_strings = [
        "( ){[ 1 ]( 1 + 3 )( ){ }}:", 
        "( 23 ( 2 - 3);",
        "( 11 }",
        "((()))",
        "(()"
        ]
    print("Результати перевірки:")
    print("-" * 20)

    for text in test_strings:
        result = check_symmetry(text)
        print(f"{text:<30} -> {"✅ Симетрично" if result else "❌ Несиметрично"}")

if __name__ == "__main__":
    main()