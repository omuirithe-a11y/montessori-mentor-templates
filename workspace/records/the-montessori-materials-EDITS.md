# The Montessori Materials (2.5.1) - state and decisions made while building
- 25 Dec 2026 19:30, his words: "I'll fix the images tomorrow. Leave this page for now". ON HOLD: no preview has been sent, no faces sheet made. Wait for his new Word file and PDF.
- Why: 29 of the 31 images in the Word file are only about 242 px high (Word compresses pictures to 220 per inch on saving; 2.8 cm at 220 = 242). The two added on 25 Dec 19:17 are full size (4608 and 4096 px wide). He is replacing the small ones.
- Drive: Word 1LlETbxCCz5yRBupd9tJtCiGt3HQHCluG, PDF 1u-CE7v-1zdNM_Vn-FnoBheImQWnk-2sU (versions of 25 Dec 19:17: 49143be5, 038bfbb3). Into /home/claude/mat/src as 2.5.1.docx and 2.5.1.pdf. Hero (decided 18 Oct): Drive 1hPTyeojMuDCxkCLbJxtZv_e_9syGIOa0 into /home/claude/mat/src/hero/orig.jpg.
- When a new Word file replaces an old one, delete /home/claude/mat/src/2.5.1.docx.media first: tools/faces.py reads that cache and does not see new images (25 Dec).
- Settings pages/the-montessori-materials.py, build command .build.sh, spacing script and tools/allowed/ -numbers.txt are ready. They were last built (b4) from the EARLIER Word file. Image names in POST_MAIN (image1-6) and in CSS (001.jpg) must be checked against the new file, because Word renames images. Not yet built or checked: the changes after b4 (the museum image 120 high at 641-830; .mm-float over the lines so images 012, 017 and 025 open on a click; single upright marks inside quotations).
- Menu reference: a live page's menu with "The Montessori Materials" linked to /the-montessori-materials/, saved as /home/claude/mat/menu-ref.html and /home/claude/r1/live/the-english-curriculum/index.html.
- The final checks need a base zip while the faces wait: zip build/bN/hostinger/the-montessori-materials as build/bN/the-montessori-materials.zip (for the checks only, never sent).
- tools/allowed/ -code.txt still has to be filled from the code check's list.
- Extra Materials row in the Word file of 19:17: five images (two boys and girl with letter cards; Matching Letters; First Sounds mat; easel; table with objects). "Elementary algebra work" became "Elementary algebra".
- Faces to blur in the earlier file: Action Cards 2, Pink Tower 2, Decanomial 1, easel 1, First Sounds 1, Matching Letters 2. By rule not blurred: the blindfolded girl, historical images, the drawing. New images: two faces each in front, and in the table image a boy at the top edge in the background (about 1635, 25 on the full-size image) whose face shows: add him by hand if not found.
- Links changed: Jean Itard (intelltheory.com now opens a football betting site) -> Wikipedia; Spiral Curriculum -> the same article's new address; Lillard's essay -> the same essay's new address; Margaret Homfray (page gone) -> her biography on the same institute's site, https://www.montessoriworld.org/about-montessoriworld
- His note in Word "Web developer - add links in the curriculum section to each of those 5": left out of the page, the five links made.
- The arrow of dashes after "run." left out. Typos corrected: listed in TEXT_EDITS in the settings; quotation marks added to five quotations that had none. Send him the list with the preview.
- 25 Dec 19:50 "correct all three" - in TEXT_EDITS, so the page has them whether or not his next Word file does: "roman numerals from 0 to 9" -> "numerals from 0 to 9"; "37 years of age" -> 36; "(i.e., no phonemes)" -> "(i.e., each letter almost always has the same sound)". If his new Word file words any of them differently, his wording stands.
- The museum image in the text has the pink square that was filled in on the hero on 18 Oct.
- 25 Dec 19:50 "I've added a new link for Itard - use that one". At 19:50 the Word file in Drive was still the 19:17 version (49143be5) with the old intelltheory.com link. Take his link from the new Word file; test it. The Wikipedia address in LINKS only applies if the old address is still there: if so, ask him for his link.

