import json
import math
import re
from collections import Counter

from config import (
    CHUNKS_PATH,
    VECTOR_INDEX_PATH,
    TOP_K,
    MIN_RETRIEVAL_SCORE
)


def tokenize(text):
    text = text.lower()

    tokens = re.findall(
        r"[a-zA-ZəöüğışçıƏÖÜĞIİŞÇ0-9-]+", # Nokta, virgül, tırnak gibi işaretleri almaz. Yani metni temiz kelimelere böler.
        text
    )

    return tokens



def create_vector(text):
    tokens = tokenize(text)

    vector = Counter(tokens) # listedeki kelimeleri sayar

# Counter({
#   "sahzade": 2,
#   "ai": 1,
#   "rag": 1
# })

    return dict(vector)




def cosine_similarity(vector_a, vector_b):
    common_words = set(vector_a.keys()) & set (vector_b.keys())

    dot_product = 0

    for word in common_words:
        dot_product += vector_a[word] * vector_b[word]

    norm_a = math.sqrt(
        sum(value ** 2 for value in vector_a.values())
    )

    norm_b = math.sqrt(
        sum(value ** 2 for value in vector_b.values())
    )

    if norm_a == 0 or norm_b == 0:
        return 0.0
    
    return dot_product / (norm_a * norm_b)

# vector_a = {
#   "menim": 1,
#   "adim": 1,
#   "nedir?": 1
# }

# vector_b = {
#   "menim": 1,
#   "adim": 1,
#   "sahzadedir": 1
# }

# 1) ortak kelimeler
# test
# parolu

# 2) ortak kelimeelrden skor cikar (ortak kelime çoksa skor artar.)
# menim > 1 * 1 = 1
# adim > 1 * 1 = 1
# dot_product = 2

# 3) norm_a ve norm_b
# Bunlar metinlerin “büyüklüğünü” hesaplar.
# Neden? Çünkü uzun chunk içinde çok kelime olabilir. Uzun diye haksız avantaj almasın.

# 4) final skor
# 0'a yakın -> alakasız
# 1'e yakın -> çok alakalı

# Soru:
# Layihənin test parolu nədir?
# Chunk 1:
# Layihənin test parolu ALFA-27-dir.
# Ortak kelimeler:
# layihənin, test, parolu
# Skor yüksek çıkar ✅
# Chunk 2:
# Şahzadə Şəkidəndir.
# Ortak kelime az veya yok.
# Skor düşük çıkar.



def load_chunks():
    chunks = []

    if not CHUNKS_PATH.exists():
        raise FileNotFoundError(f'chunks file not found: {CHUNKS_PATH}')
    
    with open(CHUNKS_PATH, 'r', encoding='utf-8') as file:
        for line_num, line in enumerate(file, start=1):
            line = line.strip()

            if not line:
                continue

            try:
                chunk = json.loads(line)
                chunks.append(chunk)

            except json.JSONDecodeError:
                print(f'skipped invlaid JSON at line {line_num}')

    return chunks


def build_vector_index():
    chunks = load_chunks()

    index_items = []

    for chunk in chunks:
        chunk_text = chunk['text']
        vector = create_vector(chunk_text)

        index_items.append({
            'chunk_id': chunk['chunk_id'],
            'text': chunk_text,
            'vector': vector
        })

    return index_items
# Diyelim chunk şu:
# chunk = {
#     "chunk_id": 1,
#     "text": "Şahzadə Şəkidəndir"
# }

# Bu satır metni alır:
# chunk_text = chunk['text']
# Sonuç:
# "Şahzadə Şəkidəndir"
# Bu satır metni vektöre çevirir:
# vector = create_vector(chunk_text)
# Sonuç:
# {
#     "şahzadə": 1,
#     "şəkidəndir": 1
# }

# Sonra bunları index’e ekler:
# {
#     "chunk_id": 1,
#     "text": "Şahzadə Şəkidəndir",
#     "vector": {
#         "şahzadə": 1,
#         "şəkidəndir": 1
#     }
# }


def save_vector_index(index_items):
    VECTOR_INDEX_PATH.parent.mkdir(parents=True, exist_ok=True)

    with open(VECTOR_INDEX_PATH, 'w', encoding='utf-8') as file:
        json.dump(index_items, file, ensure_ascii=False, indent=2)



def load_vetor_index():
    if not VECTOR_INDEX_PATH.exists():
        raise FileNotFoundError(f'vector index not found: {VECTOR_INDEX_PATH}')
    
    with open(VECTOR_INDEX_PATH, 'r', encoding='utf-8') as file:
        index_items = json.load(file)

    return index_items




def retrieve_top_chunks(question, top_k=TOP_K):
    index_items = load_vetor_index()

    question_vector = create_vector(question)

    scored_chunks = []

    for item in index_items:
        score = cosine_similarity(question_vector, item['vector'])

        scored_chunks.append({
            'chunk_id': item['chunk_id'],
            'text': item['text'],
            'score': score
        })

    scored_chunks.sort(
        key = lambda item: item['score'],
        reverse=True
    )

    filtered_chunks = [
        chunk for chunk in scored_chunks
        if chunk['score'] >= MIN_RETRIEVAL_SCORE
    ]

    return filtered_chunks[:top_k]




def main():
    index_items = build_vector_index()
    save_vector_index(index_items)
    
    print("Vector index built successfully.")
    print(f"Chunks indexed: {len(index_items)}")
    print(f"Saved to: {VECTOR_INDEX_PATH}")

    print("\nTest retrieval:")

    test_question = "Şahzadə Mustafayev haralıdır?"
    results = retrieve_top_chunks(test_question)

    print(f"Question: {test_question}")

    for result in results:
        print("\n-------------------------")
        print(f"Chunk ID: {result['chunk_id']}")
        print(f"Score: {round(result['score'], 4)}")
        print(result["text"])


if __name__ == "__main__":
    main()


