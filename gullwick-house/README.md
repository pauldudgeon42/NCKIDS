# Night at Gullwick House

A point-and-click mystery for the Mac. A treasure vanishes at nine o'clock on a stormy night. You are Tess Arkwright, and you have until the ferry leaves to work out **who** took it, **what tool** they used and **where** it's hidden. The answer is different every time.

It has nothing to do with NC Kids Presenter. It just lives in the same repository, in its own folder.

## Playing it

- **Mac app:** on GitHub, open **Actions → Gullwick House**, pick the newest run and download **Night-at-Gullwick-House-mac** under Artifacts. Unzip it, open the `.dmg` and drag the game into Applications. The first time, macOS says it can't check the app. Click **Done**, then **System Settings → Privacy & Security → Open Anyway**.
- **In a browser:** open `index.html`. Nothing to install, and no internet needed.
- **From the code:** `npm install`, then `npm start`.

## How a run works

1. Search the eight rooms. Looking, asking and walking use up minutes.
2. Question the guests. Everyone tells the truth about what they saw and heard. The thief lies about where they were, and from night 2 somebody else does too, to hide something silly.
3. In the notebook, pin two clues together. If one proves or disproves the other, names cross themselves off.
4. Accuse somebody. A wrong answer costs one of three candles, but you hear how many of the three parts were right.

Solve a night and you choose a gadget for the rest of the run. There are five nights, and later ones add a twist: lights out, a planted clue, an early ferry, a locked room or restless guests. **Relaxed run** has no clock and no penalty for wrong guesses.

Every run has a **case number** (in the menu). Give it to a friend and they get exactly the same five nights.

## For whoever changes the code

Plain HTML, CSS and JavaScript, with no frameworks and no picture files. All the art is drawn in code.

| File | What it does |
|---|---|
| `js/data.js` | The guests and everything they say, the rooms, tools, hiding places, treasures, gadgets and twists. Start here to change the words. |
| `js/case.js` | Builds a case from a seed, and works out what a set of clues proves. No page code, so tests can run it. |
| `js/art.js` | Drawing helpers, the characters and the icons |
| `js/scenes.js` | The eight rooms and the title picture |
| `js/puzzles.js` | The drawer lock, torn letter, cipher wheel, piano and fuse box |
| `js/audio.js` | Rain, thunder, music box and effects, all made in code |
| `js/game.js` | Screens, clock, notebook, accusations, saving |
| `desktop/main.js` | The Mac app window |

**Tests:** `node tests/case-test.js 500` checks 2,500 random cases: each must have exactly one answer, and no true clue may ever rule it out. `node tests/play-test.js` plays the game in a browser (needs Playwright). `npm run smoke` checks the desktop app.

Changing `case.js`, or adding guests, tools or rooms, changes what existing case numbers produce.

The fonts (IM FELL Double Pica, Alegreya, Gochi Hand) are free under the SIL Open Font License; see `fonts/LICENSE.txt`.
