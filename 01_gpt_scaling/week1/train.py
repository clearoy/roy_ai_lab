"""Train the bigram language model and monitor validation loss."""

import torch

import data
from config import BigramConfig
from model import BigramLM
from tokenization import CHAR_TO_ID


def train_bigramlm(vocab_size: int) -> None:
    torch.manual_seed(BigramConfig.SEED)
    model = BigramLM(vocab_size)
    optimizer = torch.optim.AdamW(model.parameters(), lr=BigramConfig.LEARNING_RATE)
    train_data, val_data = data.split_train_test(BigramConfig.TRAIN_RATIO)
    model.train()

    for step in range(BigramConfig.NUM_STEPS):
        # 1. Sample training examples
        X, Y = data.get_batch(
            train_data, BigramConfig.BATCH_SIZE, BigramConfig.CONTEXT_LENGTH
        )

        # 2. Forward pass and calculate loss
        _, loss = model(X, Y)

        # 3. Clear previous gradients
        optimizer.zero_grad()

        # 4. Calculate gradients through backpropagation
        loss.backward()

        # 5. Update model parameters
        optimizer.step()

        # 6. Monitor training progress
        if (step + 1) % BigramConfig.EVAL_INTERVAL == 0:
            model.eval()

            with torch.no_grad():
                X_val, Y_val = data.get_batch(
                    val_data, BigramConfig.BATCH_SIZE, BigramConfig.CONTEXT_LENGTH
                )
                _, val_loss = model(X_val, Y_val)

            print(f"Step {step + 1}: train loss {loss.item():.4f}, val loss {val_loss.item():.4f}")

            model.train()


if __name__ == "__main__":
    train_bigramlm(len(CHAR_TO_ID))
