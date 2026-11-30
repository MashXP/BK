# Chapter 6: Gene Transfer in Microorganisms

## Course Outline & Syllabus Context
- **Course**: Gene Technology (Công nghệ gen)
- **Chapter**: Chapter 6 — Gene Transfer in Microorganisms (Chuyển gene ở vi sinh vật)
- **Source**: `_pdf/Chapter 6 - Gene Transfer in Microorganisms.pdf` (36 slides, HCMC, 2025)
- **Related Course Modules**:
  - [[Chapter 1 - Nucleic Acids Extraction and Purification]] (preparing the vector and the DNA insert)
  - [[Chapter 2 - PCR and Electrophoresis]] (amplifying and checking the DNA insert)
  - [[Chapter 3 - Vectors and Cloning]] (plasmid architecture, MCS, ligation, transformation)
  - [[Chapter 4 - Blotting Methods]] (hybridization-based detection of recombinants)

---

## Chapter 6 Table of Contents
1. **Overview**: Cloning Steps (the 5-step pipeline)
2. **Part 1 — Gene transfer in bacteria (*E. coli*)**
   - I. Plasmid vector (why natural plasmids are not used)
   - II. Key features: ORI, MCS, selectable markers (pUC19 map)
   - III. Selection criteria: copy number, host range, antibiotics, molecular weight, compatibility
   - IV. Prepare DNA insert: PCR, primer design, RE-site cleavage data, polymerase fidelity
   - V. Create recombinant vector: RE cutting (1 vs 2 enzymes), reaction variables, ligation
   - VI. Competent cells: competency, host strain mutations, Ca²⁺/heat shock, electroporation
   - VII. Screening: β-galactosidase α-complementation, ligation outcomes, screening methods
3. **Part 2 — Gene transfer in yeast (*S. cerevisiae*)**
   - Why yeast; main steps; auxotrophy markers (*His3, Leu2, Trp1, Ura3*); shuttle vector map
   - *LEU2⁻* worked example; two-host DNA preparation pipeline (YEp13)
   - Spheroplast, lithium, and electroporation methods
4. **Conclusion** — bacteria recalled, yeast compared, tips to succeed
5. **Master Comparative Matrix** — bacteria vs yeast
6. **High-Yield Exam Review & Active Recall Questions**

---

## Overview: Cloning Steps

The whole chapter is the operational side of the cloning pipeline. Five ordered steps, each mapped to concrete techniques:

| # | Step | Techniques named in the lecture |
|---|------|---------------------------------|
| 1 | **Select host cell and vector** | Bacteria, yeast, plant cell, … |
| 2 | **Prepare vector / Prepare DNA insert** | DNA extraction, PCR, purification, … |
| 3 | **Create recombinant vector** | Cut, ligate, purify, … |
| 4 | **Transfer to host cell** | Heat shock, electroporation |
| 5 | **Screening** | Antibiotics, colorimetric enzymes, … |

**Reading the pipeline:** steps 1–3 are *in vitro* molecular work (the Chapter 1–3 toolkit), step 4 is the crossing of the cell boundary (the physical barrier of the membrane), and step 5 is the biological readout — recovery of the cell that carries the recombinant.

---

## Part 1: Gene Transfer in Bacteria (*E. coli*)

### I. Plasmid Vector

**Plasmids are the simplest vector** used for gene transfer in bacteria.

**Why we do not use natural plasmid?** The question the lecture poses as the entry point to engineered vectors. Natural plasmids are not cloning-grade tools: they carry many genes, they are large, they lack a convenient set of unique restriction sites, and their selection markers and copy number are not tuned for laboratory work. Engineered vectors are stripped down to what cloning needs.

### II. Selecting a Plasmid Vector: Key Features

The pUC19 map is the reference example. Three features define a usable vector:

1. **Origin of replication (ORI)** — the segment where replication starts, shown on pUC19 near the bottom of the map. It fixes the **copy number** of the plasmid in the cell.
2. **Multiple Cloning Site (MCS)** — a short stretch of unique restriction sites clustered together. On pUC19 the MCS reads, in order: **EcoRI, SmaI, BamHI, SalI, PstI, HindIII**. Because each site occurs once, a chosen enzyme cuts the vector at exactly one point inside the MCS, opening it for the insert.
3. **Selectable marker genes** — genes that allow screened cells to be identified. On pUC19:
   - **Ampicillin resistance (Amp^R)** — green arc on the map; survival on ampicillin plates marks cells that carry the plasmid.
   - **LacZ (β-galactosidase)** — orange arc adjacent to the MCS; the insertion target for blue/white screening (see Section on screening).

**Architecture of pUC19 (map reading):**

```
pUC19 (circular, yellow core = interior)
├── Ampicillin Resistance (green arc)  → selection
├── Origin of Replication (magenta)    → copy number
├── Lac Z / β-galactosidase (orange)   → screening, disrupted by insert
└── MCS (EcoRI · SmaI · BamHI · SalI · PstI · HindIII) inside LacZ
```

