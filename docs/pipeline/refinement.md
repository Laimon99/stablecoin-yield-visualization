# Final analysis and reproduction

The [visual study](../../outputs/portfolio/stablecoin-yield-study.pdf) and
[executive summary](../../outputs/portfolio/stablecoin-yield-executive-summary.pdf)
use the analysis finalized in September 2026. Start with the
[study design](../research/methodology.md) or go straight to
[rebuilding the static charts](#public-aggregate-reconstruction).

The [exam archive](../academic/exam_submission.md) preserves the 17-page
submission, editable presentation and earlier versions.

## Corrections and sensitivity checks

- **Daily event trigger:** the previous code used changes between successive
  observations, including missing calendar days. Ten of the first 453 selections
  were nonconsecutive. Enforcing consecutive dates *before* selecting the first
  three valid events per pool gives 450 events in 174 pools; later valid events
  can replace excluded selections. Corrected medians are 18.08823% at day 0 and
  8.24371% at day 30, with median TVL ratio 1.692026. The code change applies to
  future full-pipeline runs. Historical report files retain their original data.
- **Composition:** 394 events appear at day -7, 450 at day 0 and 439 at day 30.
  A paired endpoint check retains the same 439 events with valid APY and positive
  TVL at both endpoints. APY medians are 17.96071% and 8.24371%; median TVL ratio
  is 1.692026. This check does not impose complete observations between endpoints,
  identify causal effects or make overlapping events independent.
- **Survival uncertainty:** the historical Kaplan-Meier S(30) remains 6.2247%.
  The original lifelines pointwise 95% interval is 5.3434%-7.1938%. Resampling
  all 250 pools with replacement, with all their episodes retained together,
  gives a 95% percentile interval of 4.7611%-7.8564%. There are 2,000 replicates,
  using NumPy default_rng seed 945119. This is conditional on the selected pool
  sample and original observed-run definition, not a correction for selection,
  left boundaries or missingness. Seventy episodes begin at pool entry and 56
  terminate before gaps longer than two calendar days. No claim is made that
  these are known economic failures.
- **Mechanisms:** each component median uses its available pool-days. Zero
  reward medians are real zeros; absent values are not imputed as zero. Group
  counts and coverage are in `outputs/refinement/mechanism_coverage.csv`.
  Reward coverage varies from 15.9% to 91.9%. Component medians are not additive.
- **Joint screen:** inclusive comparisons use unrounded medians. The TVL
  threshold is USD 17,736,233. Bubble area is proportional to TVL up to p95,
  using one scale for both colors, with a numerical size key. The earlier
  graphic used a radius offset that did not make area exactly proportional.
- **Depeg:** the shown minimum is a daily observation in the selected window,
  not an intraday market low. Daily pool counts vary between 9 and 10, with
  9 at day 0. The APY comparison is descriptive and composition can change.
- **Delivery:** actual PDF URI links, larger source notes and darker text
  improve navigation and readability. All 17 pages retain the original style.

## Public aggregate reconstruction

From the repository root, install the locked dependencies with Python 3.11+
and uv. The chart rebuild uses public files and needs no API key.

```sh
uv sync --frozen --extra dev
uv run python scripts/refine_submission.py --output-dir tmp/rebuilt
```

The command writes five PNGs to `tmp/rebuilt`. Omitting `--output-dir` writes
to `outputs/refinement` and can replace the published charts in your checkout.

| What the command does | Public inputs |
| --- | --- |
| Replots the survival curve and its pointwise confidence interval | [Episode survival estimates](../../outputs/tables/episode_survival.csv) |
| Replots APY and relative TVL around yield spikes | [Corrected event aggregates](../../outputs/refinement/apy_tvl_event_response.csv) |
| Replots the USDC price and pool APY around the depeg | [Depeg event study](../../outputs/tables/depeg_event_study.csv) |
| Checks event counts, median APY and median TVL ratios at days −7, 0, 7 and 30 | Corrected event aggregates and the [published summary](../../outputs/refinement/report_summary.json) |
| Prints the saved audit, including paired estimates and the bootstrap interval | [Audit recorded from the historical panel](../../outputs/refinement/refinement_audit.json) |

### Automated public checks

After the dependency sync, run the [same tests as CI](../../tests/integration/test_public_reproduction.py).

```sh
uv run --offline --no-sync pytest -vv tests/integration/test_public_reproduction.py
```

The tests read the CSVs directly and compare these seven values with the
September results. The table shows the rounded values used in the study.

| Source | Indicators |
| --- | --- |
| Survival curve | 2,668 episodes at the start, a median duration of 2 days and 6.22% survival beyond day 30 |
| Corrected event table | 450 events on day 0, median APY of 18.09% on day 0 and 8.24% on day 30, and a median day-30 TVL ratio of 1.69 |

The median is the first day the published survival curve reaches 50% or less.
These checks use the published estimates. Re-estimating the curve from
individual episodes requires the historical data.

The chart tests run the script in a temporary directory with only the five
public inputs above. They block Python network lookups and connections, then
compare PNG dimensions and decoded pixels against the originals. Changes to
compression or file metadata alone do not affect the comparison.

On Windows with Python 3.11 and accented checkout paths, use
`$env:PYTHONPATH = (Resolve-Path src).Path` if editable imports fail.

### Checks that require the private snapshot

The published event table has 450 events on day 0 and 439 on day 30. It
cannot identify the same 439 events at both dates. Their initial median APY
of 17.96% comes from the saved audit. Printing that audit does not rerun
the paired comparison or the 2,000 pool bootstrap replicates.

The following command needs the original pool-day panel and episode records
under `data/analytical/`. Run it in a separate checkout because it rewrites
the refined evidence files.

```sh
uv run python scripts/refine_submission.py --refresh-local
```

This regenerates corrected event aggregates, mechanism coverage, the paired
endpoint sensitivity, bootstrap interval and refined summary. The JSON audit
records the input panel SHA-256 and random seed. It does not collect live data
or redistribute raw or row-level provider records.

## Presentation rebuilding

The optional builder requires Artifact Tool. The Plotly heatmap remains the
existing export in `outputs/revision/ranking_plotly.png`; the refined evidence
command must run before the builder. The original survival audit is retained.

```sh
node scripts/build_revised_presentation.mjs --skip-preview --output tmp/revision/refined-candidate.pptx
```

Finalize and inspect the candidate, then on Windows export with PowerPoint:

```powershell
./scripts/render_presentation_powerpoint.ps1 -InputPptx tmp/revision/refined-candidate.pptx -OutputDir tmp/refinement/rendered -OutputPdf tmp/refinement/candidate.pdf
uv run python scripts/link_submission_pdf.py tmp/refinement/candidate.pdf outputs/submission/refined/Simone_Ragusini_945119.pdf
```

The PDF linker refuses to overwrite an existing file. Choose a new destination
for later revisions. Rights and third-party data exclusions remain as in
`LICENSE` and `NOTICE.md`.
