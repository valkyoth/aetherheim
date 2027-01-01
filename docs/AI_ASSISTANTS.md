# Optional AI assistants

Status: pre-1.0 design. No model, runtime, provider or additional dependency
has been selected or approved. See the [version guide](VERSION_PLAN.md)
and [release plan](RELEASE_PLAN.md) for individual handoffs.

## A first use

A Swedish shop owner wants help proofreading product pages. They install
a separately supplied model and an independently authored proofreading
agent from local files, check the publisher and resource requirements,
then try a sample sentence offline. The dashboard lists the tasks the
combination has passed. The owner enables Swedish proofreading for editors
on one site. Editors can select a paragraph, compare individual corrections
and keep the ones they want. The model never gets the customer list.

A writer can use a different model for long posts. A translator can decline
AI and still use the full translation workspace. Installing a better writer
does not replace the proofreader. A missing model leaves the manual controls
in place and explains which optional task is unavailable.

## Four independently versioned parts

| Part | Supplied by | Responsibility |
| --- | --- | --- |
| Agent recipe | Community, operator or Aetherheim | Declarative steps, templates, required inputs, output schema, allowed read requests and limits. |
| Model bundle | Independent model publisher or operator | Data-only weights, tokenizer, capabilities, usage terms and resource requirements for an approved format. |
| Runner or provider | Admitted third party | Run inference in a confined local process or at an explicitly approved remote destination. |
| Aetherheim host | This project | Authorise input, enforce limits, execute the recipe, validate results, show evidence and mediate human review. |

Aetherheim does not train models, implement a tensor engine, import Python
environments or execute model-supplied code. An agent is a bounded workflow,
not a privileged user or a daemon with a site password. Recipes contain no
executable plugins. A plugin cannot acquire inference grants by installing a
recipe. A model cannot supply its own trusted parser. Follow the
[dependency policy](dependency-policy.md) for the runtime, adapters, tools
and any new dependencies. Record independent recipe, model, tokenizer and
dataset licences, usage limits and attribution separately. Permission to
use an artifact does not imply permission to redistribute it.

The portable operation, descriptor and proposal types belong in a focused
`no_std` contract crate with bounded allocation where justified. The
application orchestrator, local process adapter, optional remote adapter
and evaluation fixtures have separate boundaries. Only create those crates
at their implementation milestones. Model and provider types stay outside
the editor, commerce and storage contracts.

## Deployment choices

1. **Off by default.** No bundled model, AI account, model discovery,
   assistant requests, egress, workers or scheduled tasks. Ordinary sites
   work without inference libraries or hardware. Test both a build omitting
   AI adapters and an installed but disabled configuration.
2. **Local only.** An operator selects an admitted runner and imports a
   verified bundle. It works offline on a documented CPU-only reference
   host. Check disk, RAM, context size, concurrency and runtime compatibility
   before load. Refuse an unsupported format or insufficient isolation.
   A timeout or weak model never authorises cloud fallback.
3. **Remote by explicit choice.** Approve an exact endpoint, model, terms,
   data classes, region and limits separately. The owner sees what will
   leave the site. Reject undeclared model changes, unavailable mandatory
   controls and provider-side tool use. An operator-run inference server
   across a network is a remote destination even on a private LAN.

Start with one CPU runtime and one data-only format. Record actual memory,
disk, load time and sustained latency on identified hardware before using
the label “tiny”. No universal size or speed claim. Support on a server OS
does not imply its runner is available. Publish the exact combinations.
A GPU, background downloads and remote accounts are never required for
the reference proofreader.

## Installing and running an agent

- **Intake:** Verify publisher, manifest, hashes, signatures, dependencies,
  licence and quotas before a model is opened. Separate model storage from
  public uploads. A signature identifies the publisher, not the quality of
  a model. Preflight uses synthetic fixtures only. New independent packages
  can earn local approval through a documented, repeatable evaluation with
  operator review. Only project-qualified profiles carry project support.
- **Authorise:** Match task, source and target languages, modality, model,
  tokenizer, recipe, runtime, site, role and policy. Show missing capabilities.
  A spelling model cannot be used for article drafting by renaming it.
  An administrator cannot override host restrictions from the dashboard.
- **Prepare:** Select the smallest useful set of authorised revisions or
  aggregates. Preview the actual fields, redactions, target, limits and
  expected cost. Keep credentials, private messages, raw orders, payment
  data and personal records out of scope. Use separate consent for images.
- **Run:** The host chooses each allowed step, rechecks permissions before
  reads and dispatch, enforces deadlines, reserves cost and cancels revoked
  work. Tool requests are suggestions. There is no shell, arbitrary URL,
  direct SQL, write tool, plugin invocation, recursive agent or hidden memory.
  Do not persist prompts in job logs, crash reports, analytics or audit.
- **Review:** Validate the typed change set against the current source,
  target and allowed fields. Display a diff, uncertainty, source references,
  model identity and limitations. A reviewer can edit, decline, accept part
  into a private draft or undo. Recheck rights and revision at acceptance.
  A reference identifies a source, not a guarantee of factual accuracy.
  Human-only content policies still apply after edits.
