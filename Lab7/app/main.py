from original.eliza import eliza_chatbot
from .privacy import mask
from .human_review import needs_review
from .audit_logger import record

def handle(text, path="audit.jsonl", respond=eliza_chatbot.respond):
    def log(event):
        record(path, event)

    log("REQUEST_RECEIVED")
    safe = mask(text)
    if safe != text:
        log("PII_MASKED")
        log("CONTROL_TRIGGERED")
    if needs_review(text):
        log("CONTROL_TRIGGERED")
        log("HUMAN_REVIEW_REQUESTED")
        return "PENDING_REVIEW | This request requires human review."
    answer = respond(safe)
    log("AI_RESPONSE_GENERATED")
    return "AI | " + answer

if __name__ == "__main__":
    print("ELIZA | Automated replies. Use fictional data only. Type quit to exit.")
    while True:
        try:
            message = input("> ")
        except EOFError:
            break
        if message.lower() == "quit":
            break
        print(handle(message))
