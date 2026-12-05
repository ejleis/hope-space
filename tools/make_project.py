import json
import os
from xml.sax.saxutils import escape

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SRC = os.path.join(ROOT, "src")
PROJECT = "HopeSpace"

CREAM = "&HFFFFF8EE"
INK = "&HFF1F2B47"
SOFT = "&HFF6F8097"
WHITE = "&HFFFFFFFF"
TEAL = "&HFF2A9D8F"
PLUM = "&HFF7A63B5"
LAV = "&HFFE8E2F6"
NONE = "&H00FFFFFF"

_uuid = [1000]
_bid = [0]


def uid():
    _uuid[0] += 7
    return str(_uuid[0])


def bid():
    _bid[0] += 1
    return "b%d" % _bid[0]


def comp(kind, name, version, children=None, **props):
    c = {"$Name": name, "$Type": kind, "$Version": str(version)}
    for k, v in props.items():
        c[k] = str(v)
    c["Uuid"] = uid()
    if children is not None:
        c["$Components"] = children
    return c


def label(name, text, size=16, color=INK, bold=False, center=True, height=None):
    p = {"Text": text, "FontSize": size, "TextColor": color, "Width": "-2"}
    if bold:
        p["FontBold"] = "True"
    p["TextAlignment"] = "1" if center else "0"
    if height:
        p["Height"] = height
    return comp("Label", name, 5, **p)


def spacer(name, h=10):
    return comp("Label", name, 5, Text="", Height=h, Width="-2")


def hspace(name, w):
    return comp("Label", name, 5, Text="", Width=w)


def button(name, text, color=TEAL, size=17, fg=WHITE):
    return comp("Button", name, 6, Text=text, BackgroundColor=color, TextColor=fg,
                FontSize=size, FontBold="True", Shape="1", Width="-2", Height="56")


def back(name="btnBack"):
    return comp("HorizontalArrangement", "ha" + name, 4, children=[
        hspace("sp" + name, 18),
        comp("Button", name, 6, Text="‹  Back", BackgroundColor=LAV, TextColor=PLUM,
             FontSize=16, FontBold="True", Shape="1", Width="96", Height="44"),
    ], Width="-2", AlignHorizontal="1")


def header(sub):
    return comp("HorizontalArrangement", "haHeader", 4, children=[
        hspace("spHeaderL", 20),
        comp("VerticalArrangement", "vaHeaderText", 4, children=[
            spacer("spHeaderT", 8),
            label("lblBrand", "HOPE SPACE", 20, TEAL, True, False),
            label("lblSub", sub.upper(), 12, SOFT, True, False),
            spacer("spHeaderB", 8),
        ], Width="-2"),
    ], Width="-2", Image="card_white.png")


def heading(text, size=22):
    return label("lblHeading", text, size, INK, True)


def card(name, pic, children, align="3"):
    return comp("VerticalArrangement", name, 4, children=children, Width="-2",
                Image=pic, AlignHorizontal=align)


def menu_card(btn, title, sub, pic, y):
    return card("vc" + btn[3:], pic, [
        spacer("spA" + btn[3:], 6),
        comp("Button", btn, 6, Text=title, BackgroundColor=NONE, TextColor=INK, FontSize=19,
             FontBold="True", Width="-2", Height="40"),
        label("lblD" + btn[3:], sub, 13, SOFT),
        spacer("spB" + btn[3:], 10),
    ])


def box(name, hint, lines=True, height=130):
    p = {"Hint": hint, "Width": "-2", "BackgroundColor": NONE, "TextColor": INK, "FontSize": 16}
    if lines:
        p["MultiLine"] = "True"
        p["Height"] = height
    field = comp("TextBox", name, 6, **p)
    return comp("HorizontalArrangement", "ha" + name[3:], 4, children=[
        hspace("spL" + name[3:], 14), field, hspace("spR" + name[3:], 14),
    ], Width="-2", Image="card_input.png")


def listview(name, height=220):
    return comp("ListView", name, 9, Width="-2", Height=height, BackgroundColor=WHITE,
                TextColor=INK, TextSize=15)


def image(name, pic, height=280):
    return comp("Image", name, 5, Picture=pic, Width="-2", Height=height, ScalePictureToFit="True")


