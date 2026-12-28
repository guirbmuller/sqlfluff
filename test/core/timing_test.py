"""Tests for SQLFluff's timing summaries."""

import pytest

from sqlfluff.core.timing import TimingSummary


def test_timing_summary_discovers_steps_across_files():
    """Automatic discovery preserves the order in which steps were seen."""
    timing = TimingSummary()
    assert timing.summary() == {}

    timing.add({})
    timing.add({"parse": 1.0})
    timing.add({"lint": 4.0, "parse": 3.0})
    timing.add({"lint": 2.0})
    summary = timing.summary()

    assert list(summary) == ["parse", "lint"]
    assert summary == {
        "parse": {"cnt": 2, "sum": 4.0, "min": 1.0, "max": 3.0, "avg": 2.0},
        "lint": {"cnt": 2, "sum": 6.0, "min": 2.0, "max": 4.0, "avg": 3.0},
    }


@pytest.mark.parametrize("steps", [[], ["lint"]])
def test_timing_summary_uses_explicit_steps(steps):
    """An explicitly supplied step list is a filter, even when empty."""
    expected = list(steps)
    timing = TimingSummary(steps=steps)
    timing.add({"parse": 1.0, "lint": 2.0})
    timing.add({"parse": 3.0, "fix": 4.0})

    assert list(timing.summary()) == expected
