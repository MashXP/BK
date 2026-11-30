# Chapter 7: Gene Transfer in Plants and Animals

## Course Outline & Syllabus Context
- **Course**: Gene Technology (Công nghệ gen)
- **Chapter**: Chapter 7 — Gene transfer in plants and animals
- **Source**: `_pdf/Chapter 7 - Gene Transfer in Plants and Animals.pdf` (22 slides, OISP)
- **Related Course Modules**:
  - [[Chapter 3 - Vectors and Cloning]] (vector architecture, MCS, selectable markers)
  - [[Chapter 5 - DNA Sequencing]]
  - [[Chapter 6 - Gene Transfer in Microorganisms]] (the same 5-step cloning pipeline in bacteria and yeast — Part 2 of this chapter continues that pattern with a plant/animal host)

---

## Chapter 7 Table of Contents
1. **Part 1 — Gene transfer in plants**
   - I. Introduction: crown gall disease, *Agrobacterium tumefaciens*, the Zaenen et al. (1974) callus experiment
   - II. The Ti plasmid: T-DNA (15–30 kb), virulence region, host specificity region, integration → rapid cell division + opines
   - III. Methods for gene transfer: the size problem and the **binary vector strategy** (Plasmid A ~170 kb / Plasmid B ~20 kb)
   - IV. The infection mechanism — 5 steps (phenolic signals, VirA/VirG, VirD2/VirF, VirB, integration)
   - V. Limitation of *A. tumefaciens* (dicots)
   - VI. Direct gene transfer: gene gun / biolistics, electroporation, microinjection
   - VII. Comparative summary of the four plant methods
   - VIII. Screening: selectable markers (drug + herbicide), reporter genes (GUS, GFP, LUC), PCR/Southern/Northern/Western
2. **Part 2 — Gene transfer in animals**
   - (A) Viral-mediated methods (most efficient): retrovirus vector, packaging construct, packaging cells (Gag/Pol/Env), virion production, gene delivery
   - (B) Physical methods: microinjection into fertilized eggs (male pronucleus), electroporation, biolistic gene gun
   - (C) New generation — genome editing
3. **III. GMOs, GMCs, GMMs, GMAs** — seminar
4. **Master Comparative Matrix** — plants vs animals
5. **High-Yield Exam Review & Active Recall Questions**

---

## Part 1: Gene Transfer in Plants

### I. Introduction — Crown Gall Disease

**The disease.** Crown gall is a plant disease visible as tumour-like growths (galls) on stems, roots, and at the soil line. The lecture opens with photos of the gall tissue: a rough, woody, knot-like mass growing where the stem meets the root, and galls forming on the stem between leaves.

**The causal chain (diagram, slide 4):**

```
Healthy plant
   ↓
Wound in stem  →  Bacteria invade the wound  (Agrobacterium)
   ↓
Rapid cell division → crown gall
   ↓
Gall visible at the base of the plant, at the soil line
```

- **Wounding is the trigger.** The bacteria enter through a wound in the stem; intact tissue is not the entry route.
- **The agent is *Agrobacterium tumefaciens*** — a soil bacterium.
- **The symptom is uncontrolled cell division** at the infection site, producing the gall.

**Why this is the basis of plant genetic engineering:** the bacterium is a natural gene-transfer agent. What it does to the plant — insert a piece of DNA that reprograms cell division — is exactly the operation a genetic engineer wants to perform, with the disease-causing part removed and a useful gene put in its place.

### Infection Process — The Experiment That Identified the Agent

**Zaenen et al. (1974): the tumour-inducing factor is a plasmid from *A. tumefaciens*, ~200 kb.**

The classic tissue-culture experiment (slide 5) establishes that the transformation is heritable in the plant cell, not a lasting effect of the bacterium:

