# .skillsrc Specification

## Location

`.draekien/.skillsrc` at the repository root. See [specs/draekien.md](draekien.md) for the directory convention.

## Format

JSON object. Top-level keys are skill names (matching each skill's `name` frontmatter field exactly). Values are objects of skill-defined key-value pairs.

```json
{
  "<skill-name>": {
    "<key>": "<value>"
  }
}
```

## Rules for Skills

**Reading:**

- Use the skill's own `scripts/skillsrc.py --skill <skill-name> get <key>` to read config values (see [Script convention](#script-convention) below).
- If the file or the skill's block is absent, the script falls back to the skill's documented defaults — do not error.

**Writing:**

- Use the skill's own `scripts/skillsrc.py --skill <skill-name> set <key> <value>` to write config values.
- Always confirm any write with the user before executing the script.
- If `.draekien/` does not exist, follow the directory creation protocol in [specs/draekien.md](draekien.md) before running the script.

**Key naming:**

- Use `camelCase` keys. Group related keys under a `camelCase` object and address them with a dotted path.
- Document every key the skill reads or writes in the skill's own reference file. Do not rely on undocumented keys.

## Script Convention

`scripts/skillsrc.py` is authored once, at [specs/skillsrc.py](skillsrc.py), and every skill that reads or writes `.skillsrc` bundles a real byte-identical copy at `scripts/skillsrc.py` inside its own skill directory — never a symlink. Git does not materialize symlinks on Windows without Developer Mode, so a symlinked script ships to the client as a short text file holding its own target path and every skill that runs it fails. A copy also survives installation by any harness, including `npx skills add`, which pulls the skill directory alone. The script is generic: it takes the skill name and key as arguments rather than hardcoding them, so one file serves every skill.

**Interface:**

```
uv run scripts/skillsrc.py --config <path-to-.skillsrc> --skill <skill-name> get <key> [--default <value>]
uv run scripts/skillsrc.py --config <path-to-.skillsrc> --skill <skill-name> set <key> <value> [--json]
```

**Implementation rules (in [specs/skillsrc.py](skillsrc.py)):**

- `<key>` is a key in the skill's block, or a dotted path to a nested key: `pr.draft` addresses `{"<skill-name>": {"pr": {"draft": ...}}}`.
- `get`: read the named skill's block, print the key's value — a string as-is, any other value as JSON; print `--default` (or `""` if omitted) if the file or key is absent; exit 0.
- `set`: parse existing JSON → merge only the named key → rewrite the file; exit 0. The value is stored as a string, or parsed as JSON with `--json`. A dotted path through a key that holds a non-object value, or an invalid `--json` value, exits 2.
- `dependencies = []` — stdlib only (`json`, `pathlib`, `argparse`).
- Exit codes: 0 success, 2 usage error, 3 config file unreadable or not valid JSON.

**Adding a new skill:**

1. Copy the script into the skill's `scripts/` directory: `cp specs/skillsrc.py skills/<bucket>/<skill>/scripts/skillsrc.py`.
2. Run `uv run tests/check-shared-scripts.py` to confirm the copy matches. Any later edit to `specs/skillsrc.py` is propagated with `uv run tests/check-shared-scripts.py --fix`.
3. Invoke with `--skill <skill-name>` and the key documented in [Registered Keys](#registered-keys) below.

See `skills/software-design/module-design/scripts/skillsrc.py` and `skills/software-design/ubiquitous-language/scripts/skillsrc.py` as reference copies.

## Example

```json
{
  "module-design": {
    "specsDir": "architecture/designs"
  },
  "another-skill": {
    "outputFormat": "markdown"
  }
}
```

## Registered Keys

Skills that use `.skillsrc` must register their keys here.

| Skill | Key | Type | Default | Description |
|-------|-----|------|---------|-------------|
| `module-design` | `specsDir` | string | `docs/designs` | Directory (relative to repo root) where design specs are written |
| `module-design` | `subagentModel` | string | empty | Model every `--runner subagent` critique round is dispatched to; empty leaves the choice to the skill's critique brief |
| `ddd-modular-monolith` | `architectureDir` | string | `docs/architecture` | Directory (relative to repo root) where the module map and per-module architecture specs are written |
| `ddd-modular-monolith` | `subagentModel` | string | empty | Model every `--runner subagent` critique round is dispatched to; empty leaves the choice to the skill's critique brief |
| `ubiquitous-language` | `dictionaryPath` | string | `.draekien/ubiquitous-language.yaml` | Path (relative to repo root) to the ubiquitous language YAML dictionary |
| `break-down-prd` | `outputDir` | string | `.draekien/break-down-prd` | Directory (relative to repo root) where PRD breakdowns are written; the skill appends `/<prd-slug>/` per breakdown |
| `skill-evals` | `outputDir` | string | `.draekien/skill-evals` | Directory (relative to repo root) where eval state is written; the skill appends `/<skill-name>/` per evaluated skill |
| `transcribe-video` | `whisperModel` | string | `base` | Preferred Whisper model size (`tiny`, `base`, `small`, `medium`, `large`) |
| `todo` | `backend` | string | none | Where todos are tracked: `markdown`, `github`, or `linear` |
| `todo` | `markdownPath` | string | `docs/todos` | Markdown backend location — a directory under `file-per-todo`, a file path under `single-file` |
| `todo` | `markdownLayout` | string | `file-per-todo` | Markdown backend layout: `file-per-todo` or `single-file` |
| `todo` | `githubLabels` | string | `todo` | Comma-separated labels applied to every captured GitHub issue |
| `todo` | `linearTeamId` | string | none | Linear team the captured issues belong to |
| `todo` | `linearProjectId` | string | empty | Optional Linear project to file captured issues under |
| `prompting` | `outputDir` | string | `.draekien/prompting` | Directory (relative to repo root) where prompts are saved, one `<prompt-slug>/` directory per prompt holding `prompt.md` and `record.md` |
| `using-subagents` | `maxConcurrentAgents` | string | `4` | Positive integer: the most agents running at once on leaves whose reports are judged one by one; mechanical fan-out is not capped by it |
| `deliver` | `defaultMode` | string | `gated` | Mode a run uses when no mode flag is given: `gated` or `auto` |
| `deliver` | `deferral` | string | `user` | Who may leave a correct review finding unfixed: `user` or `agent` |
| `deliver` | `pr.babysit` | boolean | `true` | Whether a run waits for the merge after opening the PR; `false` ends the run once the PR is open |
| `deliver` | `pr.reviewer` | string | empty | Handle to request a PR review from, passed to the host unchanged; empty requests none |
| `deliver` | `pr.draft` | boolean | `false` | Whether the PR is opened as a draft |
| `deliver` | `worktree.enabled` | boolean | `false` | Whether each task's branch is created in a new worktree |
| `deliver` | `worktree.dir` | string | `../<repository directory name>-worktrees` | Directory (relative to repo root) new worktrees are created under |
| `plain-language` | `overridesPath` | string | `.draekien/plain-language.json` | Path (relative to repo root) to a JSON file of extra dictionary entries merged over the linter's built-in dictionary |

## Deprecated Keys

| Old key | Replaced by | Migration |
|---------|-------------|-----------|
| `with-ubiquitous-language` | `ubiquitous-language` | The skill was renamed when it moved to the `software-design` bucket. `ubiquitous-language` detects the old block on its next run and offers to migrate it; see that skill's `references/skillsrc-migration.md`. |
