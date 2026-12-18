import argparse
import sys

from pydantic import BaseModel

from config import MIN_SCORE
from generate import generate
from index import ensure_index
from retrieve import retrieve

REFUSAL = "I don't know. That isn't in the documents."


class Citation(BaseModel):
    source: str      # file ka naam
    chunk_id: str    # jaise "wordpress_speed.md#2"


class Answer(BaseModel):
    answer: str
    citations: list[Citation]
    found: bool


def refuse() -> Answer:
    return Answer(answer=REFUSAL, citations=[], found=False)


def answer_question(question: str) -> Answer:
    ensure_index()
    hits = retrieve(question)

    # Safety net 1: sab se achha chunk bhi door hai to LLM ko bulao hi mat.
    if not hits or hits[0]["score"] < MIN_SCORE:
        return refuse()

    result = generate(question, hits)

    # Safety net 2: sirf woh ids jo sach mein retrieve hue. Source hamare record se aata hai.
    by_id = {h["id"]: h for h in hits}
    citations = [Citation(source=by_id[i]["source"], chunk_id=i)
                 for i in dict.fromkeys(result.chunk_ids) if i in by_id]

    # Safety net 3: model ne "found" nahi kaha, ya koi sahi citation nahi: yeh bhi refusal hai.
    if not result.found or not citations:
        return refuse()
    return Answer(answer=result.answer, citations=citations, found=True)


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description="Ask questions over your documents (RAG v0)")
    parser.add_argument("question", help="Your question")
    parser.add_argument("--hits-only", action="store_true",
                        help="Print the retrieved chunks and scores, no LLM call")
    args = parser.parse_args()

    try:
        if args.hits_only:
            ensure_index()
            for hit in retrieve(args.question):
                print(f"{hit['score']:.2f}  {hit['id']}\n      {hit['text'][:120]!r}")
            return
        print(answer_question(args.question).model_dump_json(indent=2))  # stdout: sirf JSON
    except Exception as error:
        # Error chhupaya nahi jata: saaf message aur non-zero exit code.
        print(f"ERROR: {error}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()