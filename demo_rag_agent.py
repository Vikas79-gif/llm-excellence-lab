#!/usr/bin/env python3
"""
Demo RAG Agent - Works locally with sentence-transformers + FAISS
No external servers or API keys required!
"""
import os
import sys
import json
import pickle
from pathlib import Path
from typing import List, Dict, Any

# Try to import required libraries
try:
    import numpy as np
    from sentence_transformers import SentenceTransformer
    import faiss
    LIBRARIES_AVAILABLE = True
except ImportError:
    LIBRARIES_AVAILABLE = False
    print("[WARN] Libraries not fully installed. Running in mock mode.")

# Sample knowledge base (simulating documents)
SAMPLE_DOCUMENTS = [
    {
        "id": "doc_1",
        "title": "Introduction to RAG",
        "content": "Retrieval-Augmented Generation (RAG) is a technique that enhances large language models by retrieving relevant documents from a knowledge base before generating responses. This allows the model to access up-to-date information and reduce hallucinations."
    },
    {
        "id": "doc_2",
        "title": "Vector Databases",
        "content": "Vector databases like FAISS, Chroma, Pinecone, and Qdrant store embeddings (vector representations) of text. They enable fast similarity search to find the most relevant documents for a given query."
    },
    {
        "id": "doc_3",
        "title": "Embedding Models",
        "content": "Sentence transformers like all-MiniLM-L6-v2, all-mpnet-base-v2, and e5-large convert text into dense vectors. These embeddings capture semantic meaning, allowing semantic search beyond keyword matching."
    },
    {
        "id": "doc_4",
        "title": "RAG Pipeline",
        "content": "A typical RAG pipeline consists of: 1) Document ingestion and chunking, 2) Embedding generation, 3) Vector storage, 4) Query embedding, 5) Similarity search, 6) Context retrieval, 7) Response generation with retrieved context."
    },
    {
        "id": "doc_5",
        "title": "Advanced RAG Techniques",
        "content": "Advanced techniques include: Hybrid search (keyword + semantic), Re-ranking with cross-encoders, Query expansion, Multi-hop retrieval, and Agentic RAG where agents decide what to retrieve."
    },
    {
        "id": "doc_6",
        "title": "Local RAG with Ollama",
        "content": "Local RAG systems can run entirely on your machine using Ollama for LLM inference and local vector databases like Chroma or FAISS. This provides privacy and no API costs."
    }
]

