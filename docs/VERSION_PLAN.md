# Aetherheim version guide

The [release plan](RELEASE_PLAN.md) owns each deliverable, prerequisite,
verification scenario and exit condition. The [release workflow](release-workflow.md)
covers the human pentest decision, any explicitly authorised batch and tagging.

## First milestones to try

| Version | What a tester can do |
| --- | --- |
| `0.1.0` | Run the foundation CLI and repository checks. This is the current implementation scope. |
| `0.33.0` | Publish a local SQLite page from the CLI, restart and restore a revision. |
| `0.36.0` | Edit and publish in a browser on loopback. |
| `0.37.0` | Restore a stopped development site into a fresh directory. |
| `0.88.0` | Run the preview on each planned server OS with the full document model. |
| `0.115.0` | Rehearse an isolated installation restore. |
| `0.145.0` | Claim ownership, sign in, publish with a starter theme and recover the site. |
| `0.179.0` | Upload a photo, publish and recover an illustrated site. |
| `0.203.0` | Exercise registration, revocation and account recovery from a browser. |
| `0.217.0` | Migrate the same site between SQLite and PostgreSQL in both directions. |
| `0.297.0` | Lose an application node during real account and editorial work. |
| `1.0.0` | Install the first production release for a qualified configuration. |

## Full sequence

| Milestone group | Planned versions |
| --- | --- |
| [Foundation and release evidence](RELEASE_PLAN.md#foundation-and-release-evidence) | `0.1.0` – `0.19.0` |
| [First local page](RELEASE_PLAN.md#first-local-page) | `0.20.0` – `0.37.0` |
| [Portable contracts and security](RELEASE_PLAN.md#portable-contracts-and-security) | `0.38.0` – `0.78.0` |
| [Durable SQLite site](RELEASE_PLAN.md#durable-sqlite-site) | `0.79.0` – `0.88.0` |
| [Server security and publishing](RELEASE_PLAN.md#server-security-and-publishing) | `0.89.0` – `0.107.0` |
| [Background work and recovery](RELEASE_PLAN.md#background-work-and-recovery) | `0.108.0` – `0.117.0` |
| [Secure single server](RELEASE_PLAN.md#secure-single-server) | `0.118.0` – `0.145.0` |
| [Editorial experience](RELEASE_PLAN.md#editorial-experience) | `0.146.0` – `0.182.0` |
| [Public APIs and accounts](RELEASE_PLAN.md#public-apis-and-accounts) | `0.183.0` – `0.207.0` |
| [Production reference](RELEASE_PLAN.md#production-reference) | `0.208.0` – `0.228.0` |
| [Media and extension ecosystem](RELEASE_PLAN.md#media-and-extension-ecosystem) | `0.229.0` – `0.251.0` |
| [Additional databases](RELEASE_PLAN.md#additional-databases) | `0.252.0` – `0.279.0` |
| [Optional cache and secrets](RELEASE_PLAN.md#optional-cache-and-secrets) | `0.280.0` – `0.286.0` |
| [Conditional OpenBao integration](RELEASE_PLAN.md#conditional-openbao-integration) | `0.287.0` – `0.289.0` |
| [Shared storage and failover](RELEASE_PLAN.md#shared-storage-and-failover) | `0.290.0` – `0.297.0` |
| [Additional cluster profiles](RELEASE_PLAN.md#additional-cluster-profiles) | `0.298.0` – `0.300.0` |
| [Multilingual sites and publishing](RELEASE_PLAN.md#multilingual-sites-and-publishing) | `0.301.0` – `0.312.0` |
| [Optional AI assistance](RELEASE_PLAN.md#optional-ai-assistance) | `0.313.0` – `0.315.0` |
| [Commerce](RELEASE_PLAN.md#commerce) | `0.316.0` – `0.339.0` |
| [Privacy and migration](RELEASE_PLAN.md#privacy-and-migration) | `0.340.0` – `0.355.0` |
| [Release qualification](RELEASE_PLAN.md#release-qualification) | `0.356.0` – `0.363.0` |
| [Release candidates and production](RELEASE_PLAN.md#release-candidates-and-production) | `1.0.0-rc.1` – `1.0.0` |
| [Native Android and iOS clients](RELEASE_PLAN.md#native-android-and-ios-clients) | `1.1.0` – `1.23.0` |
| [Optional Skrifheim integration](RELEASE_PLAN.md#optional-skrifheim-integration) | `1.100.0` – `1.131.0` |

Version numbers identify review stops. A version in the plan does not imply
a release date or current support. The January 2027 revision reordered untagged
work. Look up earlier entries by title in Git history at `095cc9c`. Keep
versions fixed once tagged or referenced by release evidence.

Independent work can proceed past a blocked optional provider. Publish the
exact supported combinations before qualification. Record a blocked outcome
and leave the provider disabled until it earns its own evidence. Never remove
a failing required scenario to make a candidate pass.

Android and iOS are native clients after server 1.0. Application version
compatibility is negotiated independently of server and roadmap versions.
Optional Skrifheim integration has its own entry conditions at `1.100.0`.