1. **Wound infected with soil bacterium *A. tumefaciens*** → the plant develops a **crown gall**.
2. **Excise tissue from the crown gall** → take a piece of the gall.
3. **Carbenicillin in the medium kills *Agrobacterium*** → the antibiotic removes the bacterium from the culture.
4. **Tissue continues to grow as callus in culture in the absence of added phytohormones.**

**The decisive logic:** after the bacterium is killed and removed, the plant tissue still grows autonomously without added phytohormones. The transformed state must therefore have been permanently acquired by the plant cells themselves — the tumour trait is maintained in plant tissue culture with no bacterium present and no hormones supplied. This is the evidence that a stable genetic change (DNA) was delivered into the plant cell, and it is what made the Ti plasmid the natural plant vector.

**Terminology introduced here:**
- **Crown gall** — the tumour growth caused by *A. tumefaciens* infection.
- **Callus** — undifferentiated mass of plant tissue that grows in culture; the excised gall tissue is maintained as callus.
- **Phytohormones** — plant hormones. Normal plant tissue in culture needs them added; transformed tissue does not.
- **Carbenicillin** — the β-lactam antibiotic used in the medium to kill *Agrobacterium* and clear the culture of the bacterium.

---

### II. The Ti Plasmid and T-DNA

**The Ti plasmid is the tumour-inducing plasmid (~200 kb).** Slide 6 maps it into three regions:

```
Ti plasmid (circular, ~200 kb)
├── T-DNA (oncogenes)        — red arc      → 15–30 kb
├── Virulence region         — black arc    → transfer machinery
└── Host specificity region  — black arc    → which plants it can infect
```

**T-DNA: 15–30 kb.** The T-DNA (transfer DNA) is the segment that actually leaves the bacterium and enters the plant. It carries the **oncogenes** — the genes that reprogram the plant cell.

**What the T-DNA does once inside the plant (the bottom of slide 6):**

```
Ti plasmid  --Recombination-->  Integrated T-DNA in plant chromosomal DNA
                                         ↓
                              Rapid cell division   +   Synthesis of opines
```

Two consequences of the integrated T-DNA:
1. **Rapid cell division** — the gall.
2. **Synthesis of opines** — the plant cell starts producing opine sugars, a food source for the bacterium.

The recombination is a site-specific integration into the plant chromosome: the T-DNA becomes a permanent part of the plant genome. That permanence is what the callus experiment (Section I) proved, and what makes the system usable for stable transformation.

**Key sizes to remember:**

| Element | Size |
|---|---|
| Ti plasmid | ~200 kb |
| T-DNA | 15–30 kb |
| Plasmid A (helper, after binary split) | ~170 kb |
| Plasmid B (T-DNA vector, after binary split) | ~20 kb |

### III. Methods for Gene Transfer

**Method 1: Gene transfer by Ti-plasmid.** The lecture raises the objection **Ti-plasmid — large size??** A ~200 kb plasmid is impractical to manipulate in the lab. The answer: **use a binary vector strategy**.

**The binary vector strategy (slide 8) — split the Ti plasmid into two plasmids:**

```
Plasmid A (~170 kb)  : Virulence region + Host specificity region
Plasmid B (~20 kb)   : T-DNA + Unique restriction site
```

- **Plasmid A (helper plasmid)** keeps the *vir* region and the host specificity region — the machinery that moves DNA into the plant. It carries no T-DNA.
- **Plasmid B (the shuttle/T-DNA vector)** is small (~20 kb), carries the T-DNA, and has a **unique restriction site** — the engineering site where the target gene is inserted.
- Splitting solves the size problem: the small plasmid is easy to modify in *E. coli*; the functions of the large plasmid are supplied in *trans* by the helper.

**The engineered transfer sequence (slide 9):**

1. **Transfer the target gene to the T-DNA region** (insert the gene of interest into the unique site inside T-DNA on plasmid B).
2. **Transfer to *A. tumefaciens*** (containing a Ti plasmid with the **T-DNA deleted**) — disarmed strain, so the native oncogenes cannot cause the gall.
3. **Infect plant cells** — the bacterium delivers the engineered T-DNA into the plant genome.

