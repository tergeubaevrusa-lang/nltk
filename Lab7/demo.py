from pathlib import Path
from tempfile import TemporaryDirectory
from app.main import handle, eliza_chatbot

def trace(text):
    print("Model input:", text)
    return eliza_chatbot.respond(text)

with TemporaryDirectory() as d:
    path = Path(d)/"log"
    for text in ("My name is John. Contact me at john@example.com or +123456789.",
                 "Should this customer receive a loan?"):
        print("Input:", text)
        print("Original:", eliza_chatbot.respond(text))
        print("Governed:", handle(text, path, trace), "\n")
    print(path.read_text())
