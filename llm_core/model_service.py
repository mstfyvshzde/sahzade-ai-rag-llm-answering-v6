from pathlib import Path
import sys

from mlx_lm import load, generate

BASE_DIR = Path(__file__).resolve().parents[1]
RAG_CORE_DIR = BASE_DIR / "rag_core"

sys.path.append(str(RAG_CORE_DIR))
# rag_core klasörünü de import arama yerlerine ekle
# Yani Python normalde llm_core/model_service.py içindeyken rag_core/config.py dosyasını bulamıyordu.

from config import MODEL_NAME, MAX_TOKENS



model = None
tokenizer = None


def load_model():
    global model, tokenizer

    if model is None or tokenizer is None:
        print("Loading local LLM...")
        model, tokenizer = load(MODEL_NAME)
        print("Local LLM loaded successfully.")


def generate_llm_answer(prompt):
    load_model()

    response = generate(
        model,
        tokenizer,
        prompt=prompt,
        max_tokens = MAX_TOKENS,
        verbose=False # Ekstra terminal çıktısını kapatır.
    )

    return response.strip()


def main():
    test_prompt = """
You are Sahzade AI.

Answer shortly.

Question:
Who are you ?

Answer:
"""

    answer = generate_llm_answer(test_prompt)

    print("Test answer:")
    print(answer)


if __name__ == "__main__":
    main()