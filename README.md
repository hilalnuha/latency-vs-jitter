# Latency vs. Jitter: Reproducible Worked Examples

This repository accompanies the paper:

> H. H. Nuha and D. Adidrana, "Latency vs. Jitter," *WSEAS Transactions on Signal Processing*, 2027 (accepted).

It reproduces every number in the paper's five hand-calculated examples (Section 3) and in the E-model analysis (Section 4.2). It also contains the script that plots the jitter-buffer densities of Fig. 5.

## Contents

| File | Purpose |
|---|---|
| `latency_jitter_examples.py` | Cases 1–5 and the E-model / MOS values |
| `plot_case5.py` | Gaussian vs. lognormal delay densities (Fig. 5) |
| `requirements.txt` | Python dependencies |

## Usage

```bash
pip install -r requirements.txt
python latency_jitter_examples.py
python plot_case5.py          # writes case5_densities.png
```

## What the examples show

| Case | Topic | Key result |
|---|---|---|
| 1 | Idle fiber link | L = 5.012 ms, jitter = 0 |
| 2 | Congested link | mean 24.4 ms; mean \|IPDV\| = 5.5 ms vs. σ = 3.51 ms |
| 3 | RFC 3550 jitter estimator | J rises 0 → 0.188 → 0.301 → 0.657 ms |
| 4 | Fiber vs. GEO satellite | 20 ms vs. 238.6 ms (≈12×) |
| 5 | Jitter buffer, Gaussian vs. lognormal | 64-ms buffer: 0.135% vs. 0.67% late packets; 71 ms restores the target |

## License

Code is released under the MIT License (see `LICENSE`). The paper itself is published under CC BY 4.0 by WSEAS.
