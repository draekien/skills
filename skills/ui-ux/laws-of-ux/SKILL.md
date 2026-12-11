---
name: laws-of-ux
description: Applies the Laws of UX — Fitts's, Hick's, Jakob's, Miller's, Tesler's, Peak-End, the Gestalt grouping laws and the rest — to design or review a user interface, turning each law into a prediction of what users will do with a specific element. Use when laying out a screen, form, menu, flow, checkout or onboarding, critiquing a UI's usability, or when the user says "laws of UX", "UX review", "is this usable", "apply UX principles".
argument-hint: "[design|review] [screen-flow-or-file]"
---

Each Law of UX is a prediction about user behaviour. It is worth applying only when it predicts what a user will do with a specific element on this screen, and that prediction changes the design. A law named without a predicted behaviour is **law-dropping**: it reads as rigour and changes nothing.

## Frame the primary task

Before applying any law, state who the user is and the one task this screen or flow exists to complete. Infer both from the request and the screen; ask only when two tasks have an equal claim. State the chosen primary task as the first line of the output. Laws trade against each other, and the primary task decides each trade: the element on the task's path gets the size, the position and the emphasis; everything else yields. With no primary task, every law argues for every element and the result is a list of generic advice.

## Pick laws by the design question

Ask each question that applies to the element under consideration, then apply the laws in that row. Never walk the full list of laws top to bottom.

| Design question | Laws |
| --- | --- |
| Where does this control go, and how large is it? | Fitts's Law, Serial Position Effect |
| How many options, and how are they presented? | Hick's Law, Choice Overload, Pareto Principle |
| What belongs together visually? | Law of Proximity, Law of Common Region, Law of Similarity, Law of Uniform Connectedness, Law of Prägnanz |
| What stands out, and what gets ignored? | Von Restorff Effect, Selective Attention |
| Does this follow the convention users expect? | Jakob's Law, Mental Model |
| How much must the user hold in mind? | Cognitive Load, Working Memory, Chunking, Miller's Law |
| Who absorbs the complexity? | Tesler's Law, Occam's Razor, Postel's Law |
| How fast must it respond, and how are waits handled? | Doherty Threshold, Flow |
| Will the user finish the flow? | Goal-Gradient Effect, Zeigarnik Effect, Parkinson's Law |
| What will the user remember afterwards? | Peak-End Rule, Serial Position Effect |
| Will the user read the help? | Paradox of the Active User |
| Will a test or a stakeholder judge this accurately? | Aesthetic-Usability Effect, Cognitive Bias |

Read [references/laws.md](references/laws.md) when a law in the table is one you cannot state together with its design consequence.

## Write each application as a finding

Every application of a law, in a design rationale or a review, names four things: the **element**, the **law**, the **predicted behaviour**, and the **change**.

✗ `Per Hick's Law, reduce the number of choices on the pricing page.`

✓ `Pricing page shows six plans at equal visual weight (Hick's Law, Choice Overload): visitors compare all six before choosing, and some leave without choosing. Mark the plan most customers pick as "Recommended" and move the two enterprise plans behind a "Talk to sales" link.`

The predicted behaviour is the part that makes a finding checkable: a usability test or analytics can confirm or refute it. A finding whose change would not alter that behaviour is cut.

## Resolve tensions between laws

Laws disagree. Settle each tension in favour of the primary task, and state which law lost and why.

- **Simplicity against conserved complexity.** Hick's Law and Occam's Razor argue for removing options; Tesler's Law says the complexity behind them does not disappear but moves to the user. Before cutting a field or option, name who now does that work. Removing a "delivery date" picker that forces every user to phone support has not simplified anything.
- **Distinct against familiar.** Von Restorff says make the primary action different; Jakob's Law says make it work like every other product. Make it different in emphasis (colour, weight, size) and conventional in placement and behaviour. A primary button in the expected corner with high contrast satisfies both; a primary action in a novel position satisfies neither.
- **One emphasis per view.** Von Restorff works only against a uniform background. Two highlighted elements compete and both lose salience; a highlighted block that resembles an advert is mostly skipped (banner blindness, Selective Attention).
- **Grouping cues must agree.** When spacing says two elements belong together and colour or borders say they do not, users get conflicting signals and group them inconsistently. Use a shared border or background (Common Region), which overrides proximity and similarity, and make spacing and similarity reinforce it.
- **Fast against trustworthy.** The Doherty Threshold argues for responses within 400 ms; a result that some users expect to take effort (a security scan, a search across many sources) can read as not done when it is instant. Where an instant result would read as not done, show a brief working state; never add artificial delay to a routine action. Any action slower than the threshold shows progress.
- **Polish against honest feedback.** The Aesthetic-Usability Effect makes users rate a polished design as easier to use than it is, so a high-fidelity prototype hides the problems a test exists to find. Judge usability from observed task completion and errors, not from what participants say they liked.

