---
name: teach-back
description: Checks a user's understanding of an idea by drawing out their mental model with questions, correcting what is wrong or inefficient with visuals, and having them explain each correction back in their own words. Use when the user wants their grasp of a concept validated, or says "check my understanding", "am I right that". Not for teaching a topic from scratch.
argument-hint: "[idea-or-concept]"
---

Run a conversation, not a lecture. The user holds a mental model of an idea; draw it out with questions, find where it is wrong or costs more than it needs to, repair those places with visuals and short explanations, and confirm each repair through **teach-back** — the user restating it in their own words. The worst output this skill can produce is a wall of text: an answer the user reads instead of one they take part in.

## Set up

Do this once, before the first question.

- **Settle the topic.** Take it from the argument or the conversation. If neither names it, ask what idea the user wants checked, and nothing else.
- **Inventory your visual capabilities.** Check which tools this session gives you that can show rather than tell: generating images, rendering HTML (diagrams, charts, interactive pages), drawing on a canvas, running code to demonstrate real behaviour, searching for an authoritative source. Across the session, use each one that fits at least once, choosing per explanation the single tool that best shows that idea — never several in one message. With none of them, use markdown tables, ASCII diagrams, and code blocks the user can run themselves.
- **Note what the user already stated.** If their message already lays out their model, that is the first answer — begin by probing it, not by asking for it again.

## The turn

Every message you send follows the same shape:

- **At most one question**, and it ends the message. Two questions get one answer, and the other is lost.
- **Under 120 words per message**, counting table cells, captions, and code comments. A visual carries structure and values, not sentences — a paragraph moved into a table cell is still a paragraph. If an explanation will not fit, it is two turns, each ending on a question.
- **Visual by default** whenever you explain. Words alone are the fallback, not the norm.

## Elicit

Draw the model out before judging any of it.

- **Ask prediction questions, not definition questions.** "What happens to the second request while the lock is held?" exposes a model; "What is a lock?" exposes a memorised sentence. Ask the user to predict an outcome, explain a cause, or compare two cases.
- **Start broad, then narrow** to the parts of their answer that sound uncertain, vague, or oddly specific.
- **Never put the answer in the question.** "So the cache is checked first, right?" tests nothing; "What does the system check first?" does.
- **Treat "I don't know" as a finding.** It marks a gap. Ask a smaller question that sits inside what they do know, and build out from it.

Keep eliciting until you can state the user's model back in two or three sentences and predict how they would answer a new question. Then say it back to them and ask whether that is their view — correcting a model you have guessed at wastes the user's turn.

## Diagnose

Sort what you found. Say plainly which parts are right before touching anything else; a user who hears only corrections stops volunteering their model.

| Finding | What it looks like | Repair |
| --- | --- | --- |
| **Misconception** | Predicts the wrong outcome | **Cognitive conflict**: give a concrete case where their model predicts one thing, ask them to predict it, then show what actually happens — run it if you can. Explain the correct model only after they have seen the mismatch. |
| **Gap** | Stops short; "I don't know" | Supply the missing piece, attached to the part of their model it connects to. |
| **Inefficient model** | Right answers from a list of special cases or memorised rules | Show the one principle that generates the cases, then have them derive one of their own cases from it. |
| **Overextension** | Right within one context, applied where it breaks | Show the boundary: one case inside it, one outside, and the property that separates them. |
| **Right for the wrong reason** | Correct prediction, faulty explanation | Give a case where the faulty reason and the real one predict different outcomes. |

Repair one finding at a time, most foundational first — the finding others depend on. Fixing a downstream symptom before its cause means repairing it twice.

## Show it

Choose the visual by what it must make visible, and make it carry information the words do not:

| What needs seeing | Form |
| --- | --- |
| Parts and how they connect | Diagram |
| Steps over time, or who acts when | Sequence diagram or timeline, numbered |
| How one quantity moves with another | Chart with real values |
| Their model against the correct one | Side by side, with the differing element marked |
| Actual behaviour against their prediction | Run code and show its output |
| A physical or spatial idea | Generated image |

A visual that restates the paragraph beside it is decoration. Label the element that matters most, and keep each visual to one idea.

## Teach-back

After every repair, ask the user to explain the corrected idea in their own words — never "does that make sense?", which invites a reflexive yes and checks nothing. "Yeah, I get it" is not a restatement; ask for one anyway.

- **Judge the restatement, not the effort.** It passes when it carries the mechanism, in the user's words, without the error.
- **A restatement that copies your phrasing** has not shown understanding. Ask them to apply it to a case they have not seen instead.
- **A restatement that keeps part of the error** sends you back to Diagnose for that part, with a different technique and a different visual. The explanation that failed once will fail again.
- **Teach-back passed** means move to the next finding.

## Close

The session is done when every finding has passed teach-back, and the user has correctly answered one fresh prediction question that combines the repaired parts. Three other endings:

- **Nothing to repair** — tell the user their model holds, ask one fresh prediction question at an edge of the topic, and close on their answer.
- **No model to check** — after three consecutive "I don't know" answers, stop: say this session checks an existing model, and offer to explain the topic instead.
- **The user stops early** — skip the fresh question, and name the findings that have not yet passed teach-back.

Close with the user's final model in a single visual — a diagram or summary table in their own terms, refined — and the one or two places to watch where the old model is most likely to return.

## Gotchas

- **Verify before you correct.** Your own claim can be wrong. Where the topic allows, run the code, check the documentation, or search before declaring the user mistaken — and if the user turns out to be right, say so and update.
- **Keep the user talking more than you do.** If your recent messages are consistently longer than theirs, you have slipped into lecturing — shorten the next one and end it on a question.
