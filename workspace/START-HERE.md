# Montessori Mentor website - start here

The rules, on one page (his answer of 27 Dec 2026, 15:58: cut down at the end of that chat). The history is in workspace/records/START-HERE-history.md in the repository: open it only when a job below names it. His preferences are in claude/preferences.md, open jobs in claude/to-do.md. The newest words of his always win.

**At the start of every chat, follow section 1. One page per chat.**

**Next pages (his words, 27 Dec 2026, 16:32: "Leave those two pages for now. The next pages to build are in Education. Build those pages in order"):** the Education pages, in number order, one at a time (claude/education-plan.md). Mixed-Age Groups (2.4.1) and its Resources (2.4.2) are left for now: don't raise them.

## State, 27 Dec 2026, 18:45
- All 63 pages have the current numbers, one menu of 63 links, and Fröbel. The 41 older ones were measured at three widths with their images (no covered text, broken image, sideways scroll or large empty space). He has not yet seen or approved the final versions.
- **Upload files sent 27 Dec 18:56, on his words 18:48 "i need the updated files for each page":** 1-pages-UPLOAD.zip (fa17a101, sent again 19:15 with Biography complete: the first, 0a4657d1, held only 22 of its 69 images; also biography-UPLOAD.zip 27786aa9), 2-montessori-materials-3-pages-UPLOAD.zip (b4e925e9), 3-the-practical-life-curriculum-UPLOAD.zip (4e3c0106). Every earlier zip is out of date. When he says they are uploaded: compare every live index.html with the file in the zip, look whether every image loads, and that the 63 menu links open. The 22 pages of the week were opened once more with their images before sending: no faults.
- The Practical Life Curriculum moves to /the-practical-life-curriculum/ (his words, 16:01): that folder complete with all its images, and a small page at the old -2 address that sends visitors on.
- Open: School Handbook, the PDF of Austin Montessori School is dead (an expired Google address, also on the live page); no replacement found yet.
- The finished pages (index.html, gzip) are in the repository: workspace/pages/final-27dec/<page>.html.gz. Start from these.

## 1. Start of each chat
1. add_repo (owner omuirithe-a11y, repo montessori-mentor-templates, access push), once, then:
   ```
   git clone --depth 1 https://github.com/omuirithe-a11y/montessori-mentor-templates /home/claude/montessori-mentor-templates
   cd /home/claude/montessori-mentor-templates && bash workspace/tools/setup_workspace.sh
   ```
   It must end SET-UP SUCCEEDED. If not, tell him first.
2. Read this file, claude/preferences.md, claude/to-do.md and claude/site-facts.md.
3. First reply: one line on the set-up, then the answer to his message.

Never use WebFetch or anything else that asks him for approval again and again. Test links with curl, then a browser here, then the cloud browser.

## 2. A new page
1. Images with children: faces first, by claude/BLUR-METHOD-26-oct.md. Read it in full before starting.
2. Build once from his Word file (Drive, tools/fetch_drive.py) and the right template: Essay, Education or Resources Code Template (`python3 tools/build_page.py`; command in workspace/pages/<page>.build.sh). The numbers, spacing and menu are already in the templates. Add no spacing script of its own.
3. Check it yourself: words against the Word file, every link and where it lands, and `python3 workspace/tools/check_pages.py` with its images at 1440, 1024, 768, 641 and 390. Look at every picture it makes.
4. One agent that did not make the page checks it once (workspace/tools/AGENTS-BRIEF.md). Correct what it finds. A second check covers only the places that changed.
5. Send him the preview link, plain, on its own line. No copy protection in previews.
6. Make each edit as he sends it. Write his words in workspace/records/<page>-EDITS.md. Check the changed places, update the preview.
7. A rule or number he gives goes into the template at once, and into numbers.txt.
8. **The upload file only when he says "prepare for hostinger".** Not at "no further edits", not at an approval. Don't mention it or ask. Then: workspace/pages/pe-final/make_final.py, copy protection on, the gate must pass, send the zip with the page's address.
9. When he says it is uploaded: compare the live page with the zip, then send the original images.

New pages one at a time. The next is not started while he reviews one.

## 3. A change to many pages
Try it on 2 pages, check those at computer, tablet and phone width, then do the rest. The older live pages are made by workspace/tools/update_live.py, the 22 pages of late December by fix_week_27dec.py, the menu by menu_current.py (one menu, every page).

## 3b. Lessons not to repeat
- **The order never changes:** (a) make the page; (b) run workspace/tools/check_pages.py on it, with its images; (c) look at every picture it makes; (d) correct everything; (e) run it again on what changed; (f) then one agent, once; (g) then he gets the link. The program costs almost nothing; six agent runs on 27 Dec cost about 1.4 million tokens and mostly found what the program finds.
- **Never test a page without its images.** Download them first. An image sized by a script or by its file is not tested otherwise.
- **A page that has passed is frozen.** If it, or a script or style it uses, changes afterwards, it has not passed any more: run the program on it again before saying so. (Culture Resources: an image was put over the text by a correction made after the page had passed.)
- **Before sending only some of the images of a page, compare the files themselves with the live ones, not their names.** Biography (27 Dec): the live page was an older version, and the same numbers were different images. He found it by asking about the numbering.
- **Never correct a page while an agent is checking it.**
- **No shared patch across many old pages.** The older pages carry several spacing scripts that work against each other. An older page that needs real work is rebuilt from the template by itself. The 41 older pages corrected on 27 Dec are frozen: tools/now_numbers.js and update_live.py are not changed again after the last run.
- **Correct what a reader notices.** Up to 2 off is right. Don't start another round for a few pixels.
- **A tablet row of images, an album that opens, a phone column:** open and measure them too, several loads each. One right load proves nothing when a script does the layout.
- **Say what is known, not a guess.** On 27 Dec a cause was given to him before it had been checked, and it was wrong. When a time is going to be missed, tell him before it passes.

## 4. Working with him
- Answer at once, briefly, only what he asked. Spacing is one bare number.
- Don't ask what is obvious. If he has already asked for the work, do the next step.
- Decide what the evidence settles. Ask only for his decisions, his taste and his approvals, one simple question.
- "Corrected" or "checked" only after it has been measured.
- While something runs, do the next job. Give real times, and say so before one is missed.
- Correct typos in his text without asking. Never change the titles of published books. Say "image".
- Never hand him a site to open or a command to run. His original files are never edited.

## 5. Where things are
- Templates: top of the repository. Education is made by workspace/tools/education/make_template.py from the Essay template; never edit it directly.
- Word files, PDFs, heroes: https://drive.google.com/drive/folders/1J94_nAXZc2L1Mrdc0Tiro_1RiR6oTNAu
- Drive ids, preview links, fingerprints, past lessons: the history file.

## 6. End of each chat
1. Update claude/to-do.md. Add what happened to the history file, not here.
2. Renew FINGERPRINTS.txt for changed files. Run workspace/tools/refs_check.py.
3. Commit and push. Upload this file to the Project as claude/START-HERE.md.
