"""CI warm-up: build the RAG index once and make one real call, so errors show clearly (keys are masked)."""
import re
import sys

def mask(text):
    return re.sub(r"sk-[A-Za-z0-9_\-*]{6,}", "sk-***", str(text))[:400]

try:
    from app import rag, bot
    print(f"index: {len(rag.build_index())} sections")
    r = bot.ask("What's the monthly fee on Everyday Chequing?")
    print("warm-up answer:", r["answer"][:120])
except Exception as e:  # report the real cause on the run page
    print(f"::error title=Warm-up failed::{type(e).__name__}: {mask(e)}")
    sys.exit(1)
