# Changelog

All notable changes to Aetherheim are documented here.

## Unreleased

- Made post-quantum readiness mandatory from the foundation through 1.0.
  Added 31 roadmap safety gates and validation of their prerequisite paths.
  No cryptographic implementation or provider was added.
- Added 71 pre-1.0 planning milestones for no-code websites, built-in
  languages, third-party model and agent support, assisted authoring,
  translation and merchant feedback. Moved final qualification to
  0.427.0–0.434.0. No AI runtime, dependency or model was added.
- Reordered the untagged roadmap around a working local page, site ownership,
  visual editing, recovery and independent deployment qualification. Added
  explicit prerequisites and milestone-specific acceptance checks.
- Updated Rust to 1.101.0, cargo-deny to 0.22.3 and cargo-audit to 0.23.0.
  Added scheduled tool checks and refreshed the SBOM.
- Removed boolean authorization shortcuts and ordered assurance labels.
  CLI errors omit unknown arguments. Release checks now parse candidates,
  check roadmap dependencies and compare tested Git inputs.
- Extended the 500-line code limit check to shell, Python and Ruby scripts.
- Clarified that Android and iOS are not server or embedding targets, removed
  their misleading pre-1.0 build claims, and added a granular post-1.0 roadmap
  for secure, fully native applications that connect to supported Aetherheim
  servers.
- Audited every documented requirement against the roadmap, introduced
  foundation-time traceability and an early SQLite CMS preview, added missing
  HTTP/TLS, analytics, AI, media, packaging, and provider qualification stops,
  and split oversized cross-domain milestones into independently testable
  versions.
- Removed an undeclared ripgrep dependency from shell gates so clean GitHub
  runners use standard `grep` and added a regression policy check.
- Pinned and installed `cargo-sbom 0.10.0` in CI, added it to live tool
  freshness checks, and clarified that freestanding `no_std` portability is not
  a present Aesynx operating-system support claim.
- Initialized the minimal-dependency Rust workspace and reviewed dependency
  admission policy.
- Added the first `no_std` core, bounds, identifier, and proof-contract crates.
- Added security, release, documentation, CI, licensing, and platform policy.
- Defined the detailed conventional-storage roadmap to 1.0 and kept Skrifheim
  integration optional and post-1.0.
- Added SurrealDB to the planned database adapters, conformance matrix, and
  cross-provider migration path.
- Planned optional Valkey cache offload, OpenBao startup-secret import,
  active-active Aetherheim nodes, and Fluxheim edge deployments.
- Prohibited direct and transitive `zeroize`; planned proportional secret
  handling through the project-owned `sanitization` crate.
- Added a launchable black-box acceptance entry point and made real-process,
  live-provider, packaged-artifact, and failure scenarios mandatory for support
  claims.
- Simplified releases to a user-controlled pentest/findings/commit/GitHub/tag
  loop and added explicit cumulative pentest batches capped at 15 releases.

## 0.1.0 - Planned

- Repository foundation; no production CMS behavior is claimed.
