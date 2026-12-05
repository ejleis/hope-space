import os
from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
DOCS = os.path.join(ROOT, "docs")

SHARED = [
    ("spTopPage, haPage, spPageL, vaContent, spPageR", "VerticalArrangement, HorizontalArrangement", "The page frame. spTopPage is an 8dp gap at the top. haPage is a full-width row with a 16dp spacer on each side of vaContent, so everything keeps a 16dp margin from the screen edges. Every screen has these."),
    ("haBar, btnBack, spBarGap, vaBarText, lblBrand, lblSub, spBarBottom", "HorizontalArrangement, Button, VerticalArrangement, Label", "The slim top bar on screens 2 to 6. haBar is 48dp tall. On the left is btnBack, an 88 by 48dp Button whose Image is btn_back.png (a lavender pill) with the text \"Back\" and a small arrow. On the right, vaBarText stacks the small teal brand \"HOPE SPACE\" (lblBrand, 12sp) over the screen's name (lblSub, 16sp). spBarBottom is an 8dp gap under the bar. The Journal is the one exception: its bar has the brand only and a 4dp gap under it (spBarGap2), because its heading sits just below."),
    ("spOne, spTwo, spFour and similar (names starting sp)", "VerticalArrangement, HorizontalArrangement", "Empty arrangements with a fixed height or width. They are the gaps between items. App Inventor has no margin setting, so spacers do the job."),
    ("vc... and ha... pairs (vcQuote and haQuote, vcInput and haInput, vcList and haList)", "VerticalArrangement, HorizontalArrangement", "A card. The vc arrangement carries a rounded picture as its Image. Inside it, a spacer on top, an ha row with a spacer on each side of the content, and a spacer on the bottom keep the content off the card's edge."),
    ("btnBack (Click)", "Button", "On every screen from 2 to 6, the Click event has one block: close the screen. It returns to Home. Home has no Back button."),
]

