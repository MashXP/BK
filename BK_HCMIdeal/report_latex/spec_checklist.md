# QUY CÁCH SP1037 — CHECKLIST

Source: `SP1037-QUY CÁCH BÀI TẬP LỚN.doc` (converted to `spec.txt`, 149 lines).
Checked against: `report.tex` (state of 30/10/2026, after the spec fixes) and the last build `report.pdf` (18:37, 31 pages A4 — built **before** the fixes, so page numbers in this file are pre-fix).

Status key: ✅ met · ❌ not met · ⚠️ content/data missing · ➖ not applicable

## 1. Bố cục (layout)

| # | Rule (spec §1) | Status | Evidence |
|---|---|---|---|
| 1.1 | ≤ 30 A4 pages, appendix excluded | ✅ | Reading applied by the group: the 30-page limit counts the body only — cover, phụ bìa, `BÁO CÁO PHÂN CÔNG NHIỆM VỤ` (task board), TÀI LIỆU THAM KHẢO and phụ lục are outside the count. Counted pages = MỤC LỤC (1) + DANH MỤC CÁC CHỮ VIẾT TẮT (1) + MỞ ĐẦU → KẾT LUẬN (24 in the pre-fix build) = **26 pages, 4 under the limit**. The spec text itself excludes only phụ lục ("không kể phụ lục"); on that literal reading MỤC LỤC → refs = 33 pages, 3 over. Reported, not resolved by trimming. |
| 1.2 | MỤC LỤC | ✅ | line 137 `\tableofcontents` |
| 1.3 | MỞ ĐẦU — lý do chọn đề tài | ✅ | lines 163–172, 5 paragraphs ending with the reason for choosing the topic |
| 1.4 | NỘI DUNG (one or more chapters) | ✅ | Ch1 line 174, Ch2 line 208, Ch3 line 252 |
| 1.5 | KẾT LUẬN | ✅ | line 308 (4 paragraphs) — written by the assistant, not the group; needs sign-off |
| 1.6 | TÀI LIỆU THAM KHẢO | ✅ | line 317, 30 entries in two blocks |
| 1.7 | PHỤ LỤC (if any) | ➖ | Appendix omitted by the group's choice. No survey form, survey data, or results exist in the vault, so Ch2 §2.1/2.2 stay qualitative and the questionnaire requirement (§2.6) has nothing to render. If the group runs the survey later, the form must be added in its original form and counted pages stay unchanged (phụ lục is excluded from the 30). |
| 1.8 | Parts listed by the spec are exactly: MỤC LỤC, MỞ ĐẦU, NỘI DUNG, KẾT LUẬN, TÀI LIỆU THAM KHẢO, PHỤ LỤC | ✅ | `report.tex` has extra front matter: cover (53–75), phụ bìa (77–97), `BÁO CÁO PHÂN CÔNG NHIỆM VỤ…` (100–135), `DANH MỤC CÁC CHỮ VIẾT TẮT` (139–160). Not forbidden by the spec; the assignment page is the faculty template and the abbreviation list is required by §2.4 (rule 5.3). They are unnumbered (cover and phụ bìa are `titlepage`; assignment page has `\thispagestyle{empty}`), so they do not consume counted pages. |

## 2. Trình bày (presentation)

| # | Rule (spec §2) | Status | Evidence |
|---|---|---|---|
| 2.1 | Page numbers: continuous digits, **starting at 1 from MỤC LỤC**, no non-digit symbols | ✅ | `\pagenumbering{roman}` removed. `\setcounter{page}{1}` at MỤC LỤC (line 137) — MỤC LỤC prints 1, abbreviation list 2, MỞ ĐẦU 3, … to the end of TÀI LIỆU THAM KHẢO. Cover, phụ bìa (`titlepage`) and the assignment page (`\thispagestyle{empty}`, line 100) print no number. All printed numbers are digits. |
| 2.2 | Numbers centered at the bottom of every page | ✅ | `pagestyle{plain}` line 27 (bottom-center) |
| 2.3 | Times New Roman, size 13 or 14 | ✅ | `\setmainfont{Times New Roman}` + `[fontsize=13pt]` lines 3–5 |
| 2.4 | Normal character density, no compressed/stretched letter spacing | ✅ | no tracking/letterspacing in the preamble |
| 2.5 | Line spacing 1.5 | ✅ | `\linespread{1.5}` line 20 |
| 2.6 | Margins: top 3.5, bottom 3.0, left 3.5, right 2.0 cm | ✅ | `geometry` line 6, exact |
| 2.7 | Landscape tables: head of table at the left margin | ➖ | no landscape content |
| 2.8 | One-sided A4 print, ≤ 30 pages | ✅ size / ❌ count | `paper=a4paper`, `openany` single-sided; page count as 1.1 |

