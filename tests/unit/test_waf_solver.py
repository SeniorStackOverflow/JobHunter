from __future__ import annotations

import pytest

from app.crawlers.adapters.rabota_md.waf.errors import WafSolveFailed
from app.crawlers.adapters.rabota_md.waf.solver import (
    SOLVER_AVAILABLE,
    UNAVAILABLE_REASON,
    AwsWafSolver,
)


def test_pure_python_solver_is_not_shipped() -> None:
    assert SOLVER_AVAILABLE is False
    assert "no license grant" in UNAVAILABLE_REASON


@pytest.mark.asyncio
async def test_unavailable_solver_solve_fails_closed_without_crashing_import() -> None:
    solver = AwsWafSolver()
    with pytest.raises(WafSolveFailed, match="no license grant"):
        await solver.solve("https://www.rabota.md", "job-agent/test")


@pytest.mark.asyncio
async def test_unavailable_solver_probe_fails_closed() -> None:
    solver = AwsWafSolver()
    with pytest.raises(WafSolveFailed, match="no license grant"):
        await solver.probe_challenge("https://www.rabota.md", "job-agent/test")