The deletion of the native T-DNA from the Ti plasmid is what turns a pathogen into a vehicle: the oncogenes are removed, and the T-DNA region becomes the cargo bay for the target gene.

### IV. The Infection Mechanism — 5 Steps

Slide 10 (Mehrotra, S. & Goyal, V. *Appl Biochem Biotechnol* (2012) 168: 1953) gives the full mechanism at the cell interface:

| Step | Event | Players named |
|---|---|---|
| 1 | **Bacterial colonization** — bacteria colonize the **wounded plant cell** | Plant phenolic signals |
| 2 | **Induction of bacterial virulence system** | VirA, VirG |
| 3 | **Generation of T-DNA transfer complex** | VirD2, VirF, T-DNA |
| 4 | **Transfer of T-DNA** into the plant cell (through the membrane) | VirB |
| 5 | **Integration of T-DNA into the plant genome** — *Inserted T-DNA* in the nucleus | — |

**Reading the diagram:**
- The **Ti Plasmid** inside *Agrobacterium* shows the **Vir region**, the **T-DNA** (labelled **LB** = left border, **RB** = right border), so the T-DNA is bounded by the two border sequences.
- **Plant phenolic signals** released by the wounded cell are the trigger. They are sensed by **VirA / VirG**, which switch on the virulence system — virulence genes are inducible by wound phenolics, not constitutive.
- **VirD2** and **VirF** act on the T-DNA to generate the **T-DNA transfer complex** (a T-DNA strand with protein attached — the transfer-competent form).
- **VirB** is the membrane channel: the T-DNA complex passes through the plant cell membrane into the **cytoplasm**, then moves to the **nucleus**.
- Inside the nucleus the T-DNA becomes the **inserted T-DNA** integrated in the plant genome.

**Wounding is a requirement at the molecular level, not just at the tissue level:** phenolic signals from wounded tissue are the inducer of the vir system. A plant with no wound provides no inducer, so no T-DNA transfer.

---

### V. Limitation of Using *A. tumefaciens*

- **Advantages**: **high efficiency, stable integration**.
- **Limitation**: **normally used for dicots**.
- → therefore **other methods** are needed.

The host range of *A. tumefaciens* is the reason the host specificity region matters: the natural infection is efficient in dicot species, so monocots (the grasses — rice, maize, wheat) are the gap that physical methods fill.

### VI. Method 2: Direct Gene Transfer

#### A. Gene Gun / Biolistic Transformation

- **Microparticles (gold / tungsten) coated with DNA are shot into plant tissues.**
- **Suitable for monocots (rice, maize, wheat) and difficult-to-transform species.**
- **Pros**: works on many species.
- **Cons**: **random insertion**, can cause **tissue damage**.

**The device (diagram, slide 12):**

```
gene gun barrel
   ↓  (particles fired down the barrel)
plastic disc with DNA-coated gold particles
   ↓
disc stopped by screen
   ↓
DNA-coated gold particles spray downward
   ↓
target plant cells
```

The screen is what makes the system work: the particles accelerate past it, the carrier disc is stopped, and the free DNA-coated gold particles scatter onto the target cells. No bacterium, no *vir* genes, no phenotype induction — DNA delivery is purely mechanical.

#### B. Electroporation

- **Apply high-voltage pulses to create pores in the cell membrane.**
- **DNA enters through temporary pores.**
- **Typically used for:**
  - **Protoplasts** (plant cells without walls)
  - **Chloroplast transformation**

The cell wall blocks the electric field effect, so protoplasts (wall-removed cells) are the substrate. Chloroplast transformation is a special case: DNA goes to the plastid, not the nucleus.

#### C. Microinjection

- **DNA is injected directly into the nucleus using a fine needle.**
- **Is often performed on protoplasts.**
- **High precision but technically difficult.**

