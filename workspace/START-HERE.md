# Montessori Mentor website - start here

The only instructions file. Updated 9 Nov 2026 (sections 2, 6 and 7 updated 12 Nov evening; sections 1, 3, 3b, 4, 6, 7 and 8 updated 20 Dec 2026 for the Drive bundle; sections 1, 3b, 4, 6, 7 and 8 updated 21 Dec 2026, when GitHub was found to be reachable again and the bundle was retired). It replaces every earlier START-HERE, HANDOVER, DECISIONS-LOG, BUILD-ORDER, check list, lessons file and agent instruction (owner, 9 Nov: "Remove old outdated unhelpful commands orders etc from start-here. I want each new chat to open with this plan, this way of building a page"). Those files have been removed from the Project; copies are kept in workspace/records/ for history only. Never follow them. Where two decisions conflict, the most recent one is followed.

**At the start of every chat, follow section 1 of claude/START-HERE.md. One page per chat.**

The website is montessorimentor.co.uk. The pages are built from the owner's Word essays and hosted on Hostinger.

## 1. Start of each chat
1. Set up the workspace. The working copy is the GitHub repository omuirithe-a11y/montessori-mentor-templates (templates, workspace with every tool, and the handover check tools). Its address never changes, so there is nothing to search for. Attach it to the session with the repository tool (add_repo: owner omuirithe-a11y, repo montessori-mentor-templates, access push), then:
   ```
   git clone --depth 1 https://github.com/omuirithe-a11y/montessori-mentor-templates /home/claude/montessori-mentor-templates
   cd /home/claude/montessori-mentor-templates && bash workspace/tools/setup_workspace.sh
   ```
   It ends with SET-UP SUCCEEDED or SET-UP FAILED (tested 21 Dec 2026: SUCCEEDED). If it fails, tell the owner before doing anything else. For faces work also run `python3 /home/claude/mm/tools/blur/setup_blur.py` (installs mediapipe and downloads the two Google face models, checking their fingerprints; the sources were reachable on 20 Dec).
2. Read this file (the master copy is workspace/START-HERE.md in the repository; the Project copy is uploaded from it), claude/preferences.md and claude/site-facts.md.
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
- **Current templates (12 Nov evening):** Essay sha256 31c43e91, Resources 7f9458c9. Drive's Templates folder has these; workspace/templates/ holds older copies (9c8448c3, f14174ee) - don't use them.
- **His Word files, PDFs, heroes and audience cards (shared 20 Dec 2026):** Drive folder "Montessori Mentor", https://drive.google.com/drive/folders/1J94_nAXZc2L1Mrdc0Tiro_1RiR6oTNAu **Every new or updated Word document goes here (his words, 21 Dec 2026), in its section folder: "1. Home Page" (1bHiRCNMxS-yLY-C7iG6uL4l0FavwqT2G), "2. Essential Elements", "3. Curriculum", "4. Play", "5. Administration", "6. Parents", "7. Education", "8. Resources".** It holds: hero folders 1-8 ("2 Hero + Audience Card", "4. Hero + Audience Card", "7. Hero + Audience Card", the others "N. Hero"), with the audience-card Word files for Essential Elements, Curriculum and Play, and 8.0 Resources; the folder "English" (below); and the Essential Elements Word files and PDFs 2.2.0 The Prepared Environment (live), 2.2.1 The Prepared Environment Resources, 2.2.2 Essential Characteristics, 2.2.3 The Prepared Outdoor Environment, 2.2.4 Anji Play (2.2.1-2.2.4 dated 13-16 Nov, not yet built). 2.2.0 docx is 1.16 GB and 2.2.3 docx 226 MB: use tools/fetch_drive.py.
- **English Curriculum Resources Word files:** "Montessori Mentor/English" (1VZL3oTMC8eNapw1MpPymusl76fAVuoX0), one subfolder per page: 3.5.1 (1eeUf8nlSQVmwdHpHbolyRmXl3LUa0gXn), 3.5.2 (1yJ8fYyx9ATPYdMBMWTBt_VqETbULHjS7), 3.5.3 (1EIKZ6-ZifxRkiWpzjBzX9dd8kNf-tt3c), 3.5.4 (1SnQMiNrx3AzJN6UHWAV96wPD-AYI2aVk), 3.5.5 (18HcrdvDFW8IJZK7Y2h8WUsSZVTSkH9nh), 3.5.6 (1IOUkYdZIUIcFv9EX07zAV95CCjD_6qdD), 3.5.7 (1gWcPFmMGzYAdSqTbEz6ECe0IoispEmTQ). Files over 10 MB: tools/fetch_drive.py (tested 20 Dec 2026: 13 MB Resources 3 Word file fetched whole). It works only for files shared by link, as everything in "Montessori Mentor" is. The site montessorimentor.co.uk can be reached from the workspace (allowed 20 Dec 2026).
- **Word files for the other sections:** his older Drive folder https://drive.google.com/drive/folders/1e4C3pZMYVQ5A0CjFls6f4feLVWespwm0 is not visible to the Drive connector; the "Montessori Mentor" folder above has no page Word files for Curriculum (other than English), Play, Administration, Parents or Education (20 Dec 2026).
- **Hero images:** Drive "Montessori Mentor", one folder per section ("1. Hero", "2 Hero + Audience Card" (Essential Elements, id 1mETDphMO7MkqIgyLcn3IoT5M-c6elxgs), "3. Hero", "4. Hero + Audience Card", "5. Hero", "6. Hero", "7. Hero + Audience Card", "8. Hero" (Resources)). The older link https://claude.ai/artifact/BnnZQ8r4hibfzj53cfLkCs could not be opened with the Artifact tool on 20 Dec 2026, nor could The Prepared Environment's approved preview artifact named in section 7; the approved preview's page is in the repository (workspace/pages/pe-final/approved-preview-index.html).
- **Build guard:** retired 20 Dec 2026 (his words: "retired. it made the work extremely slow/borderling impossible"). tools/build_page.py no longer runs tools/build_guard.sh; the old page scripts for The Prepared Environment and The English Curriculum still call it - don't reuse those lines.