def vbox(name, children):
    return comp("VerticalArrangement", name, 4, children=children, Width="-2", AlignHorizontal="3")


def tools():
    return [comp("TinyDB", "TinyDB1", 1), comp("Notifier", "Notifier1", 6)]


def form(name, title, children, extra=None, main=False):
    p = {"$Name": name, "$Type": "Form", "$Version": "27", "AlignHorizontal": "3",
         "BackgroundColor": CREAM, "Scrollable": "True", "Sizing": "Responsive",
         "ShowListsAsJson": "True", "Title": title, "TitleVisible": "False", "ScreenOrientation": "portrait",
         "Uuid": "0", "$Components": children + (extra if extra is not None else tools())}
    if main:
        p["AppName"] = "Hope Space"
        p["Theme"] = "Classic"
        p["VersionName"] = "1.0"
        p["VersionCode"] = "1"
    return {"authURL": ["ai2.appinventor.mit.edu"], "YaVersion": "208", "Source": "Form", "Properties": p}


def scm(data):
    return "#|\n$JSON\n" + json.dumps(data, indent=1) + "\n|#"


def chain(stmts):
    if not stmts:
        return ""
    head = stmts[0]
    if len(stmts) == 1:
        return head
    tail = chain(stmts[1:])
    cut = head.rindex("</block>")
    return head[:cut] + "<next>" + tail + "</next></block>"


def txt(s):
    return '<block type="text" id="%s"><field name="TEXT">%s</field></block>' % (bid(), escape(s))


def num(n):
    return '<block type="math_number" id="%s"><field name="NUM">%s</field></block>' % (bid(), n)


def gget(name):
    return '<block type="lexical_variable_get" id="%s"><field name="VAR">global %s</field></block>' % (bid(), name)


def gset(name, value):
    return ('<block type="lexical_variable_set" id="%s"><field name="VAR">global %s</field>'
            '<value name="VALUE">%s</value></block>') % (bid(), name, value)


def gdecl(name, value, y):
    return ('<block type="global_declaration" id="%s" x="20" y="%d"><field name="NAME">%s</field>'
            '<value name="VALUE">%s</value></block>') % (bid(), y, name, value)


def mklist(items):
    inner = "".join('<value name="ADD%d">%s</value>' % (i, v) for i, v in enumerate(items))
    return '<block type="lists_create_with" id="%s"><mutation items="%d"></mutation>%s</block>' % (bid(), len(items), inner)


def getp(inst, kind, prop):
    return ('<block type="component_set_get" id="%s"><mutation component_type="%s" set_or_get="get" '
            'property_name="%s" is_generic="false" instance_name="%s"></mutation>'
            '<field name="COMPONENT_SELECTOR">%s</field><field name="PROP">%s</field></block>') % (bid(), kind, prop, inst, inst, prop)


def setp(inst, kind, prop, value):
    return ('<block type="component_set_get" id="%s"><mutation component_type="%s" set_or_get="set" '
            'property_name="%s" is_generic="false" instance_name="%s"></mutation>'
            '<field name="COMPONENT_SELECTOR">%s</field><field name="PROP">%s</field>'
            '<value name="VALUE">%s</value></block>') % (bid(), kind, prop, inst, inst, prop, value)


def call(inst, kind, method, *args):
    inner = "".join('<value name="ARG%d">%s</value>' % (i, a) for i, a in enumerate(args))
    return ('<block type="component_method" id="%s"><mutation component_type="%s" method_name="%s" '
            'is_generic="false" instance_name="%s"></mutation><field name="COMPONENT_SELECTOR">%s</field>%s</block>') % (
        bid(), kind, method, inst, inst, inner)


def event(inst, kind, name, body, y):
    return ('<block type="component_event" id="%s" x="20" y="%d"><mutation component_type="%s" '
            'is_generic="false" instance_name="%s" event_name="%s"></mutation>'
            '<field name="COMPONENT_SELECTOR">%s</field><statement name="DO">%s</statement></block>') % (
        bid(), y, kind, inst, name, inst, chain(body))


def opens(screen):
    return '<block type="controls_openAnotherScreen" id="%s"><value name="SCREEN">%s</value></block>' % (bid(), txt(screen))


def closes():
    return '<block type="controls_closeScreen" id="%s"></block>' % bid()