### VII. Comparative Summary of Plant Methods (slide 14)

| Method | Main idea | Major advantage | Major limitation |
|---|---|---|---|
| ***Agrobacterium*** | Biological DNA transfer | Efficient stable transformation | Host/tissue dependence |
| **Gene gun** | Shoot DNA-coated particles | Broad applicability | Tissue damage / random integration |
| **Electroporation** | Electrical pores | Efficient direct delivery | Requires suitable cells |
| **Microinjection** | Inject one cell directly | Very precise | Extremely low throughput |

The pattern: biological delivery is the most efficient and gives stable integration, but is host-limited. Physical methods widen the host range, at the cost of random insertion (gene gun), dependence on wall-free cells (electroporation), and throughput (microinjection).

### VIII. Screening — Selectable Marker-Based Selection

**1. Selectable Marker–Based Screening (Selection System):**

- The **marker gene is inserted along with the gene of interest**.
- **Plant tissues are placed on medium containing antibiotic, or herbicide.**
- **Only transformed cells survive.**

**The transformation-to-plant pipeline (slide 15 diagram):**

```
Plant cell suspension  →  Inoculate with recombinant A. tumefaciens
   ↓
Plant cell + Bacterium
   ↓
Plate onto solid medium
   ↓
Transformed callus   (colonies on plate)
   ↓
Transfer to medium with different growth hormone balance
   ↓
Shoots form
   ↓
Plant into soil
   ↓
Transformed plant
```

Two hormone regimes, not one: the first medium selects (antibiotic/herbicide) and maintains callus; the second has a **different growth hormone balance** that drives shoot formation. Hormone balance controls the organogenesis direction — that is the regeneration step, after selection.

**Marker table (slide 15):**

**Drug resistance markers**

| Marker | Selection agent |
|---|---|
| *aad* (preferred for **chloroplast transformation**) | Trimethoprim, streptomycin, spectinomycin, sulfonamides |
| *ble* | Bleomycin |
| *dhfr* | Methotrexate |
| *hpt* | Hygromycin |
| *nptII* and *aphII* | Kanamycin, neomycin, G418 |
| *gat* | Gentamicin |

**Herbicide resistance markers**

| Marker | Selection agent |
|---|---|
| *bar* and *pat* | Phosphinothricin (bialaphos, glufosinate ammonium, Basta) |
| *csr1-1* | Chlorsulfuron |
| *dhps (sul)* | Sulfonamides (Asualam) |
| *epsP* | Glyphosate |

**Reading the marker logic:**
- The marker gene goes on the **same T-DNA** as the gene of interest, so surviving selection implies the target gene is present.
- **Antibiotic markers** (kanamycin, hygromycin, G418, gentamicin, bleomycin) and **herbicide markers** (glyphosate, glufosinate/Basta, chlorsulfuron, sulfonamides) are both usable — the choice depends on the agent available and the species.
- *aad* is flagged as **preferred for chloroplast transformation**, which pairs with the electroporation use case: chloroplast genomes select with spectinomycin/trimethoprim, and chloroplast transformation is not nuclear integration.
- *nptII* (kanamycin/neomycin/G418) is the most common nuclear marker.

---

### IX. Screening — Reporter Gene–Based (Visual Screening)

**2. Reporter gene–based screening (visual screening).** The reporter gene is **fused with the gene of interest or promoter**. If the transformation is successful, the tissues:

| Reporter | Readout |
|---|---|
| ***GUS*** (β-glucuronidase) | **Turn blue** |
| ***GFP*** (Green Fluorescent Protein) | **Glow under UV** |
| ***LUC*** (Luciferase) | **Emit light** |

Contrast with the selection system: **selection kills the non-transformed** (antibiotic/herbicide survival is the filter); **reporter screening makes the transformed visible** (colour, fluorescence, luminescence). A reporter fused to a promoter also reports *where and when* the gene is active, not just that the DNA is present.

