# Stablecoin Yield documentation

The [visual study](../outputs/portfolio/stablecoin-yield-study.pdf) follows 2,668 high-yield episodes across 250 stablecoin pools. The median episode at or above 10% APY lasted two days.

## Start here

- **Understand the findings.** Read the [five-slide summary](../outputs/portfolio/stablecoin-yield-executive-summary.pdf) and the [research methods](research/methodology.md).
- **Check the numbers.** Review the [final corrections and sensitivity checks](pipeline/refinement.md#corrections-and-sensitivity-checks). Requiring consecutive calendar days changed the event sample from 453 to 450.
- **Rebuild the charts.** Use the [public aggregates](pipeline/refinement.md#public-aggregate-reconstruction) without API calls. Recreating the original panel and pool bootstrap requires the private snapshot.

| Section | Contents |
| --- | --- |
| [Research and methodology](#research-and-methodology) | Study design, sources and limitations |
| [Data pipeline and reproducibility](#data-pipeline-and-reproducibility) | Schema, calculations and reproduction steps |
| [Academic material](#academic-material) | September submission, course requirements and discussion notes |
| [Project archive](#project-archive) | Planning, design decisions and historical reviews |

## Research and methodology

- [Research questions](research/research_questions.md) and [statistical methods](research/methodology.md)
- [Data sources and usage terms](research/source_registry.md) and [entity resolution](research/entity_resolution.md)
- [Limitations and ethics](research/limitations_ethics.md)

## Data pipeline and reproducibility

- [Final analysis and reproduction](pipeline/refinement.md) covers the evidence used in both portfolio PDFs.
- [Data dictionary](pipeline/data_dictionary.md) describes the tables and fields.
- [Earlier results and live data collection](pipeline/reproduction.md) documents the previous workflow. A new collection can produce different results.

## Academic material

The [September 2026 submission](academic/exam_submission.md) lists the final 17-page exam PDF, editable slides, checksums and earlier versions. The portfolio PDFs present the same final analysis in a separate edition.

- [Course requirements](academic/course_requirements.md) and [feedback response in Italian](academic/feedback_response.md)
- [Original discussion notes](academic/oral_defense.md) and [revised discussion in Italian](academic/oral_defense_revision.md)
- [Integrity record for the original 14-slide deck](academic/exam_presentation_integrity.md)

## Project archive

These records describe earlier project stages. Their figures and completion checks apply to the versions reviewed at the time.

| Stage | Records |
| --- | --- |
| Planning | [Project charter](archive/project_charter.md) · [Implementation plan](archive/implementation_plan.md) · [Decision log](archive/decision_log.md) |
| Feasibility | [Source assessment](archive/source_feasibility.md) · [Risk register](archive/risk_register.md) |
| Visual design | [Report outline](archive/report_outline.md) · [Storyboard](archive/visualization_storyboard.md) |
| Review | [QA checklist](archive/qa_checklist.md) · [Completion audit](archive/completion_audit.md) · [Portfolio readiness audit](archive/portfolio_readiness_audit.md) |

[Back to the project](../README.md)
