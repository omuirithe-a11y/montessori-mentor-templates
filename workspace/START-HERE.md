# Montessori Mentor website - start here

The rules, on one page (his answer of 27 Dec 2026, 15:58: cut down at the end of that chat). The history is in workspace/records/START-HERE-history.md in the repository: open it only when a job below names it. His preferences are in claude/preferences.md, open jobs in claude/to-do.md. The newest words of his always win.

**At the start of every chat, follow section 1. One page per chat.**

**Next pages (his words, 27 Dec 2026, 16:32: "Leave those two pages for now. The next pages to build are in Education. Build those pages in order"):** the Education pages, in number order, one at a time (claude/education-plan.md). Mixed-Age Groups (2.4.1) and its Resources (2.4.2) are left for now: don't raise them.

## State, 27 Dec 2026, 19:59
- All 63 pages have the current numbers, one menu of 63 links, and Fröbel. The 41 older ones were measured at three widths with their images (no covered text, broken image, sideways scroll or large empty space). 
- **All 63 pages are live and checked, 27 Dec 19:59** (uploaded by him, 19:45): every index.html identical to the file sent, all 4,385 images answer, all 63 menu links open. Hostinger compresses images, so a live image never has the size of the file sent. The old address /the-practical-life-curriculum-2/ sends visitors to the new one (uploaded and checked 20:03).
- Open: School Handbook, the PDF of Austin Montessori School is dead (an expired Google address, also on the live page); no replacement found yet.
- **7.4 John Locke:** done. Live and checked 27 Dec 21:36, original images sent: https://montessorimentor.co.uk/john-locke/ . Link it on the other 63 pages with the next menu update. Records: records/john-locke-EDITS.md.
- **7.5 Jean-Jacques Rousseau:** built, passed by the agent, preview sent 27 Dec 22:18: https://claude.ai/artifact/VEhbAajS9GZrn453772AiA . Approved 22:46, upload file sent (sha256 c9d83ad4); he uploads it. Records and state: workspace/records/jean-jacques-rousseau-EDITS.md. After it: 7.6 Pestalozzi (claude/education-plan.md), in a new chat.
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
4. An agent that did not make the page reviews it at all five widths (workspace/tools/AGENTS-BRIEF.md). Correct what it finds, then an agent reviews the corrected version, until its report begins PASSED.
5. **No link to him until an agent has reviewed and passed that exact version** (his words, 27 Dec 2026, 20:26: "in future do not send me any links to new pages until an agent has reviewed and passed them"). Record the report with `python3 workspace/tools/agent_pass.py record PAGE_DIR REPORT.txt`; `agent_pass.py check PAGE_DIR` must print AGENT PASS OK, then the link goes, plain, on its own line. No copy protection in previews.
6. Make each edit as he sends it. Write his words in workspace/records/<page>-EDITS.md. Check the changed places yourself, then update the preview (his words, 27 Dec 20:48: "the agent doesn't need to review the changes").
7. A rule or number he gives goes into the template at once, and into numbers.txt.
8. **The upload file only when he says "prepare for hostinger".** Not at "no further edits", not at an approval. Don't mention it or ask. Then: workspace/pages/pe-final/make_final.py, copy protection on, the gate must pass, send the zip with the page's address.
9. When he says it is uploaded: compare the live page with the zip, then send the original images.

New pages one at a time. The next is not started while he reviews one.

## 3. A change to many pages
Try it on 2 pages, check those at computer, tablet and phone width, then do the rest. The older live pages are made by workspace/tools/update_live.py, the 22 pages of late December by fix_week_27dec.py, the menu by menu_current.py (one menu, every page).

## 3b. Lessons not to repeat
- **The order never changes:** (a) make the page; (b) run workspace/tools/check_pages.py on it, with its images; (c) look at every picture it makes; (d) correct everything; (e) run it again on what changed; (f) then an agent, again after corrections, until it says PASSED; (g) then he gets the link. The program costs almost nothing; six agent runs on 27 Dec cost about 1.4 million tokens and mostly found what the program finds.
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