### III. Selection Criteria for a Plasmid Vector

Beyond the three structural features, the lecture lists the practical criteria used to choose a vector:

1. **Copy number** — the number of plasmid copies per cell. High-copy plasmid fills the cell with many copies (dense circles in the cell diagram); low-copy plasmid gives only a few copies. High copy number means more template DNA and more expression product per cell; low copy number reduces metabolic burden.
2. **Host range of plasmid vector** — which species the vector can replicate in. A broad host range vector works across species; a narrow one is restricted.
3. **Antibiotics** — the resistance marker carried, which determines the selection plate and screening.
4. **Molecular weight** — "Plasmid vector shorter…": shorter vectors are easier to handle, easier to purify, and give cleaner restriction digests.
5. **Compatibility of plasmid vector (Tính tương hợp)** — whether two plasmids can coexist in one cell.

**The incompatibility mechanism (cell-cycle diagram, slide 7):**
- **Cell cycle with 1 plasmid:** cell grows and plasmid replicates → cell division occurs → **each daughter cell has 1 copy of the same plasmid**. Stable inheritance.
- **Cell cycle with 2 incompatible plasmids:** "Cell grows but plasmids do not replicate as 2 origins are already present" → cell division occurs → **incompatible plasmids have been distributed to different daughter cells**. One daughter loses one plasmid.

Incompatibility means two plasmids sharing the same replication-control system cannot be maintained stably in the same lineage. The lecture uses this to set the exam question **"How is the best plasmid vector??"** — the answer being the vector that satisfies copy number, host range, marker, size, and compatibility for the intended host.

### IV. Copy Number vs. Host Range Details

Slide 6 contrasts **High Copy Plasmid** (many circles packed inside the cell) with **Low Copy Plasmid** (two or three circles in the same cell volume). Decision logic:
- Want high yield of plasmid or protein → high copy number.
- Want metabolic stability, low burden, toxic insert → low copy number.
- **Host range** decides whether the vector can be propagated in the chosen host (bacteria only, or bacteria + yeast + plant).
- **Antibiotics** decide the selectable phenotype on plates.

---

## II. Prepare DNA Insert

### 1. Standard Route: PCR

Insert DNA is **normally prepared by PCR** — amplification of the target region from a template (see [[Chapter 2 - PCR and Electrophoresis]]).

**Notes about PCR primers** (the design checklist the lecture gives):
- **Tm, length** — melting temperature and primer length govern annealing specificity.
- **Add recognition RE sequence** — the restriction-enzyme site is appended to the primer's 5′ end so the amplified product comes out pre-cut-competent.
- **Add few nucleotide…** — extra bases (a clamp) beyond the RE site, required for efficient cutting, since restriction enzymes need flanking bases to bind and cleave.

### 2. Worked Primer Examples (extra RE sites in bold position)

| Primer, probe | Sequence (5′→3′) | Engineered site | Reference |
|---|---|---|---|
| **T4socF** | TTCC**GGAATTCC**ATGGCTAGTACTCGCGG | **EcoRI** | Tanji et al. (2004) |
| **mrh2R** | TTAGGG**CCC**GGTTTAATCCAACGATTTAACAT | **ApaI** | Tanji et al. (2004) |
| **g69F** | CGGG**GTACCC**AGAAAAATCATATGAAGTTGA | **KpnI** | Tanji et al. (2004) |
| **T4socNR** | TTGC**GAGCTC**CTCCCTTATTTTAATTACATG | **SacI** | Tanji et al. (2004) |
| **ccpF** | TTGC**GAGCTC**ATGACACCGCTCGTTCATGT | **SacI** | Iffland et al. (2000) |
| **ccpR** | TTCC**GGAATTCC**TATAAACCTTGTTCTC | **EcoRI** | Iffland et al. (2000) |

The pattern: a short 5′ tail (2–4 bases, e.g. `TTCC`, `TTAGGG`, `CGGG`) + the full recognition sequence (underlined in the slide) + the gene-specific region starting at the translation start (`ATG`) or the target complement.

### 3. How the Flanking Length Changes Cleavage (quantified)

The slide measures **% cleavage** of an oligo containing the RE site when the site is at the very end (8-nt chain) versus flanked by 2 extra bases (10-nt) and 4 extra bases (12-nt):

| Enzyme | Site | 8 nt (2 hr) | 8 nt (20 hr) | 10 nt (2 hr) | 10 nt (20 hr) | 12 nt (2 hr) | 12 nt (20 hr) |
|---|---|---|---|---|---|---|---|
| **AccI** | GGTGACC | 0 | 0 | 0 | 0 | 0 | 0 |
| **AflIII** | CACATGTG | 0 | 0 | >90 | >90 | >90 | >90 |
| **AscI** | GGCGCGCC | >90 | >90 | >90 | >90 | >90 | >90 |
| **AvaI** | CCCGGGG | 50 | >90 | >90 | >90 | >90 | >90 |
| **BamHI** | CGGATCCG | 10 | 25 | >90 | >90 | >90 | >90 |
| **BglII** | CAGATCTG | 0 | 0 | 75 | >90 | 25 | >90 |
| **BssHII** | GGCGCGCC | 0 | 0 | 0 | 0 | 50 | >90 |

