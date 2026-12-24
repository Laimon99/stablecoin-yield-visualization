"""Verify the final September study using only the published aggregates."""

import runpy
import shutil
import socket
import sys
from pathlib import Path

import pandas as pd
import pytest
from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parents[2]
TABLES = ROOT / "outputs/tables"
EVIDENCE = ROOT / "outputs/refinement"
CHARTS = ("survival_static", "event_apy", "event_tvl", "depeg_price", "depeg_apy")


@pytest.fixture(scope="module")
def indicators() -> dict[str, float]:
    curve = pd.read_csv(TABLES / "episode_survival.csv").set_index(
        "duration_days", verify_integrity=True
    )
    events = pd.read_csv(EVIDENCE / "apy_tvl_event_response.csv").set_index(
        "event_time_day", verify_integrity=True
    )
    # The Kaplan-Meier median is the first day the survival estimate reaches 50% or less.
    median_day = curve.index[curve["survival"] <= 0.5].min()
    return {
        "episodes": curve.at[0, "at_risk"],
        "median_days": median_day,
        "survival_day_30": curve.at[30, "survival"],
        "events_day_0": events.at[0, "event_count"],
        "median_apy_day_0": events.at[0, "median_apy"],
        "median_apy_day_30": events.at[30, "median_apy"],
        "median_tvl_ratio_day_30": events.at[30, "median_tvl_index"],
    }


@pytest.mark.parametrize(
    ("name", "expected"),
    [
        ("episodes", 2668),
        ("median_days", 2),
        ("survival_day_30", 0.06224696639663555),
        ("events_day_0", 450),
        ("median_apy_day_0", 18.08823),
        ("median_apy_day_30", 8.24371),
        ("median_tvl_ratio_day_30", 1.6920262046788384),
    ],
)
def test_published_indicator(indicators: dict[str, float], name: str, expected: float) -> None:
    assert indicators[name] == pytest.approx(expected, rel=0, abs=1e-12)


@pytest.fixture(scope="module")
def rebuilt_charts(tmp_path_factory: pytest.TempPathFactory) -> Path:
    work = tmp_path_factory.mktemp("public-study")
    script = work / "scripts/refine_submission.py"
    output = work / "rebuilt"
    for source in (
        ROOT / "scripts/refine_submission.py",
        EVIDENCE / "report_summary.json",
        EVIDENCE / "refinement_audit.json",
        EVIDENCE / "apy_tvl_event_response.csv",
        TABLES / "episode_survival.csv",
        TABLES / "depeg_event_study.csv",
    ):
        dest = work / source.relative_to(ROOT)
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, dest)

    def deny_network(*args, **kwargs):
        pytest.fail("Public chart reconstruction attempted a network request")

    with pytest.MonkeyPatch.context() as patch:
        patch.chdir(work)
        patch.delenv("COINGECKO_API_KEY", raising=False)
        patch.setattr(socket, "getaddrinfo", deny_network)
        patch.setattr(socket.socket, "connect", deny_network)
        patch.setattr(socket.socket, "connect_ex", deny_network)
        patch.setattr(sys, "argv", [str(script), "--output-dir", str(output)])
        runpy.run_path(str(script), run_name="__main__")

    assert {p.stem for p in output.glob("*.png")} == set(CHARTS)
    return output


@pytest.mark.parametrize("name", CHARTS)
def test_rebuilt_chart(rebuilt_charts: Path, name: str) -> None:
    filename = f"{name}.png"
    with (
        Image.open(EVIDENCE / filename) as reference,
        Image.open(rebuilt_charts / filename) as chart,
    ):
        assert chart.format == "PNG"
        assert chart.size == reference.size
        # Compare decoded pixels, independent of PNG compression and metadata.
        diff = ImageChops.difference(chart.convert("RGBA"), reference.convert("RGBA"))
        assert diff.getbbox(alpha_only=False) is None, f"Changed pixels in {filename}"
