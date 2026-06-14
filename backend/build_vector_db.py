import json
import chromadb

from sentence_transformers import SentenceTransformer

print("Loading embedding model...")
model = SentenceTransformer("all-MiniLM-L6-v2")

client = chromadb.PersistentClient(path="./chroma_db")

# Delete old collection if exists
try:
    client.delete_collection("bhagavad_gita")
except:
    pass

collection = client.get_or_create_collection(
    name="bhagavad_gita"
)

with open(
    "data/bg_parsed.json",
    "r",
    encoding="utf-8"
) as file:
    verses = json.load(file)

print(f"Loaded {len(verses)} verses")


def chunk_text(text, chunk_size=800, overlap=150):

    chunks = []

    start = 0

    while start < len(text):

        end = start + chunk_size

        chunks.append(
            text[start:end]
        )

        start += chunk_size - overlap

    return chunks


documents = []
metadatas = []
ids = []

counter = 0

for verse in verses:

    full_text = (
        verse.get("translation", "")
        + "\n\n"
        + verse.get("purport", "")
    )

    chunks = chunk_text(full_text)

    for chunk_num, chunk in enumerate(chunks):

        documents.append(chunk)

        metadatas.append({
            "reference": verse["reference"],
            "chapter": str(
                verse["chapter_number"]
            ),
            "verse": str(
                verse["verse_number"]
            ),
            "chunk": chunk_num
        })

        ids.append(
            f"{verse['reference']}_{chunk_num}"
        )

        counter += 1

print(f"Total Chunks: {counter}")

print("Creating embeddings...")

embeddings = model.encode(
    documents,
    show_progress_bar=True
).tolist()

print("Saving to ChromaDB...")

collection.add(
    documents=documents,
    metadatas=metadatas,
    embeddings=embeddings,
    ids=ids
)

print("Done!")
print(
    f"Collection Count: {collection.count()}"
)