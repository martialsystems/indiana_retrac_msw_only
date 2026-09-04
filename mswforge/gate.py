# Copyright (c) 2026 Martial Systems LLC
"""Call sites for refuse laws."""

from __future__ import annotations

from typing import Any

from mswforge._bootstrap import ensure_paths

ensure_paths()

from graphforge.product_law import require_law

from mswforge.graphs.claim_bans import build_graph as build_claims
from mswforge.graphs.locks import build_graph as build_locks
from mswforge.graphs.msw_disclosure import build_graph as build_msw
from mswforge.graphs.stage0_before_live import build_graph as build_stage0
from mswforge.graphs.two_answers import build_graph as build_two


def require_stage0(**flags: Any) -> None:
    thread_id = str(flags.pop("thread_id", "msw_stage0"))
    state = {"stage0_ok": False}
    state.update(flags)
    require_law(
        build_stage0(),
        state,
        allow_decisions=["allow"],
        law_id="msw.stage0_before_live",
        thread_id=thread_id,
        raise_error=True,
    )


def require_two_answers(**flags: Any) -> None:
    thread_id = str(flags.pop("thread_id", "msw_two"))
    state = {"answers_averaged": False}
    state.update(flags)
    require_law(
        build_two(),
        state,
        allow_decisions=["allow"],
        law_id="msw.two_answers",
        thread_id=thread_id,
        raise_error=True,
    )


def require_msw_disclosure(**flags: Any) -> None:
    thread_id = str(flags.pop("thread_id", "msw_disc"))
    state = {"msw_missing": False}
    state.update(flags)
    require_law(
        build_msw(),
        state,
        allow_decisions=["allow"],
        law_id="msw.msw_disclosure",
        thread_id=thread_id,
        raise_error=True,
    )


def require_locks(**flags: Any) -> None:
    thread_id = str(flags.pop("thread_id", "msw_locks"))
    state = {
        "parent_restamped": False,
        "overwrite_frozen_sheet": False,
    }
    state.update(flags)
    require_law(
        build_locks(),
        state,
        allow_decisions=["allow"],
        law_id="msw.locks",
        thread_id=thread_id,
        raise_error=True,
    )


def require_claims(**flags: Any) -> None:
    thread_id = str(flags.pop("thread_id", "msw_claims"))
    state = {
        "casualty": False,
        "climate_attr": False,
        "pop_at_risk": False,
        "logistics_opt": False,
        "truck_routing": False,
        "next_year_forecast": False,
    }
    state.update(flags)
    require_law(
        build_claims(),
        state,
        allow_decisions=["allow"],
        law_id="msw.claim_bans",
        thread_id=thread_id,
        raise_error=True,
    )


def require_observed(obs: dict[str, Any], *, fixture: bool, thread_id: str) -> None:
    require_two_answers(answers_averaged=obs["answers_averaged"], thread_id=f"{thread_id}.two")
    require_claims(
        casualty=obs["casualty"],
        climate_attr=obs["climate_attr"],
        pop_at_risk=obs["pop_at_risk"],
        logistics_opt=obs["logistics_opt"],
        truck_routing=obs["truck_routing"],
        next_year_forecast=obs["next_year_forecast"],
        thread_id=f"{thread_id}.claims",
    )
    if fixture:
        return
    require_msw_disclosure(msw_missing=obs["msw_missing"], thread_id=f"{thread_id}.msw")
    require_stage0(stage0_ok=obs["stage0_ok"], thread_id=f"{thread_id}.stage0")
    require_locks(
        parent_restamped=obs["parent_restamped"],
        overwrite_frozen_sheet=obs["overwrite_frozen_sheet"],
        thread_id=f"{thread_id}.locks",
    )
