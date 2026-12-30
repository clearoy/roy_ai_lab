"""Predict the next character using a trainable bigram lookup table."""

import torch
import torch.nn as nn
import torch.nn.functional as F

class BigramLM(nn.Module):

    def __init__(self, vocab_size: int) -> None:
        """Initialize the trainable vocabulary-by-vocabulary embedding table."""
        super().__init__()
        self.embedding = nn.Embedding(vocab_size, vocab_size)
        self.vocab_size = vocab_size

    def forward(
        self, x: torch.Tensor, targets: torch.Tensor | None = None
    ) -> tuple[torch.Tensor, torch.Tensor | None]:
        """Return next-token logits and optional cross-entropy loss."""
        logits = self.embedding(x)
        if targets is None:
            return logits, None
        else:
            loss = F.cross_entropy(
                logits.reshape(-1, self.vocab_size),
                targets.reshape(-1)
            )
            return logits, loss


if __name__ == "__main__":
    blm = BigramLM(65)
    x = torch.tensor([[0, 1 ,2], [4, 5, 6]])
    print(blm.forward(x))
