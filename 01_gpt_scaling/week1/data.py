"""Build a character-level vocabulary and tokenize Tiny Shakespeare."""

from tokenization import encode, TEXT
import torch


def split_train_test(train_ratio: float) -> tuple[torch.Tensor, torch.Tensor]:
    """Tokenize the corpus and split it into training and validation tensors."""
    data = torch.tensor(encode(TEXT), dtype=torch.long)
    n = int(train_ratio * len(data))
    train_data = data[:n]
    val_data = data[n:]
    return train_data, val_data

def get_batch(
    split: torch.Tensor, batch_size: int, context_length: int
) -> tuple[torch.Tensor, torch.Tensor]:
    """Sample random input windows and their shifted next-token targets."""
    rand_start = torch.randint(0, len(split) - context_length, (batch_size, ))
    X = torch.stack([split[start: start + context_length] for start in rand_start])
    Y = torch.stack([split[start + 1: start + 1 + context_length] for start in rand_start])
    return X, Y

if __name__ == "__main__":
    train, test = split_train_test(0.9)
    print(type(train))
    X, Y = get_batch(train, 8, 10)
    assert X.shape == (8, 10)
    assert Y.shape == X.shape
    assert torch.equal(X[:, 1:], Y[:, :-1])
    assert X.dtype == torch.long
