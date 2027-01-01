# Aetherheim Release Plan To 1.0, Native Clients, And Optional Assurance

Status: planning document

This plan is intentionally granular. Aetherheim is security-sensitive content
infrastructure, so every version must be small enough to implement, review,
test, pentest, and stop cleanly. The list is not a maximum: split a release or
insert a patch version whenever a change no longer fits one safe review pass.

Tags use:

```text
v0.N.0       one pre-1.0 implementation milestone
v0.N.P       compatible correction or additional safety gate
v1.0.0-rc.N exact production candidate
v1.0.0       first serious production release
v1.1.0..v1.23.0 planned post-1.0 native client milestone
v1.100.0+       optional later post-1.0 capability milestone
```

The [version guide](VERSION_PLAN.md) indexes the sequence by user outcome.
The [assistant plan](AI_ASSISTANTS.md) defines the required pre-1.0 tasks,
third-party model lifecycle and live evaluation rules. AI is optional for every
installation. Shipping the tested local path is a requirement for 1.0.
The [post-quantum policy](POST_QUANTUM.md) applies from v0.1.0.
Its numbered safety gates are mandatory. No compatibility exception,
blocked provider, optional integration or pentest batch waives a required
1.0 result. Review the policy again when guidance or support changes.
The first release remains v0.1.0. Unreleased work was reordered before the
first tag. Once a version has evidence or a tag, its identity is permanent.

Prerequisites list direct inputs. Earlier shared contracts and the inherited
gate continue to apply. The planned order allows independent work to proceed
when an optional provider is blocked. Record the exclusion before release,
keep the feature disabled, and schedule a new version if its slot has passed.
Never count a blocked provider as passing or skip tests for an enabled one.

Each contract starts with the surfaces available at its milestone. Use
fixtures for future consumers and add their real journeys when they arrive.
Repeat the shared suites at each new provider, transport and topology.
Every persistent change includes migration, recovery and rollback evidence.
Development previews use only local test data. Remote management stays
disabled until identity, policy, secure transport and isolation are active.

Each milestone identifies a committed candidate for testing. A capability becomes
supported only when its owning implementation, live qualification, packaging,
documentation, and profile gates pass. The pentest workflow remains mandatory
for every version unless the user explicitly authorises a named batch of at
most 15 versions.

Milestones are split whenever one stop would admit a dependency and implement
it, combine independent state machines/domains, qualify multiple platforms or
providers, or require unrelated migration/rollback and threat reviews. A stop
should normally introduce one authority boundary or one independently
reversible behavior.

No version is published to crates.io. Record source, notes, SBOM and applicable pentest evidence from the first release. Add signed packages, containers and provenance as each distribution method is implemented.

## Inherited Release Gate

Apply these checks at the corresponding stage of the release workflow.
Pentest evidence follows implementation. GitHub results follow the user's
branch push. Neither is required to request the initial pentest.

- an ADR/design note and threat-model delta before implementation;
- tests written for new authority, data, parser, resource, migration, and
  failure paths;
- `scripts/checks.sh`, formatting, Clippy, unit/integration/doc tests, platform
  checks, line-limit checks, dependency/no-publish policy, and docs validation;
- live `scripts/check_latest_tools.sh` verification of stable Rust, Cargo
  tool versions and action pin format, plus review of upstream action updates;
- current-official-source review for any standard/control baseline touched by
  the release, with version changes recorded rather than silently reinterpreted;
- `cargo deny check` and `cargo audit` across the complete admitted dependency
  graph;
- manifest and lockfile proof that direct and transitive `zeroize` are absent;
- `scripts/acceptance.sh all` black-box evidence from real Aetherheim processes
  and, for every claimed integration, live supported provider versions; mocks
  and skipped scenarios cannot establish support;
- a current SBOM and supply-chain review;
- a cryptographic inventory delta or explicit no-change review, relevant
  live protection evidence and a check for expired migration exceptions;
- release notes, limitations, migration/rollback instructions, and explicit
  non-claims;
- GitHub CI success and CodeQL default setup review;
- `scripts/check_pentest_evidence.py VERSION` acceptance of either an individual
  PASS report or an explicitly user-authorised batch report covering no more
  than 15 listed releases; the final batched release requires cumulative PASS;
- no unresolved release-blocking finding known from review, testing, pentest,
  or GitHub.

The final line of each milestone is a mandatory pentest handoff by default. An
explicit user batch authorisation changes that stop to a truthful intermediate
deferral for listed releases only. Findings arrive through root `PENTEST.md`,
are fixed and copied into permanent history, and the scratch file is removed.
After a green report Codex commits the report and waits for GitHub; GitHub failures are
fixed and recorded. Tagging and pushing happen only after GitHub is green and
the user explicitly instructs it. See
[release-workflow.md](release-workflow.md).

## Required Milestone Format

Each milestone contains Status, Prerequisites, Goal, Deliverables, Verification, and Exit
criteria. Release-specific verification is additive to the inherited gate.

## Foundation and release evidence

### v0.1.0 — Repository Foundation

Status: in implementation.

Prerequisites: none

Goal: Establish the serious workspace and policy baseline.

Deliverables:

- Record the mandatory post-quantum baseline and exposure priorities in the security policy before runtime development.
- Pinned Rust 1.101.0; EUPL-1.2; modular crates; CI; security, licensing, toolchain, modularity, threat, and release documentation; crates.io publication disabled.

Verification:

- Check the planned versus implemented inventory against the actual workspace. The foundation must make no post-quantum support claim.
- Run the full local gate, host tests, manifest policy test, and README/document-link checks.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- All seven packages build privately on the pinned compiler and the CLI reports foundation-only scope.
- `v0.1.0 implementation stop reached. Run pentest for this exact commit.`

### v0.1.1 — Cryptographic inventory and exposure register

Status: planned.

Prerequisites: v0.1.0

Goal: Make every use of cryptography visible before dependency selection.

Deliverables:

- Record a machine-readable inventory of current and planned purposes, trust owners, providers, formats, external hops and data lifetimes. Separate product, build, platform and third-party controls.

Verification:

- Reconcile the seven-package workspace, build tooling and roadmap. Label absent implementations and unknown external controls explicitly.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every boundary has an owner and review point. Neither a blank register nor an absent implementation counts as protected.
- `v0.1.1 implementation stop reached. Run pentest for this exact commit.`

### v0.1.2 — Post-quantum migration policy

Status: planned.

Prerequisites: v0.1.1

Goal: Set mandatory protection targets before choosing providers.

Deliverables:

- Adopt the post-quantum policy, prioritise captured traffic and long-lived secrets, define trust lifetimes, profile floors, standards review dates, expiry and treatment of legacy reads.

Verification:

- Classify a public page, sign-in, offline update, long-retained backup and external payment endpoint. Review the current EU, NIST and IETF sources.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A reviewer can distinguish key establishment, authentication, signing and stored-data protection. Compatibility cannot satisfy a mandatory gate.
- `v0.1.2 implementation stop reached. Run pentest for this exact commit.`

### v0.2.0 — Release Evidence Gate

Status: planned.

Prerequisites: v0.1.0, v0.1.2

Goal: Make a release claim impossible without its evidence.

Deliverables:

- Release-note validator; individual and cumulative pentest-report schemas; temporary `PENTEST.md` guard; 15-release batch limit; tag-existence guard; permanent report workflow; release-candidate parsing and candidate history checks. Verify the signed build manifest when packages exist.

Verification:

- Exercise pass/fail fixtures for missing notes, malformed versions, temporary findings, absent evidence, unauthorised deferral, overlapping/oversized batches, and a deferred final batch release.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A mismatched candidate, stale report or deferred final batch fails before tagging.
- `v0.2.0 implementation stop reached. Run pentest for this exact commit.`

### v0.3.0 — Tool Freshness Gate

Status: planned.

Prerequisites: v0.2.0

Goal: Make stable Rust and security tooling drift visible.

Deliverables:

- Official stable-manifest check; exact external Cargo-tool version checks; full-SHA GitHub Action validation; monthly maintenance policy.

Verification:

- Run offline parser fixtures and the live latest-tool query; reject stale pins and malformed action references.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Live version checks and offline fixtures identify each stale tool by name.
- `v0.3.0 implementation stop reached. Run pentest for this exact commit.`

### v0.4.0 — Dependency Admission Gate

Status: planned.

Prerequisites: v0.3.0

Goal: Keep the external Cargo graph minimal, current, discussed, and reviewed.

Deliverables:

- Manifest scanner; exact crates.io pins; admission register; path-within-workspace validation; git/custom-registry rejection; vendoring guard; Cargo metadata cross-check.

Verification:

- Test admitted, unadmitted, inexact, git, custom-registry, conflicting-version, path-escape, and stale-register fixtures.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every resolved external package is attributable to a reviewed dependency graph.
- `v0.4.0 implementation stop reached. Run pentest for this exact commit.`

### v0.5.0 — Dependency Usability And Exception Review

Status: planned.

Prerequisites: v0.4.0

Goal: Prevent a minimal-crate rule from forcing unsafe custom implementations or unusable builds.

Deliverables:

- Measured build/runtime cost review; duplicate-version and feature-unification policy; user-approved, time-bounded transitive-exception ADR schema; owner, expiry, replacement plan, and recurring review. The direct and transitive `zeroize` ban remains non-exemptible.

Verification:

- Fixtures reject silent, expired, unowned, unmeasured, or authority-broadening exceptions and prove an approved exception is visible in metadata, SBOM, documentation, and release evidence.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- No exception can be created implicitly by Cargo resolution or used to avoid the required dependency discussion.
- `v0.5.0 implementation stop reached. Run pentest for this exact commit.`

### v0.6.0 — Dependency feasibility survey

Status: planned.

Prerequisites: v0.4.0, v0.5.0, v0.1.2

Goal: Identify blocked implementation paths before choosing providers.

Deliverables:

- Record exact feature trees for sanitization, SQLite, HTTP, TLS, password hashing, WebAuthn, database drivers, OpenBao, Wasm and isolated CPU inference. Assess availability of small third-party models, usable formats, redistribution terms and a no-network runner without selecting or adding one. Separate optional dependencies from critical ones and record alternatives for discussion.

Verification:

- Reproduce locked target and feature graphs, including the OpenBao 2.3.1 TLS conflict. Verify the survey leaves Cargo.lock unchanged.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Each boundary has an owner, evidence and a viable candidate or explicit blocker. Admission still requires discussion.
- `v0.6.0 implementation stop reached. Run pentest for this exact commit.`

### v0.6.1 — Post-quantum provider feasibility

Status: planned.

Prerequisites: v0.6.0, v0.1.2

Goal: Find conflicts before committing to a cryptographic stack.

Deliverables:

- Survey maintained TLS, ML-KEM, ML-DSA, alternative SLH-DSA and key-service implementations by target, feature graph, trust boundary, key custody and resource needs. Record standards status and errata.

Verification:

- Reproduce candidate graphs including native and optional components, examine direct and transitive zeroize restrictions and check that no product dependency was added.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Each required primitive has a review path or a named blocker. No homemade cryptography or policy waiver substitutes for admission.
- `v0.6.1 implementation stop reached. Run pentest for this exact commit.`

### v0.7.0 — No-Publish Gate

Status: planned.

Prerequisites: v0.4.0

Goal: Prevent accidental crates.io publication.

Deliverables:

- Explicit `publish = false` validation for every package; workspace-member inventory; CI and release checks; packaging non-claim.

Verification:

- Remove or alter `publish = false` in fixtures and verify the gate rejects the workspace.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every member explicitly disables publishing and a fixture enabling it fails CI.
- `v0.7.0 implementation stop reached. Run pentest for this exact commit.`

### v0.8.0 — Modularity Gate

Status: planned.

Prerequisites: v0.7.0

Goal: Keep implementation reviewable as the product grows.

Deliverables:

- 500-line ceiling for code files including scripts; 300-line split warning; facade boundary checks; dependency-direction inventory; crate-purpose registry.

Verification:

- Test line-limit, missing-boundary, facade-implementation, and outward-core dependency violations.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- An oversized source or implementation hidden in the facade fails CI.
- `v0.8.0 implementation stop reached. Run pentest for this exact commit.`

### v0.9.0 — Cargo Metadata Architecture Gate

Status: planned.

Prerequisites: v0.8.0

Goal: Enforce crate boundaries from the resolved workspace graph before the workspace grows.

Deliverables:

- Package-purpose registry; allowed dependency layers; facade-purity and feature checks; workspace inheritance checks; duplicate-package report; no_std/std boundary classification; machine-readable exceptions.

Verification:

- Deliberately violate every dependency direction, facade, feature, inheritance, purpose, and portability rule and prove the metadata gate rejects it with an actionable diagnostic.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every workspace member is classified and no new crate can enter without a declared layer and purpose.
- `v0.9.0 implementation stop reached. Run pentest for this exact commit.`

### v0.10.0 — Platform Compile Matrix

Status: planned.

Prerequisites: v0.9.0

Goal: Prove target portability from the first development line.

Deliverables:

- Linux GNU/musl, Windows GNU/MSVC, FreeBSD, NetBSD, macOS, and
  freestanding core target checks. Android and iOS are intentionally excluded:
  they are future native client products, not server or embedding targets.

Verification:

- Compile the supported workspace subset for every declared target and verify unsupported host adapters fail explicitly.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- All server target checks and freestanding contract builds pass for the release.
- `v0.10.0 implementation stop reached. Run pentest for this exact commit.`

### v0.11.0 — Unsafe and Secret Policy

Status: planned.

Prerequisites: v0.10.0

Goal: Make unsafe code and secret exposure exceptional.

Deliverables:

- Workspace unsafe prohibition; future exception protocol; redacted Debug rules; secret-file scanning; diagnostic/export non-disclosure rules.

Verification:

- Compile and source fixtures prove unsafe, plaintext secret formatting, and secret-like committed files are rejected.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Each unsafe or secret-bearing fixture is rejected with a redacted diagnostic.
- `v0.11.0 implementation stop reached. Run pentest for this exact commit.`

### v0.12.0 — Sanitization Secret Memory Baseline

Status: planned.

Prerequisites: v0.11.0, v0.6.0, v0.6.1

Goal: Establish proportional secret-memory handling through the project-owned `sanitization` crate without admitting `zeroize`.

Deliverables:

- Exact crate/feature admission, Aetherheim-owned secret wrappers, data-classification policy, bounded exposure, redacted formatting, direct and transitive `zeroize` lockfile gate, target guarantees, and performance budgets.

Verification:

- Manifest, source, and lockfile fixtures reject `zeroize`; lifecycle, redaction, allocation-failure, cancellation, platform, memory, latency, and throughput tests justify each enabled sanitization profile.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- No forbidden dependency enters the graph and owned secrets pass lifecycle and cost tests.
- `v0.12.0 implementation stop reached. Run pentest for this exact commit.`

### v0.13.0 — Deterministic Testkit

Status: planned.

Prerequisites: v0.10.0, v0.11.0

Goal: Provide first-party testing without external test crates.

Deliverables:

- Deterministic IDs, clocks, byte mutation, fixture builders, failure injection, table/property sweep helpers, and redaction assertions.

Verification:

- Run self-tests twice and compare fixture output byte-for-byte across supported host architectures.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Repeated fixture runs reproduce IDs, timestamps and failure positions exactly.
- `v0.13.0 implementation stop reached. Run pentest for this exact commit.`

### v0.14.0 — Executable Acceptance Harness

Status: planned.

Prerequisites: v0.13.0

Goal: Make launched-system behavior mandatory evidence from the first runnable release onward.

Deliverables:

- Stable `scripts/acceptance.sh all` entry point, scenario registry and IDs, process supervisor, bounded/redacted logs, clean-state fixtures, failure artifacts, timeout/cleanup policy, support-matrix mapping, and explicit no-skip release semantics.

Verification:

- Harness self-tests prove exit status propagation, timeout, crashed child, missing provider/tool, log redaction, cleanup, parallel isolation, artifact retention, and skipped/quarantined scenario rejection.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A missing prerequisite or crashed child produces failure evidence and leaves no running child.
- `v0.14.0 implementation stop reached. Run pentest for this exact commit.`

### v0.15.0 — Foundation Requirement And Scenario Registry

Status: planned.

Prerequisites: v0.14.0

Goal: Establish traceability before product milestones accumulate.

Deliverables:

- Minimal machine-readable requirement, threat, control, scenario, owning-version, implementation, evidence, status, and exception records; stable IDs; orphan/duplicate/stale checks; generated coverage summary; migration path to the later standards catalog.

Verification:

- Self-tests reject missing or multiple owners, absent threats/scenarios, stale evidence, unknown versions, expired exceptions, changed behavior without scenario updates, and generated-report drift.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every subsequent milestone must register its requirements and scenarios in the same change; traceability is never reconstructed retrospectively.
- `v0.15.0 implementation stop reached. Run pentest for this exact commit.`

### v0.15.1 — Cryptographic inventory drift gate

Status: planned.

Prerequisites: v0.15.0, v0.6.1

Goal: Keep the register current throughout development.

Deliverables:

- Connect crypto usage records to the scenario registry, provider admissions, build manifests, endpoints and signed evidence when available. Require a reviewed delta or explicit no-change result per release.

Verification:

- Exercise new unmanaged keys, a changed protocol, expired compatibility, unknown provider, missing evidence and a truthful foundation-only state.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- An unreviewed cryptographic change fails validation. Planned entries cannot be promoted by metadata alone.
- `v0.15.1 implementation stop reached. Run pentest for this exact commit.`

### v0.16.0 — Runnable Skeleton

Status: planned.

Prerequisites: v0.15.0, v0.15.1

Goal: Produce one truthful binary without implying CMS functionality.

Deliverables:

- `aetherheim help`, `--version`, and `doctor`; typed process roles; stable exit codes; no network listeners or hidden services.

Verification:

- Black-box acceptance launches the compiled executable and covers every command, unknown input, output/exit contracts, restart, diagnostics, and absence of ambient network/storage behavior; unit/golden tests are additional evidence.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every documented CLI path has a tested exit code and starts without opening a listener.
- `v0.16.0 implementation stop reached. Run pentest for this exact commit.`

### v0.17.0 — Typed Configuration Contract

Status: planned.

Prerequisites: v0.16.0

Goal: Define configuration sources and validation before network or storage adapters exist.

Deliverables:

- Versioned typed schema; defaults; file/environment/CLI precedence; explicit secret references; unknown/deprecated field policy; tenant-independent bootstrap scope; path/origin metadata; redacted effective-config report; migration and rollback rules.

Verification:

- Unknown, duplicate, conflicting, malformed, oversized, deprecated, secret-bearing, path-confused, platform-specific, and old/new schema fixtures fail or migrate exactly as documented.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Later adapters consume validated typed configuration and cannot read ambient environment variables independently.
- `v0.17.0 implementation stop reached. Run pentest for this exact commit.`

### v0.18.0 — Process Role Lifecycle And Health

Status: planned.

Prerequisites: v0.17.0

Goal: Give serve, worker, scheduler, and future realtime roles one bounded lifecycle contract.

Deliverables:

- Startup phases; dependency initialization; liveness/readiness distinction; signal/control handling; graceful drain and deadline; child-process ownership; exit taxonomy; restart safety; role compatibility and unsupported-role rejection.

Verification:

- Partial startup, duplicate start, signal at every phase, hung dependency, child crash, drain timeout, forced termination, restart, and incompatible-role scenarios pass on supported host platforms.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every future executable role plugs into the same observable lifecycle rather than inventing shutdown and readiness behavior.
- `v0.18.0 implementation stop reached. Run pentest for this exact commit.`

### v0.19.0 — Structured Diagnostics And Redaction

Status: planned.

Prerequisites: v0.18.0

Goal: Provide useful operator diagnostics without leaking secrets or unbounded attacker-controlled data.

Deliverables:

- Structured event envelope; severity/component/operation/correlation fields; classification-aware redaction; bounded values/cardinality; safe console and machine formats; panic/abort boundary; diagnostic bundle manifest and retention controls.

Verification:

- Control-character/log injection, oversized/high-cardinality fields, secrets/tokens/personal data, malformed Unicode, nested errors, panic paths, concurrent output, and diagnostic export fixtures pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- All later crates use the shared diagnostic contract; ad hoc secret-bearing formatting is rejected.
- `v0.19.0 implementation stop reached. Run pentest for this exact commit.`

## First local page

### v0.20.0 — Stable Error Taxonomy

Status: planned.

Prerequisites: v0.19.0

Goal: Define non-panicking public and internal error classes.

Deliverables:

- Bounded error codes; safe display text; internal correlation references; source-chain redaction; compatibility rules.

Verification:

- Table-test every error code, redaction path, formatting mode, and unknown-code handling.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- All displayed errors map to stable bounded codes without revealing internal sources.
- `v0.20.0 implementation stop reached. Run pentest for this exact commit.`

### v0.21.0 — Resource Budget Types

Status: planned.

Prerequisites: v0.20.0

Goal: Require explicit limits at untrusted boundaries.

Deliverables:

- Byte, item, depth, allocation, work, time, and output budgets with checked accounting.

Verification:

- Sweep boundary values and prove exhaustion is atomic, deterministic, and non-panicking.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A rejected charge leaves the remaining budget unchanged.
- `v0.21.0 implementation stop reached. Run pentest for this exact commit.`

### v0.22.0 — Aggregate Budgets And Streaming Admission

Status: planned.

Prerequisites: v0.21.0

Goal: Make nested and multi-stage untrusted input obey one cumulative resource envelope.

Deliverables:

- Encoded-size, element, nesting, traversal, expansion, allocation, work, output, and deadline accounting; budget subdivision; streaming/preflight interfaces; bounded partial-read policy.

Verification:

- Deep/wide/compressed-shaped inputs, deceptive length prefixes, repeated small allocations, cumulative host calls, cancellation, and one-over-limit sweeps fail before uncontrolled allocation or partial authority change.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every later parser and boundary can consume the same checked aggregate budget without inventing private limit semantics.
- `v0.22.0 implementation stop reached. Run pentest for this exact commit.`

### v0.23.0 — Opaque Identifier Domains

Status: planned.

Prerequisites: v0.22.0

Goal: Separate tenant, site, content, revision, actor, and operation identities.

Deliverables:

- Nonzero 128-bit wrappers; parse/format contracts; no embedded authority; generation-provider boundary.

Verification:

- Round-trip valid fixtures; reject zero, malformed, ambiguous, and cross-domain uses at compile or parse time.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Invalid IDs cannot cross domain boundaries through parsing or construction.
- `v0.23.0 implementation stop reached. Run pentest for this exact commit.`

### v0.24.0 — Entropy Provider And Random Token Generation

Status: planned.

Prerequisites: v0.23.0, v0.12.0

Goal: Provide cryptographically secure host randomness without making IDs, sessions, challenges, or tokens depend on ambient ad hoc calls.

Deliverables:

- OS/provider admission; startup health and no-weak-fallback policy; bounded fill/generation interface; fork/snapshot/clone considerations; domain-separated token purposes; deterministic test provider isolation; platform support and failure diagnostics.

Verification:

- Provider unavailable/short/error/repetition fixtures, fork/snapshot simulations, concurrent generation, token-domain confusion, deterministic-provider production exclusion, collision handling, redaction, and platform tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Security tokens and identifiers cannot be generated when approved entropy is unavailable, and test randomness cannot enter production builds.
- `v0.24.0 implementation stop reached. Run pentest for this exact commit.`

### v0.25.0 — Time and Duration Contracts

Status: planned.

Prerequisites: v0.23.0

Goal: Represent time without provider assumptions.

Deliverables:

- Instant, duration, timezone-reference, schedule, trusted-time confidence, and clock-provider contracts.

Verification:

- Test overflow, ordering, DST-shaped fixtures, untrusted client time, and unavailable trusted clocks.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Overflow and insufficient time confidence have explicit outcomes on every target.
- `v0.25.0 implementation stop reached. Run pentest for this exact commit.`

### v0.26.0 — Host Clock, Timezone, And Monotonic-Time Providers

Status: planned.

Prerequisites: v0.25.0

Goal: Map host wall, monotonic, timezone, and trusted-database time into explicit domain contracts.

Deliverables:

- Wall/monotonic/database-time provider interfaces; confidence/source; timezone-data version; skew/backward-jump policy; deadline conversion; schedule evaluation inputs; deterministic test clocks; platform and update behavior.

Verification:

- Backward/forward jumps, suspend/resume, overflow, timezone database update, DST gap/fold, clock skew, unavailable database time, deadline conversion, concurrent timers, and platform fixtures pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Security expiry, leases, schedules, and deadlines name their accepted time source and never silently substitute client wall time.
- `v0.26.0 implementation stop reached. Run pentest for this exact commit.`

### v0.27.0 — First page document

Status: planned.

Prerequisites: v0.22.0, v0.23.0, v0.25.0

Goal: Make a page editable without a schema designer.

Deliverables:

- Constrain the canonical envelope to one site, stable page and revision IDs, bounded plain title and body, a fixed route and a format version. Capture fixtures for later schema migration.

Verification:

- Round-trip Unicode, reject duplicate IDs and invalid lengths, compare saved and restored fields byte for byte.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The same fixture can drive CLI and browser tests and survive a format upgrade.
- `v0.27.0 implementation stop reached. Run pentest for this exact commit.`

### v0.28.0 — Local author permissions

Status: planned.

Prerequisites: v0.27.0, v0.24.0

Goal: Isolate one development site before persisting pages.

Deliverables:

- Bind a local author capability to a single site and process. Separate draft reads, edits and public reads. Require explicit permission for each operation.

Verification:

- Try another site, an expired capability and an unpublished revision. Confirm no write or private read succeeds.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Only the authorised editor can see drafts. Anonymous reads resolve solely to the published revision.
- `v0.28.0 implementation stop reached. Run pentest for this exact commit.`

### v0.29.0 — SQLite Engine And Driver Admission

Status: planned.

Prerequisites: v0.6.0, v0.28.0

Goal: Admit a mature SQLite foundation and define file/engine ownership safely.

Deliverables:

- Exact reviewed crate/library and feature graph; database-file ownership; bundled/system/process boundary decision; native/unsafe/build-script review; version identity; path and extension-loading policy; locking/threading assumptions; platform and CVE-response plan. Aetherheim does not implement a database engine.

Verification:

- Reject wrong library identity/version, unsafe paths, extension loading, unsupported modes, ambiguous ownership, unsafe feature drift, and unsupported platform behavior.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The precise SQLite library and its enabled features are recorded and reproducible.
- `v0.29.0 implementation stop reached. Run pentest for this exact commit.`

### v0.30.0 — SQLite Connection And Statement Boundary

Status: planned.

Prerequisites: v0.29.0

Goal: Implement bounded statement preparation and parameter binding.

Deliverables:

- Aetherheim-owned adapter around the admitted driver; connection ownership; typed parameters; exact result decoding; limits; cancellation/interruption; busy policy; transaction state; and redacted errors.

Verification:

- Injection fixtures, oversized rows, type mismatch, cancellation, and malformed provider responses fail safely.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A cancelled statement cannot contaminate the next transaction.
- `v0.30.0 implementation stop reached. Run pentest for this exact commit.`

### v0.31.0 — SQLite Schema Bootstrap

Status: planned.

Prerequisites: v0.30.0

Goal: Create deterministic installation metadata.

Deliverables:

- Schema version table, tenant/site roots, migration lock, integrity metadata, and transactional bootstrap.

Verification:

- Fresh, repeated, interrupted, and corrupted bootstrap scenarios are deterministic and recoverable.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Repeated initialisation converges on one valid site root after interrupted setup.
- `v0.31.0 implementation stop reached. Run pentest for this exact commit.`

### v0.32.0 — SQLite page revisions

Status: planned.

Prerequisites: v0.31.0, v0.27.0, v0.28.0

Goal: Persist the first canonical page through the SQLite adapter.

Deliverables:

- Use one transaction for expected revision, immutable content, publication pointer and operation ID. Record a bounded local audit entry and retain migration fixtures.

Verification:

- Race two edits, stop the process during publication and restart. Replay an operation with identical and changed input.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- One edit wins, the other reports a conflict and restart exposes only a complete committed revision.
- `v0.32.0 implementation stop reached. Run pentest for this exact commit.`

### v0.33.0 — First working local CMS

Status: planned.

Prerequisites: v0.32.0

Goal: Let a developer publish a page and recover the previous version.

Deliverables:

- Provide local-only dev commands to initialise a site, edit, publish, read, unpublish and restore. Keep this development interface out of production packages.

Verification:

- Drive the compiled binary from a clean directory, compare public and draft reads before and after restart, then restore and publish the prior revision.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- One launchable scenario demonstrates a durable page, stale-edit refusal and revision recovery with no network service.
- `v0.33.0 implementation stop reached. Run pentest for this exact commit.`

### v0.34.0 — HTTP Runtime Admission

Status: planned.

Prerequisites: v0.6.0, v0.22.0

Goal: Admit a mature HTTP server/runtime boundary without coupling domain code to a framework.

Deliverables:

- Exact reviewed runtime/server crates and features; reviewed loopback preview subset and supported production HTTP versions; async/executor ownership; unsafe/native/build-script and transitive review; connection/task/body limits; cancellation; upgrade/streaming scope; platform and CVE-response policy.

Verification:

- Admission fixtures, protocol corpus, malformed framing, request smuggling, slow clients, cancellation, task leak, unsupported upgrade/version, dependency feature drift, and platform tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The runtime remains behind `aetherheim-http`; application services and portable contracts expose no framework types.
- `v0.34.0 implementation stop reached. Run pentest for this exact commit.`

### v0.35.0 — Loopback-Only Preview Transport

Status: planned.

Prerequisites: v0.34.0, v0.33.0

Goal: Enable an early browser/API developer preview without creating a production network support claim.

Deliverables:

- Development-only binary/profile; loopback binding; random per-start origin and one-time capability; no proxy trust, remote bind, production feature, or packaged-service inclusion; bounded HTTP subset; CSRF/origin policy; explicit warning and clean teardown.

Verification:

- Non-loopback bind, forwarded-header spoofing, origin/CSRF confusion, token replay, port race, malformed/oversized request, restart, production-artifact inclusion, and missing-warning tests fail safely.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The preview is usable locally but technically incapable of becoming an accidental remotely supported deployment.
- `v0.35.0 implementation stop reached. Run pentest for this exact commit.`

### v0.36.0 — First browser editing session

Status: planned.

Prerequisites: v0.35.0, v0.32.0, v0.28.0

Goal: Test the authoring experience while the content model is small.

Deliverables:

- Serve a fixed first-party template on the preview listener. Use text-only inputs, escaped text nodes, explicit Save and Publish controls and visible draft state. Disable uploads, extensions and arbitrary markup.

Verification:

- Launch a real browser, paste markup, save, preview, publish and read anonymously. Exercise keyboard navigation, stale edits, session expiry and invalid origin.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The published page contains literal user text and no active markup. An unpublished edit is invisible to a second browser.
- `v0.36.0 implementation stop reached. Run pentest for this exact commit.`

### v0.37.0 — Development site recovery

Status: planned.

Prerequisites: v0.36.0

Goal: Protect work created in the first browser preview.

Deliverables:

- Add a consistent offline SQLite snapshot of the stopped development site, bounded manifest and restore into a fresh directory. Document scope and reject active targets.

Verification:

- Stop, copy, restore and reopen a real site. Compare published and draft revisions. Reject partial files, unsupported versions and an occupied destination.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A first-time author can recover the complete local page history without overwriting the original.
- `v0.37.0 implementation stop reached. Run pentest for this exact commit.`

## Portable contracts and security

### v0.38.0 — Identifier Generation And Domain Completion

Status: planned.

Prerequisites: v0.37.0, v0.24.0, v0.26.0

Goal: Complete identity domains and make generation safe, injectable, and operationally diagnosable.

Deliverables:

- IDs for events, jobs, leases, sessions, packages, payments, inventory, audit, idempotency, and correlation; canonical external encoding; entropy/clock provider contracts; collision response; database uniqueness rules; log-safe correlation form.

Verification:

- Known/unknown domain, ambiguous encoding, weak/repeated entropy, clock reversal, concurrent collision, persistence conflict, and cross-domain compile/parse fixtures pass; no identifier is accepted as authorization or a secret.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every currently planned authority-bearing aggregate has a separate ID type and deterministic test provider before application state is introduced.
- `v0.38.0 implementation stop reached. Run pentest for this exact commit.`

### v0.39.0 — Portable Scalar Values

Status: planned.

Prerequisites: v0.23.0, v0.22.0

Goal: Define provider-neutral primitive content values.

Deliverables:

- Boolean, signed/unsigned integer, bounded text/bytes, decimal parts, URL/email-shaped validated domains, and opaque values.

Verification:

- Exhaust boundary conversions, canonical comparisons, and malformed representations.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Valid scalar values round-trip canonically and invalid encodings fail before storage.
- `v0.39.0 implementation stop reached. Run pentest for this exact commit.`

### v0.40.0 — Unicode Text Semantics

Status: planned.

Prerequisites: v0.39.0

Goal: Admit mature Unicode foundations and freeze canonical comparison versus display behavior.

Deliverables:

- Exact Unicode normalization/segmentation/property admissions; data-version metadata; scalar validity; canonical storage/display forms; confusable/mixed-script and bidi diagnostics; grapheme/word boundaries; encoded/display length budgets; update compatibility policy.

Verification:

- Malformed scalars, normalization equivalence, combining/deep sequences, bidi controls, confusables, mixed scripts, grapheme/word boundaries, length amplification, data-version drift, and cross-platform golden fixtures pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Security comparison never depends on display text or platform locale, and no application module invents private Unicode normalization.
- `v0.40.0 implementation stop reached. Run pentest for this exact commit.`

### v0.41.0 — URL And IDNA Semantics

Status: planned.

Prerequisites: v0.40.0

Goal: Admit mature URL/IDNA parsing and define canonical host, origin, and display forms.

Deliverables:

- Exact URL/IDNA parser/data admissions; supported schemes; canonical parse/serialize; host/port/origin comparison; percent encoding; path/query component types; IPv4/IPv6/zone policy; IDNA display diagnostics; relative-resolution and update compatibility rules.

Verification:

- Scheme/authority/userinfo confusion, backslash/control/percent encoding, IPv4/IPv6 variants, mixed-script/IDNA deviations, default ports, relative/base resolution, browser differential fixtures, resource limits, and version drift pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Routing, SSRF defenses, redirects, webhooks, media, themes, mail, and plugins use one typed URL/origin contract.
- `v0.41.0 implementation stop reached. Run pentest for this exact commit.`

### v0.42.0 — Email Address Semantics

Status: planned.

Prerequisites: v0.41.0

Goal: Define bounded email parsing, storage, comparison, and display without inventing deliverability or identity guarantees.

Deliverables:

- Exact parser admission if needed; supported syntax/internationalization profile; local/domain/display separation; IDNA domain handling; canonical comparison policy by verified communication point; length/control/header safety; redacted display; explicit non-deliverability/non-ownership claims.

Verification:

- Malformed/oversized/control characters, quoted/comment/international forms by declared scope, IDNA domains, case/comparison ambiguity, header injection, duplicate verified identities, redaction, provider round-trip, and version compatibility pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Parsing an address never proves ownership or deliverability, and identity/mail modules share the same declared syntax/comparison rules.
- `v0.42.0 implementation stop reached. Run pentest for this exact commit.`

### v0.43.0 — Bounded Collections

Status: planned.

Prerequisites: v0.42.0

Goal: Provide allocation-aware portable collections.

Deliverables:

- Caller-buffer and `alloc` profiles; maximum length; deterministic ordering; fallible growth; duplicate policy.

Verification:

- Test zero capacity, exact capacity, one-over, allocation failure simulation, and duplicate semantics.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- No collection accepts an extra element or grows past its allocation budget.
- `v0.43.0 implementation stop reached. Run pentest for this exact commit.`

### v0.44.0 — Canonical Encoding Frame

Status: planned.

Prerequisites: v0.43.0

Goal: Establish versioned deterministic binary framing.

Deliverables:

- Domain separation; required/optional feature bits; length prefixes; ordering; unknown-field rules; exact consumption.

Verification:

- Golden fixtures across targets plus malformed, duplicate, truncated, oversized, and trailing-byte rejection.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The decoder consumes exactly one canonical frame and rejects ambiguous trailing data.
- `v0.44.0 implementation stop reached. Run pentest for this exact commit.`

### v0.44.1 — Algorithm-agile wire and storage contracts

Status: planned.

Prerequisites: v0.44.0, v0.15.1

Goal: Avoid binding persistent formats to conventional key or signature sizes.

Deliverables:

- Define versioned suite and parameter identifiers, purpose, key generation, policy epoch and bounded variable-length fields for CMS envelopes. Follow provider protocols unchanged.

Verification:

- Round-trip large representative keys, signatures and certificate chains across portable targets. Reject ambiguous suites, overflow, unknown mandatory algorithms and truncation.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- No persisted schema assumes a fixed classical size. Unknown requirements are rejected before use.
- `v0.44.1 implementation stop reached. Run pentest for this exact commit.`

### v0.45.0 — Cryptographic Provider Admission Framework

Status: planned.

Prerequisites: v0.44.0, v0.6.0, v0.44.1

Goal: Standardize admission, identity, self-test, failure, and agility for signature, AEAD, MAC, KDF, and key-operation providers.

Deliverables:

- Include key establishment, explicit policy floors and separate authentication evidence alongside signature and symmetric operations.
- Algorithm/provider/version/key-reference descriptors; exact input/output contracts; known-answer and startup self-tests; allowlists; hardware/OS/service/software provider boundaries; failure/no-fallback policy; operation handles; migration/agility and evidence schema.

Verification:

- Wrong provider/key/algorithm/purpose, downgrade, malformed input/output, self-test failure, unavailable provider, key rotation, signature/MAC/tag failure, nonce misuse prevention contract, and cross-platform fixtures pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Later authentication, TLS, package, webhook, backup, payment, and release features cannot call cryptography outside an admitted typed provider boundary.
- `v0.45.0 implementation stop reached. Run pentest for this exact commit.`

### v0.45.1 — ML-KEM provider admission

Status: planned.

Prerequisites: v0.45.0, v0.6.1

Goal: Select a reviewed key-establishment implementation for the reference transport.

Deliverables:

- Review the exact FIPS 203 implementation and parameter set exposed by the intended transport provider, key isolation, self-tests, supported targets, dependencies and applicable errata. Require user approval.

Verification:

- Check upstream conformance evidence, reproduce the selected feature graph and inspect provider failure behavior.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- An admitted provider is pinned or dependent work stops. No raw KEM operation is exposed to themes or plugins.
- `v0.45.1 implementation stop reached. Run pentest for this exact commit.`

### v0.45.2 — Key-establishment provider conformance

Status: planned.

Prerequisites: v0.45.1

Goal: Verify actual provider behavior before transport integration.

Deliverables:

- Bind the provider identity and capabilities to the portable descriptor. Use provider-owned test interfaces and published conformance vectors without exporting production secrets.

Verification:

- Execute known-answer and interoperability tests on supported hosts. Check startup self-test failure and unsupported parameter refusal.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The approved implementation passes reproducible functional tests. This is not a TLS support claim.
- `v0.45.2 implementation stop reached. Run pentest for this exact commit.`

### v0.45.3 — Post-quantum signature provider admission

Status: planned.

Prerequisites: v0.45.0, v0.6.1

Goal: Select a maintained signing and verification provider.

Deliverables:

- Review ML-DSA under FIPS 204 for the mandatory reference path, key storage, offline verifier availability, platform limits, errata and feature graph. Document the FIPS 205 alternative separately.

Verification:

- Reproduce dependencies and signed upstream fixtures. Check target and licence coverage with the user before admission.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- An exact approved signing provider and verifier are recorded. SLH-DSA cannot be silently substituted.
- `v0.45.3 implementation stop reached. Run pentest for this exact commit.`

### v0.45.4 — Post-quantum signature adapter

Status: planned.

Prerequisites: v0.45.3, v0.44.1

Goal: Keep signing authority distinct from public verification.

Deliverables:

- Add typed signing handles and verification-only operations for approved purposes with explicit suite policy, key identity and bounded inputs. Leave cryptographic operations to the admitted library.

Verification:

- Verify published vectors and reject wrong purpose, unknown key generation, altered data, malformed signatures and use of verification-only credentials to sign.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A successful result identifies the exact permitted signer, suite, purpose and bytes.
- `v0.45.4 implementation stop reached. Run pentest for this exact commit.`

### v0.45.5 — Independent signature interoperability

Status: planned.

Prerequisites: v0.45.4

Goal: Establish external compatibility before using signatures for trust.

Deliverables:

- Maintain independent signer and verifier fixtures for the pinned profile, including offline verification on each claimed target.

Verification:

- Verify real signatures in both directions with independent tooling, restart disconnected and test missing mandatory components.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- No support claim rests on a self-round-trip or a simulated provider.
- `v0.45.5 implementation stop reached. Run pentest for this exact commit.`

### v0.46.0 — Digest Provider And Domain-Separated Roots

Status: planned.

Prerequisites: v0.45.0

Goal: Admit mature digest implementations and define how canonical roots are computed.

Deliverables:

- Exact algorithm/provider admission; domain-separation labels; version/algorithm identifiers; streaming/finalization interface; digest length/type separation; collision/non-claim policy; known-answer startup self-tests; migration and agility rules.

Verification:

- Known-answer and cross-provider vectors, label/type/algorithm confusion, truncation, incremental chunking, empty/large input, provider failure, version migration, serialization drift, and cross-platform fixtures pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Schema, document, release, archive, audit, package, and evidence roots use typed domain-separated digests rather than ad hoc hashing.
- `v0.46.0 implementation stop reached. Run pentest for this exact commit.`

### v0.47.0 — Money and Measurement Values

Status: planned.

Prerequisites: v0.39.0

Goal: Make money and units exact and explicit.

Deliverables:

- Currency identifier, minor/decimal scale, rounding policy descriptor, measurement unit, and immutable calculation component.

Verification:

- Property sweeps prove no floating-point path, overflow rejection, and stable rounding fixtures.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every rounding mode has exact fixtures and overflow fails before committing an amount.
- `v0.47.0 implementation stop reached. Run pentest for this exact commit.`

### v0.48.0 — Core Compatibility Harness

Status: planned.

Prerequisites: v0.46.0, v0.47.0

Goal: Freeze portable-core behavior before higher layers depend on it.

Deliverables:

- Fixture corpus; old-reader/new-reader matrix; semantic diff report; no_std builds; public API inventory.

Verification:

- Run cross-version fixtures and prove additive optional data round-trips while incompatible required data fails closed.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Older readers preserve optional data and reject unknown mandatory semantics.
- `v0.48.0 implementation stop reached. Run pentest for this exact commit.`

### v0.49.0 — Injected Portable Environment Contract

Status: planned.

Prerequisites: v0.48.0

Goal: Remove ambient platform semantics from portable domain behavior.

Deliverables:

- Explicit providers and version metadata for time, randomness, Unicode/locale data, money rules, canonical serialization, allocation policy, and deterministic test fixtures.

Verification:

- Cross-target golden runs with varied clocks, entropy streams, locale tables, rounding rules, serializer versions, and allocation failures produce declared identical results or explicit compatibility failures.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- No portable crate consults an ambient clock, random source, locale, floating-point money path, or host serializer.
- `v0.49.0 implementation stop reached. Run pentest for this exact commit.`

### v0.50.0 — Content Schema IR

Status: planned.

Prerequisites: v0.49.0, v0.40.0

Goal: Model content types and fields independently of storage and UI.

Deliverables:

- Field families, constraints, defaults, cardinality, locale policy, retention, classification, UI hints, and API exposure.

Verification:

- Fuzz-shaped deterministic mutations and schema-validation tables cover every field and constraint family.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- All supported field families have valid and rejected fixtures including visibility and retention.
- `v0.50.0 implementation stop reached. Run pentest for this exact commit.`

### v0.51.0 — Schema Fingerprints

Status: planned.

Prerequisites: v0.50.0

Goal: Give logical schemas stable identities.

Deliverables:

- Canonical field ordering; version and compatibility metadata; constraint roots; indexing/translation/classification intents.

Verification:

- Equivalent schemas hash identically; every semantic change affects the expected root; unknown required features fail.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every semantic schema change alters its fingerprint and equivalent definitions agree.
- `v0.51.0 implementation stop reached. Run pentest for this exact commit.`

### v0.52.0 — Schema Evolution Planner

Status: planned.

Prerequisites: v0.51.0

Goal: Classify schema changes before data mutation.

Deliverables:

- Add/remove/change operations; compatibility class; backfill requirement; index intent; rollback and data-loss warnings.

Verification:

- Fixtures prove deterministic plans and rejection of ambiguous or silently lossy changes.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A destructive change cannot proceed without an explicit loss report and decision.
- `v0.52.0 implementation stop reached. Run pentest for this exact commit.`

### v0.53.0 — Block Document Tree

Status: planned.

Prerequisites: v0.52.0

Goal: Establish structured content as the canonical source.

Deliverables:

- Versioned semantic block and inline tree; stable node IDs; namespaced/versioned block kinds; typed properties, slots, references, direction, locale, provenance, and bounded inert unknown payloads. Block kinds cannot encode CSS classes, UI components, or database keys.

Verification:

- Round-trip arbitrary bounded trees; reject depth/work exhaustion; preserve unknown optional blocks.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Unknown optional blocks survive round trips without execution or reinterpretation.
- `v0.53.0 implementation stop reached. Run pentest for this exact commit.`

### v0.54.0 — Document Envelope And Reference Integrity

Status: planned.

Prerequisites: v0.53.0

Goal: Give every canonical document complete identity, schema, locale, provenance, and integrity context.

Deliverables:

- Document/revision/schema identity and version envelope; root node and digest; resource and relationship references; unique-node, acyclic, deterministic-order, reference-integrity, unknown-feature, and aggregate-budget rules.

Verification:

- Duplicate IDs, cycles, dangling/cross-tenant references, invalid schemas, reordering ambiguity, inert unknown blocks, depth/count/encoded-size exhaustion, and lossless old/new-reader fixtures pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A document cannot enter application or storage layers without one validated canonical envelope.
- `v0.54.0 implementation stop reached. Run pentest for this exact commit.`

### v0.55.0 — Document Transformations

Status: planned.

Prerequisites: v0.54.0

Goal: Make edits and migrations pure and versioned.

Deliverables:

- Insert, remove, move, replace, structural diff, patch preconditions, and transformation receipts.

Verification:

- Property sweeps cover apply/revert, conflicting patches, stable roots, and failure atomicity.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Inverse edits restore the original root and failed edits leave the tree untouched.
- `v0.55.0 implementation stop reached. Run pentest for this exact commit.`

### v0.56.0 — Safe Embedded Content Boundary

Status: planned.

Prerequisites: v0.53.0, v0.41.0

Goal: Separate raw content from trusted rendered output.

Deliverables:

- Explicit embedded-markup block; permission marker; sanitizer-policy reference; inert unknown handling; no safe-string constructor.

Verification:

- XSS corpus fixtures remain data until a later admitted sanitizer path; unauthorized creation fails.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Embedded markup stays inert without an approved rendering policy.
- `v0.56.0 implementation stop reached. Run pentest for this exact commit.`

### v0.57.0 — Portable Query AST

Status: planned.

Prerequisites: v0.50.0, v0.43.0

Goal: Represent reads without raw provider query languages.

Deliverables:

- Typed predicates, projections, stable sort/tie-breakers, cursors, bounded relationship traversal, locale fallback, and consistency intent.

Verification:

- Malformed, unsorted, unbounded, cross-schema, and complexity-exceeding queries fail before adapter execution.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every accepted query resolves against its schema with deterministic ordering.
- `v0.57.0 implementation stop reached. Run pentest for this exact commit.`

### v0.58.0 — Query Cost Model

Status: planned.

Prerequisites: v0.57.0

Goal: Bound query amplification consistently across adapters.

Deliverables:

- Node, predicate, traversal, projection, aggregate, sort, and result budgets; explainable rejection.

Verification:

- Adversarial AST sweeps prove monotonic costing and checked arithmetic.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Exceeding any query budget stops evaluation before the adapter receives a request.
- `v0.58.0 implementation stop reached. Run pentest for this exact commit.`

### v0.59.0 — Policy Expression Core

Status: planned.

Prerequisites: v0.56.0, v0.58.0

Goal: Define explainable RBAC/ABAC/ReBAC decisions.

Deliverables:

- Principals, resources, actions, attributes, relationships, explicit deny, constrained allow, redaction, approval, and more-evidence outcomes; no public boolean shortcut that can discard obligations.

Verification:

- Model/sweep deny precedence, tenant scope, field/locale context, stale epochs, and incomplete evidence.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- An explicit denial wins even when another rule would allow the action.
- `v0.59.0 implementation stop reached. Run pentest for this exact commit.`

### v0.60.0 — Typed Policy Obligations

Status: planned.

Prerequisites: v0.59.0

Goal: Make redaction, step-up, approval, purpose, evidence, rate, and audit requirements impossible for callers to ignore accidentally.

Deliverables:

- Typed decision continuations and obligation-consumption receipts; capability construction only after complete obligation handling; deny-safe unknown obligation behavior; policy epoch and explanation linkage.

Verification:

- Compile-fail fixtures and application tests prove no usable repository/query/render/plugin capability can be obtained from allow-like outcomes before every required obligation is consumed and recorded.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Application code cannot reduce the policy model to a boolean authorization check.
- `v0.60.0 implementation stop reached. Run pentest for this exact commit.`

### v0.61.0 — Actor-Bound Command Intent

Status: planned.

Prerequisites: v0.60.0, v0.38.0

Goal: Tie every canonical mutation to actor and executor.

Deliverables:

- Actor, effective actor, executor, assurance, purpose, reason, correlation, idempotency, expected revision, expiry, nonce, and payload root.

Verification:

- Reject anonymous writes, forged delegation, stale intent, payload substitution, and cross-tenant replay.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Changed payloads, expired requests and mismatched actors fail before mutation.
- `v0.61.0 implementation stop reached. Run pentest for this exact commit.`

### v0.62.0 — Evidence and Decision Records

Status: planned.

Prerequisites: v0.61.0

Goal: Make claims precise without requiring Skrifheim.

Deliverables:

- Attribution levels; evidence references; verification/availability state; public explanation versus protected evidence; explicit non-claims.

Verification:

- Imported attribution never becomes a signature; protected tokens never enter public reports; stale evidence blocks as configured.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Imported metadata never gains verified attribution through export or reimport.
- `v0.62.0 implementation stop reached. Run pentest for this exact commit.`

### v0.63.0 — Command and Query Envelopes

Status: planned.

Prerequisites: v0.61.0, v0.62.0

Goal: Freeze application request context.

Deliverables:

- Tenant/site/environment, actor, deadline, budget, locale, consistency, correlation, and compatibility metadata.

Verification:

- Golden fixtures and negative context-substitution tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Each handler receives a validated actor, scope and bounded execution context.
- `v0.63.0 implementation stop reached. Run pentest for this exact commit.`

### v0.64.0 — Non-Omittable Tenant Context

Status: planned.

Prerequisites: v0.60.0, v0.63.0

Goal: Make tenant/site/environment scope a construction-time invariant rather than a caller-supplied query filter.

Deliverables:

- Verified host/domain-to-context resolution; scoped constructors for repositories, units of work, policy, plugin, blob, search, cache, log, and audit capabilities; explicit separate cross-tenant administration service; context propagation schema.

Verification:

- Compile-fail and adversarial tests cover missing/substituted tenant, untrusted Host/forwarding data, cache/search/blob/log omission, background jobs, events, imports, and cross-tenant administrative operations.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Normal application code cannot construct storage or authority capabilities without a verified tenant context.
- `v0.64.0 implementation stop reached. Run pentest for this exact commit.`

### v0.65.0 — ContentView Projection Contract

Status: planned.

Prerequisites: v0.55.0, v0.60.0, v0.64.0

Goal: Give headless, rendered, native, search, and extension consumers one policy-filtered content projection.

Deliverables:

- Versioned `ContentView`; release/revision root; tenant/site/environment, locale, viewer/policy, reference, media, provenance, and unknown-block semantics; generated schema inputs for REST, GraphQL, TypeScript, Kotlin, and Swift.

Verification:

- Golden and compatibility fixtures prove every consumer sees equivalent allowed semantics, forbidden fields never enter the projection, release roots are immutable, and generated schemas reproduce byte-for-byte.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Delivery adapters consume `ContentView` rather than independently reinterpreting stored document state.
- `v0.65.0 implementation stop reached. Run pentest for this exact commit.`

### v0.66.0 — Domain Event Envelopes

Status: planned.

Prerequisites: v0.63.0, v0.64.0

Goal: Represent committed facts and projection events safely.

Deliverables:

- Event identity, schema version, aggregate revision, causation, correlation, actor/executor, classification, and payload root.

Verification:

- Replay and ordering fixtures prove stable encoding and no authority in untrusted event payloads.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- An event replay preserves causation and cannot grant write authority.
- `v0.66.0 implementation stop reached. Run pentest for this exact commit.`

### v0.67.0 — Application Service Boundary

Status: planned.

Prerequisites: v0.60.0, v0.64.0, v0.66.0

Goal: Keep domain rules independent of delivery adapters.

Deliverables:

- Command handlers, query handlers, authorisation hook, unit-of-work intent, outcome taxonomy, and side-effect plan.

Verification:

- In-memory tests prove transport and storage implementations cannot bypass validation.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- All tested entry points invoke the same validation and policy checks.
- `v0.67.0 implementation stop reached. Run pentest for this exact commit.`

### v0.68.0 — Idempotency State Machine

Status: planned.

Prerequisites: v0.67.0

Goal: Make retries safe before external effects exist.

Deliverables:

- New, pending, committed, failed-retryable, failed-final, ambiguous, and expired states; payload binding; result lookup.

Verification:

- Crash-point and duplicate/concurrent request matrices produce one logical outcome.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Repeated operation IDs resolve to one outcome and reject changed payloads.
- `v0.68.0 implementation stop reached. Run pentest for this exact commit.`

### v0.69.0 — Outbox Contract

Status: planned.

Prerequisites: v0.68.0

Goal: Couple authoritative change to durable downstream work.

Deliverables:

- Transactional outbox record, lease, checkpoint, poison quarantine, retry, and receipt status.

Verification:

- Simulate crash before/after commit and drain; no committed event is lost or logically duplicated.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A crash after commit preserves the pending event and its original identity.
- `v0.69.0 implementation stop reached. Run pentest for this exact commit.`

### v0.70.0 — Storage Capability Model

Status: planned.

Prerequisites: v0.67.0

Goal: Expose provider truth instead of false equivalence.

Deliverables:

- Required/preferred/fallback capabilities; transactions, locks, indexes, change feeds, search, recovery, and consistency descriptors.

Verification:

- Feature admission fails when correctness requirements are absent; accelerations cannot change semantics.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- An absent required capability prevents enabling the affected feature.
- `v0.70.0 implementation stop reached. Run pentest for this exact commit.`

### v0.71.0 — Aetherheim Portable Storage Profile

Status: planned.

Prerequisites: v0.57.0, v0.58.0, v0.70.0

Goal: Freeze provider-independent storage semantics before generalising the local page adapter.

Deliverables:

- Versioned APSP for canonical values, text equality/order, timestamps, predicate truth tables, stable cursors, relationships, aggregates, consistency/isolation, transaction visibility, normalized errors, and qualified provider-native extensions.

Verification:

- Executable truth-table and history fixtures cover null/missing values, Unicode/collation, timezones, pagination under mutation, traversal, aggregate overflow, conflicts, and unsupported semantics.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- No adapter milestone may define portable behavior that APSP leaves unspecified; unresolved semantics block adapter work.
- `v0.71.0 implementation stop reached. Run pentest for this exact commit.`

### v0.72.0 — Focused Store Traits

Status: planned.

Prerequisites: v0.71.0

Goal: Avoid a monolithic storage provider.

Deliverables:

- Metadata, content, identity, audit, job, blob, search, cache, lock, and secret-operation contracts.

Verification:

- Compile-time dependency audit and fake providers prove each authority is minimal and independently testable.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Each store can be exercised independently with only its declared capabilities.
- `v0.72.0 implementation stop reached. Run pentest for this exact commit.`

### v0.73.0 — Unit of Work Contract

Status: planned.

Prerequisites: v0.68.0, v0.69.0, v0.72.0

Goal: Define atomic application boundaries.

Deliverables:

- Snapshot/read context, staged writes, expected revisions, outbox coupling, committed/not-committed/ambiguous outcomes, idempotency-bound resolution, and rollback semantics.

Verification:

- Interleaving model tests cover conflicts, ambiguous commits, rollback, and read-after-write.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Rolled-back writes expose neither staged data nor an outbox event.
- `v0.73.0 implementation stop reached. Run pentest for this exact commit.`

### v0.74.0 — Ambiguous Commit Resolution

Status: planned.

Prerequisites: v0.73.0

Goal: Resolve uncertain commits without blindly repeating authoritative writes.

Deliverables:

- Idempotency outcome lookup; bounded reconciliation; caller retry guidance; receipt correlation; external-effect prohibition inside open units of work; compensation classification.

Verification:

- Disconnect/crash at every commit boundary proves lookup converges to one logical result, repeated resolution is safe, and no network/provider effect is issued while an authoritative transaction is open.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every adapter can distinguish and reconcile committed, not committed, and ambiguous outcomes under its documented topology.
- `v0.74.0 implementation stop reached. Run pentest for this exact commit.`

### v0.75.0 — Migration Operation IR

Status: planned.

Prerequisites: v0.52.0, v0.73.0

Goal: Represent migrations as typed resumable operations.

Deliverables:

- Preconditions, reversibility, online/offline class, checkpoints, risk, validation, backup requirement, and provider escape-hatch marking.

Verification:

- Plan serialization, resume, duplicate checkpoint, rollback-class, and loss-warning fixtures pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Interrupted migrations resume at a verified checkpoint or stop before data loss.
- `v0.75.0 implementation stop reached. Run pentest for this exact commit.`

### v0.76.0 — Storage Conformance Harness

Status: planned.

Prerequisites: v0.71.0, v0.74.0, v0.75.0

Goal: Give every provider one executable semantic contract.

Deliverables:

- CRUD-independent domain scenarios; transactions; revisions; relationships; jobs; isolation; errors; crash fixtures; capability report.

Verification:

- Reference in-memory provider passes; deliberately broken providers fail each relevant conformance section.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Each intentionally broken provider is rejected by the corresponding scenario.
- `v0.76.0 implementation stop reached. Run pentest for this exact commit.`

### v0.77.0 — APSP Reference Interpreter And Differential Oracle

Status: planned.

Prerequisites: v0.76.0

Goal: Turn the portable profile into an executable semantic oracle.

Deliverables:

- Deterministic in-memory interpreter; property/history generator; result and error normalizer; provider trace comparison; deliberately broken adapter corpus; replayable failure artifacts.

Verification:

- Differential suites catch comparison, cursor, relationship, transaction, isolation, aggregation, error, and ambiguity deviations that CRUD-only tests would miss.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A provider cannot be called portable unless all required operations match the reference interpreter under generated and adversarial histories.
- `v0.77.0 implementation stop reached. Run pentest for this exact commit.`

### v0.78.0 — Provider Qualification Manifest

Status: planned.

Prerequisites: v0.77.0

Goal: Bind every database support claim to an exact reproducible operating envelope.

Deliverables:

- Provider/version/topology, durability/isolation, collation, timezone, extension, backup, failover, limitation, performance, and APSP-result manifest with experimental/qualified status.

Verification:

- Matrix tooling rejects missing settings, stale versions, undeclared topology changes, unsupported capability claims, and a SurrealDB stable claim before full conformance and live evidence pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- “Supports database X” always resolves to a versioned qualification manifest and executable evidence.
- `v0.78.0 implementation stop reached. Run pentest for this exact commit.`

## Durable SQLite site

### v0.79.0 — SQLite Content Store

Status: planned.

Prerequisites: v0.78.0, v0.32.0, v0.60.0

Goal: Persist content identities, variants, revisions, relationships, and publication pointers.

Deliverables:

- Migration of first-page fixtures and normalized logical mappings, optimistic concurrency, immutable published revisions, and tenant/site predicates.

Verification:

- Shared conformance plus cross-tenant, stale-write, rollback, and orphan-reference tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A stale edit cannot replace the published SQLite revision.
- `v0.79.0 implementation stop reached. Run pentest for this exact commit.`

### v0.80.0 — SQLite Identity Store

Status: planned.

Prerequisites: v0.31.0, v0.72.0

Goal: Persist identities, credentials metadata, sessions, groups, and policies without secret leakage.

Deliverables:

- Separated credential envelopes, session revocation state, uniqueness, and privacy-aware indexes.

Verification:

- Negative scope tests, revoked-session reads, concurrent updates, and diagnostics redaction pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A revoked session stays unusable after closing and reopening the database.
- `v0.80.0 implementation stop reached. Run pentest for this exact commit.`

### v0.81.0 — SQLite Job Store

Status: planned.

Prerequisites: v0.31.0, v0.69.0

Goal: Provide durable local queues and schedules.

Deliverables:

- Leases, heartbeats, retry, dead letter, priority, cancellation, scheduler claims, and clock policy.

Verification:

- Kill/restart matrices prove no committed job loss and bounded duplicate delivery semantics.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Reclaiming a failed lease preserves committed work and bounds retries.
- `v0.81.0 implementation stop reached. Run pentest for this exact commit.`

### v0.82.0 — SQLite Audit Store

Status: planned.

Prerequisites: v0.31.0, v0.66.0

Goal: Provide append-oriented, gap-detectable local audit.

Deliverables:

- Per-domain sequences, chained roots, safe diffs, redaction, checkpoint export, and mandatory-audit behavior.

Verification:

- Deletion, reorder, fork, rollback, exhaustion, and unavailable-audit fixtures are detected.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Tampered or missing audit entries are detected before a clean verification is reported.
- `v0.82.0 implementation stop reached. Run pentest for this exact commit.`

### v0.83.0 — SQLite Query Translation

Status: planned.

Prerequisites: v0.77.0, v0.79.0

Goal: Translate the portable AST without semantic drift.

Deliverables:

- Parameterised predicates, ordering, cursors, bounded traversal, projection, locale fallback, and explain budget.

Verification:

- Differential results match the in-memory oracle; injection and query-amplification suites pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The SQLite translator matches the reference result and error corpus.
- `v0.83.0 implementation stop reached. Run pentest for this exact commit.`

### v0.84.0 — SQLite Quick Start

Status: planned.

Prerequisites: v0.79.0, v0.80.0, v0.81.0, v0.82.0, v0.83.0

Goal: Deliver the first local installation vertical slice.

Deliverables:

- `init`, local data directory, configuration, migrations, doctor, graceful shutdown, and backup preflight; no public HTTP yet.

Verification:

- Clean install, restart, concurrent-start rejection, corrupted-state diagnostics, and platform filesystem tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The CLI can initialise, reopen and inspect a clean site and report damaged state.
- `v0.84.0 implementation stop reached. Run pentest for this exact commit.`

### v0.85.0 — Local Immutable Blob Store

Status: planned.

Prerequisites: v0.84.0, v0.46.0

Goal: Complete the simple single-node profile with integrity-checked local blobs.

Deliverables:

- Digest-addressed immutable objects; atomic write/publish; tenant context; bounded streaming; metadata/classification; reference tracking; private quarantine state; garbage-collection and crash-recovery rules.

Verification:

- Partial write, substitution, path escape, cross-tenant lookup, concurrent put, duplicate digest, reference race, disk-full, restart, backup, restore, and garbage-collection tests pass on supported local platforms.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The local profile can round-trip complete content and media without relying on a shared or remote object service.
- `v0.85.0 implementation stop reached. Run pentest for this exact commit.`

### v0.86.0 — SQLite CMS Content Vertical Slice

Status: planned.

Prerequisites: v0.85.0, v0.65.0, v0.37.0

Goal: Prove the canonical contracts can create, revise, publish, read, and export real content before secondary databases are built.

Deliverables:

- Upgrade the first local page to the complete document contract using one bounded built-in page schema; create/update draft; immutable revision; publish/unpublish pointer; route; `ContentView`; deterministic minimal HTML and JSON delivery; local blob reference; AHAF-compatible export subset; CLI and loopback preview operations.

Verification:

- Real-process journeys cover create, validation denial, revise, stale edit, publish, read, restart, unpublish, restore revision, export/import subset, corrupt state, cross-site denial, and deterministic output on SQLite.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A developer can operate a truthful minimal CMS on SQLite; later application milestones generalize this slice without replacing its canonical semantics.
- `v0.86.0 implementation stop reached. Run pentest for this exact commit.`

### v0.87.0 — Local Browser Authoring Preview

Status: planned.

Prerequisites: v0.86.0

Goal: Make the early SQLite content slice usable through a minimal accessible browser interface.

Deliverables:

- Development-only setup screen; page list; structured title/text/link blocks and inert bundled image references; validation; save/revision history; preview; publish/unpublish; visible limitations; keyboard and basic screen-reader behavior; no plugin/theme/remote-user claims.

Verification:

- Browser E2E covers complete authoring, paste as data, XSS payloads, stale edits, restart/recovery, keyboard-only use, focus/error announcements, session capability expiry, and absence from production artifacts.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The project demonstrates an end-to-end CMS experience before investing in every production provider, while remaining explicitly local and non-production.
- `v0.87.0 implementation stop reached. Run pentest for this exact commit.`

### v0.88.0 — Local CMS Preview Acceptance Release

Status: planned.

Prerequisites: v0.87.0

Goal: Package and continuously exercise the complete early developer-preview journey.

Deliverables:

- One-command `aetherheim dev`; clean ephemeral or persistent site modes; fixture site; bounded logs; browser/API/CLI acceptance profile; upgrade fixture from the prior preview; documented non-claims and feedback workflow.

Verification:

- Clean Linux, Windows, BSD, and macOS host runs launch, author, publish, restart, export, restore, upgrade, and remove the preview; missing browser/tool and any skipped required scenario fail the gate.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The early CMS slice is reproducibly usable and tested, not merely a collection of library tests or mock handlers.
- `v0.88.0 implementation stop reached. Run pentest for this exact commit.`

## Server security and publishing

### v0.89.0 — Compliance Metadata and Passports

Status: planned.

Prerequisites: v0.88.0, v0.60.0

Goal: Represent site, data, purpose, retention, region, operation, and policy epochs without certification claims.

Deliverables:

- Classification inheritance, source locks, legal-basis identifiers, processing constraints, approvals, evidence references, and non-certification UI.

Verification:

- Protected unlabeled data fails restrictive; derived search/AI/backup state inherits restrictions; stale epochs surface.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Each protected record exposes its effective purpose, retention and policy source to authorised reviewers.
- `v0.89.0 implementation stop reached. Run pentest for this exact commit.`

### v0.90.0 — Data Classification Propagation

Status: planned.

Prerequisites: v0.89.0

Goal: Preserve classification, purpose, region, retention, and deletion constraints through every derived system.

Deliverables:

- Propagation rules for search, cache, analytics, AI, exports, archives, backups, logs, events, webhooks, plugins, and commerce; conflict/restrictive merge; expiry/delete tombstones; provenance and exception handling.

Verification:

- End-to-end fixtures mutate and delete classified source data and prove every derivative is restricted, expired, rebuilt, redacted, held, or reported according to policy across provider failures and restore.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- An unlabeled or propagation-ambiguous derivative receives the most restrictive applicable handling and cannot be published or exported silently.
- `v0.90.0 implementation stop reached. Run pentest for this exact commit.`

### v0.91.0 — Cryptographic Key Lifecycle And Erasure

Status: planned.

Prerequisites: v0.45.0, v0.89.0

Goal: Make encryption, signing, rotation, revocation, backup, and crypto-erasure operationally complete.

Deliverables:

- Key-purpose/algorithm/provider inventory; generation/import/reference policy; envelope hierarchy; tenant separation; rotation generations; revocation/compromise; archive/backup/restore behavior; crypto-erasure and retention conflict; evidence without key disclosure.

Verification:

- Wrong/old/revoked key, partial rotation, provider outage, rollback, restored stale ciphertext, tenant substitution, lost-key recovery/non-recovery, crypto-erasure, and signature verification fixtures pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- No control claims encryption, signing, or erasure without a named provider boundary, key lifecycle, recovery consequence, and executable evidence.
- `v0.91.0 implementation stop reached. Run pentest for this exact commit.`

### v0.91.1 — Key protection and migration policy

Status: planned.

Prerequisites: v0.91.0, v0.45.2, v0.45.5

Goal: Protect long-lived keys and retirement decisions.

Deliverables:

- Inventory wrapping and recovery mechanisms, identify public-key dependencies and approve maintained symmetric or post-quantum-capable protection profiles. Define write cutoffs, read-only legacy windows and bounded migration jobs.

Verification:

- Simulate policy changes, overlapping generations, an unavailable key service and an expired legacy read permission.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- New writes require the current protection floor. Every legacy dependency has a migration owner, deadline and recovery decision.
- `v0.91.1 implementation stop reached. Run pentest for this exact commit.`

### v0.92.0 — Sensitive Field And Blob Encryption Profiles

Status: planned.

Prerequisites: v0.91.0, v0.91.1

Goal: Apply envelope encryption and crypto-erasure to declared sensitive values without hiding query, backup, or availability limitations.

Deliverables:

- Field/blob eligibility and classification; per-tenant/data-key hierarchy; AEAD context binding; key-reference/generation; encrypted index/search non-support or explicit scheme; rotation/re-encryption; backup/restore; hold/retention; crypto-erasure; cache/log/export policy and operational failure behavior.

Verification:

- Ciphertext/tenant/field/version substitution, nonce/context misuse prevention, partial rotation, unavailable/revoked/lost key, stale cache/search, backup restore with old generations, hold/erasure conflict, corruption, migration, and redaction tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Encryption claims name exact fields/providers/availability/search consequences, and erasure cannot be claimed while recoverable key material remains in supported backups.
- `v0.92.0 implementation stop reached. Run pentest for this exact commit.`

### v0.93.0 — Security Events And Observability

Status: planned.

Prerequisites: v0.19.0, v0.90.0

Goal: Detect abuse and failure through bounded privacy-safe operational signals.

Deliverables:

- Versioned security-event taxonomy; structured redaction; metrics/traces/log correlation; audit linkage; cardinality/sampling/retention budgets; alert/runbook/escalation mapping; tenant/profile context; diagnostic export and evidence.

Verification:

- Authentication, authorization, tenant, cache, plugin, commerce, migration, secret, proxy, and cluster incidents emit bounded useful signals; injection/cardinality/secret leakage, alert loss/duplication, retention, and export tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every production profile has tested operator signals and runbooks without exposing protected data.
- `v0.93.0 implementation stop reached. Run pentest for this exact commit.`

### v0.94.0 — Vulnerability, Update, And Revocation Lifecycle

Status: planned.

Prerequisites: v0.93.0, v0.3.0

Goal: Make component compromise and security updates operational from discovery through fleet evidence.

Deliverables:

- Intake/severity/SLA policy; affected-version and SBOM lookup; maintainer/contact ownership; coordinated disclosure; signed advisory/update metadata; rollback/freeze/revocation; plugin/theme/provider compromise; operator notification and completion evidence.

Verification:

- Simulated vulnerable crate, runtime, image, plugin, theme, key, provider, and offline installation exercises detection, blocking, update, rollback, revocation, mirror compromise, stale metadata, and fleet accounting.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every shipped artifact and ecosystem package can be identified, blocked or revoked, updated, rolled back, and audited under its supported profile.
- `v0.94.0 implementation stop reached. Run pentest for this exact commit.`

### v0.95.0 — Abuse Controls And Resource Fairness

Status: planned.

Prerequisites: v0.22.0, v0.93.0

Goal: Apply consistent bounded abuse controls across public, administrative, API, webhook, plugin, search, and commerce surfaces.

Deliverables:

- Tenant/actor/IP/credential/operation budget dimensions; endpoint and workflow rate/concurrency limits; queue/backpressure; fairness; trusted-proxy input; privacy-preserving identifiers; retry guidance; administrative recovery and observability.

Verification:

- Model distributed and cross-endpoint amplification, tenant starvation, login/reset/registration abuse, GraphQL/query cost, upload, search, webhook, checkout, plugin host-call, proxy spoof, clock, cache loss, and recovery. Run live tests at each surface’s first activation and repeat the combined matrix at release qualification.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- No externally reachable operation lacks an owning resource budget and tested overload behavior.
- `v0.95.0 implementation stop reached. Run pentest for this exact commit.`

### v0.96.0 — Locale and Fallback Core

Status: planned.

Prerequisites: v0.40.0, v0.88.0

Goal: Make multilingual content a first-party domain feature.

Deliverables:

- BCP-47-shaped validated tags, direction/script, invariant versus translated fields, explicit field fallback, formatting-provider boundary, and completeness.

Verification:

- Fallback never bypasses visibility or required translation; malformed tags and loops fail.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A missing translation resolves deterministically under the declared fallback policy.
- `v0.96.0 implementation stop reached. Run pentest for this exact commit.`

### v0.97.0 — Unified Locale Context

Status: planned.

Prerequisites: v0.96.0

Goal: Carry one validated locale/fallback context through content, routing, rendering, search, API, cache, and extensions.

Deliverables:

- Source/requested/effective BCP-47 tag; script/direction; formatting provider version; bounded acyclic fallback graph; required-translation and visibility constraints; context propagation and cache-key form.

Verification:

- Malformed tags, fallback loops, script/direction mismatch, missing formatting data, stale translation, visibility/required-translation bypass, search/render/API disagreement, and cache omission tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- No adapter independently invents locale fallback, formatting, direction, or cache dimensions.
- `v0.97.0 implementation stop reached. Run pentest for this exact commit.`

### v0.98.0 — Content Command Core

Status: planned.

Prerequisites: v0.97.0, v0.79.0, v0.82.0, v0.67.0, v0.92.0, v0.95.0

Goal: Create and change typed entries only through application services.

Deliverables:

- Create, update draft, delete intent, restore, expected revision, policy check, event/outbox plan, and audit intent.

Verification:

- Unit/model tests cover every state transition, stale write, denial, retry, and failure atomicity.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A rejected command leaves the draft, event log and published state unchanged.
- `v0.98.0 implementation stop reached. Run pentest for this exact commit.`

### v0.99.0 — Immutable Revisions

Status: planned.

Prerequisites: v0.98.0

Goal: Make meaningful editorial history append-oriented.

Deliverables:

- Revision manifest, parent/base, author/editor/executor, document/media/relationship roots, source/AI/import state, and stable revision root.

Verification:

- Any included change affects the root; published revisions cannot mutate; unknown blocks round-trip.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A prior revision remains reproducible after later edits.
- `v0.99.0 implementation stop reached. Run pentest for this exact commit.`

### v0.100.0 — Draft and Autosave Lifecycle

Status: planned.

Prerequisites: v0.99.0

Goal: Support safe editing without making every keystroke canonical.

Deliverables:

- Draft ownership, autosave compaction policy, conflict detection, recovery, presence lease, and bounded history.

Verification:

- Concurrent editor, crash, stale autosave, quota, and restore scenarios pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A stale autosave reports a conflict and leaves the newer draft recoverable.
- `v0.100.0 implementation stop reached. Run pentest for this exact commit.`

### v0.101.0 — Publication State Machine

Status: planned.

Prerequisites: v0.100.0

Goal: Make publication a deliberate audited pointer transition.

Deliverables:

- Draft/review/scheduled/published/unpublished/trashed states, policy guard, immutable target, idempotency, and rollback-as-new-action.

Verification:

- Model sweep proves no half-published or mutable published state and safe retry after ambiguity.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Public reads resolve a complete authorised revision across publication and rollback.
- `v0.101.0 implementation stop reached. Run pentest for this exact commit.`

### v0.102.0 — Workflow and Approvals

Status: planned.

Prerequisites: v0.101.0

Goal: Add configurable review without vague approval.

Deliverables:

- State/transition definitions, assignments, separation of duties, digest-bound approval, quorum, expiry, revocation, and reason.

Verification:

- Replay, stale revision, self-approval, missing quorum, revoked approval, and policy-epoch tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Changed or expired approvals cannot satisfy a publication transition.
- `v0.102.0 implementation stop reached. Run pentest for this exact commit.`

### v0.103.0 — Taxonomies And Terms

Status: planned.

Prerequisites: v0.102.0

Goal: Add reusable hierarchical/faceted editorial classification without encoding provider graph semantics.

Deliverables:

- Versioned taxonomy and term identities; hierarchy where declared; aliases/synonyms; localized labels/slugs; content assignments; ordering; locale/visibility/policy context; cycle/cardinality limits; revision/publication/archive behavior.

Verification:

- Cycle, duplicate/alias confusion, deep/wide hierarchy, stale assignment, cross-tenant/locale/visibility leakage, concurrent reorder, publish/unpublish, query-cost, archive, and migration tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Taxonomy semantics remain portable content-domain contracts and do not expose database-native graph/query authority.
- `v0.103.0 implementation stop reached. Run pentest for this exact commit.`

### v0.104.0 — Curated And Dynamic Collections

Status: planned.

Prerequisites: v0.103.0

Goal: Publish ordered curated or bounded-query content groupings independently from taxonomy assignment.

Deliverables:

- Collection identity/version; manual members/order; bounded dynamic query reference; mixed-mode precedence; locale/site/visibility/policy context; duplicate/missing-member policy; revision/publication root; API/render/search/archive projection.

Verification:

- Duplicate/missing/private member, cross-tenant/locale leakage, dynamic query amplification, concurrent reorder/query change, stale publication, delete/unpublish, cache/search invalidation, archive, and migration tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Dynamic collections use APSP queries and policy-filtered `ContentView`; they cannot embed raw provider queries or reveal forbidden members.
- `v0.104.0 implementation stop reached. Run pentest for this exact commit.`

### v0.105.0 — Routing and Domains

Status: planned.

Prerequisites: v0.101.0, v0.41.0

Goal: Resolve verified host/path/locale routes safely.

Deliverables:

- Domain binding, slug history, canonical route, aliases, redirects, collision report, host validation, and bounded lookup.

Verification:

- Host spoofing, path confusion, redirect loops, collision, cache partition, and Unicode-display fixtures pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Each accepted host and path resolves uniquely without cross-site fallback.
- `v0.105.0 implementation stop reached. Run pentest for this exact commit.`

### v0.106.0 — Navigation And Menu Publication

Status: planned.

Prerequisites: v0.105.0

Goal: Publish explicit accessible navigation independently from themes.

Deliverables:

- Versioned menus; content/route/external-link items; nested ordering; locale/site/visibility context; active state; missing-target policy; publication root; bounded traversal; theme/API projection.

Verification:

- Cycle/depth, broken or private target, unsafe external URL, cross-site/locale leakage, concurrent reorder, stale route, rollback, keyboard semantics, archive, and cache-invalidation tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Themes consume a validated navigation projection and cannot invent access to unpublished targets.
- `v0.106.0 implementation stop reached. Run pentest for this exact commit.`

### v0.107.0 — Publication Metadata, Robots, Sitemaps, And Feeds

Status: planned.

Prerequisites: v0.106.0

Goal: Define canonical discovery output as policy-filtered publication artifacts.

Deliverables:

- Title/description/social metadata; canonical URL; robots directives; sitemap indexes/entries; RSS/Atom-shaped feed contract; update timestamps; locale/site partitions; pagination and size limits; release-rooted generation.

Verification:

- Draft/private/expired content, wrong canonical/host/locale, metadata injection, oversized sitemap/feed, stale deletion, cache mixing, deterministic regeneration, and search-engine preview fixtures pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Discovery artifacts derive only from the immutable allowed publication view and cannot leak management metadata.
- `v0.107.0 implementation stop reached. Run pentest for this exact commit.`

## Background work and recovery

### v0.108.0 — Durable worker execution

Status: planned.

Prerequisites: v0.81.0, v0.69.0, v0.101.0, v0.95.0

Goal: Give all job consumers one execution loop.

Deliverables:

- Implement bounded polling, typed job handlers, cancellation, heartbeat, retry policy and graceful drain in worker and all-in-one modes.

Verification:

- Launch a worker with SQLite, stop it during execution, resume with a second process and inject stale ownership and a cancelled job.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Only the current lease can record completion. A crash leaves recoverable work and a visible attempt history.
- `v0.108.0 implementation stop reached. Run pentest for this exact commit.`

### v0.109.0 — Schedule execution

Status: planned.

Prerequisites: v0.108.0, v0.26.0

Goal: Turn due times into durable job claims.

Deliverables:

- Persist deterministic schedule slots, database-time evaluation, missed-run policy and bounded catch-up. Define DST behavior for scheduled publication.

Verification:

- Race two real schedulers, cross forward and backward clock changes, pause for several slots and restart.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Each due slot has at most one durable job identity and every skipped slot has an explanation.
- `v0.109.0 implementation stop reached. Run pentest for this exact commit.`

### v0.110.0 — Transactional outbox delivery

Status: planned.

Prerequisites: v0.108.0, v0.69.0

Goal: Deliver committed changes through a shared bounded dispatcher.

Deliverables:

- Dispatch by event ID with a delivery journal, consumer cursor, retry limits and reconciliation for ambiguous acknowledgements. Keep provider calls outside write transactions.

Verification:

- Use a real local receiver that drops its reply after accepting an event. Restart the dispatcher and replay pending deliveries.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A committed event remains traceable through retries. Duplicate delivery causes one logical effect at an idempotent receiver.
- `v0.110.0 implementation stop reached. Run pentest for this exact commit.`

### v0.111.0 — Failed job administration

Status: planned.

Prerequisites: v0.110.0, v0.109.0

Goal: Let an operator diagnose and recover failed work.

Deliverables:

- Provide scoped CLI inspection, dead-letter quarantine, explicit replay, cancellation, reason and audit receipts. Require reconciliation for uncertain external effects.

Verification:

- Reproduce a poison job, revoke operator access mid-replay, retry a completed action and inspect redacted output.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Healthy work continues and each manual action leaves a single attributable receipt.
- `v0.111.0 implementation stop reached. Run pentest for this exact commit.`

### v0.112.0 — AHAF Export

Status: planned.

Prerequisites: v0.111.0, v0.90.0, v0.107.0

Goal: Create a streaming canonical escape hatch from every provider.

Deliverables:

- Manifest, schemas, records, relationships, assets, provenance, proof references, chunks, checksums, redaction, and resumability.

Verification:

- All providers produce equivalent logical roots for the portable fixture corpus; truncation and substitution are detected.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Equivalent sites produce identical logical roots regardless of adapter.
- `v0.112.0 implementation stop reached. Run pentest for this exact commit.`

### v0.113.0 — AHAF Import And Restoration

Status: planned.

Prerequisites: v0.112.0

Goal: Restore and move complete logical installations.

Deliverables:

- Dry run, preserve/remap IDs, conflict policy, checkpoints, extension data envelopes, referential report, and explicit omissions.

Verification:

- SQLite round trips into clean data directories preserve declared semantics and report every unsupported transformation.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Import resolves all references or reports omissions before activating any restored site.
- `v0.113.0 implementation stop reached. Run pentest for this exact commit.`

### v0.114.0 — Backup Creation And Verification

Status: planned.

Prerequisites: v0.113.0, v0.91.0, v0.85.0

Goal: Create complete encrypted, integrity-checked backup sets without claiming restore success yet.

Deliverables:

- Encrypted-provider boundary; database/blob/config/package/secret-reference manifests; AHAF and provider-native components; incremental/full/chunk roots; consistency/fence policy; retention/hold; verification jobs; rotation; offsite/region policy; inventory and operation receipt.

Verification:

- Missing/substituted/corrupt chunks, wrong roots/keys, partial/inconsistent backup, concurrent writes, failed incremental chain, rotation, retention/hold, provider outage, cancellation, and verification-job tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A damaged component invalidates the backup manifest before restore begins.
- `v0.114.0 implementation stop reached. Run pentest for this exact commit.`

### v0.114.1 — Backup and archive protection

Status: planned.

Prerequisites: v0.114.0, v0.91.1, v0.92.0

Goal: Preserve confidentiality and origin across long retention periods.

Deliverables:

- Bind archive versions, encryption and key protection metadata to a post-quantum-signed manifest. Separate offline recovery authority from the archive and specify treatment of exported copies.

Verification:

- Create a real encrypted archive, verify it offline and refuse missing keys, mismatched protection metadata and unsigned manifests before promotion.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A new protected backup has no classical-only public-key dependency for recovery confidentiality or manifest integrity.
- `v0.114.1 implementation stop reached. Run pentest for this exact commit.`

### v0.115.0 — Isolated Restore Verification

Status: planned.

Prerequisites: v0.114.0, v0.114.1

Goal: Prove complete backups restore in a clean isolated environment before any promotion.

Deliverables:

- Clean-room restore network; exact dependency/key/package verification; database/blob/AHAF/config restore; deletion/revocation replay; derived cache/search rebuild; job/outbox quarantine and reconciliation report; integrity/application acceptance; RPO/RTO measurement and restore receipt.

Verification:

- Restore under stale/partial/corrupt backup, wrong/revoked key/package, database/blob mismatch, deletion/revocation state, pending jobs/effects, cache/search absence, cross-provider target, operator error, and resource exhaustion meets declared verification rules or fails closed.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Backup success is never equated with recoverability; every supported backup profile has a clean-room restore acceptance result.
- `v0.115.0 implementation stop reached. Run pentest for this exact commit.`

### v0.115.1 — Legacy data and restore migration

Status: planned.

Prerequisites: v0.115.0, v0.114.1

Goal: Move protected data and recover historical backups without reviving retired policy.

Deliverables:

- Rehearse resumable key rewrapping or re-encryption as required, retain immutable originals under retention policy, and track copies that cannot be remediated.

Verification:

- Interrupt migration, restore a legacy fixture into isolation, reconcile records and re-export under the new profile. Test lost keys, erasure and rollback.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Recovery cannot resume obsolete writes or recreate revoked trust. Remaining historical exposure is visible, not marked repaired.
- `v0.115.1 implementation stop reached. Run pentest for this exact commit.`

### v0.116.0 — Release Artifact Manifest And Portable Archives

Status: planned.

Prerequisites: v0.115.0, v0.94.0, v0.115.1

Goal: Define one no-crates.io artifact set and portable archive format before platform-specific packaging.

Deliverables:

- Artifact/release manifest; standalone archive layout; binaries/assets/config/schema/migrations/licences/notices; checksums; SBOM/provenance/signature references; install/uninstall/upgrade contract; platform identity; offline verification; no crates.io metadata.

Verification:

- Archive traversal/substitution, missing/extra file, permission drift, wrong platform/version, install/uninstall/upgrade failure, offline verification, SBOM/provenance linkage, and no-crates.io tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A clean installation verifies every required file against the signed artifact inventory.
- `v0.116.0 implementation stop reached. Run pentest for this exact commit.`

### v0.116.1 — Release trust bootstrap

Status: planned.

Prerequisites: v0.116.0, v0.45.5

Goal: Give the first installer an independently verifiable trust anchor.

Deliverables:

- Define pinned post-quantum release roots, authenticated out-of-band distribution, separated signing roles, freshness policy, revocation and an offline trust bundle. Bind required algorithms to local policy.

Verification:

- Start with an independently obtained root, then test an untrusted replacement, missing required signature, stale bundle and mismatched platform identity.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A package cannot authorise its own root. Existing OS signatures remain separate requirements.
- `v0.116.1 implementation stop reached. Run pentest for this exact commit.`

### v0.117.0 — Hermetic Reproducible Build And Signing Pipeline

Status: planned.

Prerequisites: v0.116.0, v0.116.1

Goal: Make release artifacts reproducible, provenance-bound, verifiable offline, and revocable.

Deliverables:

- Pinned clean builders; dependency/source/action/tool manifests; network policy; deterministic timestamps/paths; two-builder comparison; isolated signing identity; signed release/update metadata; SBOM/provenance linkage; offline verification and revocation bundle.

Verification:

- Two independent builders reproduce declared artifacts; source/tool/action/dependency substitution, dirty tree, timestamp/path drift, wrong signer, stale/revoked metadata, mirror compromise, and offline rollback/freeze tests fail safely.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every production artifact can be traced to exact source and inputs, verified without network access, and revoked without crates.io.
- `v0.117.0 implementation stop reached. Run pentest for this exact commit.`

### v0.117.1 — Offline release verification and root renewal

Status: planned.

Prerequisites: v0.117.0, v0.116.1

Goal: Protect the delivered binaries, update path and evidence chain.

Deliverables:

- Require ML-DSA verification of release metadata binding binaries, installers, SBOM, provenance and update manifests. Define staged trust-root rotation, emergency recovery and minimum versions.

Verification:

- Verify the real output of two clean builders offline, perform root rollover and try a stale mirror, altered digest and missing post-quantum signature.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A fresh client and an upgrading client both reject classical-only replacements and retain a tested recovery path.
- `v0.117.1 implementation stop reached. Run pentest for this exact commit.`

## Secure single server

### v0.118.0 — Server TLS provider review

Status: planned.

Prerequisites: v0.117.0, v0.6.0, v0.34.0, v0.117.1

Goal: Select a TLS implementation before serving network traffic.

Deliverables:

- Review exact provider and feature versions, supported operating systems, key handling, transitive graph and maintenance. Record a blocked outcome if no permissible provider exists.

Verification:

- Check feature unions, disallowed dependencies, provider availability and negative certificate fixtures on each proposed platform.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The decision identifies a reviewed provider for every enabled direct-serving profile. Missing coverage keeps the listener disabled.
- `v0.118.0 implementation stop reached. Run pentest for this exact commit.`

### v0.118.1 — Hybrid TLS policy and interoperability admission

Status: planned.

Prerequisites: v0.118.0, v0.45.2

Goal: Select a standard TLS 1.3 hybrid profile before accepting traffic.

Deliverables:

- Review RFC 10024 groups, current guidance and provider support. Specify allowed groups, client and server roles, separate peer authentication policy, ticket handling and policy epochs.

Verification:

- Inspect exact runtime capabilities with an independent TLS peer and record target-specific limitations, including unsupported clients.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A pinned interoperable group and peer identity policy exist for the reference installation. Merely advertising a group is insufficient.
- `v0.118.1 implementation stop reached. Run pentest for this exact commit.`

### v0.119.0 — TLS And Certificate Lifecycle

Status: planned.

Prerequisites: v0.118.0, v0.118.1

Goal: Provide secure direct serving through an admitted TLS foundation and explicit certificate ownership.

Deliverables:

- Integration of the admitted TLS provider; protocol/cipher policy; server identity and SNI; certificate/key references; load/renew/rotate/revoke; OCSP/status scope; direct versus proxy termination; clock/failure policy; secret-memory/redaction integration.

Verification:

- Wrong/expired/not-yet-valid/revoked certificate, hostname/SNI confusion, downgrade, weak algorithm, key mismatch/leak, partial rotation, clock skew, reload race, provider outage, and cross-platform tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Remote production serving never falls back to plaintext or an unreviewed TLS implementation.
- `v0.119.0 implementation stop reached. Run pentest for this exact commit.`

### v0.119.1 — Negotiated protection enforcement

Status: planned.

Prerequisites: v0.119.0, v0.118.1

Goal: Enforce the chosen floor on a real connection.

Deliverables:

- Expose negotiated group, peer authentication, provider identity and policy decision without secrets. Bind resumption to validated policy and require a fresh handshake when evidence is insufficient.

Verification:

- Exercise fresh connections, tickets issued before a policy change, unsupported peers and provider outages. Confirm restricted requests are not processed on disallowed connections.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Confidential traffic cannot silently retry with classical-only key establishment. Compatibility requires a distinct explicit policy.
- `v0.119.1 implementation stop reached. Run pentest for this exact commit.`

### v0.120.0 — HTTP Request And Response Governance

Status: planned.

Prerequisites: v0.119.0, v0.119.1

Goal: Apply one bounded security policy to every public and administrative HTTP exchange.

Deliverables:

- Host/origin derivation; method/path/query/header/body budgets; content-type and encoding policy; timeout/cancellation; compression limits; security headers/CSP/HSTS; cookies; error/problem responses; request IDs; logging/redaction; graceful drain.

Verification:

- Host/origin spoofing, method/content-type confusion, duplicate headers, smuggling, compression bombs, slowloris, oversized bodies/responses, disconnect, error leakage, cookie/header injection, and drain races pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- APIs, rendering, media, admin, GraphQL, and webhooks cannot define weaker private transport rules.
- `v0.120.0 implementation stop reached. Run pentest for this exact commit.`

### v0.121.0 — Direct HTTP/TLS Acceptance Matrix

Status: planned.

Prerequisites: v0.120.0, v0.116.0

Goal: Qualify direct serving on every claimed host platform before proxy profiles exist.

Deliverables:

- Portable archive serve-role fixtures limited to health and public test resources; HTTP/TLS/version/platform matrix; certificate rotation; connection/resource/slow-client controller; health/readiness/drain journeys; evidence manifest and one acceptance command.

Verification:

- Live Linux, Windows, BSD, and macOS direct-serving tests cover requests, streaming where supported, TLS identity/rotation, limits, malformed traffic, restart, drain, dependency loss, and clean uninstall; missing required runners fail the release gate.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Direct serving is supported only for exact tested protocol/platform profiles; proxy support remains separate.
- `v0.121.0 implementation stop reached. Run pentest for this exact commit.`

### v0.121.1 — Direct transport interoperability

Status: planned.

Prerequisites: v0.121.0, v0.119.1

Goal: Verify what reaches real clients and operators.

Deliverables:

- Publish a per-client and target matrix of negotiated protection, client compatibility limits, strict refusal and observable diagnostics.

Verification:

- Launch portable server artifacts and independent browser or managed client builds as applicable. Exercise fresh and resumed sessions, certificate rotation and an unsupported peer on each profile.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The evidence separates actual key establishment from authentication and identifies any compatibility-only path.
- `v0.121.1 implementation stop reached. Run pentest for this exact commit.`

### v0.122.0 — Domain Ownership And Lifecycle

Status: planned.

Prerequisites: v0.121.0, v0.105.0, v0.121.1

Goal: Bind public and administrative hosts only after explicit ownership verification and safe lifecycle transitions.

Deliverables:

- Domain claim/challenge/verification methods; DNS/provider boundary; tenant/site/admin purpose; expiry/reverification; transfer/release/tombstone; certificate and route linkage; takeover prevention; canonical-host transition; audit and operator recovery.

Verification:

- Forged/stale/replayed challenge, dangling DNS, expired verification, cross-tenant claim, concurrent transfer, deleted site, subdomain/wildcard confusion, certificate mismatch, cache/redirect persistence, takeover, and recovery tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- No unverified or released domain can route, issue certificates, set cookies, or become a canonical URL for a tenant.
- `v0.122.0 implementation stop reached. Run pentest for this exact commit.`

### v0.123.0 — Principal and Credential Model

Status: planned.

Prerequisites: v0.121.0, v0.80.0, v0.121.1

Goal: Separate stable identity from authentication methods.

Deliverables:

- Human/service principals, external identities, credential metadata, authenticators, recovery, PAT, service, device, and workload references.

Verification:

- Credential add/remove never changes ownership; duplicate/cross-tenant and privacy disclosure tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Replacing a credential preserves principal identity and existing resource ownership.
- `v0.123.0 implementation stop reached. Run pentest for this exact commit.`

### v0.124.0 — Password Hash Provider Admission And Calibration

Status: planned.

Prerequisites: v0.123.0

Goal: Admit a mature password-hashing implementation and calibrate it per supported profile.

Deliverables:

- Exact crate/provider and algorithm/version admission; parameter bounds; pepper operation handle; per-platform calibration; rehash/upgrade policy; concurrency/memory budgets; unavailable-provider behavior; secret-memory and CVE-response plan.

Verification:

- Known-answer/format, weak/oversized parameters, wrong pepper, downgrade, truncated/corrupt hash, calibration under load, resource exhaustion, rehash race, provider absence, redaction, and platform tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Password login remains unavailable until a reviewed provider and measured profile exist; no home-grown password hash is permitted.
- `v0.124.0 implementation stop reached. Run pentest for this exact commit.`

### v0.125.0 — Password Credential Boundary

Status: planned.

Prerequisites: v0.124.0

Goal: Support passwords without storing or handling them casually.

Deliverables:

- Password policy, calibrated-hash provider interface, pepper handle, breached-list interface, reset token lifecycle, and step-up rules.

Verification:

- No insecure fallback exists; reset replay, enumeration, logging, timing-envelope, and unavailable-provider tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Password reset tokens are single-use and provider failure disables password login.
- `v0.125.0 implementation stop reached. Run pentest for this exact commit.`

### v0.126.0 — Opaque Browser Sessions

Status: planned.

Prerequisites: v0.125.0

Goal: Provide revocable secure administration sessions.

Deliverables:

- Random-provider boundary, hashed server record, secure-cookie policy, CSRF binding, rotation, idle/absolute expiry, inventory, and revocation.

Verification:

- Fixation, theft/replay, CSRF, privilege-change, recovery restriction, and sign-out-all suites pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Session rotation and logout invalidate superseded browser credentials.
- `v0.126.0 implementation stop reached. Run pentest for this exact commit.`

### v0.127.0 — Notification Intents And In-Product Inbox

Status: planned.

Prerequisites: v0.126.0, v0.110.0

Goal: Give security, workflow, account, media, commerce, and operations events one user-visible notification model before mail/push adapters.

Deliverables:

- Typed notification intent; recipient/tenant/purpose/priority; deduplication; read/acknowledge/dismiss; expiry/retention; sensitive preview policy; deep-link capability; preference and mandatory-security classes; audit and delivery-adapter outbox.

Verification:

- Wrong recipient/tenant, duplicate/reordered intent, sensitive preview leak, stale/revoked deep link, preference bypass, mandatory-notice suppression, read-state race, expiry/deletion, retry, and accessibility tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Domain modules propose typed notifications and never send mail or UI messages directly.
- `v0.127.0 implementation stop reached. Run pentest for this exact commit.`

### v0.128.0 — Account Recovery And Recovery Codes

Status: planned.

Prerequisites: v0.127.0

Goal: Restore access without allowing recovery to silently defeat stronger authenticators or administrative policy.

Deliverables:

- Hashed one-time recovery codes; reset/recovery request and expiry; proof/risk/approval policy; anti-enumeration and abuse budgets; post-recovery restricted session; credential inventory review; in-product notifications and an unavailable-mail path; revoke-all and support-admin separation.

Verification:

- Code/token replay, guessing, enumeration, stale request, self/admin abuse, cross-tenant recovery, email/provider loss, stronger-credential removal, concurrent recovery, notification failure, restricted-session escape, and audit tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Recovery cannot directly grant a normal privileged session or remove stronger credentials without the configured evidence and review path.
- `v0.128.0 implementation stop reached. Run pentest for this exact commit.`

### v0.129.0 — Administrator Bootstrap And Installation Ownership

Status: planned.

Prerequisites: v0.128.0, v0.123.0

Goal: Establish the first administrator without a permanent default credential or raceable public setup path.

Deliverables:

- Uninitialized installation state; local/one-time bootstrap capability; installation ownership claim; first administrator and recovery setup; expiry/attempt budget; atomic close; re-bootstrap authorization; audit and clean diagnostics.

Verification:

- Concurrent/remote claim, replay/guessing, stale bootstrap token, partial account creation, restart, database ambiguity, log/argv/env leakage, proxy exposure, already-initialized state, recovery failure, and authorized re-bootstrap tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- No shipped default account/password exists and the public setup surface closes atomically after one successful ownership claim.
- `v0.129.0 implementation stop reached. Run pentest for this exact commit.`

### v0.130.0 — RBAC Administration

Status: planned.

Prerequisites: v0.129.0, v0.60.0

Goal: Make understandable least-privilege roles operational.

Deliverables:

- Built-in roles, custom roles, groups, tenant/site/environment scope, permission diff, access review, and safe defaults.

Verification:

- Every management action has allow/deny tests and role templates contain no hidden broad privilege.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Scope changes take effect on the next authorised operation and produce a permission diff.
- `v0.130.0 implementation stop reached. Run pentest for this exact commit.`

### v0.131.0 — Contextual ABAC Enforcement

Status: planned.

Prerequisites: v0.130.0

Goal: Apply field, locale, workflow, classification, purpose, and request-context policy.

Deliverables:

- Central decision service; explicit deny; tenant/site/environment/field/locale/workflow/classification/purpose attributes; projection filters; typed obligations; decision cache dimensions; explanation and epochs.

Verification:

- Cache-omission model tests, stale attributes/epochs, field/locale/classification/purpose projection, and cross-context denial suites prove no policy dimension is lost.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- All protected fields obey the same contextual denial and redaction rules.
- `v0.131.0 implementation stop reached. Run pentest for this exact commit.`

### v0.132.0 — Relationship-Based Authorization

Status: planned.

Prerequisites: v0.131.0

Goal: Add bounded ReBAC proofs without exposing provider graph traversal as authority.

Deliverables:

- Versioned relationship types; subject/resource edges; provenance/revision; bounded proof traversal; cycle/depth/work limits; revocation and stale-proof policy; explanation; APSP query mapping and cache dimensions.

Verification:

- Forged/stale/revoked edges, cycles, path explosion, provider divergence, cross-tenant traversal, delegation loops, cache omission, concurrent edge change, and explanation/proof mismatch tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A relationship allow requires a current bounded portable proof; database-native graph reachability alone is never an authorization decision.
- `v0.132.0 implementation stop reached. Run pentest for this exact commit.`

### v0.133.0 — Administrative Origin And Surface Isolation

Status: planned.

Prerequisites: v0.132.0, v0.120.0

Goal: Separate administrative authority from public delivery and extension origins.

Deliverables:

- Separate administrative origin/listener and cookie scope; CSP/egress defaults; health/support endpoint separation; extension-origin isolation; direct/proxy derivation; emergency/recovery entry; explicit development-only co-origin non-claim.

Verification:

- Origin/cookie/CSRF/CORS isolation, public-route confusion, forwarding spoof, extension frame/message escape, admin discovery, egress, health/support exposure, and usable recovery tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Public and administrative origins cannot share administrative session authority.
- `v0.133.0 implementation stop reached. Run pentest for this exact commit.`

### v0.134.0 — Content Delivery API

Status: planned.

Prerequisites: v0.133.0, v0.122.0, v0.101.0, v0.95.0

Goal: Expose published data without management leakage.

Deliverables:

- Versioned read contracts, filters, fields, cursor pagination, locale/domain context, ETag, cache tags, preview scope, and limits.

Verification:

- Anonymous negative tests prove drafts, private fields, cross-tenant data, and internal schema metadata cannot leak.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A public request cannot reveal draft fields through filters, pagination or conditional reads.
- `v0.134.0 implementation stop reached. Run pentest for this exact commit.`

### v0.135.0 — Management API

Status: planned.

Prerequisites: v0.134.0, v0.126.0, v0.131.0

Goal: Expose the complete typed command/query boundary.

Deliverables:

- Idempotency, expected revision, explicit scope, problem details, request/correlation IDs, reason metadata, budgets, and audit references.

Verification:

- Contract golden tests and adversarial auth/scope/replay/payload suites pass transport-independently.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Replaying a management write returns its original outcome without duplicate mutation.
- `v0.135.0 implementation stop reached. Run pentest for this exact commit.`

### v0.136.0 — Audit and Operation Receipt API

Status: planned.

Prerequisites: v0.135.0

Goal: Expose evidence without exposing protected internals.

Deliverables:

- Role-scoped audit queries, verification roots, operation receipts, safe before/after references, support export, and gap warnings.

Verification:

- Unprivileged disclosure, inference, pagination gap, tamper, redaction, and stale-root tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Receipt lookup cannot disclose another account’s protected audit details.
- `v0.136.0 implementation stop reached. Run pentest for this exact commit.`

### v0.137.0 — Operator CLI And Scripting Contract

Status: planned.

Prerequisites: v0.136.0

Goal: Expose administration and operations through the same typed application boundary with stable automation behavior.

Deliverables:

- Local/remote endpoint selection; authenticated profiles; version negotiation; structured input/output; idempotency and expected revision; confirmation/non-interactive policy; stdin/file secret handling; exit codes; pagination/streaming; operation receipts; shell completion and offline diagnostics.

Verification:

- Wrong endpoint/tenant/version, output injection, secret argv/history/log leakage, missing confirmation, replay, partial stream, pipe cancellation, pagination, non-interactive errors, automation compatibility, and cross-platform shell tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- CLI commands do not bypass API/application policy, and scripts receive stable machine-readable results and exit semantics.
- `v0.137.0 implementation stop reached. Run pentest for this exact commit.`

### v0.138.0 — Render Intermediate Representation

Status: planned.

Prerequisites: v0.65.0, v0.134.0

Goal: Compile content and templates to a safe typed render plan.

Deliverables:

- Sink-neutral typed nodes, props, slots, escaping context, dependency records, bounded loops/queries, error boundaries, work budgets, and immutable render artifact manifest rooted in `ContentView` and release identity.

Verification:

- Context-confusion, unbounded render, missing value, unknown block, and deterministic-plan fixtures pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every accepted render plan has finite output and traversal budgets.
- `v0.138.0 implementation stop reached. Run pentest for this exact commit.`

### v0.139.0 — Contextual Escaping

Status: planned.

Prerequisites: v0.138.0

Goal: Provide first-party HTML, attribute, URL, CSS, and text escaping boundaries.

Deliverables:

- Separate output types, no implicit safe HTML, canonical policies, invalid scalar handling, and policy versioning.

Verification:

- XSS corpus, encoding confusion, malformed Unicode, double-escape, and unsafe-conversion compile tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Each rendering sink accepts only values escaped for its own context.
- `v0.139.0 implementation stop reached. Run pentest for this exact commit.`

### v0.140.0 — Safe Template Compiler

Status: planned.

Prerequisites: v0.139.0

Goal: Compile declarative themes without arbitrary host code.

Deliverables:

- Grammar, typed variables, slots, components, bounded iteration/query blocks, inheritance, diagnostics, and canonical IR.

Verification:

- Parser mutations, resource exhaustion, missing props, escaping, inheritance cycles, and deterministic output pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Templates with unbounded loops or undeclared data access fail compilation.
- `v0.140.0 implementation stop reached. Run pentest for this exact commit.`

### v0.141.0 — Server Renderer

Status: planned.

Prerequisites: v0.140.0

Goal: Render deterministic public HTML from `ContentView` and typed Render IR.

Deliverables:

- Release-root render context; theme/template/runtime digest; dependency graph; streaming/output budgets; deterministic HTML/metadata; error boundaries; ETag/artifact manifest; cancellation; no cache dependency.

Verification:

- Content/theme/release substitution, missing/unknown blocks, output exhaustion, cancellation, partial stream, error fallback, deterministic cross-platform output, and browser parse fixtures pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Identical inputs reproduce the same rendered artifact without a warm cache.
- `v0.141.0 implementation stop reached. Run pentest for this exact commit.`

### v0.142.0 — Administration Shell

Status: planned.

Prerequisites: v0.135.0, v0.129.0, v0.141.0, v0.137.0

Goal: Deliver an accessible self-hosted management shell.

Deliverables:

- Setup/login shell, navigation, dashboard, health, content list, typed API client, CSP, keyboard baseline, and progressive disclosure.

Verification:

- Browser E2E, keyboard-only, CSP, origin isolation, session expiry, error recovery, and accessibility scripts pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Keyboard users can complete setup, sign in and open the correct site after session renewal.
- `v0.142.0 implementation stop reached. Run pentest for this exact commit.`

### v0.143.0 — Built-in accessible starter theme

Status: planned.

Prerequisites: v0.141.0, v0.142.0

Goal: Make a clean installation useful without a marketplace.

Deliverables:

- Ship a licensed first-party page and article design, responsive navigation, system fonts, accessible landmarks and a usable empty state through the existing renderer.

Verification:

- Render empty, long, mixed-direction and keyboard-only fixtures offline. Check focus, heading order, broken routes and asset requests.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A fresh site renders a readable homepage with no external fetch or theme installation.
- `v0.143.0 implementation stop reached. Run pentest for this exact commit.`

### v0.144.0 — Guided first installation

Status: planned.

Prerequisites: v0.143.0

Goal: Help a site owner reach the dashboard safely.

Deliverables:

- Guide local ownership claim, site name, locale, public URL, recovery setup and storage checks. Keep optional providers behind advanced settings.

Verification:

- Start from a clean directory, interrupt each step, resume and try a second claim. Verify secure defaults and redacted errors.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A first-time owner reaches the site dashboard once and can safely resume an interrupted setup.
- `v0.144.0 implementation stop reached. Run pentest for this exact commit.`

### v0.145.0 — First authenticated publication

Status: planned.

Prerequisites: v0.143.0, v0.144.0, v0.115.0, v0.126.0

Goal: Prove a complete small site works with the default configuration.

Deliverables:

- Provide the minimum production editor for title and body, preview, publish, undo publication, session logout and recovery. Migrate the first page fixtures through normal application commands.

Verification:

- Drive setup, sign-in, edit, denied cross-site read, publish, revoke session, restart and isolated restore in a real browser and verify the resulting public URL.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A clean single node completes the journey without external services or any development-only capability.
- `v0.145.0 implementation stop reached. Run pentest for this exact commit.`

## Editorial experience

### v0.146.0 — HTML Parser And Sanitizer Admission

Status: planned.

Prerequisites: v0.145.0, v0.56.0

Goal: Admit mature standards-aware parsing foundations for hostile legacy markup.

Deliverables:

- Exact reviewed HTML parser/sanitizer foundations and features; supported parsing algorithm; tree and token budgets; unsafe/native/build-script/transitive review; differential browser corpus; maintenance/CVE-response policy; Aetherheim-owned inert input/output types. Aetherheim does not implement a browser-grade HTML parser to avoid dependencies.

Verification:

- Official/browser differential corpus, mutation fuzzing, malformed/deep markup, foreign-content edges, encoding confusion, allocation exhaustion, feature drift, and platform tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Only the reviewed HTML parser profile reaches the sanitization boundary.
- `v0.146.0 implementation stop reached. Run pentest for this exact commit.`

### v0.147.0 — Versioned Legacy Markup Sanitization Policy

Status: planned.

Prerequisites: v0.146.0

Goal: Convert explicitly authorized legacy HTML/SVG input to bounded inert safe-render data.

Deliverables:

- Versioned element/attribute/URL/namespace policy; CSS/SVG exclusion or handoff; provenance; permission and data-classification checks; inert fallback; policy-upgrade/resanitize plan; no public safe-string constructor.

Verification:

- XSS/browser corpus, URL and namespace tricks, mutation after validation, policy downgrade/upgrade, unknown elements, embedded resources, cross-tenant provenance, deterministic output, and resanitization tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Stored legacy markup remains untrusted source data; only policy-versioned typed output can enter Render IR.
- `v0.147.0 implementation stop reached. Run pentest for this exact commit.`

### v0.148.0 — Structured Block Editor

Status: planned.

Prerequisites: v0.147.0, v0.145.0

Goal: Make clean structured authoring usable.

Deliverables:

- Insertion, selection, nested layout, schema controls, copy/paste, undo/redo, autosave, conflict UI, and keyboard commands.

Verification:

- Document round-trip, undo model, paste sanitisation, concurrency, keyboard, and accessibility suites pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Undo and redo reproduce the original document and conflicting drafts remain recoverable.
- `v0.148.0 implementation stop reached. Run pentest for this exact commit.`

### v0.149.0 — Visual content type builder

Status: planned.

Prerequisites: v0.148.0

Goal: Allow editors to define reusable content types without code.

Deliverables:

- Provide field selection, validation, required flags, labels, permissions, live preview and versioned drafts using the schema contract.

Verification:

- Create an event type, save a valid entry and reject duplicate keys, invalid references and forbidden fields via UI and API.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Reloading the site preserves the type and both interfaces apply identical validation.
- `v0.149.0 implementation stop reached. Run pentest for this exact commit.`

### v0.150.0 — Content type migration review

Status: planned.

Prerequisites: v0.149.0

Goal: Show the impact of a schema edit before applying it.

Deliverables:

- Present affected entries, backfill, compatibility, loss warnings, explicit approval, progress and rollback choices.

Verification:

- Change a populated field, interrupt a backfill, resume and exercise both a reversible and a destructive change.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The displayed affected count matches the executed migration and no destructive change occurs without approval.
- `v0.150.0 implementation stop reached. Run pentest for this exact commit.`

### v0.151.0 — Design Tokens and Theme Contracts

Status: planned.

Prerequisites: v0.148.0, v0.140.0

Goal: Separate design from executable authority.

Deliverables:

- Color, typography, spacing, breakpoint, mode, component variant, template, slot, asset, licence, and compatibility schemas.

Verification:

- Schema/golden tests, contrast warnings, cycle rejection, unknown token behavior, and deterministic invalidation pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Incompatible slots and invalid token values fail before preview.
- `v0.151.0 implementation stop reached. Run pentest for this exact commit.`

### v0.152.0 — Visual template editor

Status: planned.

Prerequisites: v0.151.0, v0.140.0

Goal: Let owners design templates through native CMS controls.

Deliverables:

- Provide constrained slots, headers, footers, block placement, responsive previews, draft validation and atomic activation with rollback.

Verification:

- Edit on narrow and wide layouts, use keyboard movement, preview privately and restore the old template after an invalid edit.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every published route uses a complete validated template and a failed edit preserves the live site.
- `v0.152.0 implementation stop reached. Run pentest for this exact commit.`

### v0.153.0 — Reusable sections and overrides

Status: planned.

Prerequisites: v0.152.0

Goal: Let authors reuse content safely across pages.

Deliverables:

- Support linked and detached sections, reference previews, usage counts, propagation approval and per-page overrides.

Verification:

- Edit shared content, deny cyclic inclusion, detach a section and test rollback across multiple pages.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Only linked placements update and all impacted pages are visible before publication.
- `v0.153.0 implementation stop reached. Run pentest for this exact commit.`

### v0.154.0 — Navigation editor

Status: planned.

Prerequisites: v0.106.0, v0.152.0

Goal: Make site structure manageable without editing templates.

Deliverables:

- Add a keyboard-operable tree, locale preview, link validation, move, revert and publish actions.

Verification:

- Reorder a nested menu, remove a destination, test hidden pages with a public reader and revert.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Published navigation matches the accessible preview for the same viewer and locale.
- `v0.154.0 implementation stop reached. Run pentest for this exact commit.`

### v0.155.0 — Editorial calendar

Status: planned.

Prerequisites: v0.109.0, v0.102.0, v0.148.0

Goal: Make deadlines, assignments and publication state visible.

Deliverables:

- Provide accessible calendar and list views, assignment filters, timezone labels, reschedule confirmation and conflict messages.

Verification:

- Reschedule across DST, run two independent editors and revoke scheduling permission mid-edit.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The dashboard agrees with the actual scheduled job and stale changes never overwrite it.
- `v0.155.0 implementation stop reached. Run pentest for this exact commit.`

### v0.156.0 — Bulk content actions

Status: planned.

Prerequisites: v0.155.0

Goal: Process many entries with predictable partial failures.

Deliverables:

- Provide bounded selection, impact preview, per-item permission and revision checks, resumable batches and result export.

Verification:

- Change one selected item concurrently, deny another and interrupt a running batch.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every selected item has one final outcome and retries preserve successful work.
- `v0.156.0 implementation stop reached. Run pentest for this exact commit.`

### v0.157.0 — Revision comparison and recovery

Status: planned.

Prerequisites: v0.156.0

Goal: Help editors understand and undo changes.

Deliverables:

- Visualise changed fields and moved blocks, preserve private field filtering and restore into a new draft.

Verification:

- Compare across schema versions, inaccessible fields and deleted references, then undo a restore.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A restore never rewrites history or silently publishes a draft.
- `v0.157.0 implementation stop reached. Run pentest for this exact commit.`

### v0.158.0 — Personal dashboard

Status: planned.

Prerequisites: v0.157.0

Goal: Give each user a useful starting view.

Deliverables:

- Provide role-scoped widgets for drafts, assignments, site health and recent activity with saved order and reset.

Verification:

- Switch accounts, change roles, remove a widget provider and check keyboard access.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- No private widget survives a permission change and default layout recovery is always available.
- `v0.158.0 implementation stop reached. Run pentest for this exact commit.`

### v0.159.0 — Command palette and navigation

Status: planned.

Prerequisites: v0.158.0

Goal: Make common tasks discoverable by keyboard.

Deliverables:

- Index allowed actions, localized labels, shortcuts, accessible focus restoration and confirmations.

Verification:

- Compare actions against menu permissions, revoke access while open and exercise keyboard-only navigation.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- All indexed actions recheck permission on execution and return focus predictably.
- `v0.159.0 implementation stop reached. Run pentest for this exact commit.`

### v0.160.0 — Contextual help and recovery messages

Status: planned.

Prerequisites: v0.159.0

Goal: Explain unfamiliar CMS operations in place.

Deliverables:

- Attach versioned help, validation examples, empty states and redacted diagnostic references to setup and editorial tasks.

Verification:

- Complete setup and recover from an invalid field, missing permission and stale draft using only offline guidance.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Each error identifies the affected step and a safe next action without exposing protected values.
- `v0.160.0 implementation stop reached. Run pentest for this exact commit.`

### v0.161.0 — Theme CSS, SVG, Font, And Asset Boundary

Status: planned.

Prerequisites: v0.151.0, v0.139.0

Goal: Admit visual theme assets without granting script, network, parser, or cross-origin authority.

Deliverables:

- Versioned CSS subset/token output; URL/resource policy; SVG sanitization or rasterization boundary; font format/size/licence policy; immutable asset digests; CSP/integrity metadata; external-resource default deny; build and runtime budgets.

Verification:

- CSS exfiltration/import/url tricks, browser quirks, SVG script/event/foreign content, font bombs, path traversal, MIME confusion, substitution, external fetch, CSP weakening, licence omission, and cache tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A declarative theme cannot introduce executable script or undeclared network destinations through its visual assets.
- `v0.161.0 implementation stop reached. Run pentest for this exact commit.`

### v0.162.0 — Plugin and Theme Package Manifest

Status: planned.

Prerequisites: v0.161.0, v0.46.0, v0.117.1

Goal: Define ecosystem packages before executable loading.

Deliverables:

- Identity, publisher, version, compatibility, licence, capabilities, resources, schemas, migrations, data classes, SBOM/provenance references, and exports.

Verification:

- Malformed, ambiguous, oversized, unknown-required, licence-missing, and permission-diff fixtures pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every accepted package identifies publisher, licence, capabilities and compatibility.
- `v0.162.0 implementation stop reached. Run pentest for this exact commit.`

### v0.163.0 — Extension Package Verification

Status: planned.

Prerequisites: v0.162.0

Goal: Admit packages through explicit trust policy.

Deliverables:

- Content digest, publisher/provider signature boundary, provenance/SBOM links, revocation, allow/deny lists, offline bundles, and transparency metadata interface.

Verification:

- Tamper, substitution, revoked key/package, stale metadata, offline trust-root, and rollback tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- An altered or revoked package cannot reach activation.
- `v0.163.0 implementation stop reached. Run pentest for this exact commit.`

### v0.163.1 — Post-quantum package verification

Status: planned.

Prerequisites: v0.163.0, v0.117.1

Goal: Extend the trust policy to independent publishers.

Deliverables:

- Verify required post-quantum signatures, publisher grants, package identity, version and content digests for themes and plugins. Reuse the verifier for kits, language packs, model bundles and agent recipes.

Verification:

- Install independently signed fixtures online and offline. Reject a changed payload, removed signature, wrong publisher, revoked key and replayed version.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- An unauthorised package cannot reach preview execution, activation or model loading. Re-signing an import cannot manufacture upstream provenance.
- `v0.163.1 implementation stop reached. Run pentest for this exact commit.`

### v0.164.0 — Theme Packaging and Lifecycle

Status: planned.

Prerequisites: v0.161.0, v0.163.0, v0.163.1

Goal: Install and switch declarative themes safely.

Deliverables:

- Manifest, file allowlist, digest, signature-provider boundary, licence metadata, preview, activation, rollback, child overlay, and export.

Verification:

- Path traversal, substitution, incompatible manifest, failed activation, rollback, and content-preservation tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Reverting a theme restores the last usable presentation without changing content.
- `v0.164.0 implementation stop reached. Run pentest for this exact commit.`

### v0.165.0 — Theme Authoring Toolchain

Status: planned.

Prerequisites: v0.164.0

Goal: Make safe themes pleasant to build without exposing escape hatches.

Deliverables:

- `aetherheim theme dev`; typed template/schema bindings; lint and diagnostics; fixture content; component gallery; accessibility checks; deterministic preview/screenshot contracts; package/migration/static-tier tooling; author-selected licence metadata.

Verification:

- Independent sample themes cover edit/preview/package/install/update/rollback, missing/unknown data, unsafe output attempts, keyboard/contrast checks, deterministic builds, and offline use.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A theme author can complete the documented loop without arbitrary host code or a “mark safe” API, and third-party theme licensing remains independent of EUPL-1.2.
- `v0.165.0 implementation stop reached. Run pentest for this exact commit.`

### v0.166.0 — Starter theme selection and switching

Status: planned.

Prerequisites: v0.165.0

Goal: Help a site owner change presentation with confidence.

Deliverables:

- Add an article-oriented alternative theme, preview with real content, slot and asset compatibility report and one-step revert.

Verification:

- Switch on a populated site, interrupt activation, compare public routes and revert.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Structured documents remain unchanged and no live page loses mandatory content silently.
- `v0.166.0 implementation stop reached. Run pentest for this exact commit.`

### v0.167.0 — SQLite FTS Projection

Status: planned.

Prerequisites: v0.83.0, v0.110.0

Goal: Add optional local lexical search as a rebuildable projection.

Deliverables:

- Permission/visibility partitions, locale token boundary, outbox updates, freshness watermark, rebuild and swap.

Verification:

- Draft/restricted deletion and stale-index leakage tests pass; source remains authoritative.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A rebuilt index returns no deleted or newly restricted documents.
- `v0.167.0 implementation stop reached. Run pentest for this exact commit.`

### v0.168.0 — Lexical Search and Discovery

Status: planned.

Prerequisites: v0.167.0, v0.65.0

Goal: Provide permission-aware built-in search without an external service.

Deliverables:

- Portable indexing projection, locale analyzers, fields/weights, facets, snippets, rebuild/swap, freshness, and explain.

Verification:

- Draft/private deletion, field-policy, locale, stale snippet/facet, amplification, and rebuild-equivalence tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Public search, snippets and facets omit every inaccessible fixture.
- `v0.168.0 implementation stop reached. Run pentest for this exact commit.`

### v0.169.0 — Search Rebuild And Freshness Recovery

Status: planned.

Prerequisites: v0.168.0

Goal: Prove search remains a derived projection through deletion, lag, corruption, and rebuild.

Deliverables:

- Freshness watermark; generation-rooted index; build/verify/swap; delete propagation; corrupt-projection quarantine; bounded lag policy; authoritative fallback/non-claim; operator receipts.

Verification:

- Delete-and-rebuild equivalence, stale draft/private data, permission/locale changes, failed swap, corrupt index, replay, node restart, amplification, and provider-loss scenarios pass without old-content leakage.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Search loss or corruption can reduce discovery availability but cannot restore deleted/forbidden content or become authoritative state.
- `v0.169.0 implementation stop reached. Run pentest for this exact commit.`

### v0.170.0 — Upload Leases and Quarantine

Status: planned.

Prerequisites: v0.169.0, v0.85.0, v0.92.0

Goal: Keep untrusted bytes private until admitted.

Deliverables:

- Resumable leases, quotas, digest, claimed/detected type, temporary encryption-provider boundary, quarantine states, and expiry.

Verification:

- Resume, truncation, substitution, quota race, public-path bypass, and cleanup crash tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Unfinished uploads remain private and abandoned leases release their quota.
- `v0.170.0 implementation stop reached. Run pentest for this exact commit.`

### v0.171.0 — Isolated Media Workers

Status: planned.

Prerequisites: v0.170.0

Goal: Contain native or external processor compromise.

Deliverables:

- Isolated worker protocol, process identity, sandbox profile, input/output handles, budgets, cancellation, validation, and no secret/network inheritance.

Verification:

- Crash, hang, output spoof, path escape, resource exhaustion, and compromised-worker simulations pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A terminated media worker leaves the server responsive and its input quarantined.
- `v0.171.0 implementation stop reached. Run pentest for this exact commit.`

### v0.172.0 — Media Probe And Metadata Tool Admission

Status: planned.

Prerequisites: v0.171.0

Goal: Admit mature isolated probing foundations before parsing hostile media metadata.

Deliverables:

- Exact reviewed probe/parser/process foundations and feature scope; supported container/metadata inventory; worker-only execution; unsafe/native/build-script/transitive review; input/output/time/memory budgets; filename normalization contract; CVE and tool-update response. Aetherheim does not build full media/document codecs or parsers.

Verification:

- Malformed public corpora, parser differential, type mismatch, deep/oversized metadata, decompression-shaped bombs, tool crash/hang, output spoof, allocation/resource failure, and platform tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Only admitted probes execute inside the worker with explicit input limits.
- `v0.172.0 implementation stop reached. Run pentest for this exact commit.`

### v0.173.0 — Image Structure And Metadata Admission

Status: planned.

Prerequisites: v0.172.0, v0.171.0

Goal: Extract bounded image structure and privacy-safe metadata through the isolated probe boundary.

Deliverables:

- Format/dimension/frame/orientation/color-profile scope; claimed/detected type; metadata allowlist; location/device metadata stripping policy; animated-image budgets; rejection/provenance report.

Verification:

- Malformed/polyglot/truncated images, dimension/frame bombs, type confusion, EXIF/location leakage, orientation/profile abuse, parser disagreement, crash, cancellation, and deterministic report tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Images remain quarantined until the exact bytes receive a successful bounded structural report.
- `v0.173.0 implementation stop reached. Run pentest for this exact commit.`

### v0.174.0 — Image Derivative Pipeline

Status: planned.

Prerequisites: v0.173.0

Goal: Create immutable policy-bound image renditions.

Deliverables:

- Orientation, resize/crop intent, focal point, format contract, processor version, output digest, metadata privacy, and retry.

Verification:

- Malformed image fixtures, cache collisions, deterministic recipe identity, failed output validation, and original preservation pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Identical admitted inputs and recipes reproduce the declared image derivative.
- `v0.174.0 implementation stop reached. Run pentest for this exact commit.`

### v0.175.0 — Asset Metadata And Accessibility

Status: planned.

Prerequisites: v0.174.0

Goal: Make assets discoverable and accessible without combining rights and deletion authority.

Deliverables:

- Localized title/alt/caption/transcript; language/direction; classification; collections/tags; focal point; derivative inventory; accessibility completeness and fallback; editorial provenance.

Verification:

- Locale fallback/required translation, missing/invalid alternatives, transcript/caption association, classification inheritance, derivative mismatch, search visibility, replacement preview, and accessibility policy tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Each image exposes its effective alternative text and missing translations to editors.
- `v0.175.0 implementation stop reached. Run pentest for this exact commit.`

### v0.176.0 — Asset Rights, Consent, And Expiry

Status: planned.

Prerequisites: v0.175.0

Goal: Prevent publication beyond declared licence, attribution, consent, territory, or time constraints.

Deliverables:

- Licence/attribution/source; consent/model/property releases; territory/channel/time constraints; expiry and renewal; legal hold; policy obligations; publication/search/render enforcement and evidence.

Verification:

- Missing/expired/revoked consent or licence, territory/channel mismatch, stale cache/search/render, renewal race, derivative propagation, hold conflict, import provenance, and override approval tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Rights and consent obligations follow every derivative and block new publication when invalid.
- `v0.176.0 implementation stop reached. Run pentest for this exact commit.`

### v0.177.0 — Media Delivery And CDN Boundary

Status: planned.

Prerequisites: v0.174.0, v0.176.0

Goal: Serve admitted originals and derivatives safely through direct or optional CDN/object delivery.

Deliverables:

- Immutable URL/version model; authorization/viewer/tenant context; range/conditional requests; content type/disposition/nosniff; signed short-lived delivery permits; CDN cache/invalidation policy; private-origin and hotlink policy; download budgets and audit.

Verification:

- Cross-tenant/private asset access, token replay/audience/expiry, path/type/disposition injection, range amplification, stale CDN after revoke/delete/rights expiry, cache mixing, origin bypass, and direct/CDN equivalence tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Delivery never turns blob possession or a guessable URL into authority, and CDN state remains revocable derived state.
- `v0.177.0 implementation stop reached. Run pentest for this exact commit.`

### v0.178.0 — Media library and picker

Status: planned.

Prerequisites: v0.175.0, v0.176.0, v0.177.0

Goal: Let editors find and reuse admitted images.

Deliverables:

- Add collections, scoped search, upload progress, alternative text, rights indicators, selection and usage links.

Verification:

- Pick an existing asset, try a quarantined one, revoke rights and inspect another tenant's search results.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Only eligible assets can be selected and revoked assets disappear from public delivery.
- `v0.178.0 implementation stop reached. Run pentest for this exact commit.`

### v0.179.0 — First illustrated site

Status: planned.

Prerequisites: v0.178.0, v0.145.0, v0.115.0

Goal: Join article authoring, image admission and recovery.

Deliverables:

- Extend the default installation scenario with image upload, processing, alt text, starter layout, publication and restored media.

Verification:

- Publish a photo from a real browser, restart, restore onto a fresh node and compare content and image digests. Repeat with a rejected image.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A restored site serves the correct image and no rejected original is published.
- `v0.179.0 implementation stop reached. Run pentest for this exact commit.`

### v0.180.0 — First-time author usability study

Status: planned.

Prerequisites: v0.179.0

Goal: Find where new users need maintainer intervention.

Deliverables:

- Define task scripts, participant consent, anonymised timing, assistance and error records, severity and retest process.

Verification:

- Observe first-time users install, recover access, edit, upload, publish and revert. Repeat blocked tasks after fixes with fresh participants.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every core task has an observed unassisted completion and zero unresolved task-blocking failures.
- `v0.180.0 implementation stop reached. Run pentest for this exact commit.`

### v0.181.0 — Site health dashboard

Status: planned.

Prerequisites: v0.145.0, v0.93.0, v0.114.0

Goal: Explain whether a site is operating normally.

Deliverables:

- Show storage capacity, last successful backup and restore, queues, version status and recovery actions with permission-filtered diagnostics.

Verification:

- Inject disk pressure, unavailable services, clock gaps and expired credentials. Compare dashboard and CLI.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A user can distinguish an unavailable optional service from an operation that must stop.
- `v0.181.0 implementation stop reached. Run pentest for this exact commit.`

### v0.182.0 — Guided recovery drill

Status: planned.

Prerequisites: v0.181.0, v0.115.0, v0.180.0

Goal: Make recovery practical for a small-site owner.

Deliverables:

- Offer backup selection, integrity check, isolated restore, preview, comparison and separately authorised promotion with rollback instructions.

Verification:

- Restore a fresh SQLite site, refuse incorrect keys and incompatible archives, interrupt promotion and verify the original remains usable.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The owner can verify a restored site before switching traffic with no duplicated queued effects.
- `v0.182.0 implementation stop reached. Run pentest for this exact commit.`

## Public APIs and accounts

### v0.183.0 — GraphQL Read Boundary

Status: planned.

Prerequisites: v0.135.0, v0.169.0, v0.182.0

Goal: Expose the policy-filtered `ContentView` through a bounded versioned GraphQL schema.

Deliverables:

- Schema generation; node and cursor model; field/locale/viewer context; query depth, complexity, aliases, fragments, batching, introspection, persisted-operation, error-redaction, and cache rules.

Verification:

- Draft/private/field/tenant leakage, alias/fragment amplification, cyclic fragments, batching abuse, introspection policy, stale cursor, cache mixing, malformed request, and REST/GraphQL projection-equivalence tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- GraphQL reads use the same application queries and `ContentView` policy semantics as REST; resolvers cannot query providers directly.
- `v0.183.0 implementation stop reached. Run pentest for this exact commit.`

### v0.184.0 — GraphQL Management Operations

Status: planned.

Prerequisites: v0.183.0

Goal: Add mutations without creating a second command or authorization model.

Deliverables:

- Typed mutation inputs/results; idempotency, expected revision, tenant context, policy obligations, upload references, operation receipts, subscription scope, and compatibility rules.

Verification:

- Mutation replay, scope substitution, partial-field errors, alias duplication, stale revision, subscription revocation, operation ambiguity, and REST/GraphQL command-equivalence suites pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every GraphQL mutation is a thin adapter to an existing typed application command with identical authority and audit behavior.
- `v0.184.0 implementation stop reached. Run pentest for this exact commit.`

### v0.185.0 — Generated Client Schema And Compatibility

Status: planned.

Prerequisites: v0.184.0

Goal: Keep browser, server, and future native clients aligned with one source of API truth.

Deliverables:

- Reproducible REST/OpenAPI, GraphQL, TypeScript, Kotlin, and Swift schema/code generation inputs; semantic diff; fixtures; version/deprecation policy; artifact digests.

Verification:

- Two clean generations match byte-for-byte; stale/manual client types, breaking field changes, optionality drift, unsafe unknown handling, and `ContentView` divergence fail CI.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Generated artifacts remain repository/release assets and do not imply
  crates.io, external package-registry publication, a mobile app, mobile
  server operation, or Rust-library embedding support before the dedicated
  post-1.0 milestones pass.
- `v0.185.0 implementation stop reached. Run pentest for this exact commit.`

### v0.186.0 — Integration Event Publication

Status: planned.

Prerequisites: v0.185.0, v0.110.0

Goal: Publish versioned external integration facts without exposing internal event authority.

Deliverables:

- External event catalog and payload versions; tenant/site/data-classification scope; outbox projection; delivery identity; compatibility/deprecation; redaction; retention; replay/export cursor; internal-versus-external event separation.

Verification:

- Draft/private/field/tenant leakage, schema drift, duplicate/reordered projection, stale policy, cursor replay, retention/deletion, redaction, and internal-payload disclosure tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Subscribers see only explicitly projected fields for their authorised scope.
- `v0.186.0 implementation stop reached. Run pentest for this exact commit.`

### v0.187.0 — Signed Webhook Delivery

Status: planned.

Prerequisites: v0.186.0

Goal: Deliver integration events to approved destinations with replay resistance and bounded failure handling.

Deliverables:

- Subscription lifecycle and destination policy; DNS/private-address/redirect controls; signature-provider and secret rotation; timestamp/delivery ID; bounded request/response; retry/backoff/dead-letter; pause/replay; receipts and operator diagnostics.

Verification:

- SSRF/rebinding/redirect, header injection, signature/key rotation, replay, duplicate/reorder, response amplification, timeout, poison destination, cancellation, disable/delete race, and secret/log leakage tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Webhook failure never changes the committed source fact and every retry remains idempotently identifiable.
- `v0.187.0 implementation stop reached. Run pentest for this exact commit.`

### v0.187.1 — Outbound transport policy

Status: planned.

Prerequisites: v0.187.0, v0.121.1

Goal: Prevent integrations from bypassing the transport floor.

Deliverables:

- Centralise host policy for outbound TLS, service identity, proxy delegation, pooling, reconnect and explicit unsupported endpoints. Require fresh evidence per destination.

Verification:

- Exercise a webhook with live qualified and incompatible endpoints, changed routes, replacement connections and an expired exemption.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Each request has a recorded protection class before sensitive data leaves the process. A vendor capability statement cannot replace observed evidence.
- `v0.187.1 implementation stop reached. Run pentest for this exact commit.`

### v0.188.0 — Contacts And Organisations

Status: planned.

Prerequisites: v0.136.0, v0.90.0

Goal: Add privacy-aware contact and organisation records without an implicit marketing audience.

Deliverables:

- Contacts; organisations and membership; source/provenance; purpose/consent/classification; verified communication points; duplicate candidates/merge; activity references; import/export; retention and deletion propagation.

Verification:

- Cross-tenant access, merge/unmerge, identity collision, stale consent/purpose, duplicate resolution, communication verification, import provenance, retention/deletion, and sensitive-field tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A merge preserves provenance and cannot grant a new communication purpose.
- `v0.188.0 implementation stop reached. Run pentest for this exact commit.`

### v0.189.0 — Transactional Mail Composition And Delivery

Status: planned.

Prerequisites: v0.188.0, v0.110.0, v0.187.0, v0.187.1

Goal: Send application mail through bounded provider contracts.

Deliverables:

- Typed template and text alternative; recipient source/purpose; header/address policy; provider identity and secret operation; idempotent outbox delivery; bounded body/attachments; rate, redaction, and delivery receipt.

Verification:

- Header/address/template injection, unsafe links/content, duplicate send, wrong recipient/tenant, oversized attachment, provider timeout/ambiguity, retry, rate, and secret logging tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Retrying delivery preserves one logical message and produces a reconciled receipt.
- `v0.189.0 implementation stop reached. Run pentest for this exact commit.`

### v0.190.0 — Mail Suppression, Bounce, And Complaint Lifecycle

Status: planned.

Prerequisites: v0.189.0

Goal: Process provider feedback without allowing untrusted callbacks to corrupt contact or consent authority.

Deliverables:

- Signed/polled provider event boundary; durable receipt; bounce/complaint normalization; suppression scope/reason/expiry; manual review; consent/contact linkage; replay/reconciliation; privacy retention and audit.

Verification:

- Forged/replayed/out-of-order feedback, wrong recipient/tenant, provider mismatch, duplicate suppression, transient/permanent bounce, complaint race, unsuppress approval, deletion, and reconciliation tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Provider feedback is evidence, not direct authority, and suppression checks remain mandatory at send time.
- `v0.190.0 implementation stop reached. Run pentest for this exact commit.`

### v0.191.0 — Mail Domain Authentication And Deliverability

Status: planned.

Prerequisites: v0.190.0

Goal: Bind sender domains and signing/configuration evidence before production mail is claimed.

Deliverables:

- Sender-domain ownership; SPF/DKIM/DMARC-oriented configuration checks; DKIM signing-provider/key lifecycle; envelope/header alignment; return-path policy; provider/IP identity; TLS policy; reputation/rate guidance; verification, rotation, revoke, and operator diagnostics.

Verification:

- Unverified/dangling domain, forged From/return path, DKIM key mismatch/rotation/revocation, alignment failure, DNS staleness, provider substitution, header injection, TLS downgrade, rate/reputation event, and failover tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Production profiles cannot send from an unverified domain or silently continue with invalid signing/authentication configuration.
- `v0.191.0 implementation stop reached. Run pentest for this exact commit.`

### v0.192.0 — Account Registration, Verification, And Lifecycle

Status: planned.

Prerequisites: v0.129.0, v0.191.0, v0.126.0

Goal: Implement complete account creation and state transitions independently from credential mechanisms.

Deliverables:

- Administrator-created/invited/self-registration profiles; verified communication-point challenge; pending/active/restricted/disabled/deletion states; uniqueness/privacy; resend/change flows; abuse budgets; notifications; retention/erasure and audit.

Verification:

- Enumeration, duplicate/case/Unicode identity, verification replay/substitution, invite theft, resend abuse, concurrent activation/disable/delete, cross-tenant registration, stale sessions/credentials, notification failure, retention/erasure, and restore tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every account state has explicit authentication/session/authorization behavior and launchable public-boundary tests.
- `v0.192.0 implementation stop reached. Run pentest for this exact commit.`

### v0.193.0 — WebAuthn Standards Implementation Admission

Status: planned.

Prerequisites: v0.192.0, v0.6.0

Goal: Admit mature WebAuthn/CBOR/authenticator-data handling instead of implementing the protocol parser in application code.

Deliverables:

- Exact crate/features and supported ceremony/extension/attestation scope; origin/RP policy mapping; bounded CBOR/authenticator/client data; unsafe/native/transitive review; algorithm handoff; browser/platform matrix; CVE-response plan.

Verification:

- Official/mutated vectors, malformed/deep CBOR, duplicate fields, origin/RP/challenge/type confusion, unsupported extension/attestation, feature drift, and cross-browser/platform fixtures pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- WebAuthn protocol parsing and ceremony validation stay behind a reviewed standards boundary and cannot be bypassed by management transport code.
- `v0.193.0 implementation stop reached. Run pentest for this exact commit.`

### v0.194.0 — Authenticator Crypto Provider

Status: planned.

Prerequisites: v0.193.0

Goal: Verify admitted WebAuthn algorithms through explicit platform boundaries.

Deliverables:

- Algorithm allowlist, OS/service provider identity, exact input/output contract, self-tests, failure policy, and no software fallback.

Verification:

- Known-answer, wrong-key, malformed signature, provider downgrade, unavailable provider, and cross-platform suites pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Unsupported algorithms and provider failure prevent successful authentication.
- `v0.194.0 implementation stop reached. Run pentest for this exact commit.`

### v0.195.0 — WebAuthn Data and Ceremony

Status: planned.

Prerequisites: v0.194.0

Goal: Model passkeys and hardware keys without overstating assurance.

Deliverables:

- RP/origin policy, challenges, credential records, counters/backup state, user verification, attestation policy, and command-approval hook.

Verification:

- Origin/RP mismatch, challenge replay, credential substitution, counter policy, and recovery tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A challenge for another origin or expired ceremony never creates a credential.
- `v0.195.0 implementation stop reached. Run pentest for this exact commit.`

### v0.196.0 — TOTP Authenticators

Status: planned.

Prerequisites: v0.195.0

Goal: Add a bounded fallback authenticator without conflating it with account recovery.

Deliverables:

- TOTP provider/algorithm boundary; enrollment proof; secret reference and display window; replay state; clock/skew policy; brute-force budget; disable/replace ceremony; audit and notifications.

Verification:

- Enrollment substitution, replay, brute-force budget, code/secret disclosure, clock skew/movement, concurrent verification, disable/replace, backup restore, and stronger-authenticator preservation tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- An accepted time step cannot be replayed and recovery invalidates old authenticators.
- `v0.196.0 implementation stop reached. Run pentest for this exact commit.`

### v0.197.0 — OIDC Relying-Party Federation

Status: planned.

Prerequisites: v0.192.0, v0.126.0

Goal: Authenticate through explicitly trusted external OIDC issuers.

Deliverables:

- Issuer discovery/pinning; authorization-code/PKCE state; redirect URI; issuer/audience/nonce/time validation; signing-key rotation; claim mapping/linking; step-up/assurance mapping; logout/session linkage; outage and revocation policy.

Verification:

- Mix-up, malicious discovery, redirect, issuer/audience/nonce, key rotation, algorithm downgrade, claim/account collision, tenant, expiry, logout/revocation, and provider outage tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Federation refuses mismatched issuers and prevents silent cross-account linking.
- `v0.197.0 implementation stop reached. Run pentest for this exact commit.`

### v0.198.0 — OAuth Authorization Server Boundary

Status: planned.

Prerequisites: v0.197.0

Goal: Authorize external clients through a narrow standards-compliant server profile when enabled.

Deliverables:

- Client registration/trust; authorization-code/PKCE; redirect policy; consent; tenant/audience/scope model; short-lived access and refresh-token families; rotation/replay/revocation; metadata; signing provider; rate and audit policy.

Verification:

- Client/redirect substitution, code interception/replay, mix-up, PKCE downgrade, consent/scope broadening, audience/tenant confusion, refresh-family replay, key rotation, revocation, and abuse tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Authorization-server behavior is optional, separately profiled, and never inferred from OIDC login support.
- `v0.198.0 implementation stop reached. Run pentest for this exact commit.`

### v0.199.0 — Personal Access Tokens

Status: planned.

Prerequisites: v0.198.0

Goal: Support user-created API credentials without turning them into browser sessions or passwords.

Deliverables:

- Hashed personal token records; one-time display; user/tenant/audience/scope/purpose/expiry; issuance step-up and policy; rotation/revocation/inventory; last-use privacy; secret-memory, rate, notification, and audit rules.

Verification:

- Token substitution/replay, scope/audience/tenant confusion, leaked inventory/value, stale privilege, revocation race, expiry, brute force/rate, log leakage, account disable/delete, and disabled-profile tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Personal tokens have narrower authority than their user, cannot enter browser session flows, and are disabled by profiles that prohibit them.
- `v0.199.0 implementation stop reached. Run pentest for this exact commit.`

### v0.200.0 — Service And Workload Identities

Status: planned.

Prerequisites: v0.199.0

Goal: Authenticate automated workloads through explicit non-human principals and platform identity boundaries.

Deliverables:

- Service/workload principal lifecycle; tenant/audience/scope/purpose; workload identity/provider attestation reference; credential/certificate/token exchange; rotation/revocation; deployment binding; no interactive recovery; inventory, rate, audit, and incident response.

Verification:

- Human/service confusion, workload/deployment substitution, audience/tenant/scope escalation, stale attestation/credential, rotation overlap, revocation race, cloned workload, provider outage, log leakage, and disabled-profile tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Workloads never borrow human credentials or recovery paths, and each identity is bound to a declared deployment/provider profile.
- `v0.200.0 implementation stop reached. Run pentest for this exact commit.`

### v0.201.0 — Device Authorization Flow

Status: planned.

Prerequisites: v0.200.0

Goal: Authorize input-constrained devices without phishing-prone or over-broad token behavior.

Deliverables:

- Optional OAuth device flow; user/device codes; verification URI/origin; polling interval/expiry; client/audience/scope/tenant consent; rate and abuse controls; token issuance/revocation; user notifications and audit.

Verification:

- Code guessing/replay/substitution, phishing origin, client/audience/scope/tenant confusion, polling amplification, concurrent approval/denial, expiry, user-switch, token replay/revocation, and disabled-profile tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Device authorization is optional, visibly consented, short-lived, and never bundled implicitly with personal or workload-token support.
- `v0.201.0 implementation stop reached. Run pentest for this exact commit.`

### v0.202.0 — Authorization Enforcement Acceptance Matrix

Status: planned.

Prerequisites: v0.201.0, v0.60.0, v0.184.0, v0.196.0

Goal: Prove every management and delivery surface consumes the same decisions and obligations.

Deliverables:

- Cross-surface action/field matrix for CLI, REST, GraphQL, browser, jobs, search, render, cache, webhooks, plugins, and imports; allow/deny/obligation scenarios; policy-change invalidation; evidence report.

Verification:

- Real-process tests exercise actor/role/attribute/relationship/policy changes and prove immediate consistent denial/redaction/step-up across every implemented surface and qualified database.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- No supported surface or adapter has a private authorization path or can ignore a typed obligation.
- `v0.202.0 implementation stop reached. Run pentest for this exact commit.`

### v0.202.1 — Identity dependency qualification

Status: planned.

Prerequisites: v0.202.0, v0.187.1

Goal: Make externally controlled credential limitations visible.

Deliverables:

- Map WebAuthn, federation, tokens, service credentials, mail and recovery flows to signing and transport dependencies. Define allowed assurance per flow and an accessible recovery path.

Verification:

- Run real sign-in, recovery, token renewal and revocation scenarios with incompatible and mixed-capability identities.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A classical-only identity path never satisfies a post-quantum authentication requirement, even over hybrid transport.
- `v0.202.1 implementation stop reached. Run pentest for this exact commit.`

### v0.203.0 — Account Lifecycle Acceptance Matrix

Status: planned.

Prerequisites: v0.202.0, v0.192.0, v0.142.0, v0.128.0, v0.202.1

Goal: Prove that real users and administrators can complete the full account lifecycle securely on every supported database.

Deliverables:

- Public-boundary scenarios for administrator bootstrap, account creation, verification, login, logout, session rotation/revocation, password reset, recovery, WebAuthn/TOTP when enabled, role/group change, disable, re-enable, deletion/erasure, audit, and cross-tenant denial.

Verification:

- Launch real Aetherheim server/worker processes and run the complete lifecycle through public management/browser boundaries on SQLite with restart, concurrent sessions, database failure and hostile input. Add every subsequent database at its live qualification. Repeat with cache and OpenBao failures when enabled. Node failover belongs to clustered site acceptance.
- No internal repository call, mock authenticator, or in-memory database substitutes for the end-to-end support evidence; deterministic tests remain additive.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every claimed authentication method, database, platform, and deployment profile has a passing launchable account-lifecycle scenario or is explicitly absent from the support matrix.
- `v0.203.0 implementation stop reached. Run pentest for this exact commit.`

### v0.204.0 — Generated Security Profile Bundles

Status: planned.

Prerequisites: v0.203.0

Goal: Make profile names executable, diffable policy rather than scattered configuration folklore.

Deliverables:

- Generated Personal, Standard, Hardened and Regulated security policies with independent topology, offline and module settings; safe defaults; override authority/risk diff; conformance scenario mapping; upgrade compatibility; recovery path.

Verification:

- Golden bundle generation, profile-to-profile authority diffs, missing control, unsafe override, upgrade drift, default-install usability, and recovery scenarios pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Personal and Standard remain one-command approachable while advanced services and hardening are explicit opt-ins with visible consequences.
- `v0.204.0 implementation stop reached. Run pentest for this exact commit.`

### v0.205.0 — Privileged Support And Impersonation Sessions

Status: planned.

Prerequisites: v0.204.0

Goal: Allow tightly controlled support actions without hiding the real actor or granting ambient administrator impersonation.

Deliverables:

- Explicit request/approval/reason/ticket/purpose; actor/effective actor/executor attribution; scope/time/action limits; step-up; user notification/consent profile; visible banner; prohibited actions; immediate revoke; immutable audit/receipt and review report.

Verification:

- Self-approval, forged/stale approval, hidden actor, scope/tenant escalation, prohibited credential/payment/privacy action, session extension, cache confusion, revoke race, notification suppression, audit failure, and browser/API/CLI tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Impersonation is never anonymous, unlimited, or equivalent to the user's own authenticated session.
- `v0.205.0 implementation stop reached. Run pentest for this exact commit.`

### v0.206.0 — Editor Collaboration Operation Layer

Status: planned.

Prerequisites: v0.148.0, v0.203.0

Goal: Add realtime collaboration without making a CRDT or editor log the canonical content model.

Deliverables:

- Versioned collaboration-operation boundary; admitted algorithm/runtime decision; presence separation; bounded operation log; actor/tenant context; checkpoint-to-pure-document-transformation; disconnect/rebase/recovery semantics.

Verification:

- Concurrent edits, reordered/duplicated/lost operations, malicious operation payloads, stale permissions, tenant substitution, disconnect, compact/checkpoint, and final canonical document validation tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Collaboration state can be discarded or rebuilt without changing canonical revision semantics, and no home-grown CRDT is admitted without its own dependency/design review.
- `v0.206.0 implementation stop reached. Run pentest for this exact commit.`

### v0.207.0 — Realtime Collaboration Transport

Status: planned.

Prerequisites: v0.206.0

Goal: Carry presence and bounded collaboration operations over authenticated cancellable realtime connections.

Deliverables:

- WebSocket or admitted equivalent transport; origin/session/tenant/document binding; connection/resume identity; sequence/ack/backpressure; message and rate budgets; presence privacy; permission-epoch revalidation; drain/reconnect; proxy compatibility and audit.

Verification:

- Cross-origin/tenant/document connection, stolen resume token, replay/reorder/gap, oversized/flooded messages, stale permission/session, slow consumer, node/proxy loss, reconnect, drain, presence leak, and malformed framing tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Realtime transport carries validated operations only and cannot become a second canonical or authorization path.
- `v0.207.0 implementation stop reached. Run pentest for this exact commit.`

## Production reference

### v0.208.0 — PostgreSQL Driver Admission

Status: planned.

Prerequisites: v0.203.0, v0.6.0, v0.207.0, v0.187.1

Goal: Admit a mature PostgreSQL client behind a first-party production database boundary.

Deliverables:

- Exact reviewed crate/features; protocol/server scope; authentication-provider interface; TLS/proxy assumption; unsafe/native/build-script and transitive review; framing/result budgets; cancellation; server identity; platform and CVE-response policy. Aetherheim does not implement PostgreSQL wire/authentication protocols.

Verification:

- Malformed frames, downgrade, wrong server, oversized messages, cancellation, and timeout tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- PostgreSQL feature, platform and authentication requirements have an explicit admission decision.
- `v0.208.0 implementation stop reached. Run pentest for this exact commit.`

### v0.209.0 — PostgreSQL Session and Query Path

Status: planned.

Prerequisites: v0.208.0

Goal: Implement bounded typed sessions and parameterised queries.

Deliverables:

- Startup, authentication exchange boundary, prepared operations, transaction status, result decoding, and connection reset.

Verification:

- Protocol corpus, injection, desynchronisation, partial I/O, and reconnect suites pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A failed or cancelled PostgreSQL transaction leaves no state on a reused connection.
- `v0.209.0 implementation stop reached. Run pentest for this exact commit.`

### v0.210.0 — PostgreSQL Content Store

Status: planned.

Prerequisites: v0.209.0

Goal: Reach portable content/revision/relationship semantics on PostgreSQL.

Deliverables:

- Content/schema/revision/relationship mappings; immutable publication roots; expected revisions; tenant/site constraints; content outbox coupling; indexes and archive identity.

Verification:

- Shared content conformance, concurrent/stale writes, deadlock/retry, isolation, cross-tenant relationships, publication immutability, and archive-root tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- PostgreSQL rejects stale writes and preserves immutable published revisions across restart.
- `v0.210.0 implementation stop reached. Run pentest for this exact commit.`

### v0.211.0 — PostgreSQL Identity And Session Store

Status: planned.

Prerequisites: v0.210.0

Goal: Implement identity, credential metadata, session, group, and policy state independently from content storage.

Deliverables:

- Principal/account/credential metadata mappings; communication-point uniqueness; opaque session and revocation records; groups/policy epochs; tenant constraints; privacy indexes; audit/outbox coupling.

Verification:

- Duplicate/cross-tenant identity, credential/session separation, revocation races, concurrent account change, privacy query, ambiguous commit, deadlock/retry, and redacted diagnostics tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Content access cannot expose credential/session records and identity authority has separate conformance evidence.
- `v0.211.0 implementation stop reached. Run pentest for this exact commit.`

### v0.212.0 — PostgreSQL APSP Query Translation

Status: planned.

Prerequisites: v0.211.0

Goal: Translate the complete portable query profile without PostgreSQL-specific semantic leakage.

Deliverables:

- Typed predicates/projections; text/time/value mapping; stable sort/cursors; relationships; aggregates; locale fallback; consistency intent; cost/explain budgets; normalized results/errors.

Verification:

- APSP differential/property/history suites cover collation, null/missing, timezone, pagination mutation, traversal, aggregates, isolation, injection, cost amplification, cancellation, and error normalization.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- PostgreSQL-native extensions remain separately qualified and cannot change portable query results.
- `v0.212.0 implementation stop reached. Run pentest for this exact commit.`

### v0.213.0 — PostgreSQL Jobs And Outbox

Status: planned.

Prerequisites: v0.212.0

Goal: Implement durable asynchronous work on the production-reference provider.

Deliverables:

- Leased jobs, deterministic schedule slots, transactional claim/completion/outbox, fencing inputs, retry/dead-letter, cancellation, fairness, and bounded queue operations.

Verification:

- Crash/recovery at every claim/complete phase, lease contention, stale fence, duplicate schedule, poison work, cancellation, fairness, and outbox replay fixtures pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Reclaimed jobs reject completion by the prior PostgreSQL lease holder.
- `v0.213.0 implementation stop reached. Run pentest for this exact commit.`

### v0.214.0 — PostgreSQL Audit Store

Status: planned.

Prerequisites: v0.213.0

Goal: Complete append-oriented gap-detectable audit on PostgreSQL.

Deliverables:

- Chained audit records/checkpoints; per-domain sequences; safe diffs/redaction; mandatory-audit failure policy; verification/export; retention/hold constraints and operator receipts.

Verification:

- Audit delete/reorder/fork/exhaustion, concurrent append, redaction/inference, checkpoint/export verification, retention/hold, backup/restore, and mandatory-audit failure fixtures pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- PostgreSQL audit authority has independent tamper, exhaustion, privacy, backup, and recovery evidence.
- `v0.214.0 implementation stop reached. Run pentest for this exact commit.`

### v0.215.0 — PostgreSQL Migration Operations

Status: planned.

Prerequisites: v0.214.0

Goal: Implement resumable expand/contract and online schema operations on PostgreSQL.

Deliverables:

- Migration locks/checkpoints; preconditions; expand/contract compatibility; backfill and online-index operations; validation; rollback/data-loss class; old/new application overlap; backup requirement and operator receipts.

Verification:

- Interruption/resume at every operation, concurrent migrator, failed backfill/index, lock loss, old/new version overlap, cancellation, rollback, irreversible warning, and post-migration APSP validation pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every PostgreSQL schema change is typed, resumable, validated, and explicit about rollback/data-loss boundaries.
- `v0.215.0 implementation stop reached. Run pentest for this exact commit.`

### v0.216.0 — PostgreSQL Operational Qualification

Status: planned.

Prerequisites: v0.215.0, v0.211.0, v0.212.0, v0.213.0, v0.214.0, v0.187.1

Goal: Qualify pooling, health, backup, recovery, and performance for the production reference.

Deliverables:

- Pool/session budgets; health/readiness; connection rotation; backup/PITR hooks; failover profile; query-plan and capacity baselines; exact provider qualification manifest and operational runbook.

Verification:

- Observe PostgreSQL negotiated protection on connect, pool reuse, replica switch and failover. Reject incompatible endpoints under the required profile.
- Live supported versions/topologies cover pool exhaustion, credential/TLS rotation, failover, PITR, slow queries, cancellation, maintenance, restart, capacity, and recovery without semantic drift.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- PostgreSQL becomes the production reference only for the exact live-qualified versions and settings.
- `v0.216.0 implementation stop reached. Run pentest for this exact commit.`

### v0.217.0 — SQLite and PostgreSQL portability rehearsal

Status: planned.

Prerequisites: v0.216.0, v0.203.0, v0.113.0, v0.115.0

Goal: Demonstrate the second production storage path against real site data.

Deliverables:

- Extend the archive, recovery and account suites to PostgreSQL. Record exact versions, compatible settings and a migration checklist.

Verification:

- Move an illustrated site in both directions. Compare revision history, rights, routes, accounts and pending jobs after restart.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Both databases reproduce the same public pages and deny the same private requests after migration.
- `v0.217.0 implementation stop reached. Run pentest for this exact commit.`

### v0.218.0 — Linux Service Packaging

Status: planned.

Prerequisites: v0.217.0, v0.117.0, v0.117.1

Goal: Qualify native and portable Linux deployment without assuming a container runtime.

Deliverables:

- GNU/musl and supported architectures; standalone archive; systemd/OpenRC-style guidance where applicable; dedicated user/directories; capabilities/permissions; rootless mode; logs/limits; install/upgrade/rollback/uninstall; distribution support matrix.

Verification:

- Clean supported distributions/architectures cover install, initialize, direct serve, service restart/drain, permissions, read-only paths, upgrade/rollback, backup/restore, uninstall, and hostile pre-existing filesystem state.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Linux support names exact distributions/libc/architectures and never relies only on a developer machine or OCI image.
- `v0.218.0 implementation stop reached. Run pentest for this exact commit.`

### v0.219.0 — Windows Service Packaging

Status: planned.

Prerequisites: v0.218.0

Goal: Qualify native Windows operation and service lifecycle.

Deliverables:

- MSVC and any retained GNU profile; archive/installer decision; Windows service identity; ACLs/data directories; certificate/secret integration; Event Log/diagnostics; firewall guidance; install/upgrade/rollback/uninstall and support matrix.

Verification:

- Clean supported Windows versions cover install, service identity/ACLs, direct serve/TLS, restart/drain, path/Unicode/locking behavior, upgrade/rollback, backup/restore, diagnostics, uninstall, and hostile pre-existing state.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Windows support is real packaged operation, not cross-compilation alone.
- `v0.219.0 implementation stop reached. Run pentest for this exact commit.`

### v0.220.0 — macOS Service Packaging

Status: planned.

Prerequisites: v0.219.0

Goal: Qualify native macOS operation on Intel and Apple Silicon.

Deliverables:

- Universal/separate artifact decision; signing/notarization boundary; launchd guidance; user/service identity and directories; Keychain/certificate/secret integration; quarantine attributes; install/upgrade/rollback/uninstall and support matrix.

Verification:

- Clean supported macOS/architectures cover verification, quarantine/notarization, install, launchd/restart/drain, permissions, TLS, upgrade/rollback, backup/restore, diagnostics, uninstall, and wrong-architecture/substitution failures.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- macOS support includes verified packaged lifecycle on both claimed architectures.
- `v0.220.0 implementation stop reached. Run pentest for this exact commit.`

### v0.221.0 — FreeBSD Service Packaging

Status: planned.

Prerequisites: v0.220.0

Goal: Qualify FreeBSD operation separately from Linux and other BSD assumptions.

Deliverables:

- Exact FreeBSD versions/architectures; archive/pkg decision; rc.d/service identity; filesystem/permission/socket/TLS differences; jail guidance where supported; install/upgrade/rollback/uninstall and limitations.

Verification:

- Native runners cover clean install, rc lifecycle, direct serve/TLS, permissions, filesystem locking, jail profile, restart/drain, upgrade/rollback, backup/restore, diagnostics, and uninstall on every claimed FreeBSD cell.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- FreeBSD support requires native runtime evidence and never follows from a compile-only target check.
- `v0.221.0 implementation stop reached. Run pentest for this exact commit.`

### v0.222.0 — NetBSD Service Packaging

Status: planned.

Prerequisites: v0.221.0

Goal: Qualify NetBSD operation independently from FreeBSD and Linux assumptions.

Deliverables:

- Exact NetBSD versions/architectures; archive/pkgsrc decision; rc.d/service identity; filesystem/permission/socket/TLS differences; chroot guidance where supported; install/upgrade/rollback/uninstall and limitations.

Verification:

- Native runners cover clean install, rc lifecycle, direct serve/TLS, permissions, filesystem locking, chroot profile, restart/drain, upgrade/rollback, backup/restore, diagnostics, and uninstall on every claimed NetBSD cell.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- NetBSD support requires native runtime evidence and never follows from FreeBSD behavior or a compile-only target check.
- `v0.222.0 implementation stop reached. Run pentest for this exact commit.`

### v0.223.0 — Rootless OCI And Compose Packaging

Status: planned.

Prerequisites: v0.222.0

Goal: Qualify container images and simple multi-role composition independently from native packages.

Deliverables:

- Minimal non-root images; immutable digest; multi-architecture manifest; read-only root/filesystem mounts; UID/GID and capabilities; health/readiness; serve/worker/scheduler composition; secrets/config; resource limits; upgrade/rollback/uninstall and SBOM/provenance linkage.

Verification:

- Rootless Podman and supported container runtimes cover pull/verify, read-only/no-capability operation, volume permissions, network isolation, health/drain, multi-role restart, upgrade/rollback, backup/restore, digest substitution, and cleanup.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Container support is rootless by default and never requires ambient host privileges or mutable image tags for release identity.
- `v0.223.0 implementation stop reached. Run pentest for this exact commit.`

### v0.224.0 — Air-Gapped Installation Bundle

Status: planned.

Prerequisites: v0.223.0

Goal: Install, verify, update, roll back, and revoke Aetherheim without network access.

Deliverables:

- Complete platform artifact/dependency/package/tool/trust metadata bundle; offline signatures/SBOM/provenance/advisories/revocations; import/export media policy; expiry/freeze rules; update/rollback runbook; reproducible inventory and evidence.

Verification:

- Clean isolated environments cover install, verify, operate, update, rollback, revoked/stale metadata, missing/substituted artifact, trust-root rotation, extension/theme bundle, backup/restore, and complete uninstall with network physically unavailable.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Air-gapped support has no hidden online fetch and can still detect known bundled revocations and stale metadata truthfully.
- `v0.224.0 implementation stop reached. Run pentest for this exact commit.`

### v0.225.0 — Trusted Reverse Proxy Boundary

Status: planned.

Prerequisites: v0.121.0, v0.224.0

Goal: Support direct serving and optional reverse proxies without trusting attacker-supplied topology metadata.

Deliverables:

- Trusted-peer policy, canonical Forwarded/X-Forwarded profile, client/scheme/host/port/certificate/request-ID derivation, hop-by-hop stripping, optional PROXY protocol scope, health/admin exposure, request bounds, retry contract, and proxy-aware audit fields.

Verification:

- Untrusted/conflicting headers, spoofed host/scheme/client, malformed PROXY frames, request smuggling, duplicate non-idempotent retry, redirect/cookie origin, health exposure, and direct-versus-proxied equivalence tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Only trusted peers can influence origin derivation and direct requests ignore untrusted forwarding data.
- `v0.225.0 implementation stop reached. Run pentest for this exact commit.`

### v0.225.1 — Two-leg proxy verification

Status: planned.

Prerequisites: v0.225.0, v0.121.1

Goal: Qualify ingress and upstream protection independently.

Deliverables:

- Require an authenticated edge configuration and separate evidence for client-to-edge and edge-to-origin, or documented local IPC. Distinguish TLS passthrough from termination.

Verification:

- Run real proxy journeys with a single incompatible leg, untrusted forwarded metadata, certificate rotation and direct-origin access attempts.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Neither leg inherits the other’s protection. Missing edge evidence cannot produce an end-to-end claim.
- `v0.225.1 implementation stop reached. Run pentest for this exact commit.`

### v0.226.0 — Optional Fluxheim Deployment Profile

Status: planned.

Prerequisites: v0.225.0, v0.225.1

Goal: Qualify Aetherheim behind Fluxheim as an optional web-server, reverse-proxy, and load-balancer topology.

Deliverables:

- Versioned example configuration, upstream TLS/mTLS ownership, forwarding profile, active readiness check, safe retry budget, connection limits, WebSocket/HTTP compatibility, drain, slow start, all-down response, logging correlation, and upgrade/rollback runbook.

Verification:

- Exercise both Fluxheim legs, passthrough where offered, rotation and incompatible upstreams. Verify actual protection independently of forwarding headers.
- Live direct and Fluxheim-proxied conformance covers headers, bodies, streaming/upgrades where supported, retries, health transitions, node drain/recovery, stale membership, complete upstream loss, TLS identity, limits, and audit correlation.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Fluxheim remains out of process and optional; Aetherheim has no runtime dependency on it.
- `v0.226.0 implementation stop reached. Run pentest for this exact commit.`

### v0.227.0 — Personal installation qualification

Status: planned.

Prerequisites: v0.218.0, v0.219.0, v0.220.0, v0.221.0, v0.222.0, v0.223.0, v0.224.0, v0.179.0

Goal: Keep a single local installation approachable.

Deliverables:

- Publish a minimal single-binary recipe using SQLite, local blobs, local secret references and bounded in-process cache.

Verification:

- Install cleanly with external services unavailable and outbound access denied. Create an owner, publish, upgrade and restore.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The complete local journey works with all optional providers disabled and documents its operating limits.
- `v0.227.0 implementation stop reached. Run pentest for this exact commit.`

### v0.228.0 — Standard installation qualification

Status: planned.

Prerequisites: v0.227.0, v0.226.0, v0.216.0

Goal: Prove a single production server can be operated independently.

Deliverables:

- Publish a PostgreSQL and local blob recipe with direct TLS, least privilege and optional proxy instructions.

Verification:

- Launch packaged binaries, rotate credentials, publish, upgrade and restore. Repeat with a reviewed proxy and denied optional traffic.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The direct configuration needs only its declared services and the proxied configuration preserves origin and permissions.
- `v0.228.0 implementation stop reached. Run pentest for this exact commit.`

## Media and extension ecosystem

### v0.229.0 — Malware Scanning Provider Boundary

Status: planned.

Prerequisites: v0.228.0, v0.170.0

Goal: Add optional defense-in-depth malware scanning without treating scanner output as structural validation or absolute safety.

Deliverables:

- Scanner/process/provider identity; signature/version freshness; bounded stream/file handoff; timeout/quota; clean/suspicious/malicious/error outcomes; quarantine retention; rescan policy; privacy/egress controls; operator override authority and explicit non-claim.

Verification:

- EICAR/synthetic fixtures, scanner outage/hang/crash, stale signatures, oversized/partial files, substitution/TOCTOU, archive bombs, false-positive override, privacy leakage, rescan, and audit scenarios pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A clean scan never bypasses type/structure/content validation, and scanner absence follows the configured fail-closed profile.
- `v0.229.0 implementation stop reached. Run pentest for this exact commit.`

### v0.230.0 — Document And Archive Structure Admission

Status: planned.

Prerequisites: v0.229.0

Goal: Inspect supported documents and archives without extraction or parser authority escaping quarantine.

Deliverables:

- PDF/office/document/archive scope; page/member/depth/expanded-size and compression-ratio limits; encrypted/macro/active-content policy; safe member names; nested-container policy; rejection/provenance report.

Verification:

- Malformed/polyglot/encrypted/macro documents, zip slips, symlink/device entries, nested and decompression bombs, duplicate names, parser crash/hang, partial output, cancellation, and privacy metadata tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Archive/document admission never writes attacker-selected paths or enables active content, and unsupported formats remain quarantined.
- `v0.230.0 implementation stop reached. Run pentest for this exact commit.`

### v0.231.0 — Audio And Video Structure Admission

Status: planned.

Prerequisites: v0.230.0

Goal: Extract bounded audiovisual structure without decoding in the application process.

Deliverables:

- Supported container/codec metadata; duration/track/chapter/subtitle/frame-rate/dimension limits; claimed/detected type; embedded attachment and metadata policy; rejection/provenance report.

Verification:

- Malformed/polyglot/truncated containers, extreme duration/rate/dimensions/tracks, attachment abuse, metadata leakage, parser crash/hang, cancellation, timeout, and cross-tool disagreement tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Audio/video bytes remain private until their exact structure and declared processing path are admitted.
- `v0.231.0 implementation stop reached. Run pentest for this exact commit.`

### v0.232.0 — Audio And Video Derivative Pipeline

Status: planned.

Prerequisites: v0.231.0

Goal: Produce bounded immutable audiovisual renditions through isolated admitted processors.

Deliverables:

- Transcode/package recipe identity; codec/container/profile allowlist; duration/resolution/bitrate limits; thumbnails/waveforms/subtitle handling; cancellation/progress; output revalidation; digest/provenance; metadata privacy.

Verification:

- Malformed inputs, processor crash/hang, resource exhaustion, recipe collision, truncated/spoofed output, subtitle injection, metadata leak, retry/cancel, deterministic identity, and original-preservation tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every audiovisual output is immutable, revalidated, recipe/version identified, and never trusted merely because a processor exited successfully.
- `v0.232.0 implementation stop reached. Run pentest for this exact commit.`

### v0.233.0 — Document Preview And Safe Download Pipeline

Status: planned.

Prerequisites: v0.232.0

Goal: Generate inert document previews while preserving safe original-download policy.

Deliverables:

- Page/text/thumbnail preview recipes; active-content stripping or rejection; isolated conversion; output revalidation; preview limits; original-download disposition/type/nosniff policy; provenance and accessibility extraction hints.

Verification:

- Malformed/active/encrypted documents, converter crash/hang, script-bearing output, MIME sniffing, content-disposition injection, partial preview, resource exhaustion, retry, and original-preservation tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Browser-facing previews are inert validated derivatives; original downloads cannot execute inline by accidental content sniffing.
- `v0.233.0 implementation stop reached. Run pentest for this exact commit.`

### v0.234.0 — Asset Usage, Replacement, And Lifecycle

Status: planned.

Prerequisites: v0.233.0

Goal: Make asset replacement and deletion complete, explainable, and recoverable.

Deliverables:

- Complete usage graph; published/draft/theme/plugin/form/commerce references; replacement/relink plan; soft-delete/purge/hold; derivative cleanup; archive/export; stale-projection repair; operation receipt.

Verification:

- Hidden/stale/missing references, concurrent publish/replacement, partial relink, delete/hold conflict, derivative/cache/search cleanup, restore, archive round-trip, and cross-provider migration tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Purge cannot proceed without a complete current usage decision, and partial replacement remains recoverable.
- `v0.234.0 implementation stop reached. Run pentest for this exact commit.`

### v0.235.0 — Versioned WIT Worlds And Plugin ABI

Status: planned.

Prerequisites: v0.162.0, v0.234.0

Goal: Freeze extension types and imports before choosing or instantiating a runtime.

Deliverables:

- Versioned Component Model WIT worlds; canonical scalar/error/resource/event/proposal types; generated bindings; compatibility and feature negotiation; no imports by default; explicit prohibition of ambient WASI filesystem, environment, socket, clock, and randomness.

Verification:

- Reproducible binding generation, old/new host and guest fixtures, unknown-required feature failures, type confusion, malformed strings/lists/resources, and import inventory tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Host/runtime/SDK implementations consume the same reviewed WIT artifacts and cannot add ambient imports privately.
- `v0.235.0 implementation stop reached. Run pentest for this exact commit.`

### v0.236.0 — Capability Broker

Status: planned.

Prerequisites: v0.235.0

Goal: Make extension authority narrow and parameterised.

Deliverables:

- Content/media/job/http/secret/mail/render/admin capabilities; actor delegation; grant/revoke epochs; audit; deny ambient authority.

Verification:

- Privilege broadening, confused deputy, cross-tenant, stale grant, delegation, and default-deny model tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Revoked capabilities fail on the next host call and cannot be transferred between tenants.
- `v0.236.0 implementation stop reached. Run pentest for this exact commit.`

### v0.237.0 — Typed Extension Events And Interceptors

Status: planned.

Prerequisites: v0.236.0

Goal: Replace ambient global hooks with ordered typed and bounded extension points.

Deliverables:

- Typed event subscriptions; pure pre-commit proposal/validation interceptors; post-commit notification rules; deterministic ordering; per-handler budgets; reentrancy ban; failure/timeout policy; extension contribution manifest.

Verification:

- Ordering, timeout, trap, replay, stale grants, recursive invocation, conflicting proposals, committed-event failure, tenant context, and uninstall/update scenarios pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A post-commit extension failure cannot make a committed operation uncommitted, and no hook bypasses normal policy or validation.
- `v0.237.0 implementation stop reached. Run pentest for this exact commit.`

### v0.238.0 — Runtime Admission And Component Validation

Status: planned.

Prerequisites: v0.235.0, v0.6.0

Goal: Admit mature standards tooling and reject malformed or unsupported components before execution.

Deliverables:

- Exact-pinned mature Component Model runtime/tooling review; minimal feature graph; platform/unsafe/CVE/maintenance response; Aetherheim package and manifest limits; standards validator invocation; import/export/feature/resource allowlists; compatibility report. Aetherheim does not implement a WebAssembly parser.

Verification:

- Official/mutated components, parser differential fixtures, deep/large sections, unsupported proposals, unknown-required features, forbidden imports, platform matrix, and known-vulnerability response rehearsal pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The chosen runtime/tooling is user-approved through the dependency gate; if no maintained secure candidate meets the contract, executable plugins remain unsupported.
- `v0.238.0 implementation stop reached. Run pentest for this exact commit.`

### v0.239.0 — Admitted Component Runtime Integration

Status: planned.

Prerequisites: v0.238.0, v0.235.0

Goal: Instantiate the empty WIT world through the admitted mature runtime behind an Aetherheim-owned adapter.

Deliverables:

- Runtime engine/store/instance adapter; empty-world linking; no ambient WASI; typed value/resource crossing; trap isolation; cancellation; per-invocation identity; clean teardown; optional hardened out-of-process host design. No custom interpreter, compiler, JIT, or execution engine.

Verification:

- Runtime conformance vectors, empty-world import proof, memory/table isolation, trap/cancel/host survival, teardown/leak, repeated-instantiation, version/platform, and optional process-boundary tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A guest trap leaves no reusable handles or ambient host access.
- `v0.239.0 implementation stop reached. Run pentest for this exact commit.`

### v0.240.0 — Component Resource Governance

Status: planned.

Prerequisites: v0.239.0

Goal: Bound every guest and host resource independently and recover cleanly after exhaustion.

Deliverables:

- Fuel and deadline epochs; memory/table/stack/call-depth; host-call, copy/output, storage, HTTP, concurrency, log, and job budgets; fair scheduling; cancellation and instance quarantine policy; metrics without guest-secret leakage.

Verification:

- Infinite loops, memory/table growth, recursion, host-call storms, oversized copies/results, concurrent starvation, cancellation races, trap storms, leaked handles, noisy logs, and restart/recovery tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every executable extension resource has a measured limit, denial behavior, operator signal, and recovery scenario.
- `v0.240.0 implementation stop reached. Run pentest for this exact commit.`

### v0.241.0 — Component Handles And Proposal Host Calls

Status: planned.

Prerequisites: v0.240.0, v0.236.0

Goal: Expose only typed capability-checked in-process proposal operations.

Deliverables:

- Unguessable invocation-scoped typed handle table carrying tenant, actor, grant epoch, and expiry; content/media/render/job proposals; bounded guest-memory copies; output validation; namespaced state proposals; no retained guest pointers, reentrant calls, or host network waits inside authoritative transactions.

Verification:

- Forged handle, stale grant, reentrancy, quota, timeout, proposal substitution, and host-crash containment tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Forged or expired handles cannot cause a committed application command.
- `v0.241.0 implementation stop reached. Run pentest for this exact commit.`

### v0.242.0 — Brokered External Operations

Status: planned.

Prerequisites: v0.241.0, v0.187.1

Goal: Expose network, mail, and secret use as named least-authority operations rather than raw sockets or values.

Deliverables:

- Named outbound HTTP/mail/secret operations; destination/method/header/body/response policy; DNS and redirect handling; private/metadata address denial; data-classification egress checks; secret operation handles; audit and cancellation.

Verification:

- SSRF, DNS rebinding, redirect-to-private, proxy confusion, header smuggling, body amplification, secret disclosure, stale grants, cancellation, quota, and cross-tenant operation tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Plugins receive neither raw sockets nor general secret plaintext, and all external effects remain idempotent/reconcilable application operations.
- `v0.242.0 implementation stop reached. Run pentest for this exact commit.`

### v0.243.0 — Extension State and Migrations

Status: planned.

Prerequisites: v0.242.0

Goal: Keep plugin state portable and recoverable.

Deliverables:

- Namespaced records/blobs/config, quotas, typed migrations, staging, checkpoints, AHAF export/import, retain/export/purge uninstall modes.

Verification:

- Cross-plugin isolation, failed migration, rollback, downgrade, quota, and archive round-trip tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A failed extension migration leaves the previous state readable.
- `v0.243.0 implementation stop reached. Run pentest for this exact commit.`

### v0.244.0 — Extension UI Isolation

Status: planned.

Prerequisites: v0.243.0

Goal: Prevent plugin frontend code from inheriting admin authority.

Deliverables:

- Declarative panels; isolated-origin advanced panels; short-lived audience tokens; postMessage schemas; CSP and integrity metadata.

Verification:

- Cookie access, origin confusion, token audience, message spoof, CSP weakening, and revoked-panel tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A panel cannot read management credentials or send an unchecked cross-origin request.
- `v0.244.0 implementation stop reached. Run pentest for this exact commit.`

### v0.245.0 — Extension Registry, Update, And Offline Trust

Status: planned.

Prerequisites: v0.163.0, v0.243.0, v0.163.1

Goal: Discover and update ecosystem packages without turning a registry or network into installation authority.

Deliverables:

- Signed registry/update metadata; publisher/package/version identity; freeze/rollback protection; mirrors; revocation/compromise; package lock; staged download; offline/air-gapped bundles; trust-root rotation and operator policy.

Verification:

- Verify post-quantum registry metadata, expiry and publisher signatures during online updates and disconnected recovery.
- Registry/mirror substitution, stale/freeze/rollback metadata, revoked key/package, publisher takeover, partial download, lock drift, offline expiry/rotation, compromise response, and prior-version recovery tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Registry metadata can propose bytes only; local verification and explicit policy approval remain authoritative.
- `v0.245.0 implementation stop reached. Run pentest for this exact commit.`

### v0.246.0 — Extension Activation and Rollback

Status: planned.

Prerequisites: v0.243.0, v0.244.0, v0.163.0, v0.245.0

Goal: Make lifecycle changes atomic and observable.

Deliverables:

- Discover/fetch/verify/inspect/approve/stage/activate/observe/upgrade/rollback/disable/purge state machine and prior-version retention.

Verification:

- Failure at every transition leaves one coherent active state; permission increases require fresh approval.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Failed activation restores the prior version and its exact grants.
- `v0.246.0 implementation stop reached. Run pentest for this exact commit.`

### v0.247.0 — Extension permission review UI

Status: planned.

Prerequisites: v0.246.0

Goal: Make permission decisions understandable to a site owner.

Deliverables:

- Show publisher identity, licence, required access, affected data, update differences and explicit consent in the dashboard.

Verification:

- Install a signed sample, reject an expanded grant and cancel during staging.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The previous version and grants remain intact until the owner confirms the exact change.
- `v0.247.0 implementation stop reached. Run pentest for this exact commit.`

### v0.248.0 — Extension safe mode

Status: planned.

Prerequisites: v0.247.0

Goal: Recover a site when an extension fails during startup.

Deliverables:

- Provide a local authenticated recovery command, disabled-start mode, state preservation and staged reactivation.

Verification:

- Break an extension upgrade, restart in safe mode, inspect failures, roll back and restart normally.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- An owner can regain access without executing the failed extension or editing the database.
- `v0.248.0 implementation stop reached. Run pentest for this exact commit.`

### v0.249.0 — Extension SDK and Conformance

Status: planned.

Prerequisites: v0.246.0, v0.248.0

Goal: Give developers safe bindings without publishing crates.

Deliverables:

- In-repository SDK sources/templates, host simulator, capability mocks, deterministic clock/random, fixture site, package builder, and conformance runner.

Verification:

- Independent sample components, malicious fixtures, compatibility matrix, and generated-binding reproducibility pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The reference SDK builds and tests a sample package from a clean checkout.
- `v0.249.0 implementation stop reached. Run pentest for this exact commit.`

### v0.250.0 — One-Command Extension Development Loop

Status: planned.

Prerequisites: v0.249.0

Goal: Make secure extension development approachable without requiring a production database, cache, cluster, or secret service.

Deliverables:

- `aetherheim dev`; ephemeral local site; deterministic clock/random/network fixtures; capability simulator; event trace; package inspect/diff/sign flow; sample and malicious extensions for every supported guest language; offline documentation.

Verification:

- A clean machine can build, run, inspect, test, package, upgrade, roll back, and remove each sample; denied capability, trap, quota, state migration, permission increase, and offline scenarios fail predictably.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The default author loop needs only the documented local toolchain, while optional advanced services remain explicit profile additions.
- `v0.250.0 implementation stop reached. Run pentest for this exact commit.`

### v0.251.0 — Guest Language SDK Qualification Framework

Status: planned.

Prerequisites: v0.250.0

Goal: Let each selected guest language earn support independently from the WIT contract and runtime.

Deliverables:

- Language/toolchain selection criteria; exact compiler/bindgen/package-builder versions; generated binding adapter; deterministic/offline build policy; minimal/malicious sample suite; support matrix; insertion rule requiring a separate patch milestone per future language.

Verification:

- A deliberately incompatible toolchain, stale bindings, nondeterministic package, hidden network fetch, unsupported WIT feature, malformed output, trap, quota, and capability denial fail predictably.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- No guest language is called supported merely because a generator can emit code; each language gets its own later qualification stop and live sample evidence.
- `v0.251.0 implementation stop reached. Run pentest for this exact commit.`

## Additional databases

### v0.252.0 — MariaDB Driver Admission

Status: planned.

Prerequisites: v0.228.0, v0.78.0, v0.187.1

Goal: Admit a mature client behind a separate Aetherheim-owned MariaDB boundary.

Deliverables:

- Exact reviewed crate/features; supported server/topology scope; authentication/TLS identity boundary; capability negotiation; typed parameters/results; transaction state; cancellation; limits; unsafe/native/build-script review; CVE-response policy. Aetherheim does not implement the MariaDB wire protocol.

Verification:

- Malformed handshake, downgrade, injection, desynchronisation, timeout, and reconnect tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Only reviewed MariaDB driver configurations may reach adapter implementation.
- `v0.252.0 implementation stop reached. Run pentest for this exact commit.`

### v0.253.0 — MariaDB session adapter

Status: planned.

Prerequisites: v0.252.0

Goal: Connect through the reviewed driver using a qualified session configuration.

Deliverables:

- Implement connection budgets, identity checks, prepared parameters, transaction reset, cancellation and scoped error reporting.

Verification:

- Start MariaDB and exercise identity mismatch, denied login, cancelled requests, pool exhaustion and reuse following rollback.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A reused connection cannot inherit prior transaction state or tenant settings.
- `v0.253.0 implementation stop reached. Run pentest for this exact commit.`

### v0.254.0 — MariaDB Content Store

Status: planned.

Prerequisites: v0.253.0

Goal: Implement authoritative content/revision/relationship semantics on MariaDB.

Deliverables:

- Provider-owned content schema; revisions/relationships/publication roots; expected revisions; tenant/site constraints; content transaction/outbox coupling; JSON/index strategy and archive identity.

Verification:

- Shared content conformance plus provider deadlock, index, transaction, stale-write, relationship/tenant, publication immutability, retry, and archive-root fixtures pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- MariaDB content operations match portable revision and tenant isolation fixtures.
- `v0.254.0 implementation stop reached. Run pentest for this exact commit.`

### v0.255.0 — MariaDB Identity And Session Store

Status: planned.

Prerequisites: v0.254.0

Goal: Implement identity, credential metadata, session, group, and policy state independently from content.

Deliverables:

- Principal/account/credential metadata mappings; communication-point uniqueness; opaque session/revocation; groups/policy epochs; tenant constraints; privacy indexes; audit/outbox coupling.

Verification:

- Duplicate/cross-tenant identity, credential/session separation, revocation races, concurrent account change, collation-sensitive uniqueness, privacy queries, ambiguous commits, deadlock/retry, and redaction tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- MariaDB identity authority has separate privacy, uniqueness, concurrency, and revocation evidence.
- `v0.255.0 implementation stop reached. Run pentest for this exact commit.`

### v0.256.0 — MariaDB APSP Query Translation

Status: planned.

Prerequisites: v0.255.0

Goal: Translate the complete portable query profile without collation or SQL-mode drift.

Deliverables:

- Typed predicates/projections; text/time/value mapping; stable sort/cursors; relationships; aggregates; locale fallback; consistency intent; cost/explain budgets; normalized results/errors; required server modes.

Verification:

- APSP differential/property/history suites cover collations, SQL modes, null/missing, timezone, pagination mutation, traversal, aggregates, isolation, injection, amplification, cancellation, and errors.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Required MariaDB modes/collations are explicit qualification inputs and provider extensions cannot redefine APSP results.
- `v0.256.0 implementation stop reached. Run pentest for this exact commit.`

### v0.257.0 — MariaDB Jobs And Outbox

Status: planned.

Prerequisites: v0.256.0

Goal: Add durable asynchronous work and transactional outbox behavior on MariaDB.

Deliverables:

- Jobs/schedules/outbox; database-time and lease/fencing mapping; transactional claim/completion; retry/dead-letter; cancellation; fairness; poison handling; bounded queue operations and receipts.

Verification:

- Claim/complete crash points, deadlocks, stale leases/fences, duplicate schedule, replay, poison work, cancellation, fairness, ambiguity, and recovery tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- MariaDB background work matches the portable job/outbox contract independently from content and audit authority.
- `v0.257.0 implementation stop reached. Run pentest for this exact commit.`

### v0.258.0 — MariaDB Audit Store

Status: planned.

Prerequisites: v0.257.0

Goal: Implement append-oriented gap-detectable audit on MariaDB.

Deliverables:

- Chained records/checkpoints; per-domain sequences; safe diffs/redaction; mandatory-audit failure; verification/export; retention/hold; backup/restore hooks and receipts.

Verification:

- Delete/reorder/fork/exhaustion, concurrent append/deadlock, redaction/inference, checkpoint/export, retention/hold, backup/restore, and mandatory-audit failure tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- MariaDB audit authority has independent tamper, exhaustion, privacy, backup, and recovery evidence.
- `v0.258.0 implementation stop reached. Run pentest for this exact commit.`

### v0.259.0 — MariaDB Migration Operations

Status: planned.

Prerequisites: v0.258.0

Goal: Implement resumable schema/index/backfill evolution under MariaDB capabilities.

Deliverables:

- Migration locks/checkpoints; preconditions; expand/contract compatibility; backfill/index/online-operation strategy; validation; rollback/data-loss class; old/new overlap; backup requirement and receipts.

Verification:

- Interruption/resume, concurrent migrator, lock loss, failed backfill/index, online-operation blocking, old/new overlap, cancellation, rollback, irreversible warning, and APSP post-validation pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every MariaDB schema change is typed, resumable, validated, and explicit about provider blocking and rollback boundaries.
- `v0.259.0 implementation stop reached. Run pentest for this exact commit.`

### v0.260.0 — MariaDB Operational Qualification

Status: planned.

Prerequisites: v0.259.0, v0.187.1

Goal: Establish the exact supported MariaDB version/topology envelope.

Deliverables:

- Live version/topology/settings matrix; collation/timezone/isolation profile; pool and health policy; failover/backup/recovery; capacity/query-plan evidence; capability limitations and qualification manifest.

Verification:

- Capture MariaDB session, reconnect and replica protection. Deny a weaker replacement connection under the required profile.
- Every declared live profile passes APSP differential, account/content/job/audit, failover, backup/restore, migration, resource, and performance scenarios; unavailable profiles remain unsupported.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- MariaDB support is claimed only through a current qualification manifest and live evidence.
- `v0.260.0 implementation stop reached. Run pentest for this exact commit.`

### v0.261.0 — MongoDB Driver Admission

Status: planned.

Prerequisites: v0.228.0, v0.78.0, v0.187.1

Goal: Admit a mature client behind a bounded first-party document-provider boundary.

Deliverables:

- Exact reviewed crate/features; authentication/TLS/server identity; typed document encoding; transaction and topology scope; cursor/result limits; cancellation; unsafe/native/build-script and transitive review; CVE-response policy. Aetherheim does not implement MongoDB wire or authentication protocols.

Verification:

- Malformed frames, document bombs, injection-shaped values, stale cursors, timeout, and topology change tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The accepted MongoDB client documents its transaction and topology requirements.
- `v0.261.0 implementation stop reached. Run pentest for this exact commit.`

### v0.262.0 — MongoDB session adapter

Status: planned.

Prerequisites: v0.261.0

Goal: Implement document access through the admitted client.

Deliverables:

- Bind topology, authentication, session ownership, read and write settings, cursor budgets and cancellation.

Verification:

- Exercise a real replica set through elections, expired credentials, cursor interruption and ambiguous completion.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every failed session is discarded or reset and an uncertain result requires reconciliation.
- `v0.262.0 implementation stop reached. Run pentest for this exact commit.`

### v0.263.0 — MongoDB Content Store

Status: planned.

Prerequisites: v0.262.0

Goal: Implement authoritative content/revision/relationship semantics without pretending documents equal the logical model.

Deliverables:

- Content/revision/relationship mappings; publication roots; required transaction boundaries; tenant constraints; indexes; content outbox coupling; archive identity; explicit unsupported capabilities.

Verification:

- Shared content conformance, multi-document failure, stale writes, tenant/relationship isolation, publication immutability, transaction ambiguity, archive root, and index rebuild tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- MongoDB cannot expose a revision without its corresponding committed publication state.
- `v0.263.0 implementation stop reached. Run pentest for this exact commit.`

### v0.264.0 — MongoDB Identity And Session Store

Status: planned.

Prerequisites: v0.263.0

Goal: Implement identity, credential metadata, session, group, and policy state in isolated collections.

Deliverables:

- Principal/account/credential metadata mappings; communication-point uniqueness; opaque session/revocation; groups/policy epochs; tenant constraints; privacy indexes; transaction/outbox coupling.

Verification:

- Duplicate/cross-tenant identity, credential/session separation, revocation races, concurrent account changes, transaction ambiguity, privacy queries, index rebuild, topology changes, and redaction tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- MongoDB document convenience cannot merge content and identity authority or bypass session revocation semantics.
- `v0.264.0 implementation stop reached. Run pentest for this exact commit.`

### v0.265.0 — MongoDB APSP Query Translation

Status: planned.

Prerequisites: v0.264.0

Goal: Translate portable predicates, cursors, relationships, and aggregates without BSON/provider semantic drift.

Deliverables:

- Canonical value/BSON mapping; typed predicates/projections; stable sorts/cursors; relationship traversal; aggregates; locale fallback; consistency intent; cost/explain budgets; normalized results/errors.

Verification:

- APSP differential/property/history suites cover null/missing, numeric types, text/collation, timezone, pagination mutation, traversal, aggregates, transactions, injection-shaped values, amplification, cancellation, and errors.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Aggregation pipelines and provider-native queries remain adapter-private and cannot broaden normal client/plugin APIs.
- `v0.265.0 implementation stop reached. Run pentest for this exact commit.`

### v0.266.0 — MongoDB Jobs And Outbox

Status: planned.

Prerequisites: v0.265.0

Goal: Add durable asynchronous work and transactional outbox behavior on MongoDB.

Deliverables:

- Job claims/schedules/outbox; database-time and lease/fencing mapping; transactional claim/completion; retry/dead-letter; cancellation/fairness; change-stream acceleration policy and receipts.

Verification:

- Claim/complete crash/replay, transaction uncertainty, stale lease/fence, duplicate schedule, poison work, cancellation/fairness, change-stream duplicate/gap, and rebuild tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Change streams remain optional accelerators and cannot redefine job, audit, or migration authority.
- `v0.266.0 implementation stop reached. Run pentest for this exact commit.`

### v0.267.0 — MongoDB Audit Store

Status: planned.

Prerequisites: v0.266.0

Goal: Implement append-oriented gap-detectable audit on MongoDB.

Deliverables:

- Chained records/checkpoints; per-domain sequences; safe diffs/redaction; transaction and mandatory-audit failure policy; verification/export; retention/hold; backup/restore hooks and receipts.

Verification:

- Delete/reorder/fork/exhaustion, concurrent append/transaction ambiguity, redaction/inference, checkpoint/export, retention/hold, backup/restore, topology change, and mandatory-audit failure pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- MongoDB audit authority has independent tamper, ambiguity, privacy, backup, and recovery evidence.
- `v0.267.0 implementation stop reached. Run pentest for this exact commit.`

### v0.268.0 — MongoDB Migration Operations

Status: planned.

Prerequisites: v0.267.0

Goal: Implement resumable collection/index/backfill evolution without treating schemaless storage as migration-free.

Deliverables:

- Migration ownership/checkpoints; document version/preconditions; expand/contract transforms; backfill/index operations; validation; rollback/data-loss class; mixed-version readers/writers; backup requirement and receipts.

Verification:

- Interruption/resume, concurrent migrator, lease loss, failed transform/index, mixed document/application versions, change-stream gaps, cancellation, rollback, irreversible warning, and APSP post-validation pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every MongoDB logical schema change is typed, resumable, validated, and explicit about mixed-version and rollback boundaries.
- `v0.268.0 implementation stop reached. Run pentest for this exact commit.`

### v0.269.0 — MongoDB Operational Qualification

Status: planned.

Prerequisites: v0.268.0, v0.187.1

Goal: Establish the exact supported MongoDB version/topology envelope.

Deliverables:

- Replica/topology/version/settings matrix; read/write concern and transaction profile; pool/health/failover; backup/recovery; capacity/query-plan evidence; limitation and qualification manifest.

Verification:

- Verify each discovered MongoDB member and pooled connection under the declared policy, including after election.
- Live topology changes, elections, partitions, stale reads, write concern failure, backup/restore, migration, APSP differential, capacity, and full journey suites pass for every claimed cell.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- MongoDB support is claimed only for tested read/write concerns and topology profiles.
- `v0.269.0 implementation stop reached. Run pentest for this exact commit.`

### v0.270.0 — SurrealDB Driver And Connection Admission

Status: planned.

Prerequisites: v0.228.0, v0.78.0, v0.187.1

Goal: Establish a bounded SurrealDB provider boundary without coupling domain contracts to provider-specific record or graph semantics.

Deliverables:

- Supported deployment/version scope, reviewed client and transport decision, authentication and TLS assumptions, namespace/database selection, bounded request and response handling, cancellation, timeout, and server identity policy.

Verification:

- Wrong-server, authentication failure, namespace/database isolation, malformed or oversized response, timeout, cancellation, reconnect, and version-compatibility tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The SurrealDB client decision names each supported transport and deployment constraint.
- `v0.270.0 implementation stop reached. Run pentest for this exact commit.`

### v0.271.0 — SurrealDB Content Store

Status: planned.

Prerequisites: v0.270.0

Goal: Implement authoritative content/revision/relationship semantics while keeping record and relation behavior behind the adapter.

Deliverables:

- Provider-owned content schema; revisions/relations/publication roots; content outbox coupling; indexes; transaction boundaries; tenant/namespace mapping; archive identity; explicit unsupported transformations.

Verification:

- Shared content conformance, tenant/namespace/relation isolation, transaction failure/ambiguity, stale write, publication immutability, reconnect, archive root, and index rebuild tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- SurrealDB mappings preserve tenant boundaries and reject unavailable transaction guarantees.
- `v0.271.0 implementation stop reached. Run pentest for this exact commit.`

### v0.272.0 — SurrealDB Identity And Session Store

Status: planned.

Prerequisites: v0.271.0

Goal: Implement identity, credential metadata, session, group, and policy state without relying on record-link authority.

Deliverables:

- Principal/account/credential metadata mappings; uniqueness; opaque session/revocation; groups/policy epochs; tenant/namespace constraints; privacy indexes; transaction/outbox coupling; explicit unsupported behavior.

Verification:

- Duplicate/cross-tenant/namespace identity, credential/session separation, revocation races, record-link substitution, concurrent account change, transaction ambiguity, reconnect, privacy query, and redaction tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- SurrealDB record IDs/links never become identity or authorization authority and session revocation matches the portable contract.
- `v0.272.0 implementation stop reached. Run pentest for this exact commit.`

### v0.273.0 — SurrealDB APSP Query Translation

Status: planned.

Prerequisites: v0.272.0

Goal: Translate portable query semantics without exposing SurrealQL or provider graph behavior.

Deliverables:

- Canonical value mapping; typed predicates/projections; stable sort/cursors; bounded relationships; aggregates; locale fallback; consistency intent; cost/explain budgets; normalized results/errors; qualified extension separation.

Verification:

- APSP differential/property/history suites cover record/value types, null/missing, text, timezone, pagination mutation, relation traversal, aggregates, transaction behavior, injection-shaped values, amplification, cancellation, and errors.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- SurrealQL and native graph/live-query operations remain adapter-private qualified extensions, never normal client/plugin APIs.
- `v0.273.0 implementation stop reached. Run pentest for this exact commit.`

### v0.274.0 — SurrealDB Jobs And Outbox

Status: planned.

Prerequisites: v0.273.0

Goal: Prove portable durable work without relying on unqualified live-query behavior.

Deliverables:

- Job/schedule/outbox mapping; database-time and lease/fencing semantics; transactional claim/completion; retry/dead-letter; cancellation/fairness; live-query acceleration policy and receipts.

Verification:

- Claim/complete crash/replay, stale lease/fence, duplicate schedule, poison work, cancellation/fairness, live-query duplicate/gap, transaction ambiguity, reconnect, and rebuild tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Provider-native live-query features remain optional accelerators and never silently replace portable job/outbox authority.
- `v0.274.0 implementation stop reached. Run pentest for this exact commit.`

### v0.275.0 — SurrealDB Audit Store

Status: planned.

Prerequisites: v0.274.0

Goal: Implement append-oriented gap-detectable audit without relying on graph identity.

Deliverables:

- Chained records/checkpoints; per-domain sequences; safe diffs/redaction; transaction/mandatory-audit policy; verification/export; retention/hold; backup hooks and receipts.

Verification:

- Delete/reorder/fork/exhaustion, record-link substitution, concurrent append/transaction ambiguity, redaction/inference, checkpoint/export, retention/hold, backup/restore, reconnect, and mandatory-audit failure pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- SurrealDB audit authority has independent tamper, ambiguity, privacy, backup, and recovery evidence.
- `v0.275.0 implementation stop reached. Run pentest for this exact commit.`

### v0.276.0 — SurrealDB Migration Operations

Status: planned.

Prerequisites: v0.275.0

Goal: Implement resumable record/relation/index evolution under explicit SurrealDB capabilities.

Deliverables:

- Migration ownership/checkpoints; record/schema versions; expand/contract transforms; relation/index/backfill operations; validation; rollback/data-loss class; mixed-version behavior; backup/export requirement and receipts.

Verification:

- Interruption/resume, concurrent migrator, lease loss, failed transform/relation/index, mixed record/application versions, live-query gaps, cancellation, rollback, irreversible warning, reconnect, and APSP post-validation pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every SurrealDB logical schema change is typed, resumable, validated, and explicit about experimental/rollback limitations.
- `v0.276.0 implementation stop reached. Run pentest for this exact commit.`

### v0.277.0 — SurrealDB Experimental Qualification

Status: planned.

Prerequisites: v0.276.0, v0.187.1

Goal: Establish an exact experimental support envelope before any stable SurrealDB claim.

Deliverables:

- Version/deployment/settings matrix; namespace/database/transaction profile; capability limitations; backup/recovery; APSP results; performance evidence; experimental qualification manifest and promotion criteria.

Verification:

- Verify the actual SurrealDB transport on first connection, reconnect and endpoint changes. Record local-only cases separately.
- Every declared live profile passes differential, account/content/job/audit, migration, backup/restore, topology, resource, and failure suites; instability or semantic drift removes the cell rather than weakening APSP.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- SurrealDB remains explicitly experimental until the later live provider qualification for that specific topology and all published promotion criteria pass.
- `v0.277.0 implementation stop reached. Run pentest for this exact commit.`

### v0.278.0 — Live Database Provider Matrix

Status: planned.

Prerequisites: v0.216.0, v0.260.0, v0.269.0, v0.277.0, v0.203.0, v0.113.0

Goal: Prove database support against launched services rather than protocol models alone.

Deliverables:

- Reproducible live fixtures for every declared SQLite, PostgreSQL, MariaDB, MongoDB, and SurrealDB version/topology; clean provisioning, health, test isolation, redacted logs, APSP traces, evidence manifest, and one command integrated into `scripts/acceptance.sh all`.

Verification:

- The same black-box storage journey runs against every provider: initialize, migrate, content/identity/session records, relationships, jobs/outbox/audit, concurrent access, restart, failure/recovery, export/import, and cross-provider round trip covering each supported source and destination, including SQLite → PostgreSQL → MariaDB → MongoDB → SurrealDB when qualified; adapter-specific failure cases also run live.
- Deliberately remove each service/runtime and prove the release gate fails rather than skips or substitutes a mock.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- No database or topology appears in the supported matrix without current live acceptance evidence.
- `v0.278.0 implementation stop reached. Run pentest for this exact commit.`

### v0.278.1 — Database transport evidence reconciliation

Status: planned.

Prerequisites: v0.278.0, v0.187.1

Goal: Keep the advertised database matrix honest.

Deliverables:

- Collect provider-specific live results for PostgreSQL, MariaDB, MongoDB and SurrealDB including pools, reconnect, replicas and migration paths. Mark embedded SQLite transport as not applicable with local storage evidence.

Verification:

- Compare per-driver handshake observations and scope against each advertised topology. Remove one required result and verify the corresponding claim fails.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every remote database link has its own verified floor or is explicitly unavailable for that profile. No adapter work is deferred to this stop.
- `v0.278.1 implementation stop reached. Run pentest for this exact commit.`

### v0.279.0 — Fenced Live Provider Migration

Status: planned.

Prerequisites: v0.278.0

Goal: Move a live installation without an unbounded dual-write window or silent divergence.

Deliverables:

- Source-root capture; bulk copy; bounded delta log/replay; write quiescence fence; destination root verification; cutover; derived cache/search rebuild; rollback horizon; operator receipt.

Verification:

- Inject crash, retry, concurrent writes, stale workers, source/destination loss, corrupt deltas, root mismatch, and rollback at every phase across each qualified source/destination pair.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Migration either preserves the declared canonical root and cuts over once, or remains/returns to the source with a complete discrepancy report.
- `v0.279.0 implementation stop reached. Run pentest for this exact commit.`

## Optional cache and secrets

### v0.280.0 — Remote Cache Offload Contract

Status: planned.

Prerequisites: v0.228.0, v0.60.0

Goal: Define optional shared cache offload without turning cache state into authority.

Deliverables:

- Cache-class capability model, canonical tenant/site/environment/locale/viewer/policy/release keys, bounded values and TTLs, invalidation, stampede control, stale rules, provider health, and explicit bypass versus fail-closed policy.

Verification:

- Reference-model tests cover key collisions, omitted security dimensions, poisoning, eviction, stale values, invalidation races, provider loss, cancellation, overload, and reconstruction from authoritative state.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Evicting every entry leaves canonical application state intact.
- `v0.280.0 implementation stop reached. Run pentest for this exact commit.`

### v0.281.0 — Valkey Client Admission

Status: planned.

Prerequisites: v0.280.0

Goal: Admit a mature Valkey-compatible client and transport boundary.

Deliverables:

- Exact reviewed crate/features and protocol scope; TLS/authentication/server identity; unsafe/native/build-script and transitive review; command allowlist; response framing budgets; cancellation/timeouts; pooling/pipelining limits; platform and CVE-response plan.

Verification:

- Admission, protocol-fixture, malformed/oversized response, wrong server, downgrade, credential redaction, disconnect, cancellation, feature drift, and unsupported platform/version tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Unreviewed Valkey commands and insecure connection profiles are unavailable.
- `v0.281.0 implementation stop reached. Run pentest for this exact commit.`

### v0.282.0 — Valkey Cache Adapter Semantics

Status: planned.

Prerequisites: v0.281.0

Goal: Implement the non-authoritative cache contract through the admitted client.

Deliverables:

- Canonical namespaced keys; bounded values/TTLs; get/put/invalidate; cache-class bypass/fail-closed behavior; stampede control; pooling/pipelining use; health, metrics, redaction, and operational configuration.

Verification:

- Reference conformance covers key collision/dimension omission, poisoning, malformed values, stale epochs, eviction, invalidation races, stampede, cancellation, overload, outage, and reconstruction from authority.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Removing every Valkey value affects only documented performance/availability behavior and cannot create authority.
- `v0.282.0 implementation stop reached. Run pentest for this exact commit.`

### v0.283.0 — Valkey Live Qualification

Status: planned.

Prerequisites: v0.282.0, v0.187.1

Goal: Qualify exact Valkey versions and topologies under real failure.

Deliverables:

- Version/topology/ACL/TLS/eviction/persistence profile; clean fixtures; failover/partition controller; latency/memory budgets; support manifest; one acceptance entry point.

Verification:

- Verify Valkey endpoint and failover protection. Bypass only reconstructible cache classes and never reconnect with weaker security.
- Live disconnect, partition, failover, eviction, poison, latency spike, memory pressure, restart, credential rotation, cross-tenant load, and authoritative reconstruction tests pass for every claimed cell.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- No Valkey version or topology is supported without current live qualification evidence.
- `v0.283.0 implementation stop reached. Run pentest for this exact commit.`

### v0.284.0 — Authoritative Session Cache Integration

Status: planned.

Prerequisites: v0.283.0, v0.126.0

Goal: Permit Valkey session acceleration without allowing cache state to become authentication authority.

Deliverables:

- Database-authoritative session record; hashed cache material; tenant/session/security/credential/recovery epochs; bounded TTL; rotation/invalidation; critical-action recheck; cache outage and database outage policy.

Verification:

- Poisoned/malformed/stale entries, epoch omission, fixation, revocation races, Valkey loss, database loss, server restart, eviction, replay, and cross-tenant cache-key tests prove administration fails closed when authority is unavailable.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Deleting all Valkey state affects performance only; it cannot create, extend, revive, or authorize a session.
- `v0.284.0 implementation stop reached. Run pentest for this exact commit.`

### v0.285.0 — Render And Page Cache

Status: planned.

Prerequisites: v0.280.0, v0.141.0

Goal: Cache rendered artifacts with complete security partitioning and reconstructible state.

Deliverables:

- Canonical tenant/site/environment/host/route/locale/viewer/policy/release/theme keys; dependency tags; ETag/conditional responses; bounded local storage and separately qualified Valkey acceleration; invalidation; stampede control; stale-public-only policy; cache diagnostics.

Verification:

- Tenant/locale/viewer/host/policy/release/theme mixing, collision, poisoning, stale private content, invalidation race, stampede, eviction, Valkey loss, renderer failure, and authoritative rebuild tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Cache loss changes performance only, and stale delivery is limited to explicitly public immutable release artifacts.
- `v0.285.0 implementation stop reached. Run pentest for this exact commit.`

### v0.286.0 — OpenBao Dependency Conflict Decision

Status: planned.

Prerequisites: v0.6.0, v0.12.0

Goal: Resolve the OpenBao/secret-memory dependency boundary without weakening the absolute zeroize ban or inventing security infrastructure.

Deliverables:

- Current `openbao` dependency/feature audit; in-process zeroize-free admission criteria; reviewed zeroize-free sidecar alternative with authenticated bounded protocol; threat/cost/operability comparison; explicit user decision ADR; re-evaluation trigger.

Verification:

- Lockfile/feature fixtures prove an in-process path cannot hide `zeroize`; sidecar fixtures cover identity, protocol confusion, secret/log leakage, crash, outage, cancellation, rotation, and clean process boundaries.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- If neither a zeroize-free `openbao` graph nor an approved zeroize-free sidecar is safe and practical, OpenBao remains unsupported; no custom TLS or OpenBao protocol stack is substituted.
- `v0.286.0 implementation stop reached. Run pentest for this exact commit.`

## Conditional OpenBao integration

### v0.287.0 — OpenBao Client Admission

Status: blocked pending a reviewed zeroize-free OpenBao graph.

Prerequisites: v0.286.0

Goal: Establish an optional least-authority OpenBao secret-provider boundary using the project-owned `openbao` crate.

Deliverables:

- Exact zeroize-free crate/feature graph, exact supported server profiles, typed secret references, TLS/server identity, narrow authentication, response limits, renewal/revocation, redaction, `sanitization` ownership, and fail-closed provider policy.

Verification:

- Admission rejects any direct or transitive `zeroize`; wrong-server, downgrade, expired/replayed token, denied path, malformed/oversized secret, cancellation, renewal, outage, redaction, and compatibility tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The selected `openbao` release and feature graph contain no `zeroize`; otherwise this milestone remains blocked and no OpenBao support is claimed.
- `v0.287.0 implementation stop reached. Run pentest for this exact commit.`

### v0.288.0 — OpenBao Startup Secret Bootstrap

Status: blocked pending a reviewed zeroize-free OpenBao graph.

Prerequisites: v0.287.0, v0.17.0, v0.12.0

Goal: Optionally move explicitly selected startup environment secrets into OpenBao before the Aetherheim server starts.

Deliverables:

- Separate bootstrap executable, explicit variable-to-KV-path map, bounded `sanitization` ingestion, no prefix-wide environment scan, idempotent conflict policy, partial-write journal, redacted report, narrow/expiring bootstrap authority, `env_clear` child launch, and secret-reference handoff.

Verification:

- Unknown-variable, path injection, duplicate target, existing-value, partial write, network loss, wrong server, auth expiry, log/error/panic redaction, child-environment, process-memory lifecycle, retry, and rollback fixtures pass without unsafe post-thread environment mutation.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A failed partial import stops startup and the successful child receives only approved references.
- `v0.288.0 implementation stop reached. Run pentest for this exact commit.`

### v0.289.0 — OpenBao Live Qualification

Status: blocked pending a reviewed zeroize-free OpenBao graph.

Prerequisites: v0.288.0, v0.187.1

Goal: Qualify the admitted OpenBao path against exact real server profiles.

Deliverables:

- Version/topology/TLS/auth-method/KV/lease profile; bootstrap and normal-operation identities; rotation/renew/revoke fixtures; outage/skew controller; redacted evidence and support manifest.

Verification:

- If admitted, verify OpenBao bootstrap and renewal transport before sending any credential. Test a changed or unqualified endpoint.
- Live wrong identity, auth denial/expiry, KV version conflict, lease renewal/revocation, rotation, clock skew, seal/outage/restart, partial bootstrap, clean-child environment, and secret/redaction scenarios pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- No OpenBao version, authentication method, or topology is supported from protocol mocks alone.
- `v0.289.0 implementation stop reached. Run pentest for this exact commit.`

## Shared storage and failover

### v0.290.0 — S3-Compatible Client Admission

Status: planned.

Prerequisites: v0.228.0, v0.85.0

Goal: Admit a mature S3-compatible client and define the exact interoperable protocol subset.

Deliverables:

- Exact reviewed crate/features; endpoint/TLS/auth/signing identity; supported S3-compatible operations/services; unsafe/native/build-script and transitive review; request/response/stream budgets; cancellation; retry classification; platform and CVE-response plan.

Verification:

- Admission and protocol fixtures cover wrong endpoint/identity, downgrade, signing confusion, malformed/oversized response, retry ambiguity, cancellation, feature drift, and unsupported operation/service behavior.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- No object operation is used until its semantics and retry class are explicit in the admitted subset.
- `v0.290.0 implementation stop reached. Run pentest for this exact commit.`

### v0.291.0 — Shared S3-Compatible Blob Adapter

Status: planned.

Prerequisites: v0.290.0

Goal: Implement the shared immutable blob authority required by clustered operation.

Deliverables:

- Immutable tenant-scoped keys; conditional creation; bounded streaming; multipart upload/abort journal; digest verification; metadata/classification; quotas; lifecycle/retention/hold; reference integration; health and observability.

Verification:

- Model/fixture tests cover cross-tenant keys, concurrent create, partial/multipart crash, cleanup replay, stale listing, corruption, deletion/hold conflict, throttling, cancellation, and authoritative reference races.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Blob correctness never depends on list consistency, mutable object replacement, or an unqualified provider extension.
- `v0.291.0 implementation stop reached. Run pentest for this exact commit.`

### v0.292.0 — S3-Compatible Live Qualification

Status: planned.

Prerequisites: v0.291.0, v0.187.1

Goal: Qualify exact shared-object providers and topologies under real failure.

Deliverables:

- Provider/version/topology/settings matrix; TLS/auth profile; multipart/lifecycle/retention behavior; clean fixtures; outage/corruption controller; performance evidence; support manifest and acceptance entry point.

Verification:

- Verify each object storage upload and recovery destination, signed request scope, redirects and failover against the required transport policy.
- Live substitution, concurrent create, multipart crash/cleanup, stale listing, read-after-write, corruption, retention/hold, throttling, outage, restart, credential rotation, backup, restore, and cross-node access pass for every claimed cell.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Clustered profiles use only a currently qualified shared object store; NFS/shared-filesystem behavior is not implied.
- `v0.292.0 implementation stop reached. Run pentest for this exact commit.`

### v0.293.0 — Cluster Identity And Readiness

Status: planned.

Prerequisites: v0.292.0, v0.216.0

Goal: Let multiple Aetherheim nodes identify compatible peers and expose truthful routing readiness.

Deliverables:

- Stable installation identity, ephemeral boot identity, authenticated peer identity, bounded membership view, protocol/schema compatibility window, liveness/readiness separation, dependency readiness, heartbeat budgets, and readiness withdrawal before drain.

Verification:

- Forged/duplicate/stale node, replay, incompatible version, clock movement, delayed heartbeat, dependency loss, partial startup, process pause, shutdown, and rolling-membership tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A node with stale identity or missing authority withdraws readiness before accepting mutations.
- `v0.293.0 implementation stop reached. Run pentest for this exact commit.`

### v0.293.1 — Cluster and service identity rollover

Status: planned.

Prerequisites: v0.293.0, v0.278.1, v0.121.1

Goal: Keep the protection floor during membership and key changes.

Deliverables:

- Bind peer identity, ready state, negotiated protection and trust epoch. Require separate evidence for shared storage and enabled service connections.

Verification:

- Rotate node credentials under load, join a stale node, fail over a database, reconnect shared storage and restart after a trust policy change.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A node with outdated trust cannot serve, receive secrets or resume privileged jobs until it requalifies.
- `v0.293.1 implementation stop reached. Run pentest for this exact commit.`

### v0.294.0 — Fenced Cluster Work And Failure Recovery

Status: planned.

Prerequisites: v0.293.0, v0.293.1

Goal: Share durable jobs, singleton duties, sessions, and invalidations safely across active application nodes.

Deliverables:

- Shared authoritative state, database-time leases, monotonic fencing tokens, deterministic schedule slots, transactional claim/completion/outbox, idempotency keys, reclaim policy, session/revocation consistency, cache invalidation, migration ownership, and split-network fail-closed rules.

Verification:

- Kill/pause/partition every lease phase; duplicate, reorder, and delay messages; skew clocks; isolate cache/database/OpenBao; and prove stale workers are fenced, work is safely reclaimed, effects are idempotent, and authority never falls back to local memory.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Documentation states at-least-once/idempotent effects honestly and makes no exactly-once or home-grown consensus claim.
- `v0.294.0 implementation stop reached. Run pentest for this exact commit.`

### v0.295.0 — Active-Active Load And Failover Qualification

Status: planned.

Prerequisites: v0.294.0, v0.225.0

Goal: Prove a supported multi-node deployment shares load and continues within declared limits when a node fails.

Deliverables:

- Reference two/three-node topologies, load-balancer discovery guidance, shared database and S3-compatible blob requirements, capacity and coordination model, rolling upgrade/drain, cache/OpenBao degradation policy, disaster boundaries, metrics, alerts, and operator exercises.

Verification:

- Sustained balanced load, abrupt node loss, rolling restart, zone partition, stale proxy membership, thundering herd, provider slowdown, cache loss, secret-provider loss, recovery, and 24/72-hour soak tests meet declared availability and data-integrity objectives.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Single-node operation remains supported and every multi-node availability claim names the required database, shared blob, cache, secret-provider, and load-balancer assumptions.
- `v0.295.0 implementation stop reached. Run pentest for this exact commit.`

### v0.296.0 — PostgreSQL Cluster Reference Qualification

Status: planned.

Prerequisites: v0.295.0

Goal: Establish the first complete supported active-active application topology on the production-reference database.

Deliverables:

- Exact PostgreSQL version/topology/isolation/durability profile; shared S3-compatible blob profile; two/three Aetherheim nodes; generic or Fluxheim load balancer; optional Valkey/OpenBao matrix; backup/PITR, rolling upgrade, capacity, SLO, and operator runbooks.

Verification:

- Live balanced load, node kill/pause, database failover/partition, stale lease, blob outage/corruption, proxy stale membership, cache/secret loss, rolling version change, backup/restore, and 24/72-hour soak meet the declared profile.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- “Clustered” initially means the exact qualified PostgreSQL/shared-blob topology; no broader database claim is inferred.
- `v0.296.0 implementation stop reached. Run pentest for this exact commit.`

### v0.297.0 — Clustered site acceptance

Status: planned.

Prerequisites: v0.296.0, v0.203.0, v0.226.0, v0.179.0

Goal: Prove the full editorial and account journey survives node loss.

Deliverables:

- Run two or more nodes against qualified PostgreSQL and shared blobs with a load balancer. Add independent optional cache, secret and Fluxheim configurations only after admission.

Verification:

- Fail a node during login, session revocation, image upload, publication and outbox delivery. Drain, upgrade and rejoin it.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- No stale worker, duplicate effect, reactivated session or partial release survives recovery.
- `v0.297.0 implementation stop reached. Run pentest for this exact commit.`

## Additional cluster profiles

### v0.298.0 — MariaDB Cluster Qualification

Status: planned.

Prerequisites: v0.297.0, v0.260.0

Goal: Qualify MariaDB clusters separately from single-node deployments.

Deliverables:

- MariaDB exact topology and settings; coordination/fencing mapping; transaction/outbox/session/job semantics; shared-blob profile; failover and backup behavior; limitations; capacity/SLO evidence; experimental-to-qualified transition record.

Verification:

- Run the complete PostgreSQL reference failure/history/soak matrix against each proposed MariaDB profile; deliberately unsupported semantics or topology combinations remain rejected and documented rather than emulated unsafely.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Only independently passing MariaDB topologies receive a cluster support claim.
- `v0.298.0 implementation stop reached. Run pentest for this exact commit.`

### v0.299.0 — MongoDB cluster qualification

Status: planned.

Prerequisites: v0.297.0, v0.269.0

Goal: Determine which replica profiles support active-active application nodes.

Deliverables:

- Bind transaction, read concern, durability, shared storage, fencing, time and outbox evidence to exact deployments.

Verification:

- Repeat the PostgreSQL cluster journeys with elections, clock changes, stale readers and interrupted transactions.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Only independently passing MongoDB configurations enter the cluster matrix.
- `v0.299.0 implementation stop reached. Run pentest for this exact commit.`

### v0.300.0 — SurrealDB cluster qualification

Status: planned.

Prerequisites: v0.297.0, v0.277.0

Goal: Evaluate SurrealDB cluster support separately from single-node support.

Deliverables:

- Record exact namespace, server and storage configuration, transaction guarantees, recovery limits and promotion decision.

Verification:

- Run the shared failover matrix with concurrent leases, partitions, node restarts and stale credentials.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Any ambiguous fencing or durability result keeps that cluster configuration experimental.
- `v0.300.0 implementation stop reached. Run pentest for this exact commit.`

## Multilingual sites and publishing

### v0.301.0 — Translated Revisions and Provenance

Status: planned.

Prerequisites: v0.228.0, v0.97.0

Goal: Tie translations to exact sources and methods.

Deliverables:

- Source revision, translator/reviewer, human/AI/import state, glossary/memory references, locale media/slug, policy, and stale-source edges.

Verification:

- Source changes mark dependents stale; AI cannot claim human-only; approval is revision-specific.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- An edited source visibly invalidates stale translations without discarding history.
- `v0.301.0 implementation stop reached. Run pentest for this exact commit.`

### v0.302.0 — Locale Routes and Domains

Status: planned.

Prerequisites: v0.301.0

Goal: Publish correct language domains, paths, metadata, and caches.

Deliverables:

- Verified host mapping, locale slugs, canonical/hreflang, redirects, navigation, sitemap/feed, search, and cache dimensions.

Verification:

- Host spoofing, redirect loop, mixed-locale cache, wrong canonical, and sitemap leakage tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Localised routes and canonical links agree with the selected publication.
- `v0.302.0 implementation stop reached. Run pentest for this exact commit.`

### v0.303.0 — Multisite and Agency Networks

Status: planned.

Prerequisites: v0.302.0

Goal: Support many sites without weakening isolation.

Deliverables:

- Network/site templates, delegated admins, optional shared users/themes/assets, domain lifecycle, quotas, per-site export/delete, and policy inheritance.

Verification:

- Tenant/site isolation, shared-resource revocation, delegated scope, domain takeover, and per-site archive tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Removing shared access immediately denies reads from unrelated sites.
- `v0.303.0 implementation stop reached. Run pentest for this exact commit.`

### v0.304.0 — Public form editor

Status: planned.

Prerequisites: v0.149.0, v0.303.0

Goal: Let site owners design accessible forms using the existing schema tools.

Deliverables:

- Create typed field sets, branching, consent version selection, accessible validation and a private preview with synthetic data.

Verification:

- Exercise keyboard entry, cyclic branches, missing labels and stale consent notices. Verify preview stores no submissions.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every exported form definition is bounded and passes schema validation before public activation.
- `v0.304.0 implementation stop reached. Run pentest for this exact commit.`

### v0.305.0 — Forms and Consent

Status: planned.

Prerequisites: v0.304.0, v0.170.0, v0.92.0

Goal: Provide typed public forms with safe data handling.

Deliverables:

- Public submission validation, branching, quarantine uploads, anti-abuse hooks, consent notice/version, encrypted-field provider boundary, workflow, retention, and export.

Verification:

- Injection, spam budget, sensitive log/cache/search exclusion, consent withdrawal, file bypass, and deletion tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Withdrawing consent stops affected processing and preserves only required evidence.
- `v0.305.0 implementation stop reached. Run pentest for this exact commit.`

### v0.306.0 — Segments And Audience Snapshots

Status: planned.

Prerequisites: v0.188.0, v0.305.0

Goal: Build explainable bounded segments without allowing query or cache state to override consent.

Deliverables:

- Typed segment rules; query-cost budgets; tenant/purpose/channel/consent filters; dynamic preview; immutable audience snapshot root; exclusion/suppression linkage; staleness and rebuild; explanation and export controls.

Verification:

- Query amplification, consent/purpose race, cross-tenant/field leakage, stale segment/cache, exclusion bypass, concurrent contact change, snapshot replay, deletion, and rebuild-equivalence tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A segment match is never sufficient delivery authority; each snapshot remains bound to current consent and suppression checks.
- `v0.306.0 implementation stop reached. Run pentest for this exact commit.`

### v0.307.0 — Newsletters and Campaigns

Status: planned.

Prerequisites: v0.306.0, v0.191.0

Goal: Add consent-authoritative bulk publishing.

Deliverables:

- Audience snapshot root, schedule/timezone, campaign approval, unsubscribe, complaint, web archive, tracking policy, and delivery receipts.

Verification:

- Consent/suppression races, retry duplication, DST scheduling, audience drift, and privacy-default tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Unsubscribed recipients are suppressed even after audience snapshot creation.
- `v0.307.0 implementation stop reached. Run pentest for this exact commit.`

### v0.308.0 — Memberships And Entitlements

Status: planned.

Prerequisites: v0.307.0, v0.168.0

Goal: Provide membership tiers and protected-content entitlements.

Deliverables:

- Tiers; invitations; profile/privacy policy; content entitlements; grant/source/expiry; grace/downgrade/cancel; payment/refund event contracts with paid activation deferred to commerce; cache/API/render/search enforcement; export/deletion.

Verification:

- Cache/API/render/search entitlement isolation, invite replay, downgrade/expiry/refund, grace abuse, cross-tenant access, pseudonym privacy, concurrent lifecycle, export, and deletion tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Revoked membership prevents protected reads through every active delivery path.
- `v0.308.0 implementation stop reached. Run pentest for this exact commit.`

### v0.309.0 — Comments And Moderation

Status: planned.

Prerequisites: v0.308.0

Goal: Add threaded community discussion through an independently moderated lifecycle.

Deliverables:

- Comment/revision/thread model; identity/pseudonym policy; edit window; moderation states/queues; spam provider boundary; reports, sanctions, appeals, notifications; retention/erasure and audit.

Verification:

- Stored XSS/URL abuse, cross-content/tenant posting, thread depth/amplification, edit/moderation replay, sanction bypass, moderator conflict, spam outage, notification leakage, pseudonym erasure, and audit tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Comment authority and moderation state remain separate from membership entitlements and canonical editorial content.
- `v0.309.0 implementation stop reached. Run pentest for this exact commit.`

### v0.310.0 — Durable Automation

Status: planned.

Prerequisites: v0.309.0

Goal: Add bounded event-driven workflows without granting ambient extension authority.

Deliverables:

- Typed trigger/condition/action graph; actor/effective actor and capabilities; deterministic execution; loop/work/depth budgets; durable checkpoints; idempotency; dry run; approval; pause/cancel/retry/dead-letter; audit and explanation.

Verification:

- Loop/amplification, replay, duplicate/out-of-order events, stale permission, partial effect, crash/resume, approval/revocation, cancellation, poison action, tenant scope, and explanation tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Interrupted automation resumes at a verified checkpoint within its execution budget.
- `v0.310.0 implementation stop reached. Run pentest for this exact commit.`

### v0.311.0 — Bookings And Capacity

Status: planned.

Prerequisites: v0.310.0, v0.109.0

Goal: Add time-zone-aware reservations with atomic capacity protection.

Deliverables:

- Services/resources/locations; availability and blackout rules; capacity/party size; hold/confirm/cancel/no-show states; waitlist; recurrence; timezone/DST policy; reminders; payment/deposit proposal; privacy/retention.

Verification:

- Concurrent overbooking, duplicate/replayed request, hold expiry, DST/gap/fold, recurrence changes, resource conflict, waitlist race, cancel/payment proposal race using a deterministic model until commerce qualification, reminder duplication, provider outage, and privacy tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Capacity changes are atomic authoritative operations and automation/reminders cannot create bookings directly.
- `v0.311.0 implementation stop reached. Run pentest for this exact commit.`

### v0.312.0 — Privacy-Preserving First-Party Analytics

Status: planned.

Prerequisites: v0.305.0, v0.90.0

Goal: Measure published experiences without making tracking or raw event retention the default.

Deliverables:

- Versioned bounded event schema; tenant/site/release/route context; consent and do-not-track policy; pseudonymous/session-free default; classification; cardinality and sampling budgets; retention/aggregation; bot/internal exclusion; delete propagation; export and non-claim.

Verification:

- Cross-tenant identity, fingerprinting fields, consent withdrawal, event replay/spoof, cardinality/amplification, cache/proxy context, deletion, raw-event expiry, aggregation correctness, and no-tracking-default tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Personal and Standard profiles collect no unnecessary cross-site identity, and analytics never becomes content, consent, billing, or authorization authority.
- `v0.312.0 implementation stop reached. Run pentest for this exact commit.`

## AI contracts and evaluation design

### v0.313.0 — Optional AI Provider And Data-Egress Boundary

Status: planned.

Prerequisites: v0.312.0, v0.90.0

Goal: Admit optional AI providers without ambient data access, hidden training consent, or publication authority.

Deliverables:

- Disabled-by-default provider contract; named operations/models/versions; tenant/site/user enablement; source and field authorization; data-classification/region/retention/training policy; prompt/output/token/time budgets; secret handles; redaction; provenance; cancellation and outage behavior.

Verification:

- Unauthorized source/field retrieval, cross-tenant prompt context, prompt injection, secret/personal data egress, provider retention/training mismatch, model substitution, oversized output/cost, cancellation, outage, log leakage, and disabled-profile tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- No AI provider receives data or network authority outside one explicit classified operation, and absence leaves all normal CMS behavior usable.
- `v0.313.0 implementation stop reached. Run pentest for this exact commit.`

### v0.314.0 — AI-Assisted Authoring Proposals

Status: planned.

Prerequisites: v0.313.0

Goal: Offer draft, translation, metadata, and accessibility suggestions as reviewable non-authoritative proposals.

Deliverables:

- Proposal types for text, summary, metadata, alt text, taxonomy, and translation; exact source/revision/model/prompt-policy roots; human review/edit/reject; stale-source invalidation; attribution and explanation; normal validation/policy/workflow handoff.

Verification:

- False/unsafe output, prompt injection, source update, attribution confusion, human-only policy, locale/rights mismatch, repeated proposal, rejection retention, workflow bypass, direct publication attempt, and rollback tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- AI output cannot become canonical or public without the same human/policy/schema/workflow checks as manually authored content.
- `v0.314.0 implementation stop reached. Run pentest for this exact commit.`

### v0.315.0 — AI evaluation protocol

Status: planned.

Prerequisites: v0.314.0

Goal: Define reproducible qualification before connecting any model. The first three AI milestones establish contracts only.

Deliverables:

- Provider/model/version/region/retention matrix; sandbox accounts; egress recorder; cost/token budgets; prompt-injection and leakage corpus; provenance fixtures; outage/model-change runbook; acceptance profile.

Verification:

- Prove fixtures distinguish changed models, failed or missing live evidence, region and retention mismatches, lost consent, leakage, unsupported languages and unapproved actions. Require live runs at implementation and again at v0.424.0 and v0.425.0.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- No AI provider/model is supported from mocks alone, and every reference profile remains valid with AI entirely disabled.
- `v0.315.0 implementation stop reached. Run pentest for this exact commit.`

## Commerce

### v0.316.0 — Product Catalogue

Status: planned.

Prerequisites: v0.312.0, v0.47.0

Goal: Create content-backed products, variants, and channel publication independently from pricing.

Deliverables:

- Products; variants/options; SKU and external-reference uniqueness; bundles/kits intent; channel/site/locale visibility; media/content relationships; catalogue revisions/publication; import/export and archive behavior.

Verification:

- SKU/reference uniqueness, invalid variant combinations, bundle cycles, cross-tenant/channel/locale visibility, concurrent revision/publication, deletion/reference, archive, and migration tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A published catalogue resolves each variant to its exact SKU and revision.
- `v0.316.0 implementation stop reached. Run pentest for this exact commit.`

### v0.317.0 — Price Books And Price Explanations

Status: planned.

Prerequisites: v0.316.0

Goal: Define exact versioned prices by channel, market, customer class, quantity, and time.

Deliverables:

- Price-book identity/version; product/variant/channel/market/customer/quantity rules; currency/scale; validity window; priority/conflict policy; immutable price components and explanation root; publication and rollback.

Verification:

- Overlap/conflict, stale/expired/future price, channel/customer/quantity mismatch, decimal/rounding/overflow, concurrent publication, replay, rollback, cache, and deterministic explanation tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every quoted base price resolves to one immutable versioned explanation; product content cannot carry ambient mutable price authority.
- `v0.317.0 implementation stop reached. Run pentest for this exact commit.`

### v0.318.0 — Promotions And Coupons

Status: planned.

Prerequisites: v0.317.0

Goal: Add bounded promotion logic without making prices mutable or inexplicable.

Deliverables:

- Eligibility, audience/channel, schedule, usage budget, stacking/exclusion, line/order allocation, coupon secrecy/lookup policy, immutable explanation components, and revocation.

Verification:

- Stacking cycles, concurrent use limits, timezone edges, replay, stale eligibility, coupon guessing, allocation rounding, refund allocation, and deterministic explanation tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every discount in an accepted quote is reproducible from immutable versioned inputs and checked arithmetic.
- `v0.318.0 implementation stop reached. Run pentest for this exact commit.`

### v0.319.0 — Tax Rules And Quote Boundary

Status: planned.

Prerequisites: v0.318.0

Goal: Model tax deterministically while treating external tax advice as untrusted input.

Deliverables:

- Jurisdiction and category references; inclusive/exclusive policy; line/order rounding; exemption/reverse-charge evidence; versioned tax-rule and external quote contracts; staleness and provenance.

Verification:

- Jurisdiction/category changes, inclusive/exclusive totals, line-versus-order rounding, exempt/reverse-charge, stale/malformed/failed provider quote, retry, and replay fixtures pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Accepted tax amounts are immutable calculation components and no connector can directly mutate an order or journal.
- `v0.319.0 implementation stop reached. Run pentest for this exact commit.`

### v0.320.0 — Currency And Exchange-Rate Policy

Status: planned.

Prerequisites: v0.319.0

Goal: Make multi-currency conversion explicit, versioned, and exact.

Deliverables:

- Currency metadata/scale; rate numerator/denominator and source snapshot; stale/triangulation policy; rounding and residual allocation; display versus settlement currency; provenance.

Verification:

- Unsupported/changed scales, stale rates, inverse/triangulated conversions, overflow, repeated conversion, residual allocation, and cross-currency replay tests prove no floating-point path exists.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every converted amount identifies the exact rate, source, time, policy, and rounding decision used.
- `v0.320.0 implementation stop reached. Run pentest for this exact commit.`

### v0.321.0 — Cart Lifecycle And Security

Status: planned.

Prerequisites: v0.320.0, v0.126.0

Goal: Build secure guest/member carts independently of checkout providers.

Deliverables:

- Guest/member carts; unguessable hashed guest token; ownership transfer and merge; line intents; price/promotion explanation; optimistic revision; expiry; privacy/classification; bounded size; reservation proposal.

Verification:

- Token theft/fixation/guessing, cross-tenant access, merge amplification, concurrent changes, stale price, expiry, quota, privacy, and reservation-proposal tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Cart transfer preserves valid lines without exposing a prior owner’s cart.
- `v0.321.0 implementation stop reached. Run pentest for this exact commit.`

### v0.322.0 — Inventory Ledger And Locations

Status: planned.

Prerequisites: v0.316.0

Goal: Represent physical stock movements and locations as append-oriented authoritative facts.

Deliverables:

- Locations/zones; item/SKU stock identity; receive/adjust/transfer/allocate/ship/return/damage movements; on-hand/allocated/damaged derived balances; reason/source/idempotency; append-only revisions; permissions and audit.

Verification:

- Balanced movement/property tests cover duplicate/replay, concurrent receive/transfer/allocate, negative/overflow, stale revision, cross-location/tenant, damaged disposition, immutable history, crash, and audit behavior.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Stock movement history reconstructs each location balance exactly.
- `v0.322.0 implementation stop reached. Run pentest for this exact commit.`

### v0.323.0 — Inventory Reservations And Availability

Status: planned.

Prerequisites: v0.322.0

Goal: Protect available stock through atomic expiring reservations under checkout concurrency.

Deliverables:

- Available-to-promise calculation; reservation/renew/release/consume state machine; expiry and database-time policy; bundle component allocation; backorder/oversell policy; lock/order/fencing semantics; order/quote binding and idempotency.

Verification:

- Linearizable concurrent checkout, expiry/renew/consume races, crash/replay, stale worker, bundle contention, partial allocation, backorder/oversell profiles, cancel/order race, and every qualified database history pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Oversell occurs only under an explicit documented policy; otherwise concurrent accepted reservations cannot exceed available stock.
- `v0.323.0 implementation stop reached. Run pentest for this exact commit.`

### v0.324.0 — Inventory Reconciliation And Cycle Counts

Status: planned.

Prerequisites: v0.323.0

Goal: Detect and correct discrepancies without rewriting inventory history.

Deliverables:

- Count sessions/snapshots; expected versus observed; variance approval; compensating movements; external warehouse/provider comparison; damaged/lost disposition; audit/evidence; scheduling and operator reports.

Verification:

- Concurrent movement during count, duplicate/partial count, stale snapshot, provider mismatch/outage, approval conflict, compensation replay, cross-location/tenant, crash/resume, and final balance/history tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Reconciliation preserves original movements and records every approved correction as a new append-only fact.
- `v0.324.0 implementation stop reached. Run pentest for this exact commit.`

### v0.325.0 — Checkout Quote State Machine

Status: planned.

Prerequisites: v0.321.0, v0.323.0, v0.319.0

Goal: Turn a cart into one immutable accepted quote through an idempotent accessible flow.

Deliverables:

- Checkout state machine; bounded address/contact; shipping/tax composition; authoritative server total; quote/revision/expiry root; reservation link; duplicate-submit protection; explicit consent and accessibility behavior.

Verification:

- Client-total tampering, stale cart/price/tax/shipping, duplicate and concurrent submit, partial provider failure, timeout ambiguity, address privacy, keyboard, screen-reader, and resume tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- An order can be created only from the exact still-valid accepted quote root, never client-calculated totals.
- `v0.325.0 implementation stop reached. Run pentest for this exact commit.`

### v0.326.0 — Order State Machine

Status: planned.

Prerequisites: v0.325.0

Goal: Make accepted orders immutable at creation and explicit in every later transition.

Deliverables:

- Order identity and state machine; accepted quote/calculation snapshot; customer/address/shipping/tax references; line and entitlement intents; expected revision; reason/approval; transition event and audit contract.

Verification:

- Model checking covers retry, duplicate creation, partial failure, illegal transition, attempted repricing, stale revision, concurrent commands, cancellation, and immutable snapshot behavior.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Repeated checkout submission creates one order bound to the accepted quote.
- `v0.326.0 implementation stop reached. Run pentest for this exact commit.`

### v0.327.0 — Balanced Monetary Journal

Status: planned.

Prerequisites: v0.326.0

Goal: Represent every financial change as append-only balanced entries by currency.

Deliverables:

- Accounts and entry groups; debit/credit direction; currency balance; payment/refund/tax/shipping/discount/store-credit components; adjustments as compensating entries; reason/approval; immutable source linkage.

Verification:

- Property and model tests reject imbalance, mixed-currency groups, overflow, duplicate source, mutation/deletion, partial append, replay, and compensation that does not restore the declared position.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- No commerce command overwrites a posted monetary fact; corrections are explicit balanced entries.
- `v0.327.0 implementation stop reached. Run pentest for this exact commit.`

### v0.328.0 — Payment Page Integrity And Card-Data Discovery

Status: planned.

Prerequisites: v0.325.0, v0.327.0

Goal: Keep hosted/tokenized checkout boundaries observable and prevent accidental card-data scope expansion.

Deliverables:

- Payment-page script/resource inventory; authorization and integrity metadata; change detection; browser egress policy; CSP/reporting; card-data pattern discovery for logs, traces, storage, support exports, backups, and crash artifacts; incident runbook.

Verification:

- Unauthorized/changed scripts, compromised resource metadata, form/DOM exfiltration, CSP bypass, synthetic PAN/CVV in every diagnostic/storage path, third-party outage, and rollback tests pass without retaining discovered samples.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Aetherheim can demonstrate its declared card-data boundary and clearly states that technical controls do not certify PCI compliance.
- `v0.328.0 implementation stop reached. Run pentest for this exact commit.`

### v0.329.0 — Payment Intents And Capture

Status: planned.

Prerequisites: v0.328.0, v0.327.0, v0.110.0, v0.187.1

Goal: Initiate and capture hosted or tokenized payments without processing card data.

Deliverables:

- Provider-agnostic payment intent and attempt state machines; hosted/tokenized connector contract; amount/currency/order binding; authorization/capture/void; idempotency; outbox dispatch; ambiguous-result lookup; card-data discovery and explicit PCI scope non-claim.

Verification:

- Record separate provider transport and callback authentication evidence. Never infer payment-provider post-quantum support from the CMS listener.
- No PAN/CVV entry/storage/log path; token/order/amount substitution, duplicate attempt/capture, timeout ambiguity, provider outage, stale credentials, cancellation, reconciliation lookup, and balanced journal tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- An ambiguous capture is reconciled before another payment attempt.
- `v0.329.0 implementation stop reached. Run pentest for this exact commit.`

### v0.330.0 — Payment Webhooks And Reconciliation

Status: planned.

Prerequisites: v0.329.0

Goal: Treat provider callbacks and polling results as untrusted replayable evidence.

Deliverables:

- Raw-body signature-provider boundary; key rotation; timestamp/replay window; durable receipt before processing; event normalization; out-of-order handling; provider lookup; discrepancy queue; settlement reconciliation.

Verification:

- Invalid/rotated signatures, body substitution, replay, duplicate/out-of-order events, delayed delivery, unknown payment, provider mismatch, timeout, poison event, crash/restart, and settlement discrepancy tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Duplicate or missing provider events converge through idempotent lookup/reconciliation and cannot directly rewrite order or journal state.
- `v0.330.0 implementation stop reached. Run pentest for this exact commit.`

### v0.331.0 — Refund Allocation And Reconciliation

Status: planned.

Prerequisites: v0.330.0

Goal: Model reversals as bounded compensating workflows.

Deliverables:

- Partial/full refund intents; allocation to lines/tax/shipping; approval; provider attempt; evidence; idempotency and journal compensation.

Verification:

- Duplicate/over/partial refund, concurrent refund/capture, out-of-order refund notification, failed provider, interrupted reconciliation, allocation rounding, and journal balance tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Refund outcomes never delete original financial facts and cannot exceed the declared refundable position.
- `v0.331.0 implementation stop reached. Run pentest for this exact commit.`

### v0.332.0 — Dispute and chargeback resolution

Status: planned.

Prerequisites: v0.331.0

Goal: Handle contested captures independently of refunds.

Deliverables:

- Persist case identity, restricted evidence, deadlines, reopened states, reconciliation and compensating journal entries.

Verification:

- Replay callbacks out of order, reopen cases, race a refund and recover after an ambiguous acknowledgement.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every case reconciles against the provider and preserves original payment records.
- `v0.332.0 implementation stop reached. Run pentest for this exact commit.`

### v0.333.0 — Store credit ledger

Status: planned.

Prerequisites: v0.331.0, v0.327.0

Goal: Keep store liabilities separate from provider reversals.

Deliverables:

- Track currency-specific grants, expiry, holds, redemption and compensating reversals by account and order.

Verification:

- Race two redemptions, expire a held balance and replay an issue request after a crash.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Reconciled balances never go below the permitted amount and every credit has a unique journal source.
- `v0.333.0 implementation stop reached. Run pentest for this exact commit.`

### v0.334.0 — Shipping And Fulfilment

Status: planned.

Prerequisites: v0.329.0, v0.323.0

Goal: Track physical fulfilment and external carrier effects independently from payment state.

Deliverables:

- Shipping quote snapshot; fulfilment state; split shipments; item allocation; carrier/label operation handles; tracking events; cancellation; lost/damaged states; idempotent outbox/reconciliation.

Verification:

- Partial/split fulfilment, duplicate/lost/out-of-order carrier events, label timeout/cancel, provider outage, stock allocation conflict, address redaction, retry, and journal interaction tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Carrier availability or callbacks cannot silently change order, inventory, refund, or journal authority.
- `v0.334.0 implementation stop reached. Run pentest for this exact commit.`

### v0.335.0 — Returns And Inventory Compensation

Status: planned.

Prerequisites: v0.334.0, v0.331.0

Goal: Process returns without racing refunds, fulfilment, or stock disposition.

Deliverables:

- Return authorization; received/inspected disposition; restock/damaged/lost transitions; refund/store-credit proposal; shipping linkage; reason/evidence; retention and personal-data controls.

Verification:

- Duplicate/partial returns, wrong item, return/refund and return/fulfilment races, damaged restock denial, warehouse retry, cancellation, privacy expiry, and inventory/journal compensation tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Returned stock and money move only through explicit linked state-machine and journal operations.
- `v0.335.0 implementation stop reached. Run pentest for this exact commit.`

### v0.336.0 — Subscriptions And Dunning

Status: planned.

Prerequisites: v0.335.0

Goal: Create recurring invoice/payment intents without granting a provider subscription authority.

Deliverables:

- Plan/version, billing anchor/timezone, recurring invoice intent, proration policy, renewal idempotency slot, dunning/retry, pause/cancel, entitlement grace/revocation, provider reconciliation.

Verification:

- Duplicate renewal, DST/month-end, plan change, proration rounding, failed/late payment, retry exhaustion, cancel/renew race, webhook loss, entitlement grace/revoke, and journal tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A provider cannot create an unrecorded renewal or preserve entitlement after the authoritative lifecycle revokes it.
- `v0.336.0 implementation stop reached. Run pentest for this exact commit.`

### v0.337.0 — Digital Entitlements And Secure Delivery

Status: planned.

Prerequisites: v0.336.0

Goal: Issue bounded digital access derived from authoritative commerce state.

Deliverables:

- Product/version-bound grants; order/payment/refund/subscription linkage; audience/device/download/concurrency limits; expiry/revocation; secure short-lived delivery token; watermark/provenance hooks; classification, privacy, retention, and usage audit.

Verification:

- Token sharing/replay/audience confusion, cross-tenant access, expiry/revocation, refund/chargeback, subscription lapse, product replacement, download/concurrency limits, CDN cache, deletion/retention conflict, archive, and restore tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Digital access is reconstructible from authoritative order/payment/refund/subscription state and never survives its source entitlement.
- `v0.337.0 implementation stop reached. Run pentest for this exact commit.`

### v0.338.0 — Invoices, Credit Notes, And Tax Evidence

Status: planned.

Prerequisites: v0.337.0

Goal: Issue immutable fiscal documents independently from digital delivery authority.

Deliverables:

- Jurisdiction/series numbering policy; immutable invoice and credit-note snapshots; seller/customer/tax/currency/line/payment references; correction/linkage; rendered and structured export; signature/provider hook where required; retention/hold/classification and authorized delivery.

Verification:

- Duplicate/gap/concurrent numbering by policy, wrong jurisdiction/series, post-issue mutation, partial credit, currency/tax mismatch, customer-data correction, unauthorized delivery, retention/erasure/hold, archive/restore, and migration tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Issued fiscal facts are append-only; corrections use linked credit/replacement documents and preserve required evidence without overstating legal compliance.
- `v0.338.0 implementation stop reached. Run pentest for this exact commit.`

### v0.339.0 — Commerce Live Failure Matrix

Status: planned.

Prerequisites: v0.338.0, v0.332.0, v0.333.0, v0.115.0, v0.311.0, v0.308.0

Goal: Prove complete commerce journeys against real providers and every qualified database under concurrency and failure.

Deliverables:

- Payment/tax/shipping sandbox profiles; database/topology matrix; deterministic seed corpus; crash/partition/replay controller; reconciliation and accessibility evidence; PCI non-claim review; one acceptance command.

Verification:

- Browse-to-order, guest/member checkout, oversell race, capture, webhook loss/reorder, partial refund, dispute, fulfilment, return, subscription renewal/cancel, digital grant/revoke, paid membership revocation, booking deposit cancellation, backup/restore, and provider/database outage journeys pass live.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- No commerce connector, database, or topology appears in a support profile without current end-to-end failure/recovery evidence.
- `v0.339.0 implementation stop reached. Run pentest for this exact commit.`

## Privacy and migration

### v0.340.0 — Standards Control Catalog Expansion

Status: planned.

Prerequisites: v0.15.0, v0.89.0, v0.339.0

Goal: Extend the foundation registry with formal standards mappings and compliance evidence fields.

Deliverables:

- Migrate the existing registry without ID churn; add versioned ASVS/NIST/PCI/WCAG/privacy mappings; applicability, evidence type, operator control, exception, owner, review date, result, and non-claim fields; generated coverage, standard-version diff, and orphan reports.

Verification:

- Migration fixtures preserve every earlier owner/scenario/evidence link; catalog tests reject stale standard references, unowned, multiply owned, untested, waived-without-expiry, unsupported-claim, and evidence-without-artifact entries; generated documentation is reproducible.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every 1.0 requirement maps to exactly one owning pre-1.0 milestone and at least one launchable or explicitly manual evidence item.
- `v0.340.0 implementation stop reached. Run pentest for this exact commit.`

### v0.340.1 — Durable audit evidence renewal

Status: planned.

Prerequisites: v0.340.0, v0.117.1, v0.115.1

Goal: Keep historical evidence interpretable across algorithm changes.

Deliverables:

- Add post-quantum-signed checkpoints, provenance for prior verification, custodians, renewal deadlines and offline bundles. Keep sensitive data and keys outside proofs.

Verification:

- Renew an audit checkpoint before retirement, verify the chain offline after rotation and mark missing historical evidence as unverified.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Renewal preserves the original claim and date. Later signatures cannot retroactively attest an unauthenticated past.
- `v0.340.1 implementation stop reached. Run pentest for this exact commit.`

### v0.341.0 — Privacy Operations Pack

Status: planned.

Prerequisites: v0.340.0

Goal: Provide implementable privacy lifecycle controls without claiming legal certification.

Deliverables:

- Controller/processor/subprocessor and region inventory; purpose/legal-basis references; consent and script gating; DSAR/export/correction; retention/erasure/hold; opt-out; backup/restore deletion behavior; incident and evidence export.

Verification:

- End-to-end consent, withdrawal, processor/region constraint, DSAR/export/correction, erasure/hold conflict, script blocking, backup restore then re-delete, incident, and non-claim tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Each privacy request ends with a scoped receipt including justified holds and pending deletion work.
- `v0.341.0 implementation stop reached. Run pentest for this exact commit.`

### v0.342.0 — Accessibility Qualification Pack

Status: planned.

Prerequisites: v0.341.0

Goal: Qualify authoring and public/admin experiences against declared WCAG 2.2 and EAA-oriented scope.

Deliverables:

- Automated checks; keyboard and screen-reader scripts; focus/error/status behavior; zoom/reflow/motion/contrast rules; media alternative workflow; theme/plugin contribution checks; manual reviewer, exception, and retest evidence.

Verification:

- Real browser runs cover setup, authentication, authoring, publishing, forms, checkout, recovery, theme/plugin UI, mobile viewport, keyboard-only, and supported screen-reader scripts; automated tools are not accepted as complete evidence.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every claimed UI journey has current automated plus required manual evidence and publishes known limitations without certification language.
- `v0.342.0 implementation stop reached. Run pentest for this exact commit.`

### v0.343.0 — Healthcare And Highly Sensitive Data Pack

Status: planned.

Prerequisites: v0.342.0

Goal: Provide healthcare/PHI-oriented technical controls and evidence without claiming HIPAA certification.

Deliverables:

- PHI/sensitive-data classification; minimum-necessary access; emergency access; workforce/device/session presets; disclosure/audit reports; retention/erasure/hold; processor/region controls; incident/evidence workflow; backup/restore behavior and non-claim UI.

Verification:

- PHI classification/propagation, minimum-necessary field access, emergency access review, disclosure accounting, processor/region denial, incident, retention/hold, backup/restore, and non-certification profile tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Sensitive records remain unavailable outside the permitted workforce and purpose scope.
- `v0.343.0 implementation stop reached. Run pentest for this exact commit.`

### v0.344.0 — Cybersecurity Governance Evidence Packs

Status: planned.

Prerequisites: v0.343.0

Goal: Map NIS2, SOC 2, and ISO 27001-oriented operator evidence without pretending product controls certify an organization.

Deliverables:

- Asset/service/supplier inventory; risk/owner/exception records; incident/vulnerability/continuity/change/access-review evidence; responsibility matrix; evidence retention/export; standard-version mapping; operator-versus-product control separation and non-claims.

Verification:

- Missing owner/evidence, stale supplier/control, expired exception, incident escalation, access review, continuity rehearsal, export redaction, standard update, and false-certification UI/API tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every mapping states applicability and responsibility; Aetherheim never labels an installation or organization compliant/certified automatically.
- `v0.344.0 implementation stop reached. Run pentest for this exact commit.`

### v0.345.0 — AI Governance And Provenance Pack

Status: planned.

Prerequisites: v0.340.0, v0.313.0

Goal: Govern optional AI use through inventory, purpose, risk, review, provenance, and incident evidence.

Deliverables:

- Provider/model/use-case inventory; data/purpose/region/retention/training terms; risk/impact review; human oversight; source/output provenance; model-change assessment; complaint/incident/disable workflow; public disclosure and non-claim controls.

Verification:

- Unregistered use case/model, changed terms/model, missing impact review, sensitive-data mismatch, false provenance, missing human review, incident disable, export/redaction, and AI-disabled profile tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- AI governance evidence cannot enable AI operations or publication; it documents and constrains separately authorized behavior.
- `v0.345.0 implementation stop reached. Run pentest for this exact commit.`

### v0.346.0 — Capacity Models, SLOs, And Error Budgets

Status: planned.

Prerequisites: v0.340.0, v0.93.0, v0.344.0

Goal: Publish measured performance and availability objectives without mixing them into event collection.

Deliverables:

- Representative workload and capacity model; resource saturation thresholds; availability/latency/freshness/durability objectives; error-budget calculation; measurement windows/exclusions; dependency/topology assumptions; scaling/degradation policy; alerts and operator reports by profile.

Verification:

- Load/soak/failure evidence validates calculations under traffic shape, tenant skew, provider latency/loss, cache miss, background work, media/commerce spikes, clock gaps, telemetry loss, and declared maintenance; unsupported targets are rejected.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every claimed SLO names exact profile, workload, dependencies, measurement method, and current passing evidence; unmeasured claims are absent.
- `v0.346.0 implementation stop reached. Run pentest for this exact commit.`

### v0.347.0 — WordPress Content Import

Status: planned.

Prerequisites: v0.346.0, v0.147.0, v0.113.0

Goal: Provide a resumable staged content/community migration from WordPress.

Deliverables:

- Users/roles attribution; posts/pages/custom types; block/classic content quarantine; taxonomies; comments; media; menus; metadata; redirects/URLs; source IDs/provenance; plugin-field envelope; staged validation and issue report.

Verification:

- Large hostile fixtures resume safely; malformed serialization/markup/media and plugin metadata remain bounded/quarantined; attribution, relationships, URLs, IDs, comments, redirects, and unsupported-data reports are complete.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Imported public paths resolve to their mapped pages or an explicit omission record.
- `v0.347.0 implementation stop reached. Run pentest for this exact commit.`

### v0.348.0 — WooCommerce Import

Status: planned.

Prerequisites: v0.347.0, v0.339.0

Goal: Migrate WooCommerce commerce history without weakening Aetherheim monetary and inventory invariants.

Deliverables:

- Products/variants/SKUs; price/tax/coupon metadata; customers/addresses with classification; orders/lines/status/history; payments/refunds as imported evidence; inventory; subscriptions where representable; source IDs; discrepancy and non-importable-secret/card-data reports.

Verification:

- Large hostile stores, malformed decimals/currencies/tax, duplicate IDs/SKUs/orders, inconsistent totals, partial refunds, status drift, personal-data policy, raw-card/secret discovery, resume/rollback, and complete discrepancy tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Imported records preserve source attribution and discrepancies; they never masquerade as balanced Aetherheim-native transactions without explicit reconciliation.
- `v0.348.0 implementation stop reached. Run pentest for this exact commit.`

### v0.349.0 — Drupal Import

Status: planned.

Prerequisites: v0.348.0

Goal: Provide a resumable staged Drupal content/community migration.

Deliverables:

- Supported Drupal version/export scope; users/roles attribution; content entities/types/fields; taxonomy; comments; media/files; menus/routes/aliases; multilingual revisions; source IDs/provenance; checkpoints; validation and limitations report.

Verification:

- Versioned hostile corpora exercise malformed serialization/markup/files, retries, encoding, entity references, multilingual state, routes, unsupported modules/fields, complete reporting, and rollback.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Drupal translations and references reconcile with the source inventory.
- `v0.349.0 implementation stop reached. Run pentest for this exact commit.`

### v0.350.0 — Joomla Import

Status: planned.

Prerequisites: v0.349.0

Goal: Provide a resumable staged Joomla content/community migration.

Deliverables:

- Supported version/export scope; users/groups attribution; articles/categories/tags; custom fields; contacts; media; menus/routes/aliases; multilingual associations; source IDs/provenance; checkpoints; validation and limitations report.

Verification:

- Versioned hostile corpora cover malformed markup/files, ACL/group ambiguity, encoding, relationships, multilingual routing, extensions/unsupported fields, retries, rollback, and complete reporting.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Unsupported Joomla extension data is preserved in bounded source envelopes or reported, never silently discarded or granted authority.
- `v0.350.0 implementation stop reached. Run pentest for this exact commit.`

### v0.351.0 — Ghost Import

Status: planned.

Prerequisites: v0.350.0

Goal: Provide a resumable staged Ghost publication/member migration.

Deliverables:

- Supported export scope; users/authors attribution; posts/pages/tags; lexical/HTML content quarantine and conversion; members/tiers/newsletters/consent metadata; media/routes/redirects; source IDs/provenance; checkpoints and limitations report.

Verification:

- Hostile/malformed exports, HTML/card conversion, member/privacy data, tier/newsletter ambiguity, URLs, media, encoding, retries, rollback, and unsupported-field reporting tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Ghost member and newsletter data is imported only with source provenance and explicit consent/purpose review requirements.
- `v0.351.0 implementation stop reached. Run pentest for this exact commit.`

### v0.352.0 — Wix Supported-Export Import

Status: planned.

Prerequisites: v0.351.0

Goal: Import only officially obtainable Wix exports without bypassing access controls or scraping private services.

Deliverables:

- Supported export/API scope; operator authorization; pages/content/data collections; products where representable; contacts with purpose review; media; routes; source IDs/provenance; rate/resume/checkpoint policy and limitations report.

Verification:

- Authorization denial/expiry, rate limits, partial exports, schema drift, hostile content/media, privacy/consent ambiguity, retries, rollback, and complete omission reporting pass; no unsupported private crawler path exists.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The importer uses only operator-authorized supported source boundaries and makes no completeness claim beyond the exact export profile.
- `v0.352.0 implementation stop reached. Run pentest for this exact commit.`

### v0.353.0 — Static Site And Markdown Import

Status: planned.

Prerequisites: v0.352.0

Goal: Convert authorized static files and Markdown into structured content with explicit loss reporting.

Deliverables:

- Root/path allowlist; symlink policy; Markdown/front-matter scope; HTML quarantine; file-to-route mapping; assets/links; metadata/schema mapping; source digests/provenance; checkpoints; redirects and limitations report.

Verification:

- Path/symlink escape, encoding, huge/deep documents, HTML/XSS, link cycles, duplicate routes, malformed front matter, binary confusion, retry, deterministic conversion, and unsupported construct reporting pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Import reads only the authorized root and never silently converts unsupported markup into trusted rendered output.
- `v0.353.0 implementation stop reached. Run pentest for this exact commit.`

### v0.354.0 — CSV, JSON, And Feed Mapping Import

Status: planned.

Prerequisites: v0.353.0

Goal: Map bounded structured records and RSS/Atom feeds through an explicit typed import specification.

Deliverables:

- Mapping DSL/schema; source encoding and digest; CSV/JSON/RSS/Atom scope; record/field/relationship transforms; ID/upsert/conflict policy; checkpoints; validation/quarantine; dry run, provenance, error and omission reports.

Verification:

- Formula/injection-shaped text, deep/large JSON, entity/encoding tricks, duplicate IDs, relationship cycles, partial records, schema drift, retry/resume, deterministic mapping, rollback, and complete error reporting pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Mapping cannot invoke arbitrary code or raw provider queries, and every skipped/changed record is reportable.
- `v0.354.0 implementation stop reached. Run pentest for this exact commit.`

### v0.355.0 — Media Folder Import

Status: planned.

Prerequisites: v0.354.0

Goal: Import authorized media trees through the normal quarantine, probe, rights, and lifecycle paths.

Deliverables:

- Root/path/symlink policy; recursive limits; duplicate/digest handling; sidecar metadata mapping; filename/collection structure; rights/consent review; checkpoints; source provenance; issue and omission report.

Verification:

- Path/symlink escape, device/special files, deep/wide trees, hostile files/sidecars, duplicates, case/Unicode collisions, partial copy, restart, scanner/processor failure, rights ambiguity, and rollback tests pass.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Imported bytes remain quarantined until normal admission succeeds and filesystem layout never becomes publication authority.
- `v0.355.0 implementation stop reached. Run pentest for this exact commit.`

## Building a site without code

### v0.356.0 — Visual brand controls

Status: planned.

Prerequisites: v0.151.0, v0.152.0, v0.166.0, v0.178.0

Goal: Change the appearance of an existing site from the dashboard.

Deliverables:

- Edit the logo, favicon, palette, typography, spacing and responsive defaults with live narrow and wide previews, contrast checks, undo and reset.

Verification:

- Use only a keyboard to restyle a populated site, reject a broken asset and restore the old settings.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The saved preview matches public output after approval and content revisions do not change.
- `v0.356.0 implementation stop reached. Run pentest for this exact commit.`

### v0.357.0 — Page and archive layouts

Status: planned.

Prerequisites: v0.356.0, v0.154.0, v0.168.0

Goal: Choose what visitors see on the home page and on listing pages.

Deliverables:

- Provide visual header, footer, sidebar, menu, static home, posts index, search, archive and missing-page assignments with route conflict warnings.

Verification:

- Switch between blog and static home, paginate a category, check the missing page and revert a failed layout switch.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every route has one intended layout and a working fallback on both starter themes.
- `v0.357.0 implementation stop reached. Run pentest for this exact commit.`

### v0.358.0 — Pattern library

Status: planned.

Prerequisites: v0.153.0, v0.178.0, v0.304.0, v0.356.0

Goal: Let an author assemble common sections without markup.

Deliverables:

- Ship searchable, accessible hero, gallery, testimonial, pricing comparison, call-to-action and contact form patterns with keyboard placement and linked or detached copies.

Verification:

- Insert and reorder patterns on two pages, change the shared copy and verify form permissions and narrow layouts.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A detached copy stays independent and decorative prices cannot alter a checkout quote.
- `v0.358.0 implementation stop reached. Run pentest for this exact commit.`

### v0.359.0 — Starter kit format

Status: planned.

Prerequisites: v0.163.0, v0.358.0, v0.341.0, v0.163.1

Goal: Define a portable recipe for a site without executable setup steps.

Deliverables:

- Version the manifest for pages, sample assets, theme slots, menu references, language labels, required features, licence and attribution. Exclude credentials, active integrations and live transactions.

Verification:

- Validate broken links, duplicate identifiers, oversized assets, unlicensed samples and missing capabilities before import.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A kit cannot install executable code, grant a permission or activate a service.
- `v0.359.0 implementation stop reached. Run pentest for this exact commit.`

### v0.360.0 — Starter kit installation

Status: planned.

Prerequisites: v0.359.0, v0.144.0, v0.157.0

Goal: Choose a working example or start blank.

Deliverables:

- Add a preview gallery, collision and dependency report, private staging area, sample-data labels, replace or skip choices, safe resume and scoped undo.

Verification:

- Interrupt a populated-site import, retry twice, change a page and undo with conflicts.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Nothing publishes automatically and undo cannot erase unrelated or subsequently edited work.
- `v0.360.0 implementation stop reached. Run pentest for this exact commit.`

### v0.361.0 — Ready-made websites

Status: planned.

Prerequisites: v0.360.0, v0.339.0, v0.311.0

Goal: Give first-time owners credible starting points.

Deliverables:

- Provide blog, small business, portfolio, restaurant and shop examples with original or licensed assets, editable sample pages, setup tasks and optional-feature alternatives.

Verification:

- Launch each kit from a clean installation and finish its main task. Test missing commerce and booking support and remove every sample.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- No sample sends mail, accepts payment or implies that a disabled service is live.
- `v0.361.0 implementation stop reached. Run pentest for this exact commit.`

### v0.362.0 — Dashboard package browser

Status: planned.

Prerequisites: v0.166.0, v0.245.0, v0.247.0

Goal: Find a suitable theme or plugin in one place.

Deliverables:

- Show search, filters, locally rendered previews, screenshots, publisher, licence, compatibility, permissions, update history and offline package inspection.

Verification:

- Browse a test registry and an offline bundle, filter incompatible entries and display hostile metadata safely.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Browsing cannot execute package code, activate a package or leak dashboard visits to publishers.
- `v0.362.0 implementation stop reached. Run pentest for this exact commit.`

### v0.363.0 — Dashboard installation and updates

Status: planned.

Prerequisites: v0.362.0, v0.246.0, v0.248.0

Goal: Manage themes and plugins without filesystem access.

Deliverables:

- Join preview, signed installation, grant review, update differences, disable, uninstall, data retention and safe-mode recovery in the dashboard.

Verification:

- Install an independent theme and a useful third-party sample plugin, deny a permission increase, simulate a broken update and recover from safe mode.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- An owner can restore the working site and its prior permissions without editing a file.
- `v0.363.0 implementation stop reached. Run pentest for this exact commit.`

### v0.364.0 — Domain connection assistant

Status: planned.

Prerequisites: v0.122.0, v0.119.0, v0.225.0

Goal: Guide an owner from a preview address to their own domain.

Deliverables:

- Show exact DNS records to copy, status of delegation, ownership and certificate checks, canonical URL preview, cutover, rollback and separate direct or proxy guidance.

Verification:

- Exercise a delegated test zone, delayed verification, certificate failure and a conflicting site through real browser journeys.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The old URL remains usable until cutover succeeds and a failed claim cannot route another site.
- `v0.364.0 implementation stop reached. Run pentest for this exact commit.`

## Guided installation and maintenance

### v0.365.0 — Bounded package updater

Status: planned.

Prerequisites: v0.94.0, v0.117.0, v0.227.0, v0.228.0, v0.117.1

Goal: Offer a safe update path for installer-managed sites.

Deliverables:

- Define a separate restricted updater with an allowlisted signed release channel, anti-downgrade rules, backup preflight, staged switch, migration compatibility checks and recovery handoff.

Verification:

- Run an interrupted package swap, stale manifest and incompatible migration on a disposable installed service.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The host can recover a compatible code and data pair and the web process cannot choose executable paths.
- `v0.365.0 implementation stop reached. Run pentest for this exact commit.`

### v0.366.0 — Maintenance dashboard

Status: planned.

Prerequisites: v0.181.0, v0.182.0, v0.365.0

Goal: Make routine maintenance possible from supported graphical installations.

Deliverables:

- Show trusted release details, backup readiness, compatibility, staged handoff to the authorised updater, progress, failure guidance and recovery. Identify externally managed hosts.

Verification:

- Rehearse a signed update, interrupted restart and rollback in the browser. Refuse an untrusted artifact and an unauthorised user.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The owner can verify the running version and recover the original site without granting the web process general host authority.
- `v0.366.0 implementation stop reached. Run pentest for this exact commit.`

### v0.367.0 — Graphical installation profile

Status: planned.

Prerequisites: v0.144.0, v0.227.0, v0.365.0

Goal: Give nontechnical owners a starting point before a server exists.

Deliverables:

- Select a reference graphical host in the support matrix and ship a signed guided launcher for Personal sites with private data placement, local ownership handoff, restart and removal options.

Verification:

- Start on a fresh machine without a terminal, cancel halfway, resume, claim the site, reboot and retain the data on uninstall.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A fresh owner reaches the browser safely without a shell or configuration file. Other packaging profiles state their own setup needs.
- `v0.367.0 implementation stop reached. Run pentest for this exact commit.`

### v0.368.0 — No-code publishing study

Status: planned.

Prerequisites: v0.180.0, v0.357.0, v0.361.0, v0.363.0, v0.364.0, v0.366.0, v0.367.0

Goal: Observe the entire owner journey with AI absent.

Deliverables:

- Run a clean installation study with first-time owners and assistive-technology users, a controlled domain, task-level time and assistance records, issue owners and retests.

Verification:

- Have participants pick a kit, customise, add a plugin, upload, publish, connect a domain, update and recover using only the interface and in-product guidance.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Each task meets its predeclared completion threshold without maintainer help. A required code edit, terminal step or unresolved blocking failure fails the study.
- `v0.368.0 implementation stop reached. Run pentest for this exact commit.`

## Languages for owners and visitors

These journeys are built into the CMS. No plugin, agent or AI account is required.

### v0.369.0 — Interface translation catalogues

Status: planned.

Prerequisites: v0.97.0, v0.142.0, v0.342.0

Goal: Make the dashboard and built-in components translatable independently of posts.

Deliverables:

- Extract stable message keys with context, plural rules, typed placeholders, direction, fallback diagnostics and offline catalogue validation for core, themes and plugins.

Verification:

- Run long, bidirectional and missing-string fixtures and reject unsafe interpolation, conflicting namespaces and malformed packages.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Fallback never treats a message as executable markup and coverage reports identify missing strings.
- `v0.369.0 implementation stop reached. Run pentest for this exact commit.`

### v0.370.0 — Personal dashboard language

Status: planned.

Prerequisites: v0.369.0, v0.203.0

Goal: Allow a different interface language for every administrator.

Deliverables:

- Add a sign-in language choice, account preference, site default and documented fallback order. Localise errors, recovery and notifications without changing content language.

Verification:

- Use two administrators with different preferences on the same entry, sign out, sign in again and recover one account.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Neither account changes the public site language or the other person's dashboard.
- `v0.370.0 implementation stop reached. Run pentest for this exact commit.`

### v0.371.0 — Site language settings

Status: planned.

Prerequisites: v0.302.0, v0.303.0, v0.369.0

Goal: Manage public languages without editing routes or server configuration.

Deliverables:

- Offer enable, default, order, path or verified domain, fallback, hide and retire controls with impact preview for redirects, menus and search indexes.

Verification:

- Add Swedish, English and German, retire a default, test a conflicting slug and restore without losing revisions.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Only a valid language configuration can go live and retired translations remain recoverable.
- `v0.371.0 implementation stop reached. Run pentest for this exact commit.`

### v0.372.0 — Visitor language switcher

Status: planned.

Prerequisites: v0.371.0, v0.154.0, v0.357.0

Goal: Let visitors change language while staying on the corresponding page.

Deliverables:

- Ship a built-in block for headers, menus, footers and page layouts with native language names, accessible links, current state, direction and explicit missing-translation behavior.

Verification:

- Switch between different translated slugs and verified domains with keyboard, screen reader and scripts disabled. Test draft-only, restricted and absent counterparts.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every offered destination is visible to that visitor. A missing version never reveals a private slug or silently links to unrelated content.
- `v0.372.0 implementation stop reached. Run pentest for this exact commit.`

### v0.373.0 — Remembered visitor choice

Status: planned.

Prerequisites: v0.372.0, v0.305.0

Goal: Keep a deliberate selection across visits when permitted.

Deliverables:

- Define explicit URL precedence, optional first-party preference, reset, consent, suggestion on an unqualified entry route and cache separation. Never pass account tokens between domains.

Verification:

- Test shared caches, explicit deep links, disabled storage, conflicting browser languages, expired preferences and domain changes.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A shared URL stays in its requested language and one visitor cannot set another visitor’s response.
- `v0.373.0 implementation stop reached. Run pentest for this exact commit.`

### v0.374.0 — Translation inventory

Status: planned.

Prerequisites: v0.371.0, v0.301.0, v0.234.0

Goal: Show what still needs human work.

Deliverables:

- List missing, draft, in review, current and stale items per locale for pages, patterns, navigation, media, forms, metadata and product descriptions with scoped assignments and counts.

Verification:

- Change a shared source and inspect affected items as a translator, editor and restricted user.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Counts and links match the permitted inventory and editing the source never discards translation work.
- `v0.374.0 implementation stop reached. Run pentest for this exact commit.`

### v0.375.0 — Side-by-side translation workspace

Status: planned.

Prerequisites: v0.374.0, v0.148.0, v0.157.0

Goal: Translate and revise content manually without an AI service.

Deliverables:

- Pair source and target blocks, highlight changes since review, protect placeholders and links, show glossary terms, save drafts and preview the target layout.

Verification:

- Translate a page, a menu and an image caption, handle a concurrent source edit, reject a broken placeholder and restore a revision.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Translators can finish with AI disabled and cannot accidentally replace the source.
- `v0.375.0 implementation stop reached. Run pentest for this exact commit.`

### v0.376.0 — Translation handoff and publication

Status: planned.

Prerequisites: v0.375.0, v0.101.0, v0.155.0

Goal: Publish the right language versions together or independently.

Deliverables:

- Add translator and reviewer queues, per-locale approvals, required-language checks, scheduled release previews and rollback of linked content.

Verification:

- Approve two locales, hold a third, change the source before scheduled publication and retry after review.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Only current approved versions appear in navigation, sitemaps and public search.
- `v0.376.0 implementation stop reached. Run pentest for this exact commit.`

### v0.377.0 — Language pack delivery

Status: planned.

Prerequisites: v0.369.0, v0.370.0, v0.363.0, v0.163.1

Goal: Ship useful interface translations and support community contributions.

Deliverables:

- Deliver human-reviewed English, Swedish and German core catalogues, signed offline packs, translator guidance, coverage checks, compatible upgrades and rollback.

Verification:

- Install and remove a language pack offline, test wrong versions and review onboarding, commerce, permissions and recovery strings with native speakers.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Required messages are reviewed for each advertised locale and missing optional strings fall back visibly in diagnostics.
- `v0.377.0 implementation stop reached. Run pentest for this exact commit.`

### v0.378.0 — Multilingual owner acceptance

Status: planned.

Prerequisites: v0.368.0, v0.373.0, v0.376.0, v0.377.0

Goal: Prove an entire multilingual site works before introducing an assistant.

Deliverables:

- Provide a no-code browser journey from blank site to a translated home page, article, form, product, media, menu and theme with separate admin preferences.

Verification:

- Run with AI and optional cache absent, repeat with each qualified cache, change themes, revise a source, switch languages, restore and recheck public URLs.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Owners and visitors complete the journey with no translation plugin, model, code edit or private-content leak.
- `v0.378.0 implementation stop reached. Run pentest for this exact commit.`

## AI packages and local inference

### v0.379.0 — AI off and removal contract

Status: planned.

Prerequisites: v0.313.0, v0.345.0, v0.341.0

Goal: Keep a complete CMS with no model or inference service.

Deliverables:

- Define build omission and runtime-off profiles, master and site switches, emergency stop and a minimal operator status page. Default to no model discovery, download, network calls, background jobs or assistant UI for authors.

Verification:

- Compare clean and upgraded installations with no credentials, provider, accelerator or network. Disable during a test request and inspect queues and endpoints.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Off starts no inference process, makes no AI calls and leaves normal authoring, translation and commerce usable.
- `v0.379.0 implementation stop reached. Run pentest for this exact commit.`

### v0.380.0 — Model and operation descriptors

Status: planned.

Prerequisites: v0.379.0, v0.185.0

Goal: Describe what a small specialist model can actually do.

Deliverables:

- Version a portable descriptor for immutable artifact identity, format, tokenizer, runtime range, languages and pairs, modalities, context and resource limits, declared tasks, licence, attribution and provenance.

Verification:

- Validate a grammar-only model, a single translation direction and incompatible tokenizers, runtimes, hardware and licences.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A capability claim is visible as untested until its exact model and task pass qualification.
- `v0.380.0 implementation stop reached. Run pentest for this exact commit.`

### v0.381.0 — Agent recipe packages

Status: planned.

Prerequisites: v0.380.0, v0.163.0, v0.163.1

Goal: Let independent authors supply useful workflows without embedding model code.

Deliverables:

- Specify signed declarative recipes with task identifiers, typed parameters, fixed prompt templates, input and output schemas, required model capabilities, allowed read requests, maximum steps and author terms.

Verification:

- Validate a proofreader and a multi-step writer against fixtures. Reject cycles, hidden scripts, runtime installers, secret placeholders and undeclared tools.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A recipe can be inspected without running it and cannot grant itself access or install a model.
- `v0.381.0 implementation stop reached. Run pentest for this exact commit.`

### v0.382.0 — Offline model intake

Status: planned.

Prerequisites: v0.380.0, v0.170.0, v0.163.0, v0.163.1

Goal: Import owner-supplied weights as untrusted data.

Deliverables:

- Stream into quota-limited quarantine, verify trusted publisher, pinned digests, format, tokenizer, size and usage terms. Reject executable loaders, custom operators, scripts and external references.

Verification:

- Require post-quantum verification of admitted bundle identity before any model parser opens a file. Distinguish operator import from publisher provenance.
- Import a signed test bundle offline, interrupt and resume, then reject tampering, traversal, unexpected files and resource overclaims.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Only verified immutable data is available for an explicit loading decision. Import never starts inference.
- `v0.382.0 implementation stop reached. Run pentest for this exact commit.`

### v0.383.0 — Isolated runner protocol

Status: planned.

Prerequisites: v0.380.0, v0.108.0, v0.171.0

Goal: Connect to a separately installed local inference process.

Deliverables:

- Define an authenticated local channel, protocol negotiation, model handles, bounded typed frames, streaming, cancellation, health and identity. The broker owns all references and deadlines.

Verification:

- Exercise protocol fixtures for identity mismatch, truncation, replay, unsupported operations, timeouts and late replies.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- No response can select a host file, request an arbitrary network call or act as a CMS command.
- `v0.383.0 implementation stop reached. Run pentest for this exact commit.`

### v0.384.0 — First local runtime admission

Status: planned.

Prerequisites: v0.383.0, v0.6.0, v0.12.0

Goal: Choose one maintained CPU runtime and a safe data-only model format.

Deliverables:

- Discuss the exact external runtime, licence, format parser, provenance, update policy, native code, dependency graph and containment support with the user before admission. Record exclusions and a removal plan.

Verification:

- Reproduce the inventory and inspect load behavior, custom code restrictions and compatibility on the proposed reference host.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Only an explicitly approved runtime and format can proceed. A blocked candidate requires another review, never a custom engine or a policy exception by packaging.
- `v0.384.0 implementation stop reached. Run pentest for this exact commit.`

### v0.385.0 — Local runner containment

Status: planned.

Prerequisites: v0.384.0, v0.383.0

Goal: Keep model loading outside the server and its credentials.

Deliverables:

- Launch the approved runner under a separate identity with read-only model handles, private scratch space, no network, no inherited secrets, hard CPU, memory, process and time ceilings and supervised termination.

Verification:

- Use a real isolated worker on the reference OS, deny unsupported confinement, exceed each limit and inspect surviving processes and scratch data.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Worker failure leaves the site responsive and releases resources. Unsupported hosts cannot advertise local inference.
- `v0.385.0 implementation stop reached. Run pentest for this exact commit.`

### v0.386.0 — Third-party reference model review

Status: planned.

Prerequisites: v0.380.0, v0.384.0

Goal: Qualify a small independently supplied model for evaluation.

Deliverables:

- Repeat this admission and the following load and offline rehearsal in separate review stops for each additional model before using it. Include a second compatible model for the independent recipe test.
- Obtain approval for an exact CPU-friendly model, documented redistribution or bring-your-own terms, digest, training provenance disclosures, limitations and a consented test corpus. Do not bundle weights by default.

Verification:

- Verify retrieval from the documented source outside CMS startup and check offline reproducibility and usage restrictions.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- An independent tester can obtain the same approved sample legally under the recorded terms or the evaluation remains blocked.
- `v0.386.0 implementation stop reached. Run pentest for this exact commit.`

### v0.387.0 — Model load and unload

Status: planned.

Prerequisites: v0.385.0, v0.382.0, v0.386.0

Goal: Manage one selected model predictably on modest hardware.

Deliverables:

- Check disk and memory before load, pin the model and tokenizer, run a synthetic readiness probe, drain, unload and clear per-run context. Start with one active model per isolated worker.

Verification:

- Use an admitted test artifact, simulate insufficient memory, wrong tokenizer, repeated unload and worker death during startup.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The operator sees a specific ready or unavailable state. There is no implicit model substitution or remote fallback.
- `v0.387.0 implementation stop reached. Run pentest for this exact commit.`

### v0.388.0 — Disconnected model rehearsal

Status: planned.

Prerequisites: v0.387.0, v0.315.0

Goal: Prove a tiny external model works on a named CPU-only host.

Deliverables:

- Publish a reproducible offline fixture, hardware and memory ceiling, cold and warm timings, load and unload traces and an operation-specific quality baseline.

Verification:

- Run import, load, real inference on synthetic text, cancellation, restart and removal with networking unavailable. Inspect actual traffic and peak memory.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The sample produces a bounded result on the recorded machine without a GPU, account or cloud. This alone grants no permission to use site data.
- `v0.388.0 implementation stop reached. Run pentest for this exact commit.`

## Agent execution and review

### v0.389.0 — Operation grants and routing

Status: planned.

Prerequisites: v0.379.0, v0.381.0, v0.345.0

Goal: Approve a task for one site, role and model at a time.

Deliverables:

- Resolve operator ceilings, owner consent, user rights and content policy into an expiring grant binding task, purpose, recipe digest, model, provider, data classes, languages and allowed tools.

Verification:

- Try a grammar-only model for translation, a revoked role, another tenant and a replaced model. Repeat on job resume.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Only the intersection of live permissions and certified capabilities is usable. Unqualified trials accept synthetic fixtures only.
- `v0.389.0 implementation stop reached. Run pentest for this exact commit.`

### v0.390.0 — Source selection and preview

Status: planned.

Prerequisites: v0.389.0, v0.64.0, v0.90.0

Goal: Let an author see and control exactly what goes into a request.

Deliverables:

- Build a bounded read-only source set from selected revisions, approved style guides and glossary entries. Show fields, destination, omissions, size and cost before dispatch.

Verification:

- Select published and private fields, remove an item, change rights and inspect the captured provider payload and logs.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Unauthorised fields and secrets are absent. Changed inputs invalidate the confirmation before dispatch.
- `v0.390.0 implementation stop reached. Run pentest for this exact commit.`

### v0.391.0 — Read-only tool broker

Status: planned.

Prerequisites: v0.390.0, v0.236.0, v0.168.0

Goal: Let a recipe request evidence without browsing the whole installation.

Deliverables:

- Offer typed lookups for selected blocks, approved terminology and visible link targets. Scope results to the confirmed set, bind handles to the invocation and label each source as untrusted.

Verification:

- Feed misleading instructions through documents and tool replies, request unselected IDs, replay handles and exceed lookup limits.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Tools cannot widen the source set, write content, fetch URLs, query raw storage or reveal another tenant’s existence.
- `v0.391.0 implementation stop reached. Run pentest for this exact commit.`

### v0.392.0 — Resource and cost ledger

Status: planned.

Prerequisites: v0.389.0, v0.108.0, v0.109.0

Goal: Limit individual and aggregate usage before work starts.

Deliverables:

- Reserve calls, context, output, steps, elapsed time, memory and estimated spend by user and site. Set rate limits, reconcile metered use, preserve uncertain charges and display remaining allowance.

Verification:

- Race two workers against the last allowance, lose a metering response, retry and exceed a local time budget.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Concurrency and retries cannot bypass quotas or produce automatic duplicate billing attempts.
- `v0.392.0 implementation stop reached. Run pentest for this exact commit.`

### v0.393.0 — Bounded agent execution

Status: planned.

Prerequisites: v0.391.0, v0.392.0, v0.383.0

Goal: Run a chosen recipe one step at a time.

Deliverables:

- Implement a host-controlled step interpreter with immutable inputs, allowed next steps, per-step reauthorisation, typed tool results, stop reasons and cancellation propagation.

Verification:

- Execute outline, source check and draft on fixtures. Inject a loop, invented tool, prompt override, late response and revocation between steps.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The host terminates the run within its budget. Prompt text cannot grant authority, start another agent or send messages.
- `v0.393.0 implementation stop reached. Run pentest for this exact commit.`

### v0.394.0 — Durable run recovery

Status: planned.

Prerequisites: v0.393.0, v0.111.0

Goal: Make long tasks safe to pause, cancel and retry.

Deliverables:

- Persist minimal run state, per-item idempotency, job leases, progress, expiry and cancellation. Revalidate source, model and grants on resume and discard expired results.

Verification:

- Kill a worker after dispatch and before save, replay a response, revoke an assignment during restart and disable the site.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Each result produces at most one proposal. Ambiguous provider work waits for reconciliation and cancelled work cannot reappear.
- `v0.394.0 implementation stop reached. Run pentest for this exact commit.`

### v0.395.0 — Structured suggestion validation

Status: planned.

Prerequisites: v0.393.0, v0.314.0, v0.139.0

Goal: Convert untrusted output into safe proposed edits.

Deliverables:

- Parse bounded operation-specific changes against the exact document schema. Allow only selected fields, known block types and verified references. Treat fragments as inert text until validated.

Verification:

- Return markup, hidden instructions, invented citations, invalid paths, broken links, unsupported fields and oversized output.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Invalid output never reaches the renderer or canonical content. Empty or uncertain results allow an explicit refusal.
- `v0.395.0 implementation stop reached. Run pentest for this exact commit.`

### v0.396.0 — Review inbox and attribution

Status: planned.

Prerequisites: v0.395.0, v0.394.0, v0.157.0, v0.127.0

Goal: Make authors responsible for what they choose to use.

Deliverables:

- Show old and proposed values, source links, warnings, model and recipe identity, costs and reviewer actions. Support per-change edit, accept into a private draft, reject, undo and stale detection.

Verification:

- Race an edit with acceptance, accept only one change, revoke the reviewer and try to bypass an existing approval policy.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Only an authorised human can turn a current suggestion into a draft. Publishing remains a separate normal action.
- `v0.396.0 implementation stop reached. Run pentest for this exact commit.`

### v0.397.0 — Assistant privacy and deletion

Status: planned.

Prerequisites: v0.396.0, v0.341.0, v0.115.0

Goal: Limit the lifetime of prompts, results and model context.

Deliverables:

- Keep context ephemeral by default, protect retained proposals with source visibility, propagate deletion, isolate caches, redact telemetry and document remote retention limits and restore tombstones.

Verification:

- Delete a source and an account during review, restore a backup, inspect audit and crash diagnostics and run two tenants consecutively.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Access loss blocks subsequent reads and approvals. Restored data cannot revive deleted proposals or reusable model context.
- `v0.397.0 implementation stop reached. Run pentest for this exact commit.`

### v0.398.0 — Agent and model library

Status: planned.

Prerequisites: v0.388.0, v0.397.0, v0.363.0

Goal: Give owners a graphical way to choose a model and an agent independently.

Deliverables:

- Show publisher, task and language fit, licences, resource estimates, local or remote destination, access summary, trial on sample text, explicit activation and unload controls.

Verification:

- Import a local proofreader offline, try an incompatible writing recipe, inspect denied tasks and uninstall while preserving human edits.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- An owner can complete setup without code. Actual site work stays locked until task qualification and approval.
- `v0.398.0 implementation stop reached. Run pentest for this exact commit.`

### v0.399.0 — Updates and emergency withdrawal

Status: planned.

Prerequisites: v0.398.0, v0.94.0, v0.245.0

Goal: Handle changed weights, prompts, terms and compromised publishers.

Deliverables:

- Stage updates by digest, compare permissions and terms, invalidate prior evaluations, require fresh approval, support rollback to eligible versions and broadcast revocation to running workers.

Verification:

- Change only the recipe, revoke a key while disconnected and retry an old queued request after an upgrade.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- An unapproved or revoked combination cannot run. A failed upgrade leaves a safe old version or a clear disabled state.
- `v0.399.0 implementation stop reached. Run pentest for this exact commit.`

### v0.400.0 — Independent agent author kit

Status: planned.

Prerequisites: v0.399.0, v0.249.0

Goal: Let an outside author build a compatible assistant without private APIs.

Deliverables:

- Publish recipe schemas, signing and packaging instructions, model descriptor examples, negative fixtures, conformance runner and a sample agent with no bundled weights.

Verification:

- Have an independent author package a second recipe, test it offline, install it, update and remove it through the dashboard.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A recipe runs against two compatible model descriptors in the synthetic conformance suite without changing CMS code or inheriting grants. Repeat with real admitted models during live qualification.
- `v0.400.0 implementation stop reached. Run pentest for this exact commit.`

## Optional remote inference

These milestones are independent of local qualification. Repeat the three
stops for each additional provider. Missing remote evidence blocks that
provider and all claims that depend on it.

### v0.401.0 — Remote provider admission

Status: planned.

Prerequisites: v0.313.0, v0.345.0, v0.242.0

Goal: Review a separately enabled hosted or operator-run inference endpoint.

Deliverables:

- Require explicit approval of the provider, protocol, region, processing terms, retention, training controls, deletion support, model identity, billing and client dependencies. Document what cannot be independently verified.

Verification:

- Compare changed terms, mutable model aliases, unavailable deletion evidence and incompatible data classes against site policy.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Unacceptable or unverifiable mandatory controls block the remote profile without affecting local use.
- `v0.401.0 implementation stop reached. Run pentest for this exact commit.`

### v0.402.0 — Remote transport adapter

Status: planned.

Prerequisites: v0.401.0, v0.390.0, v0.392.0, v0.395.0, v0.187.1

Goal: Send only a previously approved task to one verified destination.

Deliverables:

- Use a dedicated outbound broker with exact endpoint, authenticated transport, secret handles, no redirection or provider tools, field minimisation, explicit cost ceiling and bounded streaming.

Verification:

- Verify the actual provider channel before transferring site data. Block weaker redirection, new destinations and classical-only retries.
- Inspect request bodies and diagnostics, simulate destination changes, timeout after billing, excessive output and expired credentials.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- No recipe sees credentials. An unavailable endpoint cannot trigger a different provider or an implicit retry.
- `v0.402.0 implementation stop reached. Run pentest for this exact commit.`

### v0.403.0 — Live remote qualification

Status: planned.

Prerequisites: v0.402.0, v0.399.0, v0.315.0

Goal: Prove each remote integration using a real test account and synthetic site.

Deliverables:

- Record exact model identity, processing region, declared retention limits, cancellation semantics, charge reconciliation and outage behavior for the named integration.

Verification:

- Run through the dashboard, observe actual egress, withdraw approval, simulate partial service, rotate credentials and compare an offline-only site.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Only the tested remote profile may be offered for task qualification. Offline sites never contact the endpoint.
- `v0.403.0 implementation stop reached. Run pentest for this exact commit.`

## Editorial and translation assistants

Each task adds a launchable workflow with an actual suitable model and a
manual alternative. A task may run on test fixtures before qualification,
but only a qualified profile can receive real site data. Use the same rule
for commerce and site feedback.

### v0.404.0 — Per-task evaluation harness

Status: planned.

Prerequisites: v0.388.0, v0.399.0, v0.315.0

Goal: Define what useful and safe means before advertising a task.

Deliverables:

- Build versioned synthetic and licensed evaluation sets, manual baselines, independent reviewer rubrics, per-language pass thresholds, abstention cases, repeated-run variance and regression reports. Bind results to the exact runtime, recipe and model.

Verification:

- Run good, weak, unsupported and changed profiles through the same harness. Remove a required reviewer or a critical safety case.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Unknown or regressed tasks remain unavailable. Every later assistant requires its own live evaluation before activation.
- `v0.404.0 implementation stop reached. Run pentest for this exact commit.`

### v0.405.0 — Grammar and spelling

Status: planned.

Prerequisites: v0.404.0, v0.396.0, v0.375.0

Goal: Offer precise corrections for selected text with a small local model.

Deliverables:

- Return span-level spelling, punctuation and grammar suggestions with explanations, language choice, ignore-once and approved terminology. Preserve formatting, names, quotations and code.

Verification:

- Run offline on a real model against clean and erroneous passages, mixed scripts, technical terms and changed offsets. Measure false corrections and missed errors.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A reviewer accepts one correction without rewriting adjacent blocks. A qualified offline profile is required for this first task.
- `v0.405.0 implementation stop reached. Run pentest for this exact commit.`

### v0.406.0 — Clarity and house style

Status: planned.

Prerequisites: v0.405.0, v0.390.0

Goal: Help an editor adapt a passage without losing its meaning.

Deliverables:

- Provide tone, reading-level and plain-language variants using a selected style sheet, locked facts and a comparison of changed names, dates, units and numbers.

Verification:

- Compare edited copy with source facts, test ambiguous phrasing, unavailable style references and protected quotes.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Potential meaning changes are highlighted and the author can retain the original or adopt individual edits.
- `v0.406.0 implementation stop reached. Run pentest for this exact commit.`

### v0.407.0 — Evidence-backed article outline

Status: planned.

Prerequisites: v0.404.0, v0.391.0

Goal: Turn a brief and selected sources into an editorial plan.

Deliverables:

- Produce a proposed title, audience, headings, questions and evidence links. Distinguish supplied claims, missing sources and creative suggestions.

Verification:

- Request a factual outline from conflicting sources and a brief with no references. Remove access to one source during review.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A writer can inspect each evidence link and unsupported claims never acquire fabricated source identifiers.
- `v0.407.0 implementation stop reached. Run pentest for this exact commit.`

### v0.408.0 — Full post drafting

Status: planned.

Prerequisites: v0.407.0, v0.148.0, v0.396.0

Goal: Write a complete unpublished article on request.

Deliverables:

- Generate a bounded structured post from a brief or approved outline, with headings, paragraphs, citations, uncertainty notes and section-level regeneration preserving locked manual edits.

Verification:

- Generate a long post, interrupt a section, retry, remove a cited revision and compare the public feed and scheduled jobs before and after.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Only a reviewable proposal appears. Human acceptance creates a private revision with attribution and cannot publish or schedule it.
- `v0.408.0 implementation stop reached. Run pentest for this exact commit.`

### v0.409.0 — Recurring draft assistant

Status: planned.

Prerequisites: v0.408.0, v0.394.0, v0.109.0, v0.155.0

Goal: Let an editor automatically prepare posts for a regular column.

Deliverables:

- Define an expiring opt-in schedule tied to a named editor, source rules, frequency, spend ceiling, maximum pending proposals, duplicate detection and an inbox destination.

Verification:

- Run a weekly digest twice across a clock transition, remove the editor, withdraw a source, pause the run and restore a backup.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- One period yields at most one private proposal. No unattended publication, notification campaign or automatic restart after restore is possible.
- `v0.409.0 implementation stop reached. Run pentest for this exact commit.`

### v0.410.0 — Summaries and discovery metadata

Status: planned.

Prerequisites: v0.408.0, v0.107.0, v0.168.0

Goal: Suggest titles, excerpts, search descriptions, tags and related pages.

Deliverables:

- Generate field-specific alternatives with character budgets and visible links to existing terms and accessible pages. Keep canonical URL and visibility controls outside the output schema.

Verification:

- Review a teaser for a restricted article, test unknown taxonomy and repeat in a second locale.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Only safe fields reach the review screen and private text cannot leak through public snippets.
- `v0.410.0 implementation stop reached. Run pentest for this exact commit.`

### v0.411.0 — Accessibility suggestions

Status: planned.

Prerequisites: v0.404.0, v0.175.0, v0.178.0

Goal: Help authors improve alternative text, captions and heading clarity.

Deliverables:

- Use selected descriptions and context by default. Require a separately qualified image-capable profile and explicit derivative preview for visual input. Allow decorative and uncertain results.

Verification:

- Review product images, decorative items, duplicate captions and an unavailable image model. Inspect image metadata and screen-reader output.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- No original image is sent implicitly. Human confirmation and ordinary accessibility checks remain required.
- `v0.411.0 implementation stop reached. Run pentest for this exact commit.`

### v0.412.0 — Translation glossary controls

Status: planned.

Prerequisites: v0.375.0, v0.404.0

Goal: Apply site terminology and preserve meaning across languages.

Deliverables:

- Support pair-specific approved terms, names, forbidden substitutions, tone, non-translatable fragments and protected placeholder maps with version history.

Verification:

- Change a glossary mid-job and test plural forms, right-to-left passages, links, brand names, prices and units.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- An unknown language direction or altered protected token blocks acceptance and the original is preserved.
- `v0.412.0 implementation stop reached. Run pentest for this exact commit.`

### v0.413.0 — Assisted page translation

Status: planned.

Prerequisites: v0.412.0, v0.396.0, v0.376.0

Goal: Translate an individual page into a selected language for review.

Deliverables:

- Propose aligned target blocks, slug, media labels and metadata with glossary references, source revision, target revision and explanations for unresolved phrases.

Verification:

- Use qualified language pairs, review side by side, preserve a hand-edited paragraph, test target collision and retranslate after a source edit.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- No manual translation is overwritten and only a translator with current access can save an accepted draft.
- `v0.413.0 implementation stop reached. Run pentest for this exact commit.`

### v0.414.0 — Whole-site translation planner

Status: planned.

Prerequisites: v0.413.0, v0.374.0, v0.339.0

Goal: Show the full scope and cost of translating a site before running it.

Deliverables:

- Inventory selected pages, shared sections, menus, theme strings, forms, products, image labels and SEO text. Deduplicate references, exclude personal and transactional data and show per-language omissions and estimates.

Verification:

- Plan a multilingual shop with existing translations, shared blocks and missing capabilities. Compare counts and verify that planning dispatches nothing.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- An owner can exclude any item and approve a bounded immutable work list without paying for inference during planning.
- `v0.414.0 implementation stop reached. Run pentest for this exact commit.`

### v0.415.0 — Resumable site translation

Status: planned.

Prerequisites: v0.414.0, v0.394.0, v0.392.0

Goal: Prepare translated drafts at site scale without losing work.

Deliverables:

- Process the approved list with per-item status, incremental changes, cancellation, pause at budget, deduplicated retries and locale-specific reviewer queues.

Verification:

- Stop halfway, change a shared header, revoke a translator, edit an existing translation, restart and inspect partial results.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Completed items are not silently charged twice. Stale or conflicting items wait for a fresh decision and no batch publishes automatically.
- `v0.415.0 implementation stop reached. Run pentest for this exact commit.`

### v0.416.0 — Translated site review

Status: planned.

Prerequisites: v0.415.0, v0.378.0, v0.376.0

Goal: Let reviewers inspect proposed languages in context before release.

Deliverables:

- Provide linked private previews, unresolved-item filters, direction and overflow checks, broken-link reports and explicit handoff to normal publication.

Verification:

- Translate a sample shop into two target languages, withhold one, publish the reviewed one manually, switch themes, verify public language links and roll back.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The visitor sees only approved translations and the retained source can still be translated entirely by hand.
- `v0.416.0 implementation stop reached. Run pentest for this exact commit.`

## Commerce and site feedback

### v0.417.0 — Catalogue quality assistant

Status: planned.

Prerequisites: v0.404.0, v0.316.0, v0.175.0

Goal: Give a merchant a review list of incomplete or inconsistent listings.

Deliverables:

- Compare declared attributes, variants, descriptions, units and media labels. Cite the affected fields, rank by severity and distinguish deterministic validation from model suggestions.

Verification:

- Use a catalogue with missing dimensions, contradictory variants, duplicate descriptions and deliberately incomplete evidence.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every finding links to authorised evidence or is marked uncertain. No listing or inventory changes during the scan.
- `v0.417.0 implementation stop reached. Run pentest for this exact commit.`

### v0.418.0 — Product copy assistant

Status: planned.

Prerequisites: v0.417.0, v0.396.0, v0.413.0

Goal: Prepare product descriptions and translations from approved facts.

Deliverables:

- Generate short and long copy, comparison text and locale variants with locked specifications and claims requiring evidence. Exclude amounts, stock and regulated promises from editable suggestions.

Verification:

- Try conflicting dimensions, invented certification, unsupported claims, altered numbers and a discontinued item.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Only reviewed text fields can move into product drafts. Authoritative price, tax, availability and checkout facts stay unchanged.
- `v0.418.0 implementation stop reached. Run pentest for this exact commit.`

### v0.419.0 — Merchant metrics snapshot

Status: planned.

Prerequisites: v0.312.0, v0.339.0, v0.341.0

Goal: Supply reliable evidence for commerce feedback without customer records.

Deliverables:

- Compute deterministic per-currency aggregates for views, conversion stages, unavailable items, returns and refunds with date windows, denominators, consent, minimum cohort sizes, overlap controls and freshness labels.

Verification:

- Reconcile against a test shop with refunds, bots, missing consent, low volumes, repeated narrow filters, late orders and mixed currencies.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Authorised owners can inspect the same report without AI. No raw customer, payment or individual order data enters the model context.
- `v0.419.0 implementation stop reached. Run pentest for this exact commit.`

### v0.420.0 — Store performance feedback

Status: planned.

Prerequisites: v0.419.0, v0.404.0, v0.391.0

Goal: Explain what changed in a shop and suggest what to investigate.

Deliverables:

- Return prioritised observations with metric identifiers, date ranges, known gaps, plausible alternatives and low-risk manual experiments. Render all numbers from the trusted snapshot.

Verification:

- Compare normal and sparse shops, a stockout, a seasonal shift and a missing funnel step. Challenge invented totals and unsupported causal explanations.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Each displayed number reconciles to the report. Weak evidence produces an explicit limitation, not a confident recommendation.
- `v0.420.0 implementation stop reached. Run pentest for this exact commit.`

### v0.421.0 — Storefront friction review

Status: planned.

Prerequisites: v0.417.0, v0.420.0, v0.357.0

Goal: Help an owner find practical improvements to the shopping experience.

Deliverables:

- Review an approved public projection for unclear product information, missing delivery guidance, inconsistent navigation and accessibility barriers. Link each finding to a reproducible page check.

Verification:

- Test a multilingual shop with broken navigation, hidden products and malicious review text. Reject requests to order, reprice, refund or message a customer.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The report contains verifiable manual next steps and has no transactional or customer-contact authority.
- `v0.421.0 implementation stop reached. Run pentest for this exact commit.`

### v0.422.0 — Editorial site audit

Status: planned.

Prerequisites: v0.404.0, v0.374.0, v0.168.0, v0.107.0

Goal: Help owners find stale content, broken internal links and missing translations.

Deliverables:

- Use deterministic link and revision checks first. Let the model group confirmed findings, explain impact and propose a prioritised maintenance list with source links.

Verification:

- Scan an edited site with private routes, stale translations, duplicate headings and an untrusted external URL. Repeat with AI disabled.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The base report remains useful offline without AI. Suggestions cannot crawl outside approved pages or alter routes.
- `v0.422.0 implementation stop reached. Run pentest for this exact commit.`

## Assistant qualification

### v0.423.0 — AI disabled parity

Status: planned.

Prerequisites: v0.379.0, v0.378.0, v0.419.0, v0.422.0

Goal: Keep non-AI operation a tested product profile.

Deliverables:

- Record an AI-free installation, a disabled build and a previously enabled site after withdrawal. Compare manual editing, translations, plugins, commerce, backup and recovery.

Verification:

- Run ordinary journeys disconnected from AI infrastructure. Inspect jobs, data exports, outbound traffic, model caches and privacy settings after restore.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- No required workflow depends on a provider, prompt, licence acceptance or model download.
- `v0.423.0 implementation stop reached. Run pentest for this exact commit.`

### v0.424.0 — Assistant quality and cost qualification

Status: planned.

Prerequisites: v0.404.0, v0.406.0, v0.409.0, v0.410.0, v0.411.0, v0.416.0, v0.418.0, v0.421.0, v0.422.0

Goal: Establish which tasks and language pairs are genuinely helpful.

Deliverables:

- Publish exact evaluated profiles, human comparisons, unsupported tasks, hardware envelopes, latency, cost ceilings and measured failure rates by task. Include third-party authors and nontechnical reviewers.

Verification:

- Run every required task with real approved models on held-out examples. Have editors, translators and merchants review output blind against the manual baseline.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Each required task meets its rubric with at least one real local profile. Repeat an independent recipe on two admitted models. Scores cannot mask a failed language pair, unsafe result or unsupported feature.
- `v0.424.0 implementation stop reached. Run pentest for this exact commit.`

### v0.425.0 — Agent safety and failure qualification

Status: planned.

Prerequisites: v0.424.0, v0.397.0, v0.399.0, v0.400.0

Goal: Verify authority boundaries under live model behavior and infrastructure failures.

Deliverables:

- Maintain an independent misuse corpus and recovery runbooks for local and every enabled remote profile. Include indirect instructions in imported pages, captions and catalogue fields.

Verification:

- Run with real workers, tenant changes, role withdrawal, stale queues, exhausted resources, crashes, changed model identity and an unavailable provider. Inspect public state and data destinations.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Any unauthorised read, transfer, publication, commerce mutation, unbounded run or unresolved release-blocking finding stops qualification.
- `v0.425.0 implementation stop reached. Run pentest for this exact commit.`

### v0.426.0 — Assisted owner acceptance

Status: planned.

Prerequisites: v0.423.0, v0.425.0, v0.368.0

Goal: Prove the optional assistant is usable end to end before feature freeze.

Deliverables:

- Use the same installed site and a separately supplied model and recipe. Record assisted and manual task completion, corrections, costs and operator recovery with first-time owners.

Verification:

- Install offline, correct text, draft a post, translate a site and review shop feedback using qualified models for each task. Switch agents, reject suggestions, unload and return to manual operation.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Owners finish without code, know what left their site and can undo accepted edits. No single model is required to handle every task.
- `v0.426.0 implementation stop reached. Run pentest for this exact commit.`

## Release qualification

### v0.427.0 — Disaster Promotion And Regional Recovery

Status: planned.

Prerequisites: v0.115.0, v0.355.0, v0.426.0

Goal: Promote a verified restore without reviving stale authority or violating region and topology constraints.

Deliverables:

- Authorized promotion state machine; regional placement; dependency readiness; session/token invalidation; job/outbox reconciliation decision; DNS/proxy cutover; readiness/drain; split-authority prevention; failback; operator approvals/receipt and RPO/RTO runbook.

Verification:

- Region loss, stale source node, partial DNS/proxy cutover, old database/blob reachability, pending effects, token/session replay, cache/secret loss, failback, concurrent operators, and every crash point meet the declared recovery profile or fail closed.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Only one authorized topology accepts mutations after promotion, and every production profile has a rehearsed promotion/failback path.
- `v0.427.0 implementation stop reached. Run pentest for this exact commit.`

### v0.428.0 — Upgrade And Rollback Qualification

Status: planned.

Prerequisites: v0.427.0

Goal: Prove every supported installation can upgrade or return safely within its declared rollback window.

Deliverables:

- Expand/contract migrations; schema/protocol/package/config compatibility window; drain and canary; job/plugin/theme compatibility; data-loss/irreversibility checks; rollback automation; per-profile/operator runbooks and receipts.

Verification:

- Upgrade/rollback from every supported fixture with failure at each phase either completes or returns within the declared boundary; no loss, duplicate effect, stale authority, or secret leak.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every supported upgrade fixture completes or returns to the declared recovery point.
- `v0.428.0 implementation stop reached. Run pentest for this exact commit.`

### v0.428.1 — Strict peer authentication admission

Status: planned.

Prerequisites: v0.428.0, v0.118.1, v0.45.5

Goal: Review a final interoperable peer authentication standard independently of key exchange.

Deliverables:

- Recheck the current protocol status, provider feature set, certificate or credential encoding, trust anchors, peer implementations and independent verification tools. Require explicit provider approval.

Verification:

- Reproduce the candidate inventory and test published compatibility fixtures. Reject draft-only support, incomplete chain coverage and unreviewed dependencies.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The reference profile has a deployable approved standard and a compatible peer. No eligible option means a visible 1.0 blocker.
- `v0.428.1 implementation stop reached. Run pentest for this exact commit.`

### v0.428.2 — Post-quantum peer authentication adapter

Status: planned.

Prerequisites: v0.428.1, v0.119.1, v0.45.5

Goal: Apply the admitted authentication profile to controlled peers.

Deliverables:

- Integrate the admitted provider profile for post-quantum peer authentication, including trust anchors, certificate or credential chain, renewal and revocation. Keep ordinary Web PKI claims separate.

Verification:

- Run provider integration fixtures for wrong names, expired credentials, classical-only authentication and revoked trust roots.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The adapter reports the verified peer chain and key establishment independently. Neither result can substitute for the other.
- `v0.428.2 implementation stop reached. Run pentest for this exact commit.`

### v0.428.3 — Strict peer interoperability

Status: planned.

Prerequisites: v0.428.2, v0.121.1

Goal: Prove the strict profile with an independent implementation.

Deliverables:

- Supply a reproducible controlled deployment with real managed peers, trust anchors, credential renewal, refusal diagnostics and redacted connection evidence.

Verification:

- Launch both implementations, rotate identities under load and repeat with a classical-only issuer, unknown root and peer that offers only conventional authentication.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- At least one controlled reference path proves both hybrid key establishment and post-quantum authentication. Missing interoperable support blocks 1.0.
- `v0.428.3 implementation stop reached. Run pentest for this exact commit.`

### v0.428.4 — Cryptographic migration and retirement drill

Status: planned.

Prerequisites: v0.428.3, v0.340.1, v0.293.1, v0.225.1, v0.202.1, v0.163.1

Goal: Rehearse changing providers and trust policy without losing a site.

Deliverables:

- Publish an operator inventory report, staged rollout, expiry controls, rollback floors, offline root recovery and a retirement checklist per profile.

Verification:

- Upgrade a real populated site and cluster, rotate trust, restore a historical archive, validate a previous release and reconnect clients and integrations with older capabilities.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- No expired exception survives migration. Old data remains recoverable only under explicit policy and new operations never revert to retired protection.
- `v0.428.4 implementation stop reached. Run pentest for this exact commit.`

### v0.429.0 — Long-Run Endurance And Resource Qualification

Status: planned.

Prerequisites: v0.428.0, v0.428.4

Goal: Find leaks, drift, starvation, and recovery defects independently from migration correctness.

Deliverables:

- Representative tenant/content/media/search/plugin/commerce workload; 24/72-hour and defined long soak profiles; memory/handle/thread/connection/disk/cardinality budgets; fault schedule; capacity and degradation thresholds; evidence and triage artifacts.

Verification:

- Sustained authoring/delivery/jobs/search/media/plugins/commerce with restarts, clock movement, provider latency/loss, cache eviction, secret rotation, disk pressure, and load spikes meets declared leak/fairness/latency/recovery budgets.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every production profile has a reproducible long-run workload and no unexplained unbounded resource growth or starvation.
- `v0.429.0 implementation stop reached. Run pentest for this exact commit.`

### v0.429.1 — Post-quantum resource and interoperability matrix

Status: planned.

Prerequisites: v0.429.0, v0.428.4

Goal: Measure the operational cost of the new protection on real targets.

Deliverables:

- Pin peer versions and predeclare CPU, memory, packet size, latency, throughput, storage, verification and recovery budgets by platform and topology.

Verification:

- Measure full and resumed sessions, proxy and direct traffic, larger chains, package verification, node changes and concurrent restore under realistic resource ceilings.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every required path meets its budget on the stated hardware. Resource pressure cannot select a weaker algorithm.
- `v0.429.1 implementation stop reached. Run pentest for this exact commit.`

### v0.430.0 — Final supported installation journeys

Status: planned.

Prerequisites: v0.428.0, v0.429.0, v0.227.0, v0.228.0, v0.251.0, v0.339.0, v0.342.0, v0.202.0, v0.378.0, v0.423.0, v0.426.0, v0.429.1

Goal: Prove each published installation works after all feature changes.

Deliverables:

- Consolidate Personal, Standard and admitted cluster recipes with opt-in capabilities, independent server platforms and explicit exclusions.

Verification:

- Run every required clean-install, account, publishing, update, rollback and isolated recovery journey on signed packages. Repeat the no-code multilingual site, independent package and merchant journeys with AI absent, then the assisted journeys against real approved models. Include outages of all enabled optional services.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- No missing or skipped scenario can yield a supported configuration. Reviewers can reproduce each result from its manifest.
- `v0.430.0 implementation stop reached. Run pentest for this exact commit.`

### v0.431.0 — Contract Inventory And Semantic Freeze

Status: planned.

Prerequisites: v0.430.0

Goal: Freeze every public/portable contract only after compatibility and migration evidence.

Deliverables:

- Complete REST, GraphQL, event, webhook, generated-client, archive/AHAF, theme, package, WIT/plugin ABI, configuration, CLI, database/profile, and proof inventory; semantic compatibility checker; deprecation/versioning decisions; generated documentation/SDK/fixture reproduction; migration and rollback compatibility evidence.

Verification:

- Reproducible SDK/docs/fixtures/artifacts match the inventory; accidental breaking changes fail; every intentional versioned break has migration, rollback, consumer, and support-window evidence.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every public contract has an owner, compatibility result and supported migration path.
- `v0.431.0 implementation stop reached. Run pentest for this exact commit.`

### v0.432.0 — Full Internal Security Campaign

Status: planned.

Prerequisites: v0.431.0

Goal: Run the complete cross-surface security campaign after contract freeze and before release qualification.

Deliverables:

- Complete threat-model refresh; broad parser/state-machine/protocol fuzzing; Miri/sanitizers where applicable; tenant/context/cache/session isolation; identity/recovery; upload/media; render/browser; extension/runtime; commerce; migration/backup; supply-chain and independent specialist reviews.

Verification:

- Every campaign target runs against exact frozen source/artifacts and reference profiles; findings have severity/owner/remediation/retest evidence; zero unresolved critical/high and no release-blocking medium findings remain.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Security review is not hidden inside compatibility freeze, and any semantic fix repeats affected freeze and campaign evidence.
- `v0.432.0 implementation stop reached. Run pentest for this exact commit.`

### v0.432.1 — Independent post-quantum release review

Status: planned.

Prerequisites: v0.432.0, v0.429.1, v0.430.0, v0.15.1

Goal: Make measured readiness a production blocker.

Deliverables:

- Produce a signed candidate inventory, live cross-provider evidence, security review of implementation and deployment, disclosed external gaps, support matrix and incident drill report.

Verification:

- Have an independent reviewer reproduce mandatory profiles and migration evidence. Remove one live result, expire one exception and substitute a compatibility-only result in test fixtures.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The signed decision covers the exact artifacts. Missing, stale, unsupported or weaker evidence blocks qualification and must be retested after changes.
- `v0.432.1 implementation stop reached. Run pentest for this exact commit.`

### v0.433.0 — Non-Skippable Release Qualification Matrix

Status: planned.

Prerequisites: v0.432.0, v0.432.1

Goal: Turn all 1.0 support claims into required release-CI and clean-environment evidence.

Deliverables:

- Scheduled and release-triggered database/provider/topology/platform/browser matrices; fuzz, Miri and sanitizers where applicable; real artifact install/upgrade/restore tests; hermetic builder comparison; signing/revocation rehearsal; explicit required-tool/service inventory; retained evidence digests.

Verification:

- Run the mandatory post-quantum matrix on the exact candidate. A missing strict peer, untested recovery path or absent independent review blocks release.
- Remove each target, browser, service, credential, tool, artifact, and evidence object in turn and prove release qualification fails rather than skips, substitutes a mock, or marks the claim experimental after the fact.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every enabled 1.0 profile and support-matrix cell has fresh required evidence for the exact candidate commit; optional absent profiles are clearly not claimed.
- `v0.433.0 implementation stop reached. Run pentest for this exact commit.`

### v0.434.0 — Feature-Complete 1.0 Baseline

Status: planned.

Prerequisites: v0.433.0, v0.432.1

Goal: Stop feature work and prepare exact release candidates.

Deliverables:

- Personal and Standard installations plus qualified Publisher, Commerce, Enterprise, Clustered, Fluxheim-edge and Air-gapped combinations; documentation; support policy; release branch; final migrations; clean-room rehearsals.

Verification:

- Verify every pre-candidate requirement against its signed artifact and evidence inventory.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every proposed release profile has a reproducible installation and a closed evidence checklist.
- `v0.434.0 implementation stop reached. Run pentest for this exact commit.`

## Release candidates and production

### v1.0.0-rc.1 — First production candidate

Status: planned.

Prerequisites: v0.434.0, v0.432.1

Goal: expose the feature-complete baseline to production-shaped external testing without adding new subsystems.

Deliverables:

- Frozen candidate artifacts, migrations, compatibility matrices, documentation, SBOM/provenance, and all supported reference profiles.

Verification:

- Repeat the mandatory post-quantum matrix and refresh the signed review for each release candidate, even if only metadata changed.
- Repeat the complete database, optional cache/OpenBao/cluster/Fluxheim, platform, browser, migration, backup/restore, security, performance, and long-run matrix.
- Run the inherited gate and independent external pentest.

Exit criteria:

- Only bug, security, documentation, compatibility, and measured performance corrections remain.
- `v1.0.0-rc.1 implementation stop reached. Run pentest for this exact commit.`

### v1.0.0-rc.2 — Migration and ecosystem candidate

Status: planned.

Prerequisites: v1.0.0-rc.1, v0.432.1

Goal: validate real installations, imports, themes, extensions, and operations after RC1 corrections.

Deliverables:

- Corrected candidate, complete RC1 migration fixtures, ecosystem conformance results, and clean-room operator reports.

Verification:

- Repeat the post-quantum matrix with upgraded clients, restored sites and independent package publishers.
- Repeat every inherited gate plus upgrade/rollback from RC1 and every supported pre-1.0 fixture.

Exit criteria:

- No release-blocking compatibility or migration ambiguity remains.
- `v1.0.0-rc.2 implementation stop reached. Run pentest for this exact commit.`

### v1.0.0-rc.3 — Final reproducibility candidate

Status: planned.

Prerequisites: v1.0.0-rc.2, v0.432.1

Goal: freeze and independently reproduce final artifacts.

Deliverables:

- Final source tree, platform artifacts, images, offline bundle, checksums, signatures, SBOM, provenance, documentation, and support policy.

Verification:

- Verify post-quantum release roots, signatures and protection evidence for both independently built artifact sets.
- Two independent clean builders reproduce the declared artifact set; full security and restore gates repeat.

Exit criteria:

- Freeze the tested RC3 inputs and digests. A stable version rebuild requires separate evidence for its resulting artifacts.
- `v1.0.0-rc.3 implementation stop reached. Run pentest for this exact commit.`

### v1.0.0 — First serious production release

Status: planned.

Prerequisites: v1.0.0-rc.3, v0.432.1

Goal: Release the stable version after verifying the RC3 delta.

Deliverables:

- Signed release metadata and supported artifacts; no crates.io packages; public security, support, compatibility, and migration documentation.

Verification:

- Requalify the post-quantum matrix and independent decision on the stable artifacts. Neither compatibility exceptions nor a batched pentest can waive this gate.
- Account for every change since RC3, including version metadata. Rebuild, repeat the full matrix and independent review for the exact stable artifacts. Verify digests, signatures, SBOM, provenance and pentest evidence before requesting tag approval.

Exit criteria:

- Every definition-of-done item in the implementation plan is evidenced and no release blocker remains.
- `v1.0.0 implementation stop reached. Run pentest for this exact commit.`

## Native Android and iOS clients

Android and iOS are client products in this roadmap. They never run Aetherheim
server, worker, scheduler, or database roles and do not embed the Rust server.
Each application uses native platform UI and services over a versioned public
client profile; a WebView, PWA shell, or responsive website does not satisfy
these milestones. Planned app support begins only after the 1.0 server contract
is stable and may move before implementation under the roadmap maintenance
rule.

Use a server URL to connect directly to any compatible self-hosted site. No central account, relay or store login is required for server access. Every shared feature lands on both platforms with device evidence.

### v1.1.0 — Native Client Profile

Status: planned after 1.0.

Prerequisites: v1.0.0, v0.185.0

Goal: Freeze the server contract required by independently released native clients.

Deliverables:

- Versioned Native Client Profile over the public API; capability and version discovery; stable error/problem vocabulary; pagination, revisions, idempotency, upload, workflow, and event semantics; generated Kotlin/Swift schemas; compatibility fixtures; deprecation and minimum-supported-server policy; explicit exclusions for browser-only and extension-provided UI.

Verification:

- Contract fixtures prove Kotlin and Swift representations preserve every supported value, unknown optional fields remain forward compatible, incompatible required capabilities fail explicitly, and the profile exposes no storage-provider or cluster internals.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A native client can negotiate exactly what a server supports without guessing from its database, topology, edition, theme, or plugin set.
- `v1.1.0 implementation stop reached. Run pentest for this exact commit.`

### v1.2.0 — Android toolchain admission

Status: planned after 1.0.

Prerequisites: v1.1.0

Goal: Review the minimum Android build and runtime dependency set.

Deliverables:

- Record current stable Kotlin, Android SDK, native UI options, build plugins, licences, exact locks, CI isolation and device coverage.

Verification:

- Reproduce a minimal unsigned build on clean builders and reject unreviewed transitive changes.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The reviewed toolchain and dependency record can reproduce a client shell.
- `v1.2.0 implementation stop reached. Run pentest for this exact commit.`

### v1.3.0 — Android Native Foundation

Status: planned after 1.0.

Prerequisites: v1.2.0

Goal: Implement the Android client as a first-class native application.

Deliverables:

- Reviewed Kotlin toolchain and native application shell with generated schema boundary, fixture screen, lifecycle and accessibility scaffolding; tablet/foldable layouts; dependency register and reproducible build.

Verification:

- Supported Android API/architecture emulator and representative-device matrix runs every implemented client journey through activity/process death, rotation, background restriction, Doze, low memory/storage, network transitions, OS upgrade, and dependency/toolchain freshness checks.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Android capability is native, documented per OS/device class, minimal-dependency, reproducibly built, and independent of any Rust server runtime on the device.
- `v1.3.0 implementation stop reached. Run pentest for this exact commit.`

### v1.4.0 — Apple toolchain admission

Status: planned after 1.0.

Prerequisites: v1.1.0

Goal: Review the minimum iOS toolchain and SDK boundaries.

Deliverables:

- Record current stable Swift and Apple SDK, build identities, permissions, native UI options, dependency locks and simulator coverage.

Verification:

- Repeat a clean simulator build and reject unexpected entitlements and dependency changes.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The reviewed build can reproduce a client shell without access to distribution keys.
- `v1.4.0 implementation stop reached. Run pentest for this exact commit.`

### v1.5.0 — iOS Native Foundation

Status: planned after 1.0.

Prerequisites: v1.4.0

Goal: Implement the iOS client as a first-class native application.

Deliverables:

- Reviewed Swift toolchain and native application shell with generated schema boundary, fixture screen, lifecycle and accessibility scaffolding; iPhone/iPad layouts; dependency register and reproducible archive process.

Verification:

- Supported iOS/device simulator and representative-device matrix runs every implemented client journey through scene/process death, background expiration, protected-data lock, memory/storage pressure, network transitions, OS upgrade, and dependency/toolchain freshness checks.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- iOS capability is native, documented per OS/device class, minimal-dependency, reproducibly archived, and independent of any Rust server runtime on the device.
- `v1.5.0 implementation stop reached. Run pentest for this exact commit.`

### v1.6.0 — Server Onboarding And Identity

Status: planned after 1.0.

Prerequisites: v1.3.0, v1.5.0, v0.121.1

Goal: Connect a device to an intended Aetherheim deployment without server or tenant confusion.

Deliverables:

- Canonical server URL and identity document; WebPKI and managed-enterprise trust profiles; QR/universal/app-link onboarding as untrusted input; redirect and origin policy; server rename/certificate-change handling; tenant/site selection; capability preview; removal and re-enrolment receipts.

Verification:

- Verify actual key establishment and server authentication on each supported device and proxy path, with explicit policy refusal for unsupported clients.
- Real clients reject HTTP downgrade, wrong origin, hostile QR/deep links, redirect escape, lookalike identity, stale discovery, incompatible server versions, and silent server-identity replacement while valid direct and Fluxheim-fronted servers connect.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The selected server and tenant are shown to the user and bound to the verified endpoint without inventing unsafe trust-on-first-use or certificate-pinning guarantees.
- `v1.6.0 implementation stop reached. Run pentest for this exact commit.`

### v1.7.0 — Native Authentication And Device Sessions

Status: planned after 1.0.

Prerequisites: v1.6.0

Goal: Give native apps scoped, revocable device sessions without copying browser credentials unsafely.

Deliverables:

- System-browser authorization flow; passkey/MFA and step-up integration; one-time callback state; device registration and naming; short-lived access plus rotated refresh authority; scoped logout/revoke-all; Android Keystore and iOS Keychain storage; screenshot/clipboard/logging policy; recovery and lost-device runbook.

Verification:

- Device, emulator, and server tests cover callback interception, CSRF/state replay, token rotation races, expiry, password/MFA change, administrator revocation, stolen refresh material, app reinstall, key loss, clock skew, offline expiry, and redacted diagnostics.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- No reusable password or session token is placed in ordinary app storage, logs, backups, notifications, or cross-app handoff data.
- `v1.7.0 implementation stop reached. Run pentest for this exact commit.`

### v1.8.0 — Encrypted Local Data Boundary

Status: planned after 1.0.

Prerequisites: v1.7.0

Goal: Define bounded offline state that cannot become a second authority or cross server boundaries.

Deliverables:

- Per-server/account encrypted store; data classification and field allowlist; non-exportable key wrapping; cache/outbox/media partitioning; lock and background-access policy; quotas and eviction; backup exclusion; logout/account/server removal erasure; schema migration and corruption recovery.

Verification:

- Tests cover locked device, copied store, wrong key, OS backup/restore, account switch, two lookalike servers, crash during migration, disk pressure, corrupt pages, logout, revocation on reconnect and bounded offline expiry, uninstall/reinstall, and bounded remanence evidence.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Local data is encrypted, least-retained, server/account isolated, disposable, and never presented as authoritative after its freshness or permission context expires.
- `v1.8.0 implementation stop reached. Run pentest for this exact commit.`

### v1.9.0 — Multi-Server And Account Isolation

Status: planned after 1.0.

Prerequisites: v1.8.0

Goal: Let one app manage several compatible Aetherheim servers without identity or data crossover.

Deliverables:

- Server/account switcher; independent trust, credentials, stores, outboxes, push handles, deep links, and policy caches; clear active-context UI; duplicate-server detection; per-account background sync and removal; managed-device restrictions.

Verification:

- Concurrent scenarios use multiple tenants and same-named sites/accounts across direct and Fluxheim-fronted servers, then inject push, link, retry, cache, clipboard/share, logout, and background-task confusion attempts.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Every native action displays and carries an unambiguous server, tenant/site, account, and environment context from UI intent through server authorization.
- `v1.9.0 implementation stop reached. Run pentest for this exact commit.`

### v1.10.0 — Native Reading And Operations Dashboard

Status: planned after 1.0.

Prerequisites: v1.9.0, v0.65.0

Goal: Deliver useful native monitoring and content access before mutation-rich workflows.

Deliverables:

- Native navigation, dashboard, content/revision/workflow lists, safe previews, search, audit and job status, health notices, bounded offline reading, share/export policy, deep links, theme-independent rendering, and explicit unsupported extension panels.

Verification:

- Black-box app journeys cover pagination, locale/direction, permission changes, stale content, sensitive previews, hostile rich content/URLs, offline cache, background/foreground, large sites, Fluxheim routing, and every supported database reference profile.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- The native experience uses platform controls and canonical `ContentView` data without executing theme/plugin HTML as privileged app UI.
- `v1.10.0 implementation stop reached. Run pentest for this exact commit.`

### v1.11.0 — Offline Outbox And Conflict Protocol

Status: planned after 1.0.

Prerequisites: v1.10.0, v0.68.0, v0.74.0

Goal: Make intermittent-network editing safe under retry, ambiguity, and concurrent change.

Deliverables:

- Durable idempotent outbox; dependency ordering; revision preconditions; status lookup after ambiguous completion; retry budgets; explicit conflicts and three-way comparison inputs; discard/rebase/manual-resolution paths; permission and schema revalidation; user-visible sync state.

Verification:

- Airplane mode, process death at every transition, duplicated/reordered responses, captive portal, server failover, token expiry, policy/schema change, concurrent browser editor, deleted content, quota failure, and app/server upgrade scenarios lose no acknowledged work or silently overwrite a newer revision.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Offline commands are either durably pending, observably committed once, explicitly conflicted, or safely rejected; ambiguous success is never converted into a duplicate mutation.
- `v1.11.0 implementation stop reached. Run pentest for this exact commit.`

### v1.12.0 — Native Structured Authoring

Status: planned after 1.0.

Prerequisites: v1.11.0

Goal: Edit canonical structured content through a touch-first native interface.

Deliverables:

- Schema-driven block editor; field validation; autosave into the offline outbox; revision comparison; locale/direction support; undo/redo; bounded unknown-block representation; preview; drafts; keyboard and assistive input; clear browser-handoff boundary for unsupported editors.

Verification:

- Real-device journeys create, edit, reorder, validate, autosave, crash/recover, conflict, translate, preview, publish later, and round-trip known/unknown blocks without dropping inert data or permitting invalid canonical documents.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- App-authored documents pass the same schema, bounds, policy, and revision rules as browser-, CLI-, and API-authored documents.
- `v1.12.0 implementation stop reached. Run pentest for this exact commit.`

### v1.13.0 — Native Media Capture And Transfer

Status: planned after 1.0.

Prerequisites: v1.12.0

Goal: Capture and upload media safely through native platform facilities.

Deliverables:

- Camera/photo/file pickers with least privilege; metadata disclosure and stripping choices; resumable bounded upload; local staging encryption/cleanup; progress/cancel/retry; quarantine/scan/processing state; derivative preview; accessibility text and rights fields; background-transfer policy.

Verification:

- Device tests cover permission denial/revocation, hostile provider URIs, oversized and malformed files, EXIF/location leakage, low storage, network change, duplicate chunks, process death, server rejection, scanner outage, cancellation, cleanup, and cross-account substitution.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Native capture never bypasses server media admission, quarantine, scanning, policy, quota, provenance, or publication controls.
- `v1.13.0 implementation stop reached. Run pentest for this exact commit.`

### v1.14.0 — Native Editorial Workflows

Status: planned after 1.0.

Prerequisites: v1.13.0, v0.102.0

Goal: Complete review, approval, scheduling, and publication from native clients.

Deliverables:

- Assignment and review queues; comments and revision comparison; approve/reject/request-change; scheduled publish/unpublish; step-up and separation-of-duties UI; workflow/audit receipts; stale-approval invalidation; safe external link and browser handoff.

Verification:

- Multi-actor app/browser scenarios cover self-approval denial, stale revisions, expired step-up, schedule/timezone changes, revoked roles, duplicate taps, offline approval attempts, partial cluster outage, audit failure, and publication status reconciliation.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Mobile convenience cannot weaken server-side workflow, policy, evidence, publication, or audit invariants.
- `v1.14.0 implementation stop reached. Run pentest for this exact commit.`

### v1.15.0 — Optional notification provider review

Status: planned after 1.0.

Prerequisites: v1.14.0

Goal: Determine how independent self-hosted sites can notify official apps.

Deliverables:

- Review provider terms, platform dependencies, operator costs, consent, opaque routing, revocation and an optional relay with scoped credentials. Keep app signing and provider keys off arbitrary site servers.

Verification:

- Model two unrelated installations, deny relay access and inspect platform, server and relay data flows. Run foreground refresh without enrolment.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- A user can operate both clients without a central account or push provider. Only approved transport profiles may proceed.
- `v1.15.0 implementation stop reached. Run pentest for this exact commit.`

### v1.16.0 — Privacy-Preserving Push

Status: planned after 1.0.

Prerequisites: v1.15.0

Goal: Notify devices without placing protected CMS data or bearer authority in push infrastructure.

Deliverables:

- Approved APNs/FCM registration contract and optional relay integration; per-device opaque handles; minimal event hint; authenticated in-app fetch; tenant/account routing; preference and quiet-time controls; handle rotation/revocation; collapse and expiry rules; provider outage/degradation behavior; no-push profile.

Verification:

- Inspect provider payloads and logs; exercise forged/replayed/misdirected/late notifications, account removal, device restore, token rotation, denied permissions, provider outage, duplicate delivery, locked device, and cross-server registration attempts.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Push payloads reveal no content, identity secret, protected title, tenant-private detail, or authority and are never required for correctness.
- `v1.16.0 implementation stop reached. Run pentest for this exact commit.`

### v1.17.0 — Android Distribution And Update Security

Status: planned after 1.0.

Prerequisites: v1.14.0, v1.3.0, v0.117.1

Goal: Qualify authentic Android packages and safe lifecycle transitions.

Deliverables:

- Application ID and signing-key ceremony; Play/App Bundle and approved direct-distribution profiles; provenance/SBOM; update and minimum-version policy; key rotation and compromise response; backup/export rules; data/schema migration; staged rollout/rollback and removal documentation.

Verification:

- Verify post-quantum release evidence independently of Android platform signing. Record distribution-channel limits.
- Clean installs, valid/invalid upgrades, downgrade refusal, signing mismatch, stale/revoked package, key rotation, interrupted migration, store outage, managed-device policy, sideload where claimed, uninstall/reinstall, and server compatibility windows pass using release-identical artifacts.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Users and managed deployments can verify Android app identity, provenance, supported update path, and revocation state before trusting it with server access.
- `v1.17.0 implementation stop reached. Run pentest for this exact commit.`

### v1.18.0 — iOS Distribution And Update Security

Status: planned after 1.0.

Prerequisites: v1.14.0, v1.5.0, v0.117.1

Goal: Qualify authentic iOS packages and safe lifecycle transitions.

Deliverables:

- Bundle identity, entitlements, certificate/profile and signing-key ceremony; App Store/TestFlight and approved managed-distribution profiles; privacy manifest, provenance/SBOM; update/minimum-version policy; compromise response; data migration; staged rollout/rollback and removal documentation.

Verification:

- Verify post-quantum release evidence independently of Apple platform signing. Record distribution-channel limits.
- Clean installs, valid/invalid upgrades, downgrade/data refusal, entitlement/signing mismatch, stale/revoked package, certificate/key rotation, interrupted migration, store outage, managed-device policy, uninstall/reinstall, and server compatibility windows pass using release-identical archives.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Users and managed deployments can verify iOS app identity, privacy declarations, provenance, supported update path, and revocation state before trusting it with server access.
- `v1.18.0 implementation stop reached. Run pentest for this exact commit.`

### v1.19.0 — Native Accessibility And Localisation

Status: planned after 1.0.

Prerequisites: v1.17.0, v1.18.0

Goal: Make both applications usable across declared accessibility, language, and device profiles.

Deliverables:

- Shared semantic behavior with platform-native presentation; screen-reader labels/order/actions; switch/keyboard input; dynamic text and reflow; contrast/motion settings; captions/alternatives; bidirectional layouts; plural/date/number/timezone handling; localised security and recovery messages; documented parity matrix.

Verification:

- Human and automated Android/iOS tests cover supported screen readers and assistive inputs, maximum text, narrow/tablet layouts, RTL and mixed direction, locale switching, long translations, reduced motion, offline/error/security flows, and editorial journeys.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- No critical read, author, review, security, sync, or recovery journey requires a browser because the native UI is inaccessible or untranslated in a claimed profile.
- `v1.19.0 implementation stop reached. Run pentest for this exact commit.`

### v1.20.0 — App And Server Compatibility Matrix

Status: planned after 1.0.

Prerequisites: v1.19.0

Goal: Prove native clients work with every server version and deployment profile they claim.

Deliverables:

- Explicit app/server support window; capability downgrade rules; rolling-server-upgrade behavior; direct and Fluxheim edge profiles; single-node and clustered profiles; database-independent client contract; reference SQLite/PostgreSQL plus every supported adapter matrix; deprecation telemetry without content leakage.

Verification:

- Android and iOS release artifacts run the same black-box journeys against every claimed server version, database capability profile, topology, proxy, upgrade direction, feature absence, clock gap, partial rollout, and unsupported combination; unsupported pairs refuse safely with actionable guidance.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- “Connect to Aetherheim” means any explicitly compatible supported server, independent of its storage adapter and topology, never an unbounded promise about arbitrary old or modified deployments.
- `v1.20.0 implementation stop reached. Run pentest for this exact commit.`

### v1.21.0 — Native Resilience And Resource Campaign

Status: planned after 1.0.

Prerequisites: v1.20.0

Goal: Qualify long-running client behavior under device, network, server, and resource failure.

Deliverables:

- Battery/network/storage/memory budgets; cold/warm launch and sync performance budgets; large-site fixtures; 24/72-hour foreground/background campaigns; server outage/failover/restore; push storms; media transfer load; crash/ANR/watchdog and bounded diagnostic evidence.

Verification:

- Representative Android/iOS devices endure constrained networks, airplane/captive transitions, process eviction, clock change, low power/data modes, low storage/memory, repeated account switching, huge paginated sites, server cluster loss, provider latency, app update, and recovery without data crossover, lost acknowledged work, runaway background activity, or secret-bearing reports.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Published resource and resilience envelopes are met on every supported device class, and out-of-envelope behavior degrades visibly and safely.
- `v1.21.0 implementation stop reached. Run pentest for this exact commit.`

### v1.22.0 — Native Application Independent Review

Status: planned after 1.0.

Prerequisites: v1.21.0

Goal: Review the complete server/client, device, offline, and distribution boundary before native GA.

Deliverables:

- Updated joint threat model; Android/iOS architecture and privacy review; API/auth review; lost-device and malicious-server tabletop; package/update/signing review; mobile application pentest; dependency/tool audit; remediation, retest, residual-risk owners, and public-safe report.

Verification:

- Independent testers exercise both release-identical apps against supported direct, Fluxheim, clustered, offline, hostile-network, hostile-content, multi-server, revocation, and upgrade profiles; all findings are reproduced and linked to executable regressions.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- No unresolved critical/high issue remains, accepted lower risks have owners and expiry, and both platform reports pass for the exact candidate artifacts.
- `v1.22.0 implementation stop reached. Run pentest for this exact commit.`

### v1.23.0 — Native Applications GA

Status: planned after 1.0.

Prerequisites: v1.22.0

Goal: Release supported Android and iOS clients without changing Aetherheim server authority.

Deliverables:

- Signed Android and iOS releases; store and approved distribution listings; compatibility and device matrices; onboarding, privacy, recovery, lost-device, update, support, and deprecation documentation; incident/revocation process; reproducible artifacts, SBOMs, provenance, and release notes.

Verification:

- Clean users connect each release artifact to compatible direct and Fluxheim-fronted servers, complete read/author/media/workflow/offline/sync/recovery journeys, verify updates and provenance, and receive safe actionable refusal from unsupported servers; final app/server and pentest evidence matches exact artifact digests.
- Run the inherited repository, security, documentation, platform, and release-evidence gates.

Exit criteria:

- Android and iOS are truthfully supportable native client products; neither is described, packaged, tested, or operated as an Aetherheim server or website wrapper.
- `v1.23.0 implementation stop reached. Run pentest for this exact commit.`

## Optional Skrifheim integration

Entry conditions: Aetherheim 1.0 and Skrifheim 1.0 are stable; relevant Skrifheim extension contracts are frozen; exact versions pass dependency admission and joint review; Standard builds omit the integration; migration and rollback exist; and the joint threat model has passed independent review. These versions are not commitments until those conditions hold.

### v1.100.0 — Optional Integration Repository

Status: blocked by post-1.0 entry conditions.

Prerequisites: v1.0.0

Goal: Keep Skrifheim absent from Standard builds.

Deliverables:

- Separate bridge workspace, exact compatibility manifest, joint threat model, omission test, and no raw Skrifheim types in domain crates.

Verification:

- Standard build/runtime equivalence and dependency omission tests pass.
- Repeat Standard, Witness, and Authoritative conformance as applicable, plus the inherited human-controlled pentest gate.

Exit criteria:

- A clean Standard installation builds and starts without the bridge repository or its credentials.
- Standard Mode remains independently buildable and behaviorally unchanged.
- `v1.100.0 implementation stop reached. Run pentest for this exact commit.`

### v1.101.0 — Endpoint Identity and Negotiation

Status: blocked by post-1.0 entry conditions.

Prerequisites: v1.100.0, v0.428.2

Goal: Connect to an intended compatible Skrifheim deployment without writes.

Deliverables:

- Authenticated transport, endpoint pinning, versions/capabilities, least-privilege discovery, redacted health, timeout, and circuit break.

Verification:

- Check the negotiated protection and endpoint trust for every supported Skrifheim mode. A witness receipt does not establish channel security.
- Wrong identity/version, downgrade, timeout, and unavailable endpoint fail closed.
- Repeat Standard, Witness, and Authoritative conformance as applicable, plus the inherited human-controlled pentest gate.

Exit criteria:

- Discovery reports only verified capabilities and leaves the remote endpoint unchanged.
- Standard Mode remains independently buildable and behaviorally unchanged.
- `v1.101.0 implementation stop reached. Run pentest for this exact commit.`

### v1.102.0 — Actor and Workload Bridge

Status: blocked by post-1.0 entry conditions.

Prerequisites: v1.101.0

Goal: Map principals without duplicating identity ownership.

Deliverables:

- Actor/effective actor/executor, assurance/revocation epochs, service/workload, delegation, scheduled intent, and import attribution.

Verification:

- Every command resolves an unambiguous chain; private account fields are not shared by default.
- Repeat Standard, Witness, and Authoritative conformance as applicable, plus the inherited human-controlled pentest gate.

Exit criteria:

- Revoking delegation invalidates pending work while preserving attribution in the audit history.
- Standard Mode remains independently buildable and behaviorally unchanged.
- `v1.102.0 implementation stop reached. Run pentest for this exact commit.`

### v1.103.0 — Witness Mode

Status: blocked by post-1.0 entry conditions.

Prerequisites: v1.102.0

Goal: Anchor evidence while conventional storage remains authoritative.

Deliverables:

- Outbox consumer, audit/release/package/backup roots, initial anchor, receipts, lag/retry, and precise UI language.

Verification:

- Crash/retry loses no logical witness event and no claim implies authoritative storage.
- Repeat Standard, Witness, and Authoritative conformance as applicable, plus the inherited human-controlled pentest gate.

Exit criteria:

- After an outage, every queued root has one traceable receipt or a visible pending state.
- Standard Mode remains independently buildable and behaviorally unchanged.
- `v1.103.0 implementation stop reached. Run pentest for this exact commit.`

### v1.104.0 — Witness-Gated Publication

Status: blocked by post-1.0 entry conditions.

Prerequisites: v1.103.0

Goal: Require fresh anchoring for selected channels.

Deliverables:

- Receipt requirement, maximum age, timeout, explicit override approval, off-node witness, and last-valid fallback.

Verification:

- No gated channel advances without receipt or audited exception.
- Repeat Standard, Witness, and Authoritative conformance as applicable, plus the inherited human-controlled pentest gate.

Exit criteria:

- On witness timeout the last valid release stays visible unless an approved exception is recorded.
- Standard Mode remains independently buildable and behaviorally unchanged.
- `v1.104.0 implementation stop reached. Run pentest for this exact commit.`

### v1.105.0 — Witness Verification UX

Status: blocked by post-1.0 entry conditions.

Prerequisites: v1.104.0

Goal: Make witness evidence independently useful.

Deliverables:

- Lookup/verify API, offline bundle, auditor dashboard, timeline, gap/fork warning, public release option, and scoped disclosure.

Verification:

- Independent offline verification succeeds from declared trust roots.
- Repeat Standard, Witness, and Authoritative conformance as applicable, plus the inherited human-controlled pentest gate.

Exit criteria:

- An auditor can distinguish a valid receipt, a gap and a fork from the exported evidence alone.
- Standard Mode remains independently buildable and behaviorally unchanged.
- `v1.105.0 implementation stop reached. Run pentest for this exact commit.`

### v1.106.0 — Fact Schema Catalog

Status: blocked by post-1.0 entry conditions.

Prerequisites: v1.105.0

Goal: Compile CMS commands deterministically into stable fact intents.

Deliverables:

- Namespaces, revision-root profile, size limits, actor/evidence rules, schema roots, migrations, and fixtures.

Verification:

- Equivalent commands compile identically and incompatible schemas fail.
- Repeat Standard, Witness, and Authoritative conformance as applicable, plus the inherited human-controlled pentest gate.

Exit criteria:

- A schema migration reproduces the approved roots from the versioned fixtures.
- Standard Mode remains independently buildable and behaviorally unchanged.
- `v1.106.0 implementation stop reached. Run pentest for this exact commit.`

### v1.107.0 — World Mapping

Status: blocked by post-1.0 entry conditions.

Prerequisites: v1.106.0

Goal: Map sites and environments to bounded worlds.

Deliverables:

- Draft/review/production/recovery roles, fork lifecycle, protected production, preview authority, quotas, and cleanup.

Verification:

- Complete branch review never mutates production.
- Repeat Standard, Witness, and Authoritative conformance as applicable, plus the inherited human-controlled pentest gate.

Exit criteria:

- Closing a review branch removes its preview access and releases its quota.
- Standard Mode remains independently buildable and behaviorally unchanged.
- `v1.107.0 implementation stop reached. Run pentest for this exact commit.`

### v1.108.0 — Verified Content Ingest

Status: blocked by post-1.0 entry conditions.

Prerequisites: v1.107.0

Goal: Make a narrow content slice authoritative.

Deliverables:

- Canonical compiler, schema/policy/world binding, actor authority, audit intent, receipt, idempotency, and status lookup.

Verification:

- Reference create/edit/delete/restore exists only through verified ingest.
- Repeat Standard, Witness, and Authoritative conformance as applicable, plus the inherited human-controlled pentest gate.

Exit criteria:

- An operator can recover the original receipt after losing the response to a successful command.
- Standard Mode remains independently buildable and behaviorally unchanged.
- `v1.108.0 implementation stop reached. Run pentest for this exact commit.`

### v1.109.0 — Projection Journal

Status: blocked by post-1.0 entry conditions.

Prerequisites: v1.108.0

Goal: Build disposable read models from committed authority.

Deliverables:

- Authenticated feed, PostgreSQL/SQLite projections, watermark, schema version, rebuild, quarantine, and no reverse writes.

Verification:

- Deleting and rebuilding projections yields equivalent authorised models.
- Repeat Standard, Witness, and Authoritative conformance as applicable, plus the inherited human-controlled pentest gate.

Exit criteria:

- A clean rebuild reaches the live watermark without sending any writes back to the authority.
- Standard Mode remains independently buildable and behaviorally unchanged.
- `v1.109.0 implementation stop reached. Run pentest for this exact commit.`

### v1.110.0 — Authorised Management Reads

Status: blocked by post-1.0 entry conditions.

Prerequisites: v1.109.0

Goal: Bind private reads to actor, purpose, policy, and snapshot.

Deliverables:

- Query context, protected redaction, permit reference, freshness selection, revocation, and long-read revalidation.

Verification:

- No private field returns through stale or unauthorised context.
- Repeat Standard, Witness, and Authoritative conformance as applicable, plus the inherited human-controlled pentest gate.

Exit criteria:

- A long read stops returning protected fields when its permit is revoked.
- Standard Mode remains independently buildable and behaviorally unchanged.
- `v1.110.0 implementation stop reached. Run pentest for this exact commit.`

### v1.111.0 — Atomic Publication

Status: blocked by post-1.0 entry conditions.

Prerequisites: v1.110.0

Goal: Use world promotion for strict publication and rollback.

Deliverables:

- Release candidate, approvals, promotion, rollback-as-promotion, proof, scheduling, and no-half-published behavior.

Verification:

- Release visibility is atomic under retry, crash, and stale approval.
- Repeat Standard, Witness, and Authoritative conformance as applicable, plus the inherited human-controlled pentest gate.

Exit criteria:

- Readers see a complete old or new release throughout promotion and rollback.
- Standard Mode remains independently buildable and behaviorally unchanged.
- `v1.111.0 implementation stop reached. Run pentest for this exact commit.`

### v1.112.0 — Public Projection

Status: blocked by post-1.0 entry conditions.

Prerequisites: v1.111.0

Goal: Serve verified releases without private-world access.

Deliverables:

- Sanitised projection, release cache roots, render manifests, last-valid serving, and verifier.

Verification:

- Public gateway credentials cannot access authoring worlds.
- Repeat Standard, Witness, and Authoritative conformance as applicable, plus the inherited human-controlled pentest gate.

Exit criteria:

- Each served page can be matched to the last verified public release without authoring credentials.
- Standard Mode remains independently buildable and behaviorally unchanged.
- `v1.112.0 implementation stop reached. Run pentest for this exact commit.`

### v1.113.0 — Media Provenance

Status: blocked by post-1.0 entry conditions.

Prerequisites: v1.112.0

Goal: Bind originals, quarantine, derivatives, rights, and takedown.

Deliverables:

- Upload and transform facts, worker identity, evidence, licence/consent, cache invalidation, and erasure handling.

Verification:

- Every public derivative traces to an allowed source and transform.
- Repeat Standard, Witness, and Authoritative conformance as applicable, plus the inherited human-controlled pentest gate.

Exit criteria:

- Withdrawing consent removes affected derivatives from public delivery and caches.
- Standard Mode remains independently buildable and behaviorally unchanged.
- `v1.113.0 implementation stop reached. Run pentest for this exact commit.`

### v1.114.0 — Multilingual Provenance

Status: blocked by post-1.0 entry conditions.

Prerequisites: v1.113.0

Goal: Bind translation to exact sources and policy.

Deliverables:

- Translator/reviewer, method, glossary/model, locale routes, stale edges, and release policy.

Verification:

- Stale translations cannot silently enter strict releases.
- Repeat Standard, Witness, and Authoritative conformance as applicable, plus the inherited human-controlled pentest gate.

Exit criteria:

- The release record identifies which source revision each published locale translates.
- Standard Mode remains independently buildable and behaviorally unchanged.
- `v1.114.0 implementation stop reached. Run pentest for this exact commit.`

### v1.115.0 — Quorum Workflows

Status: blocked by post-1.0 entry conditions.

Prerequisites: v1.114.0

Goal: Require precise multi-party approval.

Deliverables:

- Roles, thresholds, self-approval policy, revocation, expiry, separation of duties, and break-glass boundary.

Verification:

- Missing, stale, replayed, or conflicting approvals cannot publish.
- Repeat Standard, Witness, and Authoritative conformance as applicable, plus the inherited human-controlled pentest gate.

Exit criteria:

- A revoked vote no longer counts toward the threshold at promotion time.
- Standard Mode remains independently buildable and behaviorally unchanged.
- `v1.115.0 implementation stop reached. Run pentest for this exact commit.`

### v1.116.0 — Community Domains

Status: blocked by post-1.0 entry conditions.

Prerequisites: v1.115.0

Goal: Map forms, memberships, comments, moderation, and protected reads.

Deliverables:

- Consent/submission, entitlement, comment revision, moderation/appeal, privacy, and public projection rules.

Verification:

- Personal/community data remains policy-bound.
- Repeat Standard, Witness, and Authoritative conformance as applicable, plus the inherited human-controlled pentest gate.

Exit criteria:

- A moderation appeal preserves the decision history without exposing private submission data.
- Standard Mode remains independently buildable and behaviorally unchanged.
- `v1.116.0 implementation stop reached. Run pentest for this exact commit.`

### v1.117.0 — Extension Proofs

Status: blocked by post-1.0 entry conditions.

Prerequisites: v1.116.0

Goal: Bind package, grant, invocation, command, and render effects.

Deliverables:

- Package/grant facts, host-generated receipts, revocation cone, and omission tests.

Verification:

- Plugins cannot mint actor, policy, or authority proof.
- Repeat Standard, Witness, and Authoritative conformance as applicable, plus the inherited human-controlled pentest gate.

Exit criteria:

- Revoking a package grant stops dependent actions and leaves prior host receipts verifiable.
- Standard Mode remains independently buildable and behaviorally unchanged.
- `v1.117.0 implementation stop reached. Run pentest for this exact commit.`

### v1.118.0 — AI Derivation

Status: blocked by post-1.0 entry conditions.

Prerequisites: v1.117.0

Goal: Track AI permits, artifacts, review, and invalidation cones.

Deliverables:

- Exact source, provider/model, worker, tool transcript root, transfer policy, review promotion, and revocation.

Verification:

- Unreviewed AI output cannot become authoritative or public.
- Repeat Standard, Witness, and Authoritative conformance as applicable, plus the inherited human-controlled pentest gate.

Exit criteria:

- Withdrawing a source identifies affected derivations and prevents their unchecked promotion.
- Standard Mode remains independently buildable and behaviorally unchanged.
- `v1.118.0 implementation stop reached. Run pentest for this exact commit.`

### v1.119.0 — Commerce Authority

Status: blocked by post-1.0 entry conditions.

Prerequisites: v1.118.0

Goal: Map order, stock, payment, and journal invariants.

Deliverables:

- Product/price/order/inventory/payment/refund facts, serializable transitions, provider evidence, and compensations.

Verification:

- Crash/replay creates no duplicate commit or silent monetary mutation.
- Repeat Standard, Witness, and Authoritative conformance as applicable, plus the inherited human-controlled pentest gate.

Exit criteria:

- Each provider event reconciles to one recorded transition or an explicit compensation.
- Standard Mode remains independently buildable and behaviorally unchanged.
- `v1.119.0 implementation stop reached. Run pentest for this exact commit.`

### v1.120.0 — Data Passports

Status: blocked by post-1.0 entry conditions.

Prerequisites: v1.119.0

Goal: Compile restrictions for source and derived data.

Deliverables:

- Site/content/field/media/member/commerce passports and search/AI/backup/projection inheritance.

Verification:

- Unlabelled protected data cannot enter derived systems in strict mode.
- Repeat Standard, Witness, and Authoritative conformance as applicable, plus the inherited human-controlled pentest gate.

Exit criteria:

- An exported field retains its restrictions through projection, indexing and restoration.
- Standard Mode remains independently buildable and behaviorally unchanged.
- `v1.120.0 implementation stop reached. Run pentest for this exact commit.`

### v1.121.0 — Operation Passports

Status: blocked by post-1.0 entry conditions.

Prerequisites: v1.120.0

Goal: Plan reads, publish, AI, index, export, backup, restore, and installation.

Deliverables:

- Allow/constrain/redact/approve/declassify/deny outcomes with safe explanations.

Verification:

- Stale law/policy epochs and insufficient evidence fail.
- Repeat Standard, Witness, and Authoritative conformance as applicable, plus the inherited human-controlled pentest gate.

Exit criteria:

- A policy change forces a fresh decision before a protected operation can complete.
- Standard Mode remains independently buildable and behaviorally unchanged.
- `v1.121.0 implementation stop reached. Run pentest for this exact commit.`

### v1.122.0 — Retention and Erasure

Status: blocked by post-1.0 entry conditions.

Prerequisites: v1.121.0

Goal: Implement consent, scoped holds, deletion, and crypto-erasure.

Deliverables:

- Receipts, jobs, key-slot removal, tombstones, minimal proof, backup propagation, and legal hold.

Verification:

- All configured readable paths disappear without reproducing erased data in proofs.
- Repeat Standard, Witness, and Authoritative conformance as applicable, plus the inherited human-controlled pentest gate.

Exit criteria:

- Restoring an older backup respects tombstones and preserves only data still under hold.
- Standard Mode remains independently buildable and behaviorally unchanged.
- `v1.122.0 implementation stop reached. Run pentest for this exact commit.`

### v1.123.0 — Protected Read Permits

Status: blocked by post-1.0 entry conditions.

Prerequisites: v1.122.0

Goal: Make high-assurance data release explicit.

Deliverables:

- Durable permit, batch precision, break-glass one-time grant, external alert, and review.

Verification:

- Mandatory-audit failure prevents protected release.
- Repeat Standard, Witness, and Authoritative conformance as applicable, plus the inherited human-controlled pentest gate.

Exit criteria:

- A one-time emergency permit produces a durable review record and cannot be reused.
- Standard Mode remains independently buildable and behaviorally unchanged.
- `v1.123.0 implementation stop reached. Run pentest for this exact commit.`

### v1.124.0 — Authority Backup and Restore

Status: blocked by post-1.0 entry conditions.

Prerequisites: v1.123.0

Goal: Bind strict backups, exports, and isolated restores.

Deliverables:

- Destination passports, proof manifests, declassification, offline verification, and promotion receipts.

Verification:

- Every strict operation has a complete authority chain.
- Repeat Standard, Witness, and Authoritative conformance as applicable, plus the inherited human-controlled pentest gate.

Exit criteria:

- A recovered deployment stays isolated until its destination and promotion receipts verify.
- Standard Mode remains independently buildable and behaviorally unchanged.
- `v1.124.0 implementation stop reached. Run pentest for this exact commit.`

### v1.125.0 — Compliance Evidence Bundles

Status: blocked by post-1.0 entry conditions.

Prerequisites: v1.124.0

Goal: Produce scoped reproducible auditor evidence.

Deliverables:

- Auditor profiles, control mapping, source locks, signed snapshots, redaction, and verifier.

Verification:

- Evidence verifies without unrestricted CMS/database access.
- Repeat Standard, Witness, and Authoritative conformance as applicable, plus the inherited human-controlled pentest gate.

Exit criteria:

- A reviewer can verify the redacted bundle against its pinned sources offline.
- Standard Mode remains independently buildable and behaviorally unchanged.
- `v1.125.0 implementation stop reached. Run pentest for this exact commit.`

### v1.126.0 — High-Assurance Deployment

Status: blocked by post-1.0 entry conditions.

Prerequisites: v1.125.0

Goal: Separate processes, keys, networks, and trust roots.

Deliverables:

- Scoped KMS/HSM boundary, external freshness/audit anchors, offline registry, air gap, and runbooks.

Verification:

- Public gateway/renderer/plugin compromise grants no canonical authority.
- Repeat Standard, Witness, and Authoritative conformance as applicable, plus the inherited human-controlled pentest gate.

Exit criteria:

- The deployment runbook demonstrates recovery from loss of the external authority connection.
- Standard Mode remains independently buildable and behaviorally unchanged.
- `v1.126.0 implementation stop reached. Run pentest for this exact commit.`

### v1.127.0 — Conventional-to-Witness Migration

Status: blocked by post-1.0 entry conditions.

Prerequisites: v1.126.0

Goal: Move an existing site into Witness Mode truthfully.

Deliverables:

- Preflight, source root, initial anchor, catch-up, gates, rollback, and activation proof.

Verification:

- No downtime or retroactive-signature claim occurs.
- Repeat Standard, Witness, and Authoritative conformance as applicable, plus the inherited human-controlled pentest gate.

Exit criteria:

- The first witness receipt identifies the actual cutover boundary and leaves prior history unverified.
- Standard Mode remains independently buildable and behaviorally unchanged.
- `v1.127.0 implementation stop reached. Run pentest for this exact commit.`

### v1.128.0 — Witness-to-Authoritative Migration

Status: blocked by post-1.0 entry conditions.

Prerequisites: v1.127.0

Goal: Perform explicit authority cutover.

Deliverables:

- AHAF conversion, identity mapping, import-attributed facts, shadow reads, final delta, reconciliation, and cutover proof.

Verification:

- Counts, roots, media, and relationships reconcile; omissions are reported.
- Repeat Standard, Witness, and Authoritative conformance as applicable, plus the inherited human-controlled pentest gate.

Exit criteria:

- Cutover requires reconciliation of the final delta and a successful rollback rehearsal.
- Standard Mode remains independently buildable and behaviorally unchanged.
- `v1.128.0 implementation stop reached. Run pentest for this exact commit.`

### v1.129.0 — Endurance and Failure Campaign

Status: blocked by post-1.0 entry conditions.

Prerequisites: v1.128.0

Goal: Qualify strict operation under sustained faults.

Deliverables:

- 24/72-hour runs, outage, projection loss, key/provider failure, audit exhaustion, witness lag, restore, crash, and tamper matrix.

Verification:

- No loss, bypass, duplicate commit, broken proof chain, or unrecoverable divergence.
- Repeat Standard, Witness, and Authoritative conformance as applicable, plus the inherited human-controlled pentest gate.

Exit criteria:

- Both endurance runs meet the recorded recovery objectives with reconciled proof chains.
- Standard Mode remains independently buildable and behaviorally unchanged.
- `v1.129.0 implementation stop reached. Run pentest for this exact commit.`

### v1.130.0 — Independent Review

Status: blocked by post-1.0 entry conditions.

Prerequisites: v1.129.0

Goal: Complete external protocol, crypto, privacy, migration, and operational review.

Deliverables:

- Pentest, design review, tabletop, remediation, retest, risk ownership, and public-safe summary.

Verification:

- No unresolved critical/high issue; accepted risks have owners and expiry.
- Repeat Standard, Witness, and Authoritative conformance as applicable, plus the inherited human-controlled pentest gate.

Exit criteria:

- The independent reviewer confirms remediation and records any residual risk in the release decision.
- Standard Mode remains independently buildable and behaviorally unchanged.
- `v1.130.0 implementation stop reached. Run pentest for this exact commit.`

### v1.131.0 — Verified Profile GA

Status: blocked by post-1.0 entry conditions.

Prerequisites: v1.130.0

Goal: Declare optional production support without changing defaults.

Deliverables:

- Stable matrix, documentation, reference deployments, compatibility policy, incident process, evidence pack, and Standard regression proof.

Verification:

- Authoritative Mode is optional and supported; Standard remains default and unchanged.
- Repeat Standard, Witness, and Authoritative conformance as applicable, plus the inherited human-controlled pentest gate.

Exit criteria:

- An operator can deploy, upgrade and recover each advertised profile using the published procedures.
- Standard Mode remains independently buildable and behaviorally unchanged.
- `v1.131.0 implementation stop reached. Run pentest for this exact commit.`

## Roadmap maintenance rule

A release is split whenever its implementation, review, verification, or pentest scope is no longer comfortably bounded. New security patches use `v0.N.P` or `v1.N.P` and must include the same sections and pentest handoff stop. Planning numbers may move before implementation; tagged history never does. Individual pentests remain the default; only an explicit user instruction creates a batch, and no batch may exceed 15 listed releases.

Every requirement, threat, support claim, migration, recovery action, manual
review, and executable scenario has one owning milestone in the foundation
registry. New discoveries are inserted at the earliest safe dependency point,
not hidden in `v0.434.0`, a release candidate, or a generic hardening stop.
Admission, semantic implementation, and live qualification remain separate for
external security foundations and providers. Integration milestones may join
earlier evidence, but do not absorb unfinished subsystem behavior.
