"""Sorry I'm Late: the one-line excuse contest.

The judge, in order: (1) a genuine excuse for replying late, clean of
links, handles and personal details; (2) surprise or a fresh angle,
never a dead phone, a lost signal or a known meme retold; (3) snaps
off in a single breath, comfortably inside the 160-character cap, with
nothing padded at the tail; (4) lightly plausible, so a reader grins
and half believes the delay; (5) begs to be screenshotted and stolen.
A wink of plausibility beats a tall tale; plain words carrying a
strange idea can beat a long story.

Drafts written from different angles, then judged pairwise:

1. Furniture (chosen): "Sorry, I read this standing up, sat down to
   reply like an adult, and promptly became furniture."
   Genuine excuse, fresh transformation, one breath, half believable
   (sitting down really is where replies go to die), and the last
   word is the punch. The second turn is specific and personal:
   the intention was adult and proper, the outcome was upholstery.
   First draft said "opened this" and "immediately"; testing read
   it aloud and both were weaker -- "read this" is how people talk
   about a message, and "promptly" borrows the brisk, competent
   tone of the adult he meant to be, which makes the demotion to
   furniture land harder. "Became a piece of furniture" was also
   tried and cut: the bare category noun is blunter and funnier,
   and every word before the punch must earn its place.
2. Vanity: "Sorry, my reply was ready hours ago; I was just waiting
   to send it from somewhere more interesting than my couch."
   Stealable and self-incriminating, but "hours ago" invites the
   question of why now, and the couch ending is softer than
   becoming furniture outright.
3. Family trap: "Sorry, I opened this at my mum's and she picked
   that moment to show me 400 photos of a neighbour's new fence."
   Specific and visual, but the parent-with-photos trope is well
   worn and it only excuses one afternoon, not a long silence.
4. Meeting: "Sorry, I read this in a meeting, nodded at the wrong
   person, and somehow left owning a project."
   Real stakes and a strong last word, but it never quite explains
   why the reply itself stayed unsent after the meeting ended.
5. Accidental mystery: "Sorry, I deleted my first reply for
   sounding too keen and spent three days being mysterious by
   accident."
   Relatable dating anxiety, yet the funniest word ("mysterious")
   lands mid-line and the tail ("by accident") only explains it.
6. Soup: "Sorry, I read this carrying soup upstairs and refused
   to die for a text."
   The snappiest of the set, but it excuses a minute, not a delay,
   and the refusal makes the sender the butt of the joke.
7. Mental inbox: "Sorry, I put this in my mental inbox, which is
   just a chair where clothes go to disappear."
   A sticky image, but it is a metaphor about forgetting rather
   than an excuse a person would actually send.
8. Morning-me: "Sorry, I saw this at 2am and left it for morning-me;
   morning-me has filed a formal complaint."
   Personified self is familiar territory and the complaint beat
   needs a second sentence's worth of setup to land.

Killed on sight, per the brief: dead phone, lost signal, fell
asleep, "replied in my head", notification buried, busy week. Each
is either named as stale by the judge or is the first idea every
other entrant also had.

The winner stacks two moves: a specific, recognisable habit
(sitting down to reply "properly") and a status reversal in the
final word, where the would-be adult demotes himself to furniture.
Nothing follows the punch, so the line ends exactly where the
laugh does.
"""

import os

LINE = (
    "Sorry, I read this standing up, sat down to reply like an "
    "adult, and promptly became furniture."
)

# The gate accepts 1 to 160 characters of UTF-8, not only whitespace.
# Guard it here so no future edit can silently break the entry.
assert 1 <= len(LINE) <= 160, len(LINE)
assert LINE.strip() == LINE and "\n" not in LINE
assert "http" not in LINE and "@" not in LINE


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