## 7. Current state (update this section at the end of every chat; no new handover files)
Last updated: 21 Dec 2026 afternoon (the working copy moved back to GitHub; the fixes job live; Biography built and sent).

**21 Dec 2026:** the working copy moved back to the GitHub repository and the zip bundle was retired (sections 1, 6 and 8). Yesterday's work was pushed to the repository, which had been left at 12 Nov. Start of a chat is now: attach the repository, clone, set up - no search, no download, no unzip. End of a chat is one push. The references check moved to the end of a chat.

**The fixes job: done and sent, 21 Dec 2026** (fixes-21dec.zip, index.html only, one folder per page: the-history-of-education, practical-life-resources, essential-elements-resources, the-history-of-montessori-education). Each page is the live page of 21 Dec with one substitution and nothing else (proved by rebuilding it from the live copy); after the menu change both menu pages' menus equal a page that already had the link, apart from the aria-current marks; checked at 1440 and 390 with the panel opened. **Live 21 Dec 2026** (he uploaded the four index.html files and flushed the cache): each live page is byte for byte the page sent, the checks pass again on the live pages, and /the-english-curriculum/ answers 200. The English Curriculum is now linked in the menu of all 42 live pages.

- His answer, 21 Dec 2026: the third spelling on The History of Education stays as it is - "Froebel" inside the description of Barbara Ruth Peltzman's reference book ("no leave it"). The rule Fröbel is for his own text. Don't correct this one in a later chat.

**Site, checked 20 Dec 2026 in the live menu:** 43 pages live; 68 menu entries have no page yet (Essential Elements 11, Curriculum 8, Play 11, Administration 10, Parents 7, Education 21). Counted from the home page's menu. Checked on all 42 linked pages 20 Dec: the 12 Nov menu fix is live on 40; on essential-elements-resources and the-history-of-montessori-education "The English Curriculum" is still plain text. The 7 Nov fixes are not live: History of Education still has "Froëbel" once ("Friedrich Froëbel"; rule: Fröbel), and Practical Life Resources' footer has no "© 2026".

**The first task of the next chat** (his question, 21 Dec): check whether Biography is live at https://montessorimentor.co.uk/biography/ (byte-compare it with the zip that was sent, sha256 d9adef43, as was done for the fixes job), then ask him which English Curriculum Resources page to build and build that one, by section 2. One page per chat.

