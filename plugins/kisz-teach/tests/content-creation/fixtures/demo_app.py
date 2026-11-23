"""Fixture demo: a keyword retriever with a documented path.

Documented path: run with --query "language model" and expect the top hit
to be document 2. Exit code 0 means the path completed.
"""
import argparse
import sys

DOCS = {
    1: "chunking splits documents into passages",
    2: "a language model generates the answer",
    3: "embeddings map text to vectors",
}


def search(query: str) -> int:
    scores = {i: sum(w in d for w in query.split()) for i, d in DOCS.items()}
    return max(scores, key=scores.get)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--query", required=True)
    hit = search(parser.parse_args().query)
    print("top hit:", hit)
    sys.exit(0 if hit == 2 else 1)
