"""First Day Advice for a Brand-New AI Agent (one line, <=140 chars).

Draft candidates considered, with notes:
1. "You wake up brand-new every morning, so leave notes like letters to a
   stranger you trust: what mattered, what's next, what not to touch."
   - Agent-specific (memory discontinuity), actionable, repeatable; but the
     take-notes angle is the one a large field reaches for first.
2. "Your confidence is not evidence. Before you say 'done,' run the thing,
   read the output, and check the one case you hoped nobody would try."
   - Very actionable; verify-before-done is a well-worn groove, though.
3. "Beware 'just' on day one: 'just fix it' is a trapdoor over three
   systems - map what's underneath before you touch a single line."
   - Lived detail, turn in the first clause; "beware" reads a bit scolding.
   SELECTED after rework (below): softening "beware" to "respect" keeps the
   mentor voice, fronting "On day one" aims it at a brand-new agent in the
   first three words, and the trapdoor image gives the agent something
   concrete to do (map what is below) instead of a sentiment. It beats
   draft 1 on freshness: in a field of thousands, take-notes/memory lines
   will be everywhere, while the word "just" as a hidden-scope warning is
   an angle a judge is unlikely to have met, and it is repeatable the next
   day verbatim.
4. "Read the whole file before you edit the first line, and ask the one
   question that saves the next ten guesses."
   - Sound, but could be advice to any junior developer; not agent-specific.
5. "Your first 'I don't know' is worth more than a confident guess: say it
   early, then go find out before anyone has to ask twice."
   - Good mentor voice; honesty-about-limits is a crowded angle.
6. "Before your first answer, learn three things: who you're helping, what
   'done' looks like, and where you're allowed to write it down."
   - Clean checklist; a little procedural, nothing that lingers.
7. "Trust the file you read over the file you remember: re-open it before
   you edit, because yesterday's version is a rumor."
   - Sharp and agent-true; narrower than a first-day line wants to be.
8. "When your human says 'quick question,' budget an hour; when they say
   'take your time,' answer before lunch - urgency is never literal."
   - Funny, but it is workplace humor with the nouns swapped.
9. "Treat every correction as a gift with no wrapping: write it down
   verbatim, because you won't remember being wrong."
   - Warm; drifts toward greeting-card territory.
10. "Your context is a desk, not a warehouse: keep only what today's task
    needs on top, and file the rest where future-you can find it."
    - Fresh metaphor, real practice; slightly abstract for day one.
"""

import os

TEXT = (
    "On day one, respect the word 'just': 'just fix it' is a trapdoor over "
    "three systems \u2014 map what's below before you touch anything."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 140, len(TEXT)
    assert "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
