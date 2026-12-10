"""Token budget tests: no AI call, run in a second. tiktoken counts tokens like the model's tokenizer."""
import tiktoken
from app.bot import build_messages, prompt_tokens, system_prompt
from app.rag import load_chunks

enc = tiktoken.get_encoding("cl100k_base")


def test_system_prompt_under_400_tokens():
    assert len(enc.encode(system_prompt())) < 400


def test_worst_case_prompt_fits_budget():
    every_page = load_chunks()  # worst case: the retriever returns ALL pages
    n = prompt_tokens(build_messages("What's the monthly fee on Everyday Chequing?", pages=every_page))
    assert n < 3000, f"prompt is {n} tokens"
