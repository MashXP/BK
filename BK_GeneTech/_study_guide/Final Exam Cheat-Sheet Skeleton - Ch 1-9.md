---
tags:
  - gene-tech
  - cheat-sheet
  - final
---

# Final Exam Cheat-Sheet Skeleton — Chapters 1–9

Outlines + comparison tables. One block per chapter, Ch 9 → Ch 1.

---

## Chapter 9 — Nucleic Acid-Based Detection

1. **Traditional methods** — agar plate (since 1883, selective media, colony readout); Gram staining (1884). Gram steps: fix → crystal violet → lugol → decolorize → safranin/fuchsin. Gram+ = purple (thick peptidoglycan retains CV–lugol), Gram− = pink.
2. **Nucleic-acid principle** — detect target by its DNA/RNA; "we detect its genetic signature." Every target has a characteristic sequence.
3. **Three groups** — hybridization (probe binds), amplification (copy), sequencing (read bases).
4. **Six advantages** — sensitivity, specificity, rapid, unculturable organisms, mutations, closely related organisms. **Three limitations** — PCR inhibitors, RNA unstable, live-vs-dead indistinguishable.
5. **Phage lytic cycle** — attachment → entry + host DNA degradation → synthesis → assembly → release. Assembly: head, tails, tail fibers.
6. **Phage fluorescence** — insert *GFP*, delete lytic enzyme; fluorescence microscope; rapid, high cost.
7. **Phage bioluminescence** — quorum sensing; phage carries *luxI* (AIHL synthase: SAM + ACP → OHHL); bioreporter *luxR* → P_L → *luxCDABE* → light.
8. **Phage colorimetric** — *beta-galactosidase* / cytochrome c peroxidase; colour change in tube.

### Detection groups

| Group | Examples | Principle |
| --- | --- | --- |
| Hybridization | Southern, Northern, FISH, DNA probe | Complementary probe binds target |
| Amplification | PCR, RT-PCR, qPCR, multiplex, LAMP | Amplify target DNA/RNA |
| Sequencing | Sanger, NGS | Determine exact nucleotide order |

### Phage methods

| Method | Signal | Construction | Read | Cost |
| --- | --- | --- | --- | --- |
| Fluorescence | Green glow | *GFP* in, lytic enzyme out | Fluorescence microscope | High |
| Bioluminescence | Light | *luxI* phage + bioreporter | Quorum luminescence | Phage + cell |
| Colorimetric | Colour | *lacZ* / CCP enzyme | Tube colour change | Visual |

---

## Chapter 8 — Recombinant Proteins

1. **Recombinant protein** — recombinant gene expressed in a compatible host; why: host = cheap scalable factory vs scarce natural source.
2. **Expression hosts** — see table.
3. **Expression vector vs cloning vector** — adds promoter, RBS/Shine-Dalgarno, terminator (± tag, inducer).
4. **Induction** — IPTG/lactose or T7 trigger; *lacI* repressor blocks leaky basal expression.
5. **Affinity tags** — His → Ni²⁺/Co²⁺; GST → glutathione; flag → anti-flag. Removed by protease site.
6. **Downstream** — induction → lyse → affinity chromatography → tag cleavage → polish → verify.

### Expression hosts

| Host | Speed/cost | Glycosylation | Folding/S-S | Use |
| --- | --- | --- | --- | --- |
| *E. coli* | Fast, cheap | None | Limited S-S | Simple proteins |
| Yeast/plants | Moderate | Yes, non-human | Good | Glycoproteins |
| CHO/animal | Slow, costly | Human-like | Human-like | Therapeutic Ab |

---

## Chapter 7 — Gene Transfer in Plants & Animals

**Part 1 — Plants**
1. **Natural agent** — *Agrobacterium tumefaciens*, crown gall; wound trigger. Zaenen 1974: tumour factor = plasmid; callus grows without phytohormones after carbenicillin → heritable.
2. **Ti plasmid (~200 kb)** — T-DNA (15–30 kb, oncogenes) + virulence + host specificity. Integrated T-DNA → cell division + opines. LB/RB borders.
3. **Binary vector** — Plasmid A (~170 kb, vir) + Plasmid B (~20 kb, T-DNA + RE site). Gene → T-DNA → *A. tumefaciens* with T-DNA deleted → infect.
4. **Infection 5 steps** — colonize wound → VirA/VirG → VirD2/VirF complex → VirB transfer → integrate.
5. **Limitation** — dicots only → physical methods for monocots.
6. **Screening** — selection (marker + drug/herbicide) vs reporter (GUS blue, GFP UV, LUC light). Ladder: PCR/Southern → qRT-PCR/Northern → Western/ELISA.

