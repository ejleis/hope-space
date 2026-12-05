# Security and safety

## Privacy
- Journal entries are saved with TinyDB on the phone. Creative Calm saves one number (the last flower) the same way.
- The app contains no Web, CloudDB, Firebase, camera or location components, so it cannot send data anywhere.
- There is no shared screen and nowhere to post. Nothing a user writes is shown to anyone else.

## Safety
- Find Support states that the app is not therapy or emergency care and points users to trusted adults and qualified professionals.
- No phone numbers are built in. Empty contacts show a message instead of dialling anything.
- The not-therapy notice is a short footnote under the three cards on Find Support, in full-strength ink.

## What `tools/scan.py` checks
- Every `.scm` is valid JSON and every `.bky` is well-formed XML with no DOCTYPE or entities
- Unique component ids and block ids
- Every component a block uses exists on that screen
- Every screen a block opens exists, and every image referenced is in `assets/`
- No web links, secrets or phone-number-like values in the blocks
- No components that can send data off the device
- Required notices on Find Support and Journal

## Latest result
Passed with no problems (tools/scan.py).

## Not checked
- Artwork copyright. The pictures were drawn for this project by script, so they are original, but replace them if you prefer your own.
- Behaviour on a real phone. The layout has been checked with a rough preview, by script (including text contrast) and by review, but not on a device. Open the `.aia` in App Inventor and test every screen.
- Contacts on Find Support are placeholders until the school gives verified ones.
- Text quality and tone beyond the checks above. A person should read it.
