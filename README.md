# CAIN-42 — MODEL BENCH (HumanEval)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Preregistered Anthropic runs on the official HumanEval 164-task benchmark.
Raw generation and a governed fix→independent proof→sign delta are reported separately.

| Model | Coverage | Raw | Governed | Fixes | Delta | Spend | Decision |
|---|---:|---:|---:|---:|---:|---:|---|
| `claude-opus-4-6` | 164/164 | 164/164 | 164/164 | 0 | +0.0000 | $0.7725 | **NO_GOVERNED_DELTA** |
| `claude-sonnet-4-6` | 164/164 | 162/164 | 163/164 | 1 | +0.0061 | $0.5248 | **GOVERNED_DELTA_POSITIVE** |
| `claude-haiku-4-5-20251001` | 5/164 | 5/164 | 5/164 | 0 | +0.0000 | $0.0044 | **INCOMPLETE_API_BLOCKED** |
| `HuggingFaceTB/SmolLM2-135M-Instruct` | 20/164 | 2/164 | 2/164 | 0 | +0.0000 | $0.0000 | **LOCAL_MODEL_PARTIAL** |

## What this says

- **Opus 4.6 saturates HumanEval: 164/164 raw.** The governed fix has nothing to repair.
- **Sonnet 4.6: 162/164 raw, one verified governed fix** (+0.0061). The fix passed the official test and is Ed25519-signed.
- **Haiku 4.5: 5 valid rows, 159 API credit errors.** The Anthropic key ran out of credits; this is reported as an incomplete run, not a score.

Each bundle ships `verify_bench_offline.py` and imports no CAIN code.

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**
