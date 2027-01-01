# Simple Human-Controlled Release Workflow

Status: mandatory release process

The release process has one human decision-maker and no automatic tag or push.

## Normal Release

1. Codex implements the version, updates documentation and release notes, runs
   local checks and executable acceptance profiles, and commits the candidate
   locally so the tester can identify the exact source.
2. Codex shares the candidate hash and requests a pentest. No tag or push
   is created.
3. The user arranges the pentest.
4. If findings exist, the user places `PENTEST.md` at the repository root.
   Codex reads it, updates the permanent `security/pentest/vX.Y.Z.md` report,
   fixes the findings, adds regression/acceptance tests, reruns local checks,
   removes the temporary file and commits the corrected candidate for retest.
   This loop repeats for new findings.
5. If the pentest is green, Codex records the result and tested commit in the
   permanent report, runs `scripts/release_gate.sh VERSION`, and commits the
   report. The user pushes the branch for GitHub checks.
6. If GitHub reports a failure, the user tells Codex. Codex fixes it, updates
   the permanent report with the post-pentest change and reruns local checks.
   For changed candidate inputs, commit the fix and record retest evidence
   before relying on PASS. Documentation-only fixes do not need a new test.
   Rerun the gate, commit the report and wait for the next GitHub result.
7. If GitHub is green, nothing further happens until the user explicitly tells
   Codex to tag and push. That instruction is the only tag/push authority.

`PENTEST.md` is temporary scratch, ignored by Git, and never becomes the
permanent record. Removing it after its contents and remediation status are
captured in the permanent report is an explicitly authorised cleanup step.
Known unresolved release-blocking findings always stop the workflow.

## Post-quantum evidence

Review the [post-quantum policy](POST_QUANTUM.md) and inventory delta
from the foundation onward. Record non-applicability for absent surfaces.
At v0.432.1 and for every RC and stable artifact set, require the independent
decision and live evidence for the exact candidate. A report-only commit
does not qualify changed artifacts. An authorised pentest batch changes
pentest timing only. It never removes these release requirements.

## Candidate identity

`Tested-Commit` records the commit supplied to the tester. The gate checks
ancestry and compares committed, staged, unstaged and untracked inputs.
Pentest Markdown records, Markdown under docs and release-notes, the README
and changelog may change for documentation and reporting. Record these
changes in the report. If any of those files becomes a build input, remove
its exclusion before using it. For changes to code, CI, dependencies or other
candidate inputs, record the old hash and delta in history and obtain
coverage of the corrected commit. Never move a PASS to an untested build.
When packages exist, include their digests and compare them with the signed
manifest in the artifact qualification step. The current gate checks Git
inputs only. Human approval and actual tester evidence remain essential.

## Batched Pentest

Individual pentesting is the default. The user may explicitly authorise a
named batch of up to 15 versions to share one cumulative pentest.

The batch uses one file under `security/pentest/batches/`. It lists every
covered version explicitly in ascending release order, records the user's
authorisation, and starts with `Status: DEFERRED`. Each intermediate release
truthfully links to that report;
it must not claim an individual pentest or PASS.

The final listed version stops for a pentest covering the complete change set
from the batch baseline through the final candidate, all shipped migrations,
supported upgrade paths, and the accumulated release artifacts. Findings use
the same temporary-root-file remediation loop. The batch report changes to
`Status: PASS` only after the cumulative pentest is green. A sixteenth release,
an unlisted release, or the final listed release with a deferred report fails
the gate.

The user's batch instruction is required each time; batching is never inferred
from previous releases. A batch does not hide known findings or weaken tests,
CI, audit, acceptance, documentation, or release-note requirements.

## Permanent Report Fields

An individual PASS report contains:

```text
Status: PASS
Mode: individual
Tested-Commit: <40 lowercase hexadecimal characters>
Tester: <name or organisation>
Scope: <tested surfaces and topology>
Date: <YYYY-MM-DD>
```

A batch report contains:

```text
Status: DEFERRED | PASS
Mode: batch
Covered-Versions: vX.Y.Z, vX.Y.Z, ...
Authorization: <user instruction and date/context>
Baseline: <tag or 40-character commit>
```

Use each header field once. Keep older results in dated history entries
without repeating those headers. When a batch becomes PASS it also records
`Tested-Commit`, `Tester`, `Scope`,
and `Date`. Both report forms maintain findings, remediations, retest results,
and post-pentest GitHub fixes without deleting history.
