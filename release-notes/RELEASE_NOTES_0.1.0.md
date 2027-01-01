# Aetherheim 0.1.0 Release Notes

Status: planned

## Summary

`0.1.0` establishes the repository, policy, documentation, and modular Rust
foundation for Aetherheim. It is not a usable CMS release.

## Added

- Rust 1.101.0, edition 2024, resolver 3 workspace.
- Minimal-dependency main facade/binary plus focused first-party support crates;
  the initial graph happens to contain no external crates.
- `no_std` core, bounds, identifier, and proof-readiness contracts.
- EUPL-1.2 project licensing and independent theme/plugin licensing guidance.
- Linux, Windows, BSD, and macOS server target policy plus freestanding
  `no_std` checks to avoid OS lock-in; Android and iOS are explicitly deferred
  to post-1.0 native client applications rather than server/embedding targets,
  and Aesynx is not an existing target or support claim.
- CI, security policy, dependency denial, release gates, and CodeQL-default
  setup guidance.
- Detailed implementation and version plans with human-controlled pentest
  stops and optional explicitly authorised cumulative batches.
- A full documentation-to-roadmap audit with an early requirement/scenario
  registry, a loopback-only SQLite CMS developer preview before secondary
  databases, and separate admission, implementation, live qualification,
  domain-state-machine, platform-packaging, and recovery milestones.
- Optional future Valkey cache, OpenBao bootstrap, multi-node, and Fluxheim
  deployment tracks with separate security and conformance gates.
- A proportional `sanitization` secret-memory policy and direct/transitive
  `zeroize` prohibition.
- A runnable foundation black-box acceptance suite and mandatory future
  real-process/live-provider scenario policy.
- A single human-controlled release gate with temporary root `PENTEST.md`
  remediation, permanent reports, GitHub wait, explicit tag/push authority, and
  optional user-authorised cumulative batches capped at 15 releases.
- crates.io publication disabled for every package.

## Roadmap and compatibility

The pre-1.0 plan now requires complete no-code, multilingual and
[optional assistant](../docs/AI_ASSISTANTS.md) journeys. The last eight
pre-candidate milestones move to v0.427.0–v0.434.0. These are roadmap
changes only. The foundation has no model, agent, updater or website UI.

The [version guide](../docs/VERSION_PLAN.md) indexes the reordered, untagged
work. The first local publication is planned for v0.33.0. Existing private
foundation callers should replace numeric assurance ordering with explicit
evidence handling. Decision labels no longer have a boolean proceed method.
The CLI rejects trailing arguments and omits unknown input from diagnostics.
No stored user data requires migration. To undo the foundation update, build
the prior source and its matching toolchain and SBOM together.

## Security Notes

- Adopted the [post-quantum policy](../docs/POST_QUANTUM.md). Roadmap checks
  now require the 31 safety gates to lead to production qualification.
  This is a planning check only. No product cryptography is implemented.
- Release evidence now checks candidate inputs against Git history. The
  [release process](../docs/release-workflow.md) describes report-only changes.
- GitHub gate portability was corrected after the initial CI run exposed an
  undeclared ripgrep dependency; shell gates now use standard `grep` and reject
  reintroduction of `rg` commands.
- GitHub installs and freshness-checks the exact `cargo-sbom 0.10.0` tool used
  by the mandatory committed-SBOM drift gate.
- No external Rust crates are needed by the initial foundation; future crates
  require discussion, exact pinning, admission review, and boundary tests.
- Both checked `openbao` 2.3.1 profiles still bring in `zeroize` through
  `reqwest` and `rustls-pki-types`. OpenBao remains optional and blocked.
- Updated cargo-deny to 0.22.3 and cargo-audit to 0.23.0. Scheduled CI
  checks tool freshness weekly.
- All networking, authentication, storage, rendering, upload, extension, and
  commerce behavior remains unimplemented and fail closed.
- Skrifheim is not integrated and is not a 1.0 dependency.
- This release is not suitable for production use.

## Verification

```bash
scripts/checks.sh
scripts/release_0_1_gate.sh
```
