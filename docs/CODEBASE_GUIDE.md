# Codebase guide

HOPE SPACE is an MIT App Inventor project. Each screen is two files: a `.scm` for how it looks and a `.bky` for how it behaves. This guide walks through each one so you can rebuild or change it by hand.

## Before you start

- A Google account, or an MIT App Inventor account, to sign in at ai2.appinventor.mit.edu.
- A modern browser (Chrome, Edge or Firefox).
- To try the app on a phone: an Android phone with the MIT AI2 Companion app, on the same Wi-Fi as your computer. An emulator also works.
- Python 3 on the computer only if you want to rebuild the files from the scripts in tools/.
- Nothing else. The images are already included.

## How to open it

1. Go to ai2.appinventor.mit.edu and sign in.
2. Choose Projects, then Import project (.aia) from my computer.
3. Pick `HopeSpace.aia`.
4. Connect a phone or emulator from the Connect menu to try it.

## How the files fit together

- `src/appinventor/ai_student/HopeSpace/ScreenN.scm`: layout and components (JSON).
- `src/appinventor/ai_student/HopeSpace/ScreenN.bky`: blocks (XML).
- `assets/`: the artwork and plant pictures.
- `tools/make_project.py`: writes the screen files. `tools/build_aia.py` zips them. `tools/scan.py` checks them.

## Screen1: Home

The main menu. Everything starts here, and every other screen has a way back to it.

**Components**

- `haHeader, lblBrand, lblSub` (HorizontalArrangement, Label): The white header card with the app name and "You are not alone".
- `lblHeading` (Label): "Choose what you need today."
- `vcEncouragement, vcJournal, vcGallery, vcCalm, vcSupport` (VerticalArrangement): One soft coloured card per feature. Its background is a rounded picture from assets/.
- `btnEncouragement, btnJournal, btnGallery, btnCalm, btnSupport` (Button): The tappable title inside each card, with a transparent background.
- `btnBoard, btnNotepad, btnJar` (Button): Three smaller cards for the special features the rubric lists.

**Blocks**

- Each button has a Click event with one block: open another screen, using the screen's name as text (Screen2 to Screen9).

**Why it is built this way.** Opening screens by name is the simplest navigation App Inventor has. A typo in the name is the most common reason a button seems to do nothing.

## Screen2: Daily Encouragement

Shows one kind message at a time. The user can ask for another.

**Components**

- `lblQuote` (Label): Displays the message.
- `btnNewQuote` (Button): Asks for a new message.
- `btnBack` (Button): Returns to Home.

**Blocks**

- Global variable globalQuotes holds a list of 12 messages.
- When the screen opens, set lblQuote.Text to a random item from globalQuotes.
- When btnNewQuote is clicked, do the same thing again.
- btnBack closes the screen.

**Why it is built this way.** A list plus a random pick means you can add more messages without changing any logic. The messages were written to recognise the person's worth without pretending pain isn't real.

## Screen3: My Reflection Journal

A private place to write and keep reflections on the phone.

**Components**

- `txtReflection` (TextBox): Where the user types. Multi-line.
- `btnSave` (Button): Saves the reflection.
- `lblStatus` (Label): Gives feedback after saving.
- `lvEntries` (ListView): Shows saved reflections.
- `TinyDB1` (TinyDB): Phone-only storage. Nothing leaves the device.

**Blocks**

- Global variable globalEntries holds the saved list.
- On screen open: read the list from TinyDB1 using the tag "reflections" (an empty list if nothing is saved yet), then show it in lvEntries.
- On btnSave click: if the text is empty after trimming spaces, ask the user to write something. Otherwise add the text to globalEntries, call TinyDB1.StoreValue to save the whole list, clear the box, show a thank-you, and refresh lvEntries.

**Why it is built this way.** TinyDB keeps data on the device, which is how the brief's privacy rule is met. The screen says so in plain words. Trimming spaces stops blank entries.

## Screen4: Hope Gallery

Browse hopeful artwork with a caption for each piece.

**Components**

- `imgGallery` (Image): Shows the current picture.
- `lblDescription` (Label): Shows the caption.
- `btnPrevious, btnNext` (Button): Move through the pictures.
- `lblCounter` (Label): Shows the position, like 1 / 5.
- `btnBack` (Button): Returns to Home.

