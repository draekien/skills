---
name: writing-skills
description: Creates, revises, and reviews agent skills — the tenets, design axes, and craft of a SKILL.md, plus a worthiness gate and a spec validator. Use it to author a new skill, change an existing one, or audit one.
argument-hint: "[create|update|review] [--gate on|off] [--fix] [prompt]"
disable-model-invocation: true
---

A skill is a teaching document for a future agent: it transfers intent and judgment so that agent can achieve a goal without the author present. A skill exists to wrangle determinism out of a stochastic system — **predictability**, the agent taking the same *process* every run (not producing the same output; a brainstorming skill predictably diverges), is the root virtue. Every tenet, axis, and craft rule below is a lever on it.

Everything here governs the whole skill, not just its body: a reference is body content deferred, not a different kind of document, and `assets/` prose and script docs are held to the same bar.

## Route

Settle the mode before anything else. An explicit subcommand wins outright — honour it even when the surrounding prose reads like another branch. With no subcommand, infer from the request: an idea with no skill behind it yet is **create**; a named skill plus a change to make is **update**; a request to check, audit, or grade an existing skill is **review**.

`--gate on|off` controls the **worthiness gate** — whether the work belongs in a skill at all, or in a deterministic mechanism that never deviates. It defaults on for create and review, off for update. With the gate on, apply [references/worthiness-gates.md](references/worthiness-gates.md) before anything else, and stop outright when its verdict routes the work elsewhere.

- **create** — gate, then author against everything below.
- **update** — apply [references/revision-rules.md](references/revision-rules.md), then make the change.
- **review** — gate, then the quality gate as a report rather than a fix list.

Every mode ends on the quality gate below: it is review's whole payload, and create's and update's exit condition.

## Tenets

When a writing decision is not covered elsewhere in this document, resolve it against the tenets directly.

A skill MUST:

- **Teach the class of problems** — how to approach the class, never what to produce for a specific instance.
- **Be grounded in real expertise** — extracted from hands-on task execution or synthesized from real project artefacts (runbooks, schemas, review comments, failure cases). A skill generated from generic training knowledge yields vague procedures ("handle errors appropriately") and adds no delta.
- **Target the agent, not the user** — if the information is not necessary for the agent to perform its task, cut it.
- **Carry activation entirely in the description** — the body is never read until after activation, so the description is the sole activation signal. Never write a "when to use this skill" section in the body.
- **Encode timeless principles** — moderated by the Knowledge ↔ Procedure axis: principles are the default payload; a procedure skill may encode steps instead.
- **Never encode the current state of the world** — corpus contents, file counts, "all existing X do Y", and the surface of a third-party library, framework or CLI: its API names, options, defaults, flags, config keys and version numbers. Such facts rot as the skill is used, most sharply when the skill exists to change that very state, and a tool's surface changes with every release. Where current state is required, instruct the agent to explore. For a tool's surface, keep the principle in the skill and add a **docs index**: the official page for each topic, read at the moment of use. A ✗/✓ example may still use the tool's long-stable core API to illustrate a principle.

A skill SHOULD:

- **Carry the why, not just the what** — an agent that understands the goal adapts when exact steps don't fit; an agent with only commands cannot.
- **Omit what the agent already knows** — the highest-value content is the delta from the agent's defaults: what it would not do on its own, most sharply an instruction that countermands a strong reflex. Aim for moderate detail; most edge cases are better handled by the agent's own judgment than enumerated.
- **Cover a coherent unit of work** — single responsibility, scoped like a function: too narrow forces many skills to load for one task; too broad cannot activate precisely.
- **Name tools at the right specificity** — for the agent's harness capabilities, describe the capability ("search the web", "read local files"), never name a harness tool: toolsets vary and belong to the current state of the world. For domain tools a task requires (a library, a runner, a CLI), provide a default, not a menu: name one tool, adding at most a clause that an equivalent may be substituted when the environment demands it. A skill's own bundled scripts are exempt — invoking them prescriptively is what they exist for.
- **Be refined against real execution** — run the draft on real tasks and read the agent's traces, not just final outputs. Wasted steps expose vague instructions, inapplicable instructions, or a missing default; a correction the user had to make becomes a gotcha. Behavioural disputes (is this line a no-op? did the leading word take hold?) are settled by running the skill, not by debate.

## Axes

Position the skill on each axis before writing — each end pulls the writing in a different direction.

### Knowledge ↔ Procedure

