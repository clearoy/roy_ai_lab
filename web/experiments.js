// Add experiments, milestones and versioned run records here as the lab grows.
// Run images are snapshots published under web/assets/.
const experiments = [
  {
    id: "01_gpt_scaling",
    title: "GPT pretraining and scaling laws",
    description: "Build a small GPT from scratch, pretrain it, then measure how loss scales with model size.",
    source: "https://github.com/clearoy/roy_ai_lab/tree/main/01_gpt_scaling",
    milestones: [
      {
        title: "Build it",
        status: "in-progress",
        description: "Build and train a GPT-style transformer on character-level Tiny Shakespeare, understanding every tensor shape.",
        completed: ["tokenizer", "data pipeline", "bigram training", "versioned checkpoint"],
        next: "Build the transformer and train it on Shakespeare.",
        runs: [
          {
            title: "Bigram language model",
            version: "v1",
            description: "Character-level next-token prediction with a trainable vocabulary-by-vocabulary embedding table.",
            metrics: [
              ["Training steps", "3,000"], ["Batch size", "32"],
              ["Context length", "8"], ["Learning rate", "0.01"],
              ["Optimizer", "AdamW"], ["Device", "CPU"],
              ["Train / validation", "90% / 10%"], ["Seed", "42"]
            ],
            image: "assets/gpt-scaling-week1-bigram-v1-loss.png",
            imageAlt: "Training and validation cross-entropy over 3,000 steps, decreasing from roughly 3.8 to 2.4.",
            checkpoint: "01_gpt_scaling/week1/model/bigram/v1/model.pt",
            source: "https://github.com/clearoy/roy_ai_lab/tree/main/01_gpt_scaling/week1"
          }
        ]
      },
      {
        title: "Scale it",
        status: "planned",
        description: "Pretrain GPT-2 small (124M) on FineWeb-edu using bf16, torch.compile and FlashAttention on one A100. Evaluate on HellaSwag."
      },
      {
        title: "Break it, then improve it",
        status: "planned",
        description: "Study warmup, learning rate and fp16 failures. Test Muon or another modern change at 30–50M parameters across multiple seeds."
      },
      {
        title: "Scaling-law study",
        status: "planned",
        description: "Train around six models from 10M to 150M parameters, fit the loss scaling law with bootstrap intervals, and compare with Kaplan and Chinchilla.",
        next: "Decide parameter-count and training-token conventions before running the study."
      }
    ]
  }
];
