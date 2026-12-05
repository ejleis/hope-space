import json
import os
from xml.sax.saxutils import escape

from species import SPECIES, plant_files

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SRC = os.path.join(ROOT, "src")
PROJECT = "HopeSpace"

CREAM = "&HFFFFF8EE"
INK = "&HFF1F2B47"
SOFT = "&HFF55627A"
WHITE = "&HFFFFFFFF"
TEAL = "&HFF1E7A6E"
PLUM = "&HFF5B4694"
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


def spacer(name, h=16):
    return comp("VerticalArrangement", name, 4, children=[], Width="-2", Height=h)


def hspace(name, w):
    return comp("HorizontalArrangement", name, 4, children=[], Width=w, Height="1")


def button(name, text, color=TEAL, size=18, fg=WHITE, height=56):
    return comp("Button", name, 6, Text=text, BackgroundColor=color, TextColor=fg,
                FontSize=size, FontBold="True", Shape="1", Width="-2", Height=height)


def pill(name, text, pic, fg):
    return comp("Button", name, 6, Text=text, BackgroundColor=NONE, TextColor=fg, FontSize=16,
                FontBold="True", Image=pic, Shape="1", Width="-2", Height="48")


def back():
    return comp("Button", "btnBack", 6, Text="‹  Back", BackgroundColor=NONE, TextColor=PLUM,
                FontSize=16, FontBold="True", Image="btn_back.png", Shape="1", Width="88", Height="48")


def bar(title=None):
    texts = [label("lblBrand", "HOPE SPACE", 12, TEAL, True, False)]
    if title:
        texts.append(label("lblSub", title, 16, INK, True, False))
    row = comp("HorizontalArrangement", "haBar", 4, children=[
        back(),
        hspace("spBarGap", 12),
        comp("VerticalArrangement", "vaBarText", 4, children=texts, Width="-2", AlignVertical="2"),
    ], Width="-2", Height="48", AlignHorizontal="1", AlignVertical="2")
    return [row]


def heading(text, size=18):
    return label("lblHeading", text, size, INK, True)


def page(children):
    return [
        spacer("spTopPage", 8),
        comp("HorizontalArrangement", "haPage", 4, children=[
            hspace("spPageL", 16),
            comp("VerticalArrangement", "vaContent", 4, children=children, Width="-2", AlignHorizontal="3"),
            hspace("spPageR", 16),
        ], Width="-2"),
    ]


def screen(title, children):
    return page(bar(title) + [spacer("spBarBottom", 8)] + children)


def card(name, pic, children, align="3"):
    return comp("VerticalArrangement", name, 4, children=children, Width="-2",
                Image=pic, AlignHorizontal=align)


def note_card(prefix, pic, lbl, pad=16):
    return card("vc" + prefix, pic, [
        spacer("spT" + prefix, pad),
        comp("HorizontalArrangement", "ha" + prefix, 4, children=[
            hspace("spL" + prefix, 16), lbl, hspace("spR" + prefix, 16)], Width="-2"),
        spacer("spB" + prefix, pad),
    ])


def menu_card(btn, title, sub, pic, y, height=72):
    return comp("Button", btn, 6, Text=title, BackgroundColor=NONE, TextColor=INK, FontBold="True",
                FontSize=18, Image=pic, Shape="1", Width="-2", Height=height)


def box(name, hint, lines=True, height=130):
    p = {"Hint": hint, "Width": "-2", "BackgroundColor": WHITE, "TextColor": INK, "FontSize": 16}
    if lines:
        p["MultiLine"] = "True"
        p["Height"] = height
    return comp("TextBox", name, 6, **p)


def input_card(name, hint, pic, card_h):
    inner = card_h - 16
    return comp("VerticalArrangement", "vcInput", 4, children=[
        spacer("spTInput", 8),
        comp("HorizontalArrangement", "haInput", 4, children=[
            hspace("spLInput", 12), box(name, hint, True, inner), hspace("spRInput", 12)],
            Width="-2", Height=inner),
        spacer("spBInput", 8),
    ], Width="-2", Height=card_h, Image=pic, AlignHorizontal="3")


def listview(name, height=200, size=18):
    return comp("ListView", name, 9, Width="-2", Height=height, BackgroundColor=WHITE,
                TextColor=INK, TextSize=size)


