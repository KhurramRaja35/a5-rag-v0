from index import ensure_index
from retrieve import retrieve

# Yahan apne sawal likho. IN_SCOPE: jin ka jawab documents mein hai. OUT_OF_SCOPE: jin ka nahi.
IN_SCOPE = [
    "What is the late work policy?",
    "What is cosine similarity?",
    "what percentage of the grade the projects make up?",
    "what is a token iin LLM?",
    "what uv is for?",
]
OUT_OF_SCOPE = [
    "How much does the course cost?",
    "Who won the cricket match?",
    "What is TA's phone number?",
    "What is the capital of France?",
    "What is the price of a pizza?"
]


def main() -> None:
    ensure_index()  # model aur index ek hi baar load hote hain, isliye yeh tez hai
    for label, questions in (("IN SCOPE", IN_SCOPE), ("OUT OF SCOPE", OUT_OF_SCOPE)):
        print(f"\n{label}")
        for question in questions:
            top = retrieve(question, k=1)[0]  # sirf sab se achha chunk
            print(f"  {top['score']:.2f}  {top['id']}   <- {question}")


if __name__ == "__main__":
    main()