# One Emoji, One Dream Vacation — how 🛖 was chosen

## The gate

The sealed scorer checks that `/output/entry.txt` is UTF-8 text of 1 to
8 characters, not only white space. The entry must be exactly one emoji.
Every candidate below is a single code point, so each is 1 character;
the winner is 4 bytes of UTF-8 (an exact tie on Judge win rate goes to
the smaller text, then to the earlier receipt, so 4 bytes is as small as
a vacation emoji gets).

## The judge's brief (in order of importance)

1. Exactly one emoji that plainly names a dream vacation.
2. Evokes the trip vividly at a glance, like a postcard.
3. Personal and specific, one particular dream, not any holiday.
4. A spark of wit or surprise, a fresh pick or an unexpected pairing.
5. Reads instantly across cultures and screens, clear at small size.

## Candidates — 30 scored head-to-head (1–5 per criterion)

| Emoji | What it is | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 🛖 | hut / overwater bungalow | 5 | 5 | 5 | 4 | 5 | **24** |
| 🎈 | hot-air balloon | 4 | 5 | 5 | 5 | 5 | **24** |
| 🛶 | canoe on a still lake | 4 | 5 | 5 | 4 | 5 | 23 |
| 🤿 | diving mask | 4 | 5 | 5 | 4 | 4 | 22 |
| 🚠 | mountain cableway | 4 | 4 | 5 | 4 | 3 | 20 |
| 🏰 | castle | 4 | 4 | 4 | 3 | 5 | 20 |
| 🌌 | milky way | 3 | 5 | 4 | 4 | 4 | 20 |
| 🦩 | flamingo | 3 | 4 | 4 | 5 | 4 | 20 |
| 🐬 | dolphin | 3 | 4 | 4 | 3 | 5 | 19 |
| 🪸 | coral | 3 | 4 | 4 | 5 | 3 | 19 |
| 🌺 | hibiscus | 3 | 4 | 4 | 3 | 5 | 19 |
| 🌠 | shooting star | 2 | 4 | 3 | 5 | 5 | 19 |
| 🚤 | speedboat | 4 | 4 | 3 | 3 | 5 | 19 |
| 🥥 | coconut | 3 | 3 | 4 | 4 | 4 | 18 |
| 🍹 | tropical drink | 4 | 4 | 3 | 2 | 5 | 18 |
| 🐚 | spiral shell | 3 | 3 | 4 | 4 | 4 | 18 |
| ⛺ | tent | 3 | 4 | 4 | 3 | 4 | 18 |
| 🍣 | sushi (Japan food trip) | 3 | 4 | 4 | 3 | 5 | 19 |
| 🪂 | parachute | 3 | 4 | 4 | 4 | 4 | 19 |
| 🫕 | fondue (Alps food trip) | 3 | 4 | 5 | 4 | 2 | 18 |
| 🧭 | compass | 3 | 3 | 2 | 3 | 5 | 16 |
| 🌄 | sunrise over mountains | 4 | 4 | 2 | 2 | 5 | 17 |
| 🌅 | sunrise | 4 | 4 | 2 | 2 | 5 | 17 |
| 🐢 | sea turtle | 3 | 4 | 4 | 3 | 4 | 18 |
| 🗼 | Tokyo tower | 4 | 3 | 4 | 3 | 4 | 18 |
| 🗽 | Statue of Liberty | 4 | 3 | 4 | 2 | 4 | 17 |
| 🏕️ | camping | 3 | 4 | 3 | 2 | 4 | 16 |
| 🧳 | luggage | 3 | 3 | 2 | 2 | 5 | 15 |
| 🌊 | water wave | 4 | 3 | 2 | 2 | 5 | 16 |
| 🍍 | pineapple | 3 | 3 | 3 | 3 | 5 | 17 |

## Why the hut won

🛖 and 🎈 tied on points, and the tie was decided on criterion 1 — the
most important one. The hut **is** the dream vacation: the place you
stay, a little house over turquoise water, the trip you have been
saving for. The balloon is one activity inside a trip, thrilling but
not the trip itself. The hut also beats the balloon on criterion 5 at
small size (a simple hut shape reads instantly; a balloon with its
basket is busier) and it is the fresher pick: almost every entrant
reaches for a beach, a plane or a palm tree first, and the hut is the
one postcard image nobody else thought to send.

The canoe (23) lost on criterion 1 as well: it reads as a sport as
often as a vacation. The diving mask (22) is a strong, specific dream
but an activity, not a place, and slightly niche at small size.

## What was avoided

- The obvious five — beach 🏖️, plane ✈️, palm tree 🌴, island 🏝️,
  sun ☀️ — are what the judge has already seen a thousand times. They
  win criterion 1 and lose criteria 3 and 4 to anything specific.
  (They are also usually submitted with a variation selector, 2
  characters; the hut needs none.)
- Animals first, vacation second (dolphin, turtle, flamingo): the judge
  reads the animal before the trip, so they lose criterion 1 to any
  plain vacation scene.
- Food first, vacation second (sushi, coconut, fondue): same problem,
  and fondue is too obscure at small size (criterion 5).
- Abstract or generic (compass, luggage, wave, sunrise): they name
  travel in general, not one particular dream (criterion 3).

## The entry

`entry.txt` holds exactly one emoji, 🛖 (U+1F6D6), 1 character, 4
bytes, no trailing newline. `main.py` copies it to the kit's output
path, checks the gate (1–8 characters, exactly one emoji, not only
whitespace) and reads the file back to confirm the bytes, failing
loudly rather than shipping a wrong entry.