SCREENS = [
    {
        "id": "Screen1", "name": "Home",
        "purpose": "The main menu. Everything starts here, and every other screen has a way back to it.",
        "components": [
            ("lblBrand, lblSub", "Label", "The app name \"HOPE SPACE\" at 28sp in teal, and the tagline \"You are not alone.\" in slate. Home has no top bar, because nothing is behind it to go back to."),
            ("vaMain", "VerticalArrangement", "Holds the five main feature buttons, one under the other, as the brief asks."),
            ("btnEncouragement, btnJournal, btnGallery, btnCalm, btnSupport", "Button", "The five main buttons, which are all of Home's content apart from the title and footer. Each one is a whole card: a full-width Button, 72dp tall, whose Image is a rounded bordered picture (btn_mint, btn_lavender, btn_butter or btn_rose). The picture has a small chevron drawn on its right edge. The button's own background is transparent, so only the picture shows, and the label is navy text at 18sp."),
            ("spH0, spH1, spH2, spH3", "VerticalArrangement", "16dp gaps between the cards."),
            ("spEnd, spBottom", "VerticalArrangement", "Gaps under the last card: 24dp, then the footer, then 16dp."),
            ("lblFoot", "Label", "\"Kagandahang Loob  •  Beauty in Brokenness\" as a quiet footer."),
        ],
        "blocks": [
            "Each button has a Click event with one block: open another screen, using the screen's name as text (Screen2 to Screen6).",
        ],
        "why": "Using a Button with an Image means the whole card is tappable and large enough for a thumb, and it does not need a second component laid on top. Opening screens by name is the simplest navigation App Inventor has. A typo in the name is the most common reason a button seems to do nothing.",
    },
    {
        "id": "Screen2", "name": "Daily Encouragement",
        "purpose": "Shows one kind message at a time. The user can ask for another.",
        "components": [
            ("vcQuote, haQuote, spTQuote, spLQuote, spRQuote, spBQuote", "VerticalArrangement, HorizontalArrangement", "The mint quote card. vcQuote uses card_mint.png as its Image and has no fixed height, so it grows with the message. The spacers give 16dp of padding. It comes straight after the bar."),
            ("lblQuote", "Label", "Displays the message at 22sp, inside curly quotation marks. It has no fixed height either, so a long message wraps onto more lines and the card grows with it."),
            ("spOne, btnNewQuote", "VerticalArrangement, Button", "A 16dp gap, then a full-width teal button, 56dp tall, that asks for a new message. It sits under the quote card, where a thumb expects it after reading. The cost is that it moves: a long quote makes the card taller and pushes the button down, and a short one pulls it back up."),
            ("lblIntro", "Label", "\"Take a breath. You are not alone.\" in slate, under the button after a 16dp gap (spTwo)."),
            ("TinyDB1, Notifier1", "TinyDB, Notifier", "Present on the screen but not used by any block."),
        ],
        "blocks": [
            "Global variable globalQuotes holds a list of 12 messages.",
            "When the screen opens, set lblQuote.Text to a random item from globalQuotes, joined between curly quotation marks.",
            "When btnNewQuote is clicked, do the same thing again.",
            "btnBack closes the screen.",
        ],
        "why": "A list plus a random pick means you can add more messages without changing any logic. The messages were written to recognise the person's worth without pretending pain isn't real. The same message can come up twice in a row, because the pick is random. The button sits under the card and moves with it. The card has no fixed height because the messages are different lengths, and a fixed box would either cut the long ones or leave dead space around the short ones.",
    },
    {
        "id": "Screen3", "name": "My Reflection Journal",
        "purpose": "A private place to write and keep reflections on the phone.",
        "components": [
            ("lblHeading", "Label", "\"What is on your heart today?\" at 18sp. This is the one heading on the screen."),
            ("vcInput, spTInput, haInput, spLInput, spRInput, spBInput", "VerticalArrangement, HorizontalArrangement", "The bordered input card. vcInput is 176dp tall and uses input_plain.png, a white rounded picture with a grey-blue border, as its Image."),
            ("txtReflection", "TextBox", "Where the user types. Multi-line, 160dp tall, with the hint \"Write your reflection here...\". It sits inside the card with 12dp at each side."),
            ("btnSave", "Button", "\"Save Reflection\", a full-width teal button, 56dp tall."),
            ("lblStatus", "Label", "Gives feedback after saving, in teal."),
            ("lblPrivacy", "Label", "The footnote \"Your reflections stay on this device.\" in slate at 14sp."),
            ("lblPast, vcList, spTList, haList, spLList, spRList, spBList, lvEntries", "Label, VerticalArrangement, HorizontalArrangement, ListView", "lblPast is the small heading over the saved list. The list sits inside a bordered card (vcList uses list_card_160.png). lvEntries is the ListView, 144dp tall."),
            ("TinyDB1", "TinyDB", "Phone-only storage. Nothing leaves the device."),
            ("Notifier1", "Notifier", "On the screen, not used by a block."),
        ],
        "blocks": [
            "Global variable globalEntries holds the saved list.",
            "A procedure named refreshEntries sets lvEntries.Elements to globalEntries. Then it checks: if the list has length 0, lblPast says \"Nothing saved yet.\" and lvEntries is hidden. Otherwise lblPast says \"Saved reflections\" and lvEntries is shown.",
            "On screen open: set globalEntries to TinyDB1.GetValue with the tag \"reflections\" (an empty list if nothing is saved yet), then call refreshEntries.",
            "On btnSave click: if the text is empty after trimming spaces, lblStatus says \"Write a few words first.\" Otherwise add the text to globalEntries, call TinyDB1.StoreValue to save the whole list, clear the box, show \"Saved on this phone. Thank you for being honest with yourself.\", and call refreshEntries.",
        ],
        "why": "TinyDB keeps data on the device, which is how the brief's privacy rule is met. The footnote says so in plain words. Trimming spaces stops blank entries. The procedure exists so that the empty message and the list are handled in one place and used twice, once when the screen opens and once after a save. Without it, the screen would show an empty white box on first use and look broken. The input is on a card with a border because a plain white box on a cream page nearly disappears.",
    },
    {
        "id": "Screen4", "name": "Hope Gallery",
        "purpose": "Browse hopeful artwork with a caption for each piece.",
        "components": [
            ("imgGallery", "Image", "Shows the current picture, 320dp tall, full width."),
            ("lblDescription", "Label", "Shows the caption. It is 48dp tall, enough for two lines."),
            ("lblCounter", "Label", "Shows the position, like 1 / 5, in purple."),
            ("haNav, spNav", "HorizontalArrangement", "Puts the two buttons side by side with a 16dp gap."),
            ("btnPrevious, btnNext", "Button", "Move through the pictures. Each is 48dp tall and uses pill_lavender.png as a rounded image background, with purple text and an arrow."),
        ],
        "blocks": [
            "Three globals: globalImages (file names), globalCaptions (text) and globalIndex (starts at 1). The two lists have five items each so the same index works for both.",
            "A procedure named showItem sets the picture and caption from the current index.",
            "showItem also updates lblCounter with the index and the list length.",
            "The screen calls showItem when it opens.",
            "Next: if the index is less than the list length, add 1. Otherwise go back to 1. Then run showItem.",
            "Previous: if the index is greater than 1, subtract 1. Otherwise jump to the last item. Then run showItem.",
        ],
        "why": "Wrapping around at both ends means the buttons never get stuck. If you add a picture, add its caption in the same position, or the two lists will drift apart. The counter tells the user where they are. The picture comes first on the screen because the picture is the point.",
    },
    {
        "id": "Screen5", "name": "Creative Calm",
        "purpose": "A slow, gentle mini-game. Water and sunlight help a flower grow. Each new seed grows a different flower.",
        "components": [
            ("imgPlant", "Image", "Shows the flower at its current stage, 320dp tall. The picture file is named plant<species>_<stage>.png, for example plantrose_2.png."),
            ("lblProgress", "Label", "Shows \"A new seed, ready to grow.\", then \"Growth: n of 8\", then \"Your <species> bloomed!\" at the end."),
            ("btnWater", "Button", "A full-width teal button, 56dp tall. Gives water (+1)."),
            ("haExtra, spXM", "HorizontalArrangement", "Puts the two smaller buttons side by side."),
            ("btnGrow", "Button", "\"Give sunlight\", on pill_butter.png (+2)."),
            ("btnReset", "Button", "\"New seed\", on pill_lavender.png. Starts over with the next flower."),
            ("TinyDB1", "TinyDB", "Stores one number under the tag lastSpecies: the position of the flower shown last. This is the screen's only use of storage."),
        ],
        "blocks": [
            "Global waterLevel starts at 0. It is how much care the plant has had, from 0 to 8.",
            "Global speciesList holds five names in order: rose, sunflower, tulip, lavender, bluebell.",
            "Global speciesIndex is the position in that list of the current flower, from 1 to 5. Global stage is the growth stage, from 0 to 3.",
            "Procedure pickSpecies: read the number saved under lastSpecies (0 if nothing is saved). If it is less than 1, this is the first ever seed, so pick a random position from 1 to 5. Otherwise, if it has reached 5, wrap to 1. Otherwise add 1. Then save the new position under lastSpecies.",
            "Procedure refreshPlant: an if/then chain turns waterLevel into stage (below 1 gives 0, below 3 gives 1, below 6 gives 2, otherwise 3). Then it sets the picture by joining \"plant\", the species name picked from speciesList by speciesIndex, \"_\", the stage and \".png\". Then a second if/then sets the label: 0 gives the seed line, 8 or more gives \"Your <species> bloomed!\", anything else gives \"Growth: n of 8\".",
            "When the screen opens: set waterLevel to 0, call pickSpecies, call refreshPlant.",
            "Water adds 1 if waterLevel is below 8. Sunlight adds 2, or sets it to 8 if there is not room for 2. Each then calls refreshPlant.",
            "New seed sets waterLevel to 0, calls pickSpecies, then refreshPlant.",
        ],
        "why": "There is no timer, score or losing. The point is to slow down. A different flower each time keeps the game from feeling like the same thing repeated, and it ties to the theme: every flower is different and takes its own time. The species list is a cycle and not a random pick for two reasons. A random pick can give the same flower twice in a row, and then New seed looks like it did nothing. And with the position saved under lastSpecies, the cycle carries on after the user leaves and comes back, instead of starting over. Only the very first seed on a phone is random, because there is nothing saved yet. Because the screen also calls pickSpecies when it opens, going back to Home and returning shows the next flower too. The picture name is built by joining text, so adding a sixth flower means four new pictures, one new name in speciesList, and a change to the number 5 in the wrap check.",
    },
    {
        "id": "Screen6", "name": "Find Support",
        "purpose": "Helps the user reach a trusted person, and says clearly what the app is not.",
        "components": [
            ("btnFamily, btnTeacher, btnCounselor", "Button", "Three whole-card buttons, 88dp tall, on btn_mint, btn_lavender and btn_butter pictures: \"Trusted Family Member\", \"Teacher or Adviser\" and \"School Counselor\"."),
            ("spC1, spC2, spThree, spFour", "VerticalArrangement", "The gaps between the cards and the text under them."),
            ("lblSupportMessage", "Label", "A warm line: \"You do not have to face hard things alone. Choose someone you trust.\""),
            ("lblNotice", "Label", "The footnote. It says HOPE SPACE is not therapy or emergency care, and to tell a trusted adult or call the local emergency number if someone is in danger. It is dark navy at 14sp, centred, and about three lines long."),
            ("PhoneCall1", "PhoneCall", "Opens the phone dialer."),
            ("Notifier1", "Notifier", "Shows a message when a contact isn't set."),
        ],
        "blocks": [
            "Three globals, familyNumber, teacherNumber and counselorNumber, start empty on purpose.",
            "Each button checks if its number is empty. If so, a dialog titled \"Contact not set\" says the school hasn't added the contact yet. If not, it sets PhoneCall1.PhoneNumber and calls MakePhoneCall, which opens the dialer.",
        ],
        "why": "The brief says to use verified school contacts. No real numbers were invented, so the three contacts are placeholders until the school gives verified ones. The notice is plain text under the cards, in full-strength ink and not in a pale colour, so it can be read and not missed. It is a footnote and not a big box so that the cards stay the main thing on the screen, but it is still on the screen itself. Once the school gives you verified numbers, type them into the three global text blocks and rebuild.",
    },
]