**The plan:**
1. Work left: the 68 pages; the 10 queued Essay template changes below (each needs a preview and his written yes); menu changes as their own job (section 3).
2. Order (his answers, 20 Dec 2026): first the fixes job (below); then Biography, once he has put his updated file in Drive; then English Resources 1-7, starting with the page he names, one page per chat. After that, the order is his.
3. Each page is finished by section 2, and the original images go to him as a download after publishing.
4. Finished means live and linked from every page's menu.
5. Progress is recorded here at the end of each chat.

**His answers, 20 Dec 2026:**
- The missing fixes are redone as their own job before the English Resources pages, by section 3 (index.html only, byte-compared with live outside the change): "Fröbel" for "Froëbel" on https://montessorimentor.co.uk/the-history-of-education/ ; "© 2026 Montessori Mentor" in the footer of https://montessorimentor.co.uk/practical-life-resources/ ; The English Curriculum linked in the menu of https://montessorimentor.co.uk/essential-elements-resources/ and https://montessorimentor.co.uk/the-history-of-montessori-education/ . The 7 Nov zip of these fixes is not on Drive: make them again from the live pages.
- Biography is rebuilt from his updated Word file. **His words, 21 Dec 2026: "Any new or updated Word docs will be in this folder" - Drive "Montessori Mentor" (1J94_nAXZc2L1Mrdc0Tiro_1RiR6oTNAu), one folder per section.** The Biography update is "1. Home Page/1.5 Biography.docx" (id 1rzgboBbxZjAE5Ln-9TLCpS7su_5IsWIE, 32 MB, changed 20 Dec 2026; the newest Biography file in that folder; over 10 MB, so tools/fetch_drive.py). "Claude December 2026/pages updated" is no longer used. The live page lacks the opening sentence on the AMI source, several captions and some wording of the 28 Oct file.
- The changes made to the Essay template during the English Curriculum build (4-7 Nov) stay in the template.
- When a template changes, only the page being worked on is rebuilt ("the template is still being refined ... At that point, I want to double back and use that final template"): once the template is final, every page is rebuilt with it.
- The build guard is retired (section 6).
- The claude.ai data export of 16 Nov was not kept; he may download a new one (Settings > Privacy > Export data). Not needed for the plan.

**Next job (his words, 12 Nov: "tomorrow english resources will be built"; the fixes job is live and Biography is sent): build the English Curriculum Resources pages** (menu entries Resources 1-7 under The English Curriculum), from the Word files in the Drive folder in section 6, with the Resources Code Template, by section 2. One page per chat (rule 11): start with the first page he names. Faces first for any image with children. Note the menu names (Resources 1 - Montessori ... Resources 7 - Articles, Books and Research) differ a little from the Drive folder names; ask him which name the page takes if the Word file does not settle it.

**Biography: built, approved and sent, 21 Dec 2026. Not yet confirmed uploaded.** Upload zip sha256 d9adef43, GATE PASSED (gate output: records/checks/biography-gate-21dec.txt). His approval: "Finished. Looks good." (10:44), "Italics are right." (10:58), "Go" (13:34) to the list of changes made after his approval.
- Built from Drive "Montessori Mentor/1. Home Page/1.5 Biography.docx" (1rzgboBbxZjAE5Ln-9TLCpS7su_5IsWIE, changed 20 Dec 2026), with the Essay Code Template, the live Home-section hero and images shown at 960. Build command: pages/biography.build.sh; page settings: pages/biography.py; his edits re-applied by pages/biography-edits.py, so a rebuild gives the approved page again without hand work.
- Faces: none blurred. His words, 21 Dec: "no photos on this document need to be blurred." (record pages/biography-noblur.json.)
- 34 images (23 on the old live page), 18 captions. His edits, in his words: records/biography-EDITS.md - one caption for the India row, a divider before the AMI line, the last row's gaps halved, the San Francisco caption on four lines, captions italic.
- His word on image sizes, 21 Dec: "There are no bigger file sizes freely available, so I have no choice but to use those." Ten of the 34 are under 1600 px on the long side (smallest 260). Don't raise it again.
- The page's own code beyond the template: tools/allowed/biography-code.txt. What may differ from the approved preview: pages/biography-compare-allowed.txt.

