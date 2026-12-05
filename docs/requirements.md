# Requirements checklist

Source: HOPE SPACE project deck, Grade 12 Theology 4. Items marked "verified" were checked in the files by script or by reading them. Nothing is marked as tested on a phone.

## Screens and components
- [x] Screen1 Home: title (lblBrand, 28sp), tagline "You are not alone." (lblSub), five main buttons (Buttons with a rounded bordered image background) in the VerticalArrangement vaMain (verified in Screen1.scm)
- [x] Screen2: lblQuote, btnNewQuote (under the quote card, moves with the card height), btnBack, globalQuotes (verified)
- [x] Screen3: txtReflection, btnSave, lblStatus, TinyDB1, btnBack, StoreValue used, saved list with the refreshEntries procedure and "Nothing saved yet." (verified)
- [x] Screen4: imgGallery, lblDescription, btnPrevious, btnNext, btnBack, lists of equal length (verified)
- [x] Screen5: imgPlant, lblProgress, btnWater, btnGrow, btnBack, waterLevel starts at 0, if/then (verified). Also five flower species in a cycle (speciesList, speciesIndex, stage, pickSpecies, refreshPlant, TinyDB1 tag lastSpecies) and 20 plant<species>_<stage>.png pictures (verified)
- [x] Screen6: lblSupportMessage, btnFamily, btnTeacher, btnCounselor, btnBack (verified), with a short footnote (lblNotice) under the cards

## Special features (rubric: Special Features 40)
The deck's rubric slide lists these special features. What is in the app now:
- [x] Positive stress-relief game: Creative Calm (Screen5), five flowers in a cycle (verified)
- [x] Virtual art gallery: Hope Gallery (Screen4) (verified)
- [ ] Interactive sharing board: removed on the client's instruction. Not in the app and not claimed
- [ ] Inspiring quote notepad: removed on the client's instruction. Not in the app and not claimed
- [ ] One original feature: removed on the client's instruction. Not in the app and not claimed

The app has six screens: Home and the five deck feature screens. Expect the Special Features score to reflect that only two of the listed features are present.

## Design (checked by script, not on a phone)
- [x] Slim 48dp top bar with Back and brand on screens 2 to 6, 64dp of chrome, 16dp side margins
- [x] Whole-card buttons, 48dp or taller touch targets
- [x] Text contrast 4.5 to 1 or better, borders about 3 to 1 or better against the cream page

## Responsible design
- [x] Journal private by default, stored on device
- [x] No shared screen and nowhere to post, so nothing a user writes is shown to anyone else
- [x] Not therapy or emergency care notice on Find Support

## Still open
- [ ] Verified school contacts from the teacher
- [ ] Import in App Inventor and test on a real phone. The layout has only had a rough preview, script checks and a review. The device checklist is at the end of docs/CODEBASE_GUIDE.md and in section 10 of the study guide
- [ ] Group leaders' individual ratings
