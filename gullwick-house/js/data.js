/* Everything that can turn up in a case: people, rooms, tools, hiding places, treasures, gadgets.
   Text placeholders: {in} = "in the library", {doing} = what they say they were doing, {other}/{x} = another guest, {oHe}/{ohe}/{ohim} = that
   other guest's pronouns, {t} = the stolen treasure, {name} = a guest's name, {they}/{them}/{their} = that guest's pronouns.

   What happens every night, so the clues never contradict each other:
     supper   the thief borrows a tool; somebody called the Magpie wires a clockwork timer to the fuse box
     9.00     the timer cuts every light in the house
     9.01     the thief opens the case, crosses the hall and hides the treasure
     9.05     the lights come back; half the house runs to the music room, and the thief gets rid of whatever they touched
     9.30     Tess arrives */
(function (root) {
  const ROOMS = {
    hall:         { name: 'Grand Hall',   the: 'the hall', in: 'in the hall',         level: 'ground' },
    gallery:      { name: 'Music Room',   the: 'the music room', in: 'in the music room',   level: 'ground' },
    kitchen:      { name: 'Kitchen',      the: 'the kitchen', in: 'in the kitchen',      level: 'ground' },
    library:      { name: 'Library',      the: 'the library', in: 'in the library',      level: 'up' },
    study:        { name: 'Study',        the: 'the study', in: 'in the study',        level: 'up' },
    attic:        { name: 'Attic',        the: 'the attic', in: 'up in the attic',     level: 'up' },
    conservatory: { name: 'Glasshouse',   the: 'the glasshouse', in: 'out in the glasshouse', level: 'out' },
    boathouse:    { name: 'Boathouse',    the: 'the boathouse', in: 'down in the boathouse', level: 'out' },
  };

  /* What the room itself says about nine o'clock, when the lights went out. `pair` is for two people. */
  const STATES = {
    hall: { spot: 'phone',
      empty: 'You pick up the telephone and ask the operator. “I rang you at nine sharp, dear. I let it ring twelve times. No answer.” So nobody was in the hall to pick up.',
      occupied: 'You pick up the telephone and ask the operator. “I rang you at nine sharp, dear. Somebody answered on the first ring, and we were still chatting at ten past. I couldn’t say who. The line crackles so in a storm.” So somebody was standing right here.',
      pair: 'You pick up the telephone and ask the operator. “I rang you at nine sharp, dear. There were two of them, sharing the receiver, and we were still chatting at ten past. I couldn’t say who. The line crackles so in a storm.” So two people were standing right here.',
      unclear: 'You pick up the telephone and ask the operator. “Couldn’t tell you, dear. The line was down from nine till half past.” No help there.',
      passed: 'You pick up the telephone and ask the operator. “I rang you at nine, dear, and got no answer. A few minutes later I tried again. Somebody knocked the receiver off, breathed at me and hung up.” So somebody stopped here, but not for long.' },
    library: { spot: 'teatable',
      empty: 'The reading lamp is stone cold and full to the brim with oil. The library was dark and empty at nine.',
      occupied: 'The reading candle is marked by the hour. It burned from half past eight to half past nine. Somebody was in here the whole time.',
      pair: 'Two reading candles, both marked by the hour. Both burned from half past eight to half past nine. Two people were in here the whole time.',
      unclear: 'A cold cup of tea. It could have been poured at any time tonight.',
      passed: 'The reading candle is marked by the minute. It was lit a few minutes after nine, and pinched out again almost at once. Somebody came in, did something quickly and left.' },
    kitchen: { spot: 'table',
      empty: 'The kitchen slate reads “Floor mopped ten to nine. KEEP OFF till quarter past.” The dried suds don’t have a single footprint in them.',
      occupied: 'The kitchen slate reads “9.00, one cocoa.” The mug beside it is still faintly warm. Somebody was here.',
      pair: 'The kitchen slate reads “9.00, two cocoas.” Both of the mugs beside it are still faintly warm. Two people were here.',
      unclear: 'The kitchen slate has been wiped clean. It tells you nothing about nine o’clock.',
      passed: 'The kitchen slate reads “Floor mopped ten to nine. KEEP OFF till quarter past.” One line of footprints goes in through the suds, and the same line comes straight out.' },
    conservatory: { spot: 'bench',
      empty: 'The night lilies open at nine and shed yellow pollen over everything. The bench is covered in it, end to end. Nobody was sitting out here at nine.',
      occupied: 'The night lilies open at nine and shed yellow pollen over everything. The bench is covered in it, except for one clean patch, exactly the shape of a person.',
      pair: 'The night lilies open at nine and shed yellow pollen over everything. The bench is covered in it, except for two clean patches, side by side. Two people were out here.',
      unclear: 'The night lilies shed yellow pollen at nine, but a window has blown open and the draught has swept it all away. No help here.',
      passed: 'The night lilies open at nine and shed yellow pollen over everything. The bench is covered in it, end to end, but a trail of smudges comes in from the door and goes straight out again. Nobody sat down. Somebody hurried through.' },
    study: { spot: 'dictaphone',
      empty: 'The dictating machine was left running. At nine you hear the clock strike in an empty room, and then a long, long nothing.',
      occupied: 'The dictating machine was left running. As the clock strikes nine, somebody in the room sneezes and says “Bother.” There’s too much crackle to tell whose voice it is.',
      pair: 'The dictating machine was left running. The clock strikes nine, and two people go on talking straight through it. There’s too much crackle to tell whose voices they are.',
      unclear: 'The dictating machine ran out of wax before nine. Whatever happened here, it missed it.',
      passed: 'The dictating machine was left running. Nine strikes in an empty room. Some minutes later the door opens, something bumps, somebody breathes out, and the door shuts again.' },
    attic: { spot: 'cot',
      empty: 'The dust sheet on the cot hasn’t a crease in it, and the candle beside it was never lit. Nobody was sitting up here at nine.',
      occupied: 'The dust sheet on the cot has been sat on, and the candle beside it has burned down past the nine o’clock notch. Somebody was up here.',
      pair: 'The dust sheet on the cot has two dents in it, side by side, and the candle has burned down past the nine o’clock notch. Two people were up here.',
      unclear: 'The cat has rolled all over the cot. If the dust sheet had anything to say, it’s gone.',
      passed: 'The dust sheet on the cot is smooth. But there are fresh footprints on the floor, and a blob of candle wax that’s still soft. A little after nine somebody came up the ladder, turned round and went straight back down.' },
    boathouse: { spot: 'crate',
      empty: 'The tide gauge on the post. At nine the water was a foot over the boards. Nobody was standing down here.',
      occupied: 'The lantern on the crate has a clockwork meter. It was lit at half past eight and put out at half past nine. Somebody was here with it.',
      pair: 'Two lanterns on the crate, each with a clockwork meter. Both were lit at half past eight and put out at half past nine. Two people were here with them.',
      unclear: 'The lantern’s clockwork meter has jammed. No help tonight.',
      passed: 'The lantern on the crate has a clockwork meter. It ran for just two minutes, a little after nine. Somebody came and went in a hurry.' },
  };

  /* Hotspots: [x, y, w, h] on a 1600 × 900 scene. */
  const SPOTS = {
    hall: {
      phone:    { kind: 'state', label: 'Telephone', box: [196, 455, 66, 76] },
      clock:    { kind: 'hide', label: 'Grandfather clock', box: [340, 140, 158, 531] },
      umbrella: { kind: 'slot', label: 'Umbrella stand', box: [994, 451, 86, 218], near: 'behind the umbrella stand', dud: 'Three umbrellas and a croquet mallet. All bone dry, all innocent.' },
      coats:    { kind: 'tool', tool: 'hatpin', label: 'Coat stand', box: [1058, 256, 176, 420] },
      rug:      { kind: 'level', label: 'Hall rug', box: [300, 700, 840, 165] },
      count:    { kind: 'count', label: 'Chandelier', box: [586, 0, 325, 186], text: 'An iron chandelier. Only some of the candles are lit.' },
    },
    gallery: {
      case:     { kind: 'mark', label: 'Display case', box: [688, 323, 268, 358] },
      horn:     { kind: 'hide', label: 'Gramophone', box: [141, 294, 195, 384] },
      curtain:  { kind: 'slot', label: 'Curtains', box: [311, 0, 142, 650], near: 'behind the curtain', dud: 'You sweep the curtain aside. A moth looks back at you, offended.' },
      painting: { kind: 'slot', label: 'Portrait', box: [1220, 105, 191, 231], near: 'behind the portrait', dud: 'The first Lady Gullwick. The eyes really do follow you, but that’s just good painting.' },
      piano:    { kind: 'puzzle', puzzle: 'piano', label: 'Piano', box: [1121, 303, 375, 436], dud: 'The piano is in perfect tune and hiding nothing at all.' },
    },
    kitchen: {
      table:    { kind: 'state', label: 'Kitchen slate', box: [574, 536, 163, 81] },
      kettle:   { kind: 'hide', label: 'Big copper kettle', box: [610, 383, 125, 108] },
      sink:     { kind: 'slot', label: 'Sink', box: [1004, 308, 237, 357], near: 'under the sink', dud: 'Dishwater, a wooden spoon and one very surprised spider.' },
      mat:      { kind: 'slot', label: 'Coal scuttle', box: [276, 549, 89, 123], near: 'in the coal scuttle', dud: 'Coal. You now have coal on your cuffs too.' },
      icebox:   { kind: 'tool', tool: 'icepick', label: 'Ice box', box: [1235, 296, 243, 373] },
      count:    { kind: 'count', label: 'Pickle jars', box: [104, 254, 280, 68], text: 'Jars of pickled eggs, labelled by year. Best not to open one.' },
    },
    library: {
      teatable: { kind: 'state', label: 'Reading table', box: [1016, 450, 146, 112] },
      atlas:    { kind: 'hide', label: 'Giant atlas', box: [389, 365, 137, 157] },
      ladder:   { kind: 'slot', label: 'Library ladder', box: [159, 7, 158, 676], near: 'at the top of the library ladder', dud: 'You climb up and find “Moths of the North, Volume 9”. No one has ever borrowed it.' },
      hearth:   { kind: 'tool', tool: 'poker', label: 'Fireside irons', box: [972, 528, 64, 138] },
      basket:   { kind: 'puzzle', puzzle: 'letter', label: 'Waste basket', box: [1360, 622, 103, 96], dud: 'Orange peel and an unfinished crossword. Seven across is “alibi”.' },
      count:    { kind: 'count', label: 'Storm painting', box: [606, 101, 318, 205], text: '“The Wreck of the Patience”, in oils. Gulls wheel over the waves.' },
    },
    study: {
      dictaphone: { kind: 'state', label: 'Dictating machine', box: [1169, 418, 110, 110] },
      globe:    { kind: 'hide', label: 'Standing globe', box: [88, 384, 214, 310] },
      typewriter: { kind: 'slot', label: 'Typewriter', box: [630, 451, 119, 99], near: 'behind the typewriter', dud: 'Someone has typed “the quick brown fox” eleven times. The fox is not a suspect.' },
      cabinet:  { kind: 'slot', label: 'Filing cabinet', box: [1316, 337, 156, 329], near: 'at the back of the filing cabinet', dud: 'Filed under S for “Sandwich, emergency”. You leave it where it is.' },
      keys:     { kind: 'tool', tool: 'key', label: 'Key board', box: [1093, 196, 185, 153] },
      desk:     { kind: 'puzzle', puzzle: 'code', label: 'Locked drawer', box: [806, 562, 122, 58], dud: 'The drawer slides open. Paper clips and a very old toffee.' },
      count:    { kind: 'count', label: 'Stacked ledgers', box: [476, 420, 96, 132], text: 'A tower of household ledgers, waiting to be balanced in both senses.' },
    },
    attic: {
      cot:      { kind: 'state', label: 'Old cot', box: [1022, 468, 384, 235] },
      bath:     { kind: 'hide', label: 'Tin bath under the leak', box: [515, 584, 348, 153] },
      mirror:   { kind: 'slot', label: 'Tall mirror', box: [401, 280, 177, 389], near: 'behind the tall mirror', dud: 'Just you, holding a torch and looking suspicious.' },
      dummy:    { kind: 'slot', label: 'Dressmaker’s dummy', box: [943, 355, 81, 316], near: 'behind the dressmaker’s dummy', dud: 'It’s wearing a half-finished waistcoat and an air of mystery. Only the waistcoat is real.' },
      easel:    { kind: 'tool', tool: 'palette', label: 'Easel', box: [194, 292, 189, 386] },
      trunk:    { kind: 'puzzle', puzzle: 'cipher', label: 'Travelling trunk', box: [1076, 668, 352, 193], dud: 'The trunk is full of theatre costumes. You resist the pirate hat.' },
      count:    { kind: 'count', label: 'Hat boxes', box: [1400, 345, 190, 380], text: 'Striped hat boxes, stacked any old how.' },
    },
    conservatory: {
      bench:    { kind: 'state', label: 'Garden bench', box: [1087, 450, 500, 282] },
      fountain: { kind: 'hide', label: 'Lily fountain', box: [560, 490, 462, 250] },
      potting:  { kind: 'slot', label: 'Potting bench', box: [106, 462, 340, 208], near: 'among the flowerpots', dud: 'Compost, twine and a snail named Gerald, according to the label.' },
      door:     { kind: 'slot', label: 'Watering can', box: [990, 612, 135, 97], near: 'behind the watering can', dud: 'Half a can of rainwater and a leaf.' },
      count:    { kind: 'count', label: 'Orchids', box: [112, 300, 390, 114], text: 'Prize orchids. The card says “Do not sing to them”.' },
    },
    boathouse: {
      crate:    { kind: 'state', label: 'Lantern and tide post', box: [1068, 381, 145, 350] },
      engine:   { kind: 'hide', label: 'Motorboat engine box', box: [681, 568, 165, 99] },
      bench:    { kind: 'slot', label: 'Workbench', box: [1189, 478, 336, 191], near: 'under the workbench', dud: 'Varnish, sandpaper and a half-carved duck.' },
      rope:     { kind: 'slot', label: 'Coiled rope', box: [145, 695, 182, 126], near: 'under the coiled rope', dud: 'You lift the rope. A crab salutes and leaves.' },
      tackle:   { kind: 'tool', tool: 'magnet', label: 'Fishing tackle', box: [142, 250, 220, 386] },
      fuse:     { kind: 'puzzle', puzzle: 'wires', label: 'Fuse box', box: [1286, 236, 112, 152], dud: 'The fuse box is humming along nicely. Nothing hidden inside.' },
      count:    { kind: 'count', label: 'Lobster pots', box: [1158, 651, 441, 201], text: 'Lobster pots. Nobody home.' },
    },
  };

  /* Things that are only there to be poked at. They cost no time and prove nothing. lamp: which lamps the switch works. */
  const POKES = {
    hall: {
      door:     { label: 'Front door', box: [643, 238, 201, 411], text: 'Bolted, chained and bolted again. The storm has tried the handle twice and gone away in a sulk.' },
      post:     { label: 'The post', box: [649, 628, 150, 58], text: 'Two bills, a seed catalogue and a postcard from a man who is having a lovely time in Whitby.' },
      tablelamp: { label: 'Table lamp', box: [266, 446, 72, 84], lamp: 'buzz', on: 'It buzzes, thinks about it, and comes back on.', out: 'Click. The telephone table has gone very dark and rather sinister.' },
      tubes:    { label: 'Speaking tubes', box: [215, 35, 106, 361], text: 'You blow down the one marked “Kitchen”. After a moment the kitchen blows back.' },
      fern:     { label: 'Potted fern', box: [211, 511, 139, 189], text: 'It has lived in this hall for thirty years on cold tea and spite.' },
      boots:    { label: 'Wellingtons', box: [498, 585, 64, 78], text: 'There’s a newt in the left one. He was here first, so you apologise.' },
      barometer: { label: 'Barometer', box: [975, 315, 66, 65], text: 'The needle points to “Stormy”. Underneath, in pencil, somebody has added “obviously”.' },
      statue:   { label: 'Bronze lamp', box: [1211, 304, 65, 186], text: 'She has been holding that lamp up since 1911 and would like a sit down.' },
      admiral:  { label: 'The Admiral', box: [1183, 14, 206, 246], text: 'Admiral Gullwick. He crossed every ocean there is, and got lost twice on the way to the bathroom.' },
      bags:     { label: 'Luggage', box: [1406, 545, 193, 217], text: 'Somebody’s aunt left it here in 1922. Nobody has dared to open it, in case she’s still cross.' },
      bucket:   { label: 'Bucket', box: [1313, 685, 86, 75], text: 'Drip. You wait. Drip. You leave before it becomes a hobby.' },
    },
    gallery: {
      curtain2: { label: 'The other curtain', box: [582, 0, 141, 650], text: 'Velvet, dust and a cricket ball. It has been there since a very exciting summer.' },
      sun:      { label: 'Sunburst lamp', box: [709, 96, 221, 175], lamp: 'lamp', on: 'The sun comes up. It’s the only one you’ll see tonight.', out: 'Sunset. The whole room holds its breath.' },
      sea:      { label: 'Picture of the sea', box: [992, 112, 178, 165], text: '“Calm Evening off Gullwick Point”. It must be a very old painting.' },
      metronome: { label: 'Metronome', box: [1172, 437, 58, 59], text: 'Tick. Tock. Tick. You put it back before you start marching.' },
      cello:    { label: 'Cello', box: [985, 395, 108, 271], text: 'You pluck the low string. Somewhere in the house a dog sits up and has a think.' },
      harp:     { label: 'Harp', box: [0, 331, 137, 415], text: 'Eleven strings are missing. The spiders have replaced nine of them, and done it rather well.' },
      bucket:   { label: 'Bucket', box: [885, 631, 68, 58], text: 'Rainwater, in B flat.' },
    },
    kitchen: {
      range:    { label: 'Kitchen range', box: [354, 475, 399, 194], text: 'It has been alight since the old King’s birthday. Nobody can remember which king.' },
      logs:     { label: 'Log basket', box: [120, 596, 118, 99], text: 'Logs, kindling and a croquet hoop. It was a long winter.' },
      broom:    { label: 'Broom', box: [350, 372, 58, 278], text: 'Worn down on one side only. Whoever sweeps in here always starts from the left.' },
      bread:    { label: 'Loaf of bread', box: [396, 556, 112, 66], text: 'You knock on it. It’s either done or somebody’s in.' },
      bells:    { label: 'Servants’ bells', box: [755, 110, 232, 123], lamp: 'buzz', on: 'The little red bulb is back, buzzing like a wasp in a jam jar.', out: 'You tap the red bulb and it goes out. The silence is delicious.' },
      pans:     { label: 'Pots and pans', box: [775, 249, 206, 102], text: 'You try not to touch them. You touch them. Everybody in the house now knows you’re in the kitchen.' },
      bucket:   { label: 'Mop and bucket', box: [1273, 384, 98, 331], text: 'Grey water and a very tired mop. You know exactly how it feels.' },
      mouse:    { label: 'Mouse hole', box: [904, 600, 58, 58], text: 'Two bright eyes and a crumb of cheese. The mouse would like to speak to a solicitor.' },
    },
    library: {
      owl:      { label: 'Stuffed owl', box: [1222, 278, 58, 67], text: 'It looks wise, but it’s full of sawdust. You’ve met people like that.' },
      steps:    { label: 'Little steps', box: [1357, 400, 132, 278], text: 'For reaching the third shelf. A second, smaller set would be handy for reaching these.' },
      mclock:   { label: 'Mantel clock', box: [721, 336, 87, 58], text: 'It stopped at twenty to four in 1926, and has been right twice a day ever since.' },
      bellows:  { label: 'Bellows', box: [590, 542, 58, 139], text: 'You give them a squeeze. The fire perks up and so do you.' },
      standlamp: { label: 'Standard lamp', box: [1311, 346, 94, 333], lamp: 'buzz', on: 'It hums, blinks twice and gets on with it.', out: 'Off. The armchair looks a good deal more suspicious now.' },
    },
    study: {
      lamp:     { label: 'Desk lamp', box: [835, 461, 85, 85], lamp: 'lamp', on: 'The desk comes back, and nothing on it has moved. Good.', out: 'Dark. You can hear the filing cabinet settling.' },
      sandwich: { label: 'Half a sandwich', box: [920, 512, 58, 58], text: 'Cheese and pickle, one bite taken. The rest was filed.' },
      moths:    { label: 'Case of moths', box: [163, 144, 173, 133], text: 'Every one is labelled in tiny handwriting. The last label just says “ate my scarf”.' },
      radio:    { label: 'Wireless', box: [1007, 399, 87, 96], text: '“…gales in all areas. Repeat, all areas. Please stop asking.”' },
      keylamp:  { label: 'Picture light', box: [1156, 142, 82, 58], lamp: 'buzz', on: 'A smart tap, and on it comes again.', out: 'It goes out with a small, offended ping.' },
      bin:      { label: 'Wastepaper bin', box: [343, 594, 75, 80], text: 'Nine drafts of a letter to the council about the gulls. They get shorter, and ruder.' },
    },
    attic: {
      star:     { label: 'Theatre star', box: [1043, 186, 212, 253], lamp: 'buzz', on: 'Fizz, flicker, and there it is. Still a star, whatever the bulbs think.', out: 'You pull the plug. Somewhere a ghost says “Well, really”.' },
      cage:     { label: 'Birdcage', box: [65, 494, 101, 119], text: 'Empty, with the door open and a tiny ladder outside. Good for him.' },
      masks:    { label: 'Theatre masks', box: [560, 141, 93, 121], text: 'One has just heard the joke. The other one was told it.' },
      horse:    { label: 'Rocking horse', box: [158, 550, 283, 241], text: 'He creaks forward, creaks back, and gives you a look that says he remembers a better class of rider.' },
      ghost:    { label: 'Something under a sheet', box: [1306, 406, 230, 270], text: 'You count to three and lift the sheet. It’s a chair. You both pretend that didn’t happen.' },
      lantern:  { label: 'Storm lantern', box: [289, 128, 58, 105], lamp: 'lamp', on: 'Lit again. The rafters look almost friendly.', out: 'You turn it down. Now there’s only the moon, and she isn’t saying anything.' },
    },
    conservatory: {
      heron:    { label: 'Bronze heron', box: [744, 352, 118, 136], text: 'He has been watching that pool for forty years. The fish have never once let on.' },
      gerald:   { label: 'Gerald', box: [432, 644, 58, 58], text: 'Gerald has moved eleven inches since Tuesday. He has an alibi for every one of them.' },
      gnome:    { label: 'Garden gnome', box: [4, 596, 104, 129], text: 'He’s been fishing down the drain all evening. You ask if they’re biting. He says nothing, which is professional.' },
      fern:     { label: 'Tree fern', box: [0, 533, 182, 275], text: 'It tickles. You are now wearing some of it.' },
      lanternl: { label: 'Hanging lantern', box: [257, 0, 79, 233], lamp: 'lamp', on: 'Warm light, and forty surprised moths.', out: 'The leaves close in a little. They were waiting for that.' },
      lanternr: { label: 'Faulty lantern', box: [1319, 0, 79, 213], lamp: 'buzz', on: 'You flick it with one finger. It comes on out of fright.', out: 'It was going to go out anyway. You’ve only saved it the trouble.' },
    },
    boathouse: {
      floats:   { label: 'Glass floats', box: [362, 132, 74, 173], text: 'You see yourself three times, upside down, looking no cleverer.' },
      anchor:   { label: 'Anchor', box: [41, 484, 175, 203], text: 'You try to lift it. The anchor wins, as anchors do.' },
      bulb:     { label: 'Bare bulb', box: [1262, 0, 71, 240], lamp: 'buzz', on: 'It crackles, and then it glows. You step back a bit.', out: 'Off. The fuse box hums a little louder to keep its spirits up.' },
      lantern:  { label: 'Hanging lantern', box: [212, 0, 77, 227], lamp: 'lamp', on: 'Better. The sea looks further away with the light on.', out: 'Now it’s only you, the tide and the lighthouse.' },
      gull:     { label: 'Gull', box: [1134, 320, 98, 71], text: 'It’s a real one. It has been sitting there all night, judging the knots.' },
    },
  };

  /* Where the guest in each room stands: x (feet centre), y (feet), height in px. */
  const STAND = {
    hall: [905, 858, 510], gallery: [530, 850, 520], kitchen: [880, 850, 510], library: [880, 850, 505],
    study: [1062, 850, 500], attic: [100, 862, 505], conservatory: [452, 850, 510], boathouse: [520, 852, 510],
  };

  const TOOLS = {
    poker:   { name: 'Fire poker',    a: 'the fire poker',    mark: 'prised', noise: 'loud',  size: 'big',   there: 'The poker is in its stand under a coat of cold ash. Nobody has touched it tonight.', gone: 'The tongs and the brush are here. The poker isn’t.' },
    palette: { name: 'Palette knife', a: 'the palette knife', mark: 'prised', noise: 'quiet', size: 'small', there: 'The palette knife is glued to the easel by a blob of dried paint. Nobody used it tonight.', gone: 'Brushes, paints, a turpentine jar. The palette knife is missing from its groove.' },
    icepick: { name: 'Ice pick',      a: 'the ice pick',      mark: 'picked', noise: 'loud',  size: 'big',   there: 'The long ice pick is frozen fast into the ice block. It’s been there all evening.', gone: 'There’s a neat, deep hole in the ice where the long ice pick ought to be.' },
    hatpin:  { name: 'Hatpin',        a: 'the hatpin',        mark: 'picked', noise: 'quiet', size: 'small', there: 'Lady Gullwick’s hatpin is still stuck through her best hat, with the veil wound round it.', gone: 'Lady Gullwick’s best hat, with two small holes and no hatpin.' },
    key:     { name: 'Skeleton key',  a: 'the skeleton key',  mark: 'clean',  noise: 'loud',  size: 'small', there: 'The old skeleton key is on its hook, tied down with the housekeeper’s ribbon. The knot hasn’t been touched. It only fits cases and cupboards, and it shrieks in every one of them.', gone: 'A row of keys and one bare hook, labelled “Skeleton, for cases and cupboards. Shrieks in the lock.”' },
    magnet:  { name: 'Fishing magnet', a: 'the fishing magnet', mark: 'clean', noise: 'quiet', size: 'big',  there: 'The salvage magnet and its pole are still padlocked to the wall.', gone: 'The padlock hangs open. The salvage magnet and its long pole have gone.' },
  };
  const MARKS = {
    prised: { title: 'A bent frame', text: 'The lock is untouched, but the brass frame of the case is bent outward. Somebody prised it open with something flat and strong.', short: 'The case was prised open' },
    picked: { title: 'A scratched lock', text: 'Fine bright scratches ring the keyhole. Somebody picked the lock with something long and sharp.', short: 'The lock was picked' },
    clean:  { title: 'Not a scratch', text: 'There isn’t a mark on the case. The lock simply opened, as if it had been asked nicely.', short: 'The case was opened without a mark' },
  };
  const FITS = { mark: { prised: ['poker', 'palette'], picked: ['icepick', 'hatpin'], clean: ['key', 'magnet'] } };

  const HIDES = {
    clock:    { room: 'hall',         name: 'Grandfather clock', a: 'the grandfather clock',   level: 'ground', touch: 'oily',  metal: false, look: 'It ticks as if nothing had happened.' },
    horn:     { room: 'gallery',      name: 'Gramophone',        a: 'the gramophone horn',     level: 'ground', touch: 'dusty', metal: true,  look: 'The brass horn is big enough to lose a cat in.' },
    kettle:   { room: 'kitchen',      name: 'Copper kettle',     a: 'the big copper kettle',   level: 'ground', touch: 'damp',  metal: true,  look: 'It holds four gallons and weighs about the same as you.' },
    atlas:    { room: 'library',      name: 'Giant atlas',       a: 'the hollow atlas',        level: 'up',     touch: 'dusty', metal: false, slim: true, look: 'It’s as thick as a doorstep. It sounds a little hollow.' },
    globe:    { room: 'study',        name: 'Standing globe',    a: 'the standing globe',      level: 'up',     touch: 'oily',  metal: false, look: 'It spins on a well-greased axle, and there’s a seam around the equator.' },
    bath:     { room: 'attic',        name: 'Tin bath',          a: 'the tin bath in the attic', level: 'up',   touch: 'damp',  metal: true,  look: 'Rain drips in from the roof. The water is too dark to see the bottom.' },
    fountain: { room: 'conservatory', name: 'Lily fountain',     a: 'the lily fountain',       level: 'out',    touch: 'damp',  metal: false, look: 'Lily pads cover the whole pool. Anything could be under them.' },
    engine:   { room: 'boathouse',    name: 'Boat engine box',   a: 'the motorboat’s engine box', level: 'out', touch: 'oily',  metal: true,  look: 'A steel box with a heavy lid. The catch is stiff with grease.' },
  };
  const LEVELS = {
    ground: { title: 'Tracks that stay put', text: 'Scuffs on the hall rug, made in the dark and in a hurry. They never go near the stairs or the front door. Whatever the thief was carrying stayed on the ground floor.', short: 'It’s hidden on the ground floor', next: 'Tomorrow, hide it on the ground floor.' },
    up:     { title: 'Tracks to the stairs', text: 'Scuffs on the hall rug, made in the dark and in a hurry. They run straight to the stairs and only the toes touched. The thief went up.', short: 'It’s hidden upstairs', next: 'Tomorrow, hide it upstairs.' },
    out:    { title: 'Tracks to the door', text: 'Scuffs on the hall rug, made in the dark and in a hurry, and rain blown in over them. The thief went out of the front door.', short: 'It’s hidden outside the main house', next: 'Tomorrow, take it out of the house.' },
  };
  const TOUCH = {
    dusty: { title: 'A dusty glove', text: 'One of the white gloves from the display case. The fingertips are furred with old, dry dust.', short: 'The hiding place is dry and dusty' },
    oily:  { title: 'An oily glove', text: 'One of the white gloves from the display case. The fingertips are black with machine oil.', short: 'The hiding place is oily' },
    damp:  { title: 'A damp glove', text: 'One of the white gloves from the display case. It’s soaked to the wrist.', short: 'The hiding place is wet' },
  };
  /* `lines` is what the torn or scrambled version of a note says, so the finished card has to say the same. */
  const METAL = {
    true:  { title: 'Orders: where to hide it', text: '“Tuck it inside, where I told you. Metal will clang, so mind your elbows. I will collect it while they are all finding their coats.” There’s no name, only a drawing of a magpie’s feather.', short: 'The hiding place is made of metal', next: 'Tomorrow, hide it in something metal.', lines: ['TUCK IT INSIDE', 'METAL WILL CLANG'] },
    false: { title: 'Orders: where to hide it', text: '“Tuck it inside, where I told you. It is not a metal thing, so it won’t ring if you knock it. I will collect it while they are all finding their coats.” There’s no name, only a drawing of a magpie’s feather.', short: 'The hiding place isn’t metal', next: 'Tomorrow, hide it in something that isn’t metal.', lines: ['TUCK IT INSIDE', 'NOT A METAL THING'] },
  };
  /* On the last night nobody is giving orders. The Magpie is making notes. */
  const METAL_LAST = {
    true:  { title: 'The Magpie’s own notes', text: '“Tonight I must do it myself. Tuck it inside, and remember that metal will clang.” In the corner there’s a drawing of a magpie’s feather.', short: 'The hiding place is made of metal' },
    false: { title: 'The Magpie’s own notes', text: '“Tonight I must do it myself. Tuck it inside. It is not a metal thing, so it won’t ring if I knock it.” In the corner there’s a drawing of a magpie’s feather.', short: 'The hiding place isn’t metal' },
  };
  const SIZE = {
    small: { title: 'Orders: what to use', text: '“Borrow the tool during supper. It fits in a pocket, and nobody will miss it till morning.” There’s no name, only a drawing of a magpie’s feather.', short: 'The tool fits in a pocket', next: 'Tomorrow, borrow something that fits in a pocket.', lines: ['BORROW THE TOOL', 'IT FITS IN A POCKET'] },
    big:   { title: 'Orders: what to use', text: '“Borrow the tool during supper. It is too long for a pocket, so hide it under your coat.” There’s no name, only a drawing of a magpie’s feather.', short: 'The tool is too long for a pocket', next: 'Tomorrow, borrow something too long for a pocket.', lines: ['BORROW THE TOOL', 'TOO LONG FOR A POCKET'] },
  };

  /* Why the thief did it. The Magpie either threatened them or promised them something, and it was about money, the past or the future. */
  const TONE = {
    threat:  { title: 'Orders: a threat', text: '“Do as I say, or you will be sorry. You know I can do it.” There’s no name, only a drawing of a magpie’s feather.', short: 'The thief was threatened', lines: ['DO AS I SAY', 'OR YOU WILL BE SORRY'] },
    promise: { title: 'Orders: a promise', text: '“Do this one thing, and I will help you to what you want most. I keep my promises.” There’s no name, only a drawing of a magpie’s feather.', short: 'The thief was promised something', lines: ['DO THIS ONE THING', 'AND I WILL HELP YOU'] },
  };
  const TOPIC = {
    money:  { title: 'A final demand', text: 'A bill, dropped {near} and stamped FINAL DEMAND in red. Somebody has cut the name out with nail scissors and pinned a magpie’s feather in the hole. The thief’s weak spot was money.', short: 'The thief’s weak spot was money', list: 'The thief’s weak spot was money', mind: 'worried about money' },
    past:   { title: 'A spoiled photograph', text: 'An old photograph, dropped {near}. One face has been cut out, and “I KNOW WHAT HAPPENED” is written on the back in capitals. A magpie’s feather is pinned to the corner. The thief’s weak spot was something in the past.', short: 'The thief’s weak spot was the past', list: 'The thief’s weak spot was something in the past', mind: 'worried about the past' },
    future: { title: 'A ringed date', text: 'A page from this year’s calendar, dropped {near}. One day this week has a ring round it, and “YOUR BIG CHANCE” beside it. A magpie’s feather is pinned through the middle. The thief’s weak spot was something they were hoping for.', short: 'The thief was hoping for something', list: 'The thief’s weak spot was something they were hoping for', mind: 'hoping for something big' },
  };
  const WHYS = {
    debt:      { name: 'Debts called in', tone: 'threat',  topic: 'money',  a: 'because the Magpie threatened to call in {their} debts', did: 'The Magpie threatened to have every penny called in at once.' },
    blackmail: { name: 'An old secret',   tone: 'threat',  topic: 'past',   a: 'because the Magpie threatened to tell an old secret', did: 'The Magpie threatened to tell the newspapers.' },
    sabotage:  { name: 'A chance at risk', tone: 'threat', topic: 'future', a: 'because the Magpie threatened to spoil {their} big chance', did: 'The Magpie threatened to see that it never happened.' },
    bribe:     { name: 'Debts paid off',  tone: 'promise', topic: 'money',  a: 'because the Magpie promised to pay off {their} debts', did: 'The Magpie promised to pay the lot.' },
    justice:   { name: 'A name cleared',  tone: 'promise', topic: 'past',   a: 'because the Magpie promised to clear {their} name', did: 'The Magpie promised to put a stop to the talk for good.' },
    dream:     { name: 'A dream come true', tone: 'promise', topic: 'future', a: 'because the Magpie promised {them} {their} big chance', did: 'The Magpie promised to make sure of it.' },
  };
  /* The clockwork timer gives away one thing about the Magpie each night. */
  const TIMER = {
    text: 'Wired to the fuses there’s a clockwork timer, set to cut the lights at nine and bring them back five minutes later. A magpie’s feather is stuck to the lid. It only runs for three hours, so whoever wound it was in the house this evening.',
    hair:   { text: v => `One ${v} hair is caught in the cogs.`, short: v => `The Magpie has ${v} hair` },
    height: { text: v => v === 'tall' ? 'It was up on a beam eight feet high, with the wires hanging down, and there’s no ladder. The Magpie is tall.' : 'There’s an upturned bucket underneath, with two scuff marks on it. The Magpie is short, and needed a step up.', short: v => `The Magpie is ${v}` },
    hand:   { text: v => `The brass is scratched where the key was turned. Those are the marks a ${v}-handed person leaves.`, short: v => `The Magpie is ${v}-handed` },
    scent:  { text: v => `It’s wrapped in a rag that smells strongly of ${v}.`, short: v => `The Magpie smells of ${v}` },
    place:  { text: v => v === 'staff' ? 'It’s tied up with the green cord that the staff wear their keys on. The Magpie works here.' : 'A clipped ferry ticket is folded under it to keep it level. The people who work here don’t need tickets. The Magpie came as a guest.', short: v => v === 'staff' ? 'The Magpie works in the house' : 'The Magpie came as a guest' },
  };
  /* The same thing, noticed by a thief who's willing to talk. */
  const SIGN = {
    hair: v => `I never saw a face. But there was one ${v} hair folded up inside the letter.`,
    height: v => v === 'tall' ? 'I saw a shadow on the wall, putting something in my coat pocket. It had to stoop.' : 'I saw a shadow on the wall, putting something in my coat pocket. It was up on its toes to reach.',
    hand: v => `I saw a hand come round the cloakroom door and slip something into my coat. It was the ${v} hand.`,
    scent: v => `I never saw a face. But the letter smelled of ${v}, and so did my pocket, for days.`,
    place: (v, staff) => v === 'staff' ? 'The cloakroom was locked when that letter got into my coat. Only the staff have the key.' : `The letter was written on the back of a ferry ticket. ${staff ? 'Those of us who work here' : 'The people who work here'} don’t need tickets.`,
  };
  const PLACE = { say: { staff: 'works in the house', guest: 'came as a guest' } };
  /* On the fourth night there's also a page of the sale catalogue under the timer: half of the reason behind it all. */
  const WEDGE = {
    sold: { text: 'Under the timer is a page of the catalogue for Saturday’s sale. Somebody has written a price beside every treasure, in Austrian money.', short: 'The Magpie meant to sell the treasures' },
    kept: { text: 'Under the timer is a page of the catalogue for Saturday’s sale. Somebody has scratched out the word SALE so hard that the paper has torn.', short: 'The Magpie never meant to sell the treasures' },
  };
  /* What the Magpie wanted all along. Two finds on the last night settle it. */
  const FATE = {
    sold: { title: 'The Magpie’s nest', text: 'There’s a loose brick beside the fuse box, scraped clean as if it was moved only tonight. Behind it is a hollow lined with black and white feathers: the Magpie’s nest. Inside are five packing labels, one for each night’s treasure, addressed to a dealer in Vienna. The top one has a price on it already.', short: 'The Magpie meant to sell the treasures' },
    kept: { title: 'The Magpie’s nest', text: 'There’s a loose brick beside the fuse box, scraped clean as if it was moved only tonight. Behind it is a hollow lined with black and white feathers: the Magpie’s nest. Inside is a sketchbook with a careful drawing of each treasure. Under every one is written “NOT FOR SALE”.', short: 'The Magpie never meant to sell the treasures' },
  };
  const GRUDGE = {
    angry: { title: 'A letter never sent', text: '“Dear Lady Gullwick, you never asked what your good luck cost other people. Soon you will know.” It was never posted.', short: 'The Magpie is angry with Lady Gullwick', said: 'She never asked what her good luck cost other people. Soon she will know.', lines: ['YOU NEVER ASKED', 'SOON YOU WILL KNOW'] },
    fond:  { title: 'A letter never sent', text: '“Dear Lady Gullwick, please forgive me. You were always kind, and none of this is your fault.” It was never posted.', short: 'The Magpie is fond of Lady Gullwick', said: 'Nothing at all. She was always kind to me. I only wish it could be anybody else’s house.', lines: ['PLEASE FORGIVE ME', 'YOU WERE ALWAYS KIND'] },
  };
  const GRAND = {
    profit:  { name: 'For the money', fate: 'sold', grudge: 'fond', a: 'for the money, and nothing personal',
      story: 'It was never personal. A dealer in Vienna was paying by the piece, and {name} was tired of being the poorest person in a rich house. {They} picked out guests with something to lose, and let them take the risks.',
      law: 'The constable takes {name} across on the last ferry. The dealer in Vienna waits at the station for a parcel, and gets six policemen instead. On Saturday Lady Gullwick sells her treasures after all, and buys the village a new lifeboat.',
      mercy: 'You speak up for {name}, who tells the police everything about the dealer in Vienna. Four more stolen collections turn up in his cellar. {Name} goes home on the last ferry, a good deal poorer and a good deal lighter.' },
    ruin:    { name: 'To ruin Lady Gullwick', fate: 'sold', grudge: 'angry', a: 'to ruin Lady Gullwick',
      story: 'The money hardly mattered. Years ago Lady Gullwick laughed at {name} in front of the whole county, and forgot about it by teatime. {Name} did not. {They} meant to sell every treasure in the house, and send Lady Gullwick the receipts.',
      law: '{Name} goes quietly, and takes the quarrel along. Lady Gullwick reads your whole report, shuts herself in the study, and comes out an hour later looking older. She never does remember what she said.',
      mercy: 'You put the two of them in the study and shut the door. There’s shouting. Then there’s nothing. Then there’s the sound of two people laughing until they cry. Lady Gullwick says she’s sorry, and means it.' },
    rescue:  { name: 'To stop the sale', fate: 'kept', grudge: 'fond', a: 'to stop the treasures being sold',
      story: 'On Saturday the collection was to be split up and sold to five different countries. {Name} couldn’t bear it. {They} meant to hide every piece until the sale was called off, and then put them all back where they belonged.',
      law: 'The constable takes {name} away. On Saturday the treasures are sold, one by one, to five different countries. Nobody from the village goes to watch.',
      mercy: 'You tell Lady Gullwick why {they} did it. She’s quiet for a long time. Then she cancels the sale and turns the music room into a museum. {Name} looks after the key.' },
    reclaim: { name: 'To take back what was stolen', fate: 'kept', grudge: 'angry', a: 'to take back what was stolen long ago',
      story: 'The treasures were never the Gullwicks’ to begin with. A hundred years ago the first Lord Gullwick took them from the wreck of a ship that belonged to {name}’s family, and wrote “found” beside them in the house books. {Name} found the page years ago, and had waited ever since for Lady Gullwick to own up.',
      law: '{Name} is taken away, and the treasures stay where they are. But you keep the page from the house books, folded up in your notebook. Being solved isn’t the same as being settled.',
      mercy: 'You lay the old house book in front of Lady Gullwick, open at the right page. She reads it twice. The sale is called off, and by Sunday the treasures have gone home with {name}, and the glass cases stand empty on purpose.' },
  };

  /* Marks the thief left on things taken from the music room. {near} = where it was dropped. */
  const TRAITS = {
    hair: { label: 'Hair', thing: 'the cushion from the display case', values: ['dark', 'red', 'silver'], say: { dark: 'dark hair', red: 'red hair', silver: 'silver hair' },
      title: { dark: 'A dark hair', red: 'A red hair', silver: 'A silver hair' },
      text: v => `The velvet cushion from the display case, dumped {near}. One ${v} hair is caught in the pile.`, list: v => `The thief has ${v} hair` },
    height: { label: 'Height', thing: 'the clapper from the burglar bell', values: ['tall', 'short'], say: { tall: 'tall', short: 'short' },
      title: { tall: 'A high reach', short: 'Something to stand on' },
      text: v => v === 'tall' ? 'The clapper from the music room’s burglar bell, found {near}. The bell hangs nine feet up, and nobody had moved a chair. The thief is tall.' : 'The clapper from the music room’s burglar bell, found {near}. It’s wrapped in a cushion cover with two shoe marks on it, so somebody had to stand on a cushioned stool to reach. The thief is short.', list: v => `The thief is ${v}` },
    hand: { label: 'Hand', thing: 'the cord from the display case', values: ['left', 'right'], say: { left: 'left-handed', right: 'right-handed' },
      title: { left: 'A left-handed knot', right: 'A right-handed knot' },
      text: v => `The cord from the display case, found {near}. It’s been tied off in a hurry, and the knot is wound the way a ${v}-handed person winds it.`, list: v => `The thief is ${v}-handed` },
    shoes: { label: 'Shoes', thing: 'the nameplate from the display case', values: ['hobnail', 'smooth', 'rubber'], say: { hobnail: 'hobnail boots', smooth: 'smooth-soled shoes', rubber: 'rubber-soled shoes' },
      title: { hobnail: 'A hobnail print', smooth: 'A smooth print', rubber: 'A criss-cross print' },
      text: v => `The nameplate from the display case, found {near}. Somebody trod on it: ${{ hobnail: 'rows of little dents from a hobnailed boot', smooth: 'one long, smooth smear with no tread at all', rubber: 'the crisp criss-cross of a rubber sole' }[v]}.`, list: v => `The thief wore ${{ hobnail: 'hobnail boots', smooth: 'smooth-soled shoes', rubber: 'rubber soles' }[v]}` },
    scent: { label: 'Scent', thing: 'the dust cloth from the display case', values: ['pipe smoke', 'lavender', 'peppermint'], say: { 'pipe smoke': 'smells of pipe smoke', lavender: 'smells of lavender', peppermint: 'smells of peppermint' },
      title: { 'pipe smoke': 'A smoky cloth', lavender: 'A lavender cloth', peppermint: 'A minty cloth' },
      text: v => `The dust cloth from the display case, stuffed {near}. It smells strongly of ${v}.`, list: v => `The thief smells of ${v}` },
  };

  /* hello / later / last = how they greet Tess on nights 1-2, 3-4 and 5. caught = what they say when a lie comes out, firm = the same question to
     somebody who wasn't lying, slip = the Magpie's version on the last night. confess and own = when they're named as the thief; mask = as the Magpie.
     after = what became of them, if Tess let them talk. */
  const SUSPECTS = {
    brine: { name: 'Captain Brine', short: 'the Captain', role: 'Retired lighthouse keeper', they: 'he', hair: 'silver', height: 'tall', color: '#2f4a6d', place: 'guest', shoes: ['hobnail', 'rubber'],
      hello: 'Evening, Miss Arkwright. The sea’s in a temper tonight, and so am I.',
      alone: 'At nine? I was {in}, {doing}. On my own, and that’s how I like it.',
      pair: 'At nine I was {in} with {other}. Neither of us budged, lights or no lights.',
      loud: 'I heard a great clunk from the music room, right in the dark. Like an anchor going down.',
      quiet: 'Not a sound from the music room. I can hear a bell buoy at two miles, so I’d have heard. Quiet work, that was.',
      up: 'Footsteps on the stairs, just after nine. Going up, two at a time.', ground: 'While the lights were out, somebody was hurrying about on the ground floor. Nobody touched the stairs, or opened a door to the weather, till they came back on.', out: 'I felt the draught when the front door went. Somebody ran out into that storm.',
      gossip: 'I’ll not point a finger. But {x} asked me twice what {t} might be worth.',
      doing: { hall: 'watching the barometer drop', kitchen: 'warming my bones by the range', library: 'reading the old tide tables', study: 'looking over the sea charts', attic: 'looking out for ships’ lights', conservatory: 'listening to the rain on the glass', boathouse: 'checking the moorings' },
      worry: { money: 'Money, if you must know. I owe more on my lighthouse than I’ll ever earn.', past: 'Old ghosts. The Patience went down on the rocks thirty years ago, and folk still ask whether my lamp was lit.', future: 'The lifeboat needs a new coxswain. I’ve put my name in, at my age. They decide this week.' },
      thing: { money: 'the money he owes on his lighthouse', past: 'whether his lamp was lit the night the Patience sank', future: 'his place on the lifeboat crew' },
      secret: 'All right. I was {true}, learning to knit. There’s a grandchild on the way. Not a word to the others.', item: 'half a tiny blue bootee, still on the needles, tagged “A. Brine”',
      caught: 'Then I was mistaken. A man can lose his bearings in the dark. Write down what you like.', confess: 'Fair enough, lass. You’ve a brighter lamp than mine ever was.', mask: 'Aye. I kept a light for forty years, lass. You learn a lot about people, watching them in the dark.',
      later: 'You again, lass. Good. Every night there’s a face gone from that table, and I don’t care for it.', last: 'Four of us left, lass. I’ve known lifeboats with better odds.',
      firm: 'I told you where I was, lass. I’ve nothing to add and nothing to take away.', slip: 'I’d lost my bearings, that’s all. And I was never near that timer. …You hadn’t mentioned a timer, had you?',
      own: { money: 'That lamp was my whole life, and the bank wanted it back, brick by brick. I’d have sold my own beard.', past: 'Thirty years I’ve told folk my lamp was lit that night. Say a thing that long and you start to doubt it. I never slept for thinking of it.', future: 'One more season in the lifeboat. That’s all I wanted. One more time being useful.' },
      after: { money: 'keeps his lighthouse. Lady Gullwick buys the debt, and charges him one kipper a year.', past: 'finds the old logbook in his morning post. The lamp was lit. It says so, in ink.', future: 'is made coxswain of the lifeboat, beard and all.' } },
    odette: { name: 'Odette Fairweather', short: 'Miss Fairweather', role: 'Opera singer', they: 'she', hair: 'red', height: 'short', color: '#1f6b57', place: 'guest', shoes: ['smooth', 'rubber'],
      hello: 'Darling! At last, somebody with sense. I am simply in pieces about all this.',
      alone: 'At nine I was {in}, darling, {doing}. Quite alone. One must suffer for one’s art.',
      pair: 'I was {in} with {other}, darling, the whole time. I talked. {oHe} listened. It was perfect.',
      loud: 'There was a noise from the music room, a dreadful bang! I nearly swooned, and I never swoon for free.',
      quiet: 'The music room? Silent as a bad review. If someone was in there, they made no noise at all.',
      up: 'I heard someone dash up the stairs in the dark. No grace whatsoever.', ground: 'While it was dark, someone was scuttling about on the ground floor. They didn’t take the stairs, and they didn’t go out.', out: 'The front door banged and the cold came in. Someone went outside, in evening dress, I shouldn’t wonder.',
      gossip: 'I adore {x}, naturally. But I did see {ohim} admiring {t} rather hungrily at supper.',
      doing: { hall: 'waiting for my agent to telephone', kitchen: 'gargling with salt water', library: 'learning my lines', study: 'writing to my admirers', attic: 'trying on the old theatre costumes', conservatory: 'doing my breathing exercises', boathouse: 'practising my high notes where nobody would complain' },
      worry: { money: 'My dressmaker, my landlord, my florist. Darling, I owe simply everybody.', past: 'An old rumour. They say somebody else sang my most famous song, from behind the curtain. One never quite lives it down.', future: 'The Royal Opera, darling. They choose their leading lady this very week.' },
      thing: { money: 'her mountain of unpaid bills', past: 'who really sang her most famous song', future: 'her chance to star at the Royal Opera' },
      secret: 'Oh, very well. I was {true}, eating an entire trifle with my hands. If the papers hear of it, I’m finished.', item: 'an empty trifle bowl and one long green glove, very sticky',
      caught: 'How dare you. I was… overcome. An artist can’t be expected to remember rooms.', confess: 'Bravo, darling. A magnificent performance. I do so hate being upstaged.', mask: 'My finest role, darling, and nobody was ever supposed to clap. However did you see through it?',
      later: 'Darling, this house is turning into a very short play. Every night, another exit.', last: 'Four of us, darling. A quartet. And one of us is singing the wrong part.',
      firm: 'I said where I was, darling, and I never repeat a performance. Ask anybody.', slip: 'I was overcome, darling! Besides, I’d never write on such cheap paper. …Not that I’ve seen the letters, of course.',
      own: { money: 'I can live without applause, darling, but not without a roof. They were coming for the piano on Monday.', past: 'If it came out who really sang that song, I’d be a joke in three languages.', future: 'Twenty years in the chorus, darling, and one chance to stand at the front. I’d have stolen the moon.' },
      after: { money: 'pays her florist, her dressmaker and her landlord, in that order, after one sold-out concert on the pier.', past: 'stops her next concert halfway through, leads the real singer out from behind the curtain, and gets the longest ovation of her life.', future: 'opens at the Royal Opera. She sends you two tickets and a large photograph of herself.' } },
    quill: { name: 'Professor Quill', short: 'the Professor', role: 'Collector of moths', they: 'he', hair: 'dark', height: 'tall', color: '#b0812b', place: 'guest', shoes: ['smooth', 'rubber'],
      hello: 'Ah! Miss Arkwright. Mind the moth. It’s on your shoulder. No, don’t move.',
      alone: 'Nine o’clock… I was {in}, {doing}. On my own, I think. Yes. I’m nearly sure.',
      pair: 'I was {in} with {other}. I explained the feeding habits of the hawk moth. {oHe} was speechless.',
      loud: 'There was a loud report from the music room. It made me blot my notes.',
      quiet: 'I noted total silence from the music room at nine. I was listening for moths, you see.',
      up: 'Footsteps on the stairs, just after nine. I recorded them as “large mammal, ascending”.', ground: 'While it was dark, someone crossed the ground floor quickly. They didn’t climb the stairs, and they didn’t leave the house.', out: 'The front door opened, and the draught upset all my moths. Somebody had gone out into the storm.',
      gossip: 'I shouldn’t speculate. But {x} had a great many questions about {t}, and wrote down the answers.',
      doing: { hall: 'examining a moth on the coat stand', kitchen: 'mixing sugar water for the moths', library: 'looking up a wing pattern', study: 'labelling specimens', attic: 'counting the moths in the rafters', conservatory: 'setting a moth trap among the orchids', boathouse: 'looking for a rare marsh moth' },
      worry: { money: 'The museum has stopped my funds. I’ve been running the moth house on credit, and the credit has run out.', past: 'A moth was named after me. The Quill Hawk Moth. There are people who say I wasn’t the one who found it.', future: 'I’ve applied to lead the Amazon expedition. They tell us this week. I’ve packed already, which may have been hasty.' },
      thing: { money: 'the money he owes for his moth house', past: 'who really discovered the Quill Hawk Moth', future: 'his place on the Amazon expedition' },
      secret: 'Oh dear. I was {true}, crying over a novel. It was the one with the horse. Please don’t tell my colleagues.', item: 'a soggy novel about a brave horse, with “R. Quill” inside the cover',
      caught: 'That is… inconsistent with my notes. My notes must be wrong. They never are, though, are they?', confess: 'Yes. Your method was sound and your conclusion is correct. I’d give it full marks.', mask: 'I have always studied things that fly by night. In the end I became one. Full marks, Miss Arkwright.',
      later: 'Ah, Miss Arkwright. I’ve begun labelling the guests. It helps, when they keep disappearing.', last: 'Four specimens remain, Miss Arkwright. I’m one of them, which I find I don’t enjoy.',
      firm: 'I’ve checked my notes again. I was where I said I was. I even drew a small map.', slip: 'A slip in my notes, that’s all. One can’t wind a clock and keep a diary at the same… Did I say wind a clock?',
      own: { money: 'Four thousand moths depend on me, Miss Arkwright. They eat before I do. I couldn’t let their lamps go out.', past: 'It was my assistant who found that moth. I was going to say so. I’ve been going to say so for eleven years.', future: 'I’ve dreamed of the Amazon since I was six. I told myself it was only a trinket in a glass case.' },
      after: { money: 'keeps his moth house open by charging children a penny to hold a hawk moth. There’s a queue.', past: 'writes to the museum about who really found the moth. It carries his assistant’s name now. He says it suits her.', future: 'sails for the Amazon with eleven nets and no warm socks.' } },
    pottle: { name: 'Mrs Pottle', short: 'Mrs Pottle', role: 'The cook', they: 'she', hair: 'silver', height: 'short', color: '#5b7fa3', place: 'staff', shoes: ['hobnail', 'smooth'],
      hello: 'You’ve not eaten, have you? I can tell. Sit down before you fall down, Miss Tess.',
      alone: 'Nine o’clock I was {in}, {doing}. All by myself, and it was the first peace I’d had all day.',
      pair: 'I was {in} with {other}, love. We had a good old natter in the dark.',
      loud: 'I heard a right old clatter from the music room. I said to myself, that’s not one of my pans.',
      quiet: 'Quiet as a mouse in the music room. And I know what a mouse sounds like, I’ve chased enough.',
      up: 'Somebody went thumping up those stairs. I’d only just polished them, too.', ground: 'While it was dark, someone was scurrying about on the ground floor. They never went up, and they never went out.', out: 'The front door blew open and somebody went out. Let all my warm air out with them.',
      gossip: 'I don’t tell tales. But {x} went three times round {t} before the soup was even served.',
      doing: { hall: 'mopping up after the umbrellas', kitchen: 'seeing to the bread dough', library: 'hunting for my recipe book', study: 'doing the grocer’s accounts', attic: 'fetching the spare blankets', conservatory: 'picking mint for the sauce', boathouse: 'seeing if we’d caught a lobster' },
      worry: { money: 'My sister’s bakery, love. I signed for the loan, and now the bank’s turned nasty.', past: 'My plum cake. It won the County Cup in 1911, and there are one or two who say it was never my recipe.', future: 'There’s a little tea shop by the sea. The lease comes up this week, and oh, I do want it.' },
      thing: { money: 'the loan on her sister’s bakery', past: 'whose recipe really won the County Cup', future: 'the lease on a little tea shop by the sea' },
      secret: 'You’ve caught me, love. I was {true}, learning a tap dance. I’m entering the pier show in the spring.', item: 'a dance chart, “Tap in Ten Lessons”, dusted with flour and signed “M. Pottle”',
      caught: 'I must have muddled it. It’s been a long day. Have a biscuit. Please have a biscuit.', confess: 'Oh, you clever thing. I’m ever so sorry. There’s a pie in the oven, mind it doesn’t burn.', mask: 'Nobody looks at the cook, love. Thirty years of carrying trays, and you hear every secret in the house.',
      later: 'Another one gone, love? I’ve stopped laying the table by name. I just put out forks and hope.', last: 'Only four for supper, and I made enough for ten. Eat something, love. You’ll need it.',
      firm: 'I was where I said I was, love. You can ask me till the custard sets, it’ll be the same answer.', slip: 'I must have muddled it, love. And don’t you go lifting that loose brick, you’ll trap your… What brick? I never said brick.',
      own: { money: 'I signed that paper so my sister could have her ovens. If they took the bakery, they’d take it from the both of us.', past: 'It was my gran’s recipe, love, and I let them put my name on the cup. I’ve not enjoyed a plum since.', future: 'Six tables and a bell on the door. I’ve had the curtains picked out for nine years.' },
      after: { money: 'saves the bakery with a cake stall on the pier. The bank manager is a regular.', past: 'enters the County Cup again, under her gran’s name, and wins it again.', future: 'gets her tea shop: six tables, a bell on the door, and a slice on the house for you.' } },
    crane: { name: 'Dash Crane', short: 'Mr Crane', role: 'Racing pilot', they: 'he', hair: 'dark', height: 'short', color: '#8a4a2c', place: 'guest', shoes: ['hobnail', 'smooth'],
      hello: 'Hullo, Tess! Rotten luck, a theft and a storm. Can’t even fly you out of it.',
      alone: 'Nine? I was {in}, {doing}. Flying solo, I’m afraid.',
      pair: 'I was {in} with {other}. Told {ohim} about the Dover crash. Both of the Dover crashes.',
      loud: 'There was a bang from the music room. Sounded like a landing I’d rather forget.',
      quiet: 'Dead quiet from the music room. Whoever did it glided in with the engine off.',
      up: 'Somebody took the stairs at full throttle. Going up.', ground: 'While the lights were out, someone was taxiing about on the ground floor. No climb, and no exit either.', out: 'Somebody took off through the front door. In that crosswind!',
      gossip: 'Not cricket to tell, but {x} joked about how easy it would be to pinch {t}. At least, I think it was a joke.',
      doing: { hall: 'waiting for the weather report', kitchen: 'making myself a sandwich', library: 'reading up on engines', study: 'going over my flight maps', attic: 'judging the wind from the skylight', conservatory: 'having a quiet think', boathouse: 'admiring the motorboat' },
      worry: { money: 'I owe rather a lot on the aeroplane. The bank has started sending people round. Large people.', past: 'The Dover race. I won it, the other chap crashed, and people keep asking whether I saw his flare.', future: 'The Atlantic, Tess! They’re picking a pilot for the crossing this week, and I’m down to the last two.' },
      thing: { money: 'the money he owes on his aeroplane', past: 'what he saw the day he won the Dover race', future: 'his chance to fly the Atlantic' },
      secret: 'Hang it all. I was {true}, being airsick. Without leaving the ground. It was the noise of the wind. Don’t you dare laugh.', item: 'a paper bag, a tin of ginger biscuits and a note: “D. Crane, for emergencies”',
      caught: 'Navigation error. Happens to the best of us. Happens to me a great deal.', confess: 'Shot down in flames! Well flown, Tess. Honestly, well flown.', mask: 'I always did like a stunt. I didn’t think anyone was watching the sky. Well spotted, Tess.',
      later: 'Still here, Tess? So am I. I’ve taken to sitting with my back to the wall.', last: 'Last lap, Tess. Four in the air, and one of us is flying a false flag.',
      firm: 'Sorry, old thing, but that’s my story, and it happens to be true. I’d swear it on my propeller.', slip: 'Navigation error, that’s all. Anyway, a timer like that only runs for three hours, so I couldn’t… Look, forget I spoke.',
      own: { money: 'They were going to take the old girl away on a lorry. An aeroplane, Tess. On a lorry. I couldn’t stand it.', past: 'I did see his flare. I thought somebody else would stop. I’ve been flying away from it ever since.', future: 'Down to the last two, Tess. You don’t know what you’d do until you’re down to the last two.' },
      after: { money: 'keeps his aeroplane, and pays for it by giving the whole village rides, at a shilling a loop.', past: 'goes to Dover to see the other pilot. They talk all night. They’re building an aeroplane together now.', future: 'flies the Atlantic. He lands in the wrong country, but everybody is very nice about it.' } },
    sable: { name: 'Madame Sable', short: 'Madame Sable', role: 'Antiques dealer', they: 'she', hair: 'dark', height: 'tall', color: '#6e3560', place: 'guest', shoes: ['smooth', 'rubber'],
      hello: 'The girl detective. How charming. You have a cobweb on your hat.',
      alone: 'I was {in}, {doing}. Alone. I prefer the company of furniture.',
      pair: 'I was {in} with {other}. I would not call it a conversation, but I was certainly there.',
      loud: 'A crude, heavy noise came from the music room. No respect for antiques.',
      quiet: 'There was no sound from the music room. A professional touch. I was almost impressed.',
      up: 'Someone ran up the stairs. The third step creaks. It is Georgian.', ground: 'Someone hurried across the ground floor in the dark. Until the lights returned, nobody used the staircase or the front door.', out: 'The front door opened and shut. Someone preferred the storm to our company. I sympathised.',
      gossip: 'One hears things. {x} described {t} to me last week, in great detail, and asked what it would fetch.',
      doing: { hall: 'working out the age of the staircase', kitchen: 'admiring the old copper pans', library: 'looking for first editions', study: 'examining the writing desk', attic: 'looking for anything worth buying', conservatory: 'avoiding the conversation', boathouse: 'examining an old figurehead' },
      worry: { money: 'I borrowed a great deal to buy my shop. The lender has become impatient. I do not enjoy it.', past: 'I once sold a vase to a king. Somebody has begun to ask how old it really was.', future: 'The National Museum needs a new Keeper of Treasures. They choose this week. I expect to be chosen.' },
      thing: { money: 'the money she borrowed to buy her shop', past: 'the true age of a vase she once sold to a king', future: 'her hopes of a post at the National Museum' },
      secret: 'If you must know, I was {true}, talking to a teddy bear. He is called Augustus. He is a good listener.', item: 'an elderly teddy bear in a velvet cape, labelled “Property of M. Sable”',
      caught: 'You are mistaken, or I am. Let us say it is you.', confess: 'How tiresome. You have an excellent eye, child. Should you ever want a job, do not call me.', mask: 'A magpie only takes what others are careless with. You were not careless. I congratulate you.',
      later: 'You are still here. So am I. I begin to think we are the only two who can count.', last: 'Four left. I have attended auctions with less tension.',
      firm: 'I have told you where I was. I do not haggle.', slip: 'You are mistaken. And the feathers are a magpie’s, not a jackdaw’s, as anybody who had plucked… As I have been told.',
      own: { money: 'The man I borrowed from does not write letters. He sends his brothers. There are four of them.', past: 'The vase was eleven years old. The king was delighted with it. I wished him to stay delighted.', future: 'Thirty years of selling beautiful things to people who never look at them. For once, I wanted to be the one who keeps them.' },
      after: { money: 'pays back every penny, in person. The four brothers now cross the road when they see her.', past: 'writes to the king about the vase. He writes back that he always knew, and that he likes it.', future: 'becomes Keeper of Treasures at the National Museum. Nothing has gone missing since.' } },
    rory: { name: 'Rory Fennick', short: 'Rory', role: 'The gardener', they: 'he', hair: 'red', height: 'short', color: '#5c7a3c', place: 'staff', shoes: ['hobnail', 'rubber'],
      hello: 'Miss Tess! I haven’t touched a thing, I swear. Well, a few things. I’m the gardener.',
      alone: 'Me? I was {in}, {doing}. By myself, so I suppose that’s no good to you.',
      pair: 'I was {in} with {other}, miss. Ask {ohim}. We were playing I-spy, but it was dark.',
      loud: 'There was a whopping great clang from the music room. I dropped my turnip.',
      quiet: 'I never heard a thing from the music room, and I’ve got good ears. Whoever it was, they were ever so quiet.',
      up: 'Someone went up the stairs quick as a squirrel, right after nine.', ground: 'While it was dark, someone was running about on the ground floor. They never went upstairs, and the front door stayed shut.', out: 'I heard the front door go. Somebody went out in all that rain.',
      gossip: 'I don’t want to get anyone in trouble. But {x} was asking me which night the dog sleeps soundest.',
      doing: { hall: 'wiping my boots, like I’m always told to', kitchen: 'scrubbing the carrots', library: 'looking up what’s eating the roses', study: 'filling in the seed order', attic: 'fetching the bulbs down from the dry shelf', conservatory: 'covering the orchids against the cold', boathouse: 'bailing out the rowing boat' },
      worry: { money: 'I’m behind with the rent on my cottage, miss. A long way behind.', past: 'They say the old head gardener left because of something I did. I was only twelve. I never told anyone what I saw.', future: 'There’s a place going at the Royal Gardens, miss. A proper apprenticeship. I hear this week.' },
      thing: { money: 'the rent he owes on his cottage', past: 'why the old head gardener really left', future: 'his apprenticeship at the Royal Gardens' },
      secret: 'Please don’t tell. I was {true}, writing a poem. It’s about a marrow. It’s quite long.', item: 'eleven verses titled “Ode to a Marrow”, by R. Fennick',
      caught: 'I… I got mixed up. All the rooms look the same in the dark. Don’t they?', confess: 'I’m sorry, Miss Tess. I’m glad it was you that found out. I’ve felt sick all night.', mask: 'Everybody talks in front of the gardener, miss. I just wrote it all down. I never meant it to go this far.',
      later: 'Miss Tess, I’ve been keeping a list of who’s gone. I don’t like having a list.', last: 'It’s one of us four, isn’t it, miss? I keep looking at everybody’s hands.',
      firm: 'But that’s where I was, miss. Honest. I’d not lie to you, I go all red.', slip: 'I got mixed up, miss. I’ve only been down to that fuse box the four times. …To dust it, I mean.',
      own: { money: 'I’ve been sleeping in the potting shed since March, miss. I didn’t like to say.', past: 'It was me that left the gate open, miss, the night the deer ate the roses. Mr Harker took the blame for me.', future: 'Nobody in my family’s ever been asked for by name, miss. The Royal Gardens asked for me by name.' },
      after: { money: 'is given the gate lodge, rent free, with a proper stove in it.', past: 'finds old Mr Harker, and tells him he’s sorry. They’re growing roses together now.', future: 'starts at the Royal Gardens. His first marrow wins a ribbon.' } },
    thrupp: { name: 'Mr Thrupp', short: 'Mr Thrupp', role: 'The butler', they: 'he', hair: 'silver', height: 'tall', color: '#4b4458', place: 'staff', shoes: ['smooth', 'rubber'],
      hello: 'Good evening, miss. I regret to announce that there has been a crime.',
      alone: 'At nine o’clock I was {in}, miss, {doing}. Unaccompanied. One finds a moment where one can.',
      pair: 'I was {in} with {other}, miss, throughout the interruption to the lighting.',
      loud: 'I regret to say there was a loud noise from the music room, miss. Most irregular.',
      quiet: 'The music room was entirely silent, miss. I would have noticed. It is my profession to notice.',
      up: 'A person ascended the stairs shortly after nine, miss. At a run. One does not run on the stairs.', ground: 'Someone passed along the ground floor while it was dark, miss. The stairs and the outer doors were not used.', out: 'The front door was opened from within, miss, and not by me. Someone went out.',
      gossip: 'It is not my place, miss. However, {x} did enquire what time I lock up {t}.',
      doing: { hall: 'winding the clocks', kitchen: 'counting the spoons', library: 'straightening the books', study: 'sorting the evening post', attic: 'airing the winter curtains', conservatory: 'closing the vents against the storm', boathouse: 'trimming the lamps for the ferry' },
      worry: { money: 'I have had losses, miss, at the pigeon races. I would rather not name the sum.', past: 'There was a silver spoon, miss, in another house, in 1894. It was never found. One was never quite cleared.', future: 'The Palace needs an under-butler, miss. My interview is this week. I have pressed the trousers twice.' },
      thing: { money: 'his losses at the pigeon races', past: 'the silver spoon that vanished in 1894', future: 'his interview at the Palace' },
      secret: 'I must confess, miss. I was {true}, sliding down a banister I had built myself. It is a private passion.', item: 'a small home-made banister and a tin of wax, monogrammed “T”',
      caught: 'I fear I misspoke, miss. In forty years I have never misspoken. How very unfortunate.', confess: 'Very good, miss. If I may say so, the butler is so seldom suspected these days.', mask: 'One hears everything, miss, and is asked about nothing. I had rather hoped that would continue.',
      later: 'Good evening again, miss. I have taken to counting the guests as well as the spoons.', last: 'Supper was for four, miss. I regret to say that one of the four is not to be trusted.',
      firm: 'I can only repeat myself, miss. I was where I said. I would put it in writing.', slip: 'I misspoke, miss. And I should never fold a letter in three, so it cannot have been… I believe I have said too much.',
      own: { money: 'It began with one pigeon, miss. A very plausible pigeon.', past: 'I have polished every spoon in this house twice a week, miss, so that nobody would ever have cause to count them.', future: 'One would like, just once, miss, to be announced, instead of doing the announcing.' },
      after: { money: 'gives up racing, and keeps one very plausible pigeon as a pet.', past: 'has a letter from the other house. The spoon was behind the dresser all along.', future: 'goes to the Palace, stays one week, and comes home. The tea was weak, he says.' } },
  };

  const TREASURES = {
    gull:     { name: 'the Moonstone Gull', blurb: 'a seabird carved from a single moonstone', found: 'It’s warm in your hand, as if it had been sitting in the sun. Lady Gullwick says it always is.' },
    astrolabe:{ name: 'the Admiral’s Astrolabe', big: true, blurb: 'a brass star-finder that has crossed every ocean', found: 'Its brass arm swings round and points straight at Lady Gullwick. She says it’s only a loose screw.' },
    bird:     { name: 'the Clockwork Nightingale', blurb: 'a silver bird that sings one song, once a year', found: 'When Lady Gullwick lifts it out, it spreads its silver wings and sings its one song. Nobody moves until it’s over.' },
    lantern:  { name: 'Saint Elmo’s Lantern', big: true, blurb: 'a ship’s lamp said to burn blue before a wreck', found: 'It’s burning when you lift it out, very small and very blue. Nobody lit it. Nobody mentions it.' },
    tiara:    { name: 'the Drowned Tiara', blurb: 'pearls, sapphires and a very bad reputation', found: 'Lady Gullwick tries it on, just for a moment, and the lamps all flicker. She puts it back rather quickly.' },
    egg:      { name: 'the Winter Egg', blurb: 'enamel and frost-white diamonds, with a secret inside', found: 'A knock has sprung its secret catch. Inside is a tiny gold hen, and under the hen is a note: “Kindly close the door.”' },
  };

  /* What Lady Gullwick says when each case is closed. */
  const LADY = [
    '“Under my own roof,” says Lady Gullwick, and sits down rather suddenly. “I baked that one a birthday cake.”',
    '“That’s two,” says Lady Gullwick. “I’ve begun to wonder what I’ve done to deserve it, Miss Arkwright. One doesn’t like to ask.”',
    '“I keep thinking about those feathers,” says Lady Gullwick. “Somebody wishes me good night every evening, as if nothing had happened.”',
    '“So it’s one of the four,” says Lady Gullwick. “I know them all by their footsteps, and I still couldn’t tell you which.”',
  ];

  const GADGETS = {
    glass:   { name: 'Magnifying glass', text: 'Every room shows how many clues are left to find in it.' },
    cocoa:   { name: 'Flask of cocoa', text: 'Start each night with 30 extra minutes.' },
    shoes:   { name: 'Quiet shoes', text: 'Moving between rooms takes 2 minutes instead of 5.' },
    picks:   { name: 'Set of lock picks', text: 'Once a night, open any puzzle lock without solving it.' },
    biscuit: { name: 'Biscuit the terrier', text: 'Once a night, Biscuit leads you to a room with a clue you’ve missed.' },
    candle:  { name: 'Spare candle', text: 'One more wrong accusation before the run ends.', once: true },
    torch:   { name: 'Pocket torch', text: 'Searching a hiding place takes 8 minutes instead of 20.', unlock: 2 },
    charm:   { name: 'Winning smile', text: 'Asking a question takes 2 minutes instead of 4.', unlock: 4 },
    handbook:{ name: 'The Lie-Spotter’s Guide', text: 'Once a night, find out whether one guest’s alibi is true.', unlock: 7 },
  };

  const TWISTS = {
    blackout: { name: 'Lights out', text: 'The fuses have blown again. You’ll have to search by torchlight.' },
    planted:  { name: 'A planted clue', text: 'Something is off tonight. One of the four marks the thief left behind is a fake, meant to point at somebody else.' },
    ferry:    { name: 'An early ferry', text: 'The storm is clearing. The guests leave half an hour sooner.' },
    locked:   { name: 'A locked room', text: 'Somebody locked one of the rooms after nine and hid the key. Find it.' },
    restless: { name: 'Restless guests', text: 'Nobody can sit still. The guests change rooms every half hour.' },
  };

  const COUNTS = {
    hall: { what: 'lit candles in the hall', min: 3, max: 8 }, kitchen: { what: 'pickle jars in the kitchen', min: 4, max: 9 },
    library: { what: 'gulls in the library painting', min: 3, max: 8 }, study: { what: 'ledgers stacked in the study', min: 3, max: 8 },
    attic: { what: 'hat boxes in the attic', min: 3, max: 7 }, conservatory: { what: 'orchids in the glasshouse', min: 3, max: 7 },
    boathouse: { what: 'lobster pots in the boathouse', min: 2, max: 6 },
  };

  const D = { TONE, TOPIC, WHYS, TIMER, SIGN, PLACE, WEDGE, FATE, GRUDGE, GRAND, ROOMS, STATES, SPOTS, POKES, STAND, TOOLS, MARKS, FITS, HIDES, LEVELS, TOUCH, METAL, METAL_LAST, SIZE, TRAITS, SUSPECTS, TREASURES, LADY, GADGETS, TWISTS, COUNTS };
  if (typeof module !== 'undefined') module.exports = D; else root.D = D;
})(this);
