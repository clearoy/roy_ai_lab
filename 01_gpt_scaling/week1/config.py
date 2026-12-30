"""Configurations for Week 1 language model experiments."""


class BigramConfig:
    """Hyperparameters for the bigram language model."""

    VERSION = "v1"

    # Contiguous dataset splits
    TRAIN_RATIO = 0.90
    VAL_RATIO = 0.10

    # Training
    BATCH_SIZE = 32
    CONTEXT_LENGTH = 8
    LEARNING_RATE = 0.01
    NUM_STEPS = 3000

    # Evaluation
    EVAL_INTERVAL = 100
    EVAL_BATCHES = 20

    # Runtime
    DEVICE = "cpu"
    SEED = 42