**Conclusions:**
- Cleavage of a terminal site is poor at short chain length; **extending the 5′ clamp restores cleavage** for most enzymes.
- **20-hour digestion recovers cleavage that 2 hours misses** at marginal lengths — long incubation compensates for short clamps.
- Enzymes differ: AscI tolerates the terminal position, AccI never cuts the 8-nt oligo, BssHII needs 12 nt.
- **Practical rule:** design PCR primers with ≥4 extra bases before the RE site, then the digest is efficient in 2 h.
- The 2 h vs 20 hr columns are the numerical basis of the lecture's "add few nucleotide…" bullet.

### 4. Enzymes Used in PCR — Fidelity Matters for Cloning

| Polymerase | Error rate |
|---|---|
| **Taq** DNA polymerase | ~10⁻⁴ – 10⁻⁵ |
| **"High fidelity"** polymerase | ~10⁻⁶ – 10⁻⁷ |

Consequence for cloning: with Taq, a 1 kb insert amplified over 30 cycles has a real chance of carrying a base substitution; high-fidelity enzymes (proofreading) reduce that risk by 100×. Use high-fidelity polymerase when the clone's sequence must be exact (expression, mutagenesis studies, sequencing-verified clones).

---

## III. Create Recombinant Vector

Two steps, in fixed order:
1. **Cut vector and insert by RE(s)**
2. **Ligate by DNA ligase**

### 1. Step 1 — Cutting with Restriction Enzymes

**Molecular picture of the cut (slide 11):** the DNA backbone (red) is opened leaving a **sticky end**; the DNA insert (blue) carries the complementary sticky end:

```
Red backbone ...  G│          sticky end overhang: G  T T A A
                  C│T T A A

Blue insert     A A T T C│       complementary: A A T T C
                     G│
        ↓ Ligation
Recombinant:    G-A  A-T  T-A  T-A  C-G   (base pairs restored)
```

Sticky ends anneal by base pairing; the phosphodiester backbone is then sealed by ligase. Blunt-end pairing has no overhang and anneals less efficiently.

### 2. One Enzyme vs. Two Enzymes

**Cut by 2 RE(s)** — the diagram uses a PCR fragment with **EcoRI** at the left end and **BamHI** at the right end, and a circular plasmid carrying both sites. Double digestion removes the small **vector fragment** between the two sites, leaving a linearized vector with two different sticky ends.
- Advantages: **directional cloning** — the insert can only enter one way; no re-circularization of the vector, because the two ends are not complementary; the fragment between sites is discarded, keeping the MCS clean.
- Disadvantages: needs two sites compatible with the insert ends; two enzymes may require different buffers and sequential digestion; insert internal sites become a problem.

**Cut by 1 RE** — one site (EcoRI) in the plasmid, and the **EcoRI**-flanked **region of interest** in the foreign DNA.
- Advantages: single buffer, single reaction, simple and cheap; both insert and vector get identical ends, so any fragment can ligate.
- Disadvantages: **no orientation control** (insert can go in forward or reverse); vector can **re-ligate without insert**, giving false positives that grow on the selection plate; insert internal sites destroy the fragment.

### 3. Reaction Variables for Cutting

- **Buffer for RE** — each enzyme has its own optimal buffer (the image of the enzyme tube array shows the catalogue to pick from: AatII, AflII/AnI, BglII, BmtI, BamHI, BbsNI, BseNI, BstNI, BssHII/BlpI, FblI, HindIII, MluI, SmaI/SspI, DraIII…). Buffer choice is a real constraint when double-digesting.
- **Reaction time** — 0.5 h, 1 h, 2 h, …, 16 h, 20 h. Short digests for high-fidelity, high-copy-competent enzymes; extended overnight digests for sites in difficult context (the cleavage table above shows 20 h rescuing cleavage that 2 h misses).
- **Purity of DNA** — contaminants (phenol, salt, protein, EDTA, ethanol) inhibit the enzyme; the Chapter 1 purification methods are the input here.
- **Methylation of host cell** — the DNA's methylation state protects it from the corresponding restriction system; DNA from a methylating host resists cleavage at those sites, and Dam/Dcm methylation is a classic blocker of some enzymes.

### 4. Step 2 — Ligation by DNA Ligase

