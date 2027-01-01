# Executable Acceptance And Live-System Testing

Status: mandatory verification policy

## Support Claim Rule

Aetherheim does not call a feature supported merely because its functions,
types, mocks, or unit tests pass. Every user-visible, operator-visible, network,
storage, security, migration, and failure behavior requires an automated
black-box scenario that launches the real executable or release artifact and
uses the same public boundary as its intended caller.

Mocks and deterministic models remain useful for exhaustive edge cases. They
cannot be the sole evidence for a database, cache, OpenBao, proxy, cluster,
browser, operating-system, or external-provider support claim.

The stable entry point is:

```bash
scripts/acceptance.sh all
```

At the foundation stage this launches the real CLI and verifies help, version,
doctor, output contracts, and failure exit codes. New profiles are added only
when their product capability exists. `scripts/acceptance.sh list` reports the
implemented profiles. A release-required profile must fail when its runtime,
service, fixture, credential, or test tool is missing; it may not silently skip
and report success.

## Required Test Layers

1. Pure unit/model tests cover rules, invariants, bounds, and state machines.
2. Component tests exercise real crate boundaries and encoded inputs.
3. Process tests launch actual Aetherheim roles and inspect public outputs,
   exit status, signals, restart behavior, files, sockets, and resource limits.
4. Black-box acceptance tests use the public CLI, HTTP/API, browser, package,
   import/export, and operator surfaces without internal shortcuts.
5. Live-provider tests run against actual supported database, Valkey, OpenBao,
   mail, object-store, HTTP/TLS, identity, media-tool, AI, payment-sandbox, and
   proxy versions.
6. Multi-process tests exercise real Aetherheim nodes, workers, Fluxheim, shared
   providers, failover, partitions, draining, and rolling upgrades.
7. Packaged-artifact tests install and launch the same signed archive, image,
   service, native application, or bundle offered to users.
8. Destructive/failure tests inject process death, I/O loss, corrupt state,
   latency, exhaustion, partial migration, and recovery at documented points.

Every layer records bounded, redacted diagnostics and preserves failure
artifacts. Test-only bypasses, loopback plaintext exceptions, fixture keys, and
provider credentials are unavailable in production builds.

## Scenario Registry Requirements

Each implemented capability receives stable scenario IDs and records:

- requirement and threat/abuse case;
- setup and exact product/provider/artifact versions;
- public actions and expected observable results;
- security, tenant, locale, policy, and failure variants;
- cleanup and proof that reruns start from a known state;
- applicable operating systems and topology profiles; and
- owning release milestone and most recent passing evidence.

The minimal registry begins before runtime product work. IDs created by early
milestones are extended later with standards/control mappings; they are not
renamed or reconstructed during compliance work. A release-plan entry without
registered requirements and scenarios fails even when its tests happen to pass.

Code review must update the scenarios in the same change as behavior. A changed
public behavior without an updated executable scenario blocks merging and
release. Disabled, ignored, quarantined, flaky, or skipped release scenarios
count as failures unless the corresponding capability is explicitly removed
from the support matrix.

## Product Journeys

Once the relevant surfaces exist, the launchable suite covers at least:

- clean install, initialize, start, readiness, graceful stop, restart, upgrade,
  rollback, backup, restore, diagnostics, and uninstall;
- bootstrap administrator, create/verify/login/logout/recover/disable/delete
  account, session revocation, WebAuthn/TOTP where enabled, role changes, and
  cross-tenant denial;
- create schema/content, autosave, preview, approve, publish, edit, schedule,
  unpublish, restore revision, classify, navigate, route, render, search,
  translate, and export through equivalent `ContentView` REST/GraphQL/render
  projections;
- upload/quarantine/scan/probe/process/serve/revoke/delete image, document,
  audio, and video media and survive hostile files and failed processors;
- install/activate/deny/upgrade/rollback/remove themes and plugins with
  capability and isolation assertions;
- forms, consent, mail, memberships, comments, automation, bookings, analytics,
  optional AI proposal/review, webhooks, source-specific imports, commerce,
  refunds, inventory, and compliance workflows for enabled profiles;
