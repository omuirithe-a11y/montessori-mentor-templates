# english-resources-4 - faces round 1 - sheet check

Sheet: /home/claude/r4/faces-round1.html  
Run: /home/claude/mm/blur2/m_english-resources-4/  
Checked: 2026-12-22 10:03:49 +07 (clock), by a separate agent, method BLUR-METHOD-26-oct v22, items 20-23 and K.  

## Result: FAIL

FAIL. Items 20 (counts and bytes) and 21 (pixel check) pass. Item 22 fails on 5 of the 10 blurred faces in image 2 (2-a, 2-b, 2-d, 2-e, 2-g): each has no mesh and no skin labels (cover 0.00), so the oval is held within 0.12 w of the hull of the five points, and that leaves forehead, cheek or chin outside the area. 2-c, 2-f, 2-h, 2-i and 3-a pass. The rules check finds the by_rule note naming two undecided faces (with stale letters) while the sheet says 'none'. Drawings 5-a..d, the three back-table extras, and 'no missed child faces in any image' are all confirmed.

## Faults

- **2-a** (item 22): Whole face not inside the area. 50% line (masks/2-a.png ch0) spans x325-344, y514-543; the forehead (about y500-514) and the lit near cheek (bright to about x355 at y525) lie outside, 0.25-0.4 w past the line, and look the same in the result as in the original. Cause: no mesh, labels cover 0.00, so the oval is held within 0.12 w of the hull of the five points, which sit at the front of the face.
- **2-b** (item 22): Whole face not inside the area. 50% line x809-832, y613-641; the skin runs about x802-840 at y630 and down to the chin at about y650, so both cheek edges (about 0.2 w each) and the chin are outside. No mesh, labels 0.00, oval held to the hull of the points.
- **2-d** (item 22): Whole face not inside the area. 50% line x263-287, y521-552; the lit near cheek and cheekbone (bright x248-262 at y535) and the forehead (about y505-520) are outside, about 0.3-0.5 w, and unchanged in the result. Both detectors put all five points on the right-hand part of the face (x268-282), and the oval is held near them.
- **2-e** (item 22): Whole face not inside the area. 50% line x76-113, y791-841; the cheek between the ear (about x30-40) and the area (skin bright from x40 to x76 at y815) and the top of the forehead (about y775-791) are outside, about 0.5 w, unchanged in the result. No mesh, labels 0.00.
- **2-g** (item 22): Whole face not inside the area. 50% line x1108-1134, y430-453; the face runs down to about y468 (skin bright along x1121 to y468) and from about x1100 to x1138, so the lower third of the face (about 0.38 w) and the left edge (about 0.15 w) are outside, unchanged in the result. Hand-added box 1101-1141 x 419-456 ends above the chin. The original is very soft and shows no sharp eye, nostril or mouth line anywhere, so the face was not identifiable before or after; the fault is coverage, not sharpness.
- **image 2 (c, i)** (item 8/16 (rules check)): by_rule.json _note says 'c and f, the two reclining at the right, may be older - not certain they are adults, so blurred and named, item 8'. The sheet header says 'Faces I could not decide (red unless you say otherwise): none'. The letters in the note are also stale: in faces.json and on the sheet, f is a back-table child and the two reclining girls are 2-c and 2-i. Either name 2-c and 2-i as undecided at the top of the sheet, or correct the note.

## Passed

- 20: counts. 15 embedded images: 3 whole-image renders, 10 face crops, 2 left-off images. Each is byte-identical (SHA-256) to whole-sheet/, crops/ or left-off/. 10 faces blurred on 3 images, 4 faces left, 2 images left off (1: sign, 4: 8 px divider line); the header matches faces.json. media/ originals are byte-identical to the docx word/media, and the Word order is image1-5 with no rotation.
- 21: on the full result images (images/*.jpg) against a q92 recompression of media/, 0 pixels differ anywhere further than 0.3 w from the ungrown area (ch0 eroded 0.03 w) in images 2, 3 and 5 (max diff 4, 0, 0). Left faces 5-a..d: 0 change in the box. Image 5 is unchanged throughout. Every blurred face moved at least halfway to its blur on 95-100% of the blur-visible pixels inside its 50% area. The tool's low 'changed share' (2-g 13%, 2-h 9%) comes from originals so soft that a blur changes almost nothing; it does not show a missing blur.
- 22: faces 2-c, 2-f, 2-h, 2-i, 3-a pass the standard: no sharp eye, nostril or mouth line; face inside the area within about 0.1 w; soft edge; nothing changed beyond the feather. 2-c's ear is left out, as it should be.
- Rules: 5-a..d are figures in a printed U.S. Department of Education chart (drawings), correctly left. extra_faces 2-f, 2-g, 2-h are real children at the back table. Image 1 (sign), image 3 (one child; the book cartoon is a drawing) and image 4 (divider line) have no missed faces. Image 2 has nine children and all nine are lettered; no child face is missed.

## Notes (not faults)

- Coverage: with only 10 blurred faces, the 30-random, ten-smallest and measure-flagged sets together are all 10 blurred faces, and every one was examined at full size (5-8x, plus contrast-stretched views). The 4 left faces were also examined.
- 2-f: the 50% line ends at y442 and the chin shadow starts at about y446 (about 0.1 w short). 2-h: the line ends at y479 and the chin at about y482-484 (about 0.1 w short). The originals have no features at all, so both are judged properly blurred. These two were the tool's flags.
- 3-a: the area takes in the lettering of the sign the child holds in front of her mouth (the characters in the top row are blurred). That is the method as written ('a hand across the face included'), but the owner may notice it.
- 2-c: a small white object in front of the face at about x1668, y828 lies inside the 50% line and is blurred.
- hand_points.json does not exist in the run folder. The hand points for 2-f, 2-g and 2-h are in extra_faces.json as 'lm'.
- The sheet header says the oval is kept 'within 0.06 of the face width' of the hull. For the eight faces without labels, faces.json records 0.12 (item 10's rule for labels under a tenth). The header is incomplete, not wrong in effect.
- Every image 2 face is soft in the original (a low-resolution source), so 'no sharp eye/nostril/mouth line' is met everywhere. The faults above are about how much of the face the area covers.
- Item 23 asks for the report in the Project under claude/checks/. This checker cannot reach the Project; the report is saved at the path the caller gave.

## How it was checked

- Embedded images were decoded from the HTML and SHA-256 matched against every file in the run folder and /home/claude/r4.
- Pixel check: result = images/imageN.jpg; reference = cv2 q92 re-encode of media/imageN.jpg. The 'allowed' zone is each face's masks ch0 (measured to be the 50% blend line: median blend about 0.55 on its edge), eroded 0.03 w and then dilated 0.3 w. Any pixel change >12 outside the zone would be a fault; none was found (max 4).
- By eye: each face rendered at 5-8x with the ch0 (50%) and ch2 (reach) outlines, original | outline | result, plus contrast-stretched versions. The skin edges named in the faults were measured on row and column brightness profiles of the original (K29), not read by eye alone.
