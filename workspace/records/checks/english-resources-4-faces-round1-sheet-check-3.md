# English Resources 4 - faces round 1 - sheet check 3

Time: 2026-12-22 10:32:00 +0700. Separate checker; nothing changed except these report files.

**Result: FAIL** - 2-e now passes (forehead, cheek in front of the ear and jaw all inside the 50% line; ear not blurred). One fault found: 2-c's upper forehead/temple lies outside its 50% line by 10-25 px (0.16-0.40 w) and is unblurred in the result - the same kind of fault that failed 2-e last time. Everything else passed.

## Faults
- **2-c** (22 (whole face inside the area); K29 measured): Upper forehead and temple outside the 50% line. On the original (full size), hair-to-skin edge at about y765-768 across x1686-1702; masks/2-c.png 50% line top at y777 (x1686), 778 (x1690), 780 (x1694), 784 (x1698), 793 (x1702). Gap 10-25 px = 0.16-0.40 w (w 62.2). Result pixels there are essentially unchanged from the original (e.g. x1694 y774: orig 92, result 89). Fix per item 15 / K34: add a hand rectangle over the forehead strip, about full x1678-1706, y763 to the current line (working /1.25: about x1342-1365, y610-622), set ~0.03 w in front of the measured edge (K30), then re-measure (K29). Front of the face (x<1676) and the cheek in front of the ear (line x1702-1704 at y797-821, ear at x1712-1724) are fine.

## Parts checked and passed
- 2-e re-measure (K29): forehead - skin edge (hair-to-skin midpoint) y756-764 across x64-84, 50% line top y758 across x64-88: inside, line 0-8 px onto hair (within feather reach)
- 2-e cheek/ear: 50% line left edge x54-56 at y776-840; ear x38-52; result-vs-q92 change on the ear 0-4 levels; ear stays sharp in the result - no spill
- 2-e jaw/chin: line bottom y844-852, left x54-59; area left of x52 below the ear is neck/shoulder in shadow, not face
- item 20: counts - 10 blurred (2-a..2-i, 3-a), 4 left by rule (5-a..5-d, drawing), 3 images with faces, 2 left off with no face (image1 sign, image4 divider line) - match faces.json and the sheet text
- item 20: 15 embedded images, all byte-identical (md5) to files: whole-sheet/image2,3,5, crops/ (10), left-off/image1, image4
- item 20: crops/2-e.jpg shows the new (raised) outline
- item 21: own re-implementation vs q92 recompression - changed pixels beyond 0.3 w of every area: image2 0, image3 0, image5 0
- item 21: left faces 5-a..5-d unchanged (changed share 0.0)
- item 21: every blurred face changed inside its area (mean diff 3.5-33.5; Laplacian detail reduced on every face)
- item 22 by eye at full size (original+line, result): 2-a, 2-b, 2-d, 2-e, 2-f, 2-g, 2-h, 2-i, 3-a - whole face inside, no sharp eye/nostril/mouth line, soft edge, no spill onto ears, neighbours or shirts beyond the feather
- item 22: 2-c - no sharp eye/nostril/mouth line, soft edge, no ear spill (fails only on the forehead, see faults)
- K38: image3.jpg and image5.jpg byte-identical to images-before-2e; image2 differs only around 2-e (diff>2 at x34-124, y744-798; diff>10 at x65-79, y764-768), within 2-e's 0.3 w reach of its area; no other face box changed
- K35: hand-fixed faces 2-a, 2-b, 2-d, 2-e, 2-g listed in the header as 'adjusted by hand after a separate check found a fault (not your answers)' and each labelled 'hand fix after the check' with reason; 'your 25 Oct answer applied: 0'; no hand fix called 'your answer'
- item 8: 2-c and 2-i named at the top as could-not-decide, red (blurred)
- no missed child faces: image2 checked whole at full size (all nine children found incl. the three at the back table); image3 one child; image5 a drawing (all its faces drawn, left by rule); image1 sign; image4 8-px line
- faces without a mesh listed (8) and match faces.json

## Parts failed
- item 22 / K29: 2-c whole face inside the area (forehead/temple)

## Notes (not faults)
- 2-i (mesh face): on the upper right (forehead toward the hair), the skin edge is about 4-8 px (0.06-0.12 w) beyond the 50% line; it is within the feather and the result is smoothly blended there with no features - passed, but borderline; worth looking at if 2-c is refixed.
- 3-a: the mesh outline runs down behind the sign that covers the lower face, so the sign letters in front of the chin are blurred - item 11 says what lies inside the outline is blurred (like a hand across the face); not a fault.
- check-measure.json lists 2-a, 2-d, 2-f, 2-g, 2-h as 'changed on only N%' (9-56%): these are small, low-contrast faces where blur changes little against the q92 noise threshold; by eye they show no sharp feature, and their mean change and detail reduction are positive. Not a fault, but the tool's 60% share is not a useful pass line for faces this small.
- image2 pixel changes vs images-before-2e reach a few px past 2-e's mask at x31-34 by <=2 levels: JPEG re-encoding of changed 8x8 blocks.
- Sheet header text says the oval is kept within 0.06 w of the hull; faces.json shows 0.12 w used on the sparse-label faces, as item 10 allows - a simplification in the header text, not a fault.
- Sheet still carries the 'NOT CHECKED YET' banner - expected until a pass is written.