DESIGN = [
    ("Why only 64dp of top chrome", "Chrome is everything above the real content. On screens 2 to 6 it is an 8dp top gap, the 48dp bar and an 8dp gap, which is 64dp (60dp on the Journal). A small Android phone is about 640dp tall, so that is about a tenth of the screen. The rest is for what the user came to do. Putting Back and the brand on one row keeps the main button above the fold. Most screens have no heading at all, because the bar already names the screen. The Journal keeps one heading, a question, because it invites the writing."),
    ("Why whole-card buttons", "On Home and Find Support, the coloured card is the button. The user sees one object and taps that object, so what looks tappable is what is tappable. There is no label laid over a picture that might not respond. A Button's Image can be a picture with rounded corners and a border, and the Button's own background is made transparent. App Inventor cannot round a corner by itself, so the picture does it."),
    ("Why 48dp touch targets", "Fingers are about 9 to 10mm wide, and 48dp is the usual minimum for a target on Android. Back is 88 by 48dp, the pill buttons are 48dp tall, the teal buttons are 56dp, the Home cards 72dp and the support cards 88dp. Anything shorter is easy to miss, and a missed tap is more frustrating for someone already having a hard day."),
    ("Why 16dp side margins", "Text and cards that touch the screen edge feel cramped, and on some phones the edge curves away. 16dp keeps everything clear of it and is the same on every screen, so the app looks like one thing. The margin is made by two narrow spacer arrangements, because App Inventor has no margin setting."),
    ("Why contrast matters, and the two numbers", "Contrast is the difference in brightness between text and what is behind it. Text should be at least 4.5 to 1. In this app the lowest text pair is teal on the cream page at about 4.9 to 1, and most are far higher, such as navy on cream at about 13 to 1. Borders on cards, buttons and inputs are different: they only have to be seen, and the usual target is 3 to 1 against the page. The borders measure from about 3.0 to 3.5 to 1 against the cream. That is why the white input boxes have a visible edge and do not fade into the page."),
    ("Why spacing and size are used for hierarchy", "A Button's text has one weight, so the app shows importance with size and colour instead. One teal button per screen is the main action. Secondary actions are quieter lavender or butter pills. The brand is 28sp on Home, quotes are 22sp, buttons 18sp, body text 16sp and footnotes 14sp. Space inside a group is 8dp and space between groups is 16 to 24dp, so related things look related."),
    ("Why the palette is soft", "The page is warm cream (#FFF8EE). Cards are mint (#DDF1E8), lavender (#E8E2F6), butter (#FBEEC9) and rose (#FAE4E6). Main buttons are teal (#1E7A6E) with white text. Body text is dark navy (#1F2B47) and quieter text is slate (#55627A). The mood is calm, and the choices were still checked for contrast so calm does not mean hard to read."),
]

