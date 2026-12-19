
# Text Forensics & Password Policy Auditor
# Demonstrates Strings, Slicing, Methods and Conditional Logic

print("=" * 55)
print("       TEXT FORENSICS & PASSWORD POLICY AUDITOR")
print("=" * 55)

# Accept paragraph and password
paragraph = input("\nEnter a multi-word paragraph: ")
password = input("Enter a candidate password: ")

# --------------------------------------------------
# 1. WORD AND SENTENCE COUNT
# --------------------------------------------------

words = paragraph.split()

# Split sentences using common sentence-ending punctuation
sentences = paragraph.replace("!", ".").replace("?", ".").split(".")

sentence_count = 0
for sentence in sentences:
    if sentence.strip():
        sentence_count += 1

word_count = len(words)

print("\n========== TEXT STATISTICS ==========")
print("Total words:", word_count)
print("Total sentences:", sentence_count)
print("Total characters:", len(paragraph))

# --------------------------------------------------
# 2. CHARACTER BREAKDOWN
# --------------------------------------------------

uppercase = 0
lowercase = 0
digits = 0
special = 0
spaces = 0

for char in paragraph:
    if char.isupper():
        uppercase += 1
    elif char.islower():
        lowercase += 1
    elif char.isdigit():
        digits += 1
    elif char.isspace():
        spaces += 1
    else:
        special += 1

print("\n========== CHARACTER BREAKDOWN ==========")
print("Uppercase letters:", uppercase)
print("Lowercase letters:", lowercase)
print("Digits:", digits)
print("Special symbols:", special)
print("Spaces:", spaces)

# --------------------------------------------------
# 3. PALINDROME WORDS
# --------------------------------------------------

palindromes = []

for word in words:
    clean_word = word.strip(".,!?;:'\"()[]{}").lower()

    if len(clean_word) > 1 and clean_word == clean_word[::-1]:
        palindromes.append(clean_word)

print("\n========== PALINDROME WORDS ==========")

if palindromes:
    print("Palindrome words:", ", ".join(palindromes))
else:
    print("No palindrome words found.")

# --------------------------------------------------
# 4. REVERSE EACH WORD
# --------------------------------------------------

print("\n========== REVERSED WORDS ==========")

reversed_words = []

for word in words:
    reversed_words.append(word[::-1])

print("Original words:", words)
print("Reversed words:", reversed_words)

# --------------------------------------------------
# 5. MASKED TEXT PREVIEW
# --------------------------------------------------

print("\n========== MASKED PREVIEW ==========")

masked = []

for word in words:
    # Email masking
    if "@" in word and "." in word.split("@")[-1]:
        parts = word.split("@", 1)
        username = parts[0]

        if len(username) > 2:
            masked_word = username[:2] + "*" * (len(username) - 2)
        else:
            masked_word = "*" * len(username)

        masked.append(masked_word + "@" + parts[1])

    # Phone number masking
    elif word.replace("+", "").replace("-", "").isdigit():
        if len(word) >= 7:
            masked.append("*" * (len(word) - 4) + word[-4:])
        else:
            masked.append("*" * len(word))

    else:
        masked.append(word)

print("Masked paragraph:")
print(" ".join(masked))

# --------------------------------------------------
# 6. PASSWORD POLICY AUDITOR
# --------------------------------------------------

print("\n========== PASSWORD SECURITY AUDIT ==========")

score = 0

# Rule 1: Minimum length of 10
rule1 = len(password) >= 10

# Rule 2: Contains uppercase and lowercase
rule2 = any(c.isupper() for c in password) and \
        any(c.islower() for c in password)

# Rule 3: Contains at least one digit
rule3 = any(c.isdigit() for c in password)

# Rule 4: Contains at least one special symbol
rule4 = any(not c.isalnum() and not c.isspace()
            for c in password)

# Rule 5: Contains no spaces
rule5 = not any(c.isspace() for c in password)

rules = [
    ("Length >= 10", rule1),
    ("Mixed uppercase and lowercase", rule2),
    ("Contains a digit", rule3),
    ("Contains a special symbol", rule4),
    ("No spaces", rule5)
]

for description, result in rules:
    if result:
        print("[PASS]", description)
        score += 1
    else:
        print("[FAIL]", description)

# --------------------------------------------------
# 7. PASSWORD STRENGTH
# --------------------------------------------------

print("\n========== PASSWORD STRENGTH REPORT ==========")

print("Security Score:", score, "/ 5")

if score == 5:
    print("Strength: VERY STRONG")
elif score >= 4:
    print("Strength: STRONG")
elif score == 3:
    print("Strength: MODERATE")
elif score == 2:
    print("Strength: WEAK")
else:
    print("Strength: VERY WEAK")

print("\nAudit completed successfully!")
