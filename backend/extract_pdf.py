from pypdf import PdfReader
import os

pdf_path = os.path.join(
    "data",
    "Bhagavad-gita-As-It-Is.pdf"
)

reader = PdfReader(pdf_path)

all_text = ""

for page in reader.pages:

    text = page.extract_text()

    if text:
        all_text += text + "\n"

with open(
    "data/bg_complete.txt",
    "w",
    encoding="utf-8"
) as file:

    file.write(all_text)

print("Extraction Complete")
print(f"Characters: {len(all_text)}")