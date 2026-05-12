import re
text = "The quick brown fox jumps over the lazy dog."
match = re.search(r"fox",text)
if match:
    print("Found:",match.group())
vowels = re.findall(r"[aeiou]",text)
print("Vowels:",vowels)

email = "user@example.com"
if re.match(r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$",email):
    print("valid email")
else:
    print("Invalid email")