ASSETS = [
    ("btn_mint.png, btn_lavender.png, btn_butter.png, btn_rose.png", "Whole-card buttons on Home and Find Support. Rounded, tinted, bordered, with a chevron on the right."),
    ("btn_back.png", "The lavender pill behind the Back button on screens 2 to 6."),
    ("pill_lavender.png, pill_butter.png", "Secondary buttons: Previous, Next, New seed, Give sunlight."),
    ("input_plain.png", "A white rounded card with a grey-blue border for the Journal text box."),
    ("list_card_160.png", "The same white bordered card, 160dp tall, for the saved reflections list."),
    ("card_mint.png", "The soft mint card behind the quote on Daily Encouragement."),
    ("gallery1.png to gallery5.png", "The five pieces of artwork on Hope Gallery."),
    ("plant<species>_<stage>.png", "The 20 flower pictures: five species (rose, sunflower, tulip, lavender, bluebell) by four growth stages (0 to 3). For example plantsunflower_3.png."),
]

TOOLS = [
    ("tools/make_art.py", "Draws every picture in assets/."),
    ("tools/species.py", "Lists the five species and the number of stages, and builds the 20 plant file names, so the art script and the project script agree."),
    ("tools/make_project.py", "Writes the Screen files."),
    ("tools/scan.py", "Checks the Screen files and assets for problems."),
    ("tools/build_aia.py", "Zips everything into HopeSpace.aia."),
    ("tools/make_study_guide.py", "Writes this guide and docs/CODEBASE_GUIDE.md."),
]

