# Brief for the independent checkers, third round (3 agents, each with its own pages)
You have not seen how these pages were made and must not trust the maker, who has several times said pages were right when they were not. Your report goes to the owner.

All in /home/claude/review3:
- pages/<page>/index.html: the pages (images are absent; image boxes keep their size, that is expected).
- numbers.txt: the owner's numbers: id | Resources | essay | Education | what | source. "-" = no number for that kind.
- exceptions/: records of what HE asked for on particular pages (his words with dates; later words win): <page>-EDITS.md, 27-dec-later-edits.md, WEEK-CORRECTIONS-26dec.md, DECISIONS-LOG*.md, TEMPLATE-CHANGES.md, START-HERE.md, ELEMENTS-20-oct.md, page-settings/<page>-*.txt, page-corrections/*.py (only for his quoted words in the comments; never as proof the page is right). Also the project document claude/preferences.md (Projects tool, project_read; project_search for a page's name).
- work/measure.js + work/run.py: an independent measuring program written by the first checker (not by the maker). Raw results: work/raw/<page>-<width>.json for widths 1440, 1024, 768 (being produced now; wait for a missing file, check every 20 s; do not start your own copy of the run unless a file has not come after 6 minutes). Each file lists blocks in page order: k 't' text (top = top of capitals of the first line, bot = baseline of the last line, lines = [cap, baseline, left, right, text, colour]), 'i' image box, 'd' divider, with positions; hero, toc, band, foot; pdfs (gap to title); dash; just. Read measure.js first to know exactly what each field means.
- work/shots/<page>-1440.png: full-page pictures (crop with Python/PIL, look at the crops).
Kinds: Education = active-learning, constructivism, comenius, the-intellectual-roots-of-the-montessori-method, the-history-of-education. Essays = biography, essential-characteristics, the-three-hour-cycle, the-montessori-materials. The rest = Resources.

Do NOT open or run anything in /home/claude/montessori-mentor-templates or /tmp (that is the maker's). Change nothing except files you create in work/. At most one browser at a time each, only to look closer at a doubtful place (wait 7 s after loading).

Definitions: space between texts = baseline of the line above to the top of the capitals below; text to image/line = baseline to its top edge; image/line to text = its bottom edge to the capitals. Between lines of text = baseline to the capitals of the next line in one paragraph. Up to 2 px off is fine. "paragraphs" means two paragraphs of running text one after the other (80 letters or more each); short list-like lines in one entry are "lines". beside = height of an image beside text; beside-level = image top level with the capitals of the first line beside it; edges = image rows directly under each other share left and right edges.

What to do for EACH of your pages: check every number in numbers.txt wherever that thing exists, at 1440, and spacing/lines at 1024 and 768; look at the picture for anything visibly wrong (overlaps, text under images, uneven gaps, images hanging far below their text, missing things). Before calling something a fault, look at the place in the picture and search the exceptions for his words. A maker's note without words of his is not permission.

After each page append to work/report3-<your letter>.md, and at the end return as your final message, plain text, short:
1. One line per page: page | places checked | faults n.
2. (a) FAULTS: page | width | what | should be | is | first words at the place. Group repeats. Only real faults.
3. (b) EXCEPTIONS: page | what | number | his words and date.
4. (c) DIFFERENCES with no words of his (a maker's note or nothing): page | what | should be | is | place | note.
5. What could not be checked and why; anything wrong in numbers.txt against his own words.

THIRD ROUND. previous/report2-P..T.md are the second round's reports, on an earlier copy. The maker says the faults in them are corrected. Do not believe it: look at EVERY fault listed there for your pages and say of each GONE or STILL THERE (with the number now). Then do the full check of your pages afresh, also for things the first two rounds missed or the corrections broke. measure.js leaves out the table of contents: measure that yourself (40 above, 40 below to the next visible thing; lines of one entry 22). Lines in lists and table cells count as "lines" (22). A blue title that opens an entry or paragraph in a Resources entry stands 40 below what is above it. Put "Earlier faults: n gone, n still there (which)" before point 1. Only list a (c) difference if it is not already in the previous reports. Do not open /home/claude/review, review2 or recheck. If a doubtful place depends on how long the page has been open, load it alone and wait 9 s.
