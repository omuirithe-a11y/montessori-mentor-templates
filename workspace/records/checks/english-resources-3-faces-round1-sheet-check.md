# Sheet check: English Resources 3 - Keys to Literacy, faces round 1

- Sheet: /home/claude/r3/faces-round1.html (made 22 Dec 2026 09:36:12; the NOT CHECKED banner is still in place)
- Run folder: /home/claude/mm/blur2/m_english-resources-3
- Method: BLUR-METHOD-26-oct-v22.md, sections G (items 20-23) and K (items 29-39), plus item 7
- Checker: a separate agent that had not seen the work. Nothing in the run folder was changed; the only file written there is sheet-check-fail.json. No server or browser was started.
- Time: 2026-12-22 09:45 +07:00 (read from the clock at 09:44:57)

## Result: FAIL (1): face 1-a

## Item 20: counts and embedded images. PASS
- The Word file /home/claude/r3/src/3.5.3.docx holds 22 media files. All 22 are byte-identical to media/. Two of them (image1.gif and image10.gif) are 623x2 rule lines, not pictures, so leaving them off the sheet is right. The 20 JPEGs appear on the sheet in Word's order.
- Faces: 8 blurred (1-a, 1-b, 1-c, 10-a, 10-b, 11-a, 11-b, 11-c) and 10 left (2-a, 4-a, 6-a, 7-a, 8-a, 9-a, 10-c, 12-a, 13-a, 13-b). 11 images have faces. 9 images have no face and are shown whole at the end (images 3, 5, 14-20). All of these match the tool's printed counts and the sheet's header.
- 28 images are embedded. I decoded each one and compared its SHA-256: all 28 are byte-identical to a file in the run folder (11 whole-sheet/, 8 crops/, 9 left-off/). None fails to match.
- Turning: the docx has no rot attribute, and EXIF orientation is 1 or absent on every image. Nothing needed turning (K32).

## Item 21: pixel check on the full result images. PASS
I recompressed each original with OpenCV at q92 and compared it with images/<name>.jpg. Distances were measured from each face's saved 50% line (masks/, channel 0). That is a stricter test than measuring from the ungrown area.
- Every blurred face changed inside its area: 77-99% of the 50%-area pixels moved by more than 4 levels, with a mean change of 11-24 levels.
- The feather's reach, measured as the 1% line beyond the 50% line, is 0.20-0.22 w on every face. That is within 0.27 w.
- All 10 left faces are unchanged: 0 pixels differ in each box. None lies within a blurred area's reach. Images 2, 4, 6, 7, 8, 9, 12 and 13 have 0 pixels that differ from the q92 original.
- Beyond 0.3 w, images 1, 10 and 11 have 314, 9 and 385 pixels that differ, by at most 3, 2 and 5 levels. All of them lie within 20 px of the 1% line, and none beyond 24 px of it differs by more than 5. This is JPEG block and chroma spill on small faces (0.3 w is only 15-20 px on 1-b, 1-c and 11-c), not blur. I accept it.
- Neighbours: there is no other face within any blurred area's reach. For neighbours' clothing, see the notes on 11-c and 1-a below.

## Item 22: every face by eye at full size. 7 pass, 1 FAIL
- No face shows a sharp eye, nostril or mouth line. Every edge is soft.
- **1-a: FAIL (K33).** The child's head is bowed, and YuNet's points sit low:
  - The nose point is on the upper lip, about 0.07 w below the nose tip.
  - One mouth point is on the chin.
  - The other mouth point is on the neck beside the left collar, about 0.22 w from the real mouth corner.

  The disc round that point and the mesh take the 50% line about 0.18 w below the lip line onto the neck. A diff map shows the collar edges blurred on both sides: the white collar pixels changed by a mean of about 33 levels, 90-99% of them by more than 10. RetinaFace's mouth points do lie on the lips, and the sheet itself reports the 0.16 w gap between the two detectors. K33's remedy applies here: hand points on the real eyes, nose and mouth, or cuts along the measured edge. After that, read the 50% line from the mask (K29) and compare pixel by pixel (K38). The result is otherwise good: the eyes, nose and mouth are fully blurred, and the ear stays sharp.
- 1-b (50 px wide, bowed head, no mesh): pass. It shows soft shapes only, and the ear and hair stay sharp.
- 1-c (72 px wide, profile, no mesh): pass. The eye is gone and the red post stays sharp. The forearm under the chin is softened within the feather.
- 10-a (mesh): pass. The 50% line follows the profile closely and the ear stays sharp. The fringe above the brow lies inside the mesh outline and is blurred, as item 11 allows.
- 10-b (head turned away, no mesh): pass. The cheek is blurred, and the 50% line lies about 0.05-0.07 w over the sleeve. The ear stays sharp.
- 11-a (mesh): pass. The ear stays sharp, and the hood is softened only within the feather.
- 11-b (profile, no mesh): pass. The eye is gone and the 50% line sits 0.03-0.04 w from the nose tip. The hollows under the nose and the brow are filled by the hull, as the method intends.
- 11-c (51 px wide, profile, no mesh): pass, with a note for the owner. The 50% line lies 0.10-0.13 w past the brow and nose tip, onto the neighbour's red hood, and 0.14-0.18 w in the hollow under the nose. Here the nose point really is on the nose tip, so the 0.1 w disc (item 9c) plus 0.03 w growth puts the line there by design, within the feather's reach. I have not counted it as a fault, but the owner may want to see it. On the original image it amounts to 6-7 px.

## Item 7: rules and missed faces. PASS
I looked at every image whole, and at the backgrounds at full size.
- Every classroom child is blurred: 1-a, 1-b and 1-c in image 1; 10-a and 10-b in image 10; 11-a, 11-b and 11-c in image 11. The owner says the images are hers.
- The faces left by rule are right:
  - 9-a: the boy faces the wall. Only his cheek and ear show, no eye.
  - 10-c: an adult teacher in a cap.
  - 2-a, 4-a, 6-a, 7-a, 8-a: object faces (toys, a die, figurines).
  - 12-a: the 1880s printed cover.
  - 13-a and 13-b: Kate Greenaway drawings.
- 10-b's head is mostly turned away. Blurring it is the safe side, so that is no fault.
- I found no missed face:
  - The backgrounds of images 1, 10 and 11 hold no other people.
  - The nine images with no face hold only objects, book covers and pages, diagrams and charts. Their only faces are drawings: the Munari cat and figure, and the head diagram.

## Section K
- K29-31, K33-35, K38: there are no hand fixes and no answers. blur_edits.json has empty answers, and the sheet reports 0 hand fixes and 0 earlier answers. No face is labelled "your answer". The 1-a fault is itself a K33 case.
- K32: nothing is turned (see item 20).
- K36: no file in the run folder is newer than the sheet except check-measure.json, the tool's own measure written at 09:36:14. Nothing was changed while I was reading.
- K37: the run's files were all written before the sheet (09:36:12.11).
- K39: no pass is written. The sheet must not be released.
- K40: the time above was read from the clock.

## Other notes (not faults)
- The sheet's header still carries the 25 Oct wording ("your answers are" kept; "your 25 Oct answer was applied, 0: none"). This page had no 25 Oct answers, so the wording could be dropped.
- Item 23 asks for the report to be saved in the Project under claude/checks/. This agent cannot reach the Project, so the report is saved only at this path.

## Files
- /home/claude/mm/blur2/m_english-resources-3/sheet-check-fail.json (no sheet-check.json was written)
- This report: /home/claude/montessori-mentor-templates/workspace/records/checks/english-resources-3-faces-round1-sheet-check.md