def list_card(name, height, size):
    card_h = height + 16
    return comp("VerticalArrangement", "vcList", 4, children=[
        spacer("spTList", 8),
        comp("HorizontalArrangement", "haList", 4, children=[
            hspace("spLList", 8), listview(name, height, size), hspace("spRList", 8)],
            Width="-2", Height=height),
        spacer("spBList", 8),
    ], Width="-2", Height=card_h, Image="list_card_%d.png" % card_h, AlignHorizontal="3")


def image(name, pic, height=320):
    return comp("Image", name, 5, Picture=pic, Width="-2", Height=height, ScalePictureToFit="True")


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


def is_empty(lst):
    return cmp_("EQ", length(lst), num(0))


def boolean(flag):
    return '<block type="logic_boolean" id="%s"><field name="BOOL">%s</field></block>' % (bid(), "TRUE" if flag else "FALSE")


def rand_int(low, high):
    return '<block type="math_random_int" id="%s"><value name="FROM">%s</value><value name="TO">%s</value></block>' % (bid(), low, high)


def bky(blocks):
    return ('<xml xmlns="https://developers.google.com/blockly/xml">' + "".join(blocks) +
            '<yacodeblocks ya-version="208" language-version="36"></yacodeblocks></xml>')


def home_button(inst, screen, y):
    return event(inst, "Button", "Click", [opens(screen)], y)


def back_event(y):
    return event("btnBack", "Button", "Click", [closes()], y)


