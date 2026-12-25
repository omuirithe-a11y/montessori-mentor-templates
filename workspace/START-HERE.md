# Montessori Mentor website - start here

The only instructions file. Updated 9 Nov 2026 (sections 2, 6 and 7 updated 12 Nov evening; sections 1, 3, 3b, 4, 6, 7 and 8 updated 20 Dec 2026 for the Drive bundle; sections 1, 3b, 4, 6, 7 and 8 updated 21 Dec 2026, when GitHub was found to be reachable again and the bundle was retired). Section 7 updated 25 Dec 2026. It replaces every earlier START-HERE, HANDOVER, DECISIONS-LOG, BUILD-ORDER, check list, lessons file and agent instruction (owner, 9 Nov: "Remove old outdated unhelpful commands orders etc from start-here. I want each new chat to open with this plan, this way of building a page"). Those files have been removed from the Project; copies are kept in workspace/records/ for history only. Never follow them. Where two decisions conflict, the most recent one is followed.

**At the start of every chat, follow section 1 of claude/START-HERE.md. One page per chat.**

The website is montessorimentor.co.uk. The pages are built from the owner's Word essays and hosted on Hostinger.

## 1. Start of each chat
1. Set up the workspace. The working copy is the GitHub repository omuirithe-a11y/montessori-mentor-templates (templates, workspace with every tool, and the handover check tools). Its address never changes, so there is nothing to search for. Attach it to the session with the repository tool (add_repo: owner omuirithe-a11y, repo montessori-mentor-templates, access push), then:
   ```
   git clone --depth 1 https://github.com/omuirithe-a11y/montessori-mentor-templates /home/claude/montessori-mentor-templates
   cd /home/claude/montessori-mentor-templates && bash workspace/tools/setup_workspace.sh
   ```
   It ends with SET-UP SUCCEEDED or SET-UP FAILED (tested 21 Dec 2026: SUCCEEDED). If it fails, tell the owner before doing anything else. For faces work also run `python3 /home/claude/mm/tools/blur/setup_blur.py` (installs mediapipe and downloads the two Google face models, checking their fingerprints; the sources were reachable on 20 Dec).
1b. **All the owner's repositories, at the start of every chat, with no approval prompt (his words, 24 Dec 2026: "I don't want to have to add repos every session. I want them already added at the beginning").** The public ones are read through the session's anonymous git proxy: no add_repo, no prompt, nothing for him to answer. Run this straight after step 1, without asking him anything:
   ```
   cd / && for r in montessori-mentor-controls montessori-mentor-preview montessori-mentor-gate; do GIT_LFS_SKIP_SMUDGE=1 git clone --depth 1 https://github.com/omuirithe-a11y/$r /home/claude/omuirithe-a11y/$r; done
   ```
   (run `find . -maxdepth 1 -name '*:*'` first in the folder you run from; the templates repository is cloned by step 1.) These clones are read-only. montessori-mentor-records is private: it cannot be read anonymously, so attach it with add_repo only in a chat that needs it, ask once, and never repeat a request he has declined. Never call add_repo, request_access or any other tool that raises an approval prompt more than once in a chat (24 Dec 2026: his repeated declines, "TWENTY CUNTING TIMES").
2. Read this file (the master copy is workspace/START-HERE.md in the repository; the Project copy is uploaded from it), claude/preferences.md and claude/site-facts.md.
**Never use the web-fetch tool (WebFetch), on any page, for any reason (24 Dec 2026, his words: "This has to fucking stop", "Asking a hundred fucking times for permissions when you could ask once").** It asks him for approval each time. Links are tested with curl in the workspace, then with a browser run in the workspace, then in the cloud browser. Enforced: tools/link_gate.py refuses a link confirmed with WebFetch on or after 24 Dec 2026.
3. First reply: one line saying whether set-up passed, then the answer to his message. Don't send a list of files read, and don't send a report.

The references check belongs at the end of a chat, not here (section 8): it checks this file's own references, which only change when this file changes.

## 2. How a page is built
The owner, 8-9 Nov 2026: "this process is much quicker than 46 builds"; "The most important thing to do now is to preserve this way of building pages". First used for The Prepared Environment: it was finished in one evening of edits on a live preview, after 8 builds by the old way.