def add(a, b):
    return '<block type="math_add" id="%s"><mutation items="2"></mutation><value name="NUM0">%s</value><value name="NUM1">%s</value></block>' % (bid(), a, b)


def sub(a, b):
    return '<block type="math_subtract" id="%s"><value name="A">%s</value><value name="B">%s</value></block>' % (bid(), a, b)


def cmp_(op, a, b):
    return '<block type="math_compare" id="%s"><field name="OP">%s</field><value name="A">%s</value><value name="B">%s</value></block>' % (bid(), op, a, b)


def join(*parts):
    inner = "".join('<value name="ADD%d">%s</value>' % (i, p) for i, p in enumerate(parts))
    return '<block type="text_join" id="%s"><mutation items="%d"></mutation>%s</block>' % (bid(), len(parts), inner)


def blank(value):
    return '<block type="text_isEmpty" id="%s"><value name="VALUE">%s</value></block>' % (bid(), value)


def trim(value):
    return '<block type="text_trim" id="%s"><value name="TEXT">%s</value></block>' % (bid(), value)


def pick(lst, index):
    return '<block type="lists_select_item" id="%s"><value name="LIST">%s</value><value name="NUM">%s</value></block>' % (bid(), lst, index)


def rand_item(lst):
    return '<block type="lists_pick_random_item" id="%s"><value name="LIST">%s</value></block>' % (bid(), lst)


def length(lst):
    return '<block type="lists_length" id="%s"><value name="LIST">%s</value></block>' % (bid(), lst)


def append(lst, item):
    return '<block type="lists_add_items" id="%s"><mutation items="1"></mutation><value name="LIST">%s</value><value name="ITEM0">%s</value></block>' % (bid(), lst, item)


def if_(branches, other=None):
    n = len(branches)
    mut = '<mutation%s%s></mutation>' % (' elseif="%d"' % (n - 1) if n > 1 else "", ' else="1"' if other else "")
    inner = ""
    for i, (cond, body) in enumerate(branches):
        inner += '<value name="IF%d">%s</value><statement name="DO%d">%s</statement>' % (i, cond, i, chain(body))
    if other:
        inner += '<statement name="ELSE">%s</statement>' % chain(other)
    return '<block type="controls_if" id="%s">%s%s</block>' % (bid(), mut, inner)


def proc(name, body, y):
    return ('<block type="procedures_defnoreturn" id="%s" x="20" y="%d"><mutation></mutation>'
            '<field name="NAME">%s</field><statement name="STACK">%s</statement></block>') % (bid(), y, name, chain(body))


def run(name):
    return '<block type="procedures_callnoreturn" id="%s"><mutation name="%s"></mutation></block>' % (bid(), name)


def alert(text):
    return call("Notifier1", "Notifier", "ShowAlert", text)


def bky(blocks):
    return ('<xml xmlns="https://developers.google.com/blockly/xml">' + "".join(blocks) +
            '<yacodeblocks ya-version="208" language-version="36"></yacodeblocks></xml>')


def home_button(inst, screen, y):
    return event(inst, "Button", "Click", [opens(screen)], y)


def back_event(y):
    return event("btnBack", "Button", "Click", [closes()], y)


