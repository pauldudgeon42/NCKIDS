# Changelog

Plain-English notes on what changed in each version. Newest first.
Version numbers: **major.minor.fix**. A new minor number means new features, and a new fix number means bug fixes only.

## v1.5.0: no more duplicates, rearrange on the fly (December 2026)

**No more duplicates**
- Videos, backgrounds and lesson pictures are recognized by their contents, not their names. Importing something that's already in the library (by hand, dragged in, from ProContent or from a Planning Center plan) uses the copy that's there and says so, instead of adding another.
- A lesson made from exactly the same pictures as an existing one opens that lesson instead of making a copy. Adding pictures a lesson already has skips them.
- Planning Center: a file listed twice on one item is downloaded once. A file that Planning Center marks as "updated" but hasn't really changed is reused. A file that really did change replaces the old copy instead of sitting next to it.
- **Settings → Library → Find duplicates** cleans up copies that are already in the library. It keeps one of each and points every playlist, song and setting at it.

**Rearrange on the fly (Present mode)**
- **Drag a slide** to a new spot within its song or lesson. The new order is for this playlist only, so the lesson itself isn't changed.
- **Hide a slide** for this playlist with the × that appears when you point at it.
- **Order changed · Reset** at the top of the item puts it back.
- **Drag items in the left-hand list** to change the running order.
- Whatever is on the TV stays on the TV while you rearrange, Next follows the new order, and the phone remote sees it too.

## v1.4.0: polish and ProContent sign-in (November 2026)

**ProContent**
- The ProContent window opens on **Browse Media**, and the toolbar's home button goes there too.
- **Stays signed in:** the app keeps ProContent's sign-in when it quits. Before, it was forgotten each time because the website stores it in a "session" cookie.
- **Saved sign-in (Settings → ProContent):** save the church's ProContent email and password once (encrypted in the Mac's Keychain). Whenever ProContent asks you to sign in, the app fills them in and signs in, then goes back to Browse Media. They're only ever filled in on ProContent's own website. **Change** and **Forget saved sign-in** are there too.

**Lyrics on the TV**
- A line that's a little too long now shrinks slightly to stay on one line instead of leaving one word on its own ("…let it / shine").
- Lines that really are too long split into even halves ("There's a fountain flowing / deep and wide", not "…flowing deep and / wide"). This also makes imported songs look like the rest.

