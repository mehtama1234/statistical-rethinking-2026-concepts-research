# Richard McElreath: Statistical Rethinking (2026 Edition)

Source-pinned first-principles research lab for **Statistical Rethinking (2026 Edition)** (Richard McElreath, MPI-EVA).

- Official 2026 repository: https://github.com/rmcelreath/stat_rethinking_2026
- Working standard: [`AGENTS.md`](AGENTS.md)

## Quick Verification

```bash
python3 scripts/why_ladder.py validate-all analysis/why-ladder
python3 experiments/run_all.py
python3 scripts/build_site.py
python3 scripts/verify_site.py
```
