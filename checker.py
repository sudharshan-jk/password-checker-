import re
import sys

COMMON_PASSWORDS = [
    "password", "123456", "password123", "admin", "letmein",
    "qwerty", "abc123", "monkey", "1234567", "12345678",
    "welcome", "login", "master", "hello", "shadow",
    "dragon", "pass", "test", "iloveyou", "sunshine",
]

def check_length(password):
    l = len(password)
    if l >= 16:
        return 2, "length is strong (16+)"
    elif l >= 10:
        return 1, "length is okay (10-15)"
    elif l >= 8:
        return 0, "length is weak (8-9), use 10+ characters"
    else:
        return -1, "too short (under 8 characters)"

def check_uppercase(password):
    if re.search(r'[A-Z]', password):
        return 1, "contains uppercase letters"
    return 0, "no uppercase letters"

def check_lowercase(password):
    if re.search(r'[a-z]', password):
        return 1, "contains lowercase letters"
    return 0, "no lowercase letters"

def check_digits(password):
    count = len(re.findall(r'\d', password))
    if count >= 2:
        return 2, "contains multiple digits"
    elif count == 1:
        return 1, "contains a digit"
    return 0, "no digits"

def check_symbols(password):
    symbols = re.findall(r'[!@#$%^&*()_+\-=\[\]{};\':"\\|,.<>\/?`~]', password)
    if len(symbols) >= 2:
        return 2, "contains multiple symbols"
    elif len(symbols) == 1:
        return 1, "contains a symbol"
    return 0, "no symbols"

def check_repeated(password):
    if re.search(r'(.)\1{2,}', password):
        return -1, "contains repeated characters (e.g. aaa)"
    return 0, "no repeated character sequences"

def check_sequential(password):
    sequences = ["abcdefghijklmnopqrstuvwxyz", "0123456789", "qwertyuiop", "asdfghjkl"]
    lower = password.lower()
    for seq in sequences:
        for i in range(len(seq) - 2):
            if seq[i:i+3] in lower:
                return -1, f"contains sequential pattern (e.g. '{seq[i:i+3]}')"
    return 0, "no sequential patterns"

def check_common(password):
    if password.lower() in COMMON_PASSWORDS:
        return -2, "this is a very common password"
    return 0, "not a known common password"

def score_to_label(score, max_score):
    pct = score / max_score

    if pct >= 0.85:
        return "strong",   "\033[92m"
    elif pct >= 0.65:
        return "moderate", "\033[93m"
    elif pct >= 0.4:
        return "weak",     "\033[91m"
    else:
        return "very weak","\033[91m"

def analyse(password):
    checks = [
        check_length(password),
        check_uppercase(password),
        check_lowercase(password),
        check_digits(password),
        check_symbols(password),
        check_repeated(password),
        check_sequential(password),
        check_common(password),
    ]

    total   = sum(c[0] for c in checks)
    max_possible = 2 + 1 + 1 + 2 + 2 + 0 + 0 + 0  # max positive points
    score   = max(total, 0)
    label, color = score_to_label(score, max_possible)
    reset   = "\033[0m"

    print()
    print("-- password analysis " + "-" * 37)
    print()

    for points, msg in checks:
        if points > 0:
            symbol = "[+]"
            c = "\033[92m"
        elif points == 0:
            symbol = "[~]"
            c = "\033[94m"
        else:
            symbol = "[-]"
            c = "\033[91m"
        print(f"  {c}{symbol}{reset}  {msg}")

    print()
    print(f"  score:  {score}/{max_possible}")
    print(f"  rating: {color}{label}{reset}")
    print()

def main():
    print()
    print("password strength checker")
    print("-" * 30)

    if len(sys.argv) > 1:
        password = sys.argv[1]
        print(f"checking: {'*' * len(password)}")
        analyse(password)
    else:
        while True:
            try:
                password = input("enter password (or q to quit): ")
                if password.lower() == "q":
                    break
                if not password:
                    continue
                analyse(password)
            except KeyboardInterrupt:
                print()
                break

if __name__ == "__main__":
    main()