**Prerequisites (slide 15):** the reactants must be **ready** — purified vector and purified DNA insert, including removing/purifying away the restriction enzymes themselves.
- Vector DNA: cut with restriction enzyme to generate **complementary sequences** on the vector and on the fragment.
- Chromosomal DNA fragment to be cloned.
- The two are joined **using the enzyme DNA ligase** → **recombinant DNA molecule** (the closing of the circle is drawn on the map).

**Variables that decide ligation outcome (slide 16):**

| Variable | Values in the lecture |
|---|---|
| **Ratio of vector : DNA fragment** | **~1 : 3** (insert in excess) |
| **Length of DNA fragment** | matters — the exam question in the lecture |
| **Temperature** | 16–22 °C, 23–28 °C |
| **Time** | 30 min, 1 h, 2 h, **O.N.** (overnight) |

Why 1:3 — ligation is a bimolecular collision. Excess insert raises the chance that a vector's ends meet insert ends rather than re-ligating with each other, which is the main source of empty-vector colonies. Why low temperature (16 °C, often overnight) — sticky-end base pairing is stable at low temperature; ligase acts slowly at 16 °C, so long incubation (O.N.) compensates. 23–28 °C speeds the enzymatic step, but weakens sticky-end annealing.

**Sticky ends vs blunt ends (slide 17):** sticky ends anneal by complementarity, so ligation is efficient. Blunt ends have no overhang, so no annealing help — blunt ligation needs high enzyme concentration, high DNA concentration, and is far less efficient.

**When ligation efficacy is low** — the lecture frames this as a question with **Reasons** and **Troubleshooting**:
- **Reasons:** degraded/poorly purified DNA (inhibitors carried from Chapter 1 purification), damaged sticky ends, wrong vector:insert ratio, ligase inactivated, phosphatase-treated vector over-dephosphorylated, too-small fragment, internal RE sites left the insert uncut, blunt-end reaction.
- **Troubleshooting:** purify and quantify DNA, adjust ratio toward insert excess, use fresh ligase, extend time (O.N.) at 16 °C, raise DNA concentration for blunt ends, use a two-enzyme (directional) digest to remove the empty-vector background.

---

## IV. Transfer to Host Cell — Competent Cells

### 1. Competency

**Competent cells** are cells made able to take up external DNA. **"Competency"** is the quality metric of those cells, defined as **the number of *E. coli* cells that received DNA (*E. coli* clones) when 1 µg DNA (plasmid vector) is transferred**:

- **Competency = CFU per 1 µg DNA.**
- Typical values: **10⁵ CFU/µg** (standard, heat-shock chemically competent) up to **10⁹ CFU/µg** (high-efficiency cells).

The span between 10⁵ and 10⁹ is what separates a routine clone from a rare-recombination clone: 4 orders of magnitude in yield.

Cells are prepared from **cells at log phase** (log. phage) — actively dividing cells give the best uptake.

### 2. *E. coli* Host Cell — Engineered Mutations

**Mutated strains are normally used to enhance the efficacy of gene transfer.** The lecture gives the mutation-to-mechanism table:

| Mutation | Mechanism |
|---|---|
| **endA** | Inactivate (knock-out) the gene coding for **Endonuclease I** — removes the main intracellular DNase, so plasmid prep is intact and incoming DNA is not degraded |
| **hsdR** | Inactivate the enzyme **EcoKI** — the host restriction enzyme that cuts foreign DNA and protects host DNA by methylation. Knocking out *hsdR* stops the host from cutting the incoming plasmid |
| **recA**; **recBCD** | Reduce **untargeted homologous recombination** — prevents the inserted DNA from recombining with the chromosome, keeping repeats unstable, keeping the clone's structure |

**Commonly used strains:** **XL1-Blue**, **DH5-alpha**, **Top10** (and similar). These carry the combination above, which is why plasmid yields are high and recombinant structures stay stable.

### 3. Method 1 — Ca²⁺ Treatment + Heat Shock

Two methods produce competent cells. **Method 1: Ca²⁺ treatment — used for heat shock.**

Sequence shown in the diagram:
1. **Normal bacterium** → **CaCl₂ treatment** → **competent cell** with **plasmid bound to cell exterior**.
2. Heat shock at **42 °C for 30–45 s** → **transformed cell** with **plasmid transported into the cell**.

Mechanism: Ca²⁺ makes the cell surface able to hold the plasmid (the DNA sits on the exterior, not inside). The brief 42 °C pulse creates a thermal/pressure imbalance across the membrane, opening transient passages that let the bound plasmid enter; the cell then repairs the envelope. The 30–45 s limit matters: the heat step is a shock, not an incubation, and longer exposure kills the cells. The photograph shows the heat-shock block instrument reading 37.0 °C, the recovery temperature after the 42 °C pulse.

### 4. Full CaCl₂ / Heat-Shock Protocol (slide 21)

