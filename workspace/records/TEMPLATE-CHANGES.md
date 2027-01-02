# Changes scheduled for the Essay Code Template (list kept from 8 Nov 2026; the owner's words quoted)

1. Images in a row 150 high, images beside text 120 high, on every page. Owner 7 Nov: "I want photos in a row to be be 150 and beside text to be 120", "every page".
2. The 20 Oct rule "no lines round quotations" deleted (the code that hides a divider next to a quotation; check rows D123 and E039). Owner 7 Nov: "delete that rule and ignore that old rule."
3. After a template change, every page built from it rebuilt and compared with the live page (check row C050, lesson 33, 4 Nov).
4. The space under a quotation to the next paragraph 29, the same as between two paragraphs (letters to letters; now 46 on The Prepared Environment at 1280, on all 7 such places). Owner 8 Nov 06:50: "Make both of those spaces 29".

Deleted 8 Nov 06:43 (owner: items suggested during The English Curriculum build): one script per margin; the six spacing rules for the template test page; the quotation spacing script; the template test page and its records.
5. The space between the lines of a quotation 24, letters to letters (now 28 on The Prepared Environment at 1280; regular text 18). Owner 8 Nov 06:54: "Make the quotations 24".

## 27 Dec 2026
- 09:33 "in both templates, set the number as 40 above and 40 below" (table of contents; "always 40"): Resources, Essay (tools/toc40.py).
- 09:44 "make it 30 everywhere" (under the line of a red or green heading): Resources, Education; essays by their spacing script (tools/under30.py).
- 10:02 "use 22 everywhere. and 30 between paragraphs", 10:14 "do that now": all three templates (tools/lines22.py).

## 27 Dec 2026, 10:52 (Essay) and 10:14 (all three)
- His words, 10:52: "Put the essay pages' spacing script into the Essay Code Template, with your current numbers, for every new essay page at every width." The script mm-one-spacing (from The Three-Hour Cycle) stands before mm-toc-gaps-js; it stands aside when a page brings its own. Tested at 1440, 768, 390: The Three-Hour Cycle and Essential Characteristics come out identical to their own scripts; The Montessori Materials differs only by its own exceptions (50 above blue 2-9, 20 under "Evolution"). A new essay page needs no script of its own.
- All three: the 22/30 rules of 10:02 completed (table cells 22, short lines 22, entries 40 apart also where an entry opens with a blue title - 3 Nov 19:32).

## 27 Dec 2026, 13:10: all live pages brought to the templates; one current menu
- "add the changes that have been made to the different templates to each of the live pages so they are all up to date. and the menus on each page should be current and open all live pages." 60 pages live (27 Dec 13:15). tools/update_live.py (41 older pages; now_numbers.js holds the numbers on pages whose own scripts are older), tools/menu_current.py (one menu, 63 links: the 60 live and the three Montessori Materials pages; also in the three templates), tools/froebel.py (his 25 Dec 11:01).
- Image sizes on older pages were not changed: they are not in the templates.
- 13:23 "After all 60 pages have been updated to match the templates, have agents check each": seven agents, brief in /home/claude/review5/BRIEF.md.

## 2 Jan 2027, 14:03-14:12 - the three templates as similar as possible (his words: "the goal is to have the templates as similar as possible")
His answers, one by one: text black in all ("yes"); "Table of contents" "keep the colouyrs but make them both 20"; justified at 641-830 in all ("yes"); line under green headings "always 1", its letters 16 above it; above a green heading "always 50"; images beside text 150 ("yes. but with the proviso that there are exceptions that I have named and they are to remain unchanged ... for now let's go with that number ofr all future pages/templates"); lists under a green heading in the Resources layout in all ("yes"); "I've also changed my mind about the number under the hero/and above the footer: make it 50, not 40".
Made by tools/unify_2jan.py; entries: tools/education/entries.css and entry() in the spacing scripts; measured by tools/numbers.txt. Kept different on purpose: the colour of "Table of contents", no table of contents and turning heroes in Education, 40 between plain lines of Resources and Photo Credits in Education.
The finished pages are NOT changed: he decides page by page when he reviews them.
