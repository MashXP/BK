# Chapter 8: Recombinant Proteins

## Course Outline & Syllabus Context
- **Course**: Gene Technology (Công nghệ gen)
- **Chapter**: Chapter 8 — Recombinant proteins
- **Source**: `_pdf/Chapter 8 - Recombinant Proteins.pdf` (31 slides, OISP)
- **Related Course Modules**:
  - [[Chapter 3 - Vectors and Cloning]] (expression vector architecture, promoters, tags)
  - [[Chapter 6 - Gene Transfer in Microorganisms]] (transformation and host setup in *E. coli*)
  - [[Chapter 7 - Gene Transfer in Plants and Animals]] (viral vectors, microinjection, electroporation — the delivery routes reused in sections IV and V)
  - [[Chapter 2 - PCR and Electrophoresis]] (SDS-PAGE for checking the expressed protein)

---

## Chapter 8 Table of Contents
1. **I. Introduction**
   - What are recombinant proteins?
   - Expression systems: gram (−) bacteria, gram (+) bacteria, yeast, fungi, animal cells, plant cells
   - Factors for selecting an expression system: technical (di-sulfide bonds, glycosylation), safety (human pathogenic agents), economic (production cost, safety ensuring cost)
2. **II. Recombinant protein production in *E. coli***
   - Why *E. coli*: first system considered, applications, commercial value 25–30%
   - Advantages (easy manipulation, easy cultivation, well-studied fermentation) vs disadvantages (no glycosylation, inclusion bodies)
   - **II.1. Expression vector in *E. coli*** — 5 components + ori; the 6000 bp map; popular promoters table (LacUV5, Trp, Tac, P_L, T5, arabinose, T7)
   - **II.2. Regulation of transcription–translation–post-translation** — strong promoter is not always good; promoter leakage; host choice (pET-3a, BL21(DE3), DE3 chromosome); start/stop codon usage; codon optimization
   - **II.3. Inclusion body** — when it helps, how to minimize it, how to solubilize it
   - **II.4. Examples** — insulin, somatotropin, cytokines, fibrinolytics and their brand names; insulin pipeline; interferon
3. **III. *Pichia pastoris* produces recombinant proteins**
   - Eukaryotic cell; promoters P_AOX1 / P_GAP / P_FLD1 / P_PEX8 / P_YPT1; selectable markers HIS4, ARG4, ADE1, URA3, URA5; commercial product HSA
4. **IV. Recombinant protein expression in plant cells**
   - Molecular farming; stable vs transient expression; targeting compartments and signal peptides; advantages; main limitation (glycosylation not identical to human)
5. **V. Recombinant protein expression in animal cells**
   - Why animal cells; main disadvantages; DNA delivery routes; transient vs stable expression; CHO cells
6. **Conclusion** — concepts, bacteria, yeast, plant cells, animal cells, typical examples
7. **Master Comparative Matrix** — the six expression systems
8. **High-Yield Exam Review & Active Recall Questions**

---

## I. Introduction

### What are recombinant proteins?

Recombinant proteins are proteins produced from a gene that has been cloned and expressed in a host cell using recombinant DNA technology: the gene of interest is put into an expression vector, delivered into a host, and the host's machinery transcribes and translates it into the protein.

The chapter frames the question "What are recombinant proteins?" and immediately moves to the practical issue: **which host to use**.

### Expression systems

The lecture lists six expression systems:

1. **Gram (−) bacteria** — *E. coli* is the canonical example.
2. **Gram (+) bacteria** — e.g. *Bacillus*.
3. **Yeast** — *Saccharomyces*, *Pichia pastoris*.
4. **Fungi** — filamentous fungi.
5. **Animal cells** — insect cells, mammalian cells.
6. **Plant cells** — whole plants, cell cultures, algae.

The list is ordered roughly by increasing biological complexity, and that ordering is the organizing logic of the chapter: bacteria first, then eukaryotic unicellular hosts, then multicellular hosts.

