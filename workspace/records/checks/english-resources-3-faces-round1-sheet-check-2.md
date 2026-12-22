# English Resources 3: faces round 1, sheet check 2 (after the 1-a fix)

- **Checker:** a separate agent that did not do the work. Nothing was changed except this report and `faces/sheet-check.json`.
- **Sheet:** /home/claude/r3/faces-round1.html, made 22 Dec 2026 09:46:38.
- **Run folder:** /home/claude/mm/blur2/m_english-resources-3/
- **Method:** BLUR-METHOD-26-oct-v22, items 20-23, K29, K33, K35, K38.
- **Time:** 2026-12-22 10:02 +07:00, read from the clock.

## Result: FAIL (2 faults, both on face 1-a)

### Fault 1: 1-a, items 22 / K29 / K33. The blur still runs onto the neck and the collars
The hand points (RetinaFace's landmarks, copied) changed only 51,283 pixels of image 1, by at most 16 levels. The bottom of the area is the face mesh's outline, and item 9 keeps at least that outline. The points do not move it. MediaPipe puts the chin on the neck.

Measured on masks/1-a.png channel 0 at full size (w = 481.8 px):

- **The 50% line below the mouth:** it is 0.12-0.17 w below the lower lip at the mouth columns. On this bowed head the chin is just under the lip (RetinaFace's box ends there), so the line is about 0.1 w past the chin. The K30 allowance is 0.06 w. The 10% line reaches almost to the collar's V.
- **The collars, against the q92 original (now, with before the fix in brackets):**
  - Right collar: mean change 29.6 (29.6); 97% (97%) changed by more than 10 levels.
  - Left collar: mean change 18.5 (15.6); 42% (39%) changed by more than 10 levels. Its upper band, rows 515-560, lies inside the 50% line.
- **The right side:** within the allowance (0.02-0.07 w past the collar's inner edge).
- **By eye:** the whole face is inside the area, no sharp eye, nostril or mouth line remains, and the edge is soft. The fault is only where the area stops.

Fix suggested by K33's other branch:
1. Cuts along the measured chin and jaw edge, about 0.03 w in front of the skin (K30), with steps at least 0.15 w long (K31).
2. Re-measure the 50% line (K29).
3. Compare pixel by pixel (K38).

The copied nose point is not on the nose tip. It lies on the upper lip, about 0.09 w below and left of the tip, next to the left mouth point. hand_points-why.txt says the points are on the real features, but they were not checked.

### Fault 2: 1-a, K35 / item 15. The fix is not labelled on the sheet
- Under 1-a the sheet says only "mesh outline (yellow) + skin labels".
- The header says "Faces I adjusted by hand after a separate check found a fault (not your answers), 0: none".
- But 1-a was given hand points after the 09:45 check.

## Parts that passed
- **Counts (item 20):**
  - 8 faces blurred, 10 left, 11 images with faces, 9 left off (images 3, 5, 14-20).
  - The sheet, faces.json and check-measure.json agree.
- **Embedded images (item 20):**
  - All 28 are byte-identical (SHA-256) to files in whole-sheet/, crops/ and left-off/.
  - All of those files were written after hand_points.json and before the sheet (K37).
- **Pixel check (item 21, my own measure against cv2 q92 of the originals in media/):**
  - Every blurred face changed in its box and area.
  - Every left face is unchanged (maximum difference 0).
  - Beyond 0.3 w of the 50% lines, 271 / 9 / 377 pixels in images 1 / 10 / 11 differ, by at most 3 / 2 / 5 levels. All lie within 20 px of the limit (JPEG block spill).
  - Beyond that, nothing differs.
- **K38:**
  - 10 of 11 result images are byte-identical to /home/claude/r3/images-before-1a-fix/.
  - image2.jpg changed only inside full x 1023-1447, y 824-1207, the lower left of 1-a.
  - Nothing changed near 1-b or 1-c.
- **By eye, all seven other blurred faces at full size (1-b, 1-c, 10-a, 10-b, 11-a, 11-b, 11-c), including the smallest (1-b 50 px, 11-c 51 px):**
  - No sharp features, the edges are soft, and nothing lies beyond the feather.

## Notes (not faults)
- **11-c:** the area runs onto the neighbour's red hood, within the feather, as noted at 09:45. Image 11 has not changed since then. The owner should look at it.
- **The header's 25 Oct wording** is still there, which is harmless.
- **Where this report is saved:** this checker has no Projects tool and could not save it in the Project under claude/checks/. The worker should upload it.