**3. Other approaches:**
- **PCR** — presence of the transgene in the genome.
- **Southern Blotting** — the transgene integrated in the plant genome (and its copy number/structure). Links to [[Chapter 4 - Blotting Methods]].
- **qRT-PCR / Northern Blot** — checks whether the transgene is being **expressed at RNA level**.
- **Western Blot / ELISA** — detects **transgene protein expression**.

The four levels form the verification ladder: DNA present (PCR, Southern) → RNA made (qRT-PCR, Northern) → protein made (Western, ELISA).

---

## Part 2: Gene Transfer in Animals

### A. Viral-Mediated Methods (Most Efficient)

**Vector and insert design:** the vector contains the genetic material from a **retrovirus** but is modified to be **replication-defective**.

The construct layout (slide 18 diagram):

```
Retrovirus vector :  LTR — [ Gene of interest ] — LTR      (labelled psi+)
Packaging construct: LTR — [ gag  pol  env ] — LTR        (labelled psi−)
```

- The **vector** carries the gene of interest flanked by **LTR** (long terminal repeat) sequences, which drive packaging and integration.
- The **packaging construct** carries the viral genes **gag, pol, env** — separated from the vector, so the two RNAs are packaged into separate particles.

**Packaging cells:** the vector is introduced into "packaging cells," which provide the necessary viral proteins (**gag, pol, and env**) to create new retroviral particles.

**Virion production:** these infectious particles **bud off from the packaging cell** and are **collected from the culture medium**.

**Gene delivery:** the collected virions are then used to **infect the target cells**.

**The 4-step flow (diagram, slide 18):**

```
1. Transduction of retrovirus vector  → into Packaging cell (gag, pol, env)
2. Formation of retrovirus particles  → Recombinant virus particles
3. Infection of target cells
4. Integration into host DNA          → Gene product
```

The separation is the safety design: the vector lacks *gag/pol/env*, the packaging construct lacks the LTR-flanked gene of interest, so no single RNA species can be packaged in *cis* as a complete replication-competent virus. The particle produced carries the gene of interest, and it cannot make more virus.

### Packaging Cells (slide 19)

**Definition:** **Packaging cells are specially engineered cell lines that provide the viral proteins needed to produce viral particles, but without producing any infectious virus on their own.** They supply the essential viral genes in *trans*.

| Viral Protein | Type / Functions |
|---|---|
| **Gag** | Structural proteins |
| **Pol** | Enzymes (reverse transcriptase, integrase, protease) |
| **Env** | Envelope proteins (for viral entry) |

Mapping the function to the design: **Gag** builds the particle, **Pol** provides reverse transcriptase (RNA→DNA), integrase (insertion into host DNA) and protease (particle maturation), **Env** gives the envelope that lets the particle enter the target cell. The target cell then gets a DNA copy of the vector RNA, integrated into its genome — the same stable-integration logic as T-DNA in plants.

### B. Physical Methods

**Microinjection: direct injection of DNA into fertilized eggs (zygotes).**

The diagram (slide 20, "Transgene Microinjection") shows the apparatus precisely:

```
Holding pipette  ←  Fertilized egg  →  Injecting pipette into the Male pronucleus
                                            Transgene (ranged DNA being injected)
```

- The egg is held by the **holding pipette**.
- The injecting needle penetrates the egg and delivers the **transgene** into the **male pronucleus** — the fertilized egg has a male pronucleus before the pronuclei fuse, so injecting DNA there puts the transgene where the genome will form.
- Injecting the zygote (not a somatic cell) is what makes the whole animal transgenic: every cell derived from that zygote can carry the transgene.

**Electroporation:** electric pulses open pores in cell membranes, allowing DNA to enter.

**Biolistic gene gun:** more common in plants, but also used experimentally in animals.

---

### C. New Generation — Genome Editing

