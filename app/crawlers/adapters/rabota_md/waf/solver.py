"""Unavailable pure-Python AWS WAF solver stub.

The previously vendored solver was derived from
https://github.com/Switch3301/Aws-Waf-Solver at
fed489c54fe2eb10a6dfac5b4d4c5dfcb06b8808. That upstream tree has no LICENSE
or NOTICE file, so this distribution no longer ships the solver, crypto,
fingerprint, metrics, or WebGL tables.

Callers keep the same class name so Rabota.md transport code can degrade
without crashing: solve/probe log a warning and raise ``WafSolveFailed``.
Browser fallback and an operator-provided env token remain available.
"""

from __future__ import annotations

from collections.abc import Callable

import httpx
import structlog

from app.crawlers.adapters.rabota_md.waf.errors import WafSolveFailed
from app.crawlers.http import AsyncRateLimiter, SecureHttpClient
from app.security.ssrf import Resolver

log = structlog.get_logger()

SOLVER_AVAILABLE = False
UNAVAILABLE_REASON = (
    "pure-Python AWS WAF solver was removed because its upstream source has no license grant"
)


def warn_solver_unavailable(*, action: str) -> None:
    log.warning(
        "rabota_md_waf_solver_unavailable",
        action=action,
        reason=UNAVAILABLE_REASON,
    )


class AwsWafSolver:
    """Compatibility stub for the removed unlicensed pure-Python solver."""

    def __init__(
        self,
        *,
        timeout_seconds: float = 30.0,
        pow_budget_seconds: float = 30.0,
        script_hash_checker: Callable[[str], bool] | None = None,
        client: SecureHttpClient | httpx.AsyncClient | None = None,
        requests_per_minute: int = 50,
        minimum_interval_seconds: float = 1.2,
        max_redirects: int = 3,
        resolver: Resolver | None = None,
        rate_limiter: AsyncRateLimiter | None = None,
        proxy_url: str | None = None,
    ) -> None:
        del (
            timeout_seconds,
            pow_budget_seconds,
            script_hash_checker,
            client,
            requests_per_minute,
            minimum_interval_seconds,
            max_redirects,
            resolver,
            rate_limiter,
            proxy_url,
        )
        self.last_script_hash: str | None = None

    async def solve(self, site: str, user_agent: str) -> str:
        del site, user_agent
        warn_solver_unavailable(action="solve")
        raise WafSolveFailed(UNAVAILABLE_REASON)

    async def probe_challenge(self, site: str, user_agent: str) -> str:
        del site, user_agent
        warn_solver_unavailable(action="probe_challenge")
        raise WafSolveFailed(UNAVAILABLE_REASON)

    @staticmethod
    def _reject_waf_response(response: httpx.Response) -> None:
        del response

    async def aclose(self) -> None:
        return None