**Part 2 — Animals**
7. **Viral (most efficient)** — retrovirus vector (psi+) + packaging construct (psi−, *gag pol env*); packaging cells supply Gag/Pol/Env in *trans*; virions infect, integrate.
8. **Physical** — microinjection into **male pronucleus** of zygote; electroporation; gene gun.
9. **Genome editing** — new generation.

### Plant transfer methods

| Method | Idea | Advantage | Limitation |
| --- | --- | --- | --- |
| *Agrobacterium* | Biological T-DNA | Efficient, stable | Dicots only |
| Gene gun | Gold/tungsten particles | Broad host range | Random insertion, damage |
| Electroporation | Electric pores | Direct delivery | Needs protoplasts |
| Microinjection | Needle into nucleus | Very precise | Low throughput |

### Plants vs animals

| Dimension | Plants | Animals |
| --- | --- | --- |
| Natural agent | *Agrobacterium* Ti/T-DNA | Retrovirus |
| Vector format | Binary A+B | psi+ vector + psi− packaging |
| Delivery | *vir* proteins | Gag/Pol/Env in *trans* |
| Target for whole organism | Callus → shoots → plant | Zygote (male pronucleus) |
| Selection | Antibiotic/herbicide marker | Marker + reporter |

---

## Chapter 6 — Gene Transfer in Microorganisms

**Skeleton:** 5 steps — host/vector → prep insert → recombinant → transfer → screen.

**Part 1 — Bacteria (*E. coli*)**
1. **Plasmid vector** — pUC19: **ORI**, **MCS** (EcoRI·SmaI·BamHI·SalI·PstI·HindIII), **Ampʳ** + **LacZ**.
2. **Selection criteria** — copy number, host range, antibiotic, size, compatibility.
3. **Prep insert** — PCR; primer needs Tm, length, **RE site + ≥4-base clamp**. High-fidelity over Taq for exact clones.
4. **Cut + ligate** — 1 RE vs 2 RE (table). Ligation **1:3**, 16 °C O.N.; sticky ≫ blunt.
5. **Competent cells** — CFU/µg (10⁵→10⁹). Mutations *endA*, *hsdR*, *recA/recBCD*. Strains XL1-Blue, DH5α, Top10.
6. **Transfer** — CaCl₂ heat shock 42 °C 30–45 s; electroporation salt-free.
7. **Screening** — blue/white α-complementation (white = insert). Confirm: colony PCR → RE → sequencing.

**Part 2 — Yeast (*S. cerevisiae*)**
8. **Selection** — antibiotics fail → **auxotrophy** *His3, Leu2, Trp1, Ura3*.
9. **Shuttle vector** — *ampʳ/tetʳ* + *E.c. ori* (bacterial); **ARS1** + **CEN4** + **URA3** (yeast).
10. **Transfer** — spheroplast (zymolyase+PEG); lithium (LiAc+PEG, OD 1.6); electroporation (900 V, OD 0.3–1.0).

### 1 RE vs 2 RE digestion

| | 1 enzyme | 2 enzymes |
| --- | --- | --- |
| Orientation | No control | Directional |
| Self-ligation | Yes (false +) | No |
| Cost | Single buffer | Two buffers/sequential |

### Heat shock vs electroporation

| | Heat shock (Ca²⁺) | Electroporation |
| --- | --- | --- |
| Efficacy | 10⁶–10⁸ CFU/µg | 10⁸–10¹⁰ CFU/µg |
| Simplicity | Storable, water bath | Salt-free, immediate, cuvette |
| Cost | Low | High |

### Bacteria vs yeast

| Dimension | *E. coli* | *S. cerevisiae* |
| --- | --- | --- |
| Cell type | Prokaryote | Eukaryote |
| Selection | Antibiotic (Ampʳ) | Auxotrophy (Leu2, Ura3…) |
| Barrier | Membrane | Cell wall |
| Vector origin | Bacterial ori | ARS1 (+CEN4) |
| Transfer | Heat shock / electroporation | Zymolyase / LiAc / 900 V |
| Yield | 10⁶–10¹⁰ | ~10⁷ |

---

## Chapter 5 — DNA Sequencing

1. **Definition** — exact A/T/C/G order. Challenges: homogeneity + genome scale.
2. **Maxam-Gilbert (1977)** — chemical cleavage of end-labelled DNA, piperidine, PAGE, 1-nt res. Toxic, not automatable.

