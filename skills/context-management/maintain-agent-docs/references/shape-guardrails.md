# Guardrail candidates

Prose asks an agent to remember a rule on every turn and hopes it complies. A guardrail makes the rule impossible to break quietly. Where a rule can be enforced mechanically, the prose is a weaker copy of a check that does not exist yet.

## What qualifies

A rule is a candidate when all three hold:

1. **Mechanically decidable** — compliance can be determined from the code, not from intent. "Name exported functions in camel case" qualifies; "keep modules cohesive" does not.
2. **Worth catching every time** — the rule is violated by accident rather than by exception, and a violation costs something.
3. **Currently enforced only by asking** — nothing in the repository already fails when it is broken. A rule with an existing check does not need prose at all; that is a restated discoverable.

Rules that fail the first test are the majority, and they are exactly what prose is for. Do not stretch a judgement rule into a mechanical one to produce a finding.

## Choosing the mechanism

| Mechanism | Fits when | Cost |
| --- | --- | --- |
| **Type or schema constraint** | The rule can be made unrepresentable rather than checked — a required field, a closed set of values, an illegal state | Highest leverage where it fits, since violation stops being possible |
| **Formatter or linter rule** | The rule is a property of source text or syntax — naming, imports, forbidden constructs, required annotations | Lowest. Runs locally and in review, output points at the line |
| **Static analysis or architecture check** | The rule is about dependency direction or reach across module boundaries | Needs configuration and a place in the pipeline |
| **Test** | The rule is about behaviour or structure at runtime — a boundary not crossed, a contract upheld, a migration applied | Runs with the suite, and expresses rules no linter can |
| **Pipeline or hook check** | The rule concerns artefacts rather than code — commit format, generated files not hand-edited, a file that must accompany a change | Cheap, but only fires where it is installed |
| **A skill** | The rule needs judgement applied consistently rather than a pass or fail verdict | Not enforcement. The right answer when the rule is a process, not a property |

Prefer the mechanism closest to the moment the rule is broken — the rows run in that order, and it is the order to try them in. A rule caught by a type is better than one caught by a test, which is better than one caught in a pipeline, because the feedback reaches whoever broke it while they are still holding the context.

Name the mechanism by what it decides rather than by a product: which linter, which runner, which pipeline is this repository's own decision, and a recommendation that names one is guessing at a stack.

## Below enforcement

The table stops where enforcement stops. Two tiers sit beneath it, and neither fails when the rule is broken — both ask an agent to remember.

| Tier | Choose when |
| --- | --- |
| **Prose, loaded on demand** | The rule needs judgement, and the tasks that need it can be named |
| **Prose, always loaded** | The rule needs judgement, and every task needs it |

A rule reaches prose by failing every test above it, not by being written down first. The descent runs one way only: a rule that could fail mechanically is misplaced in prose however well the prose is written, and a rule that genuinely needs judgement is not improved by being forced into a check.

Where a rule fails every test above, this class is finished with it. Which of the two prose tiers it then belongs on is the load-on-demand extraction class's question, answered on its own evidence — and a rule that should have been a check needs no destination at all, so this class never reaches for one.

## What the prose becomes

Once a rule is enforced, the prose line is deleted. It is then a discoverable — the check states the rule, and the failure message teaches it at the moment it matters. Keep a line only where the check cannot explain itself: if the failure would leave a reader unable to tell what to do instead, the guidance that survives is the remedy, not the rule.

## The finding

Name the rule, the mechanism, where the check would live, and what happens to the prose. A guardrail is a change to the repository's tooling, so stop there unless the user authorised the build with `--fix unsafe` or by accepting this finding.

## Building the check

1. Build it with tooling the repository already has, and wire it into something the repository already runs. A check nothing runs enforces nothing. Where it needs a new tool or a new pipeline, file a plan and leave the prose.
2. Show it failing on a violation, made in a scratch copy, and passing on the current code.
3. Then delete the prose, keeping only what the failure message cannot state.

A check that does not fail on the violation is removed and the prose stays. A check that fails on the current code has found existing violations: report them, remove the check, leave the prose, and file a plan. Changing the code to make the check pass is not part of this audit.

Report each built check with its files and both runs.