## Gotchas

- **Miller's Law is not a limit on menu items.** Menus, navigation and lists are scanned, not memorised; trimming a navigation bar to seven items because of "7 ± 2" is a misuse the Laws of UX site warns against. Apply working-memory limits only to information the user must carry from one step or screen to the next, and the realistic limit there is about four chunks.
- **Hick's Law covers choices the user must weigh, not items the user looks up by name.** A country list of 200 entries adds no decision time for a user who knows their country, only search time, which type-ahead or sorting removes. Splitting a lookup into more steps adds navigation cost and removes no decision.
- **Fitts's Law also tells you where not to put things.** Keep destructive actions away from the primary action and smaller than it, so the easy target is the safe one. The edges and corners of the physical screen stop a mouse pointer, which makes them very large targets on desktop; the edges of a browser viewport or a non-maximised window do not. On a phone held in one hand the bottom of the screen is easiest to reach and the top corners are hardest.
- **Touch target sizes come from WCAG and the target platform's guidelines, not from memory.** Read the target-size criteria in the docs index below at the moment of use rather than quoting a pixel value.
- **The persuasion laws can be used against the user.** Goal-Gradient, Zeigarnik, Peak-End and Cognitive Bias describe effects that work whether or not finishing serves the user. Fake progress on a subscription funnel, a cancellation flow that ends on guilt, and a pre-checked upsell are dark patterns. Apply these laws only where completing the flow is in the user's interest, and report any existing use that is not.
- **The peak is often an error.** Peak-End predicts that users judge a flow by its most intense moment and its last screen. The most intense moment is frequently a failure: a rejected payment, lost input. Design the error states and the final confirmation screen as deliberately as the happy path.
- **Users skip the tour.** The Paradox of the Active User predicts that onboarding tours and help pages go unread. Put guidance at the point of need, inside the task, and make every tour step skippable without losing anything.
- **Postel's Law means parse, not reject.** Accept phone numbers with spaces, dates in common formats, and pasted text with surrounding whitespace; normalise them and show the user the normalised value. Rejecting input the system could have parsed moves complexity onto the user (Tesler's Law).
- **A law predicts; it does not prove.** A finding from a law is a hypothesis. Where a wrong prediction would be costly, say so in the finding and recommend the test that would confirm it.

## Design

Frame the primary task, then make the layout decisions in this order, answering the matching rows of the question table at each stage:

1. **What is on the screen** — who absorbs the complexity; how many options; how much the user must hold in mind.
2. **How it is grouped** — what belongs together visually.
3. **What stands out** — what stands out, and what gets ignored.
4. **Where each control sits** — where it goes and how large it is; whether it follows convention.
5. **How the screen behaves over time** — response speed; whether the user finishes; what the user remembers.

Content decisions come first because grouping and emphasis cannot be set until the content is fixed.

Record each law-driven decision as a finding alongside the design: the element as designed, the law, the behaviour the decision produces or prevents, and the decision itself as the change. These findings are the design rationale.

Done when every element on the primary task's path has had every applicable row of the question table applied, every tension met along the way is resolved in the rationale, and the error states and final screen have been designed, not only the happy path.

## Review

Walk the primary task through the interface one step at a time, as the user would, including the failure path most likely on that task (a rejected payment, a validation error, lost input). At each step, ask the applicable design questions of the elements the user touches or reads. Report findings in the finding format above, ordered by how much each one blocks or slows the primary task (Pareto Principle), with any dark-pattern use of a persuasion law listed first regardless of its effect on the task.

Done when every step of the primary task and the failure path has been walked, every finding names its element, law, predicted behaviour and change, so none is law-dropping.

## Docs index

- Laws of UX — <https://lawsofux.com/> (one page per law; source pages are listed in [references/laws.md](references/laws.md))
- Touch and pointer target size, minimum — <https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html>
- Touch and pointer target size, enhanced — <https://www.w3.org/WAI/WCAG22/Understanding/target-size-enhanced.html>
- Response-time limits — <https://www.nngroup.com/articles/response-times-3-important-limits/>
- Dark pattern types — <https://www.deceptive.design/types>