LIMITS = [
    "The layout was checked by script (sizes, names, files and contrast), looked at in a rough preview, and reviewed. It has not been run on a real phone or in App Inventor's Companion yet.",
    "The preview is not App Inventor. How text wraps, how tall a Label grows and how a ListView draws its rows can differ on a real device.",
    "Checking contrast and sizes by script shows the numbers are right. It does not show that the screen feels right.",
    "The Find Support contacts are placeholders. They are empty on purpose and need verified numbers from the school.",
    "Individual ratings come from your group leaders. Nothing here decides them.",
]

DEVICE_CHECKS = [
    "Daily Encouragement: the quote label wraps and the card grows with it at 2, 3 and 4 lines, the text never touches the card edge, and the New Encouragement button under the card moves down and up with the card height without being pushed off the screen.",
    "Journal: the top bar and the heading under it look right, and the heading stays on one line.",
    "Journal: the TextBox sits cleanly on its card, and the hint text is readable.",
    "Back button: the text is centred in its pill on all five screens that have one.",
    "Home and Find Support: the label text and the chevron on the card buttons do not collide, including with the longest label.",
    "Creative Calm: every New seed gives a different flower, and the cycle carries on after leaving and re-entering the screen.",
    "Creative Calm: all 20 flower pictures show, at all four stages.",
    "Hope Gallery: the longest caption fits in its 48dp label without being cut off.",
    "Alignment: left edges, the centred notice on Find Support and the card padding look right.",
    "Large system font size: turn the phone's font size up and check that nothing is cut off or overlaps.",
    "Find Support: the three contacts are still empty, and tapping a card shows the \"Contact not set\" message.",
]