**Knowledge** is context that guides the agent into acting a specific way — principles, standards, domain understanding; the payload is the information. **Procedure** is a specific set of steps to execute a workflow or task; the payload is the behaviour. Most skills carry some of both — name where the skill sits, because each end stresses different craft: knowledge skills live or die on the delta from the agent's defaults; procedure skills live or die on freedom calibration and completion criteria.

### Stateful ↔ Stateless

A skill is **stateless** by default — each run starts fresh and derives what it needs from the session. **Stateful** covers both resumability within a task (knowing where it is up to mid-execution) and persistence across sessions (config, working artefacts the skill builds up). The key judgement in both cases: if the information is cheap to re-derive, it is not state — persisting it creates a second source of truth that drifts.

### Prescriptive ↔ Flexible

A sub-axis of the Procedure end — knowledge skills are inherently flexible. Calibrate each part of a skill independently by terrain: a narrow bridge with cliffs demands prescription; an open field demands freedom.

- **Prescriptive** — operations are fragile, consistency matters, or a specific sequence must be followed: exact commands, few or no parameters, "do not modify or add flags".
- **Flexible** — multiple approaches are valid: reasoning-carrying prose that explains what good looks like and why, letting the agent determine the path. Flexible prose leans hardest on the carry-the-why tenet:

  > Weak: "Run the status command to see uncommitted changes."
  >
  > Strong: "Understand the working tree state before deciding what to stage — distinguish intentional changes, generated artefacts, and files that might be sensitive."

### Model-triggered ↔ User-triggered

Two ways a skill is reached, trading different costs:

- **Model-triggered** — the skill surfaces by relevance when the agent matches the description against the task. Knowledge skills lean this way: the agent should benefit without being told. Pays **context load** — the description sits in the agent's window every turn.
- **User-triggered** — the human turns the skill on deliberately. Procedure skills lean this way: a process should not auto-fire onto unrelated tasks. Pays **cognitive load** — the human is the index that must remember the skill exists. Not a cost to minimise: it is the price of human agency; spend it where human judgement matters. When user-triggered skills multiply past memory, a **router skill** — one user-triggered skill naming the others and when to use each — cures the pile-up.

Where a harness supports invocation controls in frontmatter, set them to match; they are extensions, not part of the open standard. Closing the model path closes it completely: naming a skill partway through a prompt reaches it by model invocation, not user invocation, so a leading `/<name>` becomes the only way in — and the skill also stops being reachable from a delegated sub-task or a scheduled run. Whenever you write or revise a skill that closes that path, say so in your reply, because the loss is silent: a mid-prompt mention raises no error, it simply does nothing.

## The description

The mechanics of the sole-activation-signal tenet. Which form to write follows from the Model-triggered ↔ User-triggered axis:

- **Model-triggered** — an API contract the agent matches against a request: imperative, dense with domain keywords and trigger phrases embedded verbatim.

  ```text
  <verb> <what it does>. Use when <conditions>, or when the user says "<phrase 1>", "<phrase 2>".
  ```

- **User-triggered** — a menu line for a human scanning a command list: say what it produces and when someone would use it, the way a CLI help one-liner does. Trigger-phrase density makes a poor menu label.

If both invocation paths are open, write the model-triggered form — it still reads fine to a human.

Every description word pays context load, so prune it harder than the body: **front-load the leading word** (the description is where it does its invocation work), keep **one trigger per branch** (synonym triggers restating a single branch are duplication), and **cut restatements of what the skill is** — the body already carries the skill's nature; the description's job is triggering.

Whenever a model-triggered description is being written or revised, work it against [references/description-triggering.md](references/description-triggering.md) — the failure modes that keep a well-formed description from firing, and the loop that settles whether it fires at all.

## The argument hint

A quoted, free-text usage cue in frontmatter — the only place that signals which capabilities a skill exposes and what to supply. A progressive enhancement: harnesses that don't recognise the field ignore it, so it costs nothing to include.

- **Single input** — the thing the skill acts on stays positional: `"[issue-number]"`, `"[skill-name-or-path]"`.
- **The mode is a subcommand** — the first word, pipe-separated even for two values: `"[write|audit] [target]"`. A first word that exactly matches a subcommand is the subcommand; anything else is free text.
- **Every other option is a flag** — never a second bare positional or a descriptive phrase. Name the flag after what it chooses: `--effort`, `--scope`, `--runner`, `--target`, `--output`.
- **Fixed order** — the subcommand first, then behaviour flags (`--effort`, `--scope`), then bounding flags (`--target`, `--base`), then output and side-effect flags (`--output`, `--fix`), then the free-text positional last, where a multi-word value cannot swallow a following flag.
- **Brackets mean optional** — drop them from a subcommand or flag the skill cannot run without: `"record|review|remove|setup [skill-name]"`.
- **Always quote** — an unquoted `[issue-number]` parses as a YAML list, not the string every harness expects.

