#!/usr/bin/env python3
"""Self-tests for release-plan milestone validation."""

from __future__ import annotations

import check_release_plan


def main() -> int:
    review = "0.432.1"
    graph = {version: set() for version in check_release_plan.PQC_GATES}
    graph[review] = set(graph) - {review}
    graph["0.433.0"] = {review}
    graph["1.0.0-rc.1"] = {"0.433.0"}
    graph["1.0.0"] = {"1.0.0-rc.1"}
    assert not check_release_plan.validate_pqc(graph)
    for version in graph:
        incomplete = graph.copy()
        del incomplete[version]
        assert check_release_plan.validate_pqc(incomplete), version
    for target in (review, "0.433.0", "1.0.0-rc.1", "1.0.0"):
        assert check_release_plan.validate_pqc({**graph, target: set()}), target

    valid = """### v0.1.0 — Foundation
Status: planned.
Prerequisites: none
Goal: Start.
Deliverables:
- A runnable binary.
Verification:
- Launch it.
Exit criteria:
- Version matches manifest.
- `v0.1.0 implementation stop reached. Run pentest for this exact commit.`
"""
    assert check_release_plan.validate(valid) == []
    assert check_release_plan.validate(valid, production=True)
    assert any("pentest stop" in error for error in check_release_plan.validate(valid.replace("Run pentest", "Skip pentest")))
    assert any("missing Goal:" in error for error in check_release_plan.validate(valid.replace("Goal:", "Aim:")))
    assert any("duplicate" in error for error in check_release_plan.validate(valid + valid))

    def milestone(version, dep):
        return valid.replace("v0.1.0", "v" + version).replace("none", "v" + dep)

    second = milestone("0.1000.0", "0.1.0")
    rc = milestone("1.0.0-rc.1", "0.1000.0")
    plan = "## Start here\n" + valid + second + "## Candidate\n" + rc
    guide = (
        "| [Start here](RELEASE_PLAN.md#start-here) | `0.1.0` – `0.1000.0` |\n"
        "| [Candidate](RELEASE_PLAN.md#candidate) | `1.0.0-rc.1` – `1.0.0-rc.1` |\n"
    )
    assert not check_release_plan.validate_guide(plan, guide)
    for invalid in ("", guide * 2, guide.replace("0.1000.0", "0.2.0"), guide.replace("#candidate", "#c")):
        assert check_release_plan.validate_guide(plan, invalid)
    assert not check_release_plan.validate(valid + second + rc + milestone("1.0.0", "1.0.0-rc.1"))
    for broken in (
        second.replace("v0.1.0", "v0.1000.0"),
        second.replace("v0.1.0", "v1.0.0-rc.1"),
        second.replace("v0.1.0", "v0.1.0, v0.1.0"),
        second.replace("0.1000.0", "0.01.0"),
        second.replace("### v", "### "),
        second.replace("Start.", ""),
        second.replace("- Version matches manifest.", ""),
        second + "another line",
        second + milestone("0.20.0", "0.1.0"),
    ):
        assert check_release_plan.validate(valid + broken), broken
    print("release plan validation tests passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