QA = [
    ("Why MIT App Inventor and not another tool?", "The brief asks for it. It is block-based, so the logic is visible and easy to explain."),
    ("Where does the journal data go?", "Into TinyDB on the phone. The app has no internet component, so nothing is sent anywhere. Journal entries are never shown on any shared screen."),
    ("What happens if the user taps Find Support with no number set?", "A dialog says the school hasn't added the contact yet. The app never dials a made-up number."),
    ("How do the two gallery lists stay in step?", "They share one index. Both lists have five items, so item 3 is always the same picture and caption pair."),
    ("How does the plant change?", "refreshPlant uses an if/then chain on waterLevel (below 1, below 3, below 6) to set a stage from 0 to 3. It then builds the picture name from the species and the stage."),
    ("Why does a different flower grow each time?", "pickSpecies moves one step along speciesList, which has five names, and saves the position in TinyDB under lastSpecies. After the fifth it goes back to the first."),
    ("Why a cycle and not a random pick?", "A random pick can give the same flower twice in a row, which makes New seed look broken. A cycle always changes, and because the position is saved it keeps going after the user leaves and returns. Only the first seed on a phone is random."),
    ("Does going back to Home and returning to Creative Calm change the flower?", "Yes. The screen calls pickSpecies when it opens, so it also moves to the next flower, and the growth starts again from 0."),
    ("Why does Creative Calm have a TinyDB1 at all?", "It needs to remember one number between visits. All the screens' TinyDB1 components share one store, and each value has its own tag, such as lastSpecies or reflections, so they do not clash."),
    ("How does the app reflect Beauty in Brokenness?", "The gallery's mended gold bowl and flower in a crack, the messages that don't hide pain, and the flowers that need time."),
    ("Is this therapy?", "No. Find Support says so on screen and points users to trusted adults and qualified professionals."),
    ("Why is the New Encouragement button under the quote and not above it?", "It sits under the card where a thumb expects it: the user reads the message, then taps for the next one. The cost is that the button moves. A short quote leaves it higher on the screen and a long quote pushes it lower, so it is not always in exactly the same spot."),
    ("Why is the top bar so small?", "So the useful part of the screen starts high. The bar is 48dp and the gaps around it add up to 64dp, about a tenth of a small phone's height. Back and the screen's name share one row."),
    ("Why are the buttons pictures?", "App Inventor cannot round corners or draw borders on a Button. A Button can show an Image, so a picture with rounded, bordered corners is used, with the button's own background made transparent."),
    ("Why do the input boxes sit on cards?", "A plain TextBox on the cream page has no clear edge. The card gives it a border that measures about 3 to 1 against the page, so it can be seen."),
    ("Why do the lists sit on cards too?", "The same reason: a ListView has no border of its own. The card gives it an edge and keeps the list off the screen edge."),
    ("Is the text readable?", "Every text and background pair used was checked by script. All are at least 4.5 to 1, the usual accessibility target for normal text. The lowest pair is teal on the cream page at about 4.9 to 1. Borders are about 3 to 1 or a little more. Placeholder hint text inside the text boxes was not part of that check."),
    ("What did you not test?", "The layout has been checked by script, looked at in a rough preview and reviewed. It has not been run on a real phone. Spacing, text wrapping, large font sizes and the tap feel are untested. The device checklist at the end of this guide lists what to look at."),
    ("Could you add a sixth flower?", "Yes, in four steps: draw four pictures named plant<name>_0 to _3, put the name in speciesList, change the wrap check from 5 to 6, and rebuild. The art script and species.py hold the list of species for the drawings."),
]

GLOSSARY = [
    ("Designer", "The App Inventor view where you drag components onto a screen."),
    ("Blocks", "The puzzle-piece view where you build behaviour."),
    ("Component", "A thing on the screen or in the app, like a Button or a Label."),
    ("Event", "Something that happens, like a button being clicked. Blocks inside it run when it happens."),
    ("Global variable", "A named value every block on a screen can use."),
    ("Procedure", "A named group of blocks you can run from several places, like refreshEntries or pickSpecies."),
    ("TinyDB", "A small on-phone storage component. Data stays on the device."),
    ("Tag", "The name a value is saved under in TinyDB, such as reflections or lastSpecies."),
    ("List", "An ordered collection. Items are numbered from 1."),
    ("Species cycle", "Moving to the next name in a list each time, and going back to the first after the last."),
    ("Arrangement", "A component that holds other components, like a VerticalArrangement. Spacers are arrangements with a set size."),
    ("Chrome", "The parts of a screen that are not the content: the top gap, the bar and the gaps around it."),
    ("dp", "Density-independent pixel. A size unit that looks about the same on different phones."),
    ("sp", "A text size unit. It follows the phone's font size setting."),
    ("Touch target", "The area a finger can tap to use a control."),
    ("Contrast ratio", "How different two colours are in brightness. 4.5 to 1 is the usual minimum for text, and 3 to 1 for borders and shapes."),
    (".aia", "The file App Inventor exports and imports. It's a zip of all screens and images."),
]

PREREQS = [
    "A Google account, or an MIT App Inventor account, to sign in at ai2.appinventor.mit.edu.",
    "A modern browser (Chrome, Edge or Firefox).",
    "To try the app on a phone: an Android phone with the MIT AI2 Companion app, on the same Wi-Fi as your computer. An emulator also works.",
    "Python 3 on the computer only if you want to rebuild the files from the scripts in tools/.",
    "Nothing else. The images are already included.",
]


