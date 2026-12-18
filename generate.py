import json

from groq import Groq
from pydantic import BaseModel, ValidationError

from config import GROQ_MODEL, required_env

PROMPT = """Answer using ONLY the context below.
Cite the ids of the chunks you actually used, exactly as written in the square brackets.
If the context does not contain the answer, set found to false and say you don't know.
Never use outside knowledge. Do not guess.

Context:
{context}

Question: {question}"""

# Model ko exactly yeh teen fields deni hain.
SCHEMA = {
    "type": "object",
    "properties": {
        "answer": {"type": "string"},
        "chunk_ids": {"type": "array", "items": {"type": "string"}},
        "found": {"type": "boolean"},
    },
    "required": ["answer", "chunk_ids", "found"],
    "additionalProperties": False,
}


class ModelAnswer(BaseModel):
    answer: str
    chunk_ids: list[str]
    found: bool


def build_prompt(question: str, hits: list[dict]) -> str:
    # Sirf retrieve kiye hue chunks prompt mein jaate hain, ids ke saath.
    context = "\n\n".join(f"[{h['id']}]\n{h['text']}" for h in hits)
    return PROMPT.format(context=context, question=question)


def generate(question: str, hits: list[dict]) -> ModelAnswer:
    client = Groq(api_key=required_env("GROQ_API_KEY"), timeout=45.0, max_retries=2)
    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[{"role": "user", "content": build_prompt(question, hits)}],
        response_format={
            "type": "json_schema",
            "json_schema": {"name": "rag_answer", "strict": True, "schema": SCHEMA},
        },
        temperature=0,                 # jawab tabdeel na hon
        max_completion_tokens=2048,
        reasoning_effort="low",
        include_reasoning=False,
    )
    try:
        return ModelAnswer.model_validate(json.loads(response.choices[0].message.content or ""))
    except (json.JSONDecodeError, ValidationError) as exc:
        raise RuntimeError(f"The model returned an unusable answer: {exc}") from exc