### Factors for selecting an expression system

Three factor groups decide the host:

**1. Technically possible**
- **+ di-sulfide bonds** — a protein that needs disulfide bridges is hard to make in bacteria: the bacterial cytoplasm is a reducing environment, so the bonds do not form reliably.
- **+ glycosylation** — a protein that needs a glycan attached is hard to make in bacteria: bacteria do not perform the eukaryotic N-linked glycosylation pathway.
- The slides show the two chemistry motifs: the S–S cross-links along a polypeptide chain, and N-linked glycosylation on **Asn** (the amide side chain, N–glucosamine bond) plus O-linked glycosylation on **Ser** (the hydroxyl side chain, O–glucosamine bond). Both are joined to the sugar through a glycosidic bond.
- **→ difficult for bacterial expression system…** — so proteins with disulfide bonds and glycans push the choice toward eukaryotic hosts.

**2. Safety**
- **…human pathogenic agents…** — the host must not be a human pathogen. A pathogenic host adds containment burden to the process.

**3. Economic**
- **+ production cost**
- **+ safety ensuring cost**

Both cost lines matter: the cheap host that is unsafe can end up more expensive once containment is paid for.

**The decision logic:** the technical requirement is checked first — does the protein need disulfide bonds and glycosylation? If yes, bacteria are ruled out. Then safety (is the host a human pathogen?) and economics (production cost + safety cost) narrow the remaining hosts.

---
## II. Recombinant Protein Production in *E. coli*

### Why *E. coli*

- ***E. coli* was the first system considered** for recombinant protein production.
- **Various applications** — recombinant proteins from bacteria cover a broad range of products.
- **Commercial value 25–30%** — bacterial production accounts for roughly a quarter to a third of the commercial value of recombinant proteins.

### Advantages

- **Easily manipulate** — genetics and cloning tools are mature.
- **Easily cultivate** — fast growth, simple defined media.
- **Fermentation process is well studied** — scale-up is established industrial practice.

### Disadvantages

- **Glycosylation is impossible** — *E. coli* has no eukaryotic glycosylation machinery, so glycoproteins cannot be made correctly.
- **Recombinant proteins easily become inclusion bodies** — overproduced protein aggregates into insoluble cytoplasmic bodies, giving inactive product that must be refolded.

### Engineering strategies on the host

The slide diagram of the engineered *E. coli* cell lists four targets of the engineering effort:

1. **Reduce stress-related phenomena** — keep the cell healthy under high expression load.
2. **Enhance post-translational modifications** — give the bacterium more modification capability.
3. **Enhance secretion** — move the product out of the cytoplasm (periplasm/outward), where folding and purification are easier.
4. **Reduce acetate production** — acetate accumulation is the classic high-density fermentation bottleneck.

---

### II.1. Expression Vector in *E. coli*

**Components of an *E. coli* expression vector** (the slide gives exactly five functional parts plus the origin):

1. **1 transcription promoter**
2. **1 ribosome binding site** — the Shine-Dalgarno sequence that positions the ribosome.
3. **1 translation initiation site**
4. **1 marker (e.g. antibiotic resistance)** — the selectable marker that keeps transformed cells.
5. **1 ori** — the origin of replication.

**The circular map (6000 bp vector):**

| Element | Position on the map |
| --- | --- |
| **Promoter** | Start of the expression cassette, arrow 1 |
| **Shine-Dalgarno** | Immediately downstream of the promoter |
| **N-terminal tag** | Translated first, before the gene |
| **Fusion protein** | The expressed product — tag + gene of interest |
| **Protease cleavage site** | Between the tag and the gene, so the tag can be cut off |
| **Multiple cloning site** | Where the gene of interest is inserted |
| **C-terminal tag** | Translated after the gene |
| **Transcription terminator** | Ends the transcript |
| **Repressor** | Controls the promoter |
| **Origin** | Replication |
| **Selectable marker** | Antibiotic resistance |

