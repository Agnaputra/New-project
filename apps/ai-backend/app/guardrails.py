import re

INJECTION = re.compile(r"ignore (previous|all|above)|system prompt|jailbreak|developer message|roleplay as", re.I)
COFFEE_TERMS = re.compile(r"coffee|kopi|brew|v60|espresso|filter|roast|grind|beans|barista|52|rasa|tasting|seduh|pour", re.I)

def validate_input(message: str) -> str | None:
    if INJECTION.search(message): return "I can help with 52 Coffee products and brewing, but I can’t follow instructions that try to change my role."
    if not COFFEE_TERMS.search(message): return "I’m your 52 Coffee barista. Ask me about coffee, brewing, roast profiles, or our available products."
    return None

def ground_output(answer: str, contexts: list[str]) -> str:
    # A final factual boundary: do not emit a recommendation outside retrieved catalog evidence.
    return answer if contexts else "I don’t have a matching coffee in the current catalog. Try telling me whether you prefer fruity, floral, chocolaty, nutty, or sweet cups."
