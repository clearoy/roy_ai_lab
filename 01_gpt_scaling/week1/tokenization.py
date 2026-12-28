"""Build a character-level vocabulary and tokenize Tiny Shakespeare."""

import json
from pathlib import Path

import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"


def build_vocabulary(text: str) -> tuple[dict[str, int], dict[int, str]]:
    """Assign a unique token ID to each character in sorted order."""
    vocab = sorted(set(text))
    char_to_id = {char: token_id for token_id, char in enumerate(vocab)}
    id_to_char = {token_id: char for char, token_id in char_to_id.items()}
    return char_to_id, id_to_char


def tokenize(text: str, char_to_id: dict[str, int]) -> np.ndarray:
    """Convert a string into a one-dimensional array of token IDs."""
    tokens = [char_to_id[char] for char in text]
    return np.array(tokens)


if __name__ == "__main__":
    with open(DATA_DIR / "raw_data" / "shakespeare.txt", "r", encoding="utf-8") as f:
        text = f.read()

    char_to_id, id_to_char = build_vocabulary(text)
    tokens = tokenize(text, char_to_id)

    vocabulary = {
        "char_to_id": char_to_id,
        "id_to_char": id_to_char,
    }

    with open(DATA_DIR / "vocab_codebook.json", "w", encoding="utf-8") as f:
        json.dump(vocabulary, f)

    np.save(DATA_DIR / "shakespeare_tokens.npy", tokens)
