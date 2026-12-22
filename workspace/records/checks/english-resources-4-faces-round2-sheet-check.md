# English Resources 4 - faces round 2 sheet check

Sheet: /home/claude/r4/faces-round2.html (made 14:40:00)  
Checked: 2026-12-22 14:40:31 +0700 by a separate agent (it changed nothing). Method: BLUR-METHOD-26-oct v22, items 15, 17, 20-23 and K29-K31, K35, K38.  
Owner's answer (22 Dec 11:39-11:41): image 2 needs no blurring; 3-a's blur went too far down over the characters, and the oval should be precise and focused on the eyes.

## Result: PASS

PASS. Every fault from my earlier round-2 checks is fixed. The header names her 22 Dec answer and lists all 10 faces; its counts match the sheet and it lists the images not shown. 3-a has a red line stating its band action. Only images 2 and 3 are shown. Image results: image 2 unblurred (max 0 against q92 of the original); 3-a cut to a soft band round the eyes and brows, with the characters untouched and no sharp eye or brow line; image 5 unchanged; K38 shows only image 2 and 3-a changed. All 3 embedded images are byte-identical to their files.

## Faults
- None.

## Parts checked and passed
- Sheet remade 14:40:00. Result images unchanged and byte-identical to the ones measured in the first round-2 check (md5: image2 6cc96756..., image3 c5c46b67..., image5 82bbcc37...). The 3-a mask's 50% line is unchanged: x736-1103, y501-643, 51,584 px.
- Item 21/22 image 2: equal to q92 of the original (max 0); no blur anywhere. All nine faces 2-a to 2-i are labelled 'left unblurred by your answer'.
- 3-a Chinese characters unchanged against q92 of the original: glyph pixels max 6, rows from y700 down 0. The only changes are up to 11 levels on the sign's white top border (y660-666), inside the feather.
- 3-a eyes and brows fully blurred (Laplacian variance 1.2-1.7, against 4.2-20.9 in the original). No sharp eye or brow line, only soft shading.
- 3-a band is precise round the eyes and brows (margins about 0.06-0.07 w) with a soft edge. Nothing changed beyond 0.058 w of the 50% line (feather reach 0.13 w, limit 0.3 w).
- Rest of 3-a's face, plainly: no identifying feature stays sharp. Still sharp: the plain forehead, the hairline and hair, the face outline at the temples, and a thin strip of plain skin above the sign. The nose and mouth are behind the sign.
- K29-K31: the 50% line was read from masks/3-a.png. All cut steps are 0.25 w or longer (over 0.15 w) and the measured line confirms they took effect.
- K38 against images-before-answer1: only image 2 and the 3-a area changed. Image 5 is byte-identical.
- Image 5 (drawing) unchanged: byte-identical to the version before the answer, and equal to q92 of the original.
- Item 20 embedded images: 3 of 3 byte-identical (md5) to whole-sheet/image2.jpg, whole-sheet/image3.jpg and crops/3-a.jpg.
- Item 20 counts: the header's description line matches what is shown (1 face blurred, 3-a; 9 faces left by her answer, 2-a to 2-i) and lists what is not shown (image 5, 4 faces left by rule as a drawing; images 1 and 4, no face found). This agrees with faces.json.
- Item 20/K35: the header names her answer (22 Dec 2026 11:39-11:41) and the 10 faces it was applied to. Hand fixes after a check: 0, correct.
- Item 15/J28: 3-a's red line states the action taken (band round the eyes and brows; cuts at the sign's top edge, above the brows and at the sides; soft edge 0.04 w; grown 0.01 w). It matches the set file and the measured mask.
- Item 17/J28 scope: only the images her answer changed are shown (image 2 with its faces listed as left; 3-a original beside result). Images 1, 4 and 5 are not re-shown, and the faces left there are listed.
- K35: 'your answer' is used only with her exact words (3-a word for word) and on the image-2 faces she asked to leave. Nothing is labelled 'hand fix'.
- NOT CHECKED banner present, as expected before release.

## Notes (not faults)
- 3-a's caption still begins with 'mesh outline (yellow) + skin labels' before the red line. The red line makes the area clear; the old words could be dropped. Not a fault.
- On the whole image 3, the letter 'a' is drawn so small that it reads as a red dot. Cosmetic, and the same as round 1.
- Earlier round-2 results replaced by this one: 11:44 FAIL (3 faults), 14:39 FAIL (1 fault). All of those faults are fixed.
