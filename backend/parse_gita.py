import json
import logging
import re
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "data" / "bg_complete.txt"
OUTPUT_FILE = BASE_DIR / "data" / "bg_parsed.json"

CHAPTER_WORDS = {
    "ONE": 1,
    "TWO": 2,
    "THREE": 3,
    "FOUR": 4,
    "FIVE": 5,
    "SIX": 6,
    "SEVEN": 7,
    "EIGHT": 8,
    "NINE": 9,
    "TEN": 10,
    "ELEVEN": 11,
    "TWELVE": 12,
    "THIRTEEN": 13,
    "FOURTEEN": 14,
    "FIFTEEN": 15,
    "SIXTEEN": 16,
    "SEVENTEEN": 17,
    "EIGHTEEN": 18,
}

CHAPTER_RE = re.compile(r"^CHAPTER\s+([A-Z]+)$")
TEXT_RE = re.compile(r"^TEXTS?\s+(\d+)(?:\D+(\d+))?$")


def normalize_text(lines):
    text = " ".join(line.strip() for line in lines if line.strip())
    return re.sub(r"\s+", " ", text).strip()


def make_verse_number(start, end):
    return start if not end else f"{start}-{end}"


def parse_block(block):
    lines = block["lines"]
    translation_index = None
    purport_index = None

    for index, line in enumerate(lines):
        marker = line.strip()
        if marker == "TRANSLATION" and translation_index is None:
            translation_index = index
        elif marker == "PURPORT" and purport_index is None:
            purport_index = index

    translation_lines = []
    purport_lines = []

    if translation_index is not None:
        translation_end = purport_index if purport_index is not None else len(lines)
        translation_lines = lines[translation_index + 1:translation_end]

    if purport_index is not None:
        purport_lines = lines[purport_index + 1:]

    verse_number = make_verse_number(block["verse_start"], block["verse_end"])

    return {
        "chapter_number": block["chapter_number"],
        "verse_number": verse_number,
        "reference": f"BG {block['chapter_number']}.{verse_number}",
        "translation": normalize_text(translation_lines),
        "purport": normalize_text(purport_lines),
    }


def parse_gita(input_file=INPUT_FILE):
    lines = input_file.read_text(encoding="utf-8", errors="replace").splitlines()
    records = []
    current_chapter = None
    current_block = None

    def flush_current_block():
        nonlocal current_block
        if current_block is not None:
            records.append(parse_block(current_block))
            current_block = None

    for line in lines:
        stripped_line = line.strip()
        chapter_match = CHAPTER_RE.match(stripped_line)

        if chapter_match:
            chapter_number = CHAPTER_WORDS.get(chapter_match.group(1))
            if chapter_number is not None:
                flush_current_block()
                current_chapter = chapter_number
            continue

        if current_chapter is None:
            continue

        text_match = TEXT_RE.match(stripped_line)
        if text_match:
            flush_current_block()
            current_block = {
                "chapter_number": current_chapter,
                "verse_start": text_match.group(1),
                "verse_end": text_match.group(2),
                "lines": [],
            }
            continue

        if current_block is not None:
            current_block["lines"].append(line)

    flush_current_block()
    return records


def main():
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

    records = parse_gita()
    OUTPUT_FILE.write_text(
        json.dumps(records, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    logging.info("Total verses found: %s", len(records))
    logging.info(
        "First 3 parsed records: %s",
        json.dumps(records[:3], ensure_ascii=False, indent=2),
    )
    logging.info("Saved parsed JSON to: %s", OUTPUT_FILE)


if __name__ == "__main__":
    main()
