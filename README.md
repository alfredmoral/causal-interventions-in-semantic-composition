# Causal Interventions in Semantic Composition

This code investigates whether language models represent monotonicity, a core notion in compositional semantics, using interchange interventions. It is a personal pilot project supporting my PhD application, so please treat it as a work in progress, a series of trials and errors, rather than a finished result.

## Status
- Development environment verified: pyvene loads and configures an intervention on GPT-2, locally on CPU and on a Colab T4 GPU.
- First activation-patching experiment on GPT-2: in progress.
- NLI baseline on MoNLI: planned.
- No research results yet.

## Environments
- Local (Mac, CPU): Python 3.11.9, PyTorch 2.2.2, transformers 4.52.4.
- Colab (T4 GPU): Python 3.13, PyTorch 2.11, transformers 4.52.4, pyvene 0.1.8.
- `transformers` is pinned below 4.53.0 because of a known regression
  (`NameError: name 'nn' is not defined` when loading models).

## Contents
- `requirements.txt` — pinned dependencies
- `test_setup.py` — local smoke test
- `colab_setup_verification.ipynb` — Colab smoke test

## Roadmap
1. Activation patching on GPT-2 (sanity check of the method).
2. Baseline on MoNLI, split by upward and downward monotone contexts.
3. A first interchange-intervention experiment, with several seeds.