The lecture lists **"(C) New Generation – Genome Editing"** as a heading with no content on the slide. It marks the third generation of animal gene transfer beyond viral and physical methods.

### III. GMOs, GMCs, GMMs, GMAs — Seminar

The final slide is a **seminar** assignment on the four categories:
- **GMOs** — genetically modified organisms
- **GMCs** — genetically modified cells
- **GMMs** — genetically modified microorganisms
- **GMAs** — genetically modified animals

The chapter supplies the methods; the seminar is where the categories are worked out. Chapter 6 covers GMMs (bacteria, yeast), Part 1 covers plants, Part 2 covers animals.

---

## Master Comparative Matrix — Plants vs Animals

| Dimension | Plants (Part 1) | Animals (Part 2) |
|---|---|---|
| Natural DNA-transfer agent | *Agrobacterium tumefaciens* (Ti plasmid, T-DNA) | Retrovirus (LTR-flanked vector) |
| Vector format | Binary vector: helper Plasmid A (~170 kb) + T-DNA Plasmid B (~20 kb) | Replication-defective retrovirus vector (psi+) + packaging construct (psi−, *gag pol env*) |
| Delivery machinery | *vir* region: VirA/VirG induction, VirD2/VirF complex, VirB transfer | Packaging cell supplies Gag/Pol/Env in *trans*; virions bud off |
| Trigger for delivery | Wound phenolic signals induce the vir system | Transduction of packaging cells; virion infection of target cells |
| Where the DNA goes | Integrated into the plant chromosome (nucleus) | Integrated into host DNA of the target cell |
| Physical methods | Gene gun (gold/tungsten), electroporation (protoplasts, chloroplasts), microinjection | Microinjection into fertilized egg (male pronucleus), electroporation, gene gun |
| Target for whole-organism transgenesis | Plant cell → callus → shoots → plant | Fertilized egg (zygote) → whole animal |
| Selection | Antibiotic (kanamycin, hygromycin, G418…) / herbicide (glyphosate, Basta…) | Marker + reporter |
| Visual readout | GUS (blue), GFP (UV glow), LUC (light) | Same reporter logic |
| Verification ladder | PCR / Southern → qRT-PCR / Northern → Western / ELISA | Same ladder |
| Core limitation | Host/tissue dependence (dicots), random insertion, regeneration required | Biosafety (replication-competent virus), low throughput of microinjection |

**The shared skeleton:** every method in this chapter is the same five-step cloning pipeline from [[Chapter 6 - Gene Transfer in Microorganisms]] — prepare the DNA, build a vector that can cross the cell boundary, deliver it, integrate it, select/report the transformed cells. What changes is the crossing mechanism: Ca²⁺/heat shock and electroporation in bacteria, T-DNA transfer in plants, virion entry in animals.

---

## High-Yield Exam Review

