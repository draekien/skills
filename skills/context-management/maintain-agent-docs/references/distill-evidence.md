# Unproven lines

The line is true, literal, short, correctly placed, and states something the agent could not have found. It may still change nothing an agent does. Reading the line cannot settle that. Observing an agent can.

## What qualifies

A line no check can decide, whose effect on behaviour is in doubt. A rule a program can decide is a guardrail candidate first: do not spend a trial on a line a check would replace.

## Getting evidence

Choose the method to fit the line and the budget. Running a task the line governs with and without the line, and reading what past sessions did where the line applied, are two methods, not the only ones. Whatever the method, it has to bear on the difference the line makes: an agent complying while the line is loaded does not show the line caused the compliance.

Run trials in a scratch copy of the repository. A trial that edits the audited documents or code leaves changes the user did not accept.

## Reporting

For every line tested, report the method, what was observed, and what the method could not show. A few runs that behave the same support "no difference observed", never "proven useless": a line that guards against a rare failure shows no difference in most runs.

Report every line not tested as untested. An untested line is not a finding.

## Resolution

Approval. Propose the deletion with its evidence and apply it only when the user accepts. No `--fix` mode applies it, `--fix unsafe` included, because a trial samples behaviour and the deletion reads as clean in the diff whether the trial was right or wrong.

## Evidence standard

Quote the line, and give the method, the observation, and the limit of the method. A deletion proposed without an observation is not a finding: drop it.
