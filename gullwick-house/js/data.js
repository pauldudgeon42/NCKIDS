/* Everything that can turn up in a case: people, rooms, tools, hiding places, treasures, gadgets.
   Text placeholders: {in} = "in the library", {doing} = what they say they were doing, {other}/{x} = another guest, {t} = the stolen treasure,
   {name} = a guest's name, {they}/{them}/{their} = that guest's pronouns.

   What happens every night, so the clues never contradict each other:
     supper   the thief borrows a tool; somebody called the Magpie winds a clockwork timer in the fuse box
     9.00     the timer cuts every light in the house
     9.01     the thief opens the case, crosses the hall and hides the treasure
     9.05     the lights come back; the thief gets rid of whatever they touched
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

  /* What the room itself says about nine o'clock, when the lights went out. */
  const STATES = {
    hall: { spot: 'phone',
      empty: 'You pick up the telephone and ask the operator. “I rang you at nine sharp, dear. I let it ring twelve times. No answer.” So nobody was in the hall to pick up.',
      occupied: 'You pick up the telephone and ask the operator. “I rang you at nine sharp, dear. Somebody answered on the first ring, and we were still chatting at ten past.” So somebody was standing right here.',
      unclear: 'You pick up the telephone and ask the operator. “Couldn’t tell you, dear. The line was down from nine till half past.” No help there.',
      passed: 'You pick up the telephone and ask the operator. “I rang you at nine, dear, and got no answer. A few minutes later I tried again. Somebody knocked the receiver off, breathed at me and hung up.” So somebody stopped here, but not for long.' },
    library: { spot: 'teatable',
      empty: 'The reading lamp is stone cold and full to the brim with oil. The library was dark and empty at nine.',
      occupied: 'The reading candle is marked by the hour. It burned from half past eight to half past nine, and the cushion is dented. Somebody sat here right through.',
      unclear: 'A cold cup of tea. It could have been poured at any time tonight.',
      passed: 'The reading candle is marked by the minute. It was lit a few minutes after nine, and pinched out again almost at once. Somebody came in, did something quickly and left.' },
    kitchen: { spot: 'table',
      empty: 'The kitchen slate reads “Floor mopped ten to nine. KEEP OFF till quarter past.” The dried suds don’t have a single footprint in them.',
      occupied: 'The kitchen slate reads “9.00, one cocoa.” The mug beside it is still faintly warm. Somebody was here.',
      unclear: 'The kitchen slate has been wiped clean. It tells you nothing about nine o’clock.',
      passed: 'The kitchen slate reads “Floor mopped ten to nine. KEEP OFF till quarter past.” One line of footprints goes in through the suds, and the same line comes straight out.' },
    conservatory: { spot: 'bench',
      empty: 'The sprinklers run from quarter to nine until quarter past. The whole bench is soaked, end to end. Nobody was sitting out here at nine.',
      occupied: 'The sprinklers run from quarter to nine until quarter past. The bench is soaked except for one dry patch, exactly the shape of a person.',
      unclear: 'The sprinkler clock has stopped, so the puddles can’t tell you who sat here, or when.',
      passed: 'The sprinklers run from quarter to nine until quarter past. The bench is soaked from end to end, but a trail of smeared puddles goes in from the door and out again. Nobody sat down. Somebody hurried through.' },
    study: { spot: 'dictaphone',
      empty: 'The dictating machine was left running. At nine you hear the clock strike in an empty room, and then a long, long nothing.',
      occupied: 'The dictating machine was left running. As the clock strikes nine, somebody in the room sneezes and says “Bother.”',
      unclear: 'The dictating machine ran out of wax before nine. Whatever happened here, it missed it.',
      passed: 'The dictating machine was left running. Nine strikes in an empty room. Some minutes later the door opens, something bumps, somebody breathes out, and the door shuts again.' },
    attic: { spot: 'cot',
      empty: 'The dust on the cot is as smooth as snow. No one has sat up here for weeks.',
      occupied: 'There’s a clean patch in the dust on the cot, and a candle with nine o’clock’s notch just burned through. Somebody was up here.',
      unclear: 'The cat has rolled all over the cot. If there was anything to read in the dust, it’s gone.',
      passed: 'The dust on the cot is smooth. But there’s a fresh track in the dust on the floor. Somebody came up the ladder, turned round and went straight back down.' },
    boathouse: { spot: 'crate',
      empty: 'The tide gauge on the post. At nine the water was a foot over the boards. Nobody was standing down here.',
      occupied: 'The lantern on the crate has a clockwork meter. It was lit at half past eight and put out at half past nine. Somebody was here with it.',
      unclear: 'The lantern’s meter has rusted solid. No help at all.',
      passed: 'The lantern on the crate has a clockwork meter. It ran for just two minutes, a little after nine. Somebody came and went in a hurry.' },
  };

  /* Hotspots: [x, y, w, h] on a 1600 × 900 scene. */
  const SPOTS = {
    hall: {
      phone:    { kind: 'state', label: 'Telephone table', box: [150, 440, 160, 220] },
      clock:    { kind: 'hide', label: 'Grandfather clock', box: [335, 150, 150, 510] },
      umbrella: { kind: 'slot', label: 'Umbrella stand', box: [915, 480, 90, 180], near: 'in the umbrella stand', dud: 'Three umbrellas and a croquet mallet. All bone dry, all innocent.' },
      coats:    { kind: 'tool', tool: 'hatpin', label: 'Coat stand', box: [1010, 280, 110, 370] },
      rug:      { kind: 'level', label: 'Hall rug', box: [430, 700, 230, 140] },
      count:    { kind: 'count', label: 'Chandelier', box: [610, 30, 300, 175], text: 'An iron chandelier. Only some of the candles are lit.' },
    },
    gallery: {
      case:     { kind: 'mark', label: 'Display case', box: [655, 330, 250, 330] },
      horn:     { kind: 'hide', label: 'Gramophone', box: [160, 300, 210, 360] },
      curtain:  { kind: 'slot', label: 'Curtains', box: [415, 110, 190, 540], near: 'behind the curtain', dud: 'You sweep the curtain aside. A moth looks back at you, offended.' },
      painting: { kind: 'slot', label: 'Portrait', box: [1000, 120, 160, 220], near: 'tucked behind the portrait', dud: 'The first Lady Gullwick. The eyes really do follow you, but that’s just good painting.' },
      piano:    { kind: 'puzzle', puzzle: 'piano', label: 'Piano', box: [1090, 400, 400, 280], dud: 'The piano is in perfect tune and hiding nothing at all.' },
    },
    kitchen: {
      table:    { kind: 'state', label: 'Kitchen slate', box: [560, 620, 190, 150] },
      kettle:   { kind: 'hide', label: 'Big copper kettle', box: [545, 335, 150, 130] },
      sink:     { kind: 'slot', label: 'Sink', box: [1010, 400, 200, 190], near: 'under the sink', dud: 'Dishwater, a wooden spoon and one very surprised spider.' },
      mat:      { kind: 'slot', label: 'Coal scuttle', box: [330, 545, 120, 130], near: 'in the coal scuttle', dud: 'Coal. You now have coal on your cuffs too.' },
      icebox:   { kind: 'tool', tool: 'icepick', label: 'Ice box', box: [1260, 310, 190, 350] },
      count:    { kind: 'count', label: 'Pickle jars', box: [125, 200, 265, 110], text: 'Jars of pickled eggs, labelled by year. Best not to open one.' },
    },
    library: {
      teatable: { kind: 'state', label: 'Reading table', box: [985, 470, 130, 190] },
      atlas:    { kind: 'hide', label: 'Giant atlas', box: [380, 420, 180, 240] },
      ladder:   { kind: 'slot', label: 'Library ladder', box: [205, 130, 120, 520], near: 'on the library ladder', dud: 'You climb up and find “Moths of the North, Volume 9”. No one has ever borrowed it.' },
      hearth:   { kind: 'tool', tool: 'poker', label: 'Fireside irons', box: [875, 430, 80, 215] },
      basket:   { kind: 'puzzle', puzzle: 'letter', label: 'Waste basket', box: [1330, 560, 120, 130], dud: 'Orange peel and an unfinished crossword. Seven across is “alibi”.' },
      count:    { kind: 'count', label: 'Storm painting', box: [625, 100, 280, 170], text: '“The Wreck of the Patience”, in oils. Gulls wheel over the waves.' },
    },
    study: {
      dictaphone: { kind: 'state', label: 'Dictating machine', box: [1130, 465, 150, 190] },
      globe:    { kind: 'hide', label: 'Standing globe', box: [170, 380, 190, 290] },
      typewriter: { kind: 'slot', label: 'Typewriter', box: [610, 400, 150, 120], near: 'under the typewriter', dud: 'Someone has typed “the quick brown fox” eleven times. The fox is not a suspect.' },
      cabinet:  { kind: 'slot', label: 'Filing cabinet', box: [1310, 330, 140, 330], near: 'at the back of the filing cabinet', dud: 'Filed under S for “Sandwich, emergency”. You leave it where it is.' },
      keys:     { kind: 'tool', tool: 'key', label: 'Key board', box: [1090, 170, 170, 170] },
      desk:     { kind: 'puzzle', puzzle: 'code', label: 'Locked drawer', box: [800, 530, 190, 130], dud: 'The drawer slides open. Paper clips and a very old toffee.' },
      count:    { kind: 'count', label: 'Stacked ledgers', box: [470, 370, 130, 150], text: 'A tower of household ledgers, waiting to be balanced in both senses.' },
    },
    attic: {
      cot:      { kind: 'state', label: 'Old cot', box: [1080, 520, 260, 160] },
      bath:     { kind: 'hide', label: 'Tin bath under the leak', box: [570, 590, 260, 130] },
      mirror:   { kind: 'slot', label: 'Tall mirror', box: [395, 290, 130, 360], near: 'behind the tall mirror', dud: 'Just you, holding a torch and looking suspicious.' },
      dummy:    { kind: 'slot', label: 'Dressmaker’s dummy', box: [930, 300, 110, 360], near: 'pinned to the dressmaker’s dummy', dud: 'It’s wearing a half-finished waistcoat and an air of mystery. Only the waistcoat is real.' },
      easel:    { kind: 'tool', tool: 'palette', label: 'Easel', box: [235, 320, 150, 340] },
      trunk:    { kind: 'puzzle', puzzle: 'cipher', label: 'Travelling trunk', box: [1130, 690, 280, 150], dud: 'The trunk is full of theatre costumes. You resist the pirate hat.' },
      count:    { kind: 'count', label: 'Hat boxes', box: [1350, 380, 190, 280], text: 'Striped hat boxes, stacked any old how.' },
    },
    conservatory: {
      bench:    { kind: 'state', label: 'Garden bench', box: [1130, 480, 290, 180] },
      fountain: { kind: 'hide', label: 'Lily fountain', box: [610, 400, 360, 270] },
      potting:  { kind: 'slot', label: 'Potting bench', box: [170, 480, 270, 180], near: 'among the flowerpots', dud: 'Compost, twine and a snail named Gerald, according to the label.' },
      door:     { kind: 'slot', label: 'Watering can', box: [1010, 580, 110, 110], near: 'inside the watering can', dud: 'Half a can of rainwater and a leaf.' },
      count:    { kind: 'count', label: 'Orchids', box: [190, 330, 240, 145], text: 'Prize orchids. The card says “Do not sing to them”.' },
    },
    boathouse: {
      crate:    { kind: 'state', label: 'Lantern and tide post', box: [1010, 500, 130, 170] },
      engine:   { kind: 'hide', label: 'Motorboat engine box', box: [690, 520, 200, 110] },
      bench:    { kind: 'slot', label: 'Workbench', box: [1190, 440, 270, 210], near: 'on the workbench', dud: 'Varnish, sandpaper and a half-carved duck.' },
      rope:     { kind: 'slot', label: 'Coiled rope', box: [255, 640, 170, 110], near: 'under the coiled rope', dud: 'You lift the rope. A crab salutes and leaves.' },
      tackle:   { kind: 'tool', tool: 'magnet', label: 'Fishing tackle', box: [145, 210, 190, 260] },
      fuse:     { kind: 'puzzle', puzzle: 'wires', label: 'Fuse box', box: [1230, 200, 150, 170], dud: 'The fuse box is humming along nicely. Nothing hidden inside.' },
      count:    { kind: 'count', label: 'Lobster pots', box: [1320, 660, 260, 210], text: 'Lobster pots. Nobody home.' },
    },
  };

  /* Where the guest in each room stands: x (feet centre), y (feet), height in px. */
  const STAND = {
    hall: [775, 850, 500], gallery: [545, 850, 520], kitchen: [885, 850, 510], library: [1230, 850, 510],
    study: [395, 850, 520], attic: [878, 860, 480], conservatory: [510, 850, 510], boathouse: [545, 850, 500],
  };

  const TOOLS = {
    poker:   { name: 'Fire poker',    a: 'the fire poker',    mark: 'prised', noise: 'loud',  size: 'big',   there: 'The poker is in its stand under a coat of cold ash. It hasn’t moved in days.', gone: 'The tongs and the brush are here. The poker isn’t.' },
    palette: { name: 'Palette knife', a: 'the palette knife', mark: 'prised', noise: 'quiet', size: 'small', there: 'The palette knife is glued to the easel by a blob of dried paint. Nobody used it tonight.', gone: 'Brushes, paints, a turpentine jar. The palette knife is missing from its groove.' },
    icepick: { name: 'Ice pick',      a: 'the ice pick',      mark: 'picked', noise: 'loud',  size: 'big',   there: 'The ice pick is frozen fast into the ice block. It’s been there all evening.', gone: 'There’s a neat hole in the ice where the ice pick ought to be.' },
    hatpin:  { name: 'Hatpin',        a: 'the hatpin',        mark: 'picked', noise: 'quiet', size: 'small', there: 'Lady Gullwick’s hatpin is still stuck through her best hat, with a cobweb on it.', gone: 'Lady Gullwick’s best hat, with two small holes and no hatpin.' },
    key:     { name: 'Skeleton key',  a: 'the skeleton key',  mark: 'clean',  noise: 'loud',  size: 'small', there: 'The old skeleton key is on its hook, tied down with the housekeeper’s ribbon. The knot hasn’t been touched.', gone: 'A row of keys and one bare hook, labelled “Skeleton, do not lend”.' },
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
    engine:   { room: 'boathouse',    name: 'Boat engine box',   a: 'the motorboat’s engine box', level: 'out', touch: 'oily',  metal: true,  look: 'A steel box with a heavy lid. It would take a while to unbolt.' },
  };
  const LEVELS = {
    ground: { title: 'Tracks that stay put', text: 'Scuffs on the hall rug, made in a hurry. They never go near the stairs or the front door. The thief stayed on the ground floor.', short: 'It’s hidden on the ground floor' },
    up:     { title: 'Tracks to the stairs', text: 'Scuffs on the hall rug, made in a hurry. They run straight to the stairs and only the toes touched. The thief went up.', short: 'It’s hidden upstairs' },
    out:    { title: 'Tracks to the door', text: 'Scuffs on the hall rug, made in a hurry, and rain blown in over them. The thief went out of the front door.', short: 'It’s hidden outside the main house' },
  };
  const TOUCH = {
    dusty: { title: 'A dusty glove', text: 'One of the white gloves from the display case. The fingertips are furred with old, dry dust.', short: 'The hiding place is dry and dusty' },
    oily:  { title: 'An oily glove', text: 'One of the white gloves from the display case. The fingertips are black with machine oil.', short: 'The hiding place is oily' },
    damp:  { title: 'A damp glove', text: 'One of the white gloves from the display case. It’s soaked to the wrist.', short: 'The hiding place is wet' },
  };
  const METAL = {
    true:  { title: 'Orders: where to hide it', text: '“Hide it where I told you. There is metal all round, so mind it doesn’t clang. I will collect it when the ferry has gone.” There’s no name, only a drawing of a magpie’s feather.', short: 'The hiding place is made of metal', lines: ['TUCK IT INSIDE', 'METAL WILL CLANG'] },
    false: { title: 'Orders: where to hide it', text: '“Hide it where I told you. There is no metal there, so it won’t make a sound. I will collect it when the ferry has gone.” There’s no name, only a drawing of a magpie’s feather.', short: 'The hiding place isn’t metal', lines: ['TUCK IT INSIDE', 'NO METAL SO NO NOISE'] },
  };
  /* On the last night nobody is giving orders. The Magpie is making notes. */
  const METAL_LAST = {
    true:  { title: 'The Magpie’s own notes', text: '“Tonight I must do it myself. Hide it somewhere with metal all round, and mind it doesn’t clang.” In the corner there’s a drawing of a magpie’s feather.', short: 'The hiding place is made of metal' },
    false: { title: 'The Magpie’s own notes', text: '“Tonight I must do it myself. Hide it somewhere with no metal, so it won’t make a sound.” In the corner there’s a drawing of a magpie’s feather.', short: 'The hiding place isn’t metal' },
  };
  const SIZE = {
    small: { title: 'Orders: what to use', text: '“Borrow the tool during supper. It will go in your pocket, and nobody will miss it till morning.” There’s no name, only a drawing of a magpie’s feather.', short: 'The tool fits in a pocket', lines: ['BORROW THE TOOL', 'IT FITS IN A POCKET'] },
    big:   { title: 'Orders: what to use', text: '“Borrow the tool during supper. It’s too long for a pocket, so hide it under your coat.” There’s no name, only a drawing of a magpie’s feather.', short: 'The tool is too long for a pocket', lines: ['BORROW THE TOOL', 'TOO LONG FOR A POCKET'] },
  };

  /* Why the thief did it. The Magpie either threatened them or promised them something, and it was about money, the past or the future. */
  const TONE = {
    threat:  { title: 'Orders: a threat', text: '“Do as I say, or you will be very sorry. You know I can do it.” There’s no name, only a drawing of a magpie’s feather.', short: 'The thief was threatened', lines: ['DO AS I SAY', 'OR YOU WILL BE SORRY'] },
    promise: { title: 'Orders: a promise', text: '“Do this one thing for me, and you’ll have what you want most. I keep my promises.” There’s no name, only a drawing of a magpie’s feather.', short: 'The thief was promised something', lines: ['DO THIS ONE THING', 'AND I WILL HELP YOU'] },
  };
  const TOPIC = {
    money:  { title: 'A final demand', text: 'A bill, dropped {near} and stamped FINAL DEMAND in red. Somebody has cut the name out with nail scissors and pinned a magpie’s feather in the hole. The thief’s weak spot was money.', short: 'The thief’s weak spot was money', list: 'The thief’s weak spot was money', on: 'money' },
    past:   { title: 'A spoiled photograph', text: 'An old photograph, dropped {near}. One face has been cut out, and “I KNOW WHAT HAPPENED” is written on the back in capitals. A magpie’s feather is pinned to the corner. The thief’s weak spot was something in the past.', short: 'The thief’s weak spot was the past', list: 'The thief’s weak spot was something in the past', on: 'the past' },
    future: { title: 'A ringed date', text: 'A page from this year’s calendar, dropped {near}. One day this week has a ring round it, and “YOUR BIG CHANCE” beside it. A magpie’s feather is pinned through the middle. The thief’s weak spot was something they were hoping for.', short: 'The thief’s weak spot was a big hope', list: 'The thief’s weak spot was something they were hoping for', on: 'a big hope' },
  };
  const WHYS = {
    debt:      { name: 'Debts called in', tone: 'threat',  topic: 'money',  a: 'because the Magpie threatened to call in their debts', did: 'The Magpie threatened to have every penny called in at once.' },
    blackmail: { name: 'An old secret',   tone: 'threat',  topic: 'past',   a: 'because the Magpie threatened to tell an old secret', did: 'The Magpie threatened to tell the newspapers.' },
    sabotage:  { name: 'A chance at risk', tone: 'threat', topic: 'future', a: 'because the Magpie threatened to spoil their big chance', did: 'The Magpie threatened to see that it never happened.' },
    bribe:     { name: 'Debts paid off',  tone: 'promise', topic: 'money',  a: 'because the Magpie promised to pay off their debts', did: 'The Magpie promised to pay the lot.' },
    justice:   { name: 'A name cleared',  tone: 'promise', topic: 'past',   a: 'because the Magpie promised to clear their name', did: 'The Magpie promised to prove the truth of it at last.' },
    dream:     { name: 'A dream come true', tone: 'promise', topic: 'future', a: 'because the Magpie promised them their big chance', did: 'The Magpie promised to make sure of it.' },
  };
  /* The clockwork timer in the fuse box gives away one thing about the Magpie each night. */
  const TIMER = {
    text: 'Behind the fuses there’s a clockwork timer, set to cut the lights at nine. A magpie’s feather is stuck to the lid. It only runs for three hours, so whoever wound it was in the house this evening.',
    hair:   { text: v => `One ${v} hair is caught in the cogs.`, short: v => `The Magpie has ${v} hair` },
    height: { text: v => v === 'tall' ? 'It was balanced on top of a beam eight feet up, and there’s no ladder down here. The Magpie is tall.' : 'There’s an upturned bucket underneath, with two scuff marks on it. The Magpie is short, and needed a step up.', short: v => `The Magpie is ${v}` },
    hand:   { text: v => `The brass is scratched where the key was turned. Those are the marks a ${v}-handed person leaves.`, short: v => `The Magpie is ${v}-handed` },
    scent:  { text: v => `It’s wrapped in a rag that smells strongly of ${v}.`, short: v => `The Magpie smells of ${v}` },
  };
  /* What the Magpie wanted all along. Two finds on the last night settle it. */
  const FATE = {
    sold: { title: 'The Magpie’s nest', text: 'Behind the fuses there’s a hollow in the wall, lined with black and white feathers: the Magpie’s nest. Inside are five packing labels, one for each treasure, addressed to a dealer in Vienna. Every label has a price on it.', short: 'The Magpie meant to sell the treasures', said: 'They’re all going to a dealer in Vienna. Every one has a price.' },
    kept: { title: 'The Magpie’s nest', text: 'Behind the fuses there’s a hollow in the wall, lined with black and white feathers: the Magpie’s nest. Inside is a sketchbook with a careful drawing of each treasure. Under every one is written “NOT FOR SALE”.', short: 'The Magpie never meant to sell the treasures', said: 'None of them will ever be sold. Not one. Not to anybody.' },
  };
  const GRUDGE = {
    angry: { title: 'A letter never sent', text: '“Dear Lady Gullwick, you have never once asked what your good luck cost other people. Soon you will find out.” It was never posted.', short: 'The Magpie is angry with Lady Gullwick', lines: ['SHE NEVER ASKED', 'SOON SHE WILL KNOW'] },
    fond:  { title: 'A letter never sent', text: '“Dear Lady Gullwick, please forgive me. You have always been kind, and none of this is your fault.” It was never posted.', short: 'The Magpie is fond of Lady Gullwick', lines: ['PLEASE FORGIVE ME', 'YOU WERE ALWAYS KIND'] },
  };
  const GRAND = {
    profit:  { name: 'For the money', fate: 'sold', grudge: 'fond', a: 'for the money, and nothing personal',
      story: 'It was never personal. A dealer in Vienna was paying by the piece, and {name} was tired of being the poorest person at a rich table. {They} picked out guests with something to lose, and let them take the risks.',
      law: 'The constable takes {name} across on the last ferry. The dealer in Vienna waits at the station for a parcel, and gets six policemen instead. On Saturday Lady Gullwick sells her treasures after all, and buys the village a new lifeboat.',
      mercy: 'You speak up for {name}, who tells the police everything about the dealer in Vienna. Four more stolen collections turn up in his cellar. {Name} goes home on the last ferry, a good deal poorer and a good deal lighter.' },
    ruin:    { name: 'To ruin Lady Gullwick', fate: 'sold', grudge: 'angry', a: 'to ruin Lady Gullwick',
      story: 'The money hardly mattered. Years ago Lady Gullwick laughed at {name} in front of the whole county, and forgot about it by teatime. {Name} did not. {They} meant to sell every treasure she had, and send her the receipts.',
      law: '{Name} goes quietly, and takes the quarrel along. Lady Gullwick reads your whole report, shuts herself in the study, and comes out an hour later looking older. She never does remember what she said.',
      mercy: 'You put the two of them in the study and shut the door. There’s shouting. Then there’s nothing. Then there’s the sound of two people laughing until they cry. Lady Gullwick says she’s sorry, and means it.' },
    rescue:  { name: 'To stop the sale', fate: 'kept', grudge: 'fond', a: 'to stop the treasures being sold',
      story: 'On Saturday the collection was to be split up and sold to five different countries. {Name} couldn’t bear it. {They} meant to hide every piece until the sale was called off, and then put them all back where they belonged.',
      law: 'The constable takes {name} away. On Saturday the treasures are sold, one by one, to five different countries. Nobody from the village goes to watch.',
      mercy: 'You tell Lady Gullwick why {they} did it. She’s quiet for a long time. Then she cancels the sale and turns the music room into a museum. {Name} looks after the key.' },
    reclaim: { name: 'To take back what was stolen', fate: 'kept', grudge: 'angry', a: 'to take back what was stolen long ago',
      story: 'The treasures were never the Gullwicks’ to begin with. A hundred years ago the first Lord Gullwick took them from a shipwreck that belonged to {name}’s family, and wrote in the house books that they’d been “found”. {Name} had asked for them back politely, for years.',
      law: '{Name} is taken away, and the treasures stay where they are. But you keep the page from the house books, folded up in your notebook. Being solved isn’t the same as being settled.',
      mercy: 'You lay the old house book in front of Lady Gullwick, open at the right page. She reads it twice. By Sunday the treasures have gone home with {name}, and the glass cases stand empty on purpose.' },
  };

  /* Marks the thief left on things taken from the music room. {near} = where it was dropped. */
  const TRAITS = {
    hair: { label: 'Hair', values: ['dark', 'red', 'silver'], say: { dark: 'dark hair', red: 'red hair', silver: 'silver hair' },
      title: { dark: 'A dark hair', red: 'A red hair', silver: 'A silver hair' },
      text: v => `The velvet cushion from the display case, dumped {near}. One ${v} hair is caught in the pile.`, list: v => `The thief has ${v} hair` },
    height: { label: 'Height', values: ['tall', 'short'], say: { tall: 'tall', short: 'short' },
      title: { tall: 'A high reach', short: 'Something to stand on' },
      text: v => v === 'tall' ? 'The clapper from the music room’s burglar bell, found {near}. The bell hangs nine feet up, and nobody had moved a chair. The thief is tall.' : 'The clapper from the music room’s burglar bell, found {near}. It’s wrapped in a cushion cover with two shoe marks on it, so somebody had to stand on a cushioned stool to reach. The thief is short.', list: v => `The thief is ${v}` },
    hand: { label: 'Hand', values: ['left', 'right'], say: { left: 'left-handed', right: 'right-handed' },
      title: { left: 'A left-handed knot', right: 'A right-handed knot' },
      text: v => `The cord from the display case, found {near}. It’s been tied off in a hurry, and the knot is wound the way a ${v}-handed person winds it.`, list: v => `The thief is ${v}-handed` },
    shoes: { label: 'Shoes', values: ['hobnail', 'smooth', 'rubber'], say: { hobnail: 'hobnail boots', smooth: 'smooth-soled shoes', rubber: 'rubber-soled shoes' },
      title: { hobnail: 'A hobnail print', smooth: 'A smooth print', rubber: 'A crisscross print' },
      text: v => `The nameplate from the display case, found {near}. Somebody trod on it: ${{ hobnail: 'rows of little dents from a hobnailed boot', smooth: 'one long, smooth smear with no tread at all', rubber: 'the crisp crisscross of a rubber sole' }[v]}.`, list: v => `The thief wore ${{ hobnail: 'hobnail boots', smooth: 'smooth-soled shoes', rubber: 'rubber soles' }[v]}` },
    scent: { label: 'Scent', values: ['pipe smoke', 'lavender', 'peppermint'], say: { 'pipe smoke': 'smells of pipe smoke', lavender: 'smells of lavender', peppermint: 'smells of peppermint' },
      title: { 'pipe smoke': 'A smoky cloth', lavender: 'A lavender cloth', peppermint: 'A minty cloth' },
      text: v => `The dust cloth from the display case, stuffed {near}. It smells strongly of ${v}.`, list: v => `The thief smells of ${v}` },
  };

  const SUSPECTS = {
    brine: { name: 'Captain Brine', short: 'the Captain', role: 'Retired lighthouse keeper', they: 'he', hair: 'silver', height: 'tall', color: '#2f4a6d',
      hello: 'Evening, Miss Arkwright. The sea’s in a temper tonight, and so am I.',
      alone: 'At nine? I was {in}, {doing}. On my own, and that’s how I like it.',
      pair: 'At nine I was {in} with {other}. Neither of us budged, lights or no lights.',
      loud: 'I heard a great clunk from the music room, right in the dark. Like an anchor going down.',
      quiet: 'Not a sound from the music room. I can hear a bell buoy at two miles, so I’d have heard. Quiet work, that was.',
      up: 'Footsteps on the stairs, just after nine. Going up, two at a time.', ground: 'Somebody hurrying about on the ground floor. Never touched the stairs, never opened a door to the weather.', out: 'I felt the draught when the front door went. Somebody ran out into that storm.',
      gossip: 'I’ll not point a finger. But {x} asked me twice what {t} might be worth.',
      doing: { hall: 'watching the barometer drop', kitchen: 'warming my bones by the range', library: 'reading the old tide tables', study: 'looking over the sea charts', attic: 'looking out for ships’ lights', conservatory: 'listening to the rain on the glass', boathouse: 'checking the moorings' },
      worry: { money: 'Money, if you must know. I owe more on my lighthouse than I’ll ever earn.', past: 'Old ghosts. The Patience went down on the rocks thirty years ago, and folk still ask whether my lamp was lit.', future: 'The lifeboat needs a new coxswain. I’ve put my name in, at my age. They decide this week.' },
      thing: { money: 'the money he owes on his lighthouse', past: 'whether his lamp was lit the night the Patience sank', future: 'his place on the lifeboat crew' },
      secret: 'All right. I was {true}, learning to knit. There’s a grandchild on the way. Not a word to the others.', item: 'half a tiny blue bootee, still on the needles, tagged “A. Brine”',
      caught: 'Then I was mistaken. A man can lose his bearings in the dark. Write down what you like.', confess: 'Fair enough, lass. You’ve a brighter lamp than mine ever was.', mask: 'Aye. I kept a light for forty years, lass. You learn a lot about people, watching them in the dark.' },
    odette: { name: 'Odette Fairweather', short: 'Miss Fairweather', role: 'Opera singer', they: 'she', hair: 'red', height: 'short', color: '#1f6b57',
      hello: 'Darling! At last, somebody with sense. I am simply in pieces about all this.',
      alone: 'At nine I was {in}, darling, {doing}. Quite alone. One must suffer for one’s art.',
      pair: 'I was {in} with {other}, darling, the whole time. I talked. They listened. It was perfect.',
      loud: 'There was a noise from the music room, a dreadful bang! I nearly swooned, and I never swoon for free.',
      quiet: 'The music room? Silent as a bad review. If someone was in there, they made no noise at all.',
      up: 'I heard someone dash up the stairs in the dark. No grace whatsoever.', ground: 'Someone was scuttling about on the ground floor. They didn’t take the stairs, and they didn’t go out.', out: 'The front door banged and the cold came in. Someone went outside, in evening dress, I shouldn’t wonder.',
      gossip: 'I adore {x}, naturally. But I did see them admiring {t} rather hungrily at supper.',
      doing: { hall: 'waiting for my agent to telephone', kitchen: 'gargling with salt water', library: 'learning my lines', study: 'writing to my admirers', attic: 'trying on the old theatre costumes', conservatory: 'doing my breathing exercises', boathouse: 'practising my high notes where nobody would complain' },
      worry: { money: 'My dressmaker, my landlord, my florist. Darling, I owe simply everybody.', past: 'An old rumour. They say somebody else sang my most famous song, from behind the curtain. One never quite lives it down.', future: 'The Royal Opera, darling. They choose their leading lady this very week.' },
      thing: { money: 'her mountain of unpaid bills', past: 'who really sang her most famous song', future: 'her chance to star at the Royal Opera' },
      secret: 'Oh, very well. I was {true}, eating an entire trifle with my hands. If the papers hear of it, I’m finished.', item: 'an empty trifle bowl and one long green glove, very sticky',
      caught: 'How dare you. I was… overcome. An artist can’t be expected to remember rooms.', confess: 'Bravo, darling. A magnificent performance. I do so hate being upstaged.', mask: 'My finest role, darling, and nobody was ever supposed to clap. However did you see through it?' },
    quill: { name: 'Professor Quill', short: 'the Professor', role: 'Collector of moths', they: 'he', hair: 'dark', height: 'tall', color: '#b0812b',
      hello: 'Ah! Miss Arkwright. Mind the moth. It’s on your shoulder. No, don’t move.',
      alone: 'Nine o’clock… I was {in}, {doing}. On my own, I think. Yes. I’m nearly sure.',
      pair: 'I was {in} with {other}. I explained the feeding habits of the hawk moth. They were speechless.',
      loud: 'There was a loud report from the music room. It made me blot my notes.',
      quiet: 'I noted total silence from the music room at nine. I was listening for moths, you see.',
      up: 'Footsteps on the stairs, just after nine. I recorded them as “large mammal, ascending”.', ground: 'Someone crossed the ground floor quickly. They didn’t climb and they didn’t leave the house.', out: 'The front door opened, and the draught upset all my moths. Somebody had gone out into the storm.',
      gossip: 'I shouldn’t speculate. But {x} had a great many questions about {t}, and wrote down the answers.',
      doing: { hall: 'examining a moth on the coat stand', kitchen: 'mixing sugar water for the moths', library: 'looking up a wing pattern', study: 'labelling specimens', attic: 'counting the moths in the rafters', conservatory: 'setting a moth trap among the orchids', boathouse: 'looking for a rare marsh moth' },
      worry: { money: 'The museum has stopped my funds. I’ve been buying the moth food on credit, and the credit has run out.', past: 'A moth was named after me. The Quill Hawk Moth. There are people who say I wasn’t the one who found it.', future: 'I’ve applied to lead the Amazon expedition. They tell us this week. I’ve packed already, which may have been hasty.' },
      thing: { money: 'the money he owes for his moth house', past: 'who really discovered the Quill Hawk Moth', future: 'his place on the Amazon expedition' },
      secret: 'Oh dear. I was {true}, crying over a novel. It was the one with the horse. Please don’t tell the faculty.', item: 'a soggy novel about a brave horse, with “R. Quill” inside the cover',
      caught: 'That is… inconsistent with my notes. My notes must be wrong. They never are, though, are they?', confess: 'Yes. Your method was sound and your conclusion is correct. I’d give it full marks.', mask: 'I have always studied things that fly by night. In the end I became one. Full marks, Miss Arkwright.' },
    pottle: { name: 'Mrs Pottle', short: 'Mrs Pottle', role: 'The cook', they: 'she', hair: 'silver', height: 'short', color: '#5b7fa3',
      hello: 'You’ve not eaten, have you? I can tell. Sit down before you fall down, Miss Tess.',
      alone: 'Nine o’clock I was {in}, {doing}. All by myself, and it was the first peace I’d had all day.',
      pair: 'I was {in} with {other}, love. We had a good old natter in the dark.',
      loud: 'I heard a right old clatter from the music room. I said to myself, that’s not one of my pans.',
      quiet: 'Quiet as a mouse in the music room. And I know what a mouse sounds like, I’ve chased enough.',
      up: 'Somebody went thumping up those stairs. I’d only just polished them, too.', ground: 'Someone was scurrying about on the ground floor. They never went up, and they never went out.', out: 'The front door blew open and somebody went out. Let all my warm air out with them.',
      gossip: 'I don’t tell tales. But {x} went three times round {t} before the soup was even served.',
      doing: { hall: 'mopping up after the umbrellas', kitchen: 'seeing to the bread dough', library: 'hunting for my recipe book', study: 'doing the grocer’s accounts', attic: 'fetching the spare blankets', conservatory: 'picking mint for the sauce', boathouse: 'seeing if we’d caught a lobster' },
      worry: { money: 'My sister’s bakery, love. I signed for the loan, and now the bank’s turned nasty.', past: 'My plum cake. It won the County Cup in 1911, and there are one or two who say it was never my recipe.', future: 'There’s a little tea shop by the sea. The lease comes up this week, and oh, I do want it.' },
      thing: { money: 'the loan on her sister’s bakery', past: 'whose recipe really won the County Cup', future: 'the lease on a little tea shop by the sea' },
      secret: 'You’ve caught me, love. I was {true}, learning a tap dance. I’m entering the pier show in the spring.', item: 'a dance chart, “Tap in Ten Lessons”, dusted with flour and signed “M. Pottle”',
      caught: 'I must have muddled it. It’s been a long day. Have a biscuit. Please have a biscuit.', confess: 'Oh, you clever thing. I’m ever so sorry. There’s a pie in the oven, mind it doesn’t burn.', mask: 'Nobody looks at the cook, love. Thirty years of carrying trays, and you hear every secret in the house.' },
    crane: { name: 'Dash Crane', short: 'Mr Crane', role: 'Racing pilot', they: 'he', hair: 'dark', height: 'short', color: '#8a4a2c',
      hello: 'Hullo, Tess! Rotten luck, a theft and a storm. Can’t even fly you out of it.',
      alone: 'Nine? I was {in}, {doing}. Flying solo, I’m afraid.',
      pair: 'I was {in} with {other}. Told them about the Dover crash. Both of the Dover crashes.',
      loud: 'There was a bang from the music room. Sounded like a landing I’d rather forget.',
      quiet: 'Dead quiet from the music room. Whoever did it glided in with the engine off.',
      up: 'Somebody took the stairs at full throttle. Going up.', ground: 'Someone was taxiing about on the ground floor. No climb, and no exit either.', out: 'Somebody took off through the front door. In that crosswind!',
      gossip: 'Not cricket to tell, but {x} joked about how easy it would be to pinch {t}. At least, I think it was a joke.',
      doing: { hall: 'waiting for the weather report', kitchen: 'making myself a sandwich', library: 'reading up on engines', study: 'going over my flight maps', attic: 'judging the wind from the skylight', conservatory: 'having a quiet think', boathouse: 'admiring the motorboat' },
      worry: { money: 'I owe rather a lot on the aeroplane. The bank has started sending people round. Large people.', past: 'The Dover race. I won it, the other chap crashed, and people keep asking whether I saw his flare.', future: 'The Atlantic, Tess! They’re picking a pilot for the crossing this week, and I’m down to the last two.' },
      thing: { money: 'the money he owes on his aeroplane', past: 'what he saw the day he won the Dover race', future: 'his chance to fly the Atlantic' },
      secret: 'Hang it all. I was {true}, being airsick. In a house. The storm made the floor sway. Don’t you dare laugh.', item: 'a paper bag, a tin of ginger biscuits and a note: “D. Crane, for emergencies”',
      caught: 'Navigation error. Happens to the best of us. Happens to me a great deal.', confess: 'Shot down in flames! Well flown, Tess. Honestly, well flown.', mask: 'I always did like a stunt. I didn’t think anyone was watching the sky. Well spotted, Tess.' },
    sable: { name: 'Madame Sable', short: 'Madame Sable', role: 'Antiques dealer', they: 'she', hair: 'dark', height: 'tall', color: '#6e3560',
      hello: 'The girl detective. How charming. You have a cobweb on your hat.',
      alone: 'I was {in}, {doing}. Alone. I prefer the company of furniture.',
      pair: 'I was {in} with {other}. I would not call it a conversation, but I was certainly there.',
      loud: 'A crude, heavy noise came from the music room. No respect for antiques.',
      quiet: 'There was no sound from the music room. A professional touch. I was almost impressed.',
      up: 'Someone ran up the stairs. The third step creaks. It is Georgian.', ground: 'Someone hurried across the ground floor. They used neither the staircase nor the front door.', out: 'The front door opened and shut. Someone preferred the storm to our company. I sympathised.',
      gossip: 'One hears things. {x} had {t} valued last week, in secret. By me, as it happens.',
      doing: { hall: 'working out the age of the staircase', kitchen: 'admiring the old copper pans', library: 'looking for first editions', study: 'examining the writing desk', attic: 'looking for anything worth buying', conservatory: 'avoiding the conversation', boathouse: 'examining an old figurehead' },
      worry: { money: 'I borrowed a great deal to buy my shop. The lender has become impatient. I do not enjoy it.', past: 'I once sold a vase to a king. Somebody has begun to ask how old it really was.', future: 'The National Museum needs a new Keeper of Treasures. They choose this week. I expect to be chosen.' },
      thing: { money: 'the money she borrowed to buy her shop', past: 'the true age of a vase she once sold to a king', future: 'her hopes of a post at the National Museum' },
      secret: 'If you must know, I was {true}, talking to a teddy bear. He is called Augustus. He is a good listener.', item: 'an elderly teddy bear in a velvet cape, labelled “Property of M. Sable”',
      caught: 'You are mistaken, or I am. Let us say it is you.', confess: 'How tiresome. You have an excellent eye, child. Should you ever want a job, do not call me.', mask: 'A magpie only takes what others are careless with. You were not careless. I congratulate you.' },
    rory: { name: 'Rory Fennick', short: 'Rory', role: 'The gardener', they: 'he', hair: 'red', height: 'short', color: '#5c7a3c',
      hello: 'Miss Tess! I haven’t touched a thing, I swear. Well, a few things. I’m the gardener.',
      alone: 'Me? I was {in}, {doing}. By myself, so I suppose that’s no good to you.',
      pair: 'I was {in} with {other}, miss. Ask them. We were playing I-spy, but it was dark.',
      loud: 'There was a whopping great clang from the music room. I dropped my turnip.',
      quiet: 'I never heard a thing from the music room, and I’ve got good ears. Whoever it was, they were ever so quiet.',
      up: 'Someone went up the stairs quick as a squirrel, right after nine.', ground: 'Someone was running about on the ground floor. They never went upstairs, and the front door stayed shut.', out: 'I heard the front door go. Somebody went out in all that rain.',
      gossip: 'I don’t want to get anyone in trouble. But {x} was asking me which night the dog sleeps soundest.',
      doing: { hall: 'wiping my boots, like I’m always told to', kitchen: 'scrubbing the carrots', library: 'looking up what’s eating the roses', study: 'filling in the seed order', attic: 'fetching the bulbs down from the dry shelf', conservatory: 'covering the orchids against the cold', boathouse: 'bailing out the rowing boat' },
      worry: { money: 'I’m behind with the rent on my cottage, miss. A long way behind.', past: 'They say the old head gardener left because of something I did. I was only twelve. I never told anyone what I saw.', future: 'There’s a place going at the Royal Gardens, miss. A proper apprenticeship. I hear this week.' },
      thing: { money: 'the rent he owes on his cottage', past: 'why the old head gardener really left', future: 'his apprenticeship at the Royal Gardens' },
      secret: 'Please don’t tell. I was {true}, writing a poem. It’s about a marrow. It’s quite long.', item: 'eleven verses titled “Ode to a Marrow”, by R. Fennick',
      caught: 'I… I got mixed up. All the rooms look the same in the dark. Don’t they?', confess: 'I’m sorry, Miss Tess. I’m glad it was you that found out. I’ve felt sick all night.', mask: 'Everybody talks in front of the gardener, miss. I just wrote it all down. I never meant it to go this far.' },
    thrupp: { name: 'Mr Thrupp', short: 'Mr Thrupp', role: 'The butler', they: 'he', hair: 'silver', height: 'tall', color: '#4b4458',
      hello: 'Good evening, miss. I regret to announce that there has been a crime.',
      alone: 'At nine o’clock I was {in}, miss, {doing}. Unaccompanied. One finds a moment where one can.',
      pair: 'I was {in} with {other}, miss, throughout the interruption to the lighting.',
      loud: 'I regret to say there was a loud noise from the music room, miss. Most irregular.',
      quiet: 'The music room was entirely silent, miss. I would have noticed. It is my profession to notice.',
      up: 'A person ascended the stairs shortly after nine, miss. At a run. One does not run on the stairs.', ground: 'Someone passed along the ground floor, miss. The stairs and the outer doors were not used.', out: 'The front door was opened from within, miss, and not by me. Someone went out.',
      gossip: 'It is not my place, miss. However, {x} did enquire what time I lock up {t}.',
      doing: { hall: 'winding the clocks', kitchen: 'counting the spoons', library: 'straightening the books', study: 'sorting the evening post', attic: 'airing the winter curtains', conservatory: 'closing the vents against the storm', boathouse: 'trimming the lamps for the ferry' },
      worry: { money: 'I have had losses, miss, at the pigeon races. I would rather not name the sum.', past: 'There was a silver spoon, miss, in another house, in 1894. It was never found. One was never quite cleared.', future: 'The Palace needs an under-butler, miss. My interview is this week. I have pressed the trousers twice.' },
      thing: { money: 'his losses at the pigeon races', past: 'the silver spoon that vanished in 1894', future: 'his interview at the Palace' },
      secret: 'I must confess, miss. I was {true}, sliding down a banister I had built myself. It is a private passion.', item: 'a small home-made banister and a tin of wax, monogrammed “T”',
      caught: 'I fear I misspoke, miss. In forty years I have never misspoken. How very unfortunate.', confess: 'Very good, miss. If I may say so, the butler is so seldom suspected these days.', mask: 'One hears everything, miss, and is asked about nothing. I had rather hoped that would continue.' },
  };

  const TREASURES = {
    gull:     { name: 'the Moonstone Gull', blurb: 'a seabird carved from a single moonstone' },
    astrolabe:{ name: 'the Admiral’s Astrolabe', big: true, blurb: 'a brass star-finder that has crossed every ocean' },
    bird:     { name: 'the Clockwork Nightingale', blurb: 'a silver bird that sings one song, once a year' },
    lantern:  { name: 'Saint Elmo’s Lantern', big: true, blurb: 'a ship’s lamp said to burn blue before a wreck' },
    tiara:    { name: 'the Drowned Tiara', blurb: 'pearls, sapphires and a very bad reputation' },
    egg:      { name: 'the Winter Egg', blurb: 'enamel and frost-white diamonds, with a secret inside' },
  };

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
    planted:  { name: 'A planted clue', text: 'The Magpie told tonight’s thief to be clever. One of the four marks they left behind is a fake, meant to point at somebody else.' },
    ferry:    { name: 'An early ferry', text: 'The storm is clearing. The guests leave half an hour sooner.' },
    locked:   { name: 'A locked room', text: 'One room is locked, and the key isn’t on its hook. Find it.' },
    restless: { name: 'Restless guests', text: 'Nobody can sit still. The guests change rooms every half hour.' },
  };

  const COUNTS = {
    hall: { what: 'lit candles in the hall', min: 3, max: 8 }, kitchen: { what: 'pickle jars in the kitchen', min: 4, max: 9 },
    library: { what: 'gulls in the library painting', min: 3, max: 8 }, study: { what: 'ledgers stacked in the study', min: 3, max: 8 },
    attic: { what: 'hat boxes in the attic', min: 3, max: 7 }, conservatory: { what: 'orchids in the glasshouse', min: 3, max: 7 },
    boathouse: { what: 'lobster pots in the boathouse', min: 2, max: 6 },
  };

  const D = { TONE, TOPIC, WHYS, TIMER, FATE, GRUDGE, GRAND, ROOMS, STATES, SPOTS, STAND, TOOLS, MARKS, FITS, HIDES, LEVELS, TOUCH, METAL, METAL_LAST, SIZE, TRAITS, SUSPECTS, TREASURES, GADGETS, TWISTS, COUNTS };
  if (typeof module !== 'undefined') module.exports = D; else root.D = D;
})(this);
