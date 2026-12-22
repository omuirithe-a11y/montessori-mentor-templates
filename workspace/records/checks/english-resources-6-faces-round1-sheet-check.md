# English Resources 6 - faces round 1 - sheet check

Checker: separate agent. Time: 2026-12-22 16:55:10 +0700. Sheet: /home/claude/r6/Resources 6 faces round 1.html (made 22 Dec 2026 16:54:07). Method v22 items 7, 8, 15, 20-23 and the K items that apply (K29-K31 and K35 do not apply: no hand fixes and no answers; K38 does not apply: no earlier version).

## Result: FAIL

FAIL. None of the 3 images holds a face, but the sheet blurs one. YuNet wrongly found a "face" (3-a, score 0.728) on the mouth of the glass inkwell in image 3. It was blurred and the sheet counts it as 1 face blurred. Image 3 is therefore changed, and the sheet's counts and text are wrong.

## Parts checked and passed

- By eye at full size, every original image whole: image 1 (writing-rope diagram, text only), image 2 (old handwritten document with signatures), image 3 (quill, inkwell, wooden pen case, embroidered disc). No face, child or adult, drawn or photographed, in any of them.
- Item 20 embedded images: 4 of 4 byte-identical (md5) to their files: whole-sheet/image3.jpg c50a5759..., crops/3-a.jpg c9c8e90e..., left-off/image1.jpg 85aed937..., left-off/image2.jpg 58f3536e....
- Originals in media/ (image1 218a3950..., image2 a1fc6f9b..., image3 579fffa5...) are the source images; images 1 and 2 have no result file and are shown only as left-off previews.
- NOT CHECKED banner present and left on.
- Item 8: no undecided faces; the sheet says none. Correct.
- K35: 'your answer' 0 and 'adjusted by hand' 0. Correct, since there are no answers or hand fixes.

## Faults

- Item 7/21/22: 3-a is not a face. It is a YuNet false detection (score 0.728) on the mouth of the glass inkwell, where the quill goes in, in image 3 (a quill pen, inkwell and pen case). The builder's own note in faces/by_rule.json says image 3 has 'no face' and 'No extra faces', but faces.json and the sheet treat 3-a as a blurred face.
- Item 21: the result image images/image3.jpg is changed. The inkwell's mouth is blurred (against the original: max change 115 levels; 29,654 px changed by more than 12, x658-1164, y787-1194 at 2000 px). A set with no face must be left unchanged.
- Item 20: the sheet's counts are wrong for this set. It says '1 faces blurred on 1 images' and 'Faces without a mesh, 1: 3-a', and shows image 3 as a face image with crop 3-a. The correct counts are 0 faces blurred and 3 images with no face found (images 1, 2 and 3), all shown whole at the end. check-measure.json and faces.json repeat the same wrong count (faces_blurred 1).
- Item 7: 3-a is not listed in by_rule.json or answers as an object 'face', so nothing in the set records it as not a face (set file candidates_ok is empty).

## What a passing sheet needs

Record 3-a as not a face (an object, item 7) and leave image 3 unblurred. Then the sheet should read 0 faces blurred, with all 3 images shown whole under 'no face found', and no result image different from its original.

## Notes (not faults)

- The Project doc claude/BLUR-METHOD-26-oct.md could not be read with the Projects tool from this session; the local copy BLUR-METHOD-26-oct-v22.md (the version the set file names) was used.
- faces/blur_edits.json names 'BLUR-METHOD-26-oct.md v12', older than v22; harmless here with no answers.
- pass2 candidates in images 1 and 2 are lettering and handwriting, as by_rule.json says.
- The sheet still has the NOT CHECKED YET banner. I left it on. The sheet was not released.