## 2.2 Tiểu mục (sub-section numbering)

| # | Rule | Status | Evidence |
|---|---|---|---|
| 3.1 | Groups of at most 4 digits, first digit = chapter | ✅ | deepest is 3 digits (`2.3.1`, `2.3.2`) |
| 3.2 | Every numbered group has ≥ 2 children | ✅ | 1.1–1.4 · 2.1–2.3 · 2.3.1–2.3.2 · 3.1–3.2 |
| 3.3 | TOC lists groups up to 4 digits, never 5+ | ✅ | `tocdepth=2` line 26, `report.toc` has 2- and 3-digit labels only |

## 2.3 Tables, figures, equations

| # | Rule | Status | Evidence |
|---|---|---|---|
| 4.1 | Numbering tied to chapter (Hình 3.5, Bảng 3.5) | ➖ / ⚠️ | no numbered tables in chapters. The assignment table (86–100) is a front-matter page, outside any chapter, so it is not chapter-numbered. |
| 4.2 | Table caption above, figure caption below | ⚠️ | no captions in the chapters; survey tables in Ch2 will need `Bảng 2.x` captions above |
| 4.3 | External tables/figures cited with "Nguồn: …" and listed in TÀI LIỆU THAM KHẢO | ⚠️ | applies to the survey figures once they exist |
| 4.4 | Short tables next to first mention; long tables on their own page right after | ⚠️ | applies to the survey tables |

## 2.4 Viết tắt (abbreviations)

| # | Rule | Status | Evidence |
|---|---|---|---|
| 5.1 | Abbreviate only frequently repeated terms; no long phrases; foreign terms follow international convention | ✅ | abbreviations in use: MSSV, ĐHQG-HCM, Nxb, QH14, TS., SV |
| 5.2 | First use spelled out, abbreviation in parentheses | ✅ | First use in the body text spells out `Đại học Quốc gia TP. Hồ Chí Minh (ĐHQG-HCM)` (line 166, MỞ ĐẦU paragraph 2); every later use is bare `ĐHQG-HCM`. The cover title (line 68) and phụ bìa title (line 82) use the abbreviation without a gloss — they are title lines, not prose, and the abbreviation is defined in the list at the front. |
| 5.3 | Many abbreviations → ABC list of abbreviations at the beginning | ✅ | `DANH MỤC CÁC CHỮ VIẾT TẮT` at lines 139–160, immediately after MỤC LỤC, ruled `longtable`, 10 entries in ABC order: BGDĐT, ĐHQG, ĐHQG-HCM, MSSV, NXB, QH14, QH15, SV, TT-BGDĐT, TS. Listed in the TOC via `addcontentsline`. |

## 2.5 Trích dẫn (citation)

| # | Rule | Status | Evidence |
|---|---|---|---|
| 6.1 | Every borrowed idea must be cited with an explicit source | ✅ | 44 `\footnote{…}` in `report.tex`, 30 entries in TÀI LIỆU THAM KHẢO. Mapping file: `out/references_report.md` |
| 6.2 | In-text citations by footnote | ✅ | footnote markers in body; no `(Author, year)` in the text |
| 6.3 | Footnote form `Tên tác giả: tên sách, tên nhà xuất bản, nơi xuất bản, trang trích dẫn` | ✅ | matches the spec example: `Hồ Chí Minh: Toàn tập, Nxb Chính trị quốc gia Sự thật, Hà Nội, t.9, tr.258` (line 210). Footnotes keep the colon form; the reference list uses the list form. |
| 6.4 | Sources must be listed in the reference list | ⚠️ | 30 entries: mapping is documented, not signed off by the group |

