/* Everything that can turn up in a case: people, rooms, tools, hiding places, treasures, gadgets.
   Text placeholders: {in} = "in the library", {other}/{x} = another guest, {t} = the stolen treasure. */
(function (root) {
  const ROOMS = {
    hall:         { name: 'Grand Hall',   in: 'in the hall',         level: 'ground' },
    gallery:      { name: 'Music Room',   in: 'in the music room',   level: 'ground' },
    kitchen:      { name: 'Kitchen',      in: 'in the kitchen',      level: 'ground' },
    library:      { name: 'Library',      in: 'in the library',      level: 'up' },
    study:        { name: 'Study',        in: 'in the study',        level: 'up' },
    attic:        { name: 'Attic',        in: 'up in the attic',     level: 'up' },
    conservatory: { name: 'Glasshouse',   in: 'out in the glasshouse', level: 'out' },
    boathouse:    { name: 'Boathouse',    in: 'down in the boathouse', level: 'out' },
  };

  /* What the room itself says about nine o'clock, when the lights went out. */
  const STATES = {
    hall: { spot: 'phone',
      empty: 'The telephone pad. The exchange has a standing note: “Rang Gullwick at 9 sharp. Rang 12 times. NO ANSWER.” Nobody was in the hall to pick up.',
      occupied: 'The telephone pad. A message, scrawled in the dark and timed at 9 exactly: “Ferry at half past twelve, no later.” Somebody was standing here to take it.',
      unclear: 'The telephone pad. The top page is torn off. Whoever was or wasn’t here, the pad won’t say.' },
    library: { spot: 'teatable',
      empty: 'The reading lamp is stone cold and full to the brim with oil. The library was dark and empty at nine.',
      occupied: 'The reading candle is marked by the hour. It burned from half past eight to half past nine, and the cushion is dented. Somebody sat here right through.',
      unclear: 'A cold cup of tea. It could have been poured at any time tonight.' },
    kitchen: { spot: 'table',
      empty: 'The kitchen slate reads “Floor mopped ten to nine. KEEP OFF till quarter past.” The dried suds don’t have a single footprint in them.',
      occupied: 'The kitchen slate reads “9.00, one cocoa.” The mug beside it is still faintly warm. Somebody was here.',
      unclear: 'The kitchen slate has been wiped clean. It tells you nothing about nine o’clock.' },
    conservatory: { spot: 'bench',
      empty: 'The sprinklers run from quarter to nine until quarter past. The whole bench is soaked, end to end. Nobody was sitting out here at nine.',
      occupied: 'The sprinklers run from quarter to nine until quarter past. The bench is soaked except for one dry patch, exactly the shape of a person.',
      unclear: 'The sprinkler clock has stopped, so the puddles can’t tell you who sat here, or when.' },
    study: { spot: 'dictaphone',
      empty: 'The dictating machine was left running. At nine you hear the clock strike in an empty room, and then a long, long nothing.',
      occupied: 'The dictating machine was left running. As the clock strikes nine, somebody in the room sneezes and says “Bother.”',
      unclear: 'The dictating machine ran out of wax before nine. Whatever happened here, it missed it.' },
    attic: { spot: 'cot',
      empty: 'The dust on the cot is as smooth as snow. No one has sat up here for weeks.',
      occupied: 'There’s a clean patch in the dust on the cot, and a candle with nine o’clock’s notch just burned through. Somebody was up here.',
      unclear: 'The cat has rolled all over the cot. If there was anything to read in the dust, it’s gone.' },
    boathouse: { spot: 'crate',
      empty: 'The tide gauge on the post. At nine the water was a foot over the boards. Nobody was standing down here.',
      occupied: 'The lantern on the crate has a clockwork meter. It was lit at half past eight and put out at half past nine. Somebody was here with it.',
      unclear: 'The lantern’s meter has rusted solid. No help at all.' },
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
    hatpin:  { name: 'Hatpin',        a: 'the hatpin',        mark: 'picked', noise: 'quiet', size: 'small', there: 'Lady Gullwick’s hatpin is still through her best hat, with a cobweb on it.', gone: 'Lady Gullwick’s best hat, with two small holes and no hatpin.' },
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
    atlas:    { room: 'library',      name: 'Giant atlas',       a: 'the hollow atlas',        level: 'up',     touch: 'dusty', metal: false, look: 'It’s as thick as a doorstep. It sounds a little hollow.' },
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
    true:  { title: 'The thief’s list', text: '“AFTERWARDS: tuck it inside. Mind it doesn’t clang, there is metal all round it.”', short: 'The hiding place is made of metal', lines: ['TUCK IT INSIDE', 'MIND THE METAL CLANGS'] },
    false: { title: 'The thief’s list', text: '“AFTERWARDS: tuck it inside. No metal on it, so it won’t make a sound.”', short: 'The hiding place isn’t metal', lines: ['TUCK IT INSIDE', 'NOT METAL SO NO NOISE'] },
  };
  const SIZE = {
    small: { title: 'The thief’s list', text: '“BEFORE: borrow the tool. Keep it in your pocket, no one will notice.”', short: 'The tool fits in a pocket', lines: ['BORROW THE TOOL', 'IT FITS IN A POCKET'] },
    big:   { title: 'The thief’s list', text: '“BEFORE: borrow the tool. Hide it under your coat, it’s too long for a pocket.”', short: 'The tool is too long for a pocket', lines: ['BORROW THE TOOL', 'TOO LONG FOR A POCKET'] },
  };

  /* Marks the thief left on things taken from the display case. {near} = where it was dropped. */
  const TRAITS = {
    hair: { label: 'Hair', values: ['dark', 'red', 'silver'], say: { dark: 'dark hair', red: 'red hair', silver: 'silver hair' },
      title: { dark: 'A dark hair', red: 'A red hair', silver: 'A silver hair' },
      text: v => `The velvet cushion from the display case, dumped {near}. One ${v} hair is caught in the pile.`, list: v => `The thief has ${v} hair` },
    height: { label: 'Height', values: ['tall', 'short'], say: { tall: 'tall', short: 'short' },
      title: { tall: 'A high reach', short: 'A box to stand on' },
      text: v => v === 'tall' ? 'The music room’s light bulb, found {near}. It was unscrewed by hand from a very high bracket, with no chair moved. The thief is tall.' : 'A footstool from the music room, shoved {near}. The thief needed it to reach the light bulb. The thief is short.', list: v => `The thief is ${v}` },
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
    brine: { name: 'Captain Brine', short: 'the Captain', role: 'Retired lighthouse keeper', hair: 'silver', height: 'tall', color: '#2f4a6d',
      hello: 'Evening, Miss Arkwright. The sea’s in a temper tonight, and so am I.',
      alone: 'At nine? I was {in}. On my own, with the wind for company, and that’s how I like it.',
      pair: 'At nine I was {in} with {other}. Neither of us budged, lights or no lights.',
      loud: 'I heard a great clunk from the music room, right in the dark. Like an anchor going down.',
      quiet: 'Not a sound from the music room. I can hear a bell buoy at two miles, so I’d have heard. Quiet work, that was.',
      up: 'Footsteps on the stairs, just after nine. Going up, two at a time.', ground: 'Somebody hurried by along the ground floor. Never touched the stairs, never opened a door to the weather.', out: 'I felt the draught when the front door went. Somebody ran out into that storm.',
      gossip: 'I’ll not point a finger. But {x} asked me twice what {t} would fetch.',
      motive: 'They’re selling my lighthouse. {t} would buy it back ten times over. Aye, I know how that sounds.',
      secret: 'All right. I was {true}, learning to knit. There’s a grandchild on the way. Not a word to the others.', item: 'half a tiny blue bootee, still on the needles, tagged “A. Brine”',
      caught: 'Then I was mistaken. A man can lose his bearings in the dark. Write down what you like.', confess: 'Fair enough, lass. You’ve a brighter lamp than mine ever was.', why: 'The lighthouse was to be sold, and he couldn’t bear to see its lamp go out.' },
    odette: { name: 'Odette Fairweather', short: 'Miss Fairweather', role: 'Opera singer', hair: 'red', height: 'short', color: '#1f6b57',
      hello: 'Darling! At last, somebody with sense. I am simply in pieces about all this.',
      alone: 'At nine I was {in}, resting my voice. Quite alone. One must suffer for one’s art.',
      pair: 'I was {in} with {other}, darling, the whole time. I talked. They listened. It was perfect.',
      loud: 'There was a noise from the music room, a dreadful bang! I nearly swooned, and I never swoon for free.',
      quiet: 'The music room? Silent as a bad review. If someone was in there, they made no noise at all.',
      up: 'I heard someone dash up the stairs in the dark. No grace whatsoever.', ground: 'Someone swept past on the ground floor. They didn’t take the stairs, and they didn’t go out.', out: 'The front door banged and the cold came in. Someone went outside, in evening dress, I shouldn’t wonder.',
      gossip: 'I adore {x}, naturally. But I did see them admiring {t} rather hungrily at supper.',
      motive: 'My last three operas closed on the first night. {t} would pay for a fourth. There, I’ve said it.',
      secret: 'Oh, very well. I was {true}, eating an entire trifle with my hands. If the papers hear of it, I’m finished.', item: 'an empty trifle bowl and one long green glove, very sticky',
      caught: 'How dare you. I was… overcome. An artist can’t be expected to remember rooms.', confess: 'Bravo, darling. A magnificent performance. I do so hate being upstaged.', why: 'Three operas had flopped in a row, and she meant to pay for one last grand opening night.' },
    quill: { name: 'Professor Quill', short: 'the Professor', role: 'Collector of moths', hair: 'dark', height: 'tall', color: '#b0812b',
      hello: 'Ah! Miss Arkwright. Mind the moth. It’s on your shoulder. No, don’t move.',
      alone: 'Nine o’clock… I was {in}, on my own, labelling specimens. I think. Yes. I’m nearly sure.',
      pair: 'I was {in} with {other}. I explained the feeding habits of the hawk moth. They were speechless.',
      loud: 'There was a loud report from the music room. My moths all flew up at once. It’s in my notes.',
      quiet: 'I noted total silence from the music room at nine. I was listening for moths, you see.',
      up: 'Footsteps passed me on the way up the stairs. I recorded them as “large mammal, ascending”.', ground: 'Someone crossed the ground floor quickly. They didn’t climb and they didn’t leave the house.', out: 'The front door opened, and I lost a very fine specimen into the storm. So did somebody else, going out after it.',
      gossip: 'I shouldn’t speculate. But {x} had a great many questions about {t}, and wrote down the answers.',
      motive: 'The museum has cut off my funds. {t} would keep my moths fed for a century. That’s merely a fact, not a confession.',
      secret: 'Oh dear. I was {true}, crying over a novel. It was the one with the horse. Please don’t tell the faculty.', item: 'a soggy novel about a brave horse, with “R. Quill” inside the cover',
      caught: 'That is… inconsistent with my notes. My notes must be wrong. They never are, though, are they?', confess: 'Yes. Your method was sound and your conclusion is correct. I’d give it full marks.', why: 'The museum had cut off his funds, and he could not bear to let the moths go hungry.' },
    pottle: { name: 'Mrs Pottle', short: 'Mrs Pottle', role: 'The cook', hair: 'silver', height: 'short', color: '#5b7fa3',
      hello: 'You’ve not eaten, have you? I can tell. Sit down before you fall down, Miss Tess.',
      alone: 'Nine o’clock I was {in}, by myself, having five minutes’ peace. First I’d had all day.',
      pair: 'I was {in} with {other}, love. We had a good old natter in the dark.',
      loud: 'I heard a right old clatter from the music room. I said to myself, that’s not one of my pans.',
      quiet: 'Quiet as a mouse in the music room. And I know what a mouse sounds like, I’ve chased enough.',
      up: 'Somebody went thumping up those stairs. I’d only just polished them, too.', ground: 'Someone scurried by on the ground floor. They never went up, and they never went out.', out: 'The front door blew open and somebody went out. Let all my warm air out with them.',
      gossip: 'I don’t tell tales. But {x} went three times round {t} before the soup was even served.',
      motive: 'Thirty years I’ve cooked here, and not a penny put by. {t} would buy me a tea shop by the sea. A girl can dream.',
      secret: 'You’ve caught me, love. I was {true}, learning a tap dance. I’m entering the pier show in the spring.', item: 'a dance chart, “Tap in Ten Lessons”, dusted with flour and signed “A. Pottle”',
      caught: 'I must have muddled it. It’s been a long day. Have a biscuit. Please have a biscuit.', confess: 'Oh, you clever thing. I’m ever so sorry. There’s a pie in the oven, mind it doesn’t burn.', why: 'After thirty years below stairs, she wanted a little tea shop by the sea.' },
    crane: { name: 'Dash Crane', short: 'Mr Crane', role: 'Racing pilot', hair: 'dark', height: 'short', color: '#8a4a2c',
      hello: 'Hullo, Tess! Rotten luck, a theft and a storm. Can’t even fly you out of it.',
      alone: 'Nine? I was {in}, solo. Going over my flight maps with a torch.',
      pair: 'I was {in} with {other}. Told them about the Dover crash. Both of the Dover crashes.',
      loud: 'There was a bang from the music room. Sounded like a landing I’d rather forget.',
      quiet: 'Dead quiet from the music room. Whoever did it glided in with the engine off.',
      up: 'Somebody took the stairs at full throttle. Going up.', ground: 'Someone taxied past on the ground floor. No climb, and no exit either.', out: 'Somebody took off through the front door. In that crosswind!',
      gossip: 'Not cricket to tell, but {x} joked about how easy it would be to pinch {t}. At least, I think it was a joke.',
      motive: 'I owe rather a lot on the aeroplane. {t} would clear it and leave change for petrol. Looks bad, doesn’t it?',
      secret: 'Hang it all. I was {true}, being airsick. In a house. The storm made the floor sway. Don’t you dare laugh.', item: 'a paper bag, a tin of ginger biscuits and a note: “D. Crane, for emergencies”',
      caught: 'Navigation error. Happens to the best of us. Happens to me a great deal.', confess: 'Shot down in flames! Well flown, Tess. Honestly, well flown.', why: 'He owed more on his aeroplane than he could ever win in prizes.' },
    sable: { name: 'Madame Sable', short: 'Madame Sable', role: 'Antiques dealer', hair: 'dark', height: 'tall', color: '#6e3560',
      hello: 'The girl detective. How charming. You have a cobweb on your hat.',
      alone: 'I was {in}. Alone. I prefer the company of furniture.',
      pair: 'I was {in} with {other}. I would not call it a conversation, but I was certainly there.',
      loud: 'A crude, heavy noise came from the music room. No respect for antiques.',
      quiet: 'There was no sound from the music room. A professional touch. I was almost impressed.',
      up: 'Someone ran up the stairs. The third step creaks. It is Georgian.', ground: 'Someone passed me on the ground floor. They used neither the staircase nor the front door.', out: 'The front door opened and shut. Someone preferred the storm to our company. I sympathised.',
      gossip: 'One hears things. {x} had {t} valued last week, in secret. By me, as it happens.',
      motive: 'I have a buyer in Vienna who would pay anything for {t}. I told him it was not for sale. He was very sad.',
      secret: 'If you must know, I was {true}, talking to a teddy bear. He is called Augustus. He is a good listener.', item: 'an elderly teddy bear in a velvet cape, labelled “Property of M. Sable”',
      caught: 'You are mistaken, or I am. Let us say it is you.', confess: 'How tiresome. You have an excellent eye, child. Should you ever want a job, do not call me.', why: 'A buyer in Vienna had promised her a fortune, and no questions asked.' },
    rory: { name: 'Rory Fennick', short: 'Rory', role: 'The gardener', hair: 'red', height: 'short', color: '#5c7a3c',
      hello: 'Miss Tess! I haven’t touched a thing, I swear. Well, a few things. I’m the gardener.',
      alone: 'Me? I was {in}. By myself, so I suppose that’s no good to you.',
      pair: 'I was {in} with {other}, miss. Ask them. We were playing I-spy, but it was dark.',
      loud: 'There was a whopping great clang from the music room. I dropped my turnip.',
      quiet: 'I never heard a thing from the music room, and I was right near. Whoever it was, they were ever so quiet.',
      up: 'Someone went up the stairs quick as a squirrel, right after nine.', ground: 'Someone ran by on the ground floor. They never went upstairs, and the doors stayed shut.', out: 'I saw the front door swing. Somebody went out into the rain, no hat or anything.',
      gossip: 'I don’t want to get anyone in trouble. But {x} was asking me which night the dog sleeps soundest.',
      motive: 'I’ve been saving for a bit of land of my own. {t} would buy a whole valley. But I’d never. I don’t think.',
      secret: 'Please don’t tell. I was {true}, writing a poem. It’s about a marrow. It’s quite long.', item: 'eleven verses titled “Ode to a Marrow”, by R. Fennick',
      caught: 'I… I got mixed up. All the rooms look the same in the dark. Don’t they?', confess: 'I’m sorry, Miss Tess. I’m glad it was you that found out. I’ve felt sick all night.', why: 'He had been saving for a patch of land of his own, and saving was taking for ever.' },
    thrupp: { name: 'Mr Thrupp', short: 'Mr Thrupp', role: 'The butler', hair: 'silver', height: 'tall', color: '#4b4458',
      hello: 'Good evening, miss. I regret to announce that there has been a crime.',
      alone: 'At nine o’clock I was {in}, miss. Unaccompanied. One finds a moment where one can.',
      pair: 'I was {in} with {other}, miss, throughout the interruption to the lighting.',
      loud: 'I regret to say there was a loud noise from the music room, miss. Most irregular.',
      quiet: 'The music room was entirely silent, miss. I would have noticed. It is my profession to notice.',
      up: 'A person ascended the stairs shortly after nine, miss. At a run. One does not run on the stairs.', ground: 'Someone passed along the ground floor, miss. The stairs and the outer doors were not used.', out: 'The front door was opened from within, miss, and not by me. Someone went out.',
      gossip: 'It is not my place, miss. However, {x} did enquire what time I lock up {t}.',
      motive: 'I have polished {t} every Tuesday for forty years, miss. One does grow attached. I shall say no more.',
      secret: 'I must confess, miss. I was {true}, sliding down a banister I had built myself. It is a private passion.', item: 'a small home-made banister and a tin of wax, monogrammed “T”',
      caught: 'I fear I misspoke, miss. In forty years I have never misspoken. How very unfortunate.', confess: 'Very good, miss. If I may say so, the butler is so seldom suspected these days.', why: 'He had polished it every Tuesday for forty years, and could not bear to see it sold.' },
  };

  const TREASURES = {
    gull:     { name: 'the Moonstone Gull', blurb: 'a seabird carved from a single moonstone' },
    astrolabe:{ name: 'the Admiral’s Astrolabe', blurb: 'a brass star-finder that has crossed every ocean' },
    bird:     { name: 'the Clockwork Nightingale', blurb: 'a silver bird that sings one song, once a year' },
    lantern:  { name: 'Saint Elmo’s Lantern', blurb: 'a ship’s lamp said to burn blue before a wreck' },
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
    planted:  { name: 'A planted clue', text: 'The thief is clever. One of the four marks they left behind is a fake, meant to point at somebody else.' },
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

  const D = { ROOMS, STATES, SPOTS, STAND, TOOLS, MARKS, FITS, HIDES, LEVELS, TOUCH, METAL, SIZE, TRAITS, SUSPECTS, TREASURES, GADGETS, TWISTS, COUNTS };
  if (typeof module !== 'undefined') module.exports = D; else root.D = D;
})(this);