## 26 Dec 2026 08:05: OFF HOLD, the next page (his words 08:02 "those pages are next": 2.5.1, then 2.5.2)
- New files in Drive, same ids: Word 6f1b8581 (130 MB, 25 Dec 22:07), PDF ba97b148, 10 pages. This supersedes the version of 19:17 and the "small images" note above.
- Images now full size except four, still 242 high: image5.jpeg (Seguin, first row), image6.jpeg (school desk, first row), image8.jpeg ("Cupboard with Apparatus", page 4), image31.jpeg (old classroom, page 10, Role of the Adult). He was told 26 Dec 08:05. Ask nothing: use a replacement if the Word file changed again, else use them as they are.
- His Itard link: https://www.acsu.buffalo.edu/~duchan/new_history/enlightenment/itard.html (tested, opens the Itard page).
- 2.5.2 The Montessori Materials Resources: Word 1Ck-lEZ4sC_lp4bab6k7t69LVMOL0O7vE (098bdfdf), PDF 1dgBYJ8uxaCyPj4NRxoRNgWLeERtoTarD (92523145), 3 pages, Resources template. One small image: image10.jpeg, 132 x 243 (display cabinet, last in the second row of page 3). It has a note for the web developer: link to his article on Seguin later.
- 26 Dec: his workspace network is open to every website.

## 26 Dec 2026 08:40: all five small images replaced (his words 08:35). USE THESE FILES
- 2.5.1: Word 1175b009, PDF ee9568fb (Drive 08:35, same ids, 10 pages; the PDF text is identical to ba97b148). 2.5.2: Word d0ad4bad, PDF aea224ae.
- 2.5.1: page 1 desk image is now a DIFFERENT image (a museum classroom with desks); page 10 (Role of the Adult) is a DIFFERENT historical image (teacher at a blackboard with children: historical, so not blurred). Seguin, "Cupboard with Apparatus" and the 2.5.2 cabinet are larger versions.
- image31.tif (1536 x 1091) is a TIF: browsers do not show it, so convert it to JPG for the page at full size.
- Word has renamed the images again: check every image name in the settings by looking at the image. Smallest now: image20.png 829 x 500, image28.png 480 x 567; 2.5.2 image2.png 898 x 587. All large enough.