class LocalRAGDemo:
    """A fully local RAG implementation using sentence-transformers + FAISS"""

    def __init__(self, model_name="all-MiniLM-L6-v2"):
        self.model_name = model_name
        self.embedder = None
        self.index = None
        self.documents = SAMPLE_DOCUMENTS
        self.embeddings = None

    def initialize(self):
        """Initialize the embedder and build FAISS index"""
        if not LIBRARIES_AVAILABLE:
            print("[MOCK] Initializing embedder and FAISS index...")
            print("[MOCK] Ready with 6 sample documents")
            return

        print(f"[INFO] Loading embedding model: {self.model_name}...")
        self.embedder = SentenceTransformer(self.model_name)

        print("[INFO] Encoding documents...")
        texts = [f"{doc['title']}. {doc['content']}" for doc in self.documents]
        self.embeddings = self.embedder.encode(texts, show_progress_bar=True)

        # Build FAISS index
        print("[INFO] Building FAISS index...")
        dimension = self.embeddings.shape[1]
        self.index = faiss.IndexFlatIP(dimension)  # Inner product for cosine similarity

        # Normalize embeddings for cosine similarity
        faiss.normalize_L2(self.embeddings)
        self.index.add(self.embeddings.astype('float32'))

        print(f"[OK] Index built with {self.index.ntotal} documents")

    def search(self, query: str, top_k: int = 3) -> List[Dict]:
        """Search for relevant documents"""
        if not LIBRARIES_AVAILABLE:
            return self._mock_search(query, top_k)

        # Encode query
        query_embedding = self.embedder.encode([query])
        faiss.normalize_L2(query_embedding)

        # Search
        scores, indices = self.index.search(query_embedding.astype('float32'), top_k)

        results = []
        for score, idx in zip(scores[0], indices[0]):
            if idx < len(self.documents):
                doc = self.documents[idx].copy()
                doc['score'] = float(score)
                results.append(doc)

        return results

    def _mock_search(self, query: str, top_k: int) -> List[Dict]:
        """Mock search based on keyword matching"""
        query_lower = query.lower()
        scored_docs = []

        for doc in self.documents:
            content_lower = f"{doc['title']} {doc['content']}".lower()
            # Simple keyword overlap scoring
            query_words = set(query_lower.split())
            content_words = set(content_lower.split())
            overlap = len(query_words & content_words)
            score = overlap / max(len(query_words), 1)
            if score > 0:
                doc_copy = doc.copy()
                doc_copy['score'] = score
                scored_docs.append(doc_copy)

        # Sort by score
        scored_docs.sort(key=lambda x: x['score'], reverse=True)
        return scored_docs[:top_k]

    def generate_answer(self, query: str, retrieved_docs: List[Dict]) -> str:
        """Generate answer using retrieved context (simulated)"""
        context = "\n\n".join([f"[{doc['title']}]\n{doc['content']}" for doc in retrieved_docs])

        # In a real app, this would call an LLM
        answer = f"""
Based on the retrieved documents, here's what I found about "{query}":

{context[:800]}...

[This is a simulated response. In a real RAG system, an LLM would synthesize
this context into a coherent answer.]
"""
        return answer

    def run_interactive(self):
        """Run interactive query loop"""
        print("\n" + "="*70)
        print("LOCAL RAG AGENT - INTERACTIVE DEMO")
        print("="*70)
        print("Ask questions about RAG, vector databases, embeddings, etc.")
        print("Type 'exit' to quit.")
        print("="*70)

        self.initialize()

        while True:
            print()
            query = input("Your question: ").strip()

            if query.lower() in ['exit', 'quit', 'q']:
                print("Goodbye!")
                break

            if not query:
                continue

            print(f"\nSearching for: '{query}'...")
            results = self.search(query, top_k=3)

            if not results:
                print("No relevant documents found.")
                continue

            print(f"\nRetrieved {len(results)} relevant documents:")
            for i, doc in enumerate(results, 1):
                print(f"  {i}. {doc['title']} (score: {doc['score']:.3f})")
                print(f"     {doc['content'][:100]}...")

            print("\nGenerating answer...")
            answer = self.generate_answer(query, results)
            print(answer)

def main():
    print("="*70)
    print("LOCAL RAG AGENT DEMO")
    print("="*70)
    print("This demonstrates a RAG system running entirely locally with:")
    print("  * sentence-transformers (for embeddings)")
    print("  * FAISS (for vector similarity search)")
    print("  * No external APIs or servers required!")
    print("="*70)

    # Check if we can run full version
    if LIBRARIES_AVAILABLE:
        print("[OK] Full libraries detected - running with real embeddings")
    else:
        print("[WARN] Running in MOCK mode (install sentence-transformers, faiss-cpu for full version)")
        print("   pip install sentence-transformers faiss-cpu")

    rag = LocalRAGDemo()
    # Non-interactive mode: when stdin is not a TTY (e.g. run by a script or with EOF),
    # run a scripted set of sample queries instead of an interactive loop.
    interactive = sys.stdin.isatty()
    try:
        if interactive:
            rag.run_interactive()
    except EOFError:
        # TTY reported but no input available (e.g. tool runners, pipes) -> scripted mode
        rag.initialize()
        print("\n" + "="*70)
        print("LOCAL RAG AGENT - NON-INTERACTIVE DEMO MODE (fallback)")
        print("="*70)
        for query in ["What is RAG?", "How do vector databases work?", "Explain embedding models"]:
            print(f"\nQuery: {query}")
            results = rag.search(query, top_k=2)
            for i, doc in enumerate(results, 1):
                print(f"  {i}. {doc['title']} (score: {doc['score']:.3f})")
            print("  " + rag.generate_answer(query, results)[:300].replace("\n", "\n  ") + " ")
        print("\n[OK] Non-interactive RAG demo complete.")

if __name__ == "__main__":
    main()