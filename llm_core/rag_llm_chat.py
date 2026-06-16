
from pathlib import Path
import sys 
import json
from datetime import datetime
import re


BASE_DIR = Path(__file__).resolve().parents[1]
RAG_CORE_DIR = BASE_DIR / "rag_core"
LLM_CORE_DIR = BASE_DIR / "llm_core"

sys.path.append(str(RAG_CORE_DIR))
sys.path.append(str(LLM_CORE_DIR))

from config import RAG_LLM_RESULTS_PATH
from retriever import retrieve_top_chunks
from rag_prompt import build_rag_prompt
from model_service import generate_llm_answer



def clean_rag_answer(rag_answer):
    answer = rag_answer.replace("�", '').strip()

    stop_markers = [
        "\nSUAL:",
        "\nCAVAB:",
        "\nQUESTION:",
        "\nANSWER:",
        "\nCONTEXT:",
        "\nUSER QUESTION:",
        "\nFINAL ANSWER:"
    ]

    for marker in stop_markers:
        if marker in answer:
            answer = answer.split(marker)[0].strip()

    sentences = re.split(r"(?<=[.!?])\s+", answer)

    clean_sentences = []
    seen = set()

    for sentence in sentences:
        sentence = sentence.strip()

        if not sentence:
            continue

        key = sentence.lower()

        if key in seen:
            break

        clean_sentences.append(sentence)
        seen.add(key)

        if len(clean_sentences) == 1:
            break

    cleaned = ' '.join(clean_sentences).strip()

    if cleaned and cleaned[-1] not in ".!?":
        cleaned += '.'


    return cleaned



def save_result(question, answer, retrieved_chunks):
    RAG_LLM_RESULTS_PATH.parent.mkdir(parents=True, exist_ok=True)

    result_data = {
        'time': datetime.now().isoformat(),
        'question': question,
        'answer': answer,
        'retrieved_chunks': [
            {
                'chunk_id': chunk['chunk_id'],
                'score': chunk['score'],
                'text': chunk['text']
            }
            for chunk in retrieved_chunks
        ]
    }

    with open(RAG_LLM_RESULTS_PATH, 'a', encoding='utf-8') as file:
        file.write(json.dumps(result_data, ensure_ascii=False) + '\n')




def ask_rag_llm(question):
    retrieved_chunks = retrieve_top_chunks(question)

    prompt = build_rag_prompt(question, retrieved_chunks)

    rag_answer = generate_llm_answer(prompt)

    answer = clean_rag_answer(rag_answer)

    save_result(question, answer, retrieved_chunks)

    return answer, retrieved_chunks


def run_chat():
    print("Sahzade AI RAG + Local LLM Answering V6")
    print("--------------------------------------")
    print("Type your question.")
    print("Type 'q' to quit.\n")

    while True:
        question = input("Question: ").strip()

        if question.lower() == "q":
            print("RAG LLM chat stopped.")
            break

        if not question:
            continue

        answer, retrieved_chunks = ask_rag_llm(question)

        print("\nAnswer:")
        print(answer)

        print("\nRetrieved chunks:")
        for chunk in retrieved_chunks:
            print("-------------------------")
            print(f"Chunk ID: {chunk['chunk_id']}")
            print(f"Score: {round(chunk['score'], 4)}")

        print("\n")


if __name__ == "__main__":
    run_chat()