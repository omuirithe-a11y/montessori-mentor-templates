# English Resources 3: faces round 1, sheet check 3 (method v22, items 20-23 and K)

- **Checker:** a separate agent. It did not do the work and changed nothing except this report and `faces/sheet-check.json`.
- **Time:** 2026-12-22 10:24 +07:00, read from the clock (10:24:53).
- **Sheet:** `/home/claude/r3/faces-round1.html`, made 10:20:31.
- **Run folder:** `/home/claude/mm/blur2/m_english-resources-3/`
- **Set file:** `/home/claude/mm/blur2/sets/english-resources-3.json`

## Result: PASS

There are no faults. One point cannot be measured: the bottom edge of 1-a's chin. The owner should look at it (see below).

## Item 20: counts and embedded images
- 8 faces blurred and 10 faces left. 11 images have faces and 9 are left off (images 3, 5, 14-20). The sheet, `faces.json` and `check-measure.json` agree.
- media/image1.gif and image10.gif are 623 x 2 px horizontal rules. They are rightly left out.
- All 28 embedded images are SHA-256-identical to files in whole-sheet/, crops/ and left-off/. No file is unused.
- K37: the sheet files were written 10:20:28-31 and the sheet at 10:20:31.56, after the set file (10:20:16).

## Item 21: pixel check (my own, against a cv2 q92 recompression of media/)
- Every blurred face changed inside its area: more than 6 levels on 66-95% of the area.
- Every left face has a maximum difference of 0 in its box.
- Beyond 0.3 w of each 50% line, 314 / 9 / 385 pixels in images 1 / 10 / 11 differ, by at most 3 / 2 / 5 levels. Beyond 0.3 w + 20 px, nothing differs. This is JPEG block spill, as the earlier checks found.

## K38: comparison with images-before-cut
- 10 of the 11 result images are byte-identical.
- image2.jpg differs on 60,161 pixels, by at most 18 levels (6,484 of them by more than 5). All of them lie inside full-size x 1151-1600, y 936-1239, which is the lower part of 1-a. Nothing changed near 1-b or 1-c.

## K35: labels
1-a reads "hand fix after the check", with the reason (the cut below the estimated chin at y 1078, the left-collar cut, the nose point moved). The header lists 1 face: 1-a.

## Item 22 / K29-K31 / K33: face 1-a, measured at full size (w = 481.8 px)
- **50% line** (masks/1-a.png, channel 0): its lowest point under the mouth is y 1092-1105 (x 1340-1440).
  - That is 0.13 w below the lower lip (about y 1045).
  - It is 0.06 w below the estimated chin (y 1078), which is the K30 allowance.
  - The cuts moved the line up only 10-20 px (0.02-0.05 w) from where it was.
- **Neck reach:** below the mouth, the 10% line is at y 1154 (0.16 w below the estimated chin) and the 1% line at y 1194. This is the normal feather.
- **Left collar:**
  - The 50% line is 0.06 w past the collar's inner edge at row 1035 and on the edge at row 1050.
  - From row 1065 down, the collar is outside the line (the earlier fault is fixed).
  - Against q92: mean 18.1 levels, 52% of pixels changed by more than 10 (before this cut: 22.8 and 59%).
- **Right collar:**
  - At rows 820-960 the 50% line is 0.01-0.06 w past the collar's inner edge, within the allowance and unchanged.
  - Overall: mean 24.9 levels, 77% changed by more than 10 (before: 26.6 and 87%).
  - The top part beside the jaw changes 100%, as before; the measured line keeps it within the allowance.
- **The face itself:** no sharp eye, nostril or mouth line remains, and the edge is soft. The nose point (1381, 975) is on the nose tip.

### The chin cannot be measured
Below the mouth the original has no chin or jaw edge.

- **The image itself:** in smoothed column profiles (x 1340-1500), lightness rises from the lip to about y 1078-1090 and then stays flat into the neck. Redness falls slowly. There is no step and no shadow line. The estimate of y 1078 sits where the lightening stops, so it is plausible. It is still not a measurement.
- **Face proportions:** a rough estimate (mouth to chin about 0.55-0.65 of eyes to mouth, along the nose-to-mouth line) puts the chin at about x 1420-1480, y 1075-1115. The 50% line there is at y 1097-1105.

So the chin lies at or inside the 50% line. At most about 0.02 w of it could lie past the line, and that part would still be blended at roughly 35-50% with a heavy blur. Nothing identifiable lies there. I judge the result acceptable. "The whole face inside the area" cannot be proved for the chin, only estimated.

**What the owner should look at:** face 1-a just below the mouth, in the result tile on the sheet or in images/image2.jpg around x 1350-1500, y 1080-1130. Check that no sharp chin outline shows below the blurred part. I saw none. If she wants more margin, the cut below the chin can be lowered about 0.03 w (to about y 1107). The cost is a little more blur on the neck.

## Item 22: the other faces, at full size
1-b, 1-c, 10-a, 10-b, 11-a, 11-b and 11-c all pass. Their images are unchanged since the previous checks. Each has no sharp eye, nostril or mouth line, a soft edge, and the whole face inside the area.

## Notes, not faults
- 11-c: the area runs onto the neighbour's red hood, within the feather's reach (noted in both earlier checks). The owner should look at it.
- The sheet's header still has the 25 Oct wording. It is harmless.
- This checker could not reach the Project's claude/checks/ (no Projects tool). The worker must upload this report there.