## 26 Dec 2026, chat 2: built, previews checked
- 2.5.3 The Montessori Materials Sourcing: updated by him in Drive 26 Dec 09:02 (his words 09:18), both files: Word 1gIN5PKeUWw4Ksw7LdU_HHc3UdSAMVc5P, PDF 10L05zDKiFXM4qCF963__f5su4qehuTYp. Fetch them again before building.
- Images renamed in the settings for the Word file 1175b009; image18.jpg and image31.tif: white painted the page colour.
- Lists of numbers: 8 between lines (the template's script made them uneven). The space above the first paragraph is its own margin (the page's padding is 0), because the first line ran under the image beside it from 831 up.
- More typos corrected: "practice" -> "practise" twice (verbs); "Frobel" in the row's caption; "which the AMI training fills the gap with the suggestion" -> "which the AMI training fills with the suggestion".
- Faces: 17 blurred, separate check PASS after six fixes (records/checks/the-montessori-materials-faces-26dec.txt); choices in faces-data/2.5.1-faces-26dec.json.
- 26 Dec 09:51: preview https://claude.ai/artifact/NKs9wHzNAvJpMHkjMvMPfj (build b14, index.html d32f01d4), PREVIEW CHECK PASSED, full preview gate PASSED; faces sheet (17 faces, 8 images) sent. Waiting for his answer on the faces and his edits. Page report: records/checks/the-montessori-materials-page-26dec.txt (its faults, on build b11, are corrected in b14).
- The spacing script now also: starts a quotation that stands below an image 40 under that image's caption. Without it the rule kept lowering the quotation's margin (it reached -6782) and at 960 the quotation ran over the paragraph.
- "gradually built-up reliable criteria" -> "built up" (quotation, The Discovery of the Child, p. 101).
- When his edits are done: page.py handoff needs his words on the faces; build with photos-final; then make_final, the gate, the zip.
- To rebuild in a new chat: Word and PDF from Drive into /home/claude/mat/src (2.5.1.docx, 2.5.1.pdf), hero into src/hero/orig.jpg; faces choices restored with page.py new mat --data faces-data/2.5.1-faces-26dec.json (its "set" holds the six hand fixes: copy its answers into the set file); menu-ref.html = the live Comenius page with The Montessori Materials linked.
- 26 Dec 09:57 "all approved" (his answer to the preview message, which ended with the question about the faces). Pixel check after the answer: PASS. Final build f1 from photos-final, its preview identical to the approved one.
- the-montessori-materials-UPLOAD.zip sent 26 Dec 10:12, sha256 8d7bc633, GATE PASSED (records/checks/the-montessori-materials-gate-26dec.txt). After "uploaded": check the live index.html against the zip and all images, then send the original images (build/f1/the-montessori-materials-originals.zip, 130 MB; in a new chat, the builder makes it again).
- "answered" in review2.json must be written YYYY-MM-DD HH:MM, or the builder refuses the zip.
- 26 Dec 10:11, his question "the page in it is the preview you approved - when?": his "all approved" of 09:57 answered a question about the blurred FACES only. Claude wrongly took it as approval of the page too and sent the zip. The page itself is NOT approved until he says so; the zip of 8d7bc633 waits for that.
- 26 Dec 10:12 "Add a divider below the table of contents" - done, this page only (as on The Three-Hour Cycle)
- 26 Dec 10:14 "delete this" (the museum image beside the first paragraph, with its caption) - done
- 26 Dec 10:14 "- Montessori, Maria Montessori Speaks to Parents, p. 20." / "Change to - Maria Montessori Speaks to Parents, p. 20." - done
- 26 Dec 10:15 "Evolution of how materials have been stored. reduce the space under this" - done: 20 (was 40), his figure under Before/After on The Prepared Environment; told him the number
- 26 Dec 10:16 "Characteristics of the Materials - increase the space above these blue sub-headings" - done: 50 (was 40), as above red headings; number 1, under the red heading, unchanged; told him
- 26 Dec 10:17 "double the space between these images" (number rods, spiral, sandpaper numerals) - done
- 26 Dec 10:19 "dash should be under the first letter of the blue sub-heading, so in this example in line with the P in Pink / reduce the space between the dash and the words by half" - done: 17 (was 34), all five stages
- 26 Dec 10:19 "increase the space bwteeen those images by 50%" (pink tower, cubes, baric tablets, decanomial) - done
- 26 Dec 10:20 "centre that image on the space" (the drawing beside the five areas) - done: in the middle of the space between the list and the right margin
- 26 Dec 10:20 "Table of contents: delete the following" (Characteristics of the Materials 1 to 9) - done; the headings stay on the page
- 26 Dec 10:21 "no furter edits. tell me when the page is updated so I can review it again"
- Build b21 with all these edits: PREVIEW CHECK and full preview gate PASSED; same preview link updated 26 Dec, for his second review. The zip 8d7bc633 is out of date: never upload it. After his approval of the page: final build, gate, new zip.
- 26 Dec 10:43 "Role of the adult, change to The Role of the Adult in the table of contents and the section at the end" - done
- 26 Dec 10:44 "double the space between those images" (the three storage images) - done
- 26 Dec 10:45 "No further edits. Once they've been made, prepare the page for Hostinger" - THE PAGE IS APPROVED. Build b23; the-montessori-materials-UPLOAD.zip sent 26 Dec 10:57, sha256 584e065e, GATE PASSED (records/checks/the-montessori-materials-gate-26dec.txt). It replaces 8d7bc633. After "uploaded": check the live page against it, send the original images.
- 26 Dec 11:12 "The page looks good. I'll upload it when I'm free. For now, prepare the handover"
