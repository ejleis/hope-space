---
name: mobile-ux-checklist
description: Measurable mobile UI/UX limits for HOPE SPACE screens. Use to gate any design before it is built or accepted.
---

Test viewport: 360 x 640 dp, the common small Android phone. Compute heights from the .scm values. Where a component's height is automatic, estimate it from its text and say it is an estimate.

Hard limits, a screen fails if it breaks one:
- Chrome budget: everything above the screen's main content (top gap, header, back control, heading) is at most 96 dp, about 15% of 640. Preferred: 80 dp or less, about 12%.
- The first primary action or the main input is visible without scrolling on a feature screen, unless the content is a list.
- Every tappable control is at least 48 dp tall and 48 dp wide, and its visible shape equals its tap area. No padded area that looks part of the control but is not.
- At least 8 dp between tappable controls.
- Side margins 16 to 20 dp. Nothing touches the screen edge.
- Body text at least 14 sp, labels 12 sp at minimum, contrast 4.5:1 or better against the real background.
- A content card is sized by its content: padding 16 dp, no fixed height that leaves dead space, and it grows with long text.
- A footnote or disclaimer is at most three short lines and never taller than the primary content.
- One heading per screen and one primary action. Secondary actions look quieter.
- Same back control, same place, same size on every feature screen.

Soft guidance:
- Space between groups is larger than space inside a group (8 inside, 16 to 24 between).
- Empty states say what will appear and read as intentional.
- Prefer shape and colour for hierarchy since a Button's text has one weight.
- Keep copy short and kind. No jargon.

Report each item PASS or FAIL with the number you computed.