def home():
    ui = [
        spacer("spTop", 12),
        header("You are not alone"),
        spacer("spOne", 14),
        heading("Choose what you need today."),
        spacer("spTwo", 10),
        menu_card("btnEncouragement", "Daily Encouragement", "A gentle reminder for today", "card_mint.png", 0),
        spacer("spH0", 8),
        menu_card("btnJournal", "My Reflection Journal", "Write what is on your heart", "card_lavender.png", 0),
        spacer("spH1", 8),
        menu_card("btnGallery", "Hope Gallery", "Beauty found in hard places", "card_butter.png", 0),
        spacer("spH2", 8),
        menu_card("btnCalm", "Creative Calm", "Slow down and grow a plant", "card_mint.png", 0),
        spacer("spH3", 8),
        menu_card("btnSupport", "Find Support", "Reach a trusted person", "card_rose.png", 0),
        spacer("spH4", 8),
        spacer("spThree", 10),
        label("lblMore", "More ways to find hope", 15, SOFT, True),
        spacer("spFour", 6),
        menu_card("btnBoard", "Sharing Board", "Share kind words", "card_lavender.png", 0),
        spacer("spM0", 8),
        menu_card("btnNotepad", "Quote Notepad", "Keep quotes that help you", "card_butter.png", 0),
        spacer("spM1", 8),
        menu_card("btnJar", "Gratitude Jar", "Save what you are thankful for", "card_mint.png", 0),
        spacer("spM2", 8),
        spacer("spEnd", 10),
        label("lblFoot", "Kagandahang Loob  \u2022  Beauty in Brokenness", 12, SOFT),
        spacer("spBottom", 16),
    ]
    blocks = [
        home_button("btnEncouragement", "Screen2", 20),
        home_button("btnJournal", "Screen3", 140),
        home_button("btnGallery", "Screen4", 260),
        home_button("btnCalm", "Screen5", 380),
        home_button("btnSupport", "Screen6", 500),
        home_button("btnBoard", "Screen7", 620),
        home_button("btnNotepad", "Screen8", 740),
        home_button("btnJar", "Screen9", 860),
    ]
    return form("Screen1", "Hope Space", ui, extra=[], main=True), bky(blocks)


QUOTES = [
    "You are not a problem to be fixed. You are a person worth caring for.",
    "A cracked bowl can still hold light. Gold mends what breaks and makes it more beautiful.",
    "Small steps still count. Today, one is enough.",
    "Your hard days do not erase your goodness.",
    "It is okay to rest. Rest is part of growing.",
    "Someone is glad you are here, even if you can't see them yet.",
    "Being kind to yourself is also kindness.",
    "You don't have to hurry through what hurts. Go gently.",
    "You are more than your worst day.",
    "Asking for help is brave. Letting someone in is brave.",
    "Look for one good thing today, however small.",
    "The people who love you would rather hear the hard thing than lose you to silence.",
]


def encouragement():
    ui = [
        spacer("spTop", 12),
        header("Daily Encouragement"),
        spacer("spOne", 10),
        back(),
        spacer("spTwo", 10),
        heading("A gentle reminder"),
        spacer("spThree", 12),
        card("vcQuote", "card_mint.png", [
            spacer("spQT", 36),
            comp("HorizontalArrangement", "haQuote", 4, children=[hspace("spLQuote", 18), label("lblQuote", "", 22, INK, True), hspace("spRQuote", 18)], Width="-2"),
            spacer("spQB", 36),
        ]),
        spacer("spFour", 14),
        label("lblIntro", "Take a breath. You are not alone.", 15, SOFT),
        spacer("spFive", 14),
        button("btnNewQuote", "New Encouragement"),
        spacer("spBottom", 16),
    ]
    blocks = [
        gdecl("globalQuotes", mklist([txt(q) for q in QUOTES]), 20),
        event("Screen2", "Form", "Initialize", [setp("lblQuote", "Label", "Text", join(txt("\u201c"), rand_item(gget("globalQuotes")), txt("\u201d")))], 160),
        event("btnNewQuote", "Button", "Click", [setp("lblQuote", "Label", "Text", join(txt("\u201c"), rand_item(gget("globalQuotes")), txt("\u201d")))], 300),
        back_event(440),
    ]
    return form("Screen2", "Daily Encouragement", ui), bky(blocks)


def journal():
    ui = [
        spacer("spTop", 12),
        header("My Reflection Journal"),
        spacer("spOne", 10),
        back(),
        spacer("spTwo", 10),
        heading("What is on your heart today?", 21),
        label("lblPrompt", "One thing that felt heavy. One thing that felt good.", 14, SOFT),
        spacer("spThree", 10),
        box("txtReflection", "Write your reflection here...", True, 150),
        spacer("spFour", 12),
        button("btnSave", "Save Reflection"),
        label("lblStatus", "", 14, TEAL, True),
        label("lblPrivacy", "Your reflections stay on this device. Nobody else can read them.", 13, SOFT),
        spacer("spFive", 10),
        label("lblPast", "Saved reflections", 16, INK, True),
        listview("lvEntries", 200),
        spacer("spBottom", 16),
    ]
    refresh = [setp("lvEntries", "ListView", "Elements", gget("globalEntries"))]
    blocks = [
        gdecl("globalEntries", mklist([]), 20),
        event("Screen3", "Form", "Initialize", [
            gset("globalEntries", call("TinyDB1", "TinyDB", "GetValue", txt("reflections"), mklist([]))),
            setp("lvEntries", "ListView", "Elements", gget("globalEntries")),
        ], 120),
        event("btnSave", "Button", "Click", [
            if_([(blank(trim(getp("txtReflection", "TextBox", "Text"))),
                  [setp("lblStatus", "Label", "Text", txt("Write a few words first."))])],
                [append(gget("globalEntries"), getp("txtReflection", "TextBox", "Text")),
                 call("TinyDB1", "TinyDB", "StoreValue", txt("reflections"), gget("globalEntries")),
                 setp("txtReflection", "TextBox", "Text", txt("")),
                 setp("lblStatus", "Label", "Text", txt("Saved on this phone. Thank you for being honest with yourself."))] + refresh),
        ], 300),
        back_event(540),
    ]
    return form("Screen3", "My Reflection Journal", ui), bky(blocks)


