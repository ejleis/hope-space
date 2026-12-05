import glob
import json
import os
import re
import sys
import xml.etree.ElementTree as ET

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SCREEN_DIR = os.path.join(ROOT, "src", "appinventor", "ai_student", "HopeSpace")

BLOCKED_TYPES = {"Web", "CloudDB", "FirebaseDB", "Twitter", "Sharing", "ActivityStarter", "BluetoothClient", "Camera", "Camcorder"}
SECRET = re.compile(r"(api[_-]?key|secret|token|password|bearer)\s*[:=]", re.I)
PHONE = re.compile(r"(?<![\w.])\+?\d[\d\s().-]{8,}\d(?![\w.])")
URL = re.compile(r"https?://", re.I)

NOTICES = {
    "Screen6": ["not therapy or emergency care"],
    "Screen3": ["stay on this device"],
    "Screen7": ["private or sensitive"],
}

problems = []
notes = []


def fail(msg):
    problems.append(msg)


def load_scm(path):
    raw = open(path, encoding="utf-8").read()
    body = raw.split("$JSON", 1)[1].rsplit("|#", 1)[0]
    return json.loads(body), raw


def walk(node, out):
    out.append(node)
    for child in node.get("$Components", []):
        walk(child, out)


def main():
    scms = sorted(glob.glob(os.path.join(SCREEN_DIR, "*.scm")))
    if not scms:
        fail("No screens found. Run tools/make_project.py.")
    screens = {}
    all_uuids = {}
    for path in scms:
        name = os.path.basename(path)[:-4]
        try:
            data, raw = load_scm(path)
        except Exception as e:
            fail("%s.scm is not valid JSON: %s" % (name, e))
            continue
        nodes = []
        walk(data["Properties"], nodes)
        names = {n["$Name"] for n in nodes}
        screens[name] = {"names": names, "raw": raw}
        for n in nodes:
            u = n.get("Uuid")
            if u != "0" and u in all_uuids:
                fail("Duplicate Uuid %s in %s.scm" % (u, name))
            all_uuids[u] = name
            if n["$Type"] in BLOCKED_TYPES:
                fail("%s.scm uses %s, which can send data off the device" % (name, n["$Type"]))
        for i, line in enumerate(raw.splitlines(), 1):
            if URL.search(line):
                fail("%s.scm line %d has a web link" % (name, i))
            if SECRET.search(line):
                fail("%s.scm line %d looks like a secret" % (name, i))

    for name, info in screens.items():
        path = os.path.join(SCREEN_DIR, name + ".bky")
        if not os.path.isfile(path):
            fail("%s.bky is missing" % name)
            continue
        raw = open(path, encoding="utf-8").read()
        if "<!DOCTYPE" in raw or "<!ENTITY" in raw:
            fail("%s.bky declares a DOCTYPE or entity, which is not allowed" % name)
            continue
        try:
            tree = ET.fromstring(raw)
        except ET.ParseError as e:
            fail("%s.bky is not well-formed XML: %s" % (name, e))
            continue
        raw = raw.replace("https://developers.google.com/blockly/xml", "")
        ids = [b.get("id") for b in tree.iter() if b.tag.endswith("block")]
        if len(ids) != len(set(ids)):
            fail("%s.bky has repeated block ids" % name)
        for el in tree.iter():
            if el.tag.endswith("mutation") and el.get("instance_name"):
                inst = el.get("instance_name")
                if inst not in info["names"]:
                    fail("%s.bky uses %s, which %s.scm does not define" % (name, inst, name))
            if el.tag.endswith("block") and el.get("type") == "controls_openAnotherScreen":
                for t in el.iter("field"):
                    if t.get("name") == "TEXT" and t.text not in screens:
                        fail("%s.bky opens %s, which does not exist" % (name, t.text))
        for i, line in enumerate(raw.splitlines(), 1):
            if URL.search(line):
                fail("%s.bky line %d has a web link" % (name, i))
            if SECRET.search(line):
                fail("%s.bky line %d looks like a secret" % (name, i))
            if PHONE.search(line):
                fail("%s.bky line %d has a phone-number-like value" % (name, i))

    for name, phrases in NOTICES.items():
        if name in screens:
            for p in phrases:
                if p not in screens[name]["raw"]:
                    fail("%s is missing the required notice: %s" % (name, p))

    assets = set(os.listdir(os.path.join(ROOT, "assets")))
    for name, info in screens.items():
        for ref in re.findall(r'"(?:Picture|Image)": "([^"]+)"', info["raw"]):
            if ref not in assets:
                fail("%s.scm references %s, which is not in assets" % (name, ref))
    for path in glob.glob(os.path.join(SCREEN_DIR, "*.bky")):
        for ref in re.findall(r"[\w-]+\.png", open(path, encoding="utf-8").read()):
            if ref not in assets:
                fail("%s references %s, which is not in assets" % (os.path.basename(path), ref))

    notes.append("Screens checked: %d" % len(screens))
    notes.append("Not checked by this script: artwork copyright, how the app behaves on a phone.")
    for n in notes:
        print(n)
    if problems:
        print("\nFAILED, %d problem(s):" % len(problems))
        for p in problems:
            print(" -", p)
        sys.exit(1)
    print("\nPASSED, no problems found.")


if __name__ == "__main__":
    main()
