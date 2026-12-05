import os
from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
DOCS = os.path.join(ROOT, "docs")

SCREENS = [
    {
        "id": "Screen1", "name": "Home",
        "purpose": "The main menu. Everything starts here, and every other screen has a way back to it.",
        "components": [
            ("haHeader, lblBrand, lblSub", "HorizontalArrangement, Label", "The white header card with the app name and \"You are not alone\"."),
            ("lblHeading", "Label", "\"Choose what you need today.\""),
            ("vcEncouragement, vcJournal, vcGallery, vcCalm, vcSupport", "VerticalArrangement", "One soft coloured card per feature. Its background is a rounded picture from assets/."),
            ("btnEncouragement, btnJournal, btnGallery, btnCalm, btnSupport", "Button", "The tappable title inside each card, with a transparent background."),
            ("btnBoard, btnNotepad, btnJar", "Button", "Three smaller cards for the special features the rubric lists."),
        ],
        "blocks": [
            "Each button has a Click event with one block: open another screen, using the screen's name as text (Screen2 to Screen9).",
        ],
        "why": "Opening screens by name is the simplest navigation App Inventor has. A typo in the name is the most common reason a button seems to do nothing.",
    },
    {
        "id": "Screen2", "name": "Daily Encouragement",
        "purpose": "Shows one kind message at a time. The user can ask for another.",
        "components": [
            ("lblQuote", "Label", "Displays the message."),
            ("btnNewQuote", "Button", "Asks for a new message."),
            ("btnBack", "Button", "Returns to Home."),
        ],
        "blocks": [
            "Global variable globalQuotes holds a list of 12 messages.",
            "When the screen opens, set lblQuote.Text to a random item from globalQuotes.",
            "When btnNewQuote is clicked, do the same thing again.",
            "btnBack closes the screen.",
        ],
        "why": "A list plus a random pick means you can add more messages without changing any logic. The messages were written to recognise the person's worth without pretending pain isn't real.",
    },
    {
        "id": "Screen3", "name": "My Reflection Journal",
        "purpose": "A private place to write and keep reflections on the phone.",
        "components": [
            ("txtReflection", "TextBox", "Where the user types. Multi-line."),
            ("btnSave", "Button", "Saves the reflection."),
            ("lblStatus", "Label", "Gives feedback after saving."),
            ("lvEntries", "ListView", "Shows saved reflections."),
            ("TinyDB1", "TinyDB", "Phone-only storage. Nothing leaves the device."),
        ],
        "blocks": [
            "Global variable globalEntries holds the saved list.",
            "On screen open: read the list from TinyDB1 using the tag \"reflections\" (an empty list if nothing is saved yet), then show it in lvEntries.",
            "On btnSave click: if the text is empty after trimming spaces, ask the user to write something. Otherwise add the text to globalEntries, call TinyDB1.StoreValue to save the whole list, clear the box, show a thank-you, and refresh lvEntries.",
        ],
        "why": "TinyDB keeps data on the device, which is how the brief's privacy rule is met. The screen says so in plain words. Trimming spaces stops blank entries.",
    },
    {
        "id": "Screen4", "name": "Hope Gallery",
        "purpose": "Browse hopeful artwork with a caption for each piece.",
        "components": [
            ("imgGallery", "Image", "Shows the current picture."),
            ("lblDescription", "Label", "Shows the caption."),
            ("btnPrevious, btnNext", "Button", "Move through the pictures."),
            ("lblCounter", "Label", "Shows the position, like 1 / 5."),
            ("btnBack", "Button", "Returns to Home."),
        ],
        "blocks": [
            "Three globals: globalImages (file names), globalCaptions (text) and globalIndex (starts at 1). The two lists have five items each so the same index works for both.",
            "A procedure named showItem sets the picture and caption from the current index.",
            "showItem also updates lblCounter with the index and the list length.",
            "Next: if the index is less than the list length, add 1. Otherwise go back to 1. Then run showItem.",
            "Previous: if the index is greater than 1, subtract 1. Otherwise jump to the last item. Then run showItem.",
        ],
        "why": "Wrapping around at both ends means the buttons never get stuck. If you add a picture, add its caption in the same position, or the two lists will drift apart.",
    },
    {
        "id": "Screen5", "name": "Creative Calm",
        "purpose": "A slow, gentle mini-game. Water and sunlight help a small plant grow.",
        "components": [
            ("imgPlant", "Image", "Shows the plant at its current stage."),
            ("lblProgress", "Label", "Shows \"Growth: n of 8\" and a closing message."),
            ("btnWater, btnGrow", "Button", "Give water (+1) or sunlight (+2)."),
            ("btnReset", "Button", "Starts over with a new seed."),
        ],
        "blocks": [
            "Global variable waterLevel starts at 0.",
            "A procedure named refreshPlant updates the label and chooses the picture with an if/then chain: below 1 is the seed, below 3 is a sprout, below 6 is a young plant, otherwise a bloom. At 8 the label says it bloomed.",
            "Water adds 1 and Grow adds 2, both capped at 8, then call refreshPlant.",
            "Reset sets waterLevel back to 0 and calls refreshPlant.",
        ],
        "why": "There is no timer, score or losing. The point is to slow down. The capped growth and the closing line, \"Beautiful things take time\", tie the game back to the theology theme.",
    },
    {
        "id": "Screen6", "name": "Find Support",
        "purpose": "Helps the user reach a trusted person, and says clearly what the app is not.",
        "components": [
            ("lblSupportMessage", "Label", "A caring message."),
            ("btnFamily, btnTeacher, btnCounselor", "Button", "Call a trusted person."),
            ("lblNotice", "Label", "States the app is not therapy or emergency care."),
            ("PhoneCall1", "PhoneCall", "Opens the phone dialer."),
            ("Notifier1", "Notifier", "Shows a message when a contact isn't set."),
        ],
        "blocks": [
            "Three globals, familyNumber, teacherNumber and counselorNumber, start empty on purpose.",
            "Each button checks if its number is empty. If so, a dialog says the school hasn't added the contact yet. If not, it sets PhoneCall1.PhoneNumber and calls MakePhoneCall, which opens the dialer.",
        ],
        "why": "The brief says to use verified school contacts. No real numbers were invented. Once the school gives you verified numbers, type them into the three global text blocks and rebuild.",
    },
    {
        "id": "Screen7", "name": "Sharing Board",
        "purpose": "Special feature: a board of encouraging messages.",
        "components": [
            ("txtShare", "TextBox", "Message input."),
            ("btnPost", "Button", "Posts the message."),
            ("lvBoard", "ListView", "Shows posted messages."),
            ("lblRule", "Label", "Asks users not to post private or sensitive details."),
        ],
        "blocks": [
            "Works like the journal: load the \"board\" list from TinyDB1 on open, add a trimmed non-empty message on Post, save, clear and refresh.",
        ],
        "why": "This board is local to one phone. It is honest about that. A shared online board would need a server and moderation, which is outside what this project can do safely.",
    },
    {
        "id": "Screen8", "name": "Quote Notepad",
        "purpose": "Special feature: save quotes that inspire the user.",
        "components": [
            ("txtQuote, btnSaveQuote", "TextBox, Button", "Type and save a quote."),
            ("lvQuotes", "ListView", "Shows saved quotes."),
            ("lblPicked", "Label", "Shows the tapped quote in large text."),
        ],
        "blocks": [
            "Same save pattern with the tag \"quotes\".",
            "lvQuotes.AfterPicking sets lblPicked.Text to lvQuotes.Selection.",
        ],
        "why": "Re-using the same save pattern across screens makes the project easy to explain: load, add, store, refresh.",
    },
    {
        "id": "Screen9", "name": "Gratitude Jar",
        "purpose": "Our original feature: drop in things you're thankful for, pull one out on a hard day.",
        "components": [
            ("txtGrateful", "TextBox", "What the user is thankful for."),
            ("btnDrop, btnPull", "Button", "Add to the jar, or pull a random note."),
            ("lblJarCount, lblPulled", "Label", "The count and the pulled note."),
        ],
        "blocks": [
            "Load the \"jar\" list on open and show its length.",
            "Drop: add the trimmed note, store, update the count.",
            "Pull: if the jar is empty say so, otherwise show a random item.",
        ],
        "why": "It connects to Kagandahang Loob. Noticing the good in your own life is a way of seeing the goodness already there, even in hard seasons.",
    },
]