GALLERY = [
    ("gallery1.png", "A new day rises over quiet hills. Every morning is a fresh start."),
    ("gallery2.png", "A broken bowl mended with gold. The cracks become part of its beauty."),
    ("gallery3.png", "A flower pushes up through a crack in the ground. Hope finds a way."),
    ("gallery4.png", "A small lantern in a dark sky. Even a little light helps someone find the way."),
    ("gallery5.png", "A heart resting in cupped hands. Kindness is how we carry each other."),
]


def gallery():
    ui = [
        spacer("spTop", 12),
        header("Hope Gallery"),
        spacer("spOne", 10),
        back(),
        spacer("spTwo", 10),
        heading("A little light can grow"),
        spacer("spThree", 10),
        image("imgGallery", "gallery1.png", 300),
        spacer("spFour", 8),
        label("lblDescription", "", 17, INK, True, height=90),
        comp("HorizontalArrangement", "haNav", 4, children=[
            comp("Button", "btnPrevious", 6, Text="\u2039", BackgroundColor=NONE, TextColor=PLUM,
                 FontSize=28, FontBold="True", Width="80", Height="56"),
            label("lblCounter", "1 / 5", 18, PLUM, True),
            comp("Button", "btnNext", 6, Text="\u203a", BackgroundColor=NONE, TextColor=PLUM,
                 FontSize=28, FontBold="True", Width="80", Height="56"),
        ], Width="280", Image="card_lavender.png", AlignHorizontal="3", AlignVertical="2"),
        spacer("spBottom", 16),
    ]
    show = [
        setp("imgGallery", "Image", "Picture", pick(gget("globalImages"), gget("globalIndex"))),
        setp("lblDescription", "Label", "Text", pick(gget("globalCaptions"), gget("globalIndex"))),
        setp("lblCounter", "Label", "Text", join(gget("globalIndex"), txt(" / "), length(gget("globalImages")))),
    ]
    blocks = [
        gdecl("globalImages", mklist([txt(p) for p, _ in GALLERY]), 20),
        gdecl("globalCaptions", mklist([txt(c) for _, c in GALLERY]), 120),
        gdecl("globalIndex", num(1), 220),
        proc("showItem", show, 280),
        event("Screen4", "Form", "Initialize", [run("showItem")], 400),
        event("btnNext", "Button", "Click", [
            if_([(cmp_("LT", gget("globalIndex"), length(gget("globalImages"))),
                  [gset("globalIndex", add(gget("globalIndex"), num(1)))])],
                [gset("globalIndex", num(1))]),
            run("showItem"),
        ], 500),
        event("btnPrevious", "Button", "Click", [
            if_([(cmp_("GT", gget("globalIndex"), num(1)),
                  [gset("globalIndex", sub(gget("globalIndex"), num(1)))])],
                [gset("globalIndex", length(gget("globalImages")))]),
            run("showItem"),
        ], 680),
        back_event(860),
    ]
    return form("Screen4", "Hope Gallery", ui, extra=[]), bky(blocks)


