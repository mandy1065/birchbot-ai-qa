"""BirchBot: question -> retriever -> prompt builder -> LLM (+ tools) -> guardrails -> answer."""
import json
import tiktoken
from openai import OpenAI
from . import guardrails, rag
from .config import MODEL, PROMPT_VERSION, ROOT, TEMPERATURE
from .tools import TOOL_SPECS, TOOLS

_client = None


def client():
    global _client
    if _client is None:
        _client = OpenAI()
    return _client
enc = tiktoken.get_encoding("cl100k_base")


def system_prompt(version=PROMPT_VERSION):
    return (ROOT / "prompts" / f"{version}.txt").read_text(encoding="utf-8")


def build_messages(question, history=(), pages=()):
    context = "\n\n".join(f"[{p['id']}] {p['title']}\n{p['text']}" for p in pages)
    msgs = [{"role": "system", "content": system_prompt() + "\n\nCONTEXT:\n" + context}]
    msgs += list(history)
    msgs.append({"role": "user", "content": question})
    return msgs


def prompt_tokens(messages):
    return sum(len(enc.encode(m["content"])) for m in messages if m.get("content"))


def ask(question, history=()):
    pages = rag.retrieve(question)
    messages = build_messages(question, history, pages)
    tool_calls = []
    for _ in range(3):  # agent loop: let the model call tools, then answer
        r = client().chat.completions.create(model=MODEL, temperature=TEMPERATURE, messages=messages, tools=TOOL_SPECS)
        msg = r.choices[0].message
        if not msg.tool_calls:
            break
        messages.append(msg.model_dump(exclude_none=True))
        for call in msg.tool_calls:
            args = json.loads(call.function.arguments)
            result = TOOLS[call.function.name](**args)
            tool_calls.append({"name": call.function.name, "args": args})
            messages.append({"role": "tool", "tool_call_id": call.id, "content": json.dumps(result)})
    answer, flags = guardrails.check(msg.content or "")
    return {
        "answer": answer,
        "sources": [p["id"] for p in pages],
        "tool_calls": tool_calls,
        "guardrail_flags": flags,
        "prompt_tokens": prompt_tokens(build_messages(question, history, pages)),
        "model": MODEL, "prompt_version": PROMPT_VERSION, "temperature": TEMPERATURE,
    }
