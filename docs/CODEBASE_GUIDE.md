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
- `assets/`: the artwork, the flower pictures and the rounded card and button backgrounds.

## Scripts in tools/

- `tools/make_art.py`: Draws every picture in assets/.
- `tools/species.py`: Lists the five species and the number of stages, and builds the 20 plant file names, so the art script and the project script agree.
- `tools/make_project.py`: Writes the Screen files.
- `tools/scan.py`: Checks the Screen files and assets for problems.
- `tools/build_aia.py`: Zips everything into HopeSpace.aia.
- `tools/make_study_guide.py`: Writes this guide and docs/CODEBASE_GUIDE.md.

## Assets

- `btn_mint.png, btn_lavender.png, btn_butter.png, btn_rose.png`: Whole-card buttons on Home and Find Support. Rounded, tinted, bordered, with a chevron on the right.
- `btn_back.png`: The lavender pill behind the Back button on screens 2 to 6.
- `pill_lavender.png, pill_butter.png`: Secondary buttons: Previous, Next, New seed, Give sunlight.
- `input_plain.png`: A white rounded card with a grey-blue border for the Journal text box.
- `list_card_160.png`: The same white bordered card, 160dp tall, for the saved reflections list.
- `card_mint.png`: The soft mint card behind the quote on Daily Encouragement.
- `gallery1.png to gallery5.png`: The five pieces of artwork on Hope Gallery.
- `plant<species>_<stage>.png`: The 20 flower pictures: five species (rose, sunflower, tulip, lavender, bluebell) by four growth stages (0 to 3). For example plantsunflower_3.png.

## Design choices