def calm():
    ui = [
        spacer("spTop", 12),
        header("Creative Calm"),
        spacer("spOne", 10),
        back(),
        spacer("spTwo", 10),
        heading("Grow Your Hope"),
        spacer("spThree", 10),
        image("imgPlant", "plant0.png", 300),
        spacer("spFour", 8),
        label("lblProgress", "", 18, INK, True),
        spacer("spFive", 10),
        button("btnWater", "Water the Plant"),
        spacer("spSix", 8),
        comp("HorizontalArrangement", "haExtra", 4, children=[
            hspace("spXL", 16),
            comp("Button", "btnGrow", 6, Text="Give sunlight", BackgroundColor="&HFFFBEEC9", TextColor=INK,
                 FontSize=16, FontBold="True", Shape="1", Width="-2", Height="52"),
            hspace("spXM", 10),
            comp("Button", "btnReset", 6, Text="New seed", BackgroundColor=LAV, TextColor=PLUM,
                 FontSize=16, FontBold="True", Shape="1", Width="-2", Height="52"),
            hspace("spXR", 16),
        ], Width="-2"),
        spacer("spBottom", 16),
    ]
    refresh = [
        setp("lblProgress", "Label", "Text", join(txt("Growth: "), gget("waterLevel"), txt(" of 8"))),
        if_([
            (cmp_("LT", gget("waterLevel"), num(1)), [setp("imgPlant", "Image", "Picture", txt("plant0.png"))]),
            (cmp_("LT", gget("waterLevel"), num(3)), [setp("imgPlant", "Image", "Picture", txt("plant1.png"))]),
            (cmp_("LT", gget("waterLevel"), num(6)), [setp("imgPlant", "Image", "Picture", txt("plant2.png"))]),
        ], [
            setp("imgPlant", "Image", "Picture", txt("plant3.png")),
        ]),
        if_([(cmp_("GTE", gget("waterLevel"), num(8)),
              [setp("lblProgress", "Label", "Text", txt("It bloomed. Beautiful things take time."))])]),
    ]
    blocks = [
        gdecl("waterLevel", num(0), 20),
        proc("refreshPlant", refresh, 100),
        event("Screen5", "Form", "Initialize", [run("refreshPlant")], 360),
        event("btnWater", "Button", "Click", [
            if_([(cmp_("LT", gget("waterLevel"), num(8)), [gset("waterLevel", add(gget("waterLevel"), num(1)))])]),
            run("refreshPlant"),
        ], 440),
        event("btnGrow", "Button", "Click", [
            if_([(cmp_("LT", gget("waterLevel"), num(7)), [gset("waterLevel", add(gget("waterLevel"), num(2)))])],
                [gset("waterLevel", num(8))]),
            run("refreshPlant"),
        ], 600),
        event("btnReset", "Button", "Click", [gset("waterLevel", num(0)), run("refreshPlant")], 780),
        back_event(900),
    ]
    return form("Screen5", "Creative Calm", ui, extra=[]), bky(blocks)


def support():
    ui = [
        spacer("spTop", 12),
        header("Find Support"),
        spacer("spOne", 10),
        back(),
        spacer("spTwo", 10),
        heading("You do not have to face hard things alone."),
        label("lblSupportMessage", "Tap a card to call someone you trust.", 14, SOFT),
        spacer("spThree", 12),
        menu_card("btnFamily", "Trusted Family Member", "Start with someone you trust.", "card_mint.png", 0),
        spacer("spC1", 8),
        menu_card("btnTeacher", "Teacher or Adviser", "Ask for a private conversation.", "card_lavender.png", 0),
        spacer("spC2", 8),
        menu_card("btnCounselor", "School Counselor", "Reach out for support.", "card_butter.png", 0),
        spacer("spFour", 14),
        label("lblNotice", "HOPE SPACE is not therapy or emergency care. If you or someone else may be in danger, tell a trusted adult right away or contact a qualified professional or your local emergency number.", 13, SOFT, True),
        spacer("spBottom", 16),
    ]
    extra = [comp("PhoneCall", "PhoneCall1", 1), comp("Notifier", "Notifier1", 6)]
    pending = "Your school hasn't added this contact yet. Ask a trusted adult to help you find the right number."

    def dial(inst, var, y):
        return event(inst, "Button", "Click", [
            if_([(blank(gget(var)),
                  [call("Notifier1", "Notifier", "ShowMessageDialog", txt(pending), txt("Contact not set"), txt("OK"))])],
                [setp("PhoneCall1", "PhoneCall", "PhoneNumber", gget(var)),
                 call("PhoneCall1", "PhoneCall", "MakePhoneCall")]),
        ], y)

    blocks = [
        gdecl("familyNumber", txt(""), 20),
        gdecl("teacherNumber", txt(""), 90),
        gdecl("counselorNumber", txt(""), 160),
        dial("btnFamily", "familyNumber", 240),
        dial("btnTeacher", "teacherNumber", 420),
        dial("btnCounselor", "counselorNumber", 600),
        back_event(780),
    ]
    return form("Screen6", "Find Support", ui, extra=extra), bky(blocks)