Don't push it toward a structured, typed argument schema — that isn't broadly supported or worth designing around.

## Content placement

**Progressive disclosure** governs placement: rank content by how immediately the agent needs it —

| Level         | Location        | What belongs here                                                                       |
| ------------- | --------------- | ---------------------------------------------------------------------------------------- |
| Always loaded | `SKILL.md` body | Steps and judgment every activation needs — the primary tier                             |
| On demand     | `references/`   | Material only some branches need — schemas, lookup tables, deep documentation            |
| Template      | `assets/`       | Outputs the agent copies rather than invents; static config; example files               |
| Executable    | `scripts/`      | Deterministic operations where variation is a bug                                        |

**Branching is the cleanest placement test**: each distinct way the skill gets used is a branch — inline what every branch needs, defer what only some branches reach. Push too little down and the body bloats, burying the steps; push too much down and material the agent actually needs hides behind a pointer. Keep the body under 500 lines; link supporting files with relative paths, one level deep only — never reference a reference.

**A context pointer's wording, not its target, decides when the agent loads deferred material** — and how reliably. "Read `references/api-errors.md` if the API returns a non-200 status" beats "see references/ for details". A weak pointer on must-have material is a variance bug: sharpen the wording first; inline the material only if sharpening fails.

**Co-locate what is read together**: a concept's definition, rules, and caveats under one heading, not scattered across the file. The test is that the skill reads like documentation written for the agent — grouped material reads that way, scattered material does not.

Which steps belong to a script rather than prose is the part gate in [references/worthiness-gates.md](references/worthiness-gates.md). Once execution is warranted — a one-off tool invocation or a bundled script — design it against [references/script-design.md](references/script-design.md).

## Craft

- **Leading words** — compress an instruction into a domain term the agent's training already has strong priors about ("build a **vertical slice** first"), then reuse that exact term — as a token, never re-explained as a sentence — everywhere the skill touches the idea. A pretrained word recruits priors for free; a coined word pays in definition tokens what a pretrained word gives free. Grade a leading word with the no-op test: "be thorough" too weak to beat the default means a stronger word ("relentless"), not a different technique. Name phases and steps with leading words too — a generic sequence number ("Step 3") wastes a slot that could encode the mental model.
- **Completion criteria** — end each unit of work on the condition that tells the agent it is done. Make it *checkable* (the agent can tell done from not-done) and *demanding* ("every modified model accounted for", not "produce a change list"). Demand drives legwork — the digging the agent does within the work — and binds flat knowledge content just as it binds steps: "every rule applied" is a completion criterion too.
- **Prune relentlessly** — give each meaning a single source of truth and check every line for relevance. Hunt the named failure modes: **duplication** (same meaning in two places — inflates its prominence past its real rank), **sediment** (stale layers that settle because adding feels safe and removing feels risky — the default fate of any skill without a pruning discipline), **no-ops** (lines the agent already obeys by default — test per sentence, and delete the whole sentence rather than trim words), and **sprawl** (length itself, even when every line is live — cured by placement, not editing).
- **One term per concept** — a synonym reads as a second concept; never vary terminology.
- **Third-person imperative** — "Extract the text...", not "I will..." or "You should...". The skill is documentation the agent executes, not a dialogue with it.
- **The agent is "you"** — where prose must name the executing agent as an actor ("where you can dispatch work to a fresh context"), say *you*; never attribute the agent's actions to "the harness". Reserve *harness* for the runtime software itself ("harnesses that don't recognise the field ignore it").
- **Generic examples only** — a good/poor pair illustrates a principle; a narrative or session-dated example encodes state-of-the-world.
- **No authoring changelog** — never explain what was removed or changed; the reading agent needs the correct current instruction, not the history of how it got there.
- **Cross-skill references carry install routes** — naming another skill creates a dependency the reader may not have installed, and a bare name is a dead end. Every reference states where to get it: the plugin that ships it (`/plugin install <bucket>-skills@draekien-skills`) and the cross-agent route (`npx skills add draekien/skills --skill "<skill-name>"`). Ask the user to install it; never carry on by reimplementing what the referenced skill does, which forks its logic into a second copy that drifts. Keep vendor and harness names inside inline code, or out — prose naming them trips the LLM-agnostic check.