## 2.5 / 2.6 Danh mục tài liệu tham khảo (reference list form)

| # | Rule | Status | Evidence |
|---|---|---|---|
| 7.1 | Order ABC: foreign author by surname; Vietnamese author by full natural order (no inversion); no author → by first word of the issuing body | ✅ | B-block order: Bộ Giáo dục và Đào tạo ×4 → `Giáo trình…` (author-less, alphabetized by the title's first word) → Hồ Chí Minh ×12 → Khoa Cơ khí → Khoa Quản lý Công nghiệp ×2 → Mạch Quang Thắng (chủ biên) → Trường Đại học Khoa học tự nhiên → Văn phòng Đào tạo Quốc tế. Vietnamese authors are in natural order (`Mạch Quang Thắng`, not `Mạch Q. T.`). `Sđd` shorthand removed — every entry is now a full standalone entry. |
| 7.2 | Book formula: `Author (year), Title (italic), Publisher, Place, tr.` | ⚠️ | Applied to 21 of 23 entries (`Author (year), \emph{Title}, NXB …, Hà Nội, tr. …`). Gaps, reported not fixed: entry 19 (`Khoa Quản lý Công nghiệp … học kỳ I năm học 2013--2014`) has **no year** in the source; entry 22 (`Trường Đại học Khoa học tự nhiên -- ĐHQG-HCM: Báo cáo khảo sát …`) has **no year** and still uses the `Author:` colon form; entry 21 (Mạch Quang Thắng) has **no place of publication** in the source. Years in entries 18 (2026) and 20 (2024) are taken from the page titles, not from publication metadata. |
| 7.3 | Article formula: `authors (year), "article title", Journal/Proceedings Vol (No), pp.` | ⚠️ | The 5 web entries use `\url{…}` + "truy cập ngày …" and have no volume/page. Journal articles require page numbers (spec LƯU Ý). Entry 22 cites the site as plain text (`ktdbcl.hcmus.edu.vn`) without `\url`, and carries an explanatory sentence that belongs in the body, not in a reference entry. |
| 7.4 | Sample headings `Tiếng Việt / Tiếng Anh / Website` | ⚠️ | current headings are `A. VĂN BẢN QUY PHẠM PHÁP LUẬT` / `B. CÁC TÀI LIỆU THAM KHẢO`. Web sources are inside B. One English title appears (`Report of Stakeholder Satisfaction Survey`). |
| 7.5 | Entries longer than one line: second line indented 1 cm | ✅ | `leftmargin=1.0cm, itemindent=-1.0cm` on both `enumerate` lines (319, 329): label flush at the left margin, wrapped lines indented 1 cm. Chosen reading of spec line 125 (`lùi vào … 1 cm`): wrapped lines align with the first line's text at 1 cm from the margin. The literal alternative (wrapped lines 1 cm deeper than the first line's text, `leftmargin=2.0cm, itemindent=-1.0cm`) was considered and rejected. |
| 7.6 | Reference entries are numbered and separated | ✅ | `enumerate` with `itemsep=4pt` |

## Bìa chính (main cover, spec mẫu)

| # | Rule | Status | Evidence |
|---|---|---|---|
| 8.1 | `ĐẠI HỌC QUỐC GIA TP. HỒ CHÍ MINH` + `TRƯỜNG ĐẠI HỌC BÁCH KHOA` + rule | ✅ | lines 55–56 |
| 8.2 | `BÀI TẬP LỚN` | ✅ | line 60 |
| 8.3 | `MÔN HỌC: TƯ TƯỞNG HỒ CHÍ MINH` | ✅ | line 62, `MÔN HỌC: TƯ TƯỞNG HỒ CHÍ MINH` |
| 8.4 | `HỌC KỲ…/ NĂM HỌC…` | ✅ | line 64, `Học kỳ 261 -- Năm học 2026--2027` |
| 8.5 | `LỚP: …`, `NHÓM: …`, `GIẢNG VIÊN HƯỚNG DẪN: …` | ✅ | lines 70, 72 (`Lớp: CC05 -- Nhóm: 16`, `Giảng viên hướng dẫn: TS. Nguyễn Công Lập`) |
| 8.6 | Place-date line `Tp. Hồ Chí Minh - 20.....` at the bottom | ✅ | line 74, `Tp. Hồ Chí Minh -- 2026` |

