# Resources 8 - The Moveable Alphabet - faces round 1 - sheet check

Checker: separate agent. Time: 2026-12-22 21:49 +0700. Sheet: /home/claude/r8/Resources 8 faces round 1.html (made 22 Dec 2026 21:44:58). Method v22 items 7, 8, 20-23, K29-K30, K35.

## Result: FAIL

FAIL. 1 fault, on 19-a: part of the girl's face (her left cheek and jaw) is outside the blurred area and stays sharp, and the area runs onto her hair and sweater. Everything else passes. No child's face is missing in any of the 21 images. The counts (10 blurred, 7 left, 9 with faces, 11 with none) are right, all 30 embedded images match their files, and nothing changed beyond 0.3 w.

## Fault

- 19-a (page image 19, Word image20.jpg; no mesh, labels covered 0.07 of the box, oval): the area is set off the face. The girl's left cheek and jaw lie outside the 50% line: at y 1150 the skin starts at about x 625 and the line is at about x 705 (about 0.15 w of face outside); from about x 620 to 715, y 1040 to 1240 the cheek and the jaw line stay sharp in the result. On the other side the area runs about 0.15 to 0.18 w past the face onto her hair (line at about x 1060, face edge at about x 960) and about 0.15 w below the chin onto the sweater (line at about y 1330, chin at about y 1245) - far over the 0.06 w allowance of K30. Whole face inside the area: FAIL. (w = 553 px, full-size coordinates.)

## Parts checked

- By eye, all 21 originals in media/ opened whole: 1 book cover, 2 title page, 3 engraving (2 adults, 4 children, 2 cherubs, all drawn), 4, 6, 7 alphabet boxes, 5 1890 advertisement drawing of a boy, 8 girl from behind (zoomed: ear and back of the cheek, no eye showing), 9 two girls (a third person at top right shows only legs and body), 10 two girls, 11 laughing girl and boy looking down (a standing figure at the top shows only a skirt and arm), 12 boy, 13 two boys (a leg at top left, no face), 14.gif a 2 px rule line, 15 engraved portrait on a 1999 journal cover, 16, 17, 18 cabinets and cards, 19 cabinet back, 20 girl looking down with glasses, 21 three girls from behind (zoomed: the girl at the left edge shows no eye). No child's face is missing from the sheet; none is wrongly left; none wrongly blurred.
- Item 7: left faces 3-a to 3-e (historical engraving), 5-a (drawing) and 14-a (printed historical portrait) are correct by rule; _checked true.
- Item 20 counts: 10 blurred, 7 left, 9 images with faces, 11 images with no face (page 1, 2, 4, 6, 7, 8, 15, 16, 17, 18, 20) - match faces.json and check-measure.json; the 20 page images plus the rule-line gif make the 21 originals.
- Item 20 embedded images: 30 of 30 byte-identical (md5) to files in whole-sheet/, crops/ and left-off/; the originals in media/ are identical to the Word file's media.
- Item 21, measured independently against a q92 recompression of each original using the masks: images 3, 5 and 14 are identical to it (max difference 0; left faces untouched). Every blurred face changed inside its area (share of 50%-area pixels changed by more than 8: 9-a 0.86, 9-b 0.83, 10-a 0.88, 10-b 0.80, 11-a 0.80, 11-b 0.90, 12-a 0.64, 13-a 0.79, 13-b 0.89, 19-a 0.89; in the box 0.42-0.78). Pixels changed by more than 3 further than 0.3 w from any 50% line: 0 in every image. The 1% line lies 0.19-0.21 w from the 50% line on every face (within 0.27 w).
- Item 22 by eye at full size, every blurred face (original with the 50% and 1% lines beside the result): 9-a, 9-b, 10-a, 10-b, 11-a, 12-a, 13-a, 13-b - no sharp eye, nostril or mouth line, whole face inside, soft edge, ears and neighbours untouched beyond the feather. 11-b: the face (closed eye, nose, mouth, chin) inside and soft; see notes. 19-a: FAIL, see fault.
- Item 8: no undecided faces; correct. K35: 'your answer' 0, hand fixes 0; correct. NOT CHECKED banner present.

## Notes (not faults)

- 11-b: on the lower left the 50% line runs about 0.04-0.09 w in front of the skin onto the boy's own shirt collar (about x 2180-2240, y 1400-1480), which is softened; at about the K30 allowance, not failed.
- faces/by_rule.json carries unused letters 3-f, 3-g, 3-h, 5-b, 5-c, and its note says image 3 has five drawn figures (it has eight). Harmless.
- The sheet says it was made 22 Dec 2026 21:44:58 and the file time is 21:44; the clock read 21:45 when this check began, so 'remade at about 21:59' in the brief cannot be right. This is the current sheet: its embedded images match the files on disk.
- The Project doc claude/BLUR-METHOD-26-oct.md could not be read from this session; the local v22 copy was used.

Working files: /tmp/fc8b (measurement meas.json, zooms z_19-a.jpg, z_11-b.jpg, tiles t_*.jpg). Nothing in the run folder was changed except writing faces/sheet-check.json.
