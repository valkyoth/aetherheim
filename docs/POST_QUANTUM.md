# Mandatory post-quantum readiness

Status: mandatory design policy from v0.1.0 and a release condition for
v1.0.0. The current foundation provides **no cryptographic implementation
or post-quantum protection**. No provider or new dependency is approved here.

## What must ship

Aetherheim must demonstrate all of the following before 1.0, using the
exact release artifacts. An unavailable provider is a blocker for a
mandatory result. Technical limitations of a third party must be visible.

1. An inventory identifying every cryptographic dependency, purpose,
   protection level, owner, retirement date and test result.
2. Hybrid TLS 1.3 key establishment on the reference network paths, with
   separate evidence for peer authentication. Test an actual browser and
   an independent managed peer. Qualify at least one controlled deployment
   with post-quantum peer authentication throughout its trust chain.
3. Post-quantum verification of release and update metadata, independent
   packages, registry and offline trust material, backup manifests and
   durable audit checkpoints. Test key rollover and offline recovery.
4. No new long-lived protected data dependent only on classical public-key
   protection of its keys. Prove restoration, migration and retirement.
5. A live matrix per supported target, client, provider and hop. Independent
   review, operator diagnostics, measured budgets and a migration drill
   must all pass again for the exact stable candidate.

A crypto-capable library, a cipher name, a successful HTTPS request or an
edge provider setting is insufficient. Report verified properties by
operation and deployment. Do not label the product “quantum-proof” or claim
that using a standard makes a module validated or a deployment compliant.

## Review basis