def board():
    ui = [
        spacer("spTop", 12),
        header("Sharing Board"),
        spacer("spOne", 10),
        back(),
        spacer("spTwo", 10),
        heading("Share a little hope"),
        label("lblRule", "Post kind words that could lift someone's day. Please don't post private or sensitive details. This board lives on this phone.", 13, SOFT),
        spacer("spThree", 10),
        box("txtShare", "Write an encouraging message...", True, 100),
        spacer("spFour", 12),
        button("btnPost", "Post to the Board"),
        label("lblStatus", "", 14, TEAL, True),
        listview("lvBoard", 260),
        spacer("spBottom", 16),
    ]
    blocks = [
        gdecl("globalPosts", mklist([]), 20),
        event("Screen7", "Form", "Initialize", [
            gset("globalPosts", call("TinyDB1", "TinyDB", "GetValue", txt("board"), mklist([]))),
            setp("lvBoard", "ListView", "Elements", gget("globalPosts")),
        ], 120),
        event("btnPost", "Button", "Click", [
            if_([(blank(trim(getp("txtShare", "TextBox", "Text"))),
                  [setp("lblStatus", "Label", "Text", txt("Write something kind first."))])],
                [append(gget("globalPosts"), getp("txtShare", "TextBox", "Text")),
                 call("TinyDB1", "TinyDB", "StoreValue", txt("board"), gget("globalPosts")),
                 setp("txtShare", "TextBox", "Text", txt("")),
                 setp("lblStatus", "Label", "Text", txt("Posted. Thank you for lifting someone up.")),
                 setp("lvBoard", "ListView", "Elements", gget("globalPosts"))]),
        ], 300),
        back_event(540),
    ]
    return form("Screen7", "Sharing Board", ui), bky(blocks)


def notepad():
    ui = [
        spacer("spTop", 12),
        header("Quote Notepad"),
        spacer("spOne", 10),
        back(),
        spacer("spTwo", 10),
        heading("Words that help you"),
        label("lblIntro", "Save the quotes that lift you. Tap one to read it big.", 14, SOFT),
        spacer("spThree", 10),
        box("txtQuote", "Type a quote that inspires you...", True, 100),
        spacer("spFour", 12),
        button("btnSaveQuote", "Save Quote"),
        label("lblStatus", "", 14, TEAL, True),
        listview("lvQuotes", 200),
        spacer("spFive", 10),
        card("vcPicked", "card_butter.png", [
            spacer("spPT", 20),
            comp("HorizontalArrangement", "haPicked", 4, children=[hspace("spLPicked", 18), label("lblPicked", "", 20, INK, True, height=90), hspace("spRPicked", 18)], Width="-2"),
            spacer("spPB", 20),
        ]),
        spacer("spBottom", 16),
    ]
    blocks = [
        gdecl("globalSaved", mklist([]), 20),
        event("Screen8", "Form", "Initialize", [
            gset("globalSaved", call("TinyDB1", "TinyDB", "GetValue", txt("quotes"), mklist([]))),
            setp("lvQuotes", "ListView", "Elements", gget("globalSaved")),
        ], 120),
        event("btnSaveQuote", "Button", "Click", [
            if_([(blank(trim(getp("txtQuote", "TextBox", "Text"))),
                  [setp("lblStatus", "Label", "Text", txt("Type a quote first."))])],
                [append(gget("globalSaved"), getp("txtQuote", "TextBox", "Text")),
                 call("TinyDB1", "TinyDB", "StoreValue", txt("quotes"), gget("globalSaved")),
                 setp("txtQuote", "TextBox", "Text", txt("")),
                 setp("lblStatus", "Label", "Text", txt("Saved.")),
                 setp("lvQuotes", "ListView", "Elements", gget("globalSaved"))]),
        ], 300),
        event("lvQuotes", "ListView", "AfterPicking", [
            setp("lblPicked", "Label", "Text", getp("lvQuotes", "ListView", "Selection")),
        ], 520),
        back_event(660),
    ]
    return form("Screen8", "Quote Notepad", ui), bky(blocks)


