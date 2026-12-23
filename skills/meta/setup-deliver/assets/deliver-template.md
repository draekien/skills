---
name: deliver
description: "Takes a <repository name> task from request to merged PR: understand it, design it, implement it, simplify and review it, prove it and raise the PR, babysit the PR until the user merges, then clean up. Runs gated or auto; set-default changes the defaults."
argument-hint: "[set-default] [--mode gated|auto] [--gated|--auto] [--deferral user|agent] [--babysit|--no-babysit] [--reviewer <name>] [--draft|--no-draft] [--worktree|--no-worktree] [--worktree-dir <path>] [task-description-or-issue]"
disable-model-invocation: true
metadata:
  generated-by: setup-deliver
---

# Deliver a task

Run the phases in order. Each ends on a completion criterion; do not start the next phase until it is met.

## Repository facts

- **Check commands** — `<check commands>`, run from the repository root.
- **Scratch directory** — `<scratch directory>`, git-ignored. Every screenshot, capture script and backup copy goes here.
- **Base branch** — `<base branch>`, the branch every task branch starts from.

## Settings

Resolve every setting before **Resume**. A flag on this invocation wins; otherwise the value in `.draekien/.skillsrc`; otherwise the fallback. Read each stored value with `uv run <skill directory>/scripts/skillsrc.py --config .draekien/.skillsrc --skill deliver get <key> --default <fallback>`. If the script exits non-zero, stop and quote its message; never fall back silently.

| Key | Fallback | Flags |
| --- | --- | --- |
| `defaultMode` | `gated` | `--mode gated`, `--mode auto`, `--gated`, `--auto` |
| `deferral` | `user` | `--deferral user`, `--deferral agent` |
| `pr.babysit` | `true` | `--babysit`, `--no-babysit` |
| `pr.reviewer` | `""` (request no reviewer) | `--reviewer <name>` |
| `pr.draft` | `false` | `--draft`, `--no-draft` |
| `worktree.enabled` | `false` | `--worktree`, `--no-worktree` |
| `worktree.dir` | `<worktree directory fallback>` | `--worktree-dir <path>` |

`--<mode>` is shorthand for `--mode <mode>`. Two flags that set the same key to different values, a mode other than `gated` or `auto`, or a `deferral` other than `user` or `agent`, stop the run: name the conflict and ask which the user meant.

## Modes

- **gated** — when a phase meets its completion criterion, report what it produced and wait for the user to say continue before starting the next phase.
- **auto** — start the next phase as soon as the current one meets its completion criterion. Stop only where a phase needs the user — confirming scope, a business decision, a finding **Deferral** puts to them, a review comment that turns on one, any other completion criterion that is a user confirmation, and the merge — and at the stops **Settings** and **Resume** name.

A phase that ends the turn ends the run in both modes; the next invocation resumes it.

## Deferral

`deferral` sets who may leave a correct finding unfixed. A finding that is wrong, including one that only asks for what a repository rule forbids, is rejected with the evidence that shows it. A real defect whose suggested fix a rule forbids is still a correct finding: fix it another way.

- **user** — fix every correct finding. When you cannot fix one without the user's decision, or would leave it for any other reason, ask the user before the PR opens, all such findings in one question, or as soon as one arises once the PR is open.
- **agent** — you may also skip a finding with a stated reason: it needs a decision reserved for the user, it contradicts a repository rule or the agreed design, or it costs more than it saves. Never skip a correctness finding on cost.

Under either value, a success criterion you cannot meet goes to the user before the PR opens, only the user drops or changes one, and you record a follow-up task or file an issue only when the user asks.

## Set defaults

`/deliver set-default` followed by flags from the **Settings** table writes each flag's value as the stored default, and runs no phase. The typed command is the user's confirmation; write without asking again. If `.draekien/` does not exist, confirm creating it first. `--reviewer ""` stores the empty string, which requests no reviewer.

Write strings as they are and booleans with `--json`:

```text
uv run <skill directory>/scripts/skillsrc.py --config .draekien/.skillsrc --skill deliver set defaultMode auto
uv run <skill directory>/scripts/skillsrc.py --config .draekien/.skillsrc --skill deliver set pr.draft true --json
```

With no flags, report every setting's resolved value and where it came from, and change nothing: read each key with `--default __unset__` first — that output means the fallback applies — and stored otherwise.

Completion criterion: every flag given is stored and read back with the value given, or, with no flags, every key in **Settings** is reported.

## Resume

