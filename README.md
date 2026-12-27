# Krillion Stats Analysis (160 Daily Dives · 1,119 Prompts)

Zero-dependency Python analysis scripts and structured topic summary tables for studying rarity scoring, topic concentration, and ocean-depth conversion in **Krillion** (`krillion.io`) and **Reverse Krillion (Noillirk)**.

Live interactive browser companion: **[Krillion Index (`krillionindex.com`)](https://krillionindex.com/)** — free, ad-free, zero-login archive, answer lookup, and 25-second unlimited practice arena.

---

## Archive Snapshot & Data Transparency

- **Archived Daily Dives**: `160`
- **Recorded Prompts**: `1,119` across **15 editorial topic hubs**
- **Recorded 100-Point ("One in a Krillion") Samples**: `369` (`32.98%` of recorded prompts)
- **Known Permanent Upstream Gaps**: Dives `#148` and `#152` were never published in the upstream community dataset and are explicitly left un-backfilled rather than estimated.
- **Upstream Dataset Source**: Community-maintained [Krillion Daily Dive Dataset (`imdehydrated/krillion-dataset`)](https://github.com/imdehydrated/krillion-dataset), licensed under **CC BY 4.0**.

---

## 15-Topic Prompt Distribution

Top 4 topics (**Places**, **Film, television and fiction**, **Food**, **Animals**) account for **531 / 1,119 prompts (47.45%)** of the recorded archive:

| Topic Hub | Recorded Prompts | Share | Recorded 100-pt Samples | Sample Coverage |
| :--- | :---: | :---: | :---: | :---: |
| Places | 193 | 17.25% | 48 | 24.87% |
| Film, television and fiction | 122 | 10.90% | 35 | 28.69% |
| Food | 115 | 10.28% | 25 | 21.74% |
| Animals | 101 | 9.03% | 32 | 31.68% |
| Other topics | 101 | 9.03% | 52 | 51.49% |
| Technology and products | 100 | 8.94% | 44 | 44.00% |
| Sports | 72 | 6.43% | 28 | 38.89% |
| People | 55 | 4.92% | 27 | 49.09% |
| Nature and science | 54 | 4.83% | 10 | 18.52% |
| Language and words | 50 | 4.47% | 15 | 30.00% |
| Brands and companies | 48 | 4.29% | 23 | 47.92% |
| Games | 39 | 3.49% | 10 | 25.64% |
| Music | 35 | 3.13% | 7 | 20.00% |
| History | 23 | 2.06% | 10 | 43.48% |
| Chemistry | 11 | 0.98% | 3 | 27.27% |

Explore every topic table interactively in the **[Krillion Topics Hub](https://krillionindex.com/topics/)** or test how any single answer performed across 160 archived dives in the **[Krillion Answer Finder](https://krillionindex.com/answers/)**.

---

## Scoring & Ocean Depth Model

- **Scoring Rule**: `100 points = 1,000 meters` (`10 m / point`, max `700 pts / 7,000 m` across 7 rounds)
- **Valid Round Tiers**: `100`, `85`, `60`, `30`, `15`, `10`, `0`
- Upgrading a single round from a safe `30`-point answer to an `85`-point deep cut gains **550 meters** of diving depth.
- Interactive calculator with NOAA real-ocean zone benchmarks: **[Krillion Score & Depth Calculator](https://krillionindex.com/depth/)**

## Interactive Companion Links

- Daily Dive Answers & Samples: https://krillionindex.com/
- Full 160-Dive Archive: https://krillionindex.com/archive/
- Answer Finder (1,119 Prompts & Single-Answer Check): https://krillionindex.com/answers/
- Unlimited 25-Second Practice Arena (Classic & 100-pt Flashcards): https://krillionindex.com/unlimited/
- Reverse Krillion (Noillirk) Mode Practice: https://krillionindex.com/noillirk/

---

## Quick Start & Tests

```bash
python3 -m src.krillion_stats
python3 -m unittest discover -s tests -v
```

---

## Disclaimer & License

- **Code & analysis scripts (`src/`, `tests/`)**: MIT License.
- **Derived summary tables (`data/`)**: Derived from [`imdehydrated/krillion-dataset`](https://github.com/imdehydrated/krillion-dataset) under **CC BY 4.0**.
- *Krillion Index and this repository are independent, unofficial fan resources and are not affiliated with `krillion.io`.*
