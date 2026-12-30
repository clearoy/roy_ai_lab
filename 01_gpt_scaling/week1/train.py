"""Train the bigram language model and save its weights and loss curves."""

from pathlib import Path

import matplotlib.pyplot as plt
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
    steps, train_losses, val_losses = [], [], []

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
            steps.append(step + 1)
            train_losses.append(loss.item())
            val_losses.append(val_loss.item())

            model.train()

    save_dir = Path(__file__).resolve().parent / "model" / "bigram" / BigramConfig.VERSION
    save_dir.mkdir(parents=True, exist_ok=True)
    torch.save(model.state_dict(), save_dir / "model.pt")

    plt.plot(steps, train_losses, label="Train")
    plt.plot(steps, val_losses, label="Validation")
    plt.xlabel("Training step")
    plt.ylabel("Cross-entropy loss")
    plt.legend()
    plt.tight_layout()
    plt.savefig(save_dir / "loss.png", dpi=150)
    plt.close()


if __name__ == "__main__":
    train_bigramlm(len(CHAR_TO_ID))
