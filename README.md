# Sahzade AI RAG + Local LLM Answering V6

A local Retrieval-Augmented Generation experiment that retrieves relevant document chunks and sends them as context to a local LLM running with MLX-LM on Apple Silicon.

This project is part of the Sahzade AI development roadmap. The goal of V6 is to connect a custom document retrieval pipeline with a local language model and evaluate whether the model can answer questions using retrieved document context.

---

## Project Overview

This project implements a simple local RAG + LLM answering system.

The pipeline follows this structure:

```text
User Question
     ↓
Document Chunk Retrieval
     ↓
Top Relevant Chunks
     ↓
RAG Prompt Construction
     ↓
Local LLM Generation
     ↓
Final Answer
```

Unlike a normal chatbot, the model is not expected to answer only from its internal knowledge. Instead, the system retrieves relevant text chunks from a local document and passes them into the prompt as external context.

---

## Main Goal

The main goal of this project is to understand and implement the core connection between:

```text
Retrieval + Prompting + Local LLM Answering
```

This version focuses on learning the mechanics of RAG before moving to larger systems such as embedding-based search, vector databases, APIs, and user-facing interfaces.

---

## What This Project Demonstrates

This repository demonstrates:

* Loading a local text document
* Splitting the document into overlapping chunks
* Building a simple keyword-based vector index
* Retrieving relevant chunks using cosine similarity
* Filtering low-score retrieval results
* Creating a context-aware RAG prompt
* Running a local LLM with MLX-LM
* Generating answers from retrieved context
* Saving question-answer logs in JSONL format
* Testing both answerable and unanswerable questions

---

## Tech Stack

* Python
* MLX-LM
* Apple Silicon local inference
* JSON / JSONL
* Custom retrieval logic
* Keyword frequency vectors
* Cosine similarity
* Local document-based question answering

---

## Project Structure

```text
sahzade-ai-rag-llm-answering-v6/
│
├── data/
│   ├── documents/
│   │   └── sample_document.txt
│   ├── chunks/
│   │   └── chunks.jsonl
│   └── index/
│       └── vector_index.json
│
├── rag_core/
│   ├── config.py
│   ├── document_loader.py
│   ├── chunker.py
│   └── retriever.py
│
├── llm_core/
│   ├── model_service.py
│   ├── rag_prompt.py
│   └── rag_llm_chat.py
│
├── scripts/
│   ├── build_index.sh
│   └── run_rag_llm_chat.sh
│
├── tests/
│   └── test_questions.txt
│
├── outputs/
│   └── .gitkeep
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

## How It Works

### 1. Document Loading

The system loads a local text document from:

```text
data/documents/sample_document.txt
```

This document acts as the knowledge source for the RAG system.

---

### 2. Chunking

The document is divided into overlapping chunks.

Chunking helps the system send only relevant parts of the document to the model instead of passing the entire file every time.

Example configuration:

```python
CHUNK_SIZE = 800
CHUNK_OVERLAP = 120
TOP_K = 3
MIN_RETRIEVAL_SCORE = 0.05
```

---

### 3. Vector Index Creation

Each chunk is converted into a simple keyword-frequency vector.

The current version uses:

```text
tokenization → word counting → vector comparison
```

This is intentionally simple and transparent for learning purposes.

---

### 4. Retrieval

When the user asks a question, the system converts the question into a vector and compares it with every chunk vector using cosine similarity.

The highest-scoring chunks are selected and passed into the RAG prompt.

Low-score chunks are filtered out using:

```python
MIN_RETRIEVAL_SCORE = 0.05
```

This prevents unrelated chunks from being sent to the model.

---

### 5. RAG Prompt Construction

The retrieved chunks are inserted into a prompt.

The prompt instructs the model to answer only using the provided context.

The system also handles cases where no relevant context is found.

---

### 6. Local LLM Answering

The final prompt is sent to a local LLM using MLX-LM.

Current model:

```text
mlx-community/Meta-Llama-3.1-8B-Instruct-4bit
```

The model runs locally on Apple Silicon.

---

## Installation

Clone the repository:

```bash
git clone <your-repo-url>
cd sahzade-ai-rag-llm-answering-v6
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Make scripts executable:

```bash
chmod +x scripts/build_index.sh
chmod +x scripts/run_rag_llm_chat.sh
```

---

## Requirements

Example `requirements.txt`:

```text
mlx
mlx-lm
huggingface-hub
numpy
tqdm
```

---

## Usage

First, build the RAG index:

```bash
./scripts/build_index.sh
```

Then start the RAG + LLM chat:

```bash
./scripts/run_rag_llm_chat.sh
```

Example question:

```text
Şahzadə Mustafayev haralıdır?
```

To stop the chat:

```text
q
```

---

## Example Retrieval Output

```text
Question: Şahzadə Mustafayev haralıdır?

Retrieved chunks:
-------------------------
Chunk ID: 1
Score: 0.4842
```

The retriever successfully finds the document chunk containing the relevant answer.

---

## Example Answer Output

```text
Question:
Şahzadə Mustafayev haralıdır?

Answer:
Şəkidəndir.
```

Another example:

```text
Question:
Şahzadə Mustafayev hansı sahələrlə maraqlanır?

Answer:
Süni intellekt, yerli LLM sistemləri, RAG, fine-tuning, FastAPI və macOS tətbiqləri.
```

---

## Evaluation

The system was tested with both answerable and unanswerable questions.

| Question                                       | Expected Behavior         | Result |
| ---------------------------------------------- | ------------------------- | ------ |
| Şahzadə Mustafayev haralıdır?                  | Answer from document      | Passed |
| Şahzadə Mustafayev kimdir?                     | Summarize document facts  | Passed |
| Şahzadə Mustafayev hansı sahələrlə maraqlanır? | Retrieve interests        | Passed |
| Şahzadə Mustafayev RAG ilə maraqlanır?         | Yes/no from context       | Passed |
| Şahzadənin əsas layihə xətti necə adlanır?     | Retrieve project name     | Passed |
| Şahzadə hansı universitetdə oxuyur?            | Say information not found | Passed |
| Şahzadənin GPA balı neçədir?                   | Say information not found | Passed |

---

## Output Logging

Generated answers can be saved into:

```text
outputs/rag_llm_results.jsonl
```

Each JSONL record contains:

* timestamp
* user question
* generated answer
* retrieved chunks
* retrieval scores

The log file is ignored by Git because it may contain local test outputs.

---

## Design Decisions

### Why keyword retrieval?

This project uses keyword-frequency retrieval instead of neural embeddings because the goal of V6 is to clearly understand the full RAG pipeline before adding heavier tools.

This makes the retrieval process easier to inspect and debug.

### Why local LLM?

The project uses a local LLM to explore private, offline AI workflows on Apple Silicon.

This is useful for learning local inference, prompt control, and document-grounded answering.

### Why JSONL logging?

JSONL is simple and useful for later evaluation, feedback analysis, and dataset generation.

---

## Current Limitations

This project is an experimental learning project, not a production RAG system.

Current limitations:

* Retrieval uses keyword frequency instead of semantic embeddings
* The local LLM may sometimes repeat or over-generate
* Some answers may require prompt tuning
* The document set is small
* There is no FastAPI backend in this version
* There is no web or macOS interface in this version
* No vector database is used yet
* No neural embedding model is used yet

These limitations are intentionally documented because the project focuses on building the core RAG + LLM connection step by step.

---

## Future Improvements

Possible next improvements:

* Add embedding-based retrieval
* Add FAISS or ChromaDB
* Add multi-document retrieval
* Add source citation in final answers
* Add FastAPI endpoint
* Add browser or macOS chat interface
* Add document upload support
* Add answer quality evaluation
* Add feedback-based scoring
* Compare keyword retrieval with embedding retrieval
* Improve prompt stability
* Add automated test runner for `tests/test_questions.txt`

---

## Learning Outcomes

Through this project, I practiced:

* Building a RAG pipeline from scratch
* Designing a chunking strategy
* Implementing cosine similarity retrieval
* Filtering weak retrieval results
* Constructing RAG prompts
* Running local LLM inference with MLX-LM
* Debugging local generation behavior
* Logging model outputs for later evaluation
* Separating retrieval logic from generation logic
* Documenting limitations honestly

---

## Sahzade AI Roadmap Context

This project is part of a step-by-step AI assistant development roadmap.

Completed stages:

```text
V1 — LoRA Fine-Tuning Experiment
V2 — Local Chat API with FastAPI
V3 — Browser-Based Chat UI
V4 — Feedback Evaluator
V5 — Basic RAG Document Chat
V6 — RAG + Local LLM Answering
```

V6 connects retrieval with generation and becomes the first version where the local LLM answers using retrieved document context.

---

## Privacy Note

The sample document is only a small internal test document for experimenting with RAG behavior.

It should not be treated as a real personal database.

For public repositories, sensitive private information should not be included.

---

## Author

Created by Şahzadə Mustafayev as part of the Sahzade AI local assistant development roadmap.
