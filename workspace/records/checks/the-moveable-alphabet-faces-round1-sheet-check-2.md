# The Moveable Alphabet (Resources 8): faces round 1, sheet check 2 (19-a hand fix)

- Sheet: /home/claude/r8/Resources 8 faces round 1.html, remade 22 Dec 2026 21:50
- Checked: 23 Dec 2026, 05:57 +0700, by a separate checker. Nothing in the run was changed. Temporary files are in /tmp/fc8c.
- Method: BLUR-METHOD-26-oct-v22.md, items 21, 22, 29-38 (local copy; the Project doc could not be read from here)
- Result: **FAIL** (also written to /home/claude/mm/blur2/m_the-moveable-alphabet/faces/sheet-check.json)

## Faults
1. **19-a, area below the chin.** Measurements are on the full-size original, where w = 553 px. The 50% line comes from masks/19-a.png, channel 0 as OpenCV reads it, offset by the crop to y + 146. Below the chin the line sits at y 1285-1330 across x 760-960. The face's lower edge, where the skin meets the sweater, is at y 1240-1255. So the line runs 0.07-0.15 w past the face, which is over the 0.06 w allowance. At x 860-900 the overrun is about 80 px (0.145 w). The first check reported this, but the fix only cut the far side, at the hair.
2. **19-a, top of the left cheek.** A strip of skin lies outside the 50% line: x 618-641, y 1050-1089, 473 px in all, up to 0.035 w deep. The skin there starts at x 618-623, while the line is at x 629-642. The added rectangle starts at x 640. The cause is the "skin line at x 625" taken from the first check: it does not fit this part of the cheek. At y 1150 that check put the skin edge at x 625, but the lit skin there actually starts at x 653. By eye the strip is softened, because it lies in the feather, but by measure the face is not wholly inside.
3. **Labelling, item 35.** The 19-a note on the sheet reads "your answer: hand fix after the check ...". The header counts it as "your answer applied, 1: 19-a" and gives "hand fixes ... 0: none". The fix should carry the label "hand fix after the check" only, be counted as hand fixes 1: 19-a, and leave "your answer" at 0. The same "your answer:" prefix is in faces.json, image20.jpg, faces[0].notes.

## Passed
- **Item 38.** Of the 9 result images, only image20.jpg differs from /tmp/r8img-before/ (md5).
- **Side margins.** The left line is at x 623-630 for y 1075-1200. From y 1090 down, the lit cheek starts 0-0.09 w inside it. The right line is at x 976-977 against a face edge of about 960 (0.03 w), so the hair-side cut worked.
- **Item 21.** Compared with a q92 recompression of the original, 0 pixels changed by more than 3 beyond 0.3 w. The furthest changed pixel is 0.245 w out, and 90% of the pixels inside the 50% area changed by more than 8.
- **Item 22, by eye at full size.** No sharp eye, nostril or mouth line; the eyelashes and the glasses edge are soft smudges, and the edges are soft.
- **Embedded images.** All 30 are byte-identical to their files in whole-sheet/, crops/ and left-off/. The NOT CHECKED banner is present.

## Notes (not faults)
- left-off/image20.jpg (21:43) is stale: the sheet does not use it.
- Suggested repair, from measurements: add a bottom cut about 0.03 w below the chin edge, at about y 1270 across x 740-960. Extend the left rectangle to about x 600 for y 1040-1095. Then fix the label and the counts, re-read the 50% line (item 29), remake the sheet and recheck.