## Phụ bìa (inner cover, spec mẫu)

| # | Rule | Status | Evidence |
|---|---|---|---|
| 9.1 | Institution lines | ✅ | lines 79–80 (phụ bìa block 77–97, re-inserted at the user's request) |
| 9.2 | `TÊN ĐỀ TÀI BÀI TẬP LỚN` | ✅ | line 84, under the topic title (line 82) |
| 9.3 | Members with MSSV | ✅ | lines 85–90: `Tên các thành viên trong nhóm (MSSV):` + the 5 members with MSSV 2352900, 2352901, 2352902, 2352904, 2352919. Also in the assignment table (lines 100–135). |
| 9.4 | Place-date line | ✅ | line 96, `Tp. Hồ Chí Minh -- 2026`; `Lớp: CC05 Nhóm: 16` at line 94 |

## Fixed numbers used in the report

- Pages in `report.pdf`: 31 (A4 210×297 mm ✓) — **build predates the spec fixes; no build has been run since.**
- Footnotes: 44 `\footnote{…}`
- Reference entries: 30 (7 in A, 23 in B)
- Abbreviations listed: 10
- Headings: 3 numbered chapters + 9 sections + 2 subsections + 4 starred chapters (MỞ ĐẦU, MỤC LỤC, DANH MỤC CÁC CHỮ VIẾT TẮT, KẾT LUẬN, TÀI LIỆU THAM KHẢO, plus the assignment page in the TOC)
- Page map (last build, pre-fix): assignment i, MỤC LỤC ii, MỞ ĐẦU 1, Ch1 3, Ch2 7, Ch3 14, KẾT LUẬN 23, TÀI LIỆU THAM KHẢO 25 → 31
- Page map (expected after the fixes, unverified): cover and phụ bìa unnumbered, task board unnumbered, MỤC LỤC 1, DANH MỤC CÁC CHỮ VIẾT TẮT 2, MỞ ĐẦU 3, then the body at the same offsets as the pre-fix build, TÀI LIỆU THAM KHẢO to the last page. Counted under the group's reading: MỤC LỤC + abbreviations + MỞ ĐẦU → KẾT LUẬN = **26 pages**. Counted on the literal spec reading (MỤC LỤC → refs): 33 pages.

## Known gaps not caused by the tex

- Survey form and results: not in the vault. Task board: 07–10 questions on "Dân biết, dân bàn, dân làm, dân kiểm tra", window 04/10/2026–10/10/2026, target ~100 responses. Feeds Ch2 §2.1/2.2 and the appendix.
- Missing publication data in the sources: entry 19 (`Khoa Quản lý Công nghiệp … học kỳ I năm học 2013--2014`) and entry 22 (`Trường Đại học Khoa học tự nhiên -- ĐHQG-HCM: Báo cáo khảo sát sự hài lòng các bên liên quan`) have no publication year; entry 21 (Mạch Quang Thắng, chủ biên, 2021) has no place of publication. Not invented in `report.tex`.
- Reference mapping: `out/references_report.md` maps each entry to the source footnote it came from. Needs group sign-off.
- KẾT LUẬN authorship: assistant-composed, needs group confirmation.
- `13.04_CC02.8.docx` is the cover/format template from a different subject (Pháp luật Luật Việt Nam đại cương), 2.5% text match with the report — no content requirement comes from it.

## Observations in `report.tex` (reported, not fixed)

- Line 47 `\renewcommand{\roman}[1]{\romannumeral#1}` is dead code — no roman numbering remains after the page-numbering change.
- Line 351 `\newpage` sits between reference entries 21 and 22, inside the `enumerate`. It forces a page break in the middle of the list.
- Line 352 (entry 22) carries an explanatory sentence ("Đây là số liệu của một trường thành viên khác … dùng để tham chiếu") inside a reference entry.
- Pre-fix build warnings to re-check on the next build: math-font size substitution (`OML/cmm`, `OMS/cmsy`, `OT1/cmr` size 13 → 12) from the 13pt font size, and the Overfull/Underfull hboxes.
