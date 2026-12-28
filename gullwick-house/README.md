# Night at Gullwick House

A point-and-click mystery for the Mac. Lady Gullwick is selling her treasures on Saturday, and until then one vanishes every night at nine o'clock, when the lights go out. You are Tess Arkwright, and you have until the ferry leaves to work out **who** took it, **what tool** they used, **where** it's hidden and **why**. The answer is different every time.

It has nothing to do with NC Kids Presenter. It just lives in the same repository, in its own folder.

## Playing it

- **Mac app:** on GitHub, open **Actions → Gullwick House**, pick the newest run and download **Night-at-Gullwick-House-mac** under Artifacts. Unzip it, open the `.dmg` and drag the game into Applications. The first time, macOS says it can't check the app. Click **Done**, then **System Settings → Privacy & Security → Open Anyway**.
- **In a browser:** open `index.html`. Nothing to install, and no internet needed.
- **From the code:** `npm install`, then `npm start`.

## How a week works

Behind the five thefts is one person: **the Magpie**. For four nights they slip a letter into somebody's coat, wire a clockwork timer to the fuse box and let that guest do the stealing. On the fifth night nobody will fall for it, so the Magpie has to steal the last treasure alone.

1. Search the eight rooms. Looking, asking and walking use up minutes. Plenty of what you can tap is only there to be poked at: that's free, and some of the lamps have switches.
2. Question the guests. Everyone tells the truth about what they saw and heard. The thief lies about where they were, and from night 2 somebody else does too, to hide something silly.
3. In the notebook, pin two clues together. If one proves or disproves the other, names cross themselves off.
4. Make your accusation. A wrong answer costs one of three candles, but you hear how many parts were right.
5. Keep the **Magpie's page** up to date. Each timer gives away one thing about them (hair, height, hand, scent or where they come from), and gossip helps too: the Magpie never points at the real thief.

Solve a night and you either take a gadget for the rest of the week, or let the thief go home in exchange for what they know. From night 3 you can seal a name in an envelope and see on Saturday whether you were right all along. Later nights add a twist: lights out, a planted clue, an early ferry, a locked room or restless guests. **Relaxed run** has no clock and no penalty for wrong guesses.

Every run has a **case number** (in the menu). Give it to a friend and they get exactly the same week.

## For whoever changes the code

Plain HTML, CSS and JavaScript, with no frameworks and nothing to build.

| File | What it does |
|---|---|
| `js/data.js` | The guests and everything they say, the rooms, tools, hiding places, treasures, gadgets and twists. Start here to change the words. |
| `js/case.js` | Plans a whole week from a case number, and works out what a set of clues proves. No page code, so tests can run it. |
| `js/art.js` | Finds the picture for each guest, clue and object, and draws the button icons |
| `js/scenes.js` | Puts a room together from its light layers and tonight's variations |
| `js/lights.js` | Flickering candles, faulty lamps, the fire, rain, lightning, dust and drips |
| `js/rooms.js` | Which room pictures exist. Written by `art-src/rooms/finals.py`. |
| `js/puzzles.js` | The drawer lock, torn letter, cipher wheel, piano and fuse box |
| `js/audio.js` | Rain, thunder, music box and effects, all made in code |
| `js/game.js` | Screens, clock, notebook, accusations, saving |
| `img/` | The finished pictures |
| `art-src/` | The scripts that made them, using Blender. Not needed to play or change the game. |
| `desktop/main.js` | The Mac app window |

### Tests

| Command | What it checks |
|---|---|
| `node tests/case-test.js 500` | 500 random weeks: every case has exactly one answer, can be solved, and no true clue ever rules that answer out |
| `node tests/play-test.js` | Plays the game in a browser: a won week, a lost one, every puzzle, every twist and small screens |
| `node tests/picture-test.js` | Every clue has its own picture and none are missing |
| `node tests/lights-test.js` | Every room picture exists. Lamps flicker, always come back, never flash more than three times a second, and stay still when the Mac asks for reduced motion. |
| `node tests/spell-test.js` | Spelling of every line, against a British dictionary (needs `hunspell` with `en_GB`) |
| `npm run smoke` | The desktop app starts |

The play, picture and lights tests need Playwright. Changing `case.js`, or adding guests, tools or rooms, changes what existing case numbers produce.

## Credits

The fonts (IM FELL Double Pica, Alegreya, Gochi Hand) are free under the SIL Open Font License; see `fonts/LICENSE.txt`. The guests were modelled starting from [MakeHuman](http://www.makehumancommunity.org/)'s bodies and clothes, which its makers have released under CC0. All the pictures were made for this game.