```
Log phase E. coli culture
   ↓ Centrifuge
Resuspend bacterial pellet in CaCl₂ solution
   ↓ Chill on ice
Aliquot competent cells  →  Store at −80 °C
   ↓ (take one aliquot, chill on ice)
Add ampʳ plasmid DNA
   ↓ Chill on ice → Heat shock (42 °C H₂O bath)
Plate on LB + ampicillin
   ↓
10⁶–10⁸ ampʳ colonies / µg DNA
```

Every step has a functional role: log-phase culture (cells dividing, best uptake), centrifugation (concentrate cells), CaCl₂ (competency induction), chill on ice (keep cells cold so the plasmid binds without entering), aliquoting and −80 °C storage (freeze the competent state for reuse), DNA added on ice (binding only), heat shock (the entry pulse), plating on LB + ampicillin (only Ampʳ cells grow), and the yield readout **10⁶–10⁸ colonies/µg DNA** — this is the competency number from Section IV applied to a real protocol.

### 5. Method 2 — Electroporation

Competent cells prepared for **electroporation** work through a field, not calcium:

| Stage | Event |
|---|---|
| **Before pulse** | Cell membrane intact; genes/drugs sit outside |
| **During E-field** | **Electric field induces a voltage across the cell membrane** — transient pores open, material moves in |
| **After pulse** | Cell **"heals" with gene/drug inside** |

The electroporator (pulser + cuvette) is the instrument; the cuvette format is what holds the cell–DNA mixture during the pulse.

**Electroporation protocol (slide 23):**

```
Log phase E. coli culture
   ↓ Centrifuge
Resuspend bacterial pellet in sterile H₂O
   ↓ Chill on ice → Centrifuge
Resuspend bacterial pellet in sterile H₂O
   ↓ Use competent cells immediately
Add ampʳ plasmid DNA → on ice → Electroshock (cuvette)
   ↓ Add saline buffer
Plate on LB + ampicillin
   ↓
10⁸–10¹⁰ ampʳ colonies / µg DNA
```

Two structural differences from the Ca²⁺ route:
1. **Resuspension in sterile H₂O, twice** — salts must be removed; conductivity raises the field effect and kills cells in the cuvette.
2. **"Use competent cells immediately"** — electroporation-grade cells cannot be aliquoted and stored at −80 °C the way CaCl₂ cells can.
3. **Saline buffer added after the shock** — recovery medium that restores osmotic and ionic conditions before plating.

### 6. Heat Shock vs. Electroporation

Comparison criteria the lecture sets (efficacy, simplicity, investment cost), with the numbers from the two protocols:

| Criterion | Heat shock (Ca²⁺) | Electroporation |
|---|---|---|
| **Efficacy** | 10⁶–10⁸ CFU/µg | **10⁸–10¹⁰ CFU/µg** — 100–10000× higher |
| **Simplicity** | Simple: CaCl₂, ice, water bath; cells storable at −80 °C | Requires salt-free cells, used immediately, cuvette handling |
| **Investment cost** | Low (no instrument beyond a water bath) | High (electroporator, cuvettes) |

Rule of thumb: routine plasmid cloning in *E. coli* → heat shock; rare events (large inserts, genomic libraries, low-copy, non-*E. coli* hosts) → electroporation.

---

## V. Screening

### 1. Screening by β-Galactosidase (Blue/White)

- **Host strains used in gene cloning normally have β-galactosidase inactivated.**
- **Once the recombinant vector is transferred into the *E. coli* host, β-galactosidase is activated.**

The genetic logic (slide 25 diagram):
- Host chromosome: **P · lacI · P · O ·** *LacZ* with **aa 11–41 deleted** → produces a **defective (inactive) β-galactosidase** (the enzyme lacks residues 11–41 and cannot fold into an active form).
- The vector carries **LacZ′** — the small coding segment for the missing peptide. The plasmid supplies the **LacZ fragment**.
- **Inactive enzyme + LacZ fragment → active β-galactosidase** (α-complementation: the missing peptide is supplied in trans, restoring the active enzyme).
- **Active β-galactosidase + X-gal → blue product.**

**Screening readout:**
| Colony colour | Meaning |
|---|---|
| **Blue** | LacZ′ intact, no insert in the MCS → α-complementation works → enzyme active → X-gal hydrolysed → blue |
| **White** | **Insert present in the MCS**, disrupting LacZ′ → no fragment made → no α-complementation → no enzyme → colony stays white |

So the white colonies are the recombinant candidates; blue colonies carry the empty vector. This closes the loop with Section I: the MCS lies inside LacZ precisely so that insertion can be seen visually.

### 2. The Three Ligation Outcomes and Their Plate Readout (slide 26)

A ligation mixture produces three classes of molecule, and the plate separates them:

