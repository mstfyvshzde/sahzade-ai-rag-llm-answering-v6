#!/bin/bash

set -e

echo "Building RAG index..."

python3 rag_core/chunker.py
python3 rag_core/retriever.py

echo "RAG index build completed."