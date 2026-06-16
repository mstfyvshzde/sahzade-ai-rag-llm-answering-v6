
import json

from config import (
    CHUNKS_PATH,
    CHUNK_SIZE,
    CHUNK_OVERLAP
)

from document_loader import load_document



def split_text_into_chunks(text):
    chunks = []
    start = 0
    chunk_id = 1

    while start < len(text): 
        end = start + CHUNK_SIZE

        chunk_text = text[start:end].strip()

        if chunk_text:
            chunks.append({
                'chunk_id': chunk_id,
                'text': chunk_text
            })
        
        chunk_id += 1
        start += CHUNK_SIZE - CHUNK_OVERLAP

    return chunks



def save_chunks(chunks):
    CHUNKS_PATH.parent.mkdir(parents=True, exist_ok=True)

    with open(CHUNKS_PATH, 'w', encoding='utf-8') as file:
        for chunk in chunks:
            file.write(json.dumps(chunk, ensure_ascii=False) + '\n')




def main():
    document_text = load_document()

    chunks = split_text_into_chunks(document_text)

    save_chunks(chunks)

    print("Document chunking completed.")
    print(f"Total chunks: {len(chunks)}")
    print(f"Saved to: {CHUNKS_PATH}")


if __name__ == "__main__":
    main()