| Molecule | Structure | Plate on Amp + X-Gal |
|---|---|---|
| **Vector religation** (`pVector`) | Circular plasmid closed with no insert: `ampʳ` · f1 origin · `ori` · `lacIv` · **MCS** (XbaI, EcoRI, BamHI) · `LacZ` | **All blue colonies** — LacZ intact, no recombinant |
| **Vector + insert ligation** (`pInsert`) | Circular plasmid with **insert** in the MCS flanked by **EcoRI** sites (`XbaI` outside, `BamHI` outside), `lacIv`, `LacZ` disrupted | **Mixed blue and white colonies** — white = recombinant candidates |
| **Insert self-ligation** | Linear insert fragments joining end-to-end via cohesive ends (5′ OH / 3′ OH shown); no `ori`, no `ampʳ` | **No colonies** — cannot replicate, no ampicillin resistance, so nothing grows |

The plate is the selection filter: ampicillin kills cells without plasmid, X-Gal reports the LacZ state, and insert-only molecules give no colonies at all. Diagram components to know:
- `ampʳ` — selection marker (growth on ampicillin).
- `ori` / f1 origin — replication and (for f1) single-stranded phage packaging.
- `lacIv` — the mutated lacI regulator producing the truncated enzyme used in α-complementation.
- **MCS** with **XbaI, EcoRI, BamHI** — the cloning site; EcoRI is inside (insert position), XbaI and BamHI flank it.
- `LacZ` — the α-peptide gene, cut by the MCS insertion.

### 3. Screening Methods (slide 27)

Four levels, in increasing confirmation strength:
1. **Colony color** — blue/white on X-gal. Fast, cheap, first-pass, only reports the LacZ insertion status.
2. **PCR** — colony PCR on the insert with primers in the vector (MCS primers) or inside the insert; reports presence and size.
3. **RE (restriction digest)** — cut the purified plasmid with the flanking enzymes and read the insert size on a gel; confirms the insert is present and gives its length.
4. **Sequencing** — Sanger sequencing from a primer in the vector; the definitive check of sequence, frame, and mutations introduced by PCR (link to [[Chapter 5 - DNA Sequencing]]).

The photograph on slide 27 shows the blue/white plate: blue colonies = empty vector, white colonies = recombinants. Screening by color narrows the field; the other three methods confirm identity.

---

## Part 2: Gene Transfer in Yeast (*S. cerevisiae*)

### 1. Why Yeast

**Why study gene transfer in *S. cerevisiae*?**
- **Eukaryote** — nucleus, membranes, organelles, splicing, post-translational modification; a eukaryotic host can express a eukaryotic gene correctly, which bacteria cannot do.
- **Well studied** — the genetics and the genome are among the best characterized of all eukaryotes, so the tools (markers, vectors, libraries) are mature.

### 2. Main Steps

The yeast route repeats the bacterial skeleton:
1. **Identify target gene**
2. **Insert target gene into plasmid vector**
3. **Gene transfer to *S. cerevisiae* competent cells**
4. **Screening**

### 3. Markers in the Yeast Vector

**Used antibiotics?** No: **many *S. cerevisiae* strains carry insensitive mutations against antibiotics**, so an antibiotic marker cannot select yeast transformants. The solution the lecture gives:

**Use *S. cerevisiae* auxotrophy (khuyết dưỡng)** — complementation of a nutritional mutant.

**Four markers: *His3*, *Leu2*, *Trp1*, *Ura3*.**

Mechanism: the host strain is auxotrophic (mutant, cannot make histidine/leucine/tryptophan/uracil). The vector carries the wild-type gene. Cells that take up the vector grow on medium lacking that nutrient; cells without the vector die. Selection is nutritional, not antibiotic.

**The shuttle vector map (slide 30)** — one vector, two hosts, with the parts split by function:

| Element | Role |
|---|---|
| `ampʳ`, `tetʳ` | Bacterial selection markers (used in *E. coli* to propagate and select the vector before yeast work) |
| `E.c. ori` | *E. coli* origin of replication — lets the plasmid replicate in bacteria |
| `ARS1` | **Autonomously Replicating Sequence** — yeast replication origin, lets the plasmid replicate in yeast |
| `CEN4` | **Centromere** sequence — gives the plasmid a centromere so it segregates like a chromosome during yeast cell division (low-copy, stable plasmid) |
| `URA3` | **Yeast selectable marker** — complements a *ura3* auxotroph |

The `ARS1 + CEN4 + URA3` combination is the yeast side; the `ampʳ/tetʳ + E.c. ori` combination is the bacterial side. A vector carrying both is a **shuttle vector**: built and amplified in *E. coli*, then functionally maintained in yeast. The auxotrophy logic is the yeast version of what ampicillin does for bacteria.

### 4. Auxotrophy Worked Example: *LEU2⁻*

- A ***LEU2⁻*** yeast is **leucine-negative** (leucine⁻): it **survives only in medium supplemented with leucine**.
- Diagram: the *leu2⁻* yeast cell shows **chromosomes with no *LEU2* gene**; its colonies grow only when **"Medium must contain leucine"**.