1. **The Ti plasmid is ~200 kb; the T-DNA is 15–30 kb.** The T-DNA is the segment that moves into the plant; the *vir* region and host specificity region stay in the bacterium.
2. **Integrated T-DNA gives two phenotypes: rapid cell division (the gall) and opine synthesis.**
3. **Zaenen et al. (1974)**: the tumour-inducing factor is a plasmid from *A. tumefaciens*. The callus grows without added phytohormones after carbenicillin kills the bacterium — proof the change is heritable in plant cells.
4. **Binary vector strategy solves the size problem.** Plasmid A (~170 kb) keeps the virulence + host specificity regions; Plasmid B (~20 kb) keeps the T-DNA and a unique restriction site where the target gene goes.
5. **Engineered workflow:** put the target gene in the T-DNA → put the construct into *A. tumefaciens* carrying a Ti plasmid with the T-DNA **deleted** → infect plant cells.
6. **5 steps of infection:** bacterial colonization at a wound → phenolic signals induce VirA/VirG → VirD2/VirF generate the T-DNA transfer complex → VirB transfers T-DNA → integration into the plant genome.
7. **T-DNA is bounded by LB and RB** (left and right borders on the Ti plasmid map).
8. ***A. tumefaciens* advantages:** high efficiency, stable integration. **Limitation:** normally used for dicots → other methods for monocots.
9. **Gene gun:** gold/tungsten microparticles coated with DNA, shot into tissue; good for monocots (rice, maize, wheat) and recalcitrant species; cons are random insertion and tissue damage.
10. **Electroporation** = high-voltage pulses create temporary membrane pores; used for protoplasts and chloroplast transformation.
11. **Microinjection in plants** = DNA injected directly into the nucleus with a fine needle, often on protoplasts; precise, technically difficult.
12. **Selection vs reporter screening:** selection (antibiotic/herbicide, marker co-inserted with the gene of interest) → only transformed cells survive. Reporter (GUS = blue, GFP = UV glow, LUC = light) → visual detection of the transformed tissue.
13. **Marker-to-agent pairs:** *nptII*/*aphII* → kanamycin/neomycin/G418; *hpt* → hygromycin; *gat* → gentamicin; *ble* → bleomycin; *dhfr* → methotrexate; *aad* → trimethoprim/streptomycin/spectinomycin (preferred for chloroplasts); *bar*/*pat* → phosphinothricin (Basta, glufosinate); *epsP* → glyphosate; *csr1-1* → chlorsulfuron; *dhps (sul)* → sulfonamides.
14. **Regeneration sequence:** inoculate → plate on solid medium → transformed callus → medium with a **different growth hormone balance** → shoots form → plant into soil.
15. **Retroviral gene transfer is the most efficient animal method.** Vector (psi+) = LTR–gene of interest–LTR; packaging construct (psi−) = LTR–*gag pol env*–LTR.
16. **Gag = structural, Pol = enzymes (RT, integrase, protease), Env = envelope (viral entry).** Packaging cells supply them in *trans* and produce no infectious virus of their own.
17. **Microinjection in animals:** DNA is injected into the **male pronucleus** of a fertilized egg (zygote) with a holding pipette — the route to a whole transgenic animal.
18. **Verification ladder:** DNA (PCR, Southern) → RNA (qRT-PCR, Northern) → protein (Western, ELISA).

### Active Recall Questions

1. What is the natural gene-transfer agent for plants, and what disease does it cause?
2. How big is the Ti plasmid, and how big is the T-DNA? Which T-DNA genes cause the gall?
3. What two phenotypes does the integrated T-DNA produce in the plant cell?
4. Why does the callus experiment (carbenicillin + no added phytohormones) prove that the transformation is heritable in plant cells?
5. Why can't the whole Ti plasmid be used as a cloning vector, and what strategy fixes it?
6. Which regions stay on Plasmid A, and which region is on Plasmid B? Where is the unique restriction site?
7. Why must the Ti plasmid in the *A. tumefaciens* strain have its T-DNA deleted?
8. Name the 5 steps of *Agrobacterium* infection, with the Vir proteins at each step.
9. What chemical signal induces the virulence system, and what does that imply about wounding?
10. Why is the gene gun preferred for monocots?
11. What does a gene gun use as the DNA carrier, and what stops the carrier disc?
12. Which plant cells are electroporation targets, and why?
13. Why are protoplasts used for microinjection?
14. Difference between selection-based and reporter-based screening?
15. Which reporter gives blue, which gives UV glow, which gives light?
16. Which marker and agent pair is preferred for chloroplast transformation?
17. Which agent selects *bar*/*pat* and *epsP*?
18. Why is the vector labelled psi+ and the packaging construct psi−?
19. What does each of Gag, Pol, Env do?
20. Why don't packaging cells produce infectious virus on their own?
21. How are the virions collected, and how do they reach the target cell?
22. Why inject the zygote's male pronucleus rather than a somatic cell?
23. Which technique checks transgene expression at the RNA level? At the protein level?
