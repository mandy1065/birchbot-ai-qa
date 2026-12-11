"""Ask one BirchBot server a question by hand: python ask.py 8001 "your question" """
import sys, textwrap, requests

port, question = sys.argv[1], sys.argv[2]
answer = requests.post(f"http://127.0.0.1:{port}/chat", json={"question": question, "history": []}, timeout=60).json()["answer"]
print(f"\nQ: {question}\n")
print(textwrap.fill("A: " + answer, 70), "\n")
