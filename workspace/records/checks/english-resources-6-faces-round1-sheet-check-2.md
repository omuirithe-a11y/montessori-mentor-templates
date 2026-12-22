# English Resources 6 - faces round 1 - sheet check 2

Checker: separate agent. Time: 2026-12-22 16:59:05 +0700. Sheet: /home/claude/r6/Resources 6 faces round 1.html (made 22 Dec 2026 16:58:27). Method v22 items 7, 8, 15, 20-23, K35, K38.

## Result: PASS

PASS. No face in any of the 3 images. 3-a (the inkwell's mouth) is left by rule and not blurred. Image 3 is identical to its q92 recompression, and the originals are unchanged. The sheet's counts (0 blurred, 1 left, 2 with no face) match faces.json and check-measure.json, and all 3 embedded images are byte-identical to their files.

## Parts checked and passed

- By eye at full size, every original image whole: image 1 is the writing-rope diagram (text only), image 2 an old handwritten document with signatures, image 3 a quill, inkwell, wooden pen case and embroidered disc. There is no face, child or adult, drawn or photographed, in any image.
- Item 7: 3-a is left by rule in faces/by_rule.json ('not a face: the round mouth of the glass inkwell'). faces.json marks it skipped with the same reason, and _checked is true.
- Item 21 image 3: images/image3.jpg is identical to the q92 recompression of media/image3.jpg (max difference 0, 0 px over 8), including the 3-a box. The inkwell is not blurred (Laplacian variance 14.2 in the original, 17.1 in the result). Nothing was changed.
- Images 1 and 2 have no result file; their originals in media/ are untouched (md5 218a3950..., a1fc6f9b...). Image 3's original is also untouched (579fffa5...).
- Item 20 embedded images: 3 of 3 byte-identical (md5) to their files: whole-sheet/image3.jpg 57aae3d2..., left-off/image1.jpg 85aed937..., left-off/image2.jpg 58f3536e.... crops/ and masks/ are empty, so no stale 3-a crop is left.
- Item 20 counts and text: the sheet says 0 faces blurred, 1 face left (3-a in grey with its reason) and 2 images with no face found (images 1 and 2, shown whole). This matches faces.json and check-measure.json (blurred 0, left 1, left off 2, 3 embedded and 3 identical).
- Item 20: the whole image 3 shows 3-a as a grey box (left) round the inkwell, not a red blurred area.
- Item 8: the sheet lists no undecided faces. Correct.
- Item 22: no blurred face, so there is nothing to look at by eye beyond the whole images.
- K35: 'your answer' 0, 'adjusted by hand' 0 and 'faces without a mesh' 0. Correct (no answers; 3-a was left by rule, not blurred by hand).
- NOT CHECKED banner present and left on.

## Faults

None.

## Notes (not faults)

- The Project doc claude/BLUR-METHOD-26-oct.md could not be read with the Projects tool from this session. I used the local copy BLUR-METHOD-26-oct-v22.md, the version the set file names.
- Item 15 does not apply (no answers). K29-K31 do not apply (no blurred area or hand cut). K38 is covered by the q92 comparison.
- The sheet says '0 faces blurred on 1 images' (the 1 is the image with a detection) and uses plural 'faces' for 1. The wording is awkward but not wrong.
- The letter 'a' by the grey box on the whole image 3 is very small. Cosmetic.
- faces/blur_edits.json still names 'v12'. Harmless with no answers.
- The first check (english-resources-6-faces-round1-sheet-check.md, FAIL: 3-a blurred) is replaced by this one. Its faults are fixed.