**Blocks**

- Three globals: globalImages (file names), globalCaptions (text) and globalIndex (starts at 1). The two lists have five items each so the same index works for both.
- A procedure named showItem sets the picture and caption from the current index.
- showItem also updates lblCounter with the index and the list length.
- Next: if the index is less than the list length, add 1. Otherwise go back to 1. Then run showItem.
- Previous: if the index is greater than 1, subtract 1. Otherwise jump to the last item. Then run showItem.

**Why it is built this way.** Wrapping around at both ends means the buttons never get stuck. If you add a picture, add its caption in the same position, or the two lists will drift apart.

## Screen5: Creative Calm

A slow, gentle mini-game. Water and sunlight help a small plant grow.

**Components**

- `imgPlant` (Image): Shows the plant at its current stage.
- `lblProgress` (Label): Shows "Growth: n of 8" and a closing message.
- `btnWater, btnGrow` (Button): Give water (+1) or sunlight (+2).
- `btnReset` (Button): Starts over with a new seed.

**Blocks**

- Global variable waterLevel starts at 0.
- A procedure named refreshPlant updates the label and chooses the picture with an if/then chain: below 1 is the seed, below 3 is a sprout, below 6 is a young plant, otherwise a bloom. At 8 the label says it bloomed.
- Water adds 1 and Grow adds 2, both capped at 8, then call refreshPlant.
- Reset sets waterLevel back to 0 and calls refreshPlant.

**Why it is built this way.** There is no timer, score or losing. The point is to slow down. The capped growth and the closing line, "Beautiful things take time", tie the game back to the theology theme.

## Screen6: Find Support

Helps the user reach a trusted person, and says clearly what the app is not.

**Components**

- `lblSupportMessage` (Label): A caring message.
- `btnFamily, btnTeacher, btnCounselor` (Button): Call a trusted person.
- `lblNotice` (Label): States the app is not therapy or emergency care.
- `PhoneCall1` (PhoneCall): Opens the phone dialer.
- `Notifier1` (Notifier): Shows a message when a contact isn't set.

**Blocks**

- Three globals, familyNumber, teacherNumber and counselorNumber, start empty on purpose.
- Each button checks if its number is empty. If so, a dialog says the school hasn't added the contact yet. If not, it sets PhoneCall1.PhoneNumber and calls MakePhoneCall, which opens the dialer.

**Why it is built this way.** The brief says to use verified school contacts. No real numbers were invented. Once the school gives you verified numbers, type them into the three global text blocks and rebuild.

## Screen7: Sharing Board

Special feature: a board of encouraging messages.

**Components**

- `txtShare` (TextBox): Message input.
- `btnPost` (Button): Posts the message.
- `lvBoard` (ListView): Shows posted messages.
- `lblRule` (Label): Asks users not to post private or sensitive details.

**Blocks**

- Works like the journal: load the "board" list from TinyDB1 on open, add a trimmed non-empty message on Post, save, clear and refresh.

**Why it is built this way.** This board is local to one phone. It is honest about that. A shared online board would need a server and moderation, which is outside what this project can do safely.

## Screen8: Quote Notepad

Special feature: save quotes that inspire the user.

**Components**

- `txtQuote, btnSaveQuote` (TextBox, Button): Type and save a quote.
- `lvQuotes` (ListView): Shows saved quotes.
- `lblPicked` (Label): Shows the tapped quote in large text.

**Blocks**

- Same save pattern with the tag "quotes".
- lvQuotes.AfterPicking sets lblPicked.Text to lvQuotes.Selection.

**Why it is built this way.** Re-using the same save pattern across screens makes the project easy to explain: load, add, store, refresh.

## Screen9: Gratitude Jar

Our original feature: drop in things you're thankful for, pull one out on a hard day.

**Components**

- `txtGrateful` (TextBox): What the user is thankful for.
- `btnDrop, btnPull` (Button): Add to the jar, or pull a random note.
- `lblJarCount, lblPulled` (Label): The count and the pulled note.

**Blocks**

- Load the "jar" list on open and show its length.
- Drop: add the trimmed note, store, update the count.
- Pull: if the jar is empty say so, otherwise show a random item.

**Why it is built this way.** It connects to Kagandahang Loob. Noticing the good in your own life is a way of seeing the goodness already there, even in hard seasons.