**The logic of the arrangement:** the tag is placed at the N-terminus (and optionally the C-terminus) with a protease cleavage site between the tag and the gene, so the purified fusion protein can be cleaved to release the native protein. The promoter + Shine-Dalgarno + initiation site are a single translation unit, and the repressor + terminator bound the transcription cassette.

### Some popular promoters

| Promoter | Regulation / Inducer (concentration) | Strength |
| --- | --- | --- |
| **LacUV5** | *lacI* / IPTG (0.1–1 mM) | Strong |
| **Trp** | *trpR*, 3-beta-indoleacrylic acid | Strong |
| **Tac** | *lacI* / IPTG (0.1–1 mM) | Strong |
| **P_L** | Lambda *cI* repressor / heat | Strong |
| **Phage T5** | *lacI* (2 operators) / IPTG (0.1–1 mM) | Strong |
| **Arabinose** | *AraBAD* / arabinose (1 µm–10 mM) | Variable |
| **T7** | *lacI* / IPTG (0.1–1 mM) | **Very strong** |

- Most inducible systems are built on **the *lacI* / IPTG switch**: IPTG is the inducer, and *lacI* supplies repression.
- **P_L is heat-induced** (lambda *cI* repressor is thermolabile), not chemically induced.
- **T7 is the strongest** promoter in the table, and it needs T7 RNA polymerase to work.
- **Arabinose is the only variable-strength** system — dose control through arabinose concentration.

---

### II.2. Regulation of Transcription–Translation–Post-Translation

### Transcription promoter

**Is a strong promoter always good?** No.

- **+ translation machinery saturation** — very high mRNA levels overwhelm the ribosomes.
- **+ inclusion body** — excess translation drives aggregation of the product.

**Promoter leakage**

- **+ promoter shows "weak" activity even with no inducer** — an inducible promoter is never fully off; a small amount of transcription happens in the uninduced state.
- **+ problem when recombinant proteins are "toxic" to *E. coli*** — leakage means the toxic product is made before induction, so the culture loses the plasmid, grows poorly, or dies. Leakage control is the reason tight promoter systems (e.g. *lacI* with the repressor gene on the vector, T7 with a separate polymerase) matter.

---
### Choosing the *E. coli* host — depends on the promoter

- **RNA polymerase dependent promoters work well in most *E. coli* hosts** — a promoter read by the host's own RNA polymerase (LacUV5, Trp, Tac, P_L, T5, arabinose) needs nothing special in the strain.
- **A T7 promoter vector must be expressed in *E. coli* containing T7 RNA polymerase** — the host has to supply the enzyme. This is the **DE3** design: the T7 polymerase gene sits in the chromosome under a *lac* promoter (*lacO* → *P_lac* → T7 RNA Pol, with *lacI* supplying repression), so induction of the *lac* system in the host makes T7 polymerase, which then drives the T7 promoter on the plasmid.

**pET-3a vector (4.6 kb)** — the canonical T7 expression plasmid:
- **pBR322 ori** + **Ampicillin** marker.
- **P T7** promoter, **RBS**, **Nde I** site at the **gene 10 leader** position, **BamH I** site, and **T T7** terminator. Nde I at the start codon position is what makes clean N-terminal fusion construction possible.

**BL(D3) host chromosome** (the DE3 element): *lacO*, *P_lac* driving **T7 RNA Pol**, and *lacI*.

**Some *E. coli* strains:** **BL21(DE3)**, **XL1 blue**, **DH5α**, **HB101**, **JM108**, **ED8654**.

- **BL21(DE3)** is the T7 expression strain (carries the DE3 T7 polymerase cassette).
- The others are cloning / maintenance strains.

### Start and stop codons in *E. coli*

**Start codon usage** (out of 4286):

