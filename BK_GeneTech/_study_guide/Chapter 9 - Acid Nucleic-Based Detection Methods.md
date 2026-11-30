# Chapter 9: Acid Nucleic-Based Detection Methods

## Course Outline & Syllabus Context
- **Course**: Gene Technology (Công nghệ gen)
- **Chapter**: Chapter 9 — Acid nucleic-based detection methods
- **Source**: `_pdf/Chapter 9 - Acid Nucleic-Based Detection Methods.pdf` (15 slides, OISP)
- **Related Course Modules**:
  - [[Chapter 2 - PCR and Electrophoresis]] (PCR, developed 1983, is one of the two detection methods in this chapter)
  - [[Chapter 4 - Blotting Methods]] (nucleic acid hybridization and probe detection)
  - [[Chapter 1 - Nucleic Acids Extraction and Purification]] (the template the detection methods work on)
  - [[Chapter 5 - DNA Sequencing]] (reading the characteristic sequence the chapter's principle relies on)

---

## Chapter 9 Table of Contents
1. **I. Introduction**
   - **The chronology** — 1883 agar gels (Fannie & Hesse), 1883 Petri dish (Petri), 1884 Gram stain (Gram), 1891 antibodies (Ehrlich), 1953 DNA structure (Watson & Crick), 1971 ELISA (Perlmann & Engvall), 1983 PCR (Mullis)
   - **Traditional method 1 — agar plate method** (since 1883, selective media, pros and cons)
   - **Traditional method 2 — Gram staining** (cell-wall architecture of Gram-positive vs Gram-negative, the 5 staining steps, purple vs pink)
2. **II. Nucleic Acid-Based Detection Methods**
   - **The main principle** — detect the target by its DNA or RNA; *"we detect its genetic signature"*; every organism has a characteristic nucleic acid sequence
   - **The three major groups** — hybridization-based, amplification-based, sequencing-based
   - **Major advantages** — the six advantages
   - **Main limitations** — the three limitations
3. **III. Phage-Based Methods**
   - **The phage lytic cycle** — attachment, entry + host DNA degradation, synthesis, assembly, release
   - **Phage assembly** — head, tails, tail fibers
   - **Method 1 — phage-based fluorescence** (_GFP_ inserted, lytic enzyme deleted; infection → DNA injection → proliferation → lysis vs without lysis)
   - **Reading the fluorescence** — fluorescence microscope; rapid, high cost
   - **Method 2 — phage-based bioluminescence** — quorum sensing; low vs high cell density
   - **The recombinant phage carrying _luxI_** — *E. coli* O157:H7 (AIHL synthase, SAM + ACP → OHHL) and the OHHLlux bioreporter (_luxR_ → P_L → _luxCDABE_ → Light)
   - **Method 3 — phage-based colorimetric** — beta-galactosidase, cytochrome c peroxidase; colour change in the tube
4. **Master Comparative Matrix** — all detection families in the chapter
5. **High-Yield Exam Review & Active Recall Questions**

---

## Section I: Introduction

### The chronology — the tools that made detection possible

The chapter opens with a chronology of the tools that made detection possible. Every entry is a date, a researcher, and a technique:

| Year | Researchers | Contribution |
| --- | --- | --- |
| **1883** | **Angelina Fannie and Walter Hesse** | Development of **agar gels** as a medium for culturing microorganisms |
| **1883** | **Julius Petri** | Invention of the **Petri dish** for culturing microorganisms |
| **1884** | **Hans Christian Gram** | Developed a method for distinguishing between **two major classes of bacteria** |
| **1891** | **Paul Ehrlich** | Proposed that **antibodies are responsible for immunity** |
| **1953** | **James Watson and Francis Crick** | Described the **structure of DNA** |
| **1971** | **Peter Perlmann and Eva Engvall** | Development of **ELISA** |
| **1983** | **Kary Mullis** | Development of **PCR** |

**The chronology logic:** the timeline runs from the physical tools of culture (agar 1883, Petri dish 1883), to the first classification method (Gram stain 1884), to the immune basis of antibody detection (Ehrlich 1891), to the molecular structure that makes nucleic-acid detection conceivable (DNA 1953), and finally to the two assay families: **ELISA (1971)** and **PCR (1983)**. The chapter is built on this last pair: the antibody line and the nucleic-acid line.

---

### The traditional methods

The lecture names two traditional methods before the nucleic-acid methods.

### Traditional method 1 — the agar plate method

- **Since 1883** (the Fannie–Hesse agar contribution in the chronology).
- **Selective media.**
- The lecture's own note on the method: **Pros and Cons…** (the slide poses the trade-off as the heading for the discussion).

The photograph on the slide is a plate with isolated colonies — the readout of the method is colony growth on a selective medium.

### Gram staining

- **Hans Christian Gram (1853–1938)**, the 1884 entry in the chronology.

**The two classes of bacteria and their cell-wall architecture (the labelled diagram):**

| Feature | Gram-positive bacteria | Gram-negative bacteria |
| --- | --- | --- |
| **Peptidoglycan cell wall** | Present as the dominant thick layer | Present as a thin layer |
| **Outer membrane** | No | **Present** |
| **Inner membrane** | Plasma membrane | **Inner membrane** |
| **Membrane protein / phospholipid** | Plasma membrane + cytoplasm | **Membrane protein** and **phospholipid** layers |

**The staining sequence (the slide's flow, in the lecture's Vietnamese labels):**

1. **Cố định tiêu bản** — fix the smear.
2. **Nhuyễn tím kết tinh** — stain with **crystal violet**.
3. **Thêm lugol** — add **lugol** (iodine mordant).
4. **Tẩy màu** — **decolorize**.
5. **Nhuyễn (safranin hoặc fuchsin)** — counterstain with **safranin or fuchsin**.

**The readout:** **Gram dương** (Gram-positive) cells stay **purple**; **Gram âm** (Gram-negative) cells take the counterstain and appear **pink/red**. The micrograph shows exactly that mixture: purple cocci in chains against red rods.

**The structural basis of the result:** the thick peptidoglycan wall of Gram-positive bacteria retains the crystal-violet–lugol complex through decolorization; the thin wall plus the outer membrane of Gram-negative bacteria does not, so they are counterstained.

---

## Section II: Nucleic Acid-Based Detection Methods

### The main principle

- **These methods detect a microorganism, a gene, a mutation, or another biological target by identifying its DNA or RNA.**
- **The lecture's own summary:** *"Instead of detecting the whole microorganism, we detect its genetic signature."*
- **Main principle:** **every organism or target has a characteristic nucleic acid sequence.**

**The shift the chapter makes:** the traditional methods read the organism itself (colony morphology on a selective plate, cell-wall chemistry under the stain). The nucleic-acid methods read a **sequence**. One sequence is enough to identify the target, which is why the same principle covers a microorganism, a gene, and a mutation — the target class does not matter, only its characteristic sequence.

---
### The three major groups of nucleic acid-based detection methods

| Group | Examples | Main principle |
| --- | --- | --- |
| **Hybridization-based** | **Southern blot, Northern blot, FISH, DNA probe assay** | **A complementary probe binds the target sequence** |
| **Amplification-based** | **PCR, RT-PCR, qPCR, multiplex PCR, LAMP** | **Amplify target DNA/RNA** |
| **Sequencing-based** | **Sanger sequencing, NGS** | **Determine the exact nucleotide sequence** |

**The three-principle structure:** the groups answer the same question with three different operations.
- **Hybridization** reads the sequence by **binding** — a probe that is complementary to the target sticks to it, and the binding is the signal. Southern blot, Northern blot, FISH and the DNA probe assay are the lecture's examples (Southern and Northern blots are covered in [[Chapter 4 - Blotting Methods]]).
- **Amplification** reads the sequence by **copying** — the target is multiplied until it is detectable. PCR, RT-PCR, qPCR, multiplex PCR and LAMP are the examples (PCR is covered in [[Chapter 2 - PCR and Electrophoresis]]).
- **Sequencing** reads the sequence **directly** — the exact nucleotide order is determined. Sanger sequencing and NGS are the examples (Sanger sequencing is covered in [[Chapter 5 - DNA Sequencing]]).

The three groups go from indirect (probe binding) to sensitive (amplify) to definitive (read the bases).

---

### Major advantages

Six advantages, exactly as listed:

1. **High sensitivity**
2. **High specificity**
3. **Rapid detection**
4. **Can detect organisms that are difficult to culture**
5. **Can identify mutations**
6. **Can distinguish closely related organisms**

**The advantage logic:** sensitivity and specificity are the two assay qualities; speed is the operational gain; the last three are what the traditional methods cannot do — no culture needed (so unculturable organisms are detectable), a mutation is detectable because the target is a sequence, and closely related organisms are separable because their sequences differ where their morphology does not.

---

### Main limitations

Three limitations, exactly as listed:

1. **Inhibitors can interfere with PCR.**
2. **RNA is unstable.**
3. **Cannot distinguish living cells vs. dead cells.**

**The limitation logic:** the first is a chemistry problem — a co-purified inhibitor blocks the amplification reaction. The second is a material problem — an RNA target degrades, so an RNA-based assay is fragile. The third is an interpretive problem: a nucleic-acid signal proves the target's sequence was present, not that the cell was alive, so DNA detection cannot separate a live infection from the DNA of a dead organism.

The three limitations map onto the three groups: inhibitors hit **amplification**, RNA instability hits any **RNA** target (RT-PCR, Northern blot), and the living-vs-dead ambiguity hits every nucleic-acid method.

---

## Section III: Phage-Based Methods

### The phage lytic cycle (the 5-step diagram)

1. **Attachment** — the phage binds the bacterial cell.
2. **Entry of phage DNA and degradation of host DNA** — the phage genome enters and the host's own DNA is broken down.
3. **Synthesis of viral genomes and proteins** — the cell makes viral genomes and proteins.
4. **Assembly** — the parts are put together.
5. **Release** — the new phages leave the cell.

**The cycle logic:** attachment is entry; host DNA is destroyed so the cell's machinery is retargeted; the viral genomes and proteins are synthesized in the now-virus-controlled cell; assembly packages them; release sends the progeny out. Host DNA degradation is the step that explains why a lytic phage takes over the cell.

### Phage assembly — the three parts

**Phage assembly** is shown as three components coming together:

| Component | Role in the particle |
| --- | --- |
| **Head** | The capsid that holds the genome |
| **Tails** | The tail structure |
| **Tail fibers** | The fibres that recognize and bind the host |

**The assembly logic:** head, tails and tail fibers are produced separately and combine into the mature phage. Tail fibers are the attachment apparatus, which is step 1 of the cycle.

---

### Method 1 — Phage-based fluorescence

**The concept (the slide's two construction steps):**
- **+** _GFP_ gene inserted into the phage genome…
- **+** lytic enzyme gene deleted…

**The flow shown on the slide:** **Infection** (a **GFP fluorescent phage** lands on the **host cell**) → **DNA injection** (the phage DNA enters, drawn in red) → **Proliferation** (phages multiply inside the cell) → two outcomes:
- **Lysis** — the cell breaks apart: the **outer membrane protein** units (the grey circles) and the **lytic enzyme** (the orange ovals) are released, and free phages leave.
- **Without lysis** — the cell stays intact and its interior turns **green**: it is full of GFP-producing phages.

**Legend on the slide:** **Outer membrane protein** = the grey circles on the cell surface; **lytic enzyme** = the orange oval.
Source cited on the slide: `http://www.biochemeng.bio.titech.ac.jp/research/phage/phage.html`

**The construction logic:** insert _GFP_ so that proliferating phage lights up the cell, and delete the lytic enzyme gene so that the cell is not destroyed. The readout is fluorescence, and the two branches of the diagram are the two lysis outcomes the lecture contrasts.

### Reading the fluorescence

- **By fluorescence microscope.**
- **Pros: rapid.**
- **Cons: high cost.**

The slide's paired micrographs show the readout: in the **Light field** the rod-shaped bacteria are visible but dark; in the **Fluorescent field** the same bacteria **glow green**. Fluorescence microscopy is the instrument that turns the GFP signal into a visible answer, and the trade-off stated on the slide is speed for cost.

### Method 2 — Phage-based bioluminescence: quorum sensing

**Quorum sensing (the slide's two-panel comparison):**

| Cell density | Signal molecule concentration | Behaviour |
| --- | --- | --- |
| **Low Cell Density** | Few signal molecules in the medium | **Individual Behaviors** |
| **High Cell Density** | Signal molecules accumulate around many cells | **Group Behaviors** |

- **Low cell density → individual behaviors**: a single cell with a few signal molecules around it.
- **High cell density → group behaviors**: many cells, each surrounded by the accumulated signal molecules (the red triangles in the diagram), and the population behaves as a group.

**The principle the method uses:** the signal molecules accumulate only when enough cells are present. The quorum is the density threshold at which the signal reaches the level that triggers the group behaviour — so a light signal reports the population, not one cell.

### The recombinant phage carrying the _luxI_ gene

The bioluminescence method is built from **two cells and one recombinant phage**:

**Left side — the target, *E. coli* O157:H7, infected by the phage carrying _luxI_:**
- **_luxI_** = **AIHL Synthase** (the AHL synthase).
- **SAM + ACP → OHHL** — the enzyme uses **SAM** (S-adenosylmethionine) and **ACP** (acyl carrier protein) to make the **OHHL** signal molecule.
- **OHHL** diffuses out of the cell into the medium.

**Right side — the OHHLlux Bioluminescent Bioreporter cell:**
- **_luxR_** — the receptor that receives the OHHL signal.
- **P_L** — the promoter switched on by the signal.
- **_luxCDABE_** — the light-producing operon.
- The output is **Light**.

**The stated input:** **Recombinant phage (carrying _luxI_) + bioreporter cell.**

**The logic of the two-cell system:** the phage delivers _luxI_ to the target bacterium, so the target manufactures the OHHL signal. The bioreporter carries _luxR_ → P_L → _luxCDABE_: when the signal reaches it, the promoter fires and the operon produces light. Light therefore reports that the target bacterium is present and that the signal has accumulated — the quorum read as luminescence.

### Method 3 — Phage-based colorimetric method

**Use gene coding for:**
- **+ beta-galactosidase**
- **+ cytochrome c peroxidase**

The slide's photographs show the readout as a **colour change in the tube**: the left tube is **red/pink**, the phage infects the bacterium (the drawing in the middle), and the right tube becomes **orange/brown**.

**The logic:** the reporter genes make an enzyme, and the enzyme changes the colour of the substrate in the tube. Beta-galactosidase and cytochrome c peroxidase are the two enzyme markers the lecture names, so the answer is visible as a colour, not as light.

---

## Master Comparative Matrix — Detection Methods In This Chapter

| Method family | What is detected | The signal read | Key feature | Cost / requirement |
| --- | --- | --- | --- | --- |
| **Agar plate (since 1883)** | The organism by its growth | **Colonies on selective media** | Culture-based, cheap, standard | Requires the organism to grow |
| **Gram staining (1884)** | The cell-wall class | **Purple (Gram dương) vs pink (Gram âm)** | Distinguishes two major classes of bacteria | Microscopy, reagents |
| **Hybridization-based** (Southern blot, Northern blot, FISH, DNA probe assay) | The target sequence | **Complementary probe binds target** | No amplification needed | Known target sequence for the probe |
| **Amplification-based** (PCR, RT-PCR, qPCR, multiplex PCR, LAMP) | The target sequence | **Amplified product** | High sensitivity, can detect unculturable targets | **Inhibitors can interfere with PCR** |
| **Sequencing-based** (Sanger sequencing, NGS) | The exact nucleotide order | **The sequence itself** | Definitive identification, identifies mutations | Equipment and cost |
| **Phage-based fluorescence** (_GFP_ inserted, lytic enzyme deleted) | Phage proliferation in the host | **Green fluorescence by fluorescence microscope** | **Rapid**; cell not lysed | **High cost** |
| **Phage-based bioluminescence** (quorum sensing, _luxI_) | Population density + the target bacterium | **Light** (OHHL → _luxR_ → P_L → _luxCDABE_) | Reports the **quorum**, signal accumulates at high cell density | Phage + bioreporter cell |
| **Phage-based colorimetric** | Enzyme expression | **Colour change** (red/pink → orange/brown) | Visual readout | **beta-galactosidase**, **cytochrome c peroxidase** |

**The structure of the chapter:** the traditional methods read the organism (growth, cell wall). The nucleic-acid methods read a sequence by three operations: binding a probe, amplifying a copy, or reading the bases. The phage methods put a reporter gene inside a phage and read the reporter: fluorescence, light, or colour.

---

## High-Yield Exam Review

1. **The chronology table:** 1883 Angelina Fannie and Walter Hesse — agar gels; 1883 Julius Petri — Petri dish; 1884 Hans Christian Gram — method for distinguishing two major classes of bacteria; 1891 Paul Ehrlich — antibodies are responsible for immunity; 1953 James Watson and Francis Crick — structure of DNA; 1971 Peter Perlmann and Eva Engvall — ELISA; 1983 Kary Mullis — PCR.
2. **Traditional method 1: agar plate method** — since 1883, selective media, pros and cons.
3. **Traditional method 2: Gram staining** — Hans Christian Gram (1853–1938).
4. **Gram-positive cell wall:** peptidoglycan cell wall + plasma membrane + cytoplasm.
5. **Gram-negative cell wall:** **outer membrane**, peptidoglycan, **inner membrane**, membrane protein, phospholipid.
6. **The Gram staining steps:** fix the smear → crystal violet → lugol → decolorize → safranin or fuchsin.
7. **The Gram readout:** Gram-positive = purple, Gram-negative = pink/red.
8. **The nucleic-acid detection definition:** detect a microorganism, gene, mutation, or other biological target by identifying its **DNA or RNA**.
9. **The lecture's summary line:** *"Instead of detecting the whole microorganism, we detect its genetic signature."*
10. **The main principle:** every organism or target has a characteristic nucleic acid sequence.
11. **Group 1 — hybridization-based:** Southern blot, Northern blot, FISH, DNA probe assay; principle = a complementary probe binds the target sequence.
12. **Group 2 — amplification-based:** PCR, RT-PCR, qPCR, multiplex PCR, LAMP; principle = amplify target DNA/RNA.
13. **Group 3 — sequencing-based:** Sanger sequencing, NGS; principle = determine the exact nucleotide sequence.
14. **The six advantages:** high sensitivity, high specificity, rapid detection, can detect organisms that are difficult to culture, can identify mutations, can distinguish closely related organisms.
15. **The three limitations:** inhibitors can interfere with PCR, RNA is unstable, cannot distinguish living cells vs. dead cells.
16. **The phage lytic cycle (5 steps):** Attachment → Entry of phage DNA and degradation of host DNA → Synthesis of viral genomes and proteins → Assembly → Release.
17. **Phage assembly's three parts:** **Head**, **Tails**, **Tail fibers**.
18. **The fluorescence method's two construction steps:** _GFP_ gene inserted into the phage genome, lytic enzyme gene deleted.
19. **The fluorescence flow:** Infection → DNA injection → Proliferation → **lysis** vs **without lysis**.
20. **Legend on the fluorescence slide:** outer membrane protein (grey circles), lytic enzyme (orange oval).
21. **How the fluorescence is read:** by fluorescence microscope; **pros: rapid**; **cons: high cost**.
22. **The bioluminescence method's principle:** **quorum sensing** — low cell density = individual behaviors; high cell density = group behaviors.
23. **The recombinant phage carries the _luxI_ gene**, and the input is **recombinant phage (carrying _luxI_) + bioreporter cell**.
24. **In the target *E. coli* O157:H7:** _luxI_ = **AIHL Synthase**; **SAM + ACP → OHHL**; OHHL diffuses out.
25. **In the OHHLlux Bioluminescent Bioreporter:** **_luxR_** → **P_L** → **_luxCDABE_** → **Light**.
26. **The colorimetric method uses genes coding for:** **beta-galactosidase** and **cytochrome c peroxidase**; the readout is a colour change (red/pink → orange/brown).

### Active Recall Questions

1. List the chronology table: year, researchers, contribution.
2. Who developed agar gels, in what year?
3. Who invented the Petri dish, in what year?
4. What did Hans Christian Gram develop, in what year?
5. What did Paul Ehrlich propose in 1891?
6. Who described the structure of DNA, in what year?
7. Who developed ELISA, in what year?
8. Who developed PCR, in what year?
9. What are the two traditional methods in this chapter?
10. Since when has the agar plate method been used, and what media does it use?
11. Draw the Gram-positive and Gram-negative cell-wall layers.
12. List the Gram staining steps in order, and the two counterstain options.
13. Which colour is Gram-positive and which is Gram-negative?
14. Why does the Gram-positive cell keep the crystal violet?
15. What do nucleic-acid-based methods detect, and by what?
16. Quote the lecture's one-line summary of the nucleic-acid approach.
17. State the main principle of nucleic-acid detection.
18. Name the three groups of nucleic-acid-based methods and their principles.
19. Give all the examples in the hybridization group.
20. Give all the examples in the amplification group.
21. Give all the examples in the sequencing group.
22. Which blots belong to the hybridization group, and which chapter covers them?
23. List the six advantages of nucleic-acid-based detection.
24. List the three limitations.
25. Which limitation hits amplification, which hits RNA targets, which hits interpretation?
26. Name the 5 steps of the phage lytic cycle.
27. Which step removes the host's DNA, and why does that matter?
28. Name the three parts of the phage assembly.
29. Which part recognizes the host?
30. What are the two genetic modifications in the fluorescence method?
31. Order the fluorescence method's flow: infection, DNA injection, proliferation, lysis / without lysis.
32. How is the fluorescence signal read, and what is the pros/cons pair?
33. What principle does the bioluminescence method use?
34. What is the difference between low and high cell density in quorum sensing?
35. Which gene does the recombinant phage carry, and what does it code for?
36. What is the input of the bioluminescence assay?
37. Which substrates does the AIHL synthase use, and what does it produce?
38. What is the genetic arrangement in the bioreporter cell?
39. What is the bioreporter's output?
40. What genes does the colorimetric method use, and what is its readout?
41. Compare the three phage methods: signal, speed, cost.

---

## Related Materials
- [[Chapter 2 - PCR and Electrophoresis]] — the amplification group's main method, developed 1983
- [[Chapter 4 - Blotting Methods]] — Southern and Northern blotting, the hybridization group
- [[Chapter 5 - DNA Sequencing]] — Sanger sequencing, the sequencing group
- [[Chapter 1 - Nucleic Acids Extraction and Purification]] — preparing the DNA/RNA the methods detect
- [[Chapter 3 - Vectors and Cloning]] — inserting _GFP_, _luxI_ and the reporter genes into the phage genome
- [[Chapter 6 - Gene Transfer in Microorganisms]] — phage infection and transduction in bacteria
- [[Chapter 8 - Recombinant Proteins]] — reporter proteins (GFP, beta-galactosidase, peroxidase) as expressed products
- [[Chapter 7 - Gene Transfer in Plants and Animals]] — gene transfer in general
- Source: `_pdf/Chapter 9 - Acid Nucleic-Based Detection Methods.pdf` (15 slides, OISP, title slide "Chapter 9 — Acid nucleic-based detection methods")