- **Why only 64dp of top chrome.** Chrome is everything above the real content. On screens 2 to 6 it is an 8dp top gap, the 48dp bar and an 8dp gap, which is 64dp (60dp on the Journal). A small Android phone is about 640dp tall, so that is about a tenth of the screen. The rest is for what the user came to do. Putting Back and the brand on one row keeps the main button above the fold. Most screens have no heading at all, because the bar already names the screen. The Journal keeps one heading, a question, because it invites the writing.
- **Why whole-card buttons.** On Home and Find Support, the coloured card is the button. The user sees one object and taps that object, so what looks tappable is what is tappable. There is no label laid over a picture that might not respond. A Button's Image can be a picture with rounded corners and a border, and the Button's own background is made transparent. App Inventor cannot round a corner by itself, so the picture does it.
- **Why 48dp touch targets.** Fingers are about 9 to 10mm wide, and 48dp is the usual minimum for a target on Android. Back is 88 by 48dp, the pill buttons are 48dp tall, the teal buttons are 56dp, the Home cards 72dp and the support cards 88dp. Anything shorter is easy to miss, and a missed tap is more frustrating for someone already having a hard day.
- **Why 16dp side margins.** Text and cards that touch the screen edge feel cramped, and on some phones the edge curves away. 16dp keeps everything clear of it and is the same on every screen, so the app looks like one thing. The margin is made by two narrow spacer arrangements, because App Inventor has no margin setting.
- **Why contrast matters, and the two numbers.** Contrast is the difference in brightness between text and what is behind it. Text should be at least 4.5 to 1. In this app the lowest text pair is teal on the cream page at about 4.9 to 1, and most are far higher, such as navy on cream at about 13 to 1. Borders on cards, buttons and inputs are different: they only have to be seen, and the usual target is 3 to 1 against the page. The borders measure from about 3.0 to 3.5 to 1 against the cream. That is why the white input boxes have a visible edge and do not fade into the page.
- **Why spacing and size are used for hierarchy.** A Button's text has one weight, so the app shows importance with size and colour instead. One teal button per screen is the main action. Secondary actions are quieter lavender or butter pills. The brand is 28sp on Home, quotes are 22sp, buttons 18sp, body text 16sp and footnotes 14sp. Space inside a group is 8dp and space between groups is 16 to 24dp, so related things look related.
- **Why the palette is soft.** The page is warm cream (#FFF8EE). Cards are mint (#DDF1E8), lavender (#E8E2F6), butter (#FBEEC9) and rose (#FAE4E6). Main buttons are teal (#1E7A6E) with white text. Body text is dark navy (#1F2B47) and quieter text is slate (#55627A). The mood is calm, and the choices were still checked for contrast so calm does not mean hard to read.

## Layout every screen shares

Listed once here and left out of the screen sections below, except where a screen does something different. Every screen from 2 to 6 has the shared bar. Home has the page frame only.

- `spTopPage, haPage, spPageL, vaContent, spPageR` (VerticalArrangement, HorizontalArrangement): The page frame. spTopPage is an 8dp gap at the top. haPage is a full-width row with a 16dp spacer on each side of vaContent, so everything keeps a 16dp margin from the screen edges. Every screen has these.
- `haBar, btnBack, spBarGap, vaBarText, lblBrand, lblSub, spBarBottom` (HorizontalArrangement, Button, VerticalArrangement, Label): The slim top bar on screens 2 to 6. haBar is 48dp tall. On the left is btnBack, an 88 by 48dp Button whose Image is btn_back.png (a lavender pill) with the text "Back" and a small arrow. On the right, vaBarText stacks the small teal brand "HOPE SPACE" (lblBrand, 12sp) over the screen's name (lblSub, 16sp). spBarBottom is an 8dp gap under the bar. The Journal is the one exception: its bar has the brand only and a 4dp gap under it (spBarGap2), because its heading sits just below.
- `spOne, spTwo, spFour and similar (names starting sp)` (VerticalArrangement, HorizontalArrangement): Empty arrangements with a fixed height or width. They are the gaps between items. App Inventor has no margin setting, so spacers do the job.
- `vc... and ha... pairs (vcQuote and haQuote, vcInput and haInput, vcList and haList)` (VerticalArrangement, HorizontalArrangement): A card. The vc arrangement carries a rounded picture as its Image. Inside it, a spacer on top, an ha row with a spacer on each side of the content, and a spacer on the bottom keep the content off the card's edge.
- `btnBack (Click)` (Button): On every screen from 2 to 6, the Click event has one block: close the screen. It returns to Home. Home has no Back button.

## Screen1: Home

The main menu. Everything starts here, and every other screen has a way back to it.

**Components**

- `lblBrand, lblSub` (Label): The app name "HOPE SPACE" at 28sp in teal, and the tagline "You are not alone." in slate. Home has no top bar, because nothing is behind it to go back to.
- `vaMain` (VerticalArrangement): Holds the five main feature buttons, one under the other, as the brief asks.
- `btnEncouragement, btnJournal, btnGallery, btnCalm, btnSupport` (Button): The five main buttons, which are all of Home's content apart from the title and footer. Each one is a whole card: a full-width Button, 72dp tall, whose Image is a rounded bordered picture (btn_mint, btn_lavender, btn_butter or btn_rose). The picture has a small chevron drawn on its right edge. The button's own background is transparent, so only the picture shows, and the label is navy text at 18sp.
- `spH0, spH1, spH2, spH3` (VerticalArrangement): 16dp gaps between the cards.
- `spEnd, spBottom` (VerticalArrangement): Gaps under the last card: 24dp, then the footer, then 16dp.
- `lblFoot` (Label): "Kagandahang Loob  •  Beauty in Brokenness" as a quiet footer.

**Blocks**

- Each button has a Click event with one block: open another screen, using the screen's name as text (Screen2 to Screen6).

**Why it is built this way.** Using a Button with an Image means the whole card is tappable and large enough for a thumb, and it does not need a second component laid on top. Opening screens by name is the simplest navigation App Inventor has. A typo in the name is the most common reason a button seems to do nothing.

## Screen2: Daily Encouragement

Shows one kind message at a time. The user can ask for another.

**Components**

- `vcQuote, haQuote, spTQuote, spLQuote, spRQuote, spBQuote` (VerticalArrangement, HorizontalArrangement): The mint quote card. vcQuote uses card_mint.png as its Image and has no fixed height, so it grows with the message. The spacers give 16dp of padding. It comes straight after the bar.
- `lblQuote` (Label): Displays the message at 22sp, inside curly quotation marks. It has no fixed height either, so a long message wraps onto more lines and the card grows with it.
- `spOne, btnNewQuote` (VerticalArrangement, Button): A 16dp gap, then a full-width teal button, 56dp tall, that asks for a new message. It sits under the quote card, where a thumb expects it after reading. The cost is that it moves: a long quote makes the card taller and pushes the button down, and a short one pulls it back up.
- `lblIntro` (Label): "Take a breath. You are not alone." in slate, under the button after a 16dp gap (spTwo).
- `TinyDB1, Notifier1` (TinyDB, Notifier): Present on the screen but not used by any block.

**Blocks**

- Global variable globalQuotes holds a list of 12 messages.
- When the screen opens, set lblQuote.Text to a random item from globalQuotes, joined between curly quotation marks.
- When btnNewQuote is clicked, do the same thing again.
- btnBack closes the screen.

**Why it is built this way.** A list plus a random pick means you can add more messages without changing any logic. The messages were written to recognise the person's worth without pretending pain isn't real. The same message can come up twice in a row, because the pick is random. The button sits under the card and moves with it. The card has no fixed height because the messages are different lengths, and a fixed box would either cut the long ones or leave dead space around the short ones.

## Screen3: My Reflection Journal

A private place to write and keep reflections on the phone.

**Components**

- `lblHeading` (Label): "What is on your heart today?" at 18sp. This is the one heading on the screen.
- `vcInput, spTInput, haInput, spLInput, spRInput, spBInput` (VerticalArrangement, HorizontalArrangement): The bordered input card. vcInput is 176dp tall and uses input_plain.png, a white rounded picture with a grey-blue border, as its Image.
- `txtReflection` (TextBox): Where the user types. Multi-line, 160dp tall, with the hint "Write your reflection here...". It sits inside the card with 12dp at each side.
- `btnSave` (Button): "Save Reflection", a full-width teal button, 56dp tall.
- `lblStatus` (Label): Gives feedback after saving, in teal.
- `lblPrivacy` (Label): The footnote "Your reflections stay on this device." in slate at 14sp.
- `lblPast, vcList, spTList, haList, spLList, spRList, spBList, lvEntries` (Label, VerticalArrangement, HorizontalArrangement, ListView): lblPast is the small heading over the saved list. The list sits inside a bordered card (vcList uses list_card_160.png). lvEntries is the ListView, 144dp tall.
- `TinyDB1` (TinyDB): Phone-only storage. Nothing leaves the device.
- `Notifier1` (Notifier): On the screen, not used by a block.

**Blocks**

- Global variable globalEntries holds the saved list.
- A procedure named refreshEntries sets lvEntries.Elements to globalEntries. Then it checks: if the list has length 0, lblPast says "Nothing saved yet." and lvEntries is hidden. Otherwise lblPast says "Saved reflections" and lvEntries is shown.
- On screen open: set globalEntries to TinyDB1.GetValue with the tag "reflections" (an empty list if nothing is saved yet), then call refreshEntries.
- On btnSave click: if the text is empty after trimming spaces, lblStatus says "Write a few words first." Otherwise add the text to globalEntries, call TinyDB1.StoreValue to save the whole list, clear the box, show "Saved on this phone. Thank you for being honest with yourself.", and call refreshEntries.

**Why it is built this way.** TinyDB keeps data on the device, which is how the brief's privacy rule is met. The footnote says so in plain words. Trimming spaces stops blank entries. The procedure exists so that the empty message and the list are handled in one place and used twice, once when the screen opens and once after a save. Without it, the screen would show an empty white box on first use and look broken. The input is on a card with a border because a plain white box on a cream page nearly disappears.

## Screen4: Hope Gallery

Browse hopeful artwork with a caption for each piece.

**Components**

- `imgGallery` (Image): Shows the current picture, 320dp tall, full width.
- `lblDescription` (Label): Shows the caption. It is 48dp tall, enough for two lines.
- `lblCounter` (Label): Shows the position, like 1 / 5, in purple.
- `haNav, spNav` (HorizontalArrangement): Puts the two buttons side by side with a 16dp gap.
- `btnPrevious, btnNext` (Button): Move through the pictures. Each is 48dp tall and uses pill_lavender.png as a rounded image background, with purple text and an arrow.

**Blocks**

- Three globals: globalImages (file names), globalCaptions (text) and globalIndex (starts at 1). The two lists have five items each so the same index works for both.
- A procedure named showItem sets the picture and caption from the current index.
- showItem also updates lblCounter with the index and the list length.
- The screen calls showItem when it opens.
- Next: if the index is less than the list length, add 1. Otherwise go back to 1. Then run showItem.
- Previous: if the index is greater than 1, subtract 1. Otherwise jump to the last item. Then run showItem.

**Why it is built this way.** Wrapping around at both ends means the buttons never get stuck. If you add a picture, add its caption in the same position, or the two lists will drift apart. The counter tells the user where they are. The picture comes first on the screen because the picture is the point.

## Screen5: Creative Calm

A slow, gentle mini-game. Water and sunlight help a flower grow. Each new seed grows a different flower.

**Components**

- `imgPlant` (Image): Shows the flower at its current stage, 320dp tall. The picture file is named plant<species>_<stage>.png, for example plantrose_2.png.
- `lblProgress` (Label): Shows "A new seed, ready to grow.", then "Growth: n of 8", then "Your <species> bloomed!" at the end.
- `btnWater` (Button): A full-width teal button, 56dp tall. Gives water (+1).
- `haExtra, spXM` (HorizontalArrangement): Puts the two smaller buttons side by side.
- `btnGrow` (Button): "Give sunlight", on pill_butter.png (+2).
- `btnReset` (Button): "New seed", on pill_lavender.png. Starts over with the next flower.
- `TinyDB1` (TinyDB): Stores one number under the tag lastSpecies: the position of the flower shown last. This is the screen's only use of storage.

**Blocks**

- Global waterLevel starts at 0. It is how much care the plant has had, from 0 to 8.
- Global speciesList holds five names in order: rose, sunflower, tulip, lavender, bluebell.
- Global speciesIndex is the position in that list of the current flower, from 1 to 5. Global stage is the growth stage, from 0 to 3.
- Procedure pickSpecies: read the number saved under lastSpecies (0 if nothing is saved). If it is less than 1, this is the first ever seed, so pick a random position from 1 to 5. Otherwise, if it has reached 5, wrap to 1. Otherwise add 1. Then save the new position under lastSpecies.
- Procedure refreshPlant: an if/then chain turns waterLevel into stage (below 1 gives 0, below 3 gives 1, below 6 gives 2, otherwise 3). Then it sets the picture by joining "plant", the species name picked from speciesList by speciesIndex, "_", the stage and ".png". Then a second if/then sets the label: 0 gives the seed line, 8 or more gives "Your <species> bloomed!", anything else gives "Growth: n of 8".
- When the screen opens: set waterLevel to 0, call pickSpecies, call refreshPlant.
- Water adds 1 if waterLevel is below 8. Sunlight adds 2, or sets it to 8 if there is not room for 2. Each then calls refreshPlant.
- New seed sets waterLevel to 0, calls pickSpecies, then refreshPlant.

**Why it is built this way.** There is no timer, score or losing. The point is to slow down. A different flower each time keeps the game from feeling like the same thing repeated, and it ties to the theme: every flower is different and takes its own time. The species list is a cycle and not a random pick for two reasons. A random pick can give the same flower twice in a row, and then New seed looks like it did nothing. And with the position saved under lastSpecies, the cycle carries on after the user leaves and comes back, instead of starting over. Only the very first seed on a phone is random, because there is nothing saved yet. Because the screen also calls pickSpecies when it opens, going back to Home and returning shows the next flower too. The picture name is built by joining text, so adding a sixth flower means four new pictures, one new name in speciesList, and a change to the number 5 in the wrap check.

## Screen6: Find Support

Helps the user reach a trusted person, and says clearly what the app is not.

**Components**

- `btnFamily, btnTeacher, btnCounselor` (Button): Three whole-card buttons, 88dp tall, on btn_mint, btn_lavender and btn_butter pictures: "Trusted Family Member", "Teacher or Adviser" and "School Counselor".
- `spC1, spC2, spThree, spFour` (VerticalArrangement): The gaps between the cards and the text under them.
- `lblSupportMessage` (Label): A warm line: "You do not have to face hard things alone. Choose someone you trust."
- `lblNotice` (Label): The footnote. It says HOPE SPACE is not therapy or emergency care, and to tell a trusted adult or call the local emergency number if someone is in danger. It is dark navy at 14sp, centred, and about three lines long.
- `PhoneCall1` (PhoneCall): Opens the phone dialer.
- `Notifier1` (Notifier): Shows a message when a contact isn't set.

**Blocks**

- Three globals, familyNumber, teacherNumber and counselorNumber, start empty on purpose.
- Each button checks if its number is empty. If so, a dialog titled "Contact not set" says the school hasn't added the contact yet. If not, it sets PhoneCall1.PhoneNumber and calls MakePhoneCall, which opens the dialer.

**Why it is built this way.** The brief says to use verified school contacts. No real numbers were invented, so the three contacts are placeholders until the school gives verified ones. The notice is plain text under the cards, in full-strength ink and not in a pale colour, so it can be read and not missed. It is a footnote and not a big box so that the cards stay the main thing on the screen, but it is still on the screen itself. Once the school gives you verified numbers, type them into the three global text blocks and rebuild.

## What has and has not been checked

- The layout was checked by script (sizes, names, files and contrast), looked at in a rough preview, and reviewed. It has not been run on a real phone or in App Inventor's Companion yet.
- The preview is not App Inventor. How text wraps, how tall a Label grows and how a ListView draws its rows can differ on a real device.
- Checking contrast and sizes by script shows the numbers are right. It does not show that the screen feels right.
- The Find Support contacts are placeholders. They are empty on purpose and need verified numbers from the school.
- Individual ratings come from your group leaders. Nothing here decides them.

## Device test checklist

- [ ] Daily Encouragement: the quote label wraps and the card grows with it at 2, 3 and 4 lines, the text never touches the card edge, and the New Encouragement button under the card moves down and up with the card height without being pushed off the screen.
- [ ] Journal: the top bar and the heading under it look right, and the heading stays on one line.
- [ ] Journal: the TextBox sits cleanly on its card, and the hint text is readable.
- [ ] Back button: the text is centred in its pill on all five screens that have one.
- [ ] Home and Find Support: the label text and the chevron on the card buttons do not collide, including with the longest label.
- [ ] Creative Calm: every New seed gives a different flower, and the cycle carries on after leaving and re-entering the screen.
- [ ] Creative Calm: all 20 flower pictures show, at all four stages.
- [ ] Hope Gallery: the longest caption fits in its 48dp label without being cut off.
- [ ] Alignment: left edges, the centred notice on Find Support and the card padding look right.
- [ ] Large system font size: turn the phone's font size up and check that nothing is cut off or overlaps.
- [ ] Find Support: the three contacts are still empty, and tapping a card shows the "Contact not set" message.