def jar():
    ui = [
        spacer("spTop", 12),
        header("Gratitude Jar"),
        spacer("spOne", 10),
        back(),
        spacer("spTwo", 10),
        heading("What are you thankful for?"),
        label("lblIntro", "Drop one in. On a heavy day, pull one back out.", 14, SOFT),
        spacer("spThree", 10),
        box("txtGrateful", "I'm thankful for...", True, 90),
        spacer("spFour", 12),
        button("btnDrop", "Drop it in the Jar"),
        spacer("spFive", 8),
        button("btnPull", "Pull One Out", LAV, 17, PLUM),
        label("lblJarCount", "", 14, SOFT, True),
        spacer("spSix", 8),
        card("vcPulled", "card_mint.png", [
            spacer("spLT", 20),
            comp("HorizontalArrangement", "haPulled", 4, children=[hspace("spLPulled", 18), label("lblPulled", "", 20, INK, True, height=110), hspace("spRPulled", 18)], Width="-2"),
            spacer("spLB", 20),
        ]),
        spacer("spBottom", 16),
    ]
    count = setp("lblJarCount", "Label", "Text", join(txt("Notes in your jar: "), length(gget("globalJar"))))
    blocks = [
        gdecl("globalJar", mklist([]), 20),
        event("Screen9", "Form", "Initialize", [
            gset("globalJar", call("TinyDB1", "TinyDB", "GetValue", txt("jar"), mklist([]))),
            count,
        ], 120),
        event("btnDrop", "Button", "Click", [
            if_([(blank(trim(getp("txtGrateful", "TextBox", "Text"))),
                  [alert(txt("Write one thing first."))])],
                [append(gget("globalJar"), getp("txtGrateful", "TextBox", "Text")),
                 call("TinyDB1", "TinyDB", "StoreValue", txt("jar"), gget("globalJar")),
                 setp("txtGrateful", "TextBox", "Text", txt("")),
                 setp("lblJarCount", "Label", "Text", join(txt("Notes in your jar: "), length(gget("globalJar"))))]),
        ], 260),
        event("btnPull", "Button", "Click", [
            if_([(cmp_("EQ", length(gget("globalJar")), num(0)),
                  [setp("lblPulled", "Label", "Text", txt("Your jar is empty. Drop in something good first."))])],
                [setp("lblPulled", "Label", "Text", rand_item(gget("globalJar")))]),
        ], 500),
        back_event(700),
    ]
    return form("Screen9", "Gratitude Jar", ui), bky(blocks)


SCREENS = [home, encouragement, journal, gallery, calm, support, board, notepad, jar]


def main():
    d = os.path.join(SRC, "appinventor", "ai_student", PROJECT)
    os.makedirs(d, exist_ok=True)
    for build in SCREENS:
        data, blocks = build()
        name = data["Properties"]["$Name"]
        with open(os.path.join(d, name + ".scm"), "w", encoding="utf-8", newline="\n") as f:
            f.write(scm(data))
        with open(os.path.join(d, name + ".bky"), "w", encoding="utf-8", newline="\n") as f:
            f.write(blocks)
    props = "\n".join([
        "main=appinventor.ai_student.%s.Screen1" % PROJECT,
        "name=%s" % PROJECT,
        "assets=../assets",
        "source=../src",
        "build=../build",
        "versioncode=1",
        "versionname=1.0",
        "useslocation=False",
        "aname=Hope Space",
        "sizing=Responsive",
        "showlistsasjson=True",
        "tutorialurl=",
        "subsetjson=",
        "actionbar=True",
        "theme=Classic",
        "color.primary=&HFF7A4E8C",
        "color.primary.dark=&HFF5C3A6B",
        "color.accent=&HFF2F7F7A",
        "",
    ])
    with open(os.path.join(SRC, "project.properties"), "w", encoding="utf-8", newline="\n") as f:
        f.write(props)


if __name__ == "__main__":
    main()