If this task already has a branch, a design, commits or an open PR, tell the user which phase you infer it is in and why, and wait for their confirmation before skipping **Understand** or **Design** — their completion criteria are user confirmations, which leave no artefact to check. If the task has an open PR, resume at **Babysit**; once the host reports it merged, resume at **Clean up**.

**Missing provider**: if a skill this file calls is not available in your session, stop and give the user its install routes; never do its work from memory. A phase that names what to do without its provider follows that instead.

## Understand

<Provider call, with install routes if user-installed, or inline guidance built from this repository's facts: where tasks come from (issue tracker, task files), which decision records and docs to read for the area the task touches.>

Put every business decision — one that depends on how the user wants the product to work, which no repository source settles — to the user. Technical decisions are yours.

Completion criterion: the user has confirmed the scope (in and out) and the success criteria, each observable in a test or the running app, and no business decision is open.

## Design

Before writing any file, put the work on the task branch. If the task already has one, check it out. Otherwise create it from the **base branch**: <this repository's branch naming rule, and the check that the working tree is clean before creating>. With `worktree.enabled` true, the task branch — new or existing — lives in the worktree at `<worktree.dir>/<branch name>`, with `worktree.dir` relative to the repository root: create that worktree when it does not exist, and work there.

<Provider call, or inline guidance: where designs are recorded, at what scale, and the rule for when the code shows the design is wrong.>

Completion criterion: the work is on the task branch, and the design covers every success criterion<, and the provider's gate is passed>.

## Implement

<Provider calls, or inline guidance. Red-green-refactor unless an instruction file names another discipline — cite it here. A bug fix starts from a test that fails before the change. Name the instruction-file rules that apply before edits, by file and section.>

Run the **check commands**.

Completion criterion: every success criterion maps to a passing test or is listed for **Prove**, and the **check commands** exit 0.

## Simplify and review

<Provider calls, in order, each reviewing the output of the one before.>

Completion criterion: every finding is applied, rejected with evidence, or skipped as **Deferral** allows, and the **check commands** pass on the committed head.

## Prove

<Provider call, or inline guidance: how to run the app or exercise the change, what evidence to capture, how to attach it to the PR.>

Proof is evidence a reviewer can check without re-running the change. Quote counts, exit codes and observed values; show visible behaviour as a screenshot or recording; exercise every affected behaviour you can, and list under **Not covered** only what you could not, each entry naming what prevented it.

Open the PR <with the repository's PR template, or [assets/pr-body.md](assets/pr-body.md)>, titled `<title convention>` — as a draft when `pr.draft` is true. When `pr.reviewer` is set, request a review from that handle, passed to the host exactly as stored.

Completion criterion: the PR is open, in the draft state `pr.draft` names, with a review requested from `pr.reviewer` when it is set, and its body shows the proof, the check results, the rejected and skipped review findings with their reasons, and the **Not covered** list.

## Babysit

With `pr.babysit` false, report the PR and end the turn; the user re-invokes `deliver` after merging, and the run resumes at **Clean up**.

<Provider call or inline guidance for the waiting mechanism. Point to references/ here if the procedure is long.>

When the session offers no way to watch a PR or schedule a wake-up, report the PR's state and end the turn; the user re-invokes `deliver` to resume here.

Never merge, approve or close the PR. Respond to each event:

- **A check fails on code the branch changed** → fix it and push.
- **A check fails on code the branch did not touch** → report the check and its failure to the user.
- **A technical review comment you agree with** → fix it, push, reply with the commit, and resolve the thread.
- **A review comment that is wrong** → reply with the evidence and leave the thread open.
- **A correct review comment you would not fix** → handle it as **Deferral** says. If it is then fixed, follow the bullet for a comment you agree with; if it stays unfixed, reply with the reason and leave the thread open.
- **A review comment that turns on a business decision** → pause and put the decision to the user.
- **The PR conflicts with the base branch** → merge or rebase onto the **base branch** as the repository's conventions say, run the **check commands**, and push.
- **The PR is closed without merging** → report it to the user and end the run; run no **Clean up**.

Completion criterion: the host reports the PR merged, the host reports it closed without merging and the user has been told, or `pr.babysit` is false and the user has the PR link.

## Clean up

Start only after the host reports the PR merged.

<Repository specifics: proof-media locations outside the **scratch directory**, worktree removal, branch deletion given the host's merged-branch setting, and the tracker's done state.>

Completion criterion: the **scratch directory**'s contents, proof media, the worktree at `<worktree.dir>/<branch name>`, the local branch and the remote branch are each removed or confirmed absent, and the issue is in its done state.

## Gotchas

<Repository-specific corrections found while generating this skill, one bullet each. Delete this section if there are none.>