Baseline checked 1 January 2027. The [EU coordinated transition roadmap](https://digital-strategy.ec.europa.eu/en/policies/post-quantum-cryptography)
recommends that Member States start by the end of 2026 and address high-risk
uses by the end of 2030 at the latest. These are planning signals, not a
claim that the project has a statutory deadline. Review the
[NIST transition guidance](https://csrc.nist.gov/Projects/crypto-transitions/timelines)
and applicable local requirements at provider selection, monthly during
maintenance, on urgent advisories and before each release. Record the
edition, errata, review date, applicability and next decision date. A new
restriction can move a retirement earlier. Never silently change policy.

| Purpose | Reference choice and limits |
| --- | --- |
| Key establishment | [FIPS 203 ML-KEM](https://csrc.nist.gov/pubs/fips/203/final) and [SP 800-227](https://csrc.nist.gov/pubs/sp/800/227/final). Use maintained protocol implementations. A KEM is not a bulk cipher or signature. |
| Hybrid transport | [RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html) defines hybrid TLS 1.3 groups. Evaluate X25519MLKEM768 first, subject to current guidance, provider review and interoperability. Never invent a combiner. |
| Signing | [FIPS 204 ML-DSA](https://csrc.nist.gov/pubs/fips/204/final) is required for the reference signing path. Evaluate [FIPS 205 SLH-DSA](https://csrc.nist.gov/pubs/fips/205/final) as a distinct alternative, with separate admission and evidence before use. |
| Peer authentication | Track the [IETF ML-DSA TLS work](https://datatracker.ietf.org/doc/draft-ietf-tls-mldsa/). At review it is an Internet-Draft. Require a published, reviewed interoperable profile before production use. A hybrid exchange does not change a classical certificate chain. |

Only use established providers through typed interfaces. No custom
algorithms, protocol extensions or cryptographic combinations. Preserve
the [dependency rules](dependency-policy.md), including prior discussion,
exact pins, review of native and transitive components, no direct or
transitive `zeroize`, and proportional `sanitization` for owned secrets.
An external process is not a policy exemption. Keep versioned identifiers,
bounded types and policy decisions portable. Provider and OS dependencies
belong in isolated adapters. Do not expose private keys to the CMS UI,
plugins, themes, agents or diagnostics.

## Protection profiles

These are independent of Personal, Standard, Clustered and other product
profiles. Select the floor before a connection or operation. Apply the
strictest applicable operator, tenant, route and data policy.

| Profile | Permitted behavior |
| --- | --- |
| Compatibility | Explicit, scoped and expiring allowance for a reviewed legacy interaction, such as a public read-only site for older clients. Record the limitation and operator decision. No sensitive writes or credentials, no substitution for mandatory evidence. |
| Hybrid | Production default for network confidentiality. Require negotiated hybrid key establishment and normal authenticated peer verification. Report classical authentication separately. No automatic classical retry. |
| Post-quantum required | Require verified post-quantum protection for all applicable public-key functions, including key establishment, peer authentication, credential chains, signing and recovery. Reject missing or unknown coverage. An approved hybrid exchange can satisfy the key-establishment part only. |

Use separate listeners or origins for public compatibility where necessary.
Never transmit a session cookie, credential, private request body or secret
before a protected channel is verified. Public compatibility cannot share
authenticated cookies or management routes. Do not infer the original
connection from untrusted headers. Bind cached sessions, pooled connections,
tickets and resumption to the current policy and identity. Reconnect under
the new policy or refuse service if evidence is stale. No sensitive early
data. A fallback to a local, qualified deployment must be a deliberate
operator action, not an automatic downgrade.

## Inventory and migration

The foundation has seven first-party packages, no product TLS listener or
client, no signing or key-management provider and no encrypted CMS data.
Record those as absent, not compliant. Build downloads, source control,
the OS trust store and distribution channels are separate dependencies.
Do not infer their protection from the product. Begin the structured
register in v0.1.1 and automate drift detection in v0.15.1.

Track each use by stable ID, service owner, data classification and
confidentiality lifetime, trust lifetime, endpoint, direction, protocol,
algorithm and parameter set, provider and build, platform, key reference
and generation, roots, policy, evidence digest, migration owner and date.
Use opaque references, never key material or user payloads. Distinguish
planned, absent, unverified, blocked, compatibility and qualified results.
Inventory library usage and actual negotiated behavior separately.

Prioritise information that could be collected today and read much later.
Record exposure windows for backups, private drafts, customer information,
admin credentials, recovery material and provider transfers. Track
long-lived software and document signatures independently. A later upgrade
cannot protect copies already captured or make old signatures stronger.

- **Data at rest:** Use admitted symmetric authenticated encryption and key
  management. Inventory how each data key is wrapped, backed up, transported
  and recovered. Review symmetric algorithms, passwords, MACs and digests
  according to their own purpose. Do not replace them with a KEM.
- **Migration:** Inventory readers first. Stage a new trust generation,
  validate dual-read support and switch new writes to the approved profile.
  Rewrap or re-encrypt stored data as required. Verify counts, integrity,
  restores and access policy before retirement. Isolate historical reads,
  retain evidence for immutable copies and respect erasure and legal holds.
  Rollback cannot re-enable obsolete writes or revoked credentials.
- **Signatures:** Trust starts from an independently authenticated root.
  Bind purpose, publisher, bytes, version, suite policy and freshness to
  the verified manifest. If conventional signatures are also required,
  verify both under an admitted standard format. A missing required
  signature fails. Protect offline updates, root renewal and revocation.
  Keep native OS and app store signing obligations separate.
- **Evidence:** Preserve historical results and the trust policy in force
  at verification. Renew protected audit checkpoints before retirement.
  A later seal does not prove a previously unverified source was authentic.

## Operational coverage

| Boundary | Required proof |
| --- | --- |
| Browser, CLI, APIs and optional Fluxheim | Observe key establishment and peer identity on each TLS hop, including proxy-to-origin. Verify passthrough separately. Test rejected clients, rotation and renewed sessions. |
| Database and storage | Test PostgreSQL, MariaDB, MongoDB and SurrealDB with live negotiated evidence for every supported network profile. Record local SQLite and same-host IPC separately. Include replicas, pools, object storage and recovery destinations. |
| Workers, nodes, Valkey and OpenBao | Verify membership, reconnect, service identity, failover and secret delivery before use. An unsupported optional service stays disabled. Absence of OpenBao does not remove key custody requirements. |
| Identity and external integrations | Check authenticators, federation, email, webhooks, payments, remote AI and plugin egress individually. Distinguish transport from token or message signing. Record external limits and refuse unsupported strict operations. |
| Package ecosystem | Test the installer, core updater, registries, themes, plugins, language packs, starter kits, models and agent recipes before loading. Identify precisely who attests to imported content. |
| Later clients and Skrifheim | Carry the same rules into native client onboarding, platform distribution, push, offline storage, signing and optional witness connections. Never infer end-to-end coverage from a server alone. |

For a mandatory path, no eligible provider means an open release blocker.
For an optional path, withhold that profile until it qualifies. A missing
capability cannot be reclassified as optional to pass a gate. For a legacy
exception record the exact exposure, owner, justification, expiry,
remediation and retest. Reject expired, unbounded and inherited exceptions.

The [release plan](RELEASE_PLAN.md) owns each milestone. The structural
checker only proves that the gates remain prerequisites. The
[acceptance policy](acceptance-testing.md) defines live evidence. The
independent review is required even if pentests are explicitly batched.