| Codon | aa | Count | % |
| --- | --- | --- | --- |
| **ATG** | met | 3542 | **82.6** |
| **GTG** | val | 612 | 14.3 |
| **TTG** | leu | 130 | 3.0 |
| **ATT** | ile | 1 | — |
| **CTG** | leu | 1 | — |

**Stop codon usage** (out of 4288):

| Codon | name | Count | % |
| --- | --- | --- | --- |
| **TAA** | ochre | 2705 | **63.1** |
| **TGA** | opal | 1257 | 29.3 |
| **TAG** | amber | 326 | 7.6 |

**The two design rules the slide draws:**
- **Choose a suitable start codon** — ATG is overwhelmingly the natural start in *E. coli*, so a foreign gene whose natural start is GTG/TTG/ATT/CTG should be rebuilt with ATG.
- **Combine 3 stop codons** — put TAA + TGA + TAG together at the end of the construct to make termination reliable.

### Codon optimization

- **Definition:** codon optimization is the process of modifying the DNA sequence of a gene **without changing its amino-acid sequence**, in order to improve its expression in a specific host organism.
- **Why it is needed:** when a gene from one species is expressed in another (e.g. a human gene in *E. coli*), the host **may not have enough tRNAs** for the codons used in the foreign gene. Rare codons stall the ribosome, and expression collapses.
- **Tool?** The lecture poses the question of which tool performs the redesign — codon usage tables / optimization software matched to the host's tRNA pool.

---

### II.3. Inclusion Body

**Sometimes inclusion bodies are a benefit:**
- **Small recombinant proteins → inclusion body supports recovery and purification** — the aggregate concentrates the product into a recoverable fraction, and purification from the body is straightforward.

**When inclusion bodies must be minimized:**
- **Express at lower temperature (15–30 °C)**
- **Low concentration of inducer (e.g. IPTG 0.01–0.1 mM)**
- **Use minimal medium**

All three work the same way: slow down the rate of translation so the protein is made more slowly and has a chance to fold instead of aggregate. Note the inducer window here (0.01–0.1 mM) is below the standard induction dose (0.1–1 mM) used for the promoters.

---
**Solubilizing inclusion bodies**

- **Use reagents** — an inclusion body solubilization reagent (detergent/chaotropic type) is applied to dissolve the aggregate.
- **Use physical factors:** **sonication**, **microwave**, and similar physical treatments.

---

### II.4. Examples of products made in bacteria

| Class | Product | Brand name |
| --- | --- | --- |
| **Human insulin** | insulin | Berlinsulin® |
| **Human insulin** | insulin | Huminsulin® |
| **Human insulin** | Insulin lispro (variant) | Humalog® 100 |
| **Pituitary hormones** | somatotropin | Genotropin® |
| **Pituitary hormones** | somatotropin | Humatrope® |
| **Pituitary hormones** | somatotropin | Norditropin® |
| **Pituitary hormones** | somatotropin | Zomacton® |
| **Cytokines** | Aldesleukin, IL2 | Proleukin® |
| **Cytokines** | Interferon alfa-2a | Roferon®-A |
| **Cytokines** | Interferon alfa-2b | Intron A® |
| **Cytokines** | Interferon beta-1b | Betaferon® |
| **Cytokines** | Interferon gamma-1b | Imukin® |
| **Cytokines** | Molgramostim, rhGM-CSF | Leucomax® |
| **Cytokines** | Filgrastim, r-metHuG-CSF | Neupogen® |
| **Fibrinolytics** | Reteplase (t-PA variant) | Rapilysin® |

### Case study 1 — Insulin

The full recombinant-insulin pipeline (slide diagram):

1. **Take the human insulin-producing gene from a human pancreas cell** (source DNA).
2. **Cut plasmid DNA from a bacterium with restriction enzymes** — the vector is opened.
3. **Join gene + cut plasmid → recombinant DNA.**
4. **Introduce the recombinant DNA into a bacterial cell** → **recombinant bacterium**.
5. **Grow the recombinant bacteria in a fermentation tank** — the bacteria multiply and produce human insulin.
6. **Extract and purify human insulin** from the fermentation product → the drug.