| Tube | Reagent | Logic | Result base |
| --- | --- | --- | --- |
| G | DMS | G **and** A+G | **G** |
| A+G | Formic acid | A+G only, **not** G | **A** |
| C+T | Hydrazine | C+T only, **not** C | **T** |
| C | Hydrazine + high NaCl | C **and** C+T | **C** |
3. **Classical Sanger (1977)** — ddNTP chain termination (no 3'-OH), 4 tubes, radioactive, PAGE. Read bottom→top = new strand.
4. **Automated Sanger** — fluorescent dye-terminators, capillary, laser, Phred Q30 = 99.9%. 700–900 nt. Primer walking / shotgun for longer.
5. **NGS** — massively parallel. See table.

### Sequencing generations

| | Maxam-Gilbert | Sanger (auto) | NGS |
| --- | --- | --- | --- |
| Era | 1977 | 1990s | 2005+ |
| Principle | Chemical cleavage | ddNTP termination | Parallel synthesis |
| Read length | 200–300 nt | 700–900 nt | 150 bp–2 Mb |
| Throughput | Low | Low | Massive |
| Cost/bp | High | Medium | Very low |

### NGS platforms

| Platform | Principle | Read | Note |
| --- | --- | --- | --- |
| Illumina SBS | Reversible dye-terminators | 2×150 bp | >80% market |
| Ion Torrent | H⁺/pH ISFET | 200–400 bp | No optics |
| Nanopore | Ionic current | 10–50 kb | MinION, native |
| PacBio SMRT | ZMW + CCS | 15–20 kb HiFi | >99.9% |

---

## Chapter 4 — Blotting Methods

1. **Principle** — gel separate → transfer to membrane → probe (nucleic acid/antibody). Hybridization = Watson-Crick; labels ³²P/³⁵S/³H, fluorophore, DIG/biotin.
2. **Southern (1975, DNA)** — RE digest → gel → alkaline denature + capillary → fix → hybridize → wash → autoradiography. Uses: mapping, variants, RFLP, transgene.
3. **Northern (1977, RNA)** — denaturing gel (formaldehyde/glyoxal, not NaOH) → +nylon → UV fix → hybridize. Uses: expression, splicing, viral load. 28S:18S ≥ 2.0.
4. **In situ / colony-plaque** — membrane lift, lysis, fix, hybridize, align master plate, pick clone. FISH: fluorophore probes, karyotyping.
5. **T4ccp biosensor** — CCP reporter; in vivo recombination; plaque hybridization isolates <0.1% recombinant.

### Southern vs Northern vs PCR

| | Blot (S/N) | PCR | qPCR |
| --- | --- | --- | --- |
| Input | µg | pg–ng | pg–ng |
| Sequence info | Probe only | Primers both ends | Primers + probe |
| Large variants | Excellent | Poor | Poor |
| Time | 2–4 d | 2–4 h | 1–2 h |
| Quantification | Semi | None | >7 logs |

### Blotting techniques matrix

| Technique | Target | Matrix | Membrane | Detection |
| --- | --- | --- | --- | --- |
| Southern | DNA | Agarose + RE | Nitrocellulose/nylon | Probe |
| Northern | RNA | Denaturing agarose | +Nylon | Probe |
| Western | Protein | SDS-PAGE | PVDF/nitrocellulose | Antibodies |
| Colony/plaque | DNA | In situ plate | Nitro/nylon | Probe |
| FISH | DNA/RNA | Intact cells | Slide | Fluorophore |

---

## Chapter 3 — Vectors and Cloning

1. **Clone/cloning** — identical material; technique. Levels: molecular, cellular, organismal (SCNT).
2. **Four components** — vector, enzymes (RE+ligase), recombinant DNA, host.
3. **Four vector features** — `ori`, marker, MCS, small size.
4. **Cloning vs expression vector** — expression adds promoter/RBS/terminator.
5. **Plasmid generations** — see table.
6. **Blue-white** — lacZα complementation + X-Gal; insert → white.
7. **pET** — T7 promoter, lacO/lacI, His-tag, enterokinase, T7 terminator.
8. **λ** — cos ends, 38–52 kb window, insert 9–23 kb. **YAC** — TEL/CEN/ARS, 100 kb–1 Mb.
9. **Enzymes** — RE Type II (Mg²⁺, palindromic, (1/4)ⁿ); ligase E. coli NAD⁺ sticky / T4 ATP sticky+blunt.
10. **Pipeline** — select → prepare → cut+ligate → deliver → screen. CIP blocks self-ligation; 16 °C O.N., 1:3–1:5. **TA cloning** — Taq 3'-A + T-vector 3'-T.

### Plasmid vector generations

| | pSC101 | pBR322 | pUC19 |
| --- | --- | --- | --- |
| Year | 1973 | 1977 | 1982 |
| Size | ~9 kb | 4361 bp | ~2.68 kb |
| Copy # | 1–5 | 15–20 | 500+ |
| Marker | Tetʳ | Tetʳ+Ampʳ | Ampʳ |
| Sites | Single EcoRI | Individual RE | MCS |
| Screen | Antibiotic | Insertional inact. | Blue-white |

### Cloning vs expression vector

| | Cloning | Expression |
| --- | --- | --- |
| Goal | Maintain/amplify DNA | Produce protein |
| Elements | ori, marker, MCS | + promoter, RBS, terminator |
| Examples | pUC19, pBR322 | pET, pGEX |

---

## Chapter 2 — PCR and Electrophoresis

1. **In vivo vs in vitro** — helicase/SSB/primase/pol/ligase → thermal cycling + primers.
2. **Three stages** — denature 92–96, anneal 45–55 (T_m−5), extend 72. N₀×2ⁿ, 25–35 cycles.
3. **Five components** — polymerase, template, primers, dNTPs (200 µM), buffer (Mg²⁺ 1.5–2.5 mM, KCl).
4. **Primer design** — 20–30 nt, 40–60% GC, T_m 55–65, ΔT_m ≤2–5; Wallace 2(A+T)+4(G+C).
5. **Specialized** — multiplex, nested, RT-PCR, qPCR.
6. **qPCR chemistry** — SYBR (intercalate, melt curve) vs TaqMan (reporter/quencher, exonuclease). C_t ∝ log N₀; E = 10^(−1/slope)−1.
7. **Electrophoresis** — runs to red; μ ∝ 1/log(bp); 0.7–1% vs 1.5–2%; TAE prep / TBE <1 kb; EtBr/GelRed under UV.

### Polymerases

| Enzyme | Source | Proofread | Error | Ends |
| --- | --- | --- | --- | --- |
| Klenow | *E. coli* | No | — | Heat-labile |
| Taq | *T. aquaticus* | No | 10⁻⁴–10⁻⁵ | 3'-A |
| Pfu | *P. furiosus* | Yes | 10⁻⁶–10⁻⁷ | Blunt |
| Hot-start | Taq + blocker | — | — | Activates >60 °C |

### SYBR vs TaqMan

| | SYBR Green | TaqMan |
| --- | --- | --- |
| Signal | Intercalates dsDNA | Reporter/quencher FRET |
| Specificity | Any dsDNA | Sequence-specific |
| Multiplex | No | Yes (multi-dye) |
| Control | Melt curve | None needed |
| Cost | Cheap | Higher |

---

## Chapter 1 — Nucleic Acids Extraction and Purification

1. **Four stages** — lysis → phase separation → washing → elution/precipitation.
2. **Barriers** — animal bilayer; plant wall; bacteria peptidoglycan; eukaryote nuclear membrane.
3. **Lysis reagents** — SDS (detergent), Tris (pH 8), EDTA (chelates Mg²⁺/Ca²⁺), phenol-chloroform (insolubilise protein).
4. **Phenol-chloroform layers** — aqueous (DNA) / interphase (protein) / organic; collect aqueous.
5. **Precipitation** — cations neutralise; alcohol lowers dielectric; 70% EtOH wash. Resuspend water/TE.
6. **Proteinase K** — serine protease, active with SDS/EDTA 50–65 °C.
7. **Silica binding** — chaotrope + pH ≤7; cation bridge; elute low salt + alkaline.
8. **Magnetic beads** — Fe₃O₄ + silica; automatable, shear-free.
9. **Quantification** — A = εcl; dsDNA ×50, RNA ×40, ssDNA ×33. 260 bases / 280 Trp-Tyr / 230 salts. Purity DNA 1.8, RNA 2.0.
10. **Alkaline lysis** — Sol I/II/III; plasmid renatures, genomic precipitates.

### Extraction methods

| Method | Yield | Time | Purity | Hazard |
| --- | --- | --- | --- | --- |
| Phenol-chloroform | 900–1000 ng | 2–4 h | High | Toxic |
| Proteinase K | 700–800 ng | 2 h | Very high | Safe, costly |
| Silica column | 100–400 ng | 30–45 min | Good | Safe |
| Magnetic bead | — | Automated | High | Safe |