# The Moveable Alphabet (Resources 8): faces round 1 – sheet check 3 (second 19-a hand fix)

- Sheet: /home/claude/r8/Resources 8 faces round 1.html, remade 23 Dec 2026 05:58
- Checked: 23 Dec 2026, about 06:10 +0700, by a separate checker. Nothing in the run was changed; temporary files are in /tmp/fc8c.
- Method: BLUR-METHOD-26-oct-v22.md, items 21, 22 and 29-38 (local copy)
- Result: **PASS**, with two borderline measurements noted below. Written to /home/claude/mm/blur2/m_the-moveable-alphabet/faces/sheet-check.json

## Checks
- **Item 38 (only the fixed image changed):** compared with /tmp/r8img-before2/, only image20.jpg differs. Its changes lie within x 541-1039, y 973-1439. The other 8 result images are byte-identical.
- **19-a, 50% line:** read from masks/19-a.png, channel 0 as OpenCV reads it, with the crop offset +146 in y. w = 553 px.
  - Left side: the line is at x 600-611 for y 1060-1130, where the skin starts at x 618-643. That puts it 0.03-0.06 w past the face. The cheek strip that failed in check 2 is now inside.
  - Below the chin: the line is at y 1253-1261, and the face edge is at about y 1237-1255. That is 0-0.04 w past the face, down from 0.15 w before.
  - Right side: the line is at x 976, and the face edge is at about x 960-973.
- **Item 21 (changes measured against a q92 recompression of the original):**
  - Inside the area, 89% of the pixels changed by more than 8.
  - Beyond 0.3 w, 3 pixels changed by 4 and none by more. This is borderline 2 below.
- **Item 22 (by eye at full size):** no sharp eye, nostril or mouth line. The eyelashes and the glasses rim and strap show only as soft smudges. The edges are soft, and the sweater below the chin is no longer softened.
- **Embedded images:** all 30 are byte-identical to their files in whole-sheet/, crops/ and left-off/.
- **Labels and counts (item 35):**
  - 19-a is labelled "hand fix after the check: ..." and does not say "your answer".
  - The header gives "your answer ... 0: none" and "adjusted by hand after a separate check ... 1: 19-a".
  - The NOT CHECKED banner is present.

## Borderline, not failed
1. **Skin just outside the line at the lower right.** 138 px of skin at x 959-970, y 1212-1235 lie up to 9 px (0.017 w) outside the 50% line, where the far-side cut meets the bottom cut. In the result this patch is softened. The outline between skin and hair at about x 973 is still faintly visible, but it is not a facial feature. If a tighter fit is wanted, move the far-side cut to about x 990 for y 1200-1245.
2. **Three pixels changed beyond 0.3 w.** The pixels at x 1039-1040, y 1393-1398 lie 0.315-0.324 w from the 50% line and differ by 4. They are past the 1% line, at the corner where the two cuts meet, on the sweater and jeans. The change cannot be seen, and none of these pixels differs by more than 4.

## Notes
- left-off/image20.jpg (22 Dec, 21:43) is a stale file that the sheet does not use.
