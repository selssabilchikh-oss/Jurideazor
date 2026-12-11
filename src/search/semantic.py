# src/search/semantic.py
import json, numpy as np, faiss
from pathlib import Path
from sentence_transformers import SentenceTransformer

BASE = Path(__file__).resolve().parents[2]
arts = json.load(open(BASE / "data/processed/articles.json", encoding="utf-8"))
model = SentenceTransformer("BAAI/bge-m3", local_files_only=True, model_kwargs={"use_safetensors": False})
model.max_seq_length = 512

# encode once, reuse the saved file, recompute if it doesn't match the articles
EMB = BASE / "data/processed/emb.npy"
emb = np.load(EMB) if EMB.exists() else None

if emb is None or len(emb) != len(arts):
    if emb is not None:
        print(f"emb.npy has {len(emb)} vectors but there are {len(arts)} articles: recomputing")
    emb = model.encode([a["contenu"] for a in arts],
                       normalize_embeddings=True, batch_size=8,
                       show_progress_bar=True).astype("float32")
    np.save(EMB, emb)

index = faiss.IndexFlatIP(emb.shape[1])   # inner product = cosine
index.add(emb)

THRESHOLD = 0.53   # seuil provisoire retenu après évaluation sur questions.json
#THRESHOLD = 0.606   # calibré sur C01 - C10 (eval/calibration.json)

def search(question, k=5, seuil=True):
    q = model.encode([question], normalize_embeddings=True).astype("float32")
    scores, ids = index.search(q, k)
    if seuil and scores[0][0] < THRESHOLD:
        return []                          # refusal: out of corpus                          # refusal: out of corpus
    return [(arts[i]["texte"], arts[i]["numero"], float(s))
            for i, s in zip(ids[0], scores[0])]

if __name__ == "__main__":
    for r in search("Quelle est la durée de ... ?"):
        print(r)