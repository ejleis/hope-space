import os
import sys
import zipfile

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = os.path.join(ROOT, "HopeSpace.aia")


def main():
    src = os.path.join(ROOT, "src")
    assets = os.path.join(ROOT, "assets")
    if not os.path.isfile(os.path.join(src, "project.properties")):
        sys.exit("Run tools/make_project.py first.")
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(os.path.join(src, "project.properties"), "youngandroidproject/project.properties")
        for base, _, files in os.walk(os.path.join(src, "appinventor")):
            for name in files:
                full = os.path.join(base, name)
                z.write(full, "src/" + os.path.relpath(full, src).replace(os.sep, "/"))
        for name in sorted(os.listdir(assets)):
            z.write(os.path.join(assets, name), "assets/" + name)
    print("Built", os.path.normpath(OUT))


if __name__ == "__main__":
    main()
