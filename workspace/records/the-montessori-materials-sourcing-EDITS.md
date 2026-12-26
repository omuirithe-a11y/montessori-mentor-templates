# The Montessori Materials Sourcing (2.5.3) - preparation, 26 Dec 2026
- 15:19 his words: "I can't check it now. Start on the next page in this chat and I'll comment on both later" (2.5.2's preview waits for his comments).
- Word 1gIN5PKeUWw4Ksw7LdU_HHc3UdSAMVc5P (5b32f651), PDF 10L05zDKiFXM4qCF963__f5su4qehuTYp (d2880f78), 11 pages, into /home/claude/ms/src as 2.5.3.docx/.pdf. Hero: The Montessori Materials' (Drive 1hPTyeojMuDCxkCLbJxtZv_e_9syGIOa0). Menu: 2.5.2's reference with this page linked too.
- (before the build) Waiting for his answer (asked 26 Dec, after 15:19): "Can you confirm that none of the images on The Montessori Materials Sourcing need to be blurred?" The only child is the girl beside Maria Montessori in the Montessori Materials website banner (image7.jpg). The builder refuses until his words are in pages/the-montessori-materials-sourcing-noblur.json.
- Structure: contents list in Word (five sections, TOC box); green headings Digital Resources, Inventories, Prices, Catalogues, Manufacturers / Suppliers; logos beside text at Word's own sizes (a banner 120 high would be 900 wide); price table of 13 suppliers; the 15 price cards (image18-32; 33-47 are repeats); two suppliers' lists.

## Links (144 tested; the list as in Word: records/the-montessori-materials-sourcing-links-in-word.txt)
New address, same thing:
- montessorird.com/recommended-reading/ -> https://www.montessorird.com/mrd-resources/reading/ (its five PDFs are there)
- montessoriforeveryone.com, four downloads pages and home: http://www. -> https://montessoriforeveryone.com/...
- West Shore Preschool Furniture PDF (gone, lands on) -> https://westshorefurniture.com/product-catalogues/ (a page, not a PDF)
- bruinsmontessori.com/home.php -> https://bruinsmontessori.com/ ; its globe -> https://bruinsmontessori.com/product-category/geography/
- etcmontessorionline.com/index.htm -> https://etcmontessorionline.com/ ; great-extensions.com/index.html -> https://great-extensions.com/
- lordequip.com/xcart/home.php and its globe -> https://lordequip.com/ ; montessorieducativos.com/MainE.asp -> https://www.montessorieducativos.com/
- montessori-n-such.com/default.aspx -> https://www.montessori-n-such.com/ ; montessoriservices.com/store/ (twice) -> https://www.montessoriservices.com/
- a2zmontessori.com.au (does not answer) -> https://montessori.org.au/a2z (Montessori Australia's page on it)
- cabdevmontessori.com (closed) -> https://www.wintergreen.ca/montessori-mindset-learning-tools (his own list: Wintergreen was Cabdev)
- Montessori Answers list, "Montessori Research and Development" pointed at mecssoftware.com -> https://www.montessorird.com/
- Adena's globe (404) -> https://www.adenamontessori.com/pages/productList?categoryId=6
- themontessoriroom.com: visitor code (srsltid) taken off; its catalogue keeps #page=9 as in Word.
No working address (closed, for sale, or now another business): name stays, link comes off:
- A2Z New Zealand, Absorbent Montessori, Clocca Concepts, Early School Materials, Hello Wood (twice; hellowood.com is an architecture studio), Juliana Group (twice), Leader Joy (its Alibaba shop leaderjoychina.m.en.alibaba.com not tested), Materials Co. of Boston (twice; domain for sale), Montessori Concepts (twice), Montessori Images, Montessori Stores (domain for sale), Priority Montessori (domain expired), Young Minds at Play, Factory Direct Montessori (twice; now a German shop), Heart in Hand, In Print for Children, Montessori Software.
Refuse this checker, page itself not seen, kept: Affordable Montessori (human check, not touched), Kid Advance (blocked), Kaybee and Albanesi (403), Bambini (seen once by title and menu), Nienhuis 2023 PDF at montessorifinland.fi (downloads in a browser).

## Typos to correct
purchases materials -> purchase materials; PDF's -> PDFs; "Elementary materials list." without its full stop; Absorbent Mind Montessori -> Absorbent Minds; "Land and Water Globs" -> Globes; Matri -> Maitri; Aden -> Adena; Bambomi -> Bambini; "($150) ," -> "($150),"; dashes spaced round "mops ... towels" and "even if ... cutting"; AMI USA quotation's mixed marks. "Dress Frames" -> Dressing Frames.

## Built, 26 Dec 2026 (b12)
- 15:39 his answer on faces: "Yes" (none blurred). Settings pages/the-montessori-materials-sourcing.py, folder /home/claude/ms.
- Logos beside text at Word's own sizes, scaled; the price cards, the 1913 brochure and the Metodo Montessori sheet 120 high. Backgrounds on white painted the page colour. The 15 price cards made one image from the originals, at Word's places, not squashed (Word's group is drawn 104x60 pt from a nearly square one).
- Montessori Essentials 76 high instead of 91: at 91 it ran into E&O's logo, which Word has on the next page.
- West Shore "Preschool Furniture Collection": the PDF is gone; the name links to the maker's page of catalogues and has no PDF badge.
- The Montessori Room: visitor code taken off its printables link.
- Contents: the site's box from the green headings; Word's descriptions beside them ("websites to download printables ...", "Lists ... created by AMS, MEPI, etc.") not in it.
- Lessons: a row of images straight above a green heading is drawn over on phones (the row's dots stand between them): data-gap "none" on the heading. The builder reads an image from the Word file when its name exists there, so a remade image needs a new name. wbr breaks inside nowrap: use inline-block.
- Independent review 26 Dec, build b12; fixed in b14: "cheap" keeps Word's anchor (#/?CPI=1); the long address breaks after a slash; "Lists -" kept together; the four starter-pack numbers two by two at 720 and narrower; space above the price table; "specialising" (unquoted text) in British spelling.
- Left: badges after their own title on phones, spaces under the green headings, table text colour, swipe row (all the template's own); the Pink Tower price card is blurred because Word holds it at 47 x 67 px.
- Address changes not listed above: montessoriforeveryone Math-Materials -> Math-Geometry-Materials; esiiglobal.com -> educationalsoundsandimages.com; montessoriequipment.com/Default.asp... -> its home page (opens ifitmontessori.ca). Title without its dash; "Solutions:'" -> "Solutions':".
- Preview b14 made 26 Dec: https://claude.ai/artifact/Tnn7cjQjv43vmntxmsB4oK (version 1798277930-2d0a, private). Waiting for his comments on 2.5.2 and 2.5.3.

## 26 Dec 18:18-18:20, his words: "Seventeen suppliers have no working address, / That simple cannot be accurate"; "This is becoming a bad habit. Find so e way to open them" (the four sites). Build b15
- New links: Leader Joy https://www.leaderjoy.com/ ; Montessori Images https://montessori-images.com/ ; A2Z Montessori, both countries, https://montessori.com.au/ (its shop; the New Zealand site is gone, and its About page says it supplies both countries). Replaces montessori.org.au/a2z.
- Affordable Montessori: globe and terms at their present addresses (without /index.php).
- The four refusing sites confirmed through their own pages in the web search: Affordable (globe $39.00, out of stock; terms and shipping), Kid Advance, Kaybee, Albanesi. The human check on affordmontessori.com was tried after his yes on the card: it asked again twice, so left.
- Still without a link, 14, each opened again in a second browser and searched for by name: Absorbent Montessori, Clocca Concepts, Early School Materials, Factory Direct Montessori, Heart in Hand, Hello Wood, In Print for Children, Juliana Group, The Materials Co. of Boston, Montessori Concepts, Montessori Software, Montessori Stores, Priority Montessori, Young Minds at Play.

## 26 Dec 18:59, his words: "Search again. It is difficult to believe that all of those don't have live oinks". Build b16
- Two more linked: Clocca Concepts https://cloccaconcepts.blogspot.com/ (its own blog, last post 2010); Montessori Stores https://www.indiamart.com/montessori-store/ (the seller's page on IndiaMART, its text names Montessori Stores Inc. (USA)).
- Twelve still without a link. Domain records asked for each (dns.google): no longer exist for shop.hellowood.com, youngmindsatplay.com, in-printforchildren.com, absorbentmontessorimaterial.com, (cloccaconcepts.com); mecssoftware.com's do not answer. thematerialscompany.com is for sale at GoDaddy (the search still lists its old pages); earlyschoolmaterials.com shows only an error; montessoriconcepts.com DNS error at Cloudflare; julianagroup.com an empty server page; Heart in Hand's second address jenniferbeaven.com/HiH.htm times out; prioritymontessori.com expired; montessori-materials.com a German shop.
- Saved copies: the Internet Archive's index lists one for each of the twelve; web.archive.org cannot be opened from here, so none was seen.
- Live pages by others: Materials Co. in the American Montessori Society marketplace https://amshq.org/marketplace/page/7/ (its website link goes to the domain for sale).
- 26 Dec 19:20, his words: "No. Don't remove them." (the twelve names and the two price-table rows): they stay, as plain text. Don't ask again.
- Why so many: the first list's source, Montessori Album's Supplies page, was last edited 25 July 2020 and still has the same old addresses. Domain registry, 26 Dec: absorbentmontessorimaterial.com and youngmindsatplay.com not registered; mecssoftware.com registered anew 16 June 2024, in-printforchildren.com 1 Nov 2025 (lapsed again); prioritymontessori.com expired, may be renewed; julianagroup.com, jenniferbeaven.com and montessoriconcepts.com are still kept registered. Test Priority, Juliana, Heart in Hand and Montessori Concepts again before the zip is sent.

## 26 Dec 19:32-19:37, his edits (builds b17-b23)
- 19:32 "delete all of the highlighted links": 17 entries of the twelve dead suppliers removed, two price rows included (replaces 19:20 "Don't remove them").
- 19:37 logos "all 80 high, with the top of the graphic in line with the top of the name of the company (in red)"; "the space under the green lines are inconsistent: fix this": all the same.
- b23: windows 641 to 760 wide, the two logos of The Helpful Garden = Foresight Montessori start under the name (they covered it). Preview updated 26 Dec. He has not said "prepare for hostinger".
