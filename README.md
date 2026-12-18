# Assignment 5: RAG v0 over my course documents

A retrieval pipeline built by hand with no RAG framework: load, chunk, embed, cosine
search, and answer with citations. When no chunk supports an answer, it says
"I don't know" instead of guessing.

## Documents

The documents are my course materials for the IEC Agentic AI Developer course: lecture
slides for Weeks 1 to 5, the assignments, the projects and the course outline.

I chose them because I know the topic, so I can tell whether an answer is right or wrong.

| File | What it is |
|---|---|
| [IEC_Agentic_AI_Developer_Course_Outline_New.pdf] | [Course outline: schedule, grading, projects] |
| [Assignment_01_Two_Provider_Cost_Tracker.pdf] | [Assignment 1 brief] |
| [Assignment_02_Messy_Text_to_JSON.pdf] |	[Assignment 2 brief] |
| [Assignment_03_One_Idea_Three_Posts.pdf] | [Assignment 3 brief] |
| [Assignment_05_RAG_v0.pdf] |	[Assignment 5 brief] |
| [Project_01_AI_Social_Media_Agent.pdf] | [Project 1 brief] |
| [w1_s1_how_llms_work.pdf] | [Week 1, Session 1 slides] |
| [w1_s2_dev_setup.pdf] | [Week 1, Session 2 slides] |
| [w2_s1_context_engineering.pdf] | [Week 2 Session 1 slides] |
| [w2_s2_apis_json_lab.pdf] | [Week 2 Session 2 slides] |
| [w3_s1_coding_agents.pdf] | [Week 3 Session 1 slides] |
| [w3_s2_workflows_tools_n8n.pdf] | [Week 3 Session 2 slides] |
| [w4_s1_images_voice_approvals.pdf] | [Week 4 Session 1 slides] |
| [w5_s1_embeddings.pdf] | [Week 5 Session 1 slides] |
| [w5_s2_rag_no_framework.pdf] | [Week 5 Session 2 slides] |

15 documents in total, which become 138 chunks.

## Setup and run

1. Install [uv](https://docs.astral.sh/uv/) and clone the repo.
2. Install the packages (the first install is large because of PyTorch):

       uv sync

3. Copy `.env.example` to `.env` and set your Groq key (free from console.groq.com):

       GROQ_API_KEY=your_key_here

4. Ask a question:

       uv run ask.py "What is the late work policy?"

The first run downloads the embedding model (about 90 MB). The index is saved in `index/`
and committed, and it is rebuilt automatically if a document or a setting changes.

Other commands:

    uv run index.py                                  # rebuild the index by hand
    uv run ask.py "your question" --hits-only        # show retrieved chunks and scores, no LLM

## Output format

`ask.py` prints structured JSON on standard output. Logs go to standard error.

    {
  "answer": "Late work is allowed for 48 hours with a 10% penalty; after that, the work receives zero points.",
  "citations": [
    {
      "source": "Assignment_03_One_Idea_Three_Posts.pdf",
      "chunk_id": "Assignment_03_One_Idea_Three_Posts.pdf#4"
    }
  ],
  "found": true
}

{
  "answer": "I don't know. That isn't in the documents.",
  "citations": [],
  "found": false
}

## How it works

Index time (once per document set):

1. **Load** `.txt`, `.md` and text `.pdf` files from `docs/`.
2. **Clean** PDF text: remove icon characters and headers or footers that repeat on most
   pages, and mark each page with `--- page N ---`.
3. **Chunk** the text with a fixed size and overlap.
4. **Embed** every chunk with `all-MiniLM-L6-v2` (free, local) and normalise the vectors.
5. **Store** the vectors in `index/vectors.npy` and the chunk text in `index/chunks.json`.

Query time (every question):

6. **Embed** only the question.
7. **Search** by cosine similarity (a dot product, because the vectors are normalised).
8. **Answer** from the top 5 chunks only. The model returns the answer and the ids of the
   chunks it used, as structured JSON.

## Settings and why

| Setting | Value | Why |
|---|---|---|
| Chunk size | 800 characters | The course starting point: enough context for a precise match. Slide pages are short, so a chunk often spans 2 or 3 slides. |
| Overlap | 150 characters | A sentence cut at a chunk edge still appears whole in the next chunk |
| Top k | 5 | Only 5 chunks go to the model, never the whole corpus |
| Embedding model | all-MiniLM-L6-v2 | Free, runs on a laptop, no API key. The same model must be used for documents and questions |
| Minimum score | 0.30 | See below |

### How I chose the minimum score

I printed the best chunk score for 5 questions the documents answer and 5 that they don't. Answerable questions scored 0.33 to 0.58 (cosine similarity 0.58, grade percentage 0.54, token 0.40, uv 0.35, late work policy 0.33). Clearly unrelated questions scored at most 0.27 (cricket 0.20, capital of France 0.13, pizza price 0.27). Course-related questions that the documents do not answer scored 0.34 to 0.41 (course cost 0.41, TA phone number 0.34), so no threshold can separate them. I set the threshold at 0.30 to block unrelated questions, and the model's own "not found" check handles the near-topic ones.

## How "I don't know" works

Three safety nets, in order:

1. **Score check.** If the best chunk scores below the minimum, the model is never called.
2. **Citation check.** Only chunk ids that were really retrieved count. The source file name
   comes from my index, not from the model, so the model cannot invent a source.
3. **Found check.** If the model says the answer is not in the context, or no valid citation
   is left, the answer becomes a refusal.

## Examples

`examples.md` has 5 questions with their answers and the cited chunk text, including one
correct refusal. I read every cited chunk and checked by hand whether it supports the answer.
Result: 3 of 4 answerable examples had citations that fully support the answer. In example 4
(pass mark) the answer is correct, but the model cited the wrong chunk (#29, certifications)
instead of #25, which contains the sentence. I left it in as an honest example of a citation
error. Two earlier questions ("What is a token?" and "What are the two halves of a RAG
pipeline?") were wrongly refused, so I replaced them with questions that retrieve correctly,
and noted this in Limitations.

## Project structure

    ask.py            entry point: question in, JSON out
    config.py         paths and settings
    load.py           read and clean text, md and pdf files
    chunker.py        fixed size chunks with overlap
    embedding.py      sentence-transformers wrapper
    index.py          build, save and check the index
    retrieve.py       cosine search over the saved vectors
    generate.py       prompt, Groq call, structured answer
    make_examples.py  writes examples.md
    docs/             the course documents
    index/            saved vectors and chunks

## Limitations

- Retrieval is not perfect: for "What is the late work policy?" the top-scoring chunk (0.33) came from a Week 3 slide, while the chunk the model cited was from the Assignment 3 brief.
- Two questions about topics the slides do cover ("What is a token?" and "What are the two halves of a RAG pipeline?") were refused. Retrieval scored the token question at 0.40, above the threshold, so the refusal came from the model's own check. I did not find the exact cause. It is likely that the chunk did not state a clear definition.
- Footers on slide decks are mostly removed, but one can stay glued to a code line.

## What I learned

- Printing retrieval scores before any model call showed me that a score threshold can block unrelated questions but not near-topic ones.
- A citation has to be checked by reading the chunk, because the top-ranked chunk is not always the one that answers the question.

## Security

`.env` is never committed. The Groq key is read from the environment only.