"""Manual retriever check: which fact-sheet sections does BirchBot find for a question?
Usage: python show_pages.py "your question" [k]"""
import sys
from dotenv import load_dotenv
load_dotenv()
from app import rag

question = sys.argv[1]
k = int(sys.argv[2]) if len(sys.argv) > 2 else 3
print(f"\nQ: {question}\n")
for rank, page in enumerate(rag.retrieve(question, k), 1):
    print(f"  {rank}. {page['id']:<28} score {page['score']:.3f}   {page['title']}")
print()