**Look and feel**
- In dark Build mode, the main buttons (New, Present this playlist…) were nearly invisible. They're now the accent color.
- Playlist editor: song titles no longer get squeezed to three letters by the Background picker. On narrow windows the picker moves under the title, and the row of buttons above the list wraps instead of running off the edge.
- Smaller screens (e.g. a 13" laptop): the top bar compacts so Start TV is always visible, and the Song order column no longer gets cut off.
- Search boxes in side columns no longer get squashed thin.
- Videos and Backgrounds: long names end in "…" (hover for the full name), and the delete button sits at the end of the row.
- Timers in Present mode show their full names on two lines instead of "Activity ti…".
- Present mode: the empty TV preview says "Nothing on the TV yet. Press Next or click a slide."
- Bigger click targets for the small × on song-order chips, "+ Chorus" and "Tidy up these lyrics".
- The Mac app remembers its window size and position.
- Song editor slide previews scale their words like the TV does.

## v1.3.1: fixes (November 2026)

- **Lessons import works again in the Mac app.** New lessons (from pictures, a folder, a PDF or dragged in) asked for a name with a browser box that the Mac app can't show, so nothing happened. The app now asks with its own pop-up. Adding a section label to a playlist had the same problem and is fixed too.
- **Plan import finds attached videos and files.** It now reads all of a plan's files from Planning Center in one go, no longer mistakes uploaded files for web links, works out the file type when a name has no extension, and tries every known address when downloading. The preview now says why an item is skipped (for example "a YouTube link can't be downloaded", or the exact Planning Center error) instead of "Nothing attached".
- **Cleaner song lyrics from Planning Center and chord charts:** chord rows with bar lines, dashes or repeat marks, "N.C.", "Intro: G C D", Planning Center's COLUMN_BREAK / PAGE_BREAK, singer notes like "(Kids)", and extra spaces left from lining words up under chords are removed. "Instrumental", "Vamp" and similar sections with no words are dropped. The alphabet song is safe. Songs imported before this update can be refreshed with **Update from Planning Center** in the song editor.

## v1.3.0: ProContent (November 2026)

- **ProContent inside the app:** Build → Backgrounds → **ProContent** opens Renewed Vision's ProContent website in its own window, with Back, Forward, Home and Reload buttons. Sign in once with the church's account and it's remembered.
- **Downloads go straight into Backgrounds:** a single loop is added as it is. A pack (.zip) is unpacked and each loop and picture is added. Other files (like Photoshop files) go to the Downloads folder as usual. Progress shows in the window's toolbar and the Dock.
- Backgrounds from ProContent are tagged **ProContent**, and searching "procontent" finds them all. That matters because ProContent content may only be used while the membership is active.
- **Settings → ProContent:** how it works, the licensing note, and **Sign out of ProContent**.

## v1.2.0: phone remote (November 2026)

- **Run the slides from a phone** on the classroom Wi-Fi. Click **Phone** at the top of the Mac app, scan the QR code or type the 4-digit code, and the phone becomes a remote in its web browser. Nothing to install.
  - **Remote:** what's on the TV (with a Live tag), what's up next, a big Next button, and Back / Clear / Black / Logo. Timer and video controls appear when needed.
  - **Playlist:** done / now / up next. Tap an item to see its slides and tap a slide to show it. Switch playlists.
  - **Backgrounds** and **Timers**, the same as on the Mac.
- Only phones with the code can control the TV. More than one phone can connect, **New code** disconnects them all, and the code changes every time the remote is turned on.
- The phone's screen stays on while the remote is open, and the phone follows the Mac's Present theme and accent color.

## v1.1.0 — import plans from Planning Center (November 2026)

- **Import a plan:** Playlists → **Import a plan from Planning Center**. It picks the **NCKids Sunday Morning** service type (or any other), shows the upcoming and recent plans, and previews what will come across before importing:
  - **Songs** come in with their SongSelect lyrics. If the plan sets its own song order, the playlist uses it. Songs already in the library are reused, not changed.
  - **Items with slide pictures** (JPEG/PNG) become a lesson, in order (Slide 2 before Slide 10).
  - **Attached PDFs** become slides, one per page.
  - **Attached videos** become videos (MP4 works best).
  - **Headers** (like "Worship" or "Lesson") become section labels.
  - PowerPoint/Keynote files are skipped with a note to export them as JPEG or PDF.
- **Update from Planning Center** on an imported playlist brings in changes to the plan. Slides and videos that haven't changed aren't downloaded again.
- **Section labels** can also be added by hand (Playlists → **Section label**). They show as headings in Present mode and are skipped by Next.
- **Lessons → From a PDF…** turns any PDF into a lesson, one slide per page.
- Playlist numbers no longer count section labels.
- The Mac app now runs on Electron 39 (needed for the PDF reader).

## v1.0.0 — the Mac app (November 2026)

- **NC Kids Presenter is now a Mac app.** Download the installer from GitHub Releases, drag it to Applications, and open it from the Dock. No more Chrome bookmark.
- **The TV fills by itself:** Start TV puts the presentation full screen on the TV, without the "click to fill" step. If the TV is plugged in later, the TV window moves onto it.
- **Planning Center works:** the song import (and Save and test) now connect, because the Mac app isn't subject to the browser's block. The token is encrypted with the Mac Keychain.
- **The library is saved straight to disk.** Imported videos and pictures are copied directly from their files, which is faster for big videos. The same library folder works in both the Mac app and the Chrome version.
- **Folder imports** (lesson slides, videos, backgrounds) use the normal Mac folder dialog.
- GitHub builds the installer automatically for every change, and attaches it to each published Release.

## v0.6.0 — countdown timers (November 2026)

- **Timers in Present mode:** one click starts a countdown on the TV, shown big over the moving background. Six are ready to go: Class starts soon (5 min), Cleanup time (3), Game time (2), Activity time (10), Discussion time (5) and Quiet time (1). **Custom** starts any length with your own name.
- While a timer runs: **Pause / Resume**, **+1 min**, **Restart** and **Stop**, with a progress bar and time left. The last 10 seconds turn yellow. At zero the TV shows a message ("Time's up!") and a soft chime plays through the TV speakers.
- **Timers in playlists:** add a timer like any song or lesson. "Class starts soon" is set to move on to the next item by itself at zero (after showing "Let's begin!" for a few seconds).
- **Settings → Timers:** rename timers, change their length, the message at zero, the chime, and whether they move on in a playlist. Add your own, or put back the standard ones.
- After a timer, Next carries on with the playlist where you left off.

## v0.5.0 — more control over songs (November 2026)

- **Slides view for songs:** see a song as its actual slides, grouped by part. Hover between two lines for **Split here** to start a new slide, or use **Merge** where two slides meet to join them. Click any words to fix them right on the slide. Once you split or merge, the song keeps your breaks, and **Let the app split them again** undoes that.
- **Lyrics view** keeps the text box (plus author, copyright and CCLI number). Switch between the two with the Slides / Lyrics buttons.
- **Paste cleanup:** pasting lyrics removes chord letters (chord-only lines and [G]-style chords), CCLI and copyright lines and notes like "(Instrumental)". It writes out "(x2)" repeats and fixes section labels ("VERSE 1:", "[Chorus]", "V1"). A note lists what changed, with **Undo**. It also warns about lines too long for one line on the TV. **Tidy up these lyrics** does the same for lyrics already in a song, and SongSelect and Planning Center imports are tidied automatically.
- **Song order chips:** colored chips that match each part. Drag to reorder, click × to remove, click "+ Chorus" to add. **Use the order written** clears it.
- **Look for this song:** each song uses the Settings defaults until you change something here: lines per slide, text position (centered or lower third), text size (smaller, normal, larger), all caps and background. Tick **Use Settings defaults** to go back.
- **Text position** default added to Settings → Lyrics on the TV.
- Updating a song from Planning Center asks first if you've arranged its slides by hand.

## v0.4.0 — new look (November 2026)

- **Redesigned throughout:** friendlier, rounded look with cards, a softer typeface and clearer buttons. All emojis are replaced with simple line icons.
- **Present is dark, Build is light (by default),** so it's obvious at a glance whether you're presenting or editing. **Settings → Appearance** lets you choose light or dark for each mode, plus an accent color (teal, blue, orange or purple).
- **The whole playlist scrolls as one list in Present mode.** Every song, lesson and video is shown one after another. Click an item on the left to jump to it. Next starts that item. The view follows along as slides go live.
- **The playlist shows progress:** finished items get a check mark, the current one is highlighted ("on the TV now"), and the next one says "up next".
- **Bigger Next button** with Back, Clear, Black and Logo underneath.
- After **Clear**, or when a video finishes, Next carries on from where you were instead of starting the playlist over.
- **Settings is split into sections:** Appearance, Lyrics on the TV, TV and sound, Logo, CCLI, Planning Center, Library folder.
- The section tabs for Build mode now sit in the top bar.

## v0.3.0 — songs from Planning Center (November 2026)

- **Import songs from Planning Center:** Songs tab → **⬇ From Planning Center**. Search the whole song bank, click a song to see its SongSelect lyrics, pick the arrangement, and import it. You can also tick several songs and import them all at once.
- Imported songs bring their **lyrics, song order (from the arrangement), authors, copyright and CCLI number**, so the credits slide is filled in automatically.
- **↻ Update from Planning Center** on an imported song pulls the latest lyrics and order (the chosen background stays).
- Song order matching is more forgiving: "Chorus 1" matches a part labeled "Chorus", and parts with no lyrics (like "Instrumental") are skipped.
- Connection is set up once in **Settings → Planning Center**. The access token stays in Chrome on that Mac and is never saved to the library folder.

## v0.2.0 — backgrounds you can see and change live (November 2026)

- **Live background bank in Present mode:** click any background under "Backgrounds" to change what's behind the words right away. It stays for the following slides and songs. A song that was given its own background still switches to it. Click **↺ Song's own** to go back to each song's chosen backgrounds.
- **Picking a song's background** is now a row of pictures in the song editor instead of a drop-down list.
- **Lyrics split by what fits on the TV:** no slide shows more than 4 lines on screen (or whatever "Lines per slide" is set to). A long line that would wrap counts as two lines. Text shrinks a little before a line is split. Extra lines are shared out evenly, so 5 lines become 3 + 2 rather than 4 + 1.
- Clicking a button in Present mode no longer steals the Space/Enter keys from the clicker.

## v0.1.0 — first test version (November 2026)

The first version, for testing at home before using it in the classroom.

- **Present mode:** pick a playlist, click slides or use the arrow keys / clicker, with Black, Clear and Logo buttons and a live preview of the TV.
- **TV window:** opens on the TV automatically (after Chrome's one-time permission), fills the screen with one click, and hides the mouse pointer.
- **Songs:** type or paste lyrics with Verse/Chorus/Bridge labels, set the order, preview the slides, and import `.txt` files from CCLI SongSelect. Song credits and the CCLI license number show on each song's first slide.
- **Motion backgrounds:** import loops, pick a default, and override per song or per playlist item.
- **Lessons:** import slide JPEGs (from files or a whole folder) in the right order, reorder or remove slides.
- **Videos:** import, preview, and play on the TV with sound, with pause, ±10 seconds and restart controls. Fades back to the background when finished.
- **Playlists:** create, date, duplicate, reorder by drag-and-drop.
- **Settings:** font, color, size, all caps, shadow, lines per slide, fade time, CCLI license, logo, TV speaker choice.
- **Safety:** everything is saved automatically to the library folder, with a dated backup of the library list each day it's changed.
