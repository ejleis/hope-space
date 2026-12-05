---
name: appinventor-aia-format
description: How an MIT App Inventor .aia is laid out and how Screen .scm files are shaped. Use when writing or checking Designer files or packaging the project.
---

An `.aia` is a zip:

```
youngandroidproject/project.properties
src/appinventor/ai_<user>/<Project>/Screen1.scm
src/appinventor/ai_<user>/<Project>/Screen1.bky
assets/<files>
```

`project.properties` holds `main`, `name`, `assets`, `source`, `build`, `versioncode`, `versionname`, `aname`, `sizing`, `theme`.

A `.scm` is a JSON object wrapped like this:

```
#|
$JSON
{...}
|#
```

Inside: `Source: "Form"`, `YaVersion`, and `Properties` with `$Name`, `$Type: "Form"`, `$Version`, `Uuid`, `Title`, and `$Components`, a list of `{ "$Name", "$Type", "$Version", "Uuid", ...properties }`. Containers nest their children under their own `$Components`.

Every `Uuid` must be unique within the project. Colours are `&HFFRRGGBB`. Property values are strings. Lowest valid `$Version` values are fine, App Inventor upgrades them on import.

Components used here: Button, Label, TextBox, Image, VerticalArrangement, HorizontalArrangement, ListView, TinyDB, Notifier, PhoneCall, Texting.

Check any file with `python tools/scan.py`.
