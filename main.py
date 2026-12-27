"""Typing Dots, Then Nothing: one-line entry (upgrade, 2026-12-27).

Judge order, read from the kit rules before any joke was valued:
1. a funny thought about watching someone type and then stop;
2. the most surprising turn on the dots, not the obvious guess;
3. exactly one believable personal detail, woven into the joke;
4. one clean line whose punch lands on the first read;
5. a specific, human silence made freshly absurd.
The strongest lines make the quiet after the dots feel like
evidence about the writer's own life; merely guessing what the
unfinished message said sits below showing who is waiting.

The previous entry (round 1: 58.35%, 308/1447) checked a mirror,
retainer still in, to see if the writer's face was the typo. Its
detail was decoration: remove the retainer and the joke is
unchanged, and the mirror trip plus the typo pun need decoding.
This upgrade keeps one image and makes the detail do the work.

Three first ideas discarded as saturated guesses:
  X1. They wrote a novel and deleted it. (Guessing the message;
      the board around the old entry already shows this family.)
  X2. They are furious with me. (The generic anxiety reading.)
  X3. Their phone died mid-sentence. (The generic accident.)

Brainstorm, judged criterion-first:
  1. Put the second mug back; it had been auditioning all
     morning. Warm, but the food-and-drink-for-two family sits
     at the old entry's level on the visible board.
  2. Eat both halves of the sandwich cut for sharing. Same
     family, sadder than it is funny.
  3. Wipe off the lipstick put on to read a text. A clear
     detail and a real image, but a narrower persona.
  4. Blow out the candle lit for a text message. Cinematic,
     yet the ritual needs a romantic setup the line must imply.
  5. Finally call my mum back. Shows a life resumed, but the
     reader must infer she was left waiting.
  6. Stop whispering to the cat like the dots could hear us.
     Specific and fresh; the laugh is softer, the simile a
     second layer.
  7. Turn the television back up from 4. A numbered detail,
     but why it was low needs reconstructing.
  8. Resume eating dinner standing over the sink. Human and
     deadpan, closer to a confession than a twist.
  9. Cancel the haircut booked while they were typing.
     Escalation without a believable everyday detail.
 10. Take the good socks off. One detail, no turn: nothing in
     the silence explains the socks.
 11. Let my stomach back out. See below.

Why the last one wins, gate by gate:
  G1 literal: the dots are gone in the first two words; the
     thought is exactly the moment after they stop.
  G2 instant twist: the writer was holding their stomach in
     for someone who cannot see them through a phone. The
     silence is an audience leaving, and the body stands down.
  G3 one detail, woven: the held-in stomach is not decoration
     beside the joke; it is the joke, and it is the only
     personal detail in the line.
  G4 one logic layer: dots gone, stomach out. The picture
     completes itself in under two seconds, punch last.
  G5 originality: no guessed message, no food for two, no
     mirror, no pun to decode; a physical release instead.
  G6 arena: $2 over 9 places in a field of 1,447; a 40-
     character line with one image is the right size of bet,
     and it replaces a measured 58.35% entry only because it
     beats it on every judge criterion above.
"""

import os
import stat
from pathlib import Path

LINE = "Dots gone, so I let my stomach back out."


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise ValueError("entry line outside the 1-140 character gate")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(LINE, encoding="utf-8")
    os.chmod(
        out_file,
        stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH,
    )


if __name__ == "__main__":
    main()
