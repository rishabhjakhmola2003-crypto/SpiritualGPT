import os

file_path = os.path.join(
    "data",
    "bg_complete.txt"
)

with open(
    file_path,
    "r",
    encoding="utf-8"
) as file:

    text = file.read()

chunk_size = 1000
overlap = 200

chunks = []

for i in range(
    0,
    len(text),
    chunk_size - overlap
):
    chunk = text[i:i + chunk_size]
    chunks.append(chunk)

print(f"Total Chunks: {len(chunks)}")

print("\nFirst Chunk:\n")
print(chunks[0][:1000])