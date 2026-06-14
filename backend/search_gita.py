import chromadb
from pathlib import Path
from sentence_transformers import SentenceTransformer


BASE_DIR = Path(__file__).resolve().parent
CHROMA_DB_PATH = BASE_DIR / "chroma_db"

print("Loading model...")

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

client = chromadb.PersistentClient(
    path=str(CHROMA_DB_PATH)
)

collection = client.get_collection(
    name="bhagavad_gita"
)

def search_gita(query, n_results=3):

    query_embedding = model.encode(
        query
    ).tolist()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results
    )

    output = []

    for i in range(
        len(results["documents"][0])
    ):

        output.append({
            "reference":
                results["metadatas"][0][i]["reference"],
            "content":
                results["documents"][0][i]
        })

    return output