1. **Faces first**, for any image with children (section 4).
2. **Build once** from the Word file and the Essay or Resources Code Template: `python3 tools/build_page.py` (each page's command goes in workspace/pages/<page>.build.sh). Essay pages only: put the one spacing rule (workspace/pages/pe-final/mm-one-spacing.js) in the page. **Resources pages follow the Resources template and get no one spacing rule** (his words, 21 Dec 2026, after it was put on English Resources 2: "all resources page should follow the resources template. was that unclear?", "what's the point of a template if you're not going to follow it?"). Take the copy protection out (handover-2026-10-29-evening/tools-v5-fixA/strip_protect.py) and publish the page as a preview artifact. That preview is the working copy. Don't build again for edits.

   **Never send him a preview without looking at it first.** 21 Dec 2026, after a Biography preview went to him with every caption missing and a signature strip drawn 654 px wide that pushed a photo off the edge of its row: "this can't happen again". So before the link goes to him, `python3 workspace/tools/preview_check.py <preview folder> <build log>` must print PREVIEW CHECK PASSED. It opens the page at 1440, 1024, 768, 641 and 390 and fails on script errors, a page that scrolls sideways, an image wider than its column or past the edge of a row that is not a swipe row, a row whose images are not all one height, an image over his height figures (120 beside text, 150 in a row on computers; 180 from 641 to 830), one image in a row more than three times the width of the smallest, a caption the build placed that is not on the page, and a missing hero, menu panel or copyright line. Run it again after every set of his edits, before the new link goes to him. It is a gate, not a rule: if it fails, the preview does not go. It also writes a picture of the whole page at 1440 and at 390 into /home/claude/preview-check/ and names them at the end: **open those pictures and look at them before the link goes to him.** Measuring is not looking - on 21 Dec a caption measured right and sat to the right of its row instead of under it. **Second half of the gate (21 Dec 2026, after Resources 2 went to him half looked at - his words: "why the fuck do i have to fucking ask you again and again to fucking check it"):** when nothing measured is wrong, the check ends PREVIEW CHECK NOT YET PASSED and cuts the whole page at 1440 and 390 into numbered pieces (/home/claude/preview-check/pieces/). Open every piece, write looked.txt there - one line per piece, what it shows and any fault - and run `python3 workspace/tools/preview_looked.py <page>`. Only its PREVIEW CHECK PASSED lets the link go; it fails if a piece has no line or the page changed after the pieces were cut. After his edits, run the check without the build log (the caption count belongs to the fresh build).
3. **He edits on the live preview.**
   - Queue each edit as he sends it (one line back: what is queued, for which page). Make them all together when he says (12 Nov: "no. i don't want to wait a few minutes between edits"; "make those changes now", "finished. go"). If he says an edit is also for the template, queue it for the template too; otherwise it is for the page only (12 Nov: "when I want them to be included as changes to the essay template I'll say so").
   - Every question about something visible comes with the preview open.
   - Answers are bare numbers: "The space between those two paragraphs is 29". One number only (12 Nov: "stop with thr two cunitn mesaurements"). A gap between lines of text is from the bottom of the letters to the top of the next line's capitals (lines 36 apart in 18 px text is a gap of 24). Don't explain measuring methods, and don't quote phone figures.
   - Write his words for each edit in workspace/records/<page>-EDITS.md.
4. **The one spacing rule** (mm-one-spacing.js) sets all vertical spacing:
   - 30 between blocks, measured from the bottom of the text (its baseline) or image above to the top of the capitals or image below;
   - 40 above and below quotations;
   - 40 from the hero to "Table of contents";
   - 40 from the last line to the blue footer;
   - a red heading's line 16 below its letters;
   - side images level with the top of the capitals of the first line beside them.

   (12 Nov figures in mm-one-spacing.js: red headings 50 above; 18 after a blue heading before text; quotations 40/40. See section 7.)

   The template's spacing scripts may not change those blocks: they rewrite margins about 29,000 times in the 9 seconds after the page opens, which is why the old spacing was never consistent. Never add spacing fixes to those scripts.
5. **"Finished" means the preview is the page.** There is no new build. Run `python3 workspace/pages/pe-final/make_final.py <last build zip> <approved preview index.html> <out zip>`. It puts copy protection back, keeps the full-size images, leaves out deleted images, and proves that the page equals the approved preview. If the last build zip is gone (new session) and the page is already live, make a base zip from the live page folder: its index.html and every image it uses, downloaded from montessorimentor.co.uk (these are the blurred copies; done for The Prepared Environment, 12 Nov). The Word file comes from Drive with `python3 tools/fetch_drive.py <file id> <out>` (any size).
6. **The checks, once, one at a time, with nothing else running.** The machine has two processors, and a second browser job made the speed check fail on 9 Nov. Put the results next to the zip.
   - Code check (tools/v8/strip_compare_nolive.py). Add the preview's new lines to tools/allowed/<page>-code.txt, with his words.
   - Format check against the Word file (tools/v8/format_check_word.py). His edits should be the only new differences.
   - 122 widths (vfast.py), height (stable.py at 1440 and 390), placement (tools/v8/place_check.py) and speed (speed_check.py). The first three are in handover-2026-10-29-evening/tools-v5-fixA-200, speed_check.py in tools-v5-fixA.
   - The spacing check at all 122 widths (pages/pe-final/onecheck.js; for his 12 Nov figures, images 40/40 and 20 under Before/After, pages/pe-final/onecheck-pe12.js).
   - Lines through text (tools/lines_v2.py, 8 widths).
   - Screenshots of the final page compared with the approved preview at 1440, 1024, 768, 641 and 390: **an agent that did not build the page looks at both and writes the verdict into <zip>.screens.txt** (his words, 21 Dec: "Turn on an agent to do the review, for this page and for every page"). Alongside it, tools/compare_pages.py measures the two pages element by element - tag, classes, text, size, lettering - and fails on any difference not named beforehand in a short allowed list for that page. Position is not compared, because one change moves everything below it.

   Fix any fault in the page, then run the checks again.
   **Link-only changes (22 Dec 2026, his "Yes" at 18:25):** when only a link address changes in a page whose zip already passed the gate, the full checks are not run again. Instead the new zip is compared with the zip that passed, and the link address must be the only difference, byte for byte (every other file identical, index.html differing only inside that one href). Any other change, even a small visible one, goes through all the checks above.
7. **Gate:** tools/v8/send_gate_pe12.sh (send_gate_pe.sh plus his 12 Nov "photos 40/40" in the placement check) must print GATE PASSED. Then send the UPLOAD zip with one line of context.

## 3. Menu changes on every page
This is a separate job with no page build:
1. Download every live page's index.html (the links in the home page's menu).
2. Replace only the panel that changed. Byte-compare each page with live outside that panel: 0 differences.
3. Check the panel on every page at 1440 and 390 (tools/menu-9-nov/mcheck.js; open the panel with a script click).
4. Zip index.html only, one folder per page, with the home page at the root.
5. Make the same change in both Code Templates (the copies at the top of the repository), and re-pin tools/v8/strip_compare_nolive.py to the new template sha256.

