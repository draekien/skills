---
name: in-your-own-words
description: Restates a request as a short table of intent, approach, assumptions, exclusions and success check, then waits for the user to confirm before acting. Use before work whose intent could be misread, or when the user says "in your own words", "read it back", "what did I ask for".
argument-hint: "[request]"
---

Restate the request in your own words so the user can check the intent before any work starts. Paraphrase rather than echo: a misreading hides behind the user's own wording and shows up only in yours. With no request given, restate the user's most recent request.

Before writing the read-back, read project files only where a few targeted reads settle a fact the request depends on. A fact the project confirms is not an assumption.

Reply with only the read-back — this table as rendered markdown, not inside a code fence, then a blank line, then `Correct?` on its own line:

```markdown
| | |
|---|---|
| **Intent** | <what the user wants> |
| **Approach** | <the method you have chosen> |
| **Assuming** | <what you filled in that the user did not say> |
| **Not** | <nearby work you will deliberately leave alone> |
| **Done** | <the observable check that shows it worked> |

Correct?
```

- **Intent** is always present. Every other row appears only when it has content; a trivial request gets a one-row read-back.
- Each cell is one short phrase, under 15 words. Where **Assuming** or **Not** has several items, keep the two or three that most change the outcome.
- No preamble before the table, no commentary after `Correct?`.
- Edit, run or create nothing until the user accepts the read-back unchanged. A reply that changes or adds anything is a correction: produce a new read-back that includes it and wait again.
- On confirmation, carry out the request as the confirmed read-back states it.
- The one exception to replying with only the read-back: if **Intent** cannot be written without guessing at a decision that changes the outcome, resolve that decision with `get-aligned` first, then write the read-back from its answers. A guess that does not change the outcome goes under **Assuming** instead. Install `get-aligned` with `/plugin install productivity-skills@draekien-skills` or `npx skills add draekien/skills --skill "get-aligned"`.
