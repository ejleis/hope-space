# Security and safety

## Privacy
- Journal entries, board posts, quotes and jar notes are saved with TinyDB on the phone.
- The app contains no Web, CloudDB, Firebase, camera or location components, so it cannot send data anywhere.
- The Sharing Board is local to one phone. It asks users not to post private or sensitive details.

## Safety
- Find Support states that the app is not therapy or emergency care and points users to trusted adults and qualified professionals.
- No phone numbers are built in. Empty contacts show a message instead of dialling anything.

## What `tools/scan.py` checks
- Every `.scm` is valid JSON and every `.bky` is well-formed XML with no DOCTYPE or entities
- Unique component ids and block ids
- Every component a block uses exists on that screen
- Every screen a block opens exists, and every image referenced is in `assets/`
- No web links, secrets or phone-number-like values in the blocks
- No components that can send data off the device
- Required notices on Find Support, Journal and Sharing Board

## Latest result
Passed with no problems.

## Not checked
- Artwork copyright. The pictures were drawn for this project by script, so they are original, but replace them if you prefer your own.
- Behaviour on a real phone. Open the `.aia` in App Inventor and test every screen.
- Text quality and tone beyond the checks above. A person should read it.
