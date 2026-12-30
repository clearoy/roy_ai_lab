"""Build a character-level vocabulary and tokenize Tiny Shakespeare."""

import json
from pathlib import Path

import numpy as np

WEEK_ROOT = Path(__file__).resolve().parent
DATA_DIR = WEEK_ROOT / "data"


def build_vocabulary(text: str) -> tuple[dict[str, int], dict[int, str]]:
    """Assign a unique token ID to each character in sorted order."""
    vocab = sorted(set(text))
    char_to_id = {char: token_id for token_id, char in enumerate(vocab)}
    id_to_char = {token_id: char for char, token_id in char_to_id.items()}
    return char_to_id, id_to_char

with open(DATA_DIR / "raw_data" / "shakespeare.txt", "r", encoding="utf-8") as f:
    TEXT = f.read()

CHAR_TO_ID, ID_TO_CHAR = build_vocabulary(TEXT)

def encode(text: str) -> list:
    """Convert a string into a one-dimensional list of token IDs."""
    tokens = [CHAR_TO_ID[char] for char in text]
    return tokens

def decode(tokens: list) -> str:
    """Reconstruct a string from a sequence of token IDs."""
    texts = [ID_TO_CHAR[idx] for idx in tokens]
    return "".join(texts)

if __name__ == "__main__":
    print("Length of codebook:", len(CHAR_TO_ID))
    print("Length:", len(TEXT))
    print("Check for alignment:", TEXT == decode(encode(TEXT)))