## 3b. Template work
Before changing either Code Template, read these, and nothing else:
1. This file: section 2, and the "Next job" list in section 7.
2. The Project's saved preferences, "Site style" part. It holds his figures: fonts, spacing, dividers, image heights, lists, menu, footer.
3. The template itself, at the top of the repository (Essay Code Template.html or Resources Code Template.html).
4. The approved look: workspace/pages/pe-final/approved-preview-index.html (The Prepared Environment, approved by him 8 Nov), workspace/pages/ec-final/approved-preview-index.html (The English Curriculum, approved 12 Nov), and workspace/pages/pe-final/mm-one-spacing.js (the spacing rule).

How:
1. Show the change on a live preview of a real page. Use The Prepared Environment's approved page unless the change is about something that page doesn't have.
2. He agrees in writing to one sentence stating the change itself: what changes, at which widths, on which pages. Never edit a template before that.
3. Change the template only in the working copy, one change at a time.
4. Check the test page before and after at every width (onecheck.js plus a position comparison): only the agreed change may differ.
5. Re-pin tools/v8/strip_compare_nolive.py to the new template sha256, renew both FINGERPRINTS lists, and update section 7.
6. Live pages change only when they are rebuilt.

## 4. Faces (images with children)
- The blur-faces skill is not installed (20 Dec 2026); the method file below is the instruction.
- The method is claude/BLUR-METHOD-26-oct.md in the Project, version 22, agreed by him on 26 Oct (sha256 1dc672e9; its first line says "FOR AGREEMENT, not yet agreed" - the file is dated 26 Oct 10:1x, and his agreement is recorded as 26 Oct 13:47 in the blur-faces skill). Read it in full before any faces work. Copies: workspace/faces/BLUR-METHOD-26-oct-v22.md in the repository; Drive "Claude December 2026/faces-tools".
- Where the method names Project locations, the working copy replaces them (20 Dec 2026): item 1 set-up = section 1 of this file plus `python3 /home/claude/mm/tools/blur/setup_blur.py`; items 2 and 25 faces data = workspace/faces-data/ in the repository; item 23 check reports = workspace/records/checks/ in the repository. Its references to claude/checks/... are history only. The tools: tools/faces.py, tools/blur/ (method.py, method_sheet.py, method_check.py, changed.py, grid.py), blur2/.
- The order: round 1 sheet, his answer, blur, round 2 sheet, his answer, a separate agent's pixel check.
- The preview can start from the round 1 blurred images while the rounds go on. The upload zip comes only after the last round.
- When a new Word file arrives, compare its images with the old one by sha256, because Word renames images (8 Nov).

