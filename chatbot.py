import re
import random
import datetime


RULES = [
    {
        "tag": "greeting",
        "patterns": [r"\b(hi|hello|hey)\b"],
        "responses": [
            "Hello!",
            "Hi there!",
            "Hey! How can I help you?"
        ]
    },
    {
        "tag": "how_are_you",
        "patterns": [r"how are you"],
        "responses": [
            "I'm doing great! Thanks for asking.",
            "I'm fine. How are you?"
        ]
    },
    {
        "tag": "name",
        "patterns": [r"who are you", r"your name"],
        "responses": [
            "I'm a simple Python chatbot."
        ]
    },
    {
        "tag": "time",
        "patterns": [r"time", r"date"],
        "responses": ["__TIME__"]
    },
    {
        "tag": "math",
        "patterns": [r"\d+\s*[\+\-\*/]\s*\d+"],
        "responses": ["__MATH__"]
    },
    {
        "tag": "joke",
        "patterns": [r"joke"],
        "responses": [
            "Why do programmers prefer Python? Because it's easy to understand!",
            "Why was the computer cold? It forgot to close its Windows!"
        ]
    },
    {
        "tag": "thanks",
        "patterns": [r"thank", r"thanks"],
        "responses": [
            "You're welcome!",
            "Happy to help!"
        ]
    },
    {
        "tag": "bye",
        "patterns": [r"\b(bye|goodbye|exit|quit)\b"],
        "responses": [
            "Goodbye! Have a great day!"
        ]
    },
    {
        "tag": "fallback",
        "patterns": [],
        "responses": [
            "Sorry, I didn't understand that."
        ]
    }
]


for rule in RULES:
    rule["compiled"] = [
        re.compile(pattern, re.IGNORECASE)
        for pattern in rule["patterns"]
    ]


def evaluate_math(text):
    match = re.search(r"(\d+\.?\d*)\s*([\+\-\*/])\s*(\d+\.?\d*)", text)

    if not match:
        return None

    a = float(match.group(1))
    op = match.group(2)
    b = float(match.group(3))

    if op == "+":
        result = a + b
    elif op == "-":
        result = a - b
    elif op == "*":
        result = a * b
    elif op == "/":
        if b == 0:
            return "Division by zero is not allowed."
        result = a / b

    if result.is_integer():
        result = int(result)

    return f"Answer: {result}"


def get_time():
    now = datetime.datetime.now()
    return (
        f"Time: {now.strftime('%I:%M %p')}\n"
        f"Date: {now.strftime('%d-%m-%Y')}"
    )


def match_rule(user_input):
    fallback = None

    for rule in RULES:
        if rule["tag"] == "fallback":
            fallback = rule
            continue

        for pattern in rule["compiled"]:
            if pattern.search(user_input):
                return rule

    return fallback


def get_response(user_input):
    rule = match_rule(user_input)

    response = random.choice(rule["responses"])

    if response == "__MATH__":
        return evaluate_math(user_input)

    if response == "__TIME__":
        return get_time()

    return response


def chatbot():
    print("=" * 40)
    print("        PYTHON CHATBOT")
    print("=" * 40)
    print("Type 'quit' to exit.\n")

    while True:
        user = input("You : ")

        if user.lower() in ["quit", "exit", "bye"]:
            print("Bot : Goodbye! Have a nice day!")
            break

        print("Bot :", get_response(user))


if __name__ == "__main__":
    chatbot()