Selection logic: plate the transformed cells on **minimal medium without leucine**. Only cells that received a vector carrying *LEU2* can make leucine and form colonies. The leu2⁻ host on leucine-supplemented medium is the maintenance condition (the host strain must be kept on supplemented medium, since it cannot grow without it).

### 5. Preparing the DNA Materials — the Two-Host Pipeline (slide 32)

**Step 1: Amplify plasmid DNA in *E. coli*. Step 2: transfer plasmid DNA into *S. cerevisiae*.**

Full flow from the YEp13 diagram:
1. **Recombinant YEp13 molecules** — the mixture, including the **desired recombinant** and the **self-ligated vector** (vector closed with no insert, carrying `tetʳ`, `LEU2`, `ampʳ`).
2. **Transform *E. coli*** → **ampicillin medium** → **E. coli clones**. Growth on ampicillin reports the `ampʳ` marker; both recombinant and empty vector grow, so *E. coli* here is an amplification and propagation step, not the final selection.
3. **Purify DNA from several clones, identify the correct molecule** — the recombinant is picked out of the amplified pool.
4. **Transform yeast** → plate on **minimal medium – no leucine** → **yeast recombinant**. Only the yeast that received the *LEU2*-carrying recombinant grows, because the yeast host is leu2⁻ and the medium supplies no leucine.

The two selections are complementary: `ampʳ` in *E. coli* selects plasmid-bearing bacteria; leucine-free minimal medium selects *LEU2*-complemented yeast. Yeast growth on leucine-free medium is the proof the correct recombinant entered the yeast.

### 6. Methods for Gene Transfer in *S. cerevisiae*

**Method 1 — Spheroplast method (Chuyển gene qua tế bào trần):**
1. Yeast culture → **centrifuge**, treat with **zymolyase** → **broken cell wall** (the wall is enzymatically removed, leaving a **spheroplast**: plasma membrane only, no wall).
2. **PEG + plasmid DNA, 10 min** on the spheroplast (PEG promotes DNA uptake/membrane fusion).
3. Incubation at **37 °C**, then plating; colonies appear **after 4 days**.
4. **Max: ~10⁷ transformants/µg.**

Mechanism: removing the wall exposes the membrane, so DNA can reach the cell; PEG mediates the uptake. The price is that the spheroplast is fragile (no wall protection), and the yield is ~10⁷.

**Method 2 — Lithium method:**
- Introduced **in 1983**.
- **Cations Na⁺, K⁺, Rb⁺, Cs⁺, Li⁺ enhance gene transfer in *S. cerevisiae*.**
- ***S. cerevisiae* incubated with Li⁺, PEG and plasmid DNA → 42 °C, 5 min** (the heat-shock step, 5 min, is the entry pulse).
- **Factors:** **PEG**, **LiAc (lithium acetate)**, **log phase (OD₆₀₀ = 1.6)**.
- **Max: ~10⁷ transformants/µg.**

The three factors are what make LiAc transformation work: PEG (DNA aggregation and membrane interaction), lithium cation (permeabilizes the yeast cell wall/membrane), and cells at OD₆₀₀ 1.6 in log phase (the right physiological state).

**Method 3 — Electroporation:**
- **Voltage: 900 V**
- **Early log-phase: OD₆₀₀ = 0.3–1.0**

Notes on the yeast method comparison:
- Spheroplast and lithium methods give the same order of yield (~10⁷ transformants/µg); electroporation needs no wall-removal chemistry, only a salt-free cell suspension and 900 V.
- Yeast cell walls are the obstacle that bacteria do not have: zymolyase (spheroplast), lithium + PEG (lithium), or field permeabilization (electroporation) are the three ways around it.
- OD₆₀₀ numbers are the competency control point: LiAc uses denser log-phase cells (OD 1.6); electroporation uses earlier, less dense cells (OD 0.3–1.0).

---

## Conclusion

The lecture closes on two axes, both with the same two tasks:

**Gene transfer in bacteria**
- **Recall some contents in previous chapters** — the bacterial part reuses Ch 1 (extraction/purification), Ch 2 (PCR and primers), Ch 3 (vectors, MCS, ligation), Ch 4 (detection by hybridization). Chapter 6 is the point where those chapters are assembled into one working transformation.
- **Tips to succeed in gene transfer** — vector choice (copy number, host range, marker, size, compatibility), primer design (Tm, length, RE site, clamp), fidelity of polymerase, buffer/time/purity/methylation for cutting, vector:insert ratio and temperature/time for ligation, competency (CFU/µg), and the mutation set in the host strain.

**Gene transfer in yeast**
- **Compare to gene transfer in bacteria** — same skeleton (vector, insert, transfer, screen), different selection (auxotrophy vs antibiotic), different barrier (cell wall vs membrane), different vector parts (ARS1/CEN4 vs bacterial ORI), different transfer methods (zymolyase/PEG/LiAc/electroporation).
- **Tips to succeed in gene transfer** — choose a shuttle vector with the right yeast element (ARS1 alone for high-copy episome, ARS1+CEN4 for stability), match the auxotrophy marker to the host strain, use cells at the right OD, remove salts for electroporation, and plate on the correct minimal medium.

---

## Master Comparative Matrix — Bacteria vs Yeast

| Dimension | *E. coli* | *S. cerevisiae* |
|---|---|---|
| Cell type | Prokaryote | **Eukaryote** |
| Vector | Plasmid (pUC19) | Shuttle / YEp13-type; `ARS1` (replication), `CEN4` (centromere, stability) |
| Replication origin | Bacterial `ori` (sets copy number) | `ARS1` (yeast); `E.c. ori` for the bacterial side |
| Selection marker | Antibiotic resistance (`ampʳ`, `tetʳ`) | **Auxotrophy** (`His3`, `Leu2`, `Trp1`, `Ura3`) — antibiotic markers fail in yeast |
| Screening | Blue/white α-complementation (`LacZ` + X-gal), PCR, RE, sequencing | Auxotrophic complementation on minimal medium, PCR, RE, sequencing |
| Barrier to DNA | Cell membrane (Ca²⁺ / field) | **Cell wall** (zymolyase → spheroplast; LiAc + PEG; field) |
| Transfer methods | Heat shock (CaCl₂, 42 °C 30–45 s); electroporation | Spheroplast + PEG 10 min; LiAc + PEG, 42 °C 5 min; electroporation 900 V |
| Competency yield | Heat shock 10⁶–10⁸; electroporation 10⁸–10¹⁰ CFU/µg | ~10⁷ transformants/µg (spheroplast, lithium) |
| Host strain engineering | `endA`, `hsdR`, `recA`, `recBCD` (XL1-Blue, DH5α, Top10) | Auxotrophic strains (e.g. *leu2⁻*) |
| Cell state for competency | Log phase | LiAc: OD₆₀₀ 1.6; electroporation: OD₆₀₀ 0.3–1.0 |
| Colony readout time | Overnight | Spheroplast colonies **after 4 days** |

---

## High-Yield Exam Review & Active Recall

1. **List the five cloning steps and the technique mapped to each.** (Host/vector; vector+insert prep; recombinant creation; transfer; screening.)
2. **Why are natural plasmids not used as vectors?**
3. **Name the three key features of a plasmid vector** (ORI, MCS, selectable markers) and give the pUC19 MCS enzyme order.
4. **What is copy number, and what is the practical difference between high-copy and low-copy plasmid?**
5. **Explain plasmid incompatibility from the cell-cycle diagram.** Why does one daughter cell lose a plasmid?
6. **Design a PCR primer for cloning. What four features does the lecture require?** (Tm, length, RE recognition sequence, extra nucleotides.)
7. **Why must extra bases be added before the RE site in the primer?** Use the AccI/BamHI/BssHII cleavage table as evidence.
8. **Compare Taq and high-fidelity polymerase by error rate.** When does the choice matter?
9. **Cut by 2 REs vs cut by 1 RE — advantages and disadvantages of each.**
10. **What four variables affect restriction digestion?** (Buffer, reaction time, DNA purity, methylation.)
11. **What vector:insert ratio is used in ligation, and why?** What temperature and time are used?
12. **Why does blunt-end ligation work poorly compared with sticky-end ligation?**
13. **Define competency.** What numbers define standard and high-efficiency cells?
14. **What do `endA`, `hsdR`, `recA`/`recBCD` mutations do in an *E. coli* cloning strain?**
15. **Describe the CaCl₂ + heat-shock mechanism.** What is the role of Ca²⁺, and of the 42 °C 30–45 s pulse?
16. **Compare heat shock and electroporation** on efficacy, simplicity, and investment cost.
17. **Explain α-complementation.** Why does a white colony indicate a recombinant?
18. **Which of the three ligation products gives no colonies on Amp+X-gal, and why?**
19. **Why is antibiotic selection not used in yeast?** What is used instead, and which four markers?
20. **Read the yeast shuttle vector map:** which element gives replication in bacteria, which in yeast, which gives stable segregation, which selects?
21. **A *leu2⁻* strain with a *LEU2* vector: which medium selects transformants, and which medium maintains the host strain?**
22. **Name the three yeast transfer methods, their key reagent/condition, and their yield.**
23. **Why are salts removed (resuspension in sterile H₂O) before electroporation?**
24. **Which OD₆₀₀ is used for LiAc and which for yeast electroporation?**

**Related material:** [[Chapter 1 - Nucleic Acids Extraction and Purification]] · [[Chapter 2 - PCR and Electrophoresis]] · [[Chapter 3 - Vectors and Cloning]] · [[Chapter 4 - Blotting Methods]] · [[Chapter 5 - DNA Sequencing]] · [[Midterm Active Recall - Ch 1-4]]
