def build_context(retrieved_chunks):
    if not retrieved_chunks:
        return "NO_RELEVANT_CONTEXT"

    context_parts = []

    for chunk in retrieved_chunks:
        context_parts.append(chunk["text"])

    return "\n\n".join(context_parts)


def build_rag_prompt(question, retrieved_chunks):
    context = build_context(retrieved_chunks)

    prompt = f"""
You are Sahzade AI.

Use only the CONTEXT to answer.
Answer in Azerbaijani.
Write one short complete answer.
Do not repeat words or sentences.
Do not explain.
Do not write SUAL, CAVAB, QUESTION, ANSWER, or CONTEXT.

If the context is NO_RELEVANT_CONTEXT, write exactly:
Sənəddə bu suala uyğun dəqiq məlumat tapılmadı.

CONTEXT:
{context}

QUESTION:
{question}

ANSWER:
"""

    return prompt.strip()