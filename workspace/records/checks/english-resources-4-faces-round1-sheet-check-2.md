# English Resources 4 - faces round 1 - sheet check 2

Checked 2026-12-22 10:25:10 +07 by a separate agent (changed nothing in the run). Sheet: /home/claude/r4/faces-round1.html. Method: BLUR-METHOD-26-oct-v22.md items 8, 15, 20-23, K29-K31, K35, K38.

## Result: FAIL (one face)

FAIL on one face. Items 20, 21, K35, K38 and the undecided naming pass; 2-a, 2-b, 2-d, 2-g now have the whole face inside the 50% line by measurement. 2-e is fixed on the cheek and chin but the top of its forehead (about 0.13-0.17 w, y762-775 across x64-84) is still outside the 50% line, blended only 10-40%. No missed faces.

## Fault

- **2-e** (item 22 (K29)): Top of the forehead still outside the area. Measured on the original (media/image2.jpg), the lit forehead meets the darker shaved scalp at y762-766 across x64-84 (brightness midpoint: x68 rises 86->120 between y755 and y767; x76 73->114 between y755 and y767; x84 58->112 between y755 and y770). The 50% line (masks/2-e.png ch0) has its top at y774-775 there, so a band about 9-12 px (0.13-0.17 w, w=69) of forehead lies inside the skin edge but outside the line; the blend there is only about 10-40% (estimated against a full blur of sigma 0.12 w). The hand rectangle's top (working y620.8 = full y776) was set at the first checker's estimate of y775, which this measurement puts about 10 px too low. Suggested fix: raise the forehead rectangle's top to about full y760 (working 608) over full x58-92 (working 46.4-73.6), not further left than x54 so the ear stays out; then read the 50% line again.

## Passed

- 20 counts: 15 embedded images (3 whole renders, 10 face crops, 2 left-off images), each SHA-256 byte-identical to a file in whole-sheet/, crops/, left-off/; 10 blurred faces on 3 images, 4 left (5-a..d), 2 images left off (1 sign, 4 an 8 px line) - matches faces.json and the sheet header. Crops and renders are from the current results (made 10:20:41-43, after the masks and images).
- 21 pixel check: images/*.jpg against a q92 recompression of media/: no pixel differs by more than 5 anywhere further than 0.3 w from any blurred face's ungrown area (ch0 eroded 0.03 w) in image 2; 0 in images 3 and 5. Left faces 5-a..d: 0 change in their boxes. Inside each 50% line 97-99% of blur-visible pixels moved at least half way to the blur on the five fixed faces (75-87% on the very soft 2-f, 2-g, 2-h, unchanged since the last check).
- K29 measured, 2-a: line x325-357, y500-548; lit near cheek ends ~x355 (line 2 px beyond), forehead/hair midpoint y496-497 (line ~3-4 px, about 0.1 w, inside - within the tolerance the last check used for 2-f/2-h), chin covered to y548. Left edge at the shadowed side ~x323-325. No spill onto the neighbour 2-d or the teal shirt beyond the feather.
- K29 measured, 2-b: line x802-840, y606-649; forehead edge ~y606-607, both cheek edges at x802/x840, chin to y649 where the shirt begins. The feather touches the white collar at lower left only within its reach. Pass.
- K29 measured, 2-d: line x246-287, y503-559; lit cheek starts x246-248, forehead edge ~y501-503, chin fades by y561, right side in shadow to x287. Pass.
- K29 measured, 2-e (sides and chin): left edge x54 sits at the front of the ear (ear dark x42-52, skin rising at x53-54); the area under the ear (x30-55, y815-850) is jaw angle and neck, continuing behind the ear, and is rightly left; chin and lower face inside to y852; right edge x113 at the shadowed side. Only the forehead top fails (see faults).
- K29 measured, 2-g: line x1103-1134, y430-467; face edge left ~x1100-1103, chin ~y467-469, hair above y428. Pass. Original has no features.
- 22 by eye at full size (10x zoom, gridded): all 10 blurred faces - no sharp eye, nostril or mouth line on any; edges soft; nothing blurred beyond the feather. 2-a, 2-b, 2-d, 2-g whole face inside. 2-c, 2-f, 2-h, 2-i, 3-a unchanged since the previous check (pixel-identical) and still pass.
- K38: images-before-add vs images: image3.jpg and image5.jpg byte-identical; image2.jpg changed on 17,183 pixels, every one within 1 w of the boxes of 2-a, 2-b, 2-d, 2-e, 2-g; zero changed pixels near 2-c, 2-f, 2-h, 2-i or anywhere else.
- K35: each of 2-a, 2-b, 2-d, 2-e, 2-g carries 'hand fix after the check' with its reason, and the header lists 'Faces I adjusted by hand after a separate check found a fault (not your answers), 5: 2-a, 2-b, 2-d, 2-e, 2-g'. No 'your answer' wording on any face ('your 25 Oct answer was applied, 0: none').
- Item 8: header names 'Faces I could not decide (red unless you say otherwise): 2-c, 2-i'; by_rule.json note now uses the right letters.
- Missed faces: image 2 has nine children, all lettered (a, b, d, e front; f, g, h at the back table; c, i reclining at right); image 1 a sign; image 3 one child (a); image 4 an 8 px line; image 5 a drawing with four figures left by rule. None missed.

## Notes (not faults)

- Masks hold a binary 50% line (0/255), crop-sized, placed at faces.json 'crop'. Hand rectangles in the set file are in the 1600 px working coordinates (x1.25 to full size).
- 2-a's forehead top is about 0.1 w inside the brightness midpoint; within the tolerance the previous check used, not a fault, but the closest of the four passing fixes.
- 2-e: the first check put the forehead top at y775 and the cheek from x40; this check measures the forehead edge higher (y762-766) and finds x40-53 is ear and the neck below it, so the worker was right not to take the area to x40.
- Items 23 asks for the report in the Project under claude/checks/; this checker cannot reach the Project and saved it at the path given.
- 3-a still blurs the top row of the sign's lettering in front of her mouth (as the method says); 2-c still blurs a small white object at ~x1668,y828. Noted previously.