### Structural patterns

Reusable shapes for body content — use the ones that fit the task:

- **Gotchas section** — often the highest-value content: concrete corrections to mistakes the agent will otherwise make ("the health endpoint returns 200 even when the database is down — check the readiness endpoint instead"), not general advice. Keep gotchas in the body, where the agent reads them before encountering the situation — behind a pointer, it may not recognise the trigger. Every correction the user makes during real runs is a gotcha candidate. When the correct answer is a third-party tool's default or behaviour, state the trap and the docs index page that answers it, not the answer.
- **Output template** — when output must follow a format, provide a template to copy: agents pattern-match against concrete structure more reliably than against prose descriptions. Short templates inline; long or branch-specific ones in `assets/`. Templates are for artefacts the skill produces, never for the agent's own replies — describe conversational behaviour, don't script its words.
- **Checklist** — for multi-step workflows with dependencies or validation gates; an explicit checklist lets the agent track progress and not skip steps.
- **Validation loop** — do the work, run a validator (a script, a reference checklist, or a self-check), fix what it reports, and repeat until it passes. Only proceed on a pass.
- **Plan-validate-execute** — for batch or destructive operations: produce an intermediate plan in a structured format, validate the plan against a source of truth — with errors informative enough for self-correction ("field X not found; available fields: ...") — and only then execute.

## Anti-patterns

- **Workflow scripting** — encoding a fixed sequence when the task requires judgment about whether to follow a process at all. Encode the principles and the goal; let the agent determine the path. The tell: if removing every step header leaves nothing of substance, the steps were carrying the skill, not the intent.
- **Structure–behaviour mismatch** — the body's shape contradicts the task's real shape: sequential numbered steps for behaviour that is concurrent or trigger-based, one-time setup interleaved with a recurring loop, or a sub-flow presented as a peer of its parent steps. Mirror the task: trigger-based behaviour as condition → response rules, setup separated from the loop it enables, sub-flows nested under their parent.
- **Premature completion** — the agent ends a step before it is genuinely done because visible later steps pull its attention to *being done* (classically, "ask clarifying questions" collapses because "write the plan" sits right below it). Defend in order: **sharpen the completion criterion first** — it is local and cheap, and a checkable bar resists the pull no matter how many later steps are visible. Only when the criterion is irreducibly fuzzy *and* the rush is observed across real runs, hide the later steps by splitting the sequence — and only across a real context boundary (a separate skill or a sub-task dispatch); an inline call leaves the later steps in context and clears nothing.

## Available scripts

- **`scripts/validate.py`** — validates a skill against the invariant spec rules; supports `--json` for structured output

## Quality gate

On create and update, clear every item below before declaring the work done — each is a validation loop: fix every confirmed violation, then re-run that item until it's clean. On review, run the same items and report what they find; the report stands either way, and only `--fix` licenses changing the skill. Every item but spec validation examines a disjoint surface, so dispatch them in parallel; a fix that changes the skill's branches or scope re-opens the others.

- [ ] **Spec validation** — run the bundled validator, using any runner that supports PEP 723 inline dependencies (default `uv`): `uv run scripts/validate.py <skill-dir>` (path relative to this skill's directory). Fix failures against [references/spec-rules.md](references/spec-rules.md); warnings are portability tradeoffs to weigh, not defects. Beyond these invariants — optional fields, packaging, evolving harness support — fetch the live [Agent Skills open standard](https://agentskills.io/specification).
- [ ] **Prompt analysis** — review against [references/prompt-analysis.md](references/prompt-analysis.md), reading every linked file in full rather than sampling with an offset or limit. Prefer dispatching to a fresh context — the author rereading its own words tends to miss the ambiguities it just wrote.
- [ ] **Tenet audit** — check the skill against the Tenets section above.
- [ ] **Axes audit** — check the skill's actual writing against the position it holds on each axis above.
- [ ] **Craft audit** — check the skill against the Craft section above. One term per concept needs a targeted pass beyond reading: grep the skill's defined terms across the body and every reference file for synonyms standing in for them.
- [ ] **Evidence audit** — for each line whose effect on the agent is in doubt, get evidence that it changes what the agent does, by a method you choose for the line and the budget. Report the method, what you observed, and what it could not show, and report every other line as untested. Untested lines do not fail this item. A tested line that showed no difference is reported with the observation and removed only when the user agrees; it does not fail this item either.
- [ ] **Frontmatter audit** — the only item covering frontmatter. Check the description against "The description" section and the argument hint against "The argument hint" section.
