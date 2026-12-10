# 01 · GPT pretraining and scaling laws

Build a small GPT from scratch, pretrain it, then measure how loss scales with model size.
About 4 weeks. Week 1 on a laptop; weeks 2–4 on one A100 (~60–100 GPU-hours).

Rule: I write the code by hand. Claude explains, reviews and debugs with me; it does not write it for me.

## Plan

**Week 1: build it**
- Write a GPT-style transformer from scratch, following Karpathy's videos.
- Train on character-level Shakespeare until every tensor shape makes sense.

**Week 2: scale it**
- GPT-2 small (124M) on ~10B tokens of FineWeb-edu (~12–18 h on one A100).
- bf16, `torch.compile`, FlashAttention; save checkpoints so a run can resume.
- Goal: match GPT-2 124M on HellaSwag (~29.4%).

**Week 3: break it, then improve it**
- Remove warmup, push the LR up, switch to fp16 without loss scaling; explain each failure.
- Test one modern change (Muon first; RoPE or SwiGLU as alternatives) at ~30–50M params, 3–5 seeds each.

**Week 4: scaling-law study**
- ~6 models from 10M to 150M params, LR retuned per size (or μP).
- Fit L(N) = E + A / N^α with bootstrap confidence intervals.
- Decide up front: non-embedding vs total params, and tokens per model (fixed vs ~20 per param).
- Compare α with Kaplan (≈0.076) and Chinchilla (≈0.34), noting which setup each matches.

**Optional extension:** quantize the week-4 models to int8 and int4 and see how the quantization penalty changes with size.

## Progress
- [ ] Week 1
- [ ] Week 2
- [ ] Week 3
- [ ] Week 4
