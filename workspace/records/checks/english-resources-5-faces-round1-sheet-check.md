# English Resources 5 - faces round 1 - sheet check

Checker: separate agent. Time: 2026-12-22 17:04:04 +0700. Sheet: /home/claude/r5/Resources 5 faces round 1.html (made 22 Dec 2026 17:00:07). Method v22 (local copy BLUR-METHOD-26-oct-v22.md, md5 7ca85d81..., the version the set file names): items 7-8 (decisions by rule), 15, 20-23, K29-K31, K35, K38.

## Result: FAIL

FAIL. The blur itself passes items 20-22: whole faces inside, no sharp features, soft edges, nothing changed beyond the feather, and all 23 embedded images are byte-identical to their files. But the three blurred faces (5-b, 13-a, 16-a) are on stock photos from Foresight Montessori's online printable cards (foresightmontessori.com, "©2021 copyright all rights reserved" on every page). The builder's own note in faces/by_rule.json says so: "All 20 images are online printable cards ... no classroom photos". Item 7 leaves "images freely online, printed images (cards, charts, boards, posters)" by rule, and blurs "only children, in the classroom or on school activities". The owner applied this on 22 Dec 11:39 for Resources 4: "image 2 is an online image no blurring needed" (records/english-resources-4-EDITS.md). So by the agreed method these three faces should be grey, left by rule. If the builder was unsure, item 8 required them to be named at the top as "could not decide", but the sheet says "Faces I could not decide (red unless you say otherwise): none." Blurring them without saying so also goes against J28 ("choose an area ... for the owner without saying so").

## Parts checked and passed

- Every original image looked at whole by eye (downscaled to a long side of 1600 px from 4302-11176 px), with full-resolution crops of every photo that could hold a face:
  - Image 1: alphabet. Image 2: hat/box/pig/jet/cup card. Image 3: bat, pan, can, fan, kitten, bag. Image 4: word cards. Image 6: word families. Image 7: red cloth, wolf at a den, hamster. Images 9, 10, 11, 12, 14, 15, 17, 18, 19: word, letter and sentence cards (image 9 also has a jam jar, net and web). Image 21 (the page's image 20): a horizontal line. None of these has a face.
  - Image 5: 5-a is a man peering through torn paper (adult; full-resolution view). The 'dig' photo (crop x4750-7720, y660-2000 at full size) shows a gardener's arms and body with the head out of frame, so there is no face. 5-b is a girl behind a tree (a child).
  - Image 8: 8-a at full resolution is a display mannequin head with painted brows and plastic skin, wearing the wig. Correct, it is not a person.
  - Image 13: 13-a is an infant tipping a hat, with the eyes under the brim. The hen and cat are animals.
  - Image 16: 16-a is a child in a bath. The fan photo (crop x660-1920, y8770-10300) shows a hand and sleeve only, with background people out of focus and no face visible. The fox, pig and bat are animals. The toy car's cartoon face is an object face.
  - No face missed. The pass-2 candidates (faces/pass2.json: images 2, 7, 13, 16) are all objects or animals.
- media/ is byte-identical (md5) to the docx's word/media for all 21 files. The originals are untouched (image5 9ee83d8e..., image8 1444492a..., image13 25a65bc0..., image16 f75cf695...).
- Item 21, 5-b (w 683.3): the 50% line from masks/5-b.png runs x5499-6216, y6653-7361. Inside it, 77.8% of pixels changed by more than 8 levels (mean 23.9). The furthest change over 8 levels lies 0.129 w beyond the line, against a limit of 0.3 w. Laplacian variance in the box is 57.8 in the original and 26.0 in the result.
- Item 21, 13-a (w 454.2): line x2039-2634, y1344-1878. 97.2% changed inside (mean 49.0). Furthest change 0.156 w beyond the line. Laplacian variance 1280.2 in the original, 4.8 in the result.
- Item 21, 16-a (w 378.7): line x1407-1823, y3154-3609. 90.1% changed inside (mean 22.9). Furthest change 0.124 w beyond the line. Laplacian variance 61.4 in the original, 12.7 in the result.
- Item 21, beyond 0.3 w of every line against a q92 recompression of the original: images 5, 13 and 16 differ by at most 0, and no pixel differs by more than 8. Image 8 is identical to its q92 recompression everywhere. Left faces: 5-a box max diff 0 and 8-a box max diff 0. Neither is within a blurred face's feather.
- Item 22, by eye at full size (original with the 50% line, original, result) for all 3 blurred faces:
  - 5-b, 13-a, 16-a: the whole face is inside the line and no eye, nostril or mouth line is sharp. The edge is soft and nothing beyond the feather is blurred.
  - 5-b: the ear and earring are left sharp, outside the line.
  - 13-a: the hat brim inside the outline is blurred (allowed by item 11). The hands and the red bracelet are sharp.
  - 16-a: the ear, the hair and the toys are sharp.
- Item 20 embedded images: all 23 are byte-identical (md5) to a file:
  - whole-sheet/image5, image8, image13, image16
  - crops/5-b, 13-a, 16-a
  - left-off/ x16
- Item 20 counts: the sheet says 3 blurred (5-b, 13-a, 16-a), 2 left (5-a, 8-a, in grey with their reasons), 4 images with faces, and 16 shown whole with no face. This matches faces.json and check-measure.json (23 embedded, 23 identical, blurred 3, left 2, left off 16).
- Item 20 whole images: image 5 shows 5-a as a grey box and 5-b in red.
- K29-K31: no hand cut or hand rectangle (blur_edits.json has no answers), so there is nothing to measure beyond item 21.
- K35: 'your answer' 0, 'adjusted by hand after a check' 0 and 'faces without a mesh' 0. Correct: all three faces have a mesh, as faces.json notes.
- K38: first check of this sheet, so there is no earlier version to compare.
- Item 15: no answers yet. Does not apply.
- NOT CHECKED banner present and left on.

## Faults

1. Items 7 and 8 (and J28): 5-b, 13-a and 16-a are children in stock photos on freely online, printed cards, which item 7 leaves by rule. The owner confirmed this for an online image on 22 Dec, for Resources 4 image 2. They are blurred without being named as undecided ("Faces I could not decide: none"). The builder should either leave them by rule (grey, reason "freely online printed card") or name them at the top as faces Claude could not decide, red unless she says otherwise. Then the sheet is remade and checked again.

## Notes (not faults)

- The Project doc claude/BLUR-METHOD-26-oct.md cannot be read from this session. I used the local copy v22, which is identical in /home/claude/mm/faces and in workspace/faces.
- media/image20.gif (623 x 2 px, a horizontal-line picture used 4 times in the docx) is not on the sheet and not counted. image21.png (another line) is shown as 'Image 20'. Neither can hold a face. The count of images left off (16) leaves the gif out.
- The sheet says '3 faces blurred on 4 images': the 4 counts the images with any detection, including image 8, which has no blur. The wording is awkward.
- faces/blur_edits.json still names 'v12'. Harmless with no answers.
- RetinaFace and YuNet points differ by 0.12-0.14 w on all three faces. This is reported on the sheet as item 5 requires.
- If the owner chooses to blur these children anyway, the blur as made passes items 20-22 and could stand.
