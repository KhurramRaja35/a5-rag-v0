import json

from ask import answer_question
from config import INDEX_DIR

# 4 aise jin ka jawab documents mein hai, 1 jis ka nahi.
QUESTIONS = [
    "What is cosine similarity?",
    "What percentage of the grade do the projects make up?",
    "What is the late work policy?",
    "What is the pass mark for the course?",
    "How much does the course cost?",
]


def main() -> None:
    records = {r["id"]: r for r in json.loads((INDEX_DIR / "chunks.json").read_text(encoding="utf-8"))}
    lines = ["# Examples", "",
             "Each answer comes from `uv run ask.py`. The cited chunk text is copied from the index,",
             "and the citation check below each example was done by hand.", ""]

    for n, question in enumerate(QUESTIONS, start=1):
        result = answer_question(question)
        lines += [f"## {n}. {question}", "", f"**Answer:** {result.answer}", "",
                  f"**Found:** {'yes' if result.found else 'no (correct refusal)'}", ""]
        if result.citations:
            lines.append("**Cited chunks:**")
            for c in result.citations:
                lines += ["", f"- `{c.chunk_id}` (file: {c.source})", ""]
                lines += [f"  > {line}" for line in records[c.chunk_id]["text"].splitlines()]
        else:
            lines.append("**Cited chunks:** none")
        lines += ["", "**Citation check (write yes or no after reading the chunk):** TODO", ""]

    open("examples.md", "w", encoding="utf-8").write("\n".join(lines))
    print("Wrote examples.md. Now read every cited chunk and fill in the citation checks.")


if __name__ == "__main__":
    main()