from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[1]

DATA_DIR = BASE_DIR / "data"

DOCUMENTS_DIR = DATA_DIR / "documents"
CHUNKS_DIR = DATA_DIR / "chunks"
INDEX_DIR = DATA_DIR / "index"

OUTPUTS_DIR = BASE_DIR / "outputs"


DOCUMENT_PATH = DOCUMENTS_DIR / "sample_document.txt"

CHUNKS_PATH = CHUNKS_DIR / "chunks.jsonl"

VECTOR_INDEX_PATH = INDEX_DIR / "vector_index.json"

RAG_LLM_RESULTS_PATH = OUTPUTS_DIR / "rag_llm_results.jsonl"


CHUNK_SIZE = 800
CHUNK_OVERLAP = 120
TOP_K = 3
MIN_RETRIEVAL_SCORE = 0.05


MODEL_NAME = "mlx-community/Meta-Llama-3.1-8B-Instruct-4bit"
MAX_TOKENS = 35