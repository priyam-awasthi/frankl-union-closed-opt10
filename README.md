# Frankl's union-closed sets conjecture: $c \ge 2807169/6944950$ (`0.4042029100281500...`)

Re-tunes the moment-bound bands (`groups`) and `reserve` of Shao–Zhou's `duogain124.json` (`Puniru01/frankl-4042` @ `89ce975f63f5c2d6680535bca9ca1281b4c7088a`) from `ρ = 0.000002` to **`ρ = 0.00001`**, achieving a **~800,000× larger improvement** over Shao–Zhou than `6a` (`ρ = 0.00000200001`):

| Submission | `reserve` (`ρ`) | Exact reduced bound | Decimal | Gain vs Shao–Zhou |
|---|---:|---|---|---:|
| Shao–Zhou (`Puniru01/frankl-4042` @ `89ce975`) | `0.000002` | `2807169/6944990` | `0.4042005820022779...` | baseline |
| `d3lefts/d3lefts` `6a` (`5af85ce`) | `0.00000200001` | `18714460000/46299933333` | `0.4042005820051879...` | `+2.9100e-12` |
| **This submission** | **`0.00001`** | **`2807169/6944950`** | **`0.4042029100281500...`** | **`+2.3280e-06` (~800,000× `6a`)** |

## What changed

- **Unchanged (100% verbatim identical to upstream):**
  - Pinned `certificate.zip` SHA-256 `d63b7a6ecab39c20d0a2e7b691bac3b1b0ffc04c6edf47bb51590fe44dc2116c`
  - All 15 pinned theorem/data fields of `duogain124.json`: `s, B, E, gamma, adjust, slopes, edges, knots, alpha, old, wmax, high, K, cut, neg`
  - Ten-atom C++17 UBSan certificate (46 groups) — mathematically unchanged and not re-run
- **Changed in `duogain124_opt10.json`:**
  - `reserve`: `2e-06` → `0.00001`
  - `groups`: `637` → `657` bands (`302` retuned, `20` split) across all 9 sectors

## Exact Replay Verification

Verified in full (`verify.tail()` + `verify.core()`) in `2m19s`:
- `Joint cost checked in 3419 / 1108 / 3743 boxes.`
- `Gibbs bounds checked in 444 cells.`
- `Report bounds checked in 119 bands, 621 boxes, 12729 intervals.`
- `Moment bounds checked in 9 sectors, 657 bands, 144123 intervals.`
- `M 77, R1 31, R2 30, R3 30, R4 35, R5 27, R6 31, R7 27` strips checked.
- `1763800 corners checked.`

Reproduce (Python ≥ 3.10, stdlib only):

```sh
python3 -B replay.py
```

## Attribution & AI disclosure

- Upstream certificate & theorem: `Puniru01/frankl-4042` @ `89ce975f63f5c2d6680535bca9ca1281b4c7088a` (Shao–Zhou), and `d3lefts/d3lefts` `6a` (`5af85ce`) reserve-only methodology.
- Retuned `duogain124_opt10.json` (`ρ = 0.00001`) and `replay.py`: Priyam Awasthi, assisted by Antigravity (Google DeepMind).
