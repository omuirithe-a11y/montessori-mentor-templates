# English Resources 4 - faces round 1 - sheet check 4

Checker: separate agent. Time: 2026-12-22 11:11:45 +0700. Sheet: /home/claude/r4/faces-round1.html (made 22 Dec 2026 11:08:49). Method v22 items 8, 15, 20-23, K29-K31, K35, K38.

## Result: PASS

PASS. 2-c's hand rectangle worked: the 50% line now tops out at y761-763 across x1680-1704, 3-6 px (0.05-0.10 w) onto the hair above the measured hair-to-skin edge (y764-770); the ear (x1712-1724) is untouched (change vs before 0-2 levels, vs q92 at most 4). Only 2-c changed since images-before-2c. Every other part of items 20-23 passed.

## Parts checked and passed

- K29 2-c forehead: skin edge (hair-to-skin midpoint, original) y764-765 at x1688-1696, y767 at x1700, y769-770 at x1704; 50% line top y761 at x1684-1700, y762 x1702, y763 x1704, y765 x1706: whole forehead inside, line 3-6 px (0.05-0.10 w, w 62.2) onto hair, within the feather's reach
- K29 2-c temple/cheek (right side): skin-to-hair edge x1707 (y775), x1703 (y780), x1700 (y785), x1699-1700 (y790), x1704 (y795), x1705 (y800); 50% line right edge 1706, 1702, 1700, 1701, 1702, 1703: line on the skin edge or within 2 px (0-0.03 w); no features there; result soft
- K29 2-c front of face: 50% line left edge x1666-1677 lies beyond the dark profile edge (e.g. y775 dip at x1674-1676, line 1673; y765 dip x1682-1686, line 1677)
- K29 2-c chin: line bottom y843-845 at x1678-1698, at the chin/collar transition; unchanged from the passed previous check
- 2-c ear x1710-1730 y795-835: diff vs images-before-2c max 2 (mean 0.007); vs q92 of original max 4; Laplacian variance original 13.8 / result 15.8 - ear not blurred
- 2-c neighbours: 2-i box (x1462-1529, y794-861) unchanged vs before (max diff 0); all other face boxes in image2 max diff 0
- K38: image3.jpg and image5.jpg byte-identical to images-before-2c; image2 differs only at x1664-1728, y735-799 (diff>10 only x1677-1705, y762-779, all inside the 2-c line); the 154 px changed beyond 0.3 w of 2-c's line are <=3 levels, in the 8x8 JPEG blocks next to changed blocks (re-encoding)
- item 20 counts: 10 blurred (2-a..2-i, 3-a), 4 left by rule (5-a..5-d, drawing), 3 images with faces, 2 left off (image1, image4) - match faces.json, check-measure.json and the sheet text
- item 20: 15 embedded images, every one byte-identical (md5) to a file: whole-sheet/image2,3,5; crops/ x10; left-off/image1, image4
- item 21: vs q92 recompression of originals, changed pixels beyond 0.3 w of every 50% line: image2 none >8 (max 4), image3 max 0, image5 max 0
- item 21: left faces 5-a..5-d unchanged (image5 identical to its q92 recompression)
- item 21: every blurred face changed inside its area (mean change 3.3-33.5)
- item 22 by eye at full size (original with line, original, result): 2-a, 2-b, 2-c, 2-d, 2-e, 2-f, 2-g, 2-h, 2-i, 3-a - whole face inside, no sharp eye/nostril/mouth line, soft edge, no spill onto ears, hair, neighbours or clothes beyond the feather
- K35: 2-c now listed in the header with 2-a, 2-b, 2-d, 2-e, 2-g (6) as 'adjusted by hand after a separate check found a fault (not your answers)', and labelled 'hand fix after the check' with its reason; 'your 25 Oct answer applied, 0'; no hand fix called 'your answer'
- item 8: 2-c and 2-i named at the top as 'could not decide (red unless you say otherwise)', both blurred; set file 'undecided' matches
- no missed child faces: image2 whole - nine people, all nine blurred (incl. the three at the back table); image3 one child; image5 drawing; images 1 and 4 no face
- faces without a mesh listed (8: 2-a..2-h) match faces.json

## Faults

None.

## Notes (not faults)

- 2-c temple/cheek: the 50% line sits on the skin edge rather than ~0.06 w in front of it (K30 allowance) between y775 and y800; skin there gets about half blend and the feather beyond; no features, looks soft - passed as in the previous check.
- 2-c sheet label reads 'mesh found but not on this face: area = skin labels + oval' (faces.json: mesh failed the position tests) - consistent.
- 2-i: previous check's borderline note (upper right forehead 4-8 px beyond the line, inside the feather) still applies; unchanged.
- check-measure.json still flags 2-a, 2-d, 2-f, 2-g, 2-h as 'changed on only N%': small, low-contrast faces in an already soft original; by eye no sharp feature. Not a fault.
- 3-a: sign letters in front of the chin blurred, inside the mesh outline (item 11). Not a fault.
- Sheet still carries the NOT CHECKED YET banner - expected until release.
