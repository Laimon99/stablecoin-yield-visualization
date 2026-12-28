# Stablecoin Yield

**How long does a double-digit stablecoin yield last?** Across 250 pools, the median episode at or above 10% annual percentage yield (APY) lasted **two days**. An estimated **6.22%** lasted beyond 30 days.

**[View the visual study (PDF, 17 slides)](outputs/portfolio/stablecoin-yield-study.pdf)** · [Explore the case study](https://simone-ragusini.trail-seahorse.workers.dev/en/projects/stablecoin-yield)

![Estimated share of 2,668 high-yield episodes still at or above 10% APY over time. The curve falls steeply in the first few days and reaches 6.22% at day 30.](outputs/refinement/survival_static.png)

## The project in 30 seconds

A pool can advertise a high annual rate even if that rate lasts only a few days. This study follows yields over time, examines what drives them and tracks how the value of assets in each pool changes after a rate spike.

The analysis covers **137,095 daily observations** across **84 protocols and 25 blockchains** from 11 February 2022 to 8 July 2026. I used Python to analyze DeFiLlama pool histories and check stablecoin prices against CoinGecko. The two PDFs and interactive charts present the results.

[Read the executive summary (PDF, 5 slides)](outputs/portfolio/stablecoin-yield-executive-summary.pdf) · [Read the methodology](docs/pipeline/refinement.md) · [Explore the source registry](docs/research/source_registry.md)

## Key findings

| Question | What the data show |
| --- | --- |
| What was the typical daily quote? | Across all pool-days, median APY was **4.29%**. A small share of very high rates lifted the mean to **8.03%**. |
| Does the threshold matter? | The median episode lasted **two days** at each APY threshold tested (5%, 10% and 20%). |
| How stable were the top rankings? | On average, **13.5%** of pools left the top group after one day and **33.3%** after 30 days. The study compared top-10 and top-20 lists. |
| What happened after a spike? | Across **450 spikes**, median APY fell from **18.09%** on the event day to **8.24%** 30 days later. The median ratio of day-30 pool value to starting value was **1.69**. |
| How many pools combined yield, persistence and size? | **38 of 250 pools (15.2%)** met or exceeded all three sample medians for APY, persistence and total value locked (TVL). |

A pool-day is one pool observed on one calendar day. TVL measures the USD value of assets in a pool. Quoted APY can differ from the return an investor earns.

## What this project demonstrates

- **Data engineering** — Collect API responses, record checksums and validate daily pool observations before analysis.
- **Statistical analysis** — Estimate episode duration with Kaplan-Meier survival curves, compare rate spikes and test sensitivity to different thresholds.
- **Data visualization** — Use Matplotlib and Plotly to show how estimates change with time, pool composition and sample size.
- **Reproducibility** — Rebuild static figures from public aggregates and check headline results against the published event table.

## Verification and limitations

- **Sample selection.** The study favors larger pools and pools with high quoted rates. Coverage varies by day, so the results describe the selected pools and time period.
- **Uncertainty.** The chart shows a pointwise 95% confidence interval of 5.34% to 7.19% at day 30. Resampling whole pools gave a wider interval of 4.76% to 7.86%. Neither approach corrects for sample selection.
- **Event coverage.** The comparison includes 450 events on day zero and 439 on day 30. Restricting both dates to the same 439 events gives a decline from 17.96% to 8.24%. The study cannot establish causality or infer net deposits from changes in TVL.
- **Risk.** The analysis does not fully assess smart-contract, counterparty, bridge, oracle or liquidity risk.
- **Data access.** Public aggregates support reconstruction of the static figures. Recomputing the historical panel, paired checks and bootstrap requires the original private snapshot.

[Refinement audit](outputs/refinement/refinement_audit.json) · [Data quality report](outputs/quality/data_quality_report.md)

## How it works

The pipeline collects API records, validates pool histories and builds daily tables. Separate analysis and rendering steps produce the statistics, charts and reports.

Python, pandas, NumPy, lifelines, scikit-learn and DuckDB support the analysis. Matplotlib, Seaborn and Plotly produce the figures. GitHub Actions runs Ruff and pytest on changes to the codebase.

[![CI](https://github.com/Laimon99/stablecoin-yield-visualization/actions/workflows/ci.yml/badge.svg)](https://github.com/Laimon99/stablecoin-yield-visualization/actions/workflows/ci.yml)

## Reproduce the published evidence

Use Python 3.11+ and [uv](https://docs.astral.sh/uv/).

```sh
git clone https://github.com/Laimon99/stablecoin-yield-visualization.git
cd stablecoin-yield-visualization
uv sync --frozen --extra dev
uv run python scripts/refine_submission.py --output-dir tmp/rebuilt
```

The command checks the event table and rebuilds five charts in `tmp/rebuilt` from public aggregates. It prints a saved audit. Recomputing the paired comparison and pool bootstrap requires the original private snapshot.

To run the same [public checks](tests/integration/test_public_reproduction.py) as GitHub Actions, use the command below after installing the dependencies. It verifies seven headline figures and compares all five rebuilt charts with the published PNGs.

```sh
uv run --offline --no-sync pytest -vv tests/integration/test_public_reproduction.py
```

See [what you can reproduce](docs/pipeline/refinement.md#public-aggregate-reconstruction) for the inputs and limits of each check.

<details>
<summary>Quality checks, live data and environment notes</summary>

```sh
uv run ruff check src scripts tests
uv run pytest
```

To run the full method against live APIs, use a separate checkout.

```sh
uv run python scripts/reproduce_all.py --mode full
```

This writes new outputs and results can change with provider data. Provider terms and rate limits apply. See [NOTICE.md](NOTICE.md). Raw and row-level datasets stay under the ignored `data/` directory. An optional CoinGecko key uses the `COINGECKO_API_KEY` environment variable.

On Windows with Python 3.11 and accented checkout paths, use `$env:PYTHONPATH = (Resolve-Path src).Path` if editable imports fail.

The optional PowerPoint builder requires Codex's Artifact Tool runtime. See [presentation rebuilding](docs/pipeline/refinement.md#presentation-rebuilding) for the academic source deck. The portfolio PDFs are separate editions.

</details>

## Supporting material

[Browse the documentation](docs/README.md) for research methods, pipeline details, course materials and project history.

| Artifact | Purpose |
| --- | --- |
| [Interactive Plotly companion](outputs/revision/stablecoin_yield_interactive.html) | Survival, churn and threshold sensitivity. Download and open locally |
| [Corrected event aggregates](outputs/refinement/apy_tvl_event_response.csv) | Daily APY and TVL event profiles |
| [Mechanism coverage](outputs/refinement/mechanism_coverage.csv) | Available observations for yield components |

## Academic archive

The [exam archive](docs/academic/exam_submission.md) links to the original submission, editable PowerPoint, earlier reports and checksums. The [September 2026 release](https://github.com/Laimon99/stablecoin-yield-visualization/releases/tag/exam-2026-09-23) preserves the exam version. The portfolio editions use the same final analysis.

## About the author

**Simone Ragusini** · [GitHub](https://github.com/Laimon99) · [LinkedIn](https://www.linkedin.com/in/simone-ragusini/)

I’m a freelance software engineer and MSc Data Science student at the University of Milano-Bicocca. I built this project for my Data Visualization course, from collecting and validating the data to designing the charts and writing the study.

## Rights and use

This educational project provides no investment advice. The [MIT license](LICENSE) covers the original code. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) covers the original presentations, reports, documentation and visualizations. Third-party data retain their own terms. See [NOTICE.md](NOTICE.md).