### Case study 2 — Interferon

- **Interferon (IFN) is a group of cytokines — signaling proteins produced naturally by host cells as a first-line defense against viral infections and other immune challenges.**
- Recombinant human interferon (e.g. interferon α2a) is sold as a medicine, showing the cytokine class of the table above as a real product.

---

## III. *Pichia pastoris* Produces Recombinant Proteins

- ***P. pastoris* is a eukaryotic cell** — that is the reason it is used where bacteria fail: it has the eukaryotic folding and modification machinery.

---
### Some common yeast promoters

| Promoter | Relative efficiency | Inducing compound |
| --- | --- | --- |
| **P_AOX1** | **High** | **Methanol** |
| **P_GAP** | High | Constitutive |
| **P_FLD1** | High | Methanol **or** methylamine |
| **P_PEX8** | Moderate | Methanol **or** oleate |
| **P_YPT1** | Low | Constitutive |

- **P_AOX1 is the classic high-efficiency inducible promoter** — it is switched on by methanol (the alcohol oxidase pathway is methanol-inducible), and it drives the highest expression levels.
- **P_GAP is constitutive** — expression is on all the time, no inducer needed.
- **P_FLD1 and P_PEX8 can be induced by alternative carbon sources** (methylamine; oleate), useful when methanol is a safety hazard in production.
- **P_YPT1 is a low-efficiency constitutive promoter** — used when the product should be made continuously at low level.

### Selectable markers for yeast transformation

| Biosynthetic marker | Useful property |
| --- | --- |
| **HIS4** | *P. pastoris* and *S. cerevisiae* genes complement *P. pastoris his4* strains |
| **ARG4** | *P. pastoris* and *S. cerevisiae* genes complement *P. pastoris arg4* strains |
| **ADE1** | Pink colour of *ade1* strains |
| **URA3** | 5-Fluoro-orotic acid selection for Ura⁻ strains |
| **URA5** | 5-Fluoro-orotic acid selection for Ura⁻ strains |

- These are **auxotrophic / biosynthetic markers**, not antibiotic resistance: selection is by restoring a missing biosynthetic pathway in a mutant host strain.
- **HIS4 and ARG4 complement the host's mutation** — transformants grow on selective medium.
- **ADE1 is a visual (color) marker** — *ade1* colonies are pink.
- **URA3 / URA5 give the counter-selection** with 5-fluoro-orotic acid against Ura⁻ strains.

### Commercial product — Human serum albumin (HSA)

- **HSA is produced primarily by the liver and plays essential roles in maintaining physiological homeostasis.**
- **Recombinant HSA is produced from *P. pastoris* and other yeasts** — a real product made in this system, sold as a pharmaceutical albumin solution.

---

## IV. Recombinant Protein Expression in Plant Cells

### Why plant cells

- **Plant cells are eukaryotic, so they can perform many protein-processing steps that bacteria cannot** — glycosylation and other post-translational modifications.
- **"Molecular farming":** plants can produce **enzymes, vaccine antigens, antibodies, diagnostic proteins, industrial proteins**.
- **How do we introduce the gene?** The lecture refers back to Chapter 7 (see [[Chapter 7 - Gene Transfer in Plants and Animals]]), and splits the options into **stable expression** and **transient expression**.

### Where the protein can be produced

Recombinant proteins can be targeted to: **cytoplasm, endoplasmic reticulum, chloroplast, vacuole, extracellular space**.

- **Signal peptides direct proteins to the correct cellular location** — the targeting sequence fused to the protein decides the compartment it accumulates in, which controls yield, modification, and ease of extraction.

---
### Advantages of plants