def md():
    out = ["# Codebase guide", "",
           "HOPE SPACE is an MIT App Inventor project. Each screen is two files: a `.scm` for how it looks and a `.bky` for how it behaves. This guide walks through each one so you can rebuild or change it by hand.", "",
           "## Before you start", ""]
    out += ["- " + p for p in PREREQS]
    out += ["", "## How to open it", "",
            "1. Go to ai2.appinventor.mit.edu and sign in.",
            "2. Choose Projects, then Import project (.aia) from my computer.",
            "3. Pick `HopeSpace.aia`.",
            "4. Connect a phone or emulator from the Connect menu to try it.", "",
            "## How the files fit together", "",
            "- `src/appinventor/ai_student/HopeSpace/ScreenN.scm`: layout and components (JSON).",
            "- `src/appinventor/ai_student/HopeSpace/ScreenN.bky`: blocks (XML).",
            "- `assets/`: the artwork, the flower pictures and the rounded card and button backgrounds.", ""]
    out += ["## Scripts in tools/", ""]
    out += ["- `%s`: %s" % t for t in TOOLS]
    out += ["", "## Assets", ""]
    out += ["- `%s`: %s" % a for a in ASSETS]
    out += ["", "## Design choices", ""]
    out += ["- **%s.** %s" % d for d in DESIGN]
    out += ["", "## Layout every screen shares", "", "Listed once here and left out of the screen sections below, except where a screen does something different. Every screen from 2 to 6 has the shared bar. Home has the page frame only.", ""]
    out += ["- `%s` (%s): %s" % c for c in SHARED]
    out += [""]
    for s in SCREENS:
        out += ["## %s: %s" % (s["id"], s["name"]), "", s["purpose"], "", "**Components**", ""]
        out += ["- `%s` (%s): %s" % c for c in s["components"]]
        out += ["", "**Blocks**", ""]
        out += ["- " + b for b in s["blocks"]]
        out += ["", "**Why it is built this way.** " + s["why"], ""]
    out += ["## What has and has not been checked", ""]
    out += ["- " + l for l in LIMITS]
    out += ["", "## Device test checklist", ""]
    out += ["- [ ] " + l for l in DEVICE_CHECKS]
    out += [""]
    return "\n".join(out)


def style(doc):
    st = doc.styles["Normal"]
    st.font.name = "Calibri"
    st.font.size = Pt(11)
    for n, size in (("Heading 1", 20), ("Heading 2", 15), ("Heading 3", 12)):
        h = doc.styles[n]
        h.font.name = "Calibri"
        h.font.size = Pt(size)
        h.font.color.rgb = RGBColor(0x7A, 0x4E, 0x8C)


def table(doc, rows, header):
    t = doc.add_table(rows=1, cols=len(header))
    t.style = "Light Grid Accent 1"
    for i, h in enumerate(header):
        t.rows[0].cells[i].text = h
    for r in rows:
        cells = t.add_row().cells
        for i, v in enumerate(r):
            cells[i].text = v
    doc.add_paragraph()