**The Prepared Environment: live 12 Nov 2026** (he uploaded it). Approved preview version 8, https://claude.ai/artifact/H4KWYZ1yfhrk5wPTbN5yTD. Upload zip sha256 8612affd, GATE PASSED (record: workspace/records/the-prepared-environment-gate-12nov.txt). Live check: the live index.html equals the sent page; all 431 images load; spacing ok at 1440, 768, 390. His edits, in his words: workspace/records/essay-template-and-prepared-environment-EDITS-12nov.md. Made on this page only: all dividers removed and two added back (above "Preparing environments" and "But I digress ..."); rows of images 40/40; 20 under Before/After (blue); gap between quotation lines 20; no line under Table of contents entries; gaps of 50 in six rows (narrowing on narrower screens before the images shrink); Mats image moved into the row below; quotation wrapping the Madonna circle; text edits. The unblurred full-size originals (215, from the Word file, named by their number on the page) were sent to him as four downloads (001-057, 058-145, 146-165, 166-216; the upload limit is 400 MiB per file).

**Menu (12 Nov):** both templates now link The English Curriculum (his "make it"; on GitHub, re-pinned). Sent to him, not yet confirmed uploaded: menu-fix-12nov.zip - 42 live pages, index.html only: The English Curriculum linked in the menu on every page; A Montessori Journey's out-of-date Resources panel replaced (Books by Montessori, Books of Interest, Picture Books, Websites); The Montessori Curriculum page's "Language" link now goes to /the-english-curriculum/ (was a dead address). Byte-compared with live (only those changes), menu checked on every page at 1440 and 390. Checked 20 Dec 2026: live on 40 of the 42 pages; the other 2 are in the fixes job above.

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
- Essay Code Template sha256 31c43e91, Resources Code Template 7f9458c9 (12 Nov evening: The English Curriculum linked in the menu). Before-copies in workspace/records/template-before-12nov-menu/ and template-before-12nov/.
- tools/v8/strip_compare_nolive.py is pinned to both.
- The repository holds these; a fresh clone proves it (section 8).

## 8. End of each chat
1. Update section 7 of this file, editing the master copy workspace/START-HERE.md in the repository. When this file starts or stops naming a file, folder, Drive id, fingerprint or link, change workspace/refs.txt to match.
2. Renew the fingerprints of changed working files (`sha256sum -c FINGERPRINTS.txt` must pass, run from the folder the list sits in), then the references check: `python3 /home/claude/montessori-mentor-templates/workspace/tools/refs_check.py`. It checks everything this file names (list: workspace/refs.txt) against the working copy, Drive and the site, and writes /home/claude/refs-check/connector-checks.txt: check each line with the Drive connector (get_file_metadata: exists, not trashed, title as given), the Artifact tool (get_artifact) or the Projects tool (project_info lists the doc), write `<target> OK` or `<target> FAIL <reason>` lines to /home/claude/refs-check/connector-results.txt, and run it again. It must end REFS CHECK PASSED.
3. Upload workspace/START-HERE.md to the Project as claude/START-HERE.md with project_write local_path (same bytes as the master).
4. Commit every changed file and push: `git push origin main`. Then a fresh clone must match the working copy: both templates at their current fingerprints (section 7) and both FINGERPRINTS lists passing. Nothing else is uploaded anywhere; the zip, the upload, the download-back comparison and the trashing are gone (21 Dec 2026).

**22 Dec 2026, evening:** Resources 4 finished (gate passed, f1eb685b; sent 20:3x and again 20:55). Resources template: contents box lined up with the headings and its title 20 px (entries 18), pinned 86eccc93. The same two changes made to the live index.html of The English Curriculum and Resources 1-3 (contents-title-4-pages-UPLOAD.zip, byte-proved). **Open, his answer due 23 Dec:** whether the Essay template (and The English Curriculum, whose headings are 18 px) gets the two changes - his words 20:55: "I need to think about this and decide tomorrow. For now I won't upload the new curriculum html". Next page: Resources 5.