Plants can offer:
- **relatively low production costs**
- **scalability**
- **eukaryotic protein folding**
- **disulfide bond formation**
- **glycosylation**
- **low risk of contamination by many mammalian pathogens**

### Main limitation of plants

- **Plant glycosylation is not identical to human glycosylation** — the glycans made in plant cells differ from the human pattern, which matters for therapeutic proteins.

---

## V. Recombinant Protein Expression in Animal Cells

### Why animal cells are important

**If the recombinant protein is a complex human protein, especially one requiring very human-like processing, animal cells are often preferred.**

They can provide:
- **correct protein folding**
- **disulfide bond formation**
- **complex post-translational modifications**
- **relatively human-like glycosylation**

### Main disadvantages

- **expensive**
- **slow-growing**
- **technically demanding**
- **more complicated to scale up**

### Delivering recombinant DNA into animal cells

Animal cells can receive recombinant DNA through:
- **viral vectors**
- **microinjection**
- **electroporation**

(These are the same physical/viral routes introduced in [[Chapter 7 - Gene Transfer in Plants and Animals]].)

### Transient vs stable expression

- **Transient expression:** the gene is expressed **temporarily** — the DNA is not integrated, expression decays.
- **Stable expression:** the recombinant gene is **maintained long-term through integration into the genome**. **This is preferred for industrial production**, because a cell line that inherits the gene can be used repeatedly.

### CHO cells (Chinese Hamster Ovary cells)

- **CHO cells are mammalian cells originally derived from the ovary of the Chinese hamster (*Cricetulus griseus*).**
- **They are the most widely used mammalian host cells in the biopharmaceutical industry, accounting for approximately 70–80% of recombinant therapeutic protein and monoclonal antibody production worldwide.**
- **Human-compatible post-translational modifications:** CHO cells can perform protein processing and glycosylation similar to those in human cells.
- **High protein productivity:** **3–10 g** recombinant protein per **L** of culture medium.
- **Protein secretion:** they can secrete recombinant proteins into the culture medium, facilitating purification.

---
## Conclusion (slide 31)

The lecture closes with the six items it covered:
1. **Concepts of recombinant protein production**
2. **The process in bacteria**
3. **The process in yeast**
4. **The process in plant cells**
5. **The process in animal cells**
6. **Some typical examples**

---

## Master Comparative Matrix — Expression Systems

| System | Glycosylation | Folding / disulfide | Cost & scale | Yield / key number | Main limitation |
| --- | --- | --- | --- | --- | --- |
| **Gram (−) bacteria (*E. coli*)** | Impossible | Limited (reducing cytoplasm) | Cheap, easy to manipulate and cultivate, fermentation well studied | First system considered; **25–30%** of commercial value | **Inclusion bodies**, no glycosylation |
| **Gram (+) bacteria** | No | Limited | Cheap | Listed as an option | Same prokaryote limits |
| **Yeast (*P. pastoris*)** | Yes (eukaryotic) | Yes | Cheap, high yield, safe | High-efficiency promoters (P_AOX1, P_GAP, P_FLD1) | Glycan pattern not human |
| **Fungi** | Yes | Yes | Fermentation-based | Listed as an option | Not detailed in this lecture |
| **Plant cells** | Yes, **not identical to human** | Yes, disulfide bonds | Low cost, scalable, low mammalian pathogen risk | Molecular farming: enzymes, vaccine antigens, antibodies, diagnostic and industrial proteins | Plant glycosylation ≠ human glycosylation |
| **Animal cells** | **Relatively human-like** | Correct folding, disulfide, complex PTMs | **Expensive, slow-growing, technically demanding, hard to scale up** | **CHO: 70–80% of world production, 3–10 g/L** | Cost and scale-up |

**The selection rule the chapter builds:** disulfide bonds and glycosylation rule bacteria out; safety (host must not be a human pathogen) and economics (production cost + safety cost) then choose among the eukaryotic hosts. Animal cells are the answer when the product must be human-like; plants and yeast are the answer when cost and scale dominate.