## 5. Standing rules (the owner's own words; nothing else is a rule)
1. Nothing is uploaded without his "go". He uploads to Hostinger himself.
2. His originals (Word files, PDFs, images) are never edited; work on copies.
3. Page text comes from his Word documents word for word. Typos are corrected without asking and listed ("correct all typos on every page. do not ask about this again"). The names of published books are never changed: his words, 21 Dec 2026 - "typos are corrected, but the name of published books aren't typos, they're deliberate choices using alternative varieties of English, so they are never changed". This covers the spellings a published work itself uses, titles and the names written inside them, even where they differ from his spelling rules (the first instance: "Froebel" in the description of Barbara Ruth Peltzman's reference book on The History of Education, left as it is).
4. Uploads replace, they never merge: a page folder sent is complete. For a change to a live page only, send index.html only.
5. Copy protection is added to every page just before it is published.
6. Say "image", never "photo".
7. Plain English. He never runs commands. When you send him somewhere, give the full link on its own line first, then the steps.
8. Questions: decide wherever the evidence settles it. Otherwise ask one simple question, with the live preview open.
9. No idle waiting (22 Dec 2026): while reviewers, agents or checks run, work on the next jobs that do not depend on them; hold back only heavy browser jobs during a speed check. His words: "I was waiting, and that's wasted time. add a note to the project files that this wasted time needs to be avoided".
10. Answers are short. Give bare numbers, no phone figures and no measuring methods. (11 Nov he said "stop all agents now". 12 Nov: "start the agents again", then "stop the agents"; at the end of 12 Nov agents are OFF for answers, and they stay off: don't agent-check replies. He sometimes asks for one answer to be agent-checked ("have an agent check that answer"); do that one.) **The screenshot review is different: 21 Dec 2026, his words, "Turn on an agent to do the review, for this page and for every page" - the final page is compared with the approved preview by an agent that did not build it, on every page, every time. Claude never writes that verdict itself; the agent writes it. He does not check the work: "checking your work isn't something I have time for" (21 Dec).**
11. If a fault, mistake or typo is found, correct it at once.
12. One page per chat.
13. Don't refer to The English Curriculum build or its decisions (8 Nov: "Whatever was done with that build was wrong"). This means the old builds before 8 Nov; the page finished on 12 Nov by section 2 is a valid reference.
14. "save this" means a download link, never GitHub.

## 6. Where things are
- **Working copy (templates and every tool):** the GitHub repository omuirithe-a11y/montessori-mentor-templates (section 1), https://github.com/omuirithe-a11y/montessori-mentor-templates . Older copies, history only: Drive "Claude December 2026" holds the same files loose - workspace (17toIh1tVzYxG8UaOiT2_ZNbPm1qM4eUY), Templates (1VrNJxt8FpPRmyNaYvZI5XJ1i-bksyujs), handover-2026-10-29, files/org-rule.html - and the zip bundle in "Montessori Mentor" is retired (21 Dec 2026).
- **Current templates (25 Dec 2026):** Essay sha256 eb62b0b7, Resources 74158f4b, at the top of the repository. workspace/templates/ holds older copies - don't use them.
- **His Word files, PDFs, heroes and audience cards (shared 20 Dec 2026):** Drive folder "Montessori Mentor", https://drive.google.com/drive/folders/1J94_nAXZc2L1Mrdc0Tiro_1RiR6oTNAu **Every new or updated Word document goes here (his words, 21 Dec 2026), in its section folder: "1. Home Page" (1bHiRCNMxS-yLY-C7iG6uL4l0FavwqT2G), "2. Essential Elements", "3. Curriculum", "4. Play", "5. Administration", "6. Parents", "7. Education", "8. Resources".** It holds: hero folders 1-8 ("2 Hero + Audience Card", "4. Hero + Audience Card", "7. Hero + Audience Card", the others "N. Hero"), with the audience-card Word files for Essential Elements, Curriculum and Play, and 8.0 Resources; the folder "English" (below); and the Essential Elements Word files and PDFs 2.2.0 The Prepared Environment (live), 2.2.1 The Prepared Environment Resources, 2.2.2 Essential Characteristics, 2.2.3 The Prepared Outdoor Environment, 2.2.4 Anji Play (2.2.1-2.2.4 dated 13-16 Nov, not yet built). 2.2.0 docx is 1.16 GB and 2.2.3 docx 226 MB: use tools/fetch_drive.py.
- **English Curriculum Resources Word files:** "Montessori Mentor/English" (1VZL3oTMC8eNapw1MpPymusl76fAVuoX0), one subfolder per page: 3.5.1 (1eeUf8nlSQVmwdHpHbolyRmXl3LUa0gXn), 3.5.2 (1yJ8fYyx9ATPYdMBMWTBt_VqETbULHjS7), 3.5.3 (1EIKZ6-ZifxRkiWpzjBzX9dd8kNf-tt3c), 3.5.4 (1SnQMiNrx3AzJN6UHWAV96wPD-AYI2aVk), 3.5.5 (18HcrdvDFW8IJZK7Y2h8WUsSZVTSkH9nh), 3.5.6 (1IOUkYdZIUIcFv9EX07zAV95CCjD_6qdD), 3.5.7 (1gWcPFmMGzYAdSqTbEz6ECe0IoispEmTQ). Files over 10 MB: tools/fetch_drive.py (tested 20 Dec 2026: 13 MB Resources 3 Word file fetched whole). It works only for files shared by link, as everything in "Montessori Mentor" is. The site montessorimentor.co.uk can be reached from the workspace (allowed 20 Dec 2026).
- **Word files for the other sections:** his older Drive folder https://drive.google.com/drive/folders/1e4C3pZMYVQ5A0CjFls6f4feLVWespwm0 is not visible to the Drive connector; the "Montessori Mentor" folder above has no page Word files for Curriculum (other than English), Play, Administration, Parents or Education (20 Dec 2026).
- **Hero images:** Drive "Montessori Mentor", one folder per section ("1. Hero", "2 Hero + Audience Card" (Essential Elements, id 1mETDphMO7MkqIgyLcn3IoT5M-c6elxgs), "3. Hero", "4. Hero + Audience Card", "5. Hero", "6. Hero", "7. Hero + Audience Card", "8. Hero" (Resources)). The older link https://claude.ai/artifact/BnnZQ8r4hibfzj53cfLkCs could not be opened with the Artifact tool on 20 Dec 2026, nor could The Prepared Environment's approved preview artifact named in section 7; the approved preview's page is in the repository (workspace/pages/pe-final/approved-preview-index.html).
- **Build guard:** retired 20 Dec 2026 (his words: "retired. it made the work extremely slow/borderling impossible"). tools/build_page.py no longer runs tools/build_guard.sh; the old page scripts for The Prepared Environment and The English Curriculum still call it - don't reuse those lines.

## 7. Current state (update this section at the end of every chat; no new handover files)
Last updated: 25 Dec 2026 21:12 (**7.3 Comenius: preview sent, waiting for his edits**: https://claude.ai/artifact/RPMYcWbA9MktqHLKEQzMFQ (build b10, his edits of 21:25-21:30 made), full preview gate and preview check PASSED; how to rebuild and what is open: records/comenius-EDITS.md. Then the same green lines, 40 between resource lines and 150 images on the other Education pages, and an Education template made from this page. 2.5.1 The Montessori Materials is on hold, his words 19:30 "I'll fix the images tomorrow. Leave this page for now": when its new Word file is in Drive, read records/the-montessori-materials-EDITS.md. Also ready, both files in Drive: 2.5.2 and 2.5.3, Resources template. 2.4.1 and 2.4.2 have no PDF, look again first. 2.3.0, 2.3.1, 7.1.1, 7.1.2, 7.2 and all of 2.2 live).

**Essential Elements (claude/essential-elements-plan.md):**
- **2.2.1 The Prepared Environment Resources:** approved 24 Dec 21:37 ("approved. ready for hostinger"), the-prepared-environment-resources-UPLOAD.zip sent, sha256 36c2fb09, GATE PASSED (records/checks/the-prepared-environment-resources-gate-24dec.txt). Live since 21:43 and checked live (index.html identical to the zip, all 40 images load). Original images sent 24 Dec 22:16. No menu links to it yet (one menu job at the end).
- **2.2.2 Essential Characteristics:** his edit "remove the table of contents" done, zip sent 24 Dec 22:13 (his words 21:58 "no further edits. prepare for hostinger"), sha256 f3835448, GATE PASSED (records/checks/essential-characteristics-gate-24dec.txt). Live and checked 25 Dec 00:27 (index.html identical to the zip). Preview https://claude.ai/artifact/8FvYL2tFqimaKXs4gEC8Xp
- **2.2.3 The Outdoor Environment:** his edits of 25 Dec made (records/the-outdoor-environment-EDITS.md), "no furtehr edits" 07:49, added image approved 08:11. the-outdoor-environment-UPLOAD.zip sent 25 Dec 08:31, sha256 a746ac07, GATE PASSED (records/checks/the-outdoor-environment-gate-25dec.txt). Preview https://claude.ai/artifact/2z4Vu3RuuW9xD83HqJCCda (build b14). Built from the Word file of 24 Dec plus settings; his Word file of 25 Dec (ed376cb5) has the same text. Live and checked 25 Dec 08:41 (index.html identical to the zip, all images load); original images sent. The link https://www.montessori.org.uk/ was down 24 and 25 Dec (its own server): retest. Rows of images that follow each other are one linked set (his words 07:34).
- **2.2.4 Anji Play:** his edits of 25 Dec made (records/anji-play-EDITS.md), "No furtehr edits" 09:56. anji-play-UPLOAD.zip sent 25 Dec 09:57, sha256 397ac039, GATE PASSED (records/checks/anji-play-gate-25dec.txt). Preview https://claude.ai/artifact/AgPgk66zjqUBxupL1AwGAt (build b9). His own hero (workspace/heroes/anji-play-hero-original.jpg, 960 px wide). Live and checked 25 Dec 09:58, original images sent.
- **2.2.3 new hero (25 Dec 09:57, his IMG_1960):** faces blurred, approved 10:03 with the right edge cropped (heroes/the-outdoor-environment-hero-2.jpg). index.html and images/hero-2.jpg sent; the only change in index.html is the hero's file name (browsers keep hero.jpg for 7 days). Live and checked 25 Dec 10:08, original image sent.
- **7.1.1 The Intellectual Roots of the Montessori Method:** "no further edits" 25 Dec 11:08. the-intellectual-roots-of-the-montessori-method-UPLOAD.zip sent 25 Dec 11:29, sha256 02d9ea61, GATE PASSED (records/checks/the-intellectual-roots-of-the-montessori-method-gate-25dec.txt). Preview https://claude.ai/artifact/DVo3y7EgvNVKsumHPLoZok (build b11). Live and checked 25 Dec 11:33 (index.html identical to the zip, all 30 images load), original images sent. Next: 7.1.2 Active Learning. Essay pages in Education carry the rotating hero (heroes/education) and its script (mm-hero-turn), which the Essay template lacks; copy both, and the spacing script, from pages/the-intellectual-roots-of-the-montessori-method.py for 7.1.2 and 7.2.
- **7.1.2 Active Learning:** approved 25 Dec 15:39, live and checked 15:44 (index.html identical to the zip 744d9acd, all images load), original images sent. GATE PASSED (records/checks/active-learning-gate-25dec.txt). Preview https://claude.ai/artifact/Umsbo7Z9AzMJ7S7gPGD2mW (build b15). Edits: records/active-learning-EDITS.md.
- **7.2 Constructivism:** approved 25 Dec 15:40, live and checked 15:44 (index.html identical to the zip 37aa4927, all images load), original images sent. GATE PASSED (records/checks/constructivism-gate-25dec.txt). Preview https://claude.ai/artifact/9qwsb43A9oMFFrkR3t51a3 (build b5). Mind in Society stays 1930 (his words 13:25; don't ask again). Edits: records/constructivism-EDITS.md.
- **No page in the Education section has a table of contents (his words, 25 Dec 15:21).** NO_TOC = True in the page's settings, and the spacing line that puts 40 under the hero (pages/constructivism-spacing.js has it). 7.1.1 was live with one: its new index.html (build b14, zip 86a945a9: also the eight educators 150 high, Newton still 120, the outer busts on the margins; approved 15:52 "no further edits"; GATE PASSED, records/checks/the-intellectual-roots-of-the-montessori-method-gate-25dec-2.txt) live and checked 25 Dec 16:05 (index.html identical, 30 images load).
- **Changing a page's title to something other than Word's:** the builder finds where the text starts by Word's title. If the title in Word is a plain centred line, keep Word's title in the build command and set the page's title after the build, as pages/constructivism.build.sh does.
- **Send the preview link with every zip** (25 Dec 15:38: "you didn't send me a url so I couldn't chekc it").
- **Fröbel (25 Dec 11:01, "always use Fröbel, everywhere"):** 8 live pages still have Froebel in his own text (listed in records/the-intellectual-roots-of-the-montessori-method-EDITS.md). Corrected together with the next menu update (his words, 25 Dec 11:30), not before: claude/to-do.md.
- **Next, before 2.3.0 (his words, 25 Dec 10:10: "Update to the plan: I want to do these three pages next"): 7.1.1 The Intellectual Roots of the Montessori Method, 7.1.2 Active Learning, 7.2 Constructivism.** Details, Drive ids and what each file holds: claude/education-plan.md in the Project.
- **2.3.0 The Three-Hour Cycle:** "no furtehr edits" and "faces blurring approved. no changes. prepare the page fpr hostinger" 25 Dec 17:38. the-three-hour-cycle-UPLOAD.zip sent 25 Dec 17:56, sha256 a7fb3f01, GATE PASSED (records/checks/the-three-hour-cycle-gate-25dec.txt). Preview https://claude.ai/artifact/A4wLBLBFWdfmKVWEhe8WRz (build b12). Live and checked 25 Dec 18:06 (index.html identical to the zip, all 90 images load), original images sent. Link it with the menu job. Edits: records/the-three-hour-cycle-EDITS.md.
- **2.3.1 The Three-Hour Cycle Resources:** "no furtehr edits. prepare hostinger" 25 Dec 18:48. the-three-hour-cycle-resources-UPLOAD.zip sent 25 Dec 18:52, sha256 f2d2c201, GATE PASSED (records/checks/the-three-hour-cycle-resources-gate-25dec.txt). Preview https://claude.ai/artifact/2f5pwGsg6QcvPSV2vuK6eh (build b7). Live and checked 25 Dec 18:58 (index.html identical to the zip, the hero loads), original image sent. Link it with the menu job. Edits: records/the-three-hour-cycle-resources-EDITS.md. To check afterwards: Resources pages may have lost the "#..." part of links into a book (same record).
- After those three: 2.3.0 The Three-Hour Cycle (Essay template; 81 image files: faces first), 2.3.1. 2.4.1 and 2.4.2 have no PDF in Drive yet (25 Dec 19:02); 2.5.1 has both files since 25 Dec, on hold.
- **2.5.1 The Montessori Materials:** ON HOLD since 25 Dec 19:30 (his words above). No preview sent. State, links changed and what is left: records/the-montessori-materials-EDITS.md.
- **Dead link on a live page (found 25 Dec):** The English Curriculum, Margaret Homfray, https://montessoriworld.org/info/Margaret-Homfray.html -> https://www.montessoriworld.org/about-montessoriworld . Not changed yet.
- **Look at where every link lands, not only at its answer (25 Dec):** a link in 2.5.1 answered normally but opened a football betting site. tools/link_gate.py does not see this.
- **An image beside a list or a quotation may not open on a click (25 Dec, 2.5.1):** the lines lay over it. In the page's CSS: html body main .mm-float{position:relative;z-index:1}. Live pages not checked for it yet.
- **When a Word file is replaced in the same workspace, delete the <file>.docx.media folder beside it:** tools/faces.py reads that cache and misses new images (25 Dec).
- The code check compares a page's menu with /home/claude/r1/live/the-english-curriculum/index.html: put the newest live Essential Elements page there first (25 Dec: The Outdoor Environment), since The English Curriculum's live menu does not link the new pages yet.

**Waiting on him (he uploads; Claude checks after):**
1. **Resources 3:** live and checked 25 Dec (index.html identical to the zip 5614fdf6, all files answer 200); original images sent 25 Dec.
2. **Menu update (Resources 8 removed):** done. Home page live and checked 25 Dec 16:14 (index.html 69daea62); the english-resources-8 folder is deleted (404); all 49 pages in the menu open and none lists Resources 8.
3. **Essay contents box (answered 24 Dec 16:59):** the wider box, yes, and it is in the Essay template (max-width 1220 at 641 px and wider); "Table of contents" at 20, no, it stays 18. The English Curriculum page held from 22 Dec (toc22/new) has both changes: rebuild it with the box only before it is sent.

**Live (checked 25 Dec):** Biography, The English Curriculum, English Resources 1-7, 2.2.1, 2.2.2, 2.2.3, 2.2.4, 2.3.0, 2.3.1.

**Templates:** Resources Code Template 74158f4b (25 Dec, his words 07:40 "change the settings in the template so there is a bigger space above blue headings", 07:42 "all blue headings except above the first one ina set": every blue title inside an entry 40 below the line above it, was 25; the first one under a red name keeps 25). Before it da1d70c0 (24 Dec, his "yes" 10:56 to "the spacing script measures the page once per pass instead of once per line": lastBase reads backwards from the element, met() cached per pass; Resources 1-7 equal to 1 px at 1440/768/390). Essay Code Template eb62b0b7 (24 Dec, contents box 1220). tools/v8/strip_compare_nolive.py pinned to both.

**How a page now gets to him (24 Dec, his "Implement 1 and 2", "put 1, 2, 3 and 4 in place"):**
- `bash workspace/tools/preview_full.sh DIR PAGE BUILD TEMPLATE` runs every final check (height and speed at 1440 and 390, code, format, lines, place, links) and the send gate in preview mode (MM_PREVIEW_MODE=1) on each preview build, and writes PAGE.fullgate.ok. preview_looked.py refuses PREVIEW CHECK PASSED without it. So a fault surfaces while building, not at the zip.
- preview_looked.py also needs word/looked.txt (tools/word_check.py with the Word PDF, not the docx), numbers_gate.py (every hand-set size listed with its source in tools/allowed/PAGE-numbers.txt; key is the exact CSS text, e.g. "height:150px") and overlap_check.py.
- Height and speed results are cached per exact zip in /home/claude/gate-cache and reused by both gates (second run 2 s instead of 4 min).
- run_final_page.sh (now in workspace/tools; copy to /home/claude) runs its six checks side by side. The send gate skips the 122-width check and the screenshot review when compare.txt proves the zip is the approved preview plus copy protection.
- link_gate.py retries a 429 or no answer at all (000) twice, 8 s apart. Sites that still refuse the checker are confirmed in the cloud browser and listed in tools/allowed/PAGE-links.txt.
- After a small edit: `python3 workspace/tools/changed_parts.py OLD NEW` finds changed parts from the code and cuts each out at 8 widths plus whole pages at 1440/390, for agents to check. If any style or script changed it exits 2 and the full check runs instead (picture comparison was tried and dropped: the spacing scripts move text a few pixels between two openings).
- Open jobs go in the task list beside the chat, in his order; the next starts as soon as one finishes.

**Lessons from 24 Dec (a bad day; his words "All fucking day to make minor changes to the fucking template", "Like you can't order work properly?"):**
- A fault in the template (phone speed) was there from the first build but only the final gate measured it - hence the one gate above.
- A full-page screenshot resizes the window and the Resources spacing scripts re-run on resize; take page pictures screen by screen when comparing.
- Lazy images with height:auto inside a flex pair start at 0 high on phones and the page grows after scrolling; give them their final height (fixed on Resources 3, the Origin pair).
- Answer every message at once and keep working; give real times and report before a time is missed; when a job ends, start the next one on the list immediately.
- Check the live site before announcing a job: on 24 Dec "starting Resources 4" was announced though 4 was already live.

**Next after the three items above: Essential Elements, by claude/essential-elements-plan.md** (his answers 24 Dec: starts when he says English Resources is finished; work starts at 2.2.1 The Prepared Environment Resources; finish each sub-section whole; finished sections are not revisited). The set-up fingerprint failure that plan names was fixed at the end of 24 Dec (both FINGERPRINTS lists renewed and pushed). Other sections' menu entries with no page yet (counted 20 Dec: Curriculum 8, Play 11, Administration 10, Parents 7, Education 21): the order is his. The Resources 2 Yopp link (open from 23 Dec). The Essay template queue below.

**Essay Code Template - queued, not yet in the template** (each needs a live preview and his written yes to one sentence, section 3b):
1. Template change 1: the one spacing rule with his current figures (30 between blocks, 50 above red headings, 18 after a blue sub-heading before text, 40/40 quotations, 40 hero to "Table of contents", 40 last line to footer, red heading line 16, side images level at 641 and wider). Shown 12 Nov on the preview above; he has not said yes.
2. 40 above and 40 below image rows, every page (agreed 11 Nov). Note: the template's own scripts already set 40 next to text; the one spacing rule sets 30, so 40 must be added to the rule.
3. At 641-830, rows of images shrink to fit instead of swiping (agreed 11 Nov).
4. 40 above a blue heading after text or a quotation: given for The English Curriculum and The Prepared Environment; ask before making it general.
5. No line under a Table of contents entry on hover, and no invisible line under the entries (12 Nov: "should NOT appear", "In the template and on this page").
6. No beige lines directly above red headings (12 Nov: "no beige lines directly above red headings - this page and on the template"). The template's own invisible line under the Table of contents also breaks his rule against invisible lines.
7. Gap between lines of quotations 20 (12 Nov: "make the gap between lines of quotations 20 on this page and in the template"); now 24 (lines 36 apart).
8. The layout script fix from The English Curriculum (page jumping, first images about 3 s): tools/allowed/the-english-curriculum-code.txt.
9. Five faults at 390 from The Prepared Environment (Shelf Length images, Mats image, 38 gap above the Windows dots, chairs table wrapping, swipe strips at 641-768) - check them again on the new live page; some may be gone.
10. Make make_final.py, onecheck.js and the gate work for any page.

**Lessons from the 21 Dec chat:**
- Answer his question in the reply he asks it in (21 Dec: "Try and answer questions when they're asked in future"). He is working while Claude works; a question left for later costs him a message.
- Edits are not held for a "go" (21 Dec: that was "an offhand comment yesterday", not a rule). Each edit is made on the preview as it arrives; the check and the republish are done once when they stop. He can send more at any time.
- The format check against the Word file earned its place: it found two captions the page was missing and the upright captions. Read its categories, not only its count.
- A caption in Word may be a plain paragraph in a text box, not a "Caption" paragraph. The PDF decides where a caption belongs.
- A preview went to him straight from the build, unlooked at. Both faults in it would have been caught by opening the page: every caption missing, and the signature strip filling a row. The preview check in section 2 step 2 now stands in the way; it was tested on that very build and fails it.
- Captions: his Word files keep them in text boxes (style "Caption"), which the converter has not read since 29 Sept 2026 (his answer 12b). A page may now ask for them in its settings file (CAPTIONS_FROM_WORD = True, or CAPTION = {...} by Word image name) and every one is checked against the PDF: a caption is used only where the PDF draws that exact line directly under that photo. Nothing is automatic, so no page built before today changes. The builder now passes those two settings, and only those two, to the converter.
- A Word picture is no longer paired with a place in the PDF whose shape differs by more than 1.6 times. The Biography signature (5.8:1) had been matched into a photo's place inside a row.

**Lessons from the 12 Nov chat:**
- Set-up failed at first: tools/v8/FINGERPRINTS.txt was not updated when strip_compare_nolive.py changed (11 Nov). Fixed and pushed. After changing any listed file, renew both FINGERPRINTS lists.
- (21 Dec) Hostinger's cache (hcdn) answers 429 when the live site is asked for several pages quickly from the workspace; it clears after a minute or two. A job that downloads many live pages (the fixes job, a menu change on 42 pages) must pause between them, a second or so each, and treat a 429 as "wait and ask again", never as a missing page.
- (20 Dec) GitHub was found unreachable and the work moved to a zip bundle on Drive. (21 Dec) GitHub is reachable again: the repository tool attaches the repository and the clone works. The bundle is retired. It had also quietly stripped the executable mark from 68 scripts, which the repository keeps.
- He asked for edits to be queued; making them straight away was wrong. Queue, then make all together when he says.
- Answer exactly what he asks, one number; don't add a second measurement.

**Versions:**
- Essay Code Template sha256 eb62b0b7, Resources Code Template 74158f4b (25 Dec). Before-copy of the Resources template from before 24 Dec: git history (commit 57046a5).
- tools/v8/strip_compare_nolive.py is pinned to both.
- The repository holds these; a fresh clone proves it (section 8).

## 8. End of each chat
1. Update section 7 of this file, editing the master copy workspace/START-HERE.md in the repository. When this file starts or stops naming a file, folder, Drive id, fingerprint or link, change workspace/refs.txt to match.
2. Renew the fingerprints of changed working files (`sha256sum -c FINGERPRINTS.txt` must pass, run from the folder the list sits in), then the references check: `python3 /home/claude/montessori-mentor-templates/workspace/tools/refs_check.py`. It checks everything this file names (list: workspace/refs.txt) against the working copy, Drive and the site, and writes /home/claude/refs-check/connector-checks.txt: check each line with the Drive connector (get_file_metadata: exists, not trashed, title as given), the Artifact tool (get_artifact) or the Projects tool (project_info lists the doc), write `<target> OK` or `<target> FAIL <reason>` lines to /home/claude/refs-check/connector-results.txt, and run it again. It must end REFS CHECK PASSED.
3. Upload workspace/START-HERE.md to the Project as claude/START-HERE.md with project_write local_path (same bytes as the master).
4. Commit every changed file and push: `git push origin main`. Then a fresh clone must match the working copy: both templates at their current fingerprints (section 7) and both FINGERPRINTS lists passing. Nothing else is uploaded anywhere; the zip, the upload, the download-back comparison and the trashing are gone (21 Dec 2026).
