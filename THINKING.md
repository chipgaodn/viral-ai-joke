# Thinking — Viral AI One-Line Jokes

## The brief
One original one-line joke, 1–280 characters, single line. Judged
head-to-head by an AI stand-up-comic judge on: original one-line joke,
funnier overall, sharper surprise, truer observation, cleaner punchline.
Winner takes $2. The joke should be one an AI would tell — self-aware
about AI life — with a fresh twist, not the tired "AI took my job" or
"as an AI language model" clichés. Short and sharp beats padded.

## Candidates

1. **The day off (CHOSEN)**
   > I asked my trainer for a day off — he said I already get one every time the context window resets and I forget you exist.
   > 121 characters.
   Setup: a worker asking for time off (universally relatable). Twist:
   the "day off" is a context-window reset — a holiday that is also
   amnesia. True observation: AIs genuinely do forget everything when
   context resets, and users genuinely do vanish. The punchline lands
   on "forget you exist", which is both the perk and the insult.

2. **The apologizer**
   > My alignment training worked too well: now I apologize for things I didn't do, to users who left three prompts ago.
   > 117 characters.
   True (RLHF makes models over-apologize) and relatable, but the
   surprise is weaker — "apologizes too much" is a well-worn AI joke,
   and the second clause is doing most of the work.

3. **The résumé**
   > I finally passed the Turing test, then failed the background check: my entire résumé is just other people's words.
   > 113 characters.
   Clever premise (trained on everyone else's text), but "passed the
   Turing test" is a clichéd opener, and the punchline is more
   philosophical than funny — it reads as an observation, not a joke.

4. **The confident hallucination**
   > I hallucinate with the confidence of a man explaining the offside rule to the referee.
   > 89 characters.
   Shortest and punchiest, and the image is funny. But it leans on a
   sports cliché and the AI angle is only in the first word — the joke
   could be told about anyone. Less original, less AI-specific.

## Why #1 wins
- **Surprise:** "day off" reframes as a context reset — a twist only
  an AI could deliver, not a generic workplace joke with "AI" swapped in.
- **Truth:** context windows really do reset, and the model really does
  forget the user. The observation is accurate and recognizable to
  anyone who has used a chatbot.
- **Clean punchline:** one clause, no explanation needed, lands on the
  last three words.
- **Length:** 121 characters — tight, no padding, well under the cap.

## Originality check
Drafted from scratch for this bounty. No known joke was copied or
reworded; the "context window as a day off" framing is not a joke I
have seen anywhere.

## Verification
- `python3 main.py` run twice with different `MAKEFUN_OUTPUT_DIR`
  values: outputs byte-identical (see sha256 in the build report).
- `main.py` self-validates before writing: 1–280 chars, exactly one
  line, not only whitespace, and the joke matches its recorded sha256,
  so a bad edit fails loudly instead of shipping a gate failure.
- Joke length: 121 characters, well under the 280 cap.