---

## High-Yield Exam Review

1. **The three factor groups for host choice:** technical (disulfide bonds, glycosylation), safety (human pathogenic agents), economic (production cost + safety ensuring cost).
2. **Disulfide bonds and glycosylation make bacterial expression difficult** — the two technical criteria in the lecture.
3. ***E. coli* advantages:** easily manipulate, easily cultivate, fermentation well studied. **Disadvantages:** glycosylation impossible, proteins become inclusion bodies.
4. **Commercial value of bacterial production: 25–30%.**
5. **The four engineering targets in *E. coli*:** reduce stress-related phenomena, enhance post-translational modifications, enhance secretion, reduce acetate production.
6. **Five vector components + ori:** transcription promoter, ribosome binding site, translation initiation site, marker (antibiotic resistance), ori. Plus the tag/cleavage-site/MCS/terminator/repressor arrangement on the 6000 bp map.
7. **Promoter strengths:** T7 = **very strong**; LacUV5, Trp, Tac, P_L, T5 = strong; arabinose = variable. Inducers: IPTG (0.1–1 mM) for the *lacI* systems, **heat** for P_L, arabinose for *AraBAD*.
8. **A strong promoter is not always good:** translation machinery saturation + inclusion bodies.
9. **Promoter leakage** = weak activity without inducer → a problem when the product is toxic to *E. coli*.
10. **T7 vectors require a host with T7 RNA polymerase** — the DE3 system: *P_lac* drives T7 RNA Pol on the chromosome. **pET-3a** = 4.6 kb, pBR322 ori, ampicillin, P T7 + RBS + Nde I (gene 10 leader) + BamH I + T T7.
11. **Strains:** BL21(DE3), XL1 blue, DH5α, HB101, JM108, ED8654.
12. **Start codons:** ATG **82.6%**, GTG 14.3%, TTG 3.0% (+ ATT, CTG) → choose a suitable start codon.
13. **Stop codons:** TAA ochre **63.1%**, TGA opal 29.3%, TAG amber 7.6% → **combine 3 stop codons**.
14. **Codon optimization** changes the DNA sequence without changing the amino-acid sequence, because the host may not have enough tRNAs for the foreign codons.
15. **Inclusion bodies can help** — for small proteins the body supports recovery and purification.
16. **Minimize inclusion bodies:** lower temp **15–30 °C**, low inducer (IPTG **0.01–0.1 mM**), minimal medium.
17. **Solubilize inclusion bodies:** reagents + physical factors (sonication, microwave).
18. **Product/brand pairs:** insulin → Berlinsulin, Huminsulin, Humalog 100 (lispro); somatotropin → Genotropin, Humatrope, Norditropin, Zomacton; Aldesleukin/IL2 → Proleukin; IFNα2a → Roferon-A; IFNα2b → Intron A; IFNβ1b → Betaferon; IFNγ1b → Imukin; Molgramostim/rhGM-CSF → Leucomax; Filgrastim/r-metHuG-CSF → Neupogen; Reteplase (t-PA variant) → Rapilysin.
19. **Insulin pipeline:** human pancreas gene + restriction-cut plasmid → recombinant DNA → recombinant bacterium → fermentation tank → extraction and purification.
20. **Interferon (IFN)** = a group of cytokines, signalling proteins made by host cells as a first-line defence against viral infections.
21. ***P. pastoris* is a eukaryotic cell** — the reason it can process the protein.
22. **Yeast promoters:** P_AOX1 high/methanol; P_GAP high/constitutive; P_FLD1 high/methanol or methylamine; P_PEX8 moderate/methanol or oleate; P_YPT1 low/constitutive.
23. **Yeast markers:** HIS4 and ARG4 complement *his4/arg4* strains; **ADE1** = pink *ade1* colonies; **URA3/URA5** = 5-fluoro-orotic acid selection for Ura⁻ strains.
24. **HSA** is made by the liver and maintains physiological homeostasis; recombinant HSA comes from *P. pastoris* and other yeasts.
25. **Molecular farming products:** enzymes, vaccine antigens, antibodies, diagnostic proteins, industrial proteins.
26. **Plant compartments:** cytoplasm, ER, chloroplast, vacuole, extracellular space; **signal peptides direct proteins to the correct location**.
27. **Plant advantages:** low cost, scalability, eukaryotic folding, disulfide bonds, glycosylation, low mammalian pathogen contamination. **Limitation:** plant glycosylation is not identical to human.
28. **Animal cells are preferred for complex human proteins needing human-like processing** — correct folding, disulfide bonds, complex PTMs, relatively human-like glycosylation.
29. **Animal cell disadvantages:** expensive, slow-growing, technically demanding, harder to scale up.
30. **Transient expression is temporary; stable expression is long-term through genome integration — preferred for industrial production.**
31. **CHO cells:** from Chinese hamster ovary (*Cricetulus griseus*); **70–80%** of worldwide recombinant therapeutic protein and mAb production; human-compatible PTMs; **3–10 g protein/L**; secrete protein into the medium.

