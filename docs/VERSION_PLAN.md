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
| `0.368.0` | Build and maintain a complete site through graphical controls. |
| `0.378.0` | Run a multilingual shop with a built-in language switcher and no AI. |
| `0.388.0` | Load a third-party model offline on a CPU-only host using test data. |
| `0.400.0` | Package and install an independent agent recipe. |
| `0.405.0` | Review individual grammar corrections offline. |
| `0.409.0` | Automatically prepare recurring posts for review. |
| `0.416.0` | Review proposed translations across a whole site. |
| `0.421.0` | Review shop performance and storefront feedback. |
| `0.426.0` | Complete the assisted and manual owner journeys. |
| `0.430.0` | Repeat supported journeys on signed installations. |
| `1.0.0` | Install the first production release for a qualified configuration. |

## Mandatory post-quantum gates

The [post-quantum policy](POST_QUANTUM.md) starts at `0.1.0`. These 31
safety gates use the existing patch-number convention. The full sequence
below includes them within the relevant groups. No CMS milestone moved.

| Versions | Required outcome |
| --- | --- |
| `0.1.1–0.1.2`, `0.6.1`, `0.15.1` | Inventory, migration policy, provider feasibility and drift detection. |
| `0.44.1`, `0.45.1–0.45.5` | Portable formats, ML-KEM and ML-DSA admission and interoperability. |
| `0.91.1`, `0.114.1`, `0.115.1` | Key protection, signed backups, legacy migration and recovery. |
| `0.116.1`, `0.117.1`, `0.163.1` | Trust bootstrap, offline release and package verification. |
| `0.118.1`, `0.119.1`, `0.121.1` | Negotiated hybrid TLS and direct interoperability. |
| `0.187.1`, `0.202.1`, `0.225.1` | Outbound policy, identity limitations and both proxy legs. |
| `0.278.1`, `0.293.1`, `0.340.1` | Database evidence, cluster rollover and audit renewal. |
| `0.428.1–0.428.4`, `0.429.1`, `0.432.1` | Strict authentication, migration, resource budgets and independent qualification before the RCs. |

## Full sequence

| Milestone group | Planned versions |
| --- | --- |
| [Foundation and release evidence](RELEASE_PLAN.md#foundation-and-release-evidence) | `0.1.0` – `0.19.0` |
| [First local page](RELEASE_PLAN.md#first-local-page) | `0.20.0` – `0.37.0` |
| [Portable contracts and security](RELEASE_PLAN.md#portable-contracts-and-security) | `0.38.0` – `0.78.0` |
| [Durable SQLite site](RELEASE_PLAN.md#durable-sqlite-site) | `0.79.0` – `0.88.0` |
| [Server security and publishing](RELEASE_PLAN.md#server-security-and-publishing) | `0.89.0` – `0.107.0` |
| [Background work and recovery](RELEASE_PLAN.md#background-work-and-recovery) | `0.108.0` – `0.117.1` |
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
| [AI contracts and evaluation design](RELEASE_PLAN.md#ai-contracts-and-evaluation-design) | `0.313.0` – `0.315.0` |
| [Commerce](RELEASE_PLAN.md#commerce) | `0.316.0` – `0.339.0` |
| [Privacy and migration](RELEASE_PLAN.md#privacy-and-migration) | `0.340.0` – `0.355.0` |
| [Building a site without code](RELEASE_PLAN.md#building-a-site-without-code) | `0.356.0` – `0.364.0` |
| [Guided installation and maintenance](RELEASE_PLAN.md#guided-installation-and-maintenance) | `0.365.0` – `0.368.0` |
| [Languages for owners and visitors](RELEASE_PLAN.md#languages-for-owners-and-visitors) | `0.369.0` – `0.378.0` |
| [AI packages and local inference](RELEASE_PLAN.md#ai-packages-and-local-inference) | `0.379.0` – `0.388.0` |
| [Agent execution and review](RELEASE_PLAN.md#agent-execution-and-review) | `0.389.0` – `0.400.0` |
| [Optional remote inference](RELEASE_PLAN.md#optional-remote-inference) | `0.401.0` – `0.403.0` |
| [Editorial and translation assistants](RELEASE_PLAN.md#editorial-and-translation-assistants) | `0.404.0` – `0.416.0` |
| [Commerce and site feedback](RELEASE_PLAN.md#commerce-and-site-feedback) | `0.417.0` – `0.422.0` |
| [Assistant qualification](RELEASE_PLAN.md#assistant-qualification) | `0.423.0` – `0.426.0` |
| [Release qualification](RELEASE_PLAN.md#release-qualification) | `0.427.0` – `0.434.0` |
| [Release candidates and production](RELEASE_PLAN.md#release-candidates-and-production) | `1.0.0-rc.1` – `1.0.0` |
| [Native Android and iOS clients](RELEASE_PLAN.md#native-android-and-ios-clients) | `1.1.0` – `1.23.0` |
| [Optional Skrifheim integration](RELEASE_PLAN.md#optional-skrifheim-integration) | `1.100.0` – `1.131.0` |

The [assistant plan](AI_ASSISTANTS.md) describes the optional local model,
agent and remote provider profiles. The 71 owner and assistant milestones
inserted after `0.355.0` move the former qualification range at `cb5f794`
from `0.356.0–0.363.0` to `0.427.0–0.434.0`. RC and stable versions are unchanged.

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