- **Withdraw:** Disable per task, site or installation. Stop new work,
  cancel workers and reject late results. Unload the model, clear scratch
  data and follow retention and deletion policy. A cancellation cannot
  recall data already sent remotely. Record this limitation and any pending
  provider deletion. Restore into an inert state until an operator verifies
  model identities, grants, terms, credentials and schedules again.

## What an owner can delegate

| Task | Inputs and useful output | Decision reserved for a person |
| --- | --- | --- |
| Proofread and revise | Selected passage, language and terminology → corrections with explanations or alternative phrasing. | Choose individual changes and check meaning. |
| Draft a post | Brief, selected sources and style guide → outline, full structured article, cited sections and gaps. | Verify facts, accept a draft and separately approve publication. |
| Prepare a recurring column | An expiring schedule and approved collection → one private proposal per period. | Renew scope, review each issue and decide whether to publish. |
| Improve discovery and accessibility | Approved page or derivative → summaries, titles, tags, internal links, alt text and caption suggestions. | Confirm accuracy, context, rights and accessibility. |
| Translate a site | Approved inventory, language pairs and glossary → aligned proposals, omissions, changed-source warnings and private previews. | Resolve conflicts and approve each locale through the ordinary workflow. |
| Review a catalogue | Declared product facts and public presentation → gaps, conflicting specifications and proposed copy. | Verify claims, review copy and fix source data independently. |
| Explain shop performance | Redacted, sufficiently large aggregate snapshots → observations with linked metrics, caveats and suggested experiments. | Decide what to investigate or change. No automatic financial actions. |
| Review site health | Deterministic broken links, stale revisions and missing translations → prioritised editorial work list. | Assign and resolve actual work. |

**Example weekly post.** An editor selects a collection of public release
notes and asks for a Friday digest. Confirmation binds the eligible source
rule, maximum items, recipient inbox, model, cost and expiry. The job
rechecks the editor's permissions, records the current revision list and
skips an empty period. Additional sources or a different destination require
new consent. Retries reuse the period identifier. The scheduler may create
a proposal, never a scheduled publication or outgoing email.

**Example translation.** Choose English as source and Swedish and German as
targets. Preview distinct shared blocks, existing human translations,
untranslated items, excluded fields and estimated work per language.
Resume interrupted runs without silently reprocessing completed items.
Compare each proposed target with its source and the current hand translation.
Preserve links, identifiers, placeholders, amounts, units and product facts.
When one locale is ready, publish it independently if site policy permits.
The language switcher only offers destinations visible to that visitor.
Machine translation is never required to install an interface language pack.

**Example merchant report.** For a consented test fixture, the host counts
120 of 400 eligible visits reaching checkout this week and 160 of 400 last
week. It computes 30% versus 40%, a fall of 10 percentage points. The report
links the metric definition, period, denominator and coverage. The assistant
can suggest inspecting availability or delivery messaging. It cannot infer
the cause from those counts. The host rejects unknown metric references and
renders the numbers, keeping the underlying report usable without AI.
Suppress small or reconstructible groups and identify gaps, late events,
refunds and incompatible currencies. No shopper scoring, personalised
pricing, discount issuance, order changes, refunds or outbound contact.

## Evaluation and release decisions

The [acceptance policy](acceptance-testing.md) applies to every task.
Before testing, record the exact artifact identities, host, operation, input
class, language pair, quality rubric, thresholds, resource ceiling, manual
baseline and held-out examples. Publish limitations alongside measurements.
Re-evaluate after any material model, recipe, prompt, policy, runtime,
destination or terms change. Use repeated trials and independent human review
for variable outputs. Do not require byte-identical prose.

- For corrections measure false changes on clean text, recall, protection of
  names and numbers, and reviewer time saved after corrections.
- For drafts measure evidence coverage, unsupported statements, reference
  accuracy, human correction effort and duplicate proposals.
- For translation use bilingual reviewers and check omissions, terminology,
  placeholders, factual consistency, layout and protected manual edits.
- For merchant advice reconcile every number to an authorised snapshot and
  review whether suggested checks are actionable and appropriately qualified.
- For every task test refusal, cancellation, visibility, stale data and
  resource use. A security failure cannot be averaged away by quality scores.

Before 1.0 require a real offline proofreader on CPU, independent agent
installation, the same recipe on two compatible models, and live qualified
profiles for the named text, translation,
site and commerce tasks. At least one real profile per required task must
work without a hosted provider. Different tasks may require different
models and hardware. Remote inference and image understanding are additional
profiles with their own evidence. If a required profile cannot be admitted
or fails its rubric, report the blocker. Do not count a demo, mocked result
or a disabled feature as completion.

Security reviews should revisit OWASP guidance on
[indirect prompt injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)
and [excessive agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/).
Test the host boundaries even when the model obeys hostile content. The
design makes no claim that prompts alone prevent unsafe output.