- cache hit/miss/invalidation/eviction/poisoning/outage and authoritative
  reconstruction;
- OpenBao bootstrap/read/renew/revoke/outage/redaction and clean child
  environment;
- balanced multi-node traffic, failed node, reclaimed work, stale worker
  fencing, partition, recovery, drain, and rolling-version compatibility; and
- direct HTTP plus trusted-proxy and optional Fluxheim routing, forwarding,
  TLS/mTLS, retry, WebSocket, limit, health, drain, and all-down behavior.

Before secondary databases are implemented, the SQLite developer-preview
profile must already launch a real loopback process and browser to create,
revise, publish, read, restart, export, and restore canonical content. Its
acceptance suite also proves the development-only listener and one-time
capability are absent from production artifacts and cannot bind remotely.

After 1.0, native-client acceptance launches the signed Android and iOS
applications—not a browser wrapper—against supported packaged Aetherheim
servers. Emulator/simulator and representative real-device suites cover server
onboarding and identity, multiple isolated server accounts, authentication and
credential revocation, read and editorial journeys, media capture/upload,
opaque push notifications, offline outbox and conflict handling, network and
process loss, encrypted local-data removal, accessibility, app/server upgrade
windows, and unsupported-version refusal. Server database and topology details
remain behind the public client contract, while reference database and cluster
profiles prove that the same client journeys retain identical semantics.

This is a minimum, not a closed list. Every new command, endpoint, workflow,
provider capability, security control, and documented recovery action adds its
own executable success and failure scenarios.

## Accumulating launchable journeys

Start with the foundation executable. Add the SQLite CLI at v0.33.0, browser
at v0.36.0, offline recovery at v0.37.0 and full preview at v0.88.0.
Preserve the early site as a migration fixture. Extend to authenticated
publication at v0.145.0 and an illustrated site at v0.179.0. The v0.180.0
usability study records where a first-time user needed help, alongside
automated checks for the same tasks.

At v0.203.0 the browser account suite runs on SQLite. Each new database
must replay it against live instances. Each enabled cache, secret, proxy
or cluster profile adds applicable failure cases before its support claim.
The v0.297.0 cluster journey includes losing a node during session revocation.
At v0.368.0 test the graphical owner journey. At v0.378.0 publish a
multilingual site with AI absent. At v0.426.0 test assisted operation and
return to manual operation. At v0.430.0 repeat the accumulated scenarios
from clean signed packages.

## Owner and assistant acceptance

Register these scenario families before their first implementation. Add
launchable profiles to the existing runner as the capabilities land. The
names below are planned identifiers, not available foundation commands.

| Family | Required observable result |
| --- | --- |
| OWNER-GUI | A first-time owner starts from a signed graphical installer. Exercise each kit, customisation, dashboard theme and plugin changes, real test domain, publishing, update, rollback and restore without a terminal. |
| LANG-MANUAL | Two admins use different interface languages. Translate, review and release a shop manually. Check translated slugs, missing pages, visitor choices, keyboard navigation, disabled scripts, shared caches and theme changes. |
| AI-OFF | Run both journeys without AI. Verify no AI process, download, background request, credential dependency or provider traffic on clean install, upgrade, withdrawal and restore. |
| AI-LOCAL | Import verified third-party weights and a separately packaged agent offline. Capture worker identity, network isolation, memory, latency, correction quality, cancellation, unload and restart on a CPU-only host. |
| AI-WRITE | Generate and revise a complete article and a recurring digest. Prove a duplicate job, prompt instructions or revoked editor cannot create an extra proposal or a public post. |
| AI-TRANSLATE | Exercise real language pairs across a shop, interrupt and resume a batch, preserve human edits and publish only a reviewed language through ordinary controls. |
| AI-SHOP | Reconcile the report to known events and currency totals, suppress small groups and inspect the actual model input. Compare orders, payments, prices, stock and outbound messages before and after advice. |
| AI-REMOTE | For each enabled endpoint capture approved payloads with synthetic data, reconcile metering and test provider loss, changed terms and revocation without fallback. |
| AI-REVIEW | Run every advertised task against its exact model, agent and locale. Test cross-site denial, misleading input, stale outputs, deletion, resource limits, emergency stop, review and undo. |

