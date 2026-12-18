# Examples

Each answer comes from `uv run ask.py`. The cited chunk text is copied from the index,
and the citation check below each example was done by hand.

## 1. What is cosine similarity?

**Answer:** Cosine similarity is a measure of the angle between two vectors, calculated as the dot product of the vectors divided by the product of their magnitudes: cos(a, b) = a · b / (|a| × |b|). When vectors are normalized to length 1, cosine similarity becomes a plain dot product. It ranges from 1.0 (same direction, same meaning) to 0.0 (unrelated) and can be negative if the vectors point in opposite directions.

**Found:** yes

**Cited chunks:**

- `w5_s1_embeddings.pdf#2` (file: w5_s1_embeddings.pdf)

  > imensions. Real embeddings use hundreds.
  > 
  > --- page 7 ---
  > An embedding is a list of numbers
  > 384
  > numbers per sentence from all MiniLM L6 v2, the free model we use today.
  > "money back"  →  [ 0.021, -0.087, 0.134, 0.006, -0.051, … 379 more ]
  > Same length for a word or a page. The numbers are not readable on their own; only distances between them mean something.
  > 
  > --- page 8 ---
  > Cosine similarity: the angle between two vectors
  > cos(a, b) = a · b / ( |a| × |b| )
  > 1.0 Same direction. Same meaning.
  > 0.0 Unrelated.
  > < 0 Pointing away. Rare with text models.
  > shortcut Normalize every vector to length 1 first, and cosine becomes a plain dot product.
  > 
  > --- page 9 ---
  > Cosine similarity in one line of NumPy
  > cosine.py
  > 1
  > 2
  > 3
  > 4
  > 5
  > 6
  > 7
  > 8
  > 9
  > 10
  > 11
  > import numpy as np
  > def cosine(a, b):
  >     return a @ b / (np.linalg.norm(

- `w5_s1_embeddings.pdf#3` (file: w5_s1_embeddings.pdf)

  > ---
  > Cosine similarity in one line of NumPy
  > cosine.py
  > 1
  > 2
  > 3
  > 4
  > 5
  > 6
  > 7
  > 8
  > 9
  > 10
  > 11
  > import numpy as np
  > def cosine(a, b):
  >     return a @ b / (np.linalg.norm(a) * np.linalg.norm(b))
  > a = np.array([0.9, 0.1, 0.3])
  > b = np.array([0.8, 0.2, 0.4])
  > c = np.array([-0.2, 0.9, 0.0])
  > print(cosine(a, b))  # 0.98, nearly the same direction
  > print(cosine(a, c))  # -0.10, unrelated
  > 
  > --- page 10 ---
  > Real embeddings with sentence transformers
  > embed.py
  > 1
  > 2
  > 3
  > 4
  > 5
  > 6
  > 7
  > 8
  > 9
  > 10
  > 11
  > from sentence_transformers import SentenceTransformer
  > model = SentenceTransformer("all-MiniLM-L6-v2")  # free, runs on a laptop
  > docs = ["Refunds are issued within 14 days of purchase.",
  >         "We ship to all cities in Pakistan.",
  >         "Our office is closed on Sundays."]
  > doc_vecs = model.encode(docs, normalize_embeddings=True)
  > q = model.enco

**Citation check (write yes or no after reading the chunk):** Yes

## 2. What percentage of the grade do the projects make up?

**Answer:** The projects account for 60% of the overall grade.

**Found:** yes

**Cited chunks:**

- `IEC_Agentic_AI_Developer_Course_Outline_New.pdf#25` (file: IEC_Agentic_AI_Developer_Course_Outline_New.pdf)

  > on the same test set; memory of a case history; MCP tools
  > for dataset lookup.
  > Must cover: data licence check, bias across patient groups, and why a human stays in the loop.
  > Every project ships with: a public repo, a README (problem, architecture diagram, how to run, eval results,
  > cost per run), and a 2 minute demo video.
  > 
  > --- page 12 ---
  > 08 Assessment and grading
  > Projects make up 60% of the grade, because the portfolio is the point of the course. The pass mark is 60%. A
  > completion certificate requires all five projects to be submitted and all six free certifications to be earned.
  > Component Weight Notes
  > Weekly assignments 1 to 14 30% The best 12 of 14 count; mostly checked by the TAʼs test
  > script
  > Projects 1 to 4 40% 10% each
  > Capstone, Project 5 20% Includes the demo
  > Midterm quiz, attendance

**Citation check (write yes or no after reading the chunk):** Yes

## 3. What is the late work policy?

**Answer:** Late work is allowed for 48 hours with a 10% penalty; after that, the work receives zero points.

**Found:** yes

**Cited chunks:**

- `Assignment_03_One_Idea_Three_Posts.pdf#4` (file: Assignment_03_One_Idea_Three_Posts.pdf)

  > s 0 points, however good the rest is. Same
  > rule every week. Late work: 48 hours of grace at 10% off, then zero.
  > 06 Stretch goal · Track B
  > Add a reviewer step that scores each draft against a short checklist and rewrites any draft below your
  > threshold. Show one rewrite in your screenshots.
  > 07 Common mistakes
  > Asking for three posts as plain text Use a structured output parser, or you can't send each draft to its own
  > place next week.
  > Trusting the model on length Models miscount characters. Check the X draft in code or with an IF node.
  > A key pasted into an HTTP node It ends up in the export. Use n8n credentials instead.
  > Using a coding agent is allowed and encouraged. You must be able to explain every line you submit: the TA may ask.

**Citation check (write yes or no after reading the chunk):** Yes

## 4. What is the pass mark for the course?

**Answer:** The pass mark for the course is 60%.

**Found:** yes

**Cited chunks:**

- `IEC_Agentic_AI_Developer_Course_Outline_New.pdf#29` (file: IEC_Agentic_AI_Developer_Course_Outline_New.pdf)

  > Attendance: a QR code form at the start of each session.
  > 10 Required free certifications
  > All six certifications are mandatory and must be earned to receive the course completion certificate. Each one
  > is timed to match the phase that teaches the same material, and is due by the end of the weeks shown.
  > Students submit the certificate link or a screenshot on Google Classroom, and the TA checks it off. They come
  > from the IEC outline and also strengthen students' CVs. Check that each is still free before Week 1.
  > When Certification Issuer
  > Week 0 to 2 Python Kaggle Learn
  > Weeks 2 to 4 LLM Course Hugging Face
  > Weeks 5 to 7 Building with the Claude API Anthropic Academy
  > Weeks 8 to 10 AI Agents Course Hugging Face
  > Weeks 11 to 12 Introduction to Model Context Protocol Anthropic Academy
  > Weeks 3 to 4 or

**Citation check (write yes or no after reading the chunk):** No. The answer (60%) is correct, but the cited chunk #29 covers certifications and does not mention the pass mark. The sentence "The pass mark is 60%" is in chunk #25, which was retrieved but not cited.

## 5. How much does the course cost?

**Answer:** I don't know. That isn't in the documents.

**Found:** no (correct refusal)

**Cited chunks:** none

**Citation check (write yes or no after reading the chunk):** n/a (correct refusal)
