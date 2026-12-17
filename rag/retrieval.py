import json
from pathlib import Path
import numpy as np
from rag.document_loader import extract_document
from rag.chunking import create_chunks
from rag.embeddings import create_embeddings, embed_query

DATA_DIR = Path(__file__).resolve().parents[1] / "data"
INDEX_PATH = DATA_DIR / "vector_store.json"


def build_index(document_path):
    items = extract_document(document_path)
    chunks = create_chunks(items)
    if not chunks:
        raise ValueError("No readable text was extracted from this document.")

    vectors = create_embeddings([chunk["text"] for chunk in chunks])
    source = Path(document_path).name

    records = []
    for chunk, vector in zip(chunks, vectors):
        records.append({
            "text": chunk["text"],
            "section": chunk["section"],
            "source": source,
            "embedding": vector,
        })

    DATA_DIR.mkdir(exist_ok=True)
    INDEX_PATH.write_text(json.dumps(records, ensure_ascii=False), encoding="utf-8")
    return len(records)


def search_documents(query, top_k=3):
    if not INDEX_PATH.exists():
        return []

    records = json.loads(INDEX_PATH.read_text(encoding="utf-8"))
    if not records:
        return []

    query_vector = np.array(embed_query(query), dtype=np.float32)
    matrix = np.array([item["embedding"] for item in records], dtype=np.float32)

    scores = matrix @ query_vector
    best_indices = np.argsort(scores)[::-1][:top_k]

    results = []
    for index in best_indices:
        score = float(scores[index])
        if score < 0.25:
            continue
        result = dict(records[int(index)])
        result["score"] = score
        result.pop("embedding", None)
        results.append(result)

    return results