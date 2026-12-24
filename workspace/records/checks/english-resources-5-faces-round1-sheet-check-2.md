# English Resources 5 - faces round 1 - sheet check 2

Checker: separate agent. Time: 2026-12-22 17:06:22 +0700. Sheet: /home/claude/r5/Resources 5 faces round 1.html (made 22 Dec 2026 17:05:18). Method v22 (local copy BLUR-METHOD-26-oct-v22.md) items 7-8, 15, 20-23, K29-K31, K35, K38.

## Result: PASS

PASS. Check 1's fault is fixed. faces/by_rule.json now leaves 5-b, 13-a and 16-a by item 7: they are children in freely online printed cards, and the reason quotes her 22 Dec words. The sheet shows 0 faces blurred and 5 left, all in grey with their reasons. All four result images are byte-identical to the q92 recompression of their originals, so nothing is blurred. The counts and text match faces.json and check-measure.json. All 20 embedded images are byte-identical to their files.

## Parts checked and passed

- Item 7, decisions by rule. faces/by_rule.json is _checked and leaves 5 faces:
  - 5-a: adult man.
  - 8-a: mannequin head.
  - 5-b, 13-a, 16-a: children in freely online printed cards (Foresight Montessori). The reason quotes the owner's 22 Dec 11:40 words "image 2 is an online image no blurring needed", which match records/english-resources-4-EDITS.md (11:39-11:40).
  - faces.json marks all 5 skipped with the same reasons.
  - My check-1 by-eye review of every image whole still applies: the originals are unchanged (md5 of all 21 media files identical to check 1) and no face was missed.
- Items 21/K38, image 5: images/image5.jpg is byte-identical to the q92 recompression of media/image5.jpg (max diff 0, 0 pixels differ).
- Items 21/K38, image 8: byte-identical to its q92 recompression (max diff 0, 0 pixels differ). The file is unchanged since check 1 (md5 53058458...).
- Items 21/K38, image 13: byte-identical to its q92 recompression (max diff 0, 0 pixels differ). The blur seen in check 1 is gone.
- Items 21/K38, image 16: byte-identical to its q92 recompression (max diff 0, 0 pixels differ). The blur seen in check 1 is gone.
- crops/ and masks/ are empty, so no stale crop or mask of the old blurred faces is left.
- Item 20, embedded images: 20 of 20 are byte-identical (md5) to a file:
  - whole-sheet/image5, image8, image13, image16
  - left-off/ x16
  - There are 20 img tags and no other images.
- Item 20, counts and text. The sheet says:
  - 0 faces blurred
  - 5 faces left, in grey with the reason (5-a, 5-b, 8-a, 13-a, 16-a)
  - 16 images with no face found, shown whole (images 1-4, 6, 7, 9-12, 14, 15, 17-20)

  This matches faces.json and check-measure.json (20 embedded, 20 identical, blurred 0, left 5, 4 images with faces, 16 left off).
- Item 20, whole images: grey boxes only (5-a, 5-b, 8-a, 13-a, 16-a), with no red blurred area. The only red pixels are the card lettering and the fan. Seen by eye, including 16-a's box zoomed in.
- Item 22: no blurred face, so there is nothing to look at beyond the whole images.
- Item 8: "could not decide: none". Correct now that the three children are decided by item 7.
- K35: 'your answer' 0, 'hand fix after the check' 0, 'without a mesh' 0. Correct: the faces are left by rule, not by her answer, and nothing was adjusted by hand.
- K29-K31: no hand cuts. Item 15: no answers.
- NOT CHECKED banner present and left on. The old sheet-check.json was gone before this one was written.

## Faults

None.

## Notes (not faults)

- The Project doc claude/BLUR-METHOD-26-oct.md cannot be read from this session. I used the local copy v22.
- The sheet still prints the general blur description and "then each blurred face large" with 0 blurred faces, and says "0 faces blurred on 4 images". The wording is awkward but not wrong.
- media/image20.gif (a horizontal-line picture) is not on the sheet and not counted. It cannot hold a face.
- faces/blur_edits.json still names 'v12'. Harmless with no answers.
- Check 1 (english-resources-5-faces-round1-sheet-check.md, FAIL) is replaced by this check. Its fault is fixed.