def word():
    d = Document()
    style(d)
    t = d.add_heading("HOPE SPACE: Study Guide", 0)
    t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p = d.add_paragraph("Grade 12 Theology 4  •  Kagandahang Loob and Beauty in Brokenness")
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER

    d.add_heading("1. What this app is", 1)
    d.add_paragraph("HOPE SPACE is a mobile app made in MIT App Inventor. It gives young people a calm place to read encouragement, write privately, look at hopeful art, slow down with a small game, and find a trusted person to reach out to. It is not therapy and it says so.")
    d.add_paragraph("It has one Home screen, the five feature screens from the project brief, so six screens in all. Of the special features the rubric lists, Creative Calm is the stress-relief game and Hope Gallery is the virtual art gallery.")

    d.add_heading("2. How it meets the rubric", 1)
    table(d, [
        ("Content (30)", "Messages, gallery captions and the flower game all point to hope, compassion and seeing beauty in difficult moments."),
        ("Special Features (40)", "Two of the special features the deck lists are in the app: a positive stress-relief game (Creative Calm, with five flowers) and a virtual art gallery (Hope Gallery). The other special features on the deck's list were taken out on the client's instruction, so the app does not claim them."),
        ("Individual Rating (20)", "Decided by your group leaders. Use sections 5 and 8 to prepare your own part."),
        ("Overall Appeal (10)", "One calm colour palette, a slim top bar, large readable text that passes a contrast check, whole-card buttons with visible borders, and a Back button in the same place on every feature screen."),
    ], ("Rubric area", "Where to find it"))

    d.add_heading("3. Before you begin", 1)
    for p_ in PREREQS:
        d.add_paragraph(p_, style="List Bullet")
    d.add_heading("Opening the project", 2)
    for step in ("Go to ai2.appinventor.mit.edu and sign in.", "Choose Projects, then Import project (.aia) from my computer.", "Pick HopeSpace.aia.", "Use Connect to link a phone or emulator and try each screen."):
        d.add_paragraph(step, style="List Number")

    d.add_heading("4. How the design works", 1)
    d.add_paragraph("You may be asked why the app looks the way it does. These are the reasons, in plain words.")
    for title, text in DESIGN:
        d.add_heading(title, 3)
        d.add_paragraph(text)

    d.add_heading("5. Screen by screen", 1)
    d.add_heading("Layout every screen shares", 2)
    d.add_paragraph("Each screen is built from the same pieces. They are listed once here and left out of the tables below, except where a screen does something different. Screens 2 to 6 have the slim bar. Home has the page frame only.")
    table(d, SHARED, ("Name", "Type", "What it does"))
    for s in SCREENS:
        d.add_heading("%s: %s" % (s["id"], s["name"]), 2)
        d.add_paragraph(s["purpose"])
        d.add_heading("Components (Designer)", 3)
        table(d, s["components"], ("Name", "Type", "What it does"))
        d.add_heading("Blocks (logic)", 3)
        for b in s["blocks"]:
            d.add_paragraph(b, style="List Bullet")
        d.add_heading("Why it works this way", 3)
        d.add_paragraph(s["why"])

    d.add_heading("6. Pictures and scripts", 1)
    d.add_heading("Pictures in assets/", 2)
    table(d, ASSETS, ("File", "Used for"))
    d.add_heading("Scripts in tools/", 2)
    table(d, TOOLS, ("Script", "What it does"))

    d.add_heading("7. Privacy and safety", 1)
    for line in ("Journal entries are stored with TinyDB on the phone. The app has no web or cloud component. The journal is private and is never shown on a shared screen.",
                 "Find Support carries a notice that the app is not therapy or emergency care.",
                 "No phone numbers were invented. The three contacts are placeholders until the school gives verified ones.",
                 "There is no shared screen and nowhere to post. Nothing a user writes is shown to anyone else."):
        d.add_paragraph(line, style="List Bullet")

    d.add_heading("8. Questions you may be asked", 1)
    d.add_paragraph("Practise answering these in your own words. If you can explain it without looking, you understand it.")
    for q, a in QA:
        d.add_paragraph(q, style="List Number").runs[0].bold = True
        d.add_paragraph(a)

    d.add_heading("9. Glossary", 1)
    table(d, GLOSSARY, ("Term", "Meaning"))

    d.add_heading("10. What has and has not been checked", 1)
    for line in LIMITS:
        d.add_paragraph(line, style="List Bullet")
    d.add_heading("Device test checklist", 2)
    d.add_paragraph("Do these on a real phone before you present. Tick each one only when you have seen it yourself.")
    for line in DEVICE_CHECKS:
        d.add_paragraph("[  ] " + line)

    d.add_heading("11. Before you present", 1)
    for line in ("Import the .aia and click through all six screens.",
                 "Work through the device test checklist in section 10.",
                 "Add the verified school contacts on Find Support.",
                 "Replace the placeholder artwork with your own if you'd like. Keep each caption in the same position as its picture.",
                 "Read the Blocks section for each screen out loud until it feels natural."):
        d.add_paragraph(line, style="List Bullet")

    path = os.path.join(DOCS, "HopeSpace_Study_Guide.docx")
    d.save(path)
    return path


def main():
    os.makedirs(DOCS, exist_ok=True)
    with open(os.path.join(DOCS, "CODEBASE_GUIDE.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(md())
    print(word())


if __name__ == "__main__":
    main()
