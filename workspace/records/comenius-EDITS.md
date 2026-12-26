# Comenius (7.3) - his words for each edit, and the decisions made while building
- 25 Dec 2026 20:11 "confirmed" - no faces need blurring (pages/comenius-noblur.json).
- Rebuild in a new chat: Word 1A0i6TqWqagziizz9tKSt897EX2U7A1Rg (de4e58f6), PDF 10tYkqSKeGK8lpivPGKaAfQ3PYD_rooYF (338dd37c) into /home/claude/cm/src as 7.3.docx and 7.3.pdf; menu-ref.html = the live The Three-Hour Cycle page with John Amos Comenius linked to /comenius/. Then bash pages/comenius.build.sh bN.
- Folder: comenius. Title as in Word: "Comenius - The Father of Modern Education". Menu entry "John Amos Comenius", linked with the next menu update.
- Typos corrected: the list TEXT_EDITS in pages/comenius.py, plus closing marks on three titles and "p. 66". Keating's -> Keatinge's (M. W. Keatinge, the translator; his own spelling lower down the page).
- Left as it is, quoted from its source: "Machoñ" (the Comenius Museum's own page), "200 CKZ" (Amsterdam Now).
- Links changed: LINKS in pages/comenius.py. The four archived Roehampton addresses now go to the University's own live pages, which hold the same collection.
- Links not opened from here (the sites refuse this server): Wikiwand (2), Britannica, loc.gov/resource, Hartlib Papers (2). His own addresses kept. tools/allowed/comenius-links.txt.
- Preview https://claude.ai/artifact/RPMYcWbA9MktqHLKEQzMFQ (build b8) sent 25 Dec 21:12: full preview gate and PREVIEW CHECK PASSED (records/checks/comenius-preview-gate-25dec.txt). A separate agent checked build b6; its fault (the alphabet image did not open on a click) is fixed and tested at four widths.
- 25 Dec 21:25 "change to 1642" (the Harvard offer; Word has 1654) - done
- 25 Dec 21:27 "make this 150" (the portrait at the top) and 21:30 "also have photos beside text @150" - done, all five
- 25 Dec 21:28 "dividers before: 'Janua Linguarum Reserata' 'Orbis Sensualium Pictus'" - done, 30 above and below
- 25 Dec 21:29 "add green lines under the two resources headings on this page and on all education pages" - done here; the same line as under the red headings
- 25 Dec 21:30 "increase the spacing for lines in resources and the photo credits. for this and all education pages." - done here: 40, was 30
- 25 Dec 21:30 "i wonder i we need a specific education template with all of those changes in it?" - answered yes, to be made from this page once it is approved
- STILL TO DO on the other Education pages (7.1.1, 7.1.2, 7.2, The History of Education): green lines under green headings, 40 between the lines of resources and photo credits, images beside text 150.
- 25 Dec 21:50 "Have the title of these education essays follow this pattern: Line 1 full name, Line 2 Sub-title ... John Amos Comenius - / The Father of Modern Education" - done; on narrow screens the title is made smaller so that it stays two lines. For the coming essays on educators too.
- 25 Dec 21:51 "Correct: 'The Great Didactic' or 'The Whole Art of Teaching'" - done
- 25 Dec 21:53 "place the bottom of this image in line with the bottom of Wisdom. Farewell!'" (the alphabet image) - done
- 25 Dec 21:54 "increase the space between these images by 50%" (the mausoleum row) - 57.6, was 38.4; less where the row is too narrow
- 25 Dec 21:55 "make this image 200 and line ip up with the last line on the page" (the Rembrandt) - done
- 25 Dec 21:55 "no further edits"
- comenius-UPLOAD.zip sent 25 Dec 22:15, sha256 eb76c20b, GATE PASSED (records/checks/comenius-gate-25dec.txt); preview build b17.
- 25 Dec 22:19 "Comenius is uploaded" - live and checked 22:25: index.html identical to the zip, all 25 images load; original images sent. The page now builds from the Education template (build b18).

## 26 Dec 2026
- 22 between lines, 36 between paragraphs, with all Education pages (06:45, 06:46). Build b19.
