# Name: Krish Lalwani
# Roll Number: 10696
# Unit: 1
# Question Number: 1.2

import re
text = input("Paragraph: ")
password = input("Candidate password: ")
words = re.findall(r"\b\w+\b", text)
print("Words:", len(words), "Sentences:", len([s for s in re.split(r"[.!?]+", text) if s.strip()]))
for label, test in [("Uppercase", str.isupper), ("Lowercase", str.islower), ("Digits", str.isdigit), ("Spaces", str.isspace), ("Symbols", lambda c: not c.isalnum() and not c.isspace())]:
    print(label, sum(map(test, text)))
print("Palindrome words:", [w for w in words if w.lower() == w.lower()[::-1]])
print("Reversed words:", " ".join(w[::-1] for w in words))
print("Masked preview:", re.sub(r"[\w.+-]+@[\w.-]+\.\w+|\b\d{10}\b", lambda m: m[0][:2] + "*" * (len(m[0])-2), text))
rules = {"Length": len(password)>=10, "Mixed case": any(c.isupper() for c in password) and any(c.islower() for c in password), "Digit": any(c.isdigit() for c in password), "Symbol": any(not c.isalnum() and not c.isspace() for c in password), "No spaces": not any(c.isspace() for c in password)}
for rule, passed in rules.items():
    print(rule, "PASS" if passed else "FAIL")
print("Strength:", sum(rules.values()), "/ 5")
