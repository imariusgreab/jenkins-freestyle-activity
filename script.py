import random
import os

quotes = [
    "Keep going, success is near!",
    "Dream big, work hard!",
    "Code, build, repeat!",
    "Stay curious, stay learning!",
    "Automation makes life easier!"
]

quote = random.choice(quotes)

# Se asigură că folderul output există când scriptul rulează local sau în Jenkins
os.makedirs("output", exist_ok=True)

with open("output/freestyle_quote.txt", "w") as f:
    f.write(quote)

print(f"Generated Quote: {quote}")