Apply the [assistant evaluation rules](AI_ASSISTANTS.md) per task. Keep
automated browser and process evidence alongside independent human studies.
Pin the task list, participant criteria, assistance rules and pass thresholds
before recruiting. Record task failures, correction time and accessibility
barriers, fix and repeat with new participants. Do not retain private site
data in test evidence. Repeat the relevant journeys on each supported live
database and deployment profile and on signed release candidates.

## Mandatory post-quantum acceptance

The [protection policy](POST_QUANTUM.md) defines supported boundaries.
Add these scenario families incrementally to the real acceptance runner.
The names are planned test IDs. They are not foundation commands.

| Family | Required live observation |
| --- | --- |
| PQ-INVENTORY | Reconcile the candidate inventory with actual binaries, dependencies, trust stores, destinations and configuration. Expired exceptions, unknown use and missing evidence fail. |
| PQ-TRANSPORT | Launch independent peers, browser and server. Record negotiated group and peer authentication separately for fresh connections, resumption and rotation. Verify refusal before confidential data crosses a disallowed channel. |
| PQ-STRICT | Prove a controlled path with post-quantum authentication and hybrid key establishment. Test rejection of classical-only authentication, unsupported chains and a weaker proxy leg. |
| PQ-SERVICES | Repeat for every claimed network provider, including pools, reconnect, service discovery, failover and external integrations. Verify local-only exceptions and actual endpoint identities. |
| PQ-SIGN | Install, verify and update independently signed packages online and offline. Test missing components, revoked roots, old versions, changed artifacts and emergency recovery. |
| PQ-RESTORE | Interrupt migration of a populated site, restore legacy evidence in isolation, re-export, renew audit checkpoints and verify new policy after rollback. |
| PQ-CAPACITY | Measure memory, bandwidth, limits, latency and availability with production-sized signatures, certificates and concurrent users on claimed hosts. Failure cannot weaken policy. |

Bind results to the tested commit, exact artifact digests, provider build,
policy version, platform, peer, topology and time. Retain redacted evidence
and independent review. Remove a required live result in a negative fixture
and prove qualification fails. Repeat on each RC and stable artifact set.

## Database Matrix

The same provider-neutral journey suite runs against every supported database:
SQLite, PostgreSQL, MariaDB, MongoDB, SurrealDB, and any later admitted adapter.
For each declared server version and topology it performs real connection and
authentication, schema creation, migrations, account/session operations,
content and relationship operations, jobs/outbox/audit, concurrency, restart,
backup/restore hooks, export/import, and cross-provider migration.

Adapter-specific tests add malformed protocol responses, transaction and
isolation behavior, deadlocks/retries, topology changes, version negotiation,
limits, and unsupported-capability reporting. An in-memory adapter or mocked
client never substitutes for this live matrix.

Every database also runs differential query/result/error and generated
concurrent-history scenarios against the APSP reference interpreter. Each
support result records exact server version/topology, isolation/durability,
collation, timezone, extensions, and capability limitations. A provider can
pass CRUD journeys and still fail qualification when its semantics diverge.

Shared S3-compatible blob support has its own live matrix for immutable
conditional writes, multipart failure/cleanup, integrity, retention/hold,
outage, cross-node reads, backup, and restore. It is a prerequisite for cluster
profiles and cannot be replaced by unqualified NFS behavior.

## Execution Tiers

- Every local/PR gate runs fast real-process smoke and all deterministic tests.
- Provider-changing pull requests run the affected live provider matrix.
- Scheduled CI runs all supported provider versions, platforms, browsers, and
  multi-node failure suites to catch environmental drift.
- Every release candidate runs the complete launchable suite from clean state
  against packaged artifacts. Required services are provisioned explicitly;
  unavailable infrastructure fails the gate rather than weakening it.
- The final pentest uses the exact artifact and supported topologies already
  proven by the acceptance suite.