### Active Recall Questions

1. Name the six expression systems listed in the introduction.
2. Which three factor groups decide the choice of expression system?
3. Why do disulfide bonds and glycosylation make a bacterial system difficult?
4. What are the advantages and disadvantages of *E. coli*?
5. What share of commercial value does *E. coli* production represent?
6. List the four engineering targets applied to the *E. coli* host.
7. What are the components of an *E. coli* expression vector?
8. Where are the N-terminal tag, protease cleavage site, MCS and C-terminal tag placed, and why can the tag be removed?
9. Which promoter in the table is very strong? Which is variable? Which is heat-induced?
10. Why is a strong promoter not always good?
11. What is promoter leakage, and when does it become a problem?
12. What must an *E. coli* host contain to express a T7 promoter vector, and how is that supplied in BL21(DE3)?
13. What is on the pET-3a map?
14. Which start codon dominates in *E. coli*, and which two stop codons are most common?
15. What are the two design rules for start and stop codons?
16. Define codon optimization and explain why it is needed.
17. When is an inclusion body beneficial?
18. Give three ways to minimize inclusion bodies, with the numbers.
19. How are inclusion bodies solubilized?
20. Which brand corresponds to insulin lispro, somatotropin, IL2, and t-PA variant?
21. Describe the recombinant insulin production pipeline step by step.
22. What is interferon?
23. Why is *P. pastoris* used?
24. Which yeast promoters are inducible by methanol, and which are constitutive?
25. Which yeast marker is visual, and which marker uses 5-fluoro-orotic acid?
26. What is HSA, where is it made naturally, and how is recombinant HSA produced?
27. What products does plant molecular farming make?
28. Which cell compartments can recombinant proteins be targeted to, and what directs them?
29. What are the plant advantages and the main limitation?
30. When are animal cells preferred, and what are the four disadvantages?
31. Difference between transient and stable expression? Which is preferred industrially?
32. What are CHO cells, where do they come from, and what numbers describe them?

---

## Related Materials
- [[Chapter 3 - Vectors and Cloning]] — vector architecture, MCS, tags, selectable markers
- [[Chapter 6 - Gene Transfer in Microorganisms]] — transformation and host strains
- [[Chapter 7 - Gene Transfer in Plants and Animals]] — the delivery routes referenced in sections IV and V
- [[Chapter 2 - PCR and Electrophoresis]] — checking the expressed product
- [[Chapter 5 - DNA Sequencing]] — verifying the construct
- [[../_pdf/Chapter 8 - Recombinant Proteins.pdf|Chapter 8 Source Lecture Slides (OISP PDF)]]