def home():
    ui = page([
        label("lblBrand", "HOPE SPACE", 28, TEAL, True),
        label("lblSub", "You are not alone.", 14, SOFT),
        spacer("spOne", 12),
        comp("VerticalArrangement", "vaMain", 4, children=[
            menu_card("btnEncouragement", "Daily Encouragement", "A gentle reminder for today", "btn_mint.png", 0),
            spacer("spH0", 16),
            menu_card("btnJournal", "My Reflection Journal", "Write what is on your heart", "btn_lavender.png", 0),
            spacer("spH1", 16),
            menu_card("btnGallery", "Hope Gallery", "Beauty found in hard places", "btn_butter.png", 0),
            spacer("spH2", 16),
            menu_card("btnCalm", "Creative Calm", "Slow down and grow a plant", "btn_mint.png", 0),
            spacer("spH3", 16),
            menu_card("btnSupport", "Find Support", "Reach a trusted person", "btn_rose.png", 0),
        ], Width="-2"),
        spacer("spEnd", 24),
        label("lblFoot", "Kagandahang Loob  \u2022  Beauty in Brokenness", 14, SOFT),
        spacer("spBottom", 16),
    ])
    blocks = [
        home_button("btnEncouragement", "Screen2", 20),
        home_button("btnJournal", "Screen3", 140),
        home_button("btnGallery", "Screen4", 260),
        home_button("btnCalm", "Screen5", 380),
        home_button("btnSupport", "Screen6", 500),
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
    ui = screen("Daily Encouragement", [
        note_card("Quote", "card_mint.png", label("lblQuote", "You are not alone.", 22, INK, True)),
        spacer("spOne", 16),
        button("btnNewQuote", "New Encouragement"),
        spacer("spTwo", 16),
        label("lblIntro", "Take a breath. You are not alone.", 16, SOFT),
        spacer("spBottom", 24),
    ])
    blocks = [
        gdecl("globalQuotes", mklist([txt(q) for q in QUOTES]), 20),
        event("Screen2", "Form", "Initialize", [setp("lblQuote", "Label", "Text", join(txt("\u201c"), rand_item(gget("globalQuotes")), txt("\u201d")))], 160),
        event("btnNewQuote", "Button", "Click", [setp("lblQuote", "Label", "Text", join(txt("\u201c"), rand_item(gget("globalQuotes")), txt("\u201d")))], 300),
        back_event(440),
    ]
    return form("Screen2", "Daily Encouragement", ui), bky(blocks)


def journal():
    ui = page(bar() + [
        spacer("spBarGap2", 4),
        heading("What is on your heart today?"),
        spacer("spOne", 8),
        input_card("txtReflection", "Write your reflection here...", "input_plain.png", 176),
        spacer("spTwo", 16),
        button("btnSave", "Save Reflection"),
        spacer("spStat", 8),
        label("lblStatus", "", 16, TEAL, True),
        label("lblPrivacy", "Your reflections stay on this device.", 14, SOFT),
        spacer("spFive", 24),
        label("lblPast", "Saved reflections", 14, SOFT, True, False),
        spacer("spPastGap", 8),
        list_card("lvEntries", 144, 18),
        spacer("spBottom", 24),
    ])
    refresh = [run("refreshEntries")]
    show = [
        setp("lvEntries", "ListView", "Elements", gget("globalEntries")),
        if_([(is_empty(gget("globalEntries")),
              [setp("lblPast", "Label", "Text", txt("Nothing saved yet.")),
               setp("lvEntries", "ListView", "Visible", boolean(False))])],
            [setp("lblPast", "Label", "Text", txt("Saved reflections")),
             setp("lvEntries", "ListView", "Visible", boolean(True))]),
    ]
    blocks = [
        gdecl("globalEntries", mklist([]), 20),
        proc("refreshEntries", show, 60),
        event("Screen3", "Form", "Initialize", [
            gset("globalEntries", call("TinyDB1", "TinyDB", "GetValue", txt("reflections"), mklist([]))),
            run("refreshEntries"),
        ], 220),
        event("btnSave", "Button", "Click", [
            if_([(blank(trim(getp("txtReflection", "TextBox", "Text"))),
                  [setp("lblStatus", "Label", "Text", txt("Write a few words first."))])],
                [append(gget("globalEntries"), getp("txtReflection", "TextBox", "Text")),
                 call("TinyDB1", "TinyDB", "StoreValue", txt("reflections"), gget("globalEntries")),
                 setp("txtReflection", "TextBox", "Text", txt("")),
                 setp("lblStatus", "Label", "Text", txt("Saved on this phone. Thank you for being honest with yourself."))] + refresh),
        ], 400),
        back_event(640),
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
    ui = screen("Hope Gallery", [
        image("imgGallery", "gallery1.png", 320),
        spacer("spFour", 12),
        label("lblDescription", GALLERY[0][1], 16, INK, True, height=48),
        label("lblCounter", "1 / 5", 16, PLUM, True),
        spacer("spFive", 12),
        comp("HorizontalArrangement", "haNav", 4, children=[
            comp("Button", "btnPrevious", 6, Text="\u2039  Previous", BackgroundColor=NONE, TextColor=PLUM,
                 FontSize=16, FontBold="True", Image="pill_lavender.png", Shape="1", Width="-2", Height="48"),
            hspace("spNav", 16),
            comp("Button", "btnNext", 6, Text="Next  \u203a", BackgroundColor=NONE, TextColor=PLUM,
                 FontSize=16, FontBold="True", Image="pill_lavender.png", Shape="1", Width="-2", Height="48"),
        ], Width="-2"),
        spacer("spBottom", 24),
    ])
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
    ui = screen("Creative Calm", [
        image("imgPlant", plant_files()[0], 320),
        spacer("spOne", 8),
        label("lblProgress", "", 16, INK, True),
        spacer("spTwo", 16),
        button("btnWater", "Water the Plant"),
        spacer("spThree", 12),
        comp("HorizontalArrangement", "haExtra", 4, children=[
            pill("btnGrow", "Give sunlight", "pill_butter.png", INK),
            hspace("spXM", 16),
            pill("btnReset", "New seed", "pill_lavender.png", PLUM),
        ], Width="-2"),
        spacer("spBottom", 24),
    ])
    choose = [
        gset("speciesIndex", call("TinyDB1", "TinyDB", "GetValue", txt("lastSpecies"), num(0))),
        if_([
            (cmp_("LT", gget("speciesIndex"), num(1)), [gset("speciesIndex", rand_int(num(1), length(gget("speciesList"))))]),
            (cmp_("GTE", gget("speciesIndex"), length(gget("speciesList"))), [gset("speciesIndex", num(1))]),
        ], [
            gset("speciesIndex", add(gget("speciesIndex"), num(1))),
        ]),
        call("TinyDB1", "TinyDB", "StoreValue", txt("lastSpecies"), gget("speciesIndex")),
    ]
    refresh = [
        if_([
            (cmp_("LT", gget("waterLevel"), num(1)), [gset("stage", num(0))]),
            (cmp_("LT", gget("waterLevel"), num(3)), [gset("stage", num(1))]),
            (cmp_("LT", gget("waterLevel"), num(6)), [gset("stage", num(2))]),
        ], [
            gset("stage", num(3)),
        ]),
        setp("imgPlant", "Image", "Picture",
             join(txt("plant"), pick(gget("speciesList"), gget("speciesIndex")), txt("_"), gget("stage"), txt(".png"))),
        if_([
            (cmp_("EQ", gget("waterLevel"), num(0)),
             [setp("lblProgress", "Label", "Text", txt("A new seed, ready to grow."))]),
            (cmp_("GTE", gget("waterLevel"), num(8)),
             [setp("lblProgress", "Label", "Text",
                   join(txt("Your "), pick(gget("speciesList"), gget("speciesIndex")), txt(" bloomed!")))]),
        ], [
            setp("lblProgress", "Label", "Text", join(txt("Growth: "), gget("waterLevel"), txt(" of 8"))),
        ]),
    ]
    blocks = [
        gdecl("waterLevel", num(0), 20),
        gdecl("speciesList", mklist([txt(k) for k in SPECIES]), 60),
        gdecl("speciesIndex", num(0), 160),
        gdecl("stage", num(0), 200),
        proc("pickSpecies", choose, 240),
        proc("refreshPlant", refresh, 480),
        event("Screen5", "Form", "Initialize", [gset("waterLevel", num(0)), run("pickSpecies"), run("refreshPlant")], 800),
        event("btnWater", "Button", "Click", [
            if_([(cmp_("LT", gget("waterLevel"), num(8)), [gset("waterLevel", add(gget("waterLevel"), num(1)))])]),
            run("refreshPlant"),
        ], 920),
        event("btnGrow", "Button", "Click", [
            if_([(cmp_("LT", gget("waterLevel"), num(7)), [gset("waterLevel", add(gget("waterLevel"), num(2)))])],
                [gset("waterLevel", num(8))]),
            run("refreshPlant"),
        ], 1080),
        event("btnReset", "Button", "Click", [gset("waterLevel", num(0)), run("pickSpecies"), run("refreshPlant")], 1260),
        back_event(1400),
    ]
    return form("Screen5", "Creative Calm", ui, extra=[comp("TinyDB", "TinyDB1", 1)]), bky(blocks)


def support():
    ui = screen("Find Support", [
        menu_card("btnFamily", "Trusted Family Member", "Start with someone you trust.", "btn_mint.png", 0, 88),
        spacer("spC1", 12),
        menu_card("btnTeacher", "Teacher or Adviser", "Ask for a private conversation.", "btn_lavender.png", 0, 88),
        spacer("spC2", 12),
        menu_card("btnCounselor", "School Counselor", "Reach out for support.", "btn_butter.png", 0, 88),
        spacer("spThree", 16),
        label("lblSupportMessage", "You do not have to face hard things alone. Choose someone you trust.", 16, INK),
        spacer("spFour", 12),
        label("lblNotice", "HOPE SPACE is not therapy or emergency care. If you or someone else is in danger, tell a trusted adult or call your local emergency number.", 14, INK),
        spacer("spBottom", 24),
    ])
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


SCREENS = [home, encouragement, journal, gallery, calm, support]


def main():
    d = os.path.join(SRC, "appinventor", "ai_student", PROJECT)
    os.makedirs(d, exist_ok=True)
    written = set()
    for build in SCREENS:
        data, blocks = build()
        name = data["Properties"]["$Name"]
        written.add(name)
        with open(os.path.join(d, name + ".scm"), "w", encoding="utf-8", newline="\n") as f:
            f.write(scm(data))
        with open(os.path.join(d, name + ".bky"), "w", encoding="utf-8", newline="\n") as f:
            f.write(blocks)
    for stale in os.listdir(d):
        stem, ext = os.path.splitext(stale)
        if stem.startswith("Screen") and ext in (".scm", ".bky") and stem not in written:
            os.remove(os.path.join(d, stale))
    props ="\n".join([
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