QA = [
    ("Why MIT App Inventor and not another tool?", "The brief asks for it. It is block-based, so the logic is visible and easy to explain."),
    ("Where does the journal data go?", "Into TinyDB on the phone. The app has no internet component, so nothing is sent anywhere."),
    ("What happens if the user taps Find Support with no number set?", "A dialog says the school hasn't added the contact yet. The app never dials a made-up number."),
    ("How do the two gallery lists stay in step?", "They share one index. Both lists have five items, so item 3 is always the same picture and caption pair."),
    ("How does the plant change?", "An if/then chain in refreshPlant compares waterLevel to 1, 3 and 6 and picks a picture."),
    ("How does the app reflect Beauty in Brokenness?", "The gallery's mended gold bowl and flower in a crack, the messages that don't hide pain, and the plant that needs time."),
    ("Is this therapy?", "No. Find Support says so on screen and points users to trusted adults and qualified professionals."),
    ("What did you not test?", "The files were checked with a script, but they have not been opened in App Inventor or run on a phone. Do that before you present."),
]

GLOSSARY = [
    ("Designer", "The App Inventor view where you drag components onto a screen."),
    ("Blocks", "The puzzle-piece view where you build behaviour."),
    ("Component", "A thing on the screen or in the app, like a Button or a Label."),
    ("Event", "Something that happens, like a button being clicked. Blocks inside it run when it happens."),
    ("Global variable", "A named value every block on a screen can use."),
    ("Procedure", "A named group of blocks you can run from several places."),
    ("TinyDB", "A small on-phone storage component. Data stays on the device."),
    ("List", "An ordered collection. Items are numbered from 1."),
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
            "- `assets/`: the artwork and plant pictures.",
            "- `tools/make_project.py`: writes the screen files. `tools/build_aia.py` zips them. `tools/scan.py` checks them.", ""]
    for s in SCREENS:
        out += ["## %s: %s" % (s["id"], s["name"]), "", s["purpose"], "", "**Components**", ""]
        out += ["- `%s` (%s): %s" % c for c in s["components"]]
        out += ["", "**Blocks**", ""]
        out += ["- " + b for b in s["blocks"]]
        out += ["", "**Why it is built this way.** " + s["why"], ""]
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
    d.add_paragraph("It has one Home screen, the five feature screens from the project brief, and three extra screens that cover the special features in the rubric.")

    d.add_heading("Design language", 2)
    d.add_paragraph("Warm cream background, a white header card on every screen, soft mint, lavender, butter and rose cards, teal for main buttons, lavender for secondary ones, and dark navy text. The rounded cards are small pictures in assets/ (card_*.png) used as the background of an arrangement. Every feature screen has the same header and a small Back button, so the app feels like one thing.")

    d.add_heading("2. How it meets the rubric", 1)
    table(d, [
        ("Content (30)", "Messages, gallery captions and the plant game all point to hope, compassion and seeing beauty in difficult moments."),
        ("Special Features (40)", "Sharing Board, positive stress-relief game (Creative Calm), virtual art gallery (Hope Gallery), Quote Notepad, and the original Gratitude Jar."),
        ("Individual Rating (20)", "Decided by your group leaders. Use section 6 to prepare your own part."),
        ("Overall Appeal (10)", "One consistent calm colour palette, large readable text, full-width buttons, a Back button on every screen."),
    ], ("Rubric area", "Where to find it"))

    d.add_heading("3. Before you begin", 1)
    for p_ in PREREQS:
        d.add_paragraph(p_, style="List Bullet")
    d.add_heading("Opening the project", 2)
    for step in ("Go to ai2.appinventor.mit.edu and sign in.", "Choose Projects, then Import project (.aia) from my computer.", "Pick HopeSpace.aia.", "Use Connect to link a phone or emulator and try each screen."):
        d.add_paragraph(step, style="List Number")

    d.add_heading("4. Screen by screen", 1)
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

    d.add_heading("5. Privacy and safety", 1)
    for line in ("Journal entries, board posts, quotes and jar notes are stored with TinyDB on the phone. The app has no web or cloud component.",
                 "Find Support carries a notice that the app is not therapy or emergency care.",
                 "No phone numbers were invented. Add verified school contacts before presenting.",
                 "The Sharing Board asks users not to post private or sensitive details."):
        d.add_paragraph(line, style="List Bullet")

    d.add_heading("6. Questions you may be asked", 1)
    d.add_paragraph("Practise answering these in your own words. If you can explain it without looking, you understand it.")
    for q, a in QA:
        d.add_paragraph(q, style="List Number").runs[0].bold = True
        d.add_paragraph(a)

    d.add_heading("7. Glossary", 1)
    table(d, GLOSSARY, ("Term", "Meaning"))

    d.add_heading("8. Before you present", 1)
    for line in ("Import the .aia and click through all nine screens.",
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
