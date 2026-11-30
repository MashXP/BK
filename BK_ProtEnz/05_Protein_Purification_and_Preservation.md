# 05 — Protein Purification & Preservation

**Module:** 05
**Parent:** [[00_MOC_Prot_and_Enzyme|Index / MOC]] | **Previous:** [[04_Protein_and_Enzyme_Recovery_Techniques|04 — Protein & Enzyme Recovery Techniques]] | **Next:** [[06_Enzyme_Immobilization|06 — Enzyme Immobilization]]
**Topics:** Chromatography Principle, Gels & Column Workflow, Method Selection, Ion-Exchange (IEX), Hydrophobic Interaction (HIC), Affinity (AC), Size-Exclusion (SEC), Purification Table & Performance Metrics, Protein Storage Conditions, Stabilizing Additives, Antibody Storage, Key Takeaways
**Lectures:** 11 Nov 2026 (chromatography + IEX + HIC), 18 Nov 2026 (AC + SEC + purification table + preservation)

---

## 1. Chromatography Principle (2.2)

* **Definition:** chromatography separates the components of a mixture as they pass over a solid support.
* **Mobile phase** = the liquid (buffer) carrying the sample.
* **Stationary phase** = the solid support (gel) packed in the column.
* **Separation mechanism:** components interact with the stationary phase to **different extents** → they migrate and leave the column at **different rates**.
* **Purity metric:** purity is assessed by **specific activity** (units/mg protein).

```
   Buffer/                 Column                  Detector          Fraction
   Sample                  (stationary                             Collector
    │   Safety Loop         │  ║                        ┌────┐         ▓▓▓
    └────────────────────►  ║  ║  ───────────────────► │UV A₂₈₀│ ─────►  ▓▓▓
```

* **Instrument line:** reservoir → safety loop → column → detector → fraction collector. The safety loop keeps packed gel from being pushed out of the column when flow is stopped.

---

## 2. Four Methods, One Crude Feed

```
                          Crude protein solution
                                 │
        ┌────────────────────────┼────────────────────────┐
        ▼                        ▼                        ▼
 2.2.1 Ion-exchange (IEX)   2.2.3 Affinity (AC)     2.2.2 Hydrophobic
 partial purification by     purification by         interaction (HIC):
 net charge (pI)             specific binding        partial purification
                             affinity (Kd)           by surface hydrophobicity
        └────────────────────────┬────────────────────────┘
                                 ▼
                    2.2.4 Size-exclusion (SEC): usually the
                    final (polishing) step; separates proteins
                    by molecular size (kDa)
                                 ▼
                    Highly purified protein product
```

* **Ordering logic:** the three binding methods (IEX, AC, HIC) can each be the capture or intermediate step; SEC binds nothing, so it is placed last as the polishing step.

---

## 3. Chromatography Gels

* Gel beads are **porous particles**, usually made of **polysaccharides (agarose, dextran)** or **polyacrylamide**.
* Beads **absorb buffer and swell** — the settled bed volume is a swollen, not dry, volume (see [[04_Protein_and_Enzyme_Recovery_Techniques#4.6 Desalting with Spin Columns (2.1.4.10)|04 §4.6]] for the swollen-bed consequences in practice).
* Scanning electron micrographs show the porous surface network of the beads; pore size defines the separation range of each gel grade.

---

## 4. Column Workflow (7 Steps)

1. **Pack** the column with gel.
2. **Equilibrate** the column with a suitable buffer.
3. **Prepare** the protein sample **in the same buffer**.
4. **Load** the sample onto the column.
5. **Wash** with buffer to remove **unbound** proteins.
6. **Elute** the target protein with an appropriate **elution buffer**.
7. **Monitor** fractions by **A280** or an **activity assay** to locate the target protein.

* **Why step 3 matters:** the sample must be in the equilibration buffer, otherwise binding conditions change at the bed surface and the load binds unevenly.
* **Why step 7 matters:** A280 (aromatic residues, see [[01_Central_Dogma_and_Amino_Acids#2.3 Classification by Side Chain ($\text{R}$-group) Properties|01 §2.3]]) locates protein peaks; an activity assay locates the *functional* peak, which is what matters for an enzyme.

---

## 5. Reading the Chromatogram of a Full Run

```
 Absorbance (OD)
 3.0 ┤
 2.5 ┤      ▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁
 2.0 ┤     ╱ Loading/Flow-Through ╲              Elution          Strip
 1.5 ┤    ╱                         ╲              ╱╲              ╱╲
 1.0 ┤   ╱    ▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁     ╲          ╱╲  ╱  ╲          ╱  ╲
 0.5 ┤  ╱  Equil                       Wash     ╱    ╲  Sanitization/Store
 0.0 └──┴────┴────┴────┴────┴────┴────┴────┴────┴────┴────┴────┴────
      0    5    10    15    20    25    30    35    40    45
                     Column Volumes (CV)
```

* **Phases in order:** Equil → Loading/Flow-Through → Wash → Elution → Strip → Sanitization/Store.
* **Loading signal:** absorbance jumps to a 2.0–2.7 OD plateau while unbound material passes through, then drops to baseline once the load has entered the bed.
* **Elution peak** at ≈ 24 CV; a later, sharp **Strip** peak at ≈ 33 CV removes material bound too tightly to elute in the normal gradient; the baseline after it is the sanitization and storage phase.
* **Units:** the horizontal axis is in **column volumes (CV)**, not minutes — the phase boundaries are the same for any column size.

---

## 6. Choosing a Chromatography Method

| Method | Separation basis | Binding conditions | Elution | Typical role |
| :--- | :--- | :--- | :--- | :--- |
| **IEX** | Net charge | Low ionic strength; pH away from pI | Increase salt or change pH | Capture / intermediate |
| **HIC** | Surface hydrophobicity | High salt (e.g., 1–1.5 M AS) | Decrease salt | Intermediate |
| **Affinity** | Specific ligand binding | Conditions favor binding | Competing ligand, pH or salt | Capture; high purity |
| **SEC** | Molecular size | No binding | Isocratic buffer | Polishing / desalting |

* **Orthogonal sequence example:** AS precipitation → HIC → desalting / buffer exchange → IEX → SEC.
* **"Orthogonal"** means each step separates on a **different physical property**, so a contaminant that survives one step is exposed to a different selection pressure in the next.
* **AS precipitation** is not a chromatography method, so it appears at the front of the sequence, where high resolution is cheapest (see [[04_Protein_and_Enzyme_Recovery_Techniques#5.2 Precipitant 2 — Ammonium Sulfate (AS)|04 §5.2]]).
* **HIC before IEX** in this sequence because the AS pellet is redissolved in high-salt buffer, which is exactly HIC's binding condition, and HIC tolerates large volumes and high ionic strength.
* **Desalting/buffer exchange between HIC and IEX** is required because IEX needs low ionic strength.
* **SEC last** because it needs no binding and gives isocratic, native-state polishing.

---

## 7. Ion-Exchange Chromatography (IEX, 2.2.1)

### 7.1 Separation Based on Charge

* Proteins carry **surface charges whose sign depends on pH** of the medium:
  * $\text{pH} < \text{pI}$ → protein is **positively** charged.
  * $\text{pH} > \text{pI}$ → protein is **negatively** charged.
* **The gel is chosen from the protein's pI and its pH stability** — the operating pH must put the protein on the wanted side of its pI *and* stay inside the pH range where the protein keeps its native fold.

| Gel type | Bears | Binds |
| :--- | :--- | :--- |
| **Cation exchanger** | **negatively charged (−)** functional groups | **positively** charged proteins |
| **Anion exchanger** | **positively charged (+)** functional groups | **negatively** charged proteins |

* The gel name (cation/anion) names the ion it exchanges, i.e. the ion it binds.

### 7.2 Gel Matrices (3 Common Types)

1. **Polystyrene, polyacrylic, or polyphenolic resins.**
2. **Cellulose.**
3. **Dextran (Sephadex) or agarose (Sepharose).**

### 7.3 Two Classes of Functional Groups

1. **Basic groups** carrying a **positive (+)** charge (weak, medium, or strong) bind negatively charged (−) proteins → **anion exchangers**.
2. **Acidic groups** carrying a **negative (−)** charge bind positively charged (+) proteins → **cation exchangers**.

### 7.4 Ion-Exchange Column Conditions

* **Short** gel bed (low column height).
* **Low-ionic-strength buffer, 10–50 mM.**
* **Load only 10–20 %** of the column's maximum binding capacity.
* **Why low salt at load:** added salt ions compete with the protein for the charged groups, so binding at load requires the ionic strength to be low.
* **Why a 10–20 % load:** overloading gives a band that does not resolve — bound protein saturates the bed and the excess breaks through.

### 7.5 pI From a Sequence (Worked Slide Example)

```
  H₂N⁺ — Met  Ala  Asn  Cys  [His]⁺  [Glu]⁻  Ser  Thr  [Glu]⁻  [Arg]⁺ — COOH
```

| Group | pKa |
| :--- | :--- |
| His | 6.0 |
| Glu | 4.1 (two residues) |
| Cys | 8.3 |
| Arg | 12.5 |
| N-terminal amine | 8.0 |
| C-terminal carboxyl | 3.1 |

* **Slide result:** $\text{pI} = \Sigma \text{p}K_a / N = 6.6$.
* **Consequence:** the peptide is **positively charged at pH < pI = 6.6** and **negatively charged at pH > pI = 6.6**.
* **Slide footnote:** the value is calculated from the net-charge balance and depends on conditions — the tabulated pKa values are free-residue, solution values, not the shifted pKa values a residue has inside a folded protein.
* **Gel choice for this peptide:** at pH 5.5 (< 6.6) the peptide is positive → **cation exchanger**; at pH 8 (> 6.6) it is negative → **anion exchanger**.

### 7.6 Elution: Gradient vs Stepwise

* Bound proteins are eluted **either** with a **linearly increasing salt gradient**, **or stepwise** by switching to buffers of increasing salt concentration.
* **Elution order:** proteins elute **in order of binding strength** — proteins bound **weakly** to the gel elute **first**.
* **Proteins with the same charge as the resin do not bind** and come out in the flow-through; proteins with the opposite charge bind and are released by competing $\text{Na}^+$ or $\text{Cl}^-$ ions in the gradient.

```
   Absorbance
     │  Equil   Sample          Salt gradient            Regeneration
     │ ┌──╱╲─────┐            ╱╲                        ┌───────────
     │ │ Protein A │           Protein B               ╱│  high salt,
     │ └──────────┘            ← displaced by          ╱ │  wash + regen
     └──┴─────────┴────────────┴───────────────────────┴─────────────
      Equilibration   Elution          Elution Volume
```

```
  [NaCl]
   ▲                                        ▏high salt wash
   │                              ▔▔▔▔▔▔▔▔  4 cv
   │                    ▔▔▔▔▔▔▔
   │        ▁▁▁▁▁▁▁▁  2–4 cv   ← elution of target
   │  5 cv  ▁▁▁▁▁▁▁▁            molecule, 2–4 cv
   └────────┴──────────────────────────────────────────────►
    equilibration  unbound   unwanted    tightly bound    re-equilibration
      5 cv        molecules   material    molecules        5 cv
                  elute                    elute
              Column volumes (cv)
```

* **Gradient elution** gives one smooth peak per binding strength and better resolution.
* **Stepwise elution** is cheaper and gives a coarse, high-concentration cut (2–4 cv per step, a 4 cv high-salt wash, then 5 cv re-equilibration).

---

## 8. Hydrophobic Interaction Chromatography (HIC, 2.2.2)

* **Basis:** hydrophobic interactions between **hydrophobic patches on the protein surface** and **hydrophobic groups (ligands) on the gel**.
* **The sample is applied in a high-salt buffer** (usually **ammonium sulfate**).
* **At relatively high salt, proteins bind to the gel according to their surface hydrophobicity.**
* **Elution:** a **decreasing salt gradient**; *the least hydrophobic, most weakly bound proteins elute first.*
* **Operational advantages:**
  * **Large sample volumes** can be loaded.
  * Samples may have **high ionic strength** (e.g., directly after AS precipitation) — no desalting step needed before loading.
  * Useful when other chromatographic methods are unsuitable.
  * **Mild, non-denaturing** conditions; the protein elutes in low-salt buffer.
* **HIC can resolve hydrophobicity variants of the same protein** — the same column separates molecules that differ only in exposed hydrophobic surface.

```
   Absorbance UV
    ▲                              Lysozyme      α-chymotrypsin
    │                                     ╱╲            ╱╲
    │  Cytochrome C        RNase A        ╱  ╲          ╱  ╲
    │      ╱╲              ╱╲            ╱    ╲        ╱    ╲
    │     ╱  ╲            ╱  ╲          ╱      ╲      ╱      ╲
    └────╱────╲──────────╱────╲────────╱────────╲────╱────────╲────►
                     salt concentration decreasing  ▲
```

* **Elution order in the slide's example:** Cytochrome C → RNase A → Lysozyme → α-chymotrypsin, i.e. increasing surface hydrophobicity.
* **HIC load/wash order is the inverse of IEX:** HIC binds in *high* salt and elutes in *low* salt, whereas IEX binds in *low* salt and elutes in *high* salt.

---

## 9. Affinity Chromatography (AC, 2.2.3)

* **Definition:** a **weak but highly specific, reversible** interaction between the target protein/enzyme and a **ligand immobilized on the gel**.
* **Selectivity:** only the target is retained; the rest of the protein mixture washes straight through.
* **Design rule:** choose binding conditions **strong enough to capture the protein, yet mild enough to release it**.

### 9.1 Ligands on Affinity Gels (and what they purify)

| Immobilized ligand | Purifies |
| :--- | :--- |
| **Antigen** | antibodies |
| **Antibody** | antigens |
| **Carbohydrate** | sugar-binding proteins (lectins, IgM…) |
| **Substrate or substrate analog** | enzymes |
| **Reversible inhibitor** | enzymes |
| **Metal ion ($\text{Ni}^{2+}$, $\text{Co}^{2+}$; IMAC)** | His-tagged recombinant proteins |

* Antigen/antibody pairs are interchangeable as ligand and target.
* IMAC (immobilized metal-affinity chromatography) is the standard capture for recombinant His-tag proteins.

### 9.2 Elution of Bound Protein

Bound protein can be eluted with:

* **a competing ligand with higher affinity, at high concentration;**
* **acidic or alkaline pH** — *risk of denaturation; neutralize fractions immediately;*
* **a high-salt buffer.**

```
  Protein mixture                Ligand solution
   ▓▓▓ ▓ ▓▓                          ● ● ●
    ↓                                 ↓
  ┌─────────┐  wash 1–5   ┌─────────┐  elute 3–8   ┌─────────┐
  │ polymer-bound ligand  │  target bound │          │ target released
  └─────────┘             └─────────────┘           └─────────┘
   Unwanted proteins         Protein of interest        in the tubes
   washed through
```

* **Unwanted proteins are washed through the column;** the protein of interest is eluted by the ligand solution.
* **Free ligand in the eluent** competes the target off the immobilized ligand, which is why this route is the gentlest.

### 9.3 Affi-Gel Blue (Dye-Ligand Example)

* **Agarose gel covalently coupled to the dye Cibacron Blue F3GA.**
* **≥ 1.9 mg dye per mL gel.**
* **Binds ~11 mg albumin/mL gel;** bead size 50–100 mesh (150–300 µm).
* **Used to purify nucleotide-dependent enzymes** — the dye mimics $\text{NAD}^+$ and binds dinucleotide-binding sites.
* **Bound enzymes can be eluted with a nucleotide cofactor (e.g., $\text{NAD}^+$, ATP).**
* **The gel can also act non-specifically as an ion-exchange or hydrophobic interaction medium** — the dye carries charged groups and an aromatic, planar ring system, so binding mode depends on the buffer used.
* **Affinity gels have the highest capacity for purification per step** (the purification table's final AC step gives 1,500-fold over the crude extract).

---

## 10. Size-Exclusion Chromatography (SEC, Gel Filtration, 2.2.4)

* **Gel beads have pores of defined size.**
* **Proteins are separated by molecular size** (hydrodynamic radius).
* **Elution order:** decreasing size — **large molecules, excluded from the pores, elute first.**
* **Native-state method:** no binding, no salt gradient, isocratic buffer.
* **Allows estimation of native molecular mass** (with calibration standards) — the mass of the assembled oligomer, not the SDS-PAGE subunit mass (compare [[04_Protein_and_Enzyme_Recovery_Techniques|04]] and the lab's native-mass discussion in [[lab/Supplementary|Supplementary]]).
* **Also used for desalting and buffer exchange** — the spin-column desalting in [[04_Protein_and_Enzyme_Recovery_Techniques#4.6 Desalting with Spin Columns (2.1.4.10)|04 §4.6]] is SEC chemistry, with the target eluting in the void.

```
   Sample applied
        ↓
   ┌───────────┐        ┌───────────┐      collected tubes
   │ ╳ ╳ ╳ ╳   │  ──►   │ ╳ ╳ ╳ ╳   │      1  2  3  4  5  6
   │ big=excluded       │ big eluted first    ▓▓  ░░  ░░
   │ small=enter pores  │ small delayed
   └───────────┘        └───────────┘
```

* **Porous polymer beads** — a cross-linked polymer with a fixed pore network. Protein molecules separate by size; larger molecules pass more freely, appearing in the earlier fractions.
* **Practical limits carried into the lab:** resin grade decides the fractionation range, the void volume fraction $V_0/V_t \approx 0.33\text{–}0.375$, and the load rule (≤ 1–2 % of column volume) — see [[lab/Supplementary#S7.2|Supplementary S7.2]].

---

## 11. Purification Table (2.2.4 Slide)

| Procedure or step | Fraction volume (ml) | Total protein (mg) | Activity (units) | Specific activity (units/mg) |
| :--- | :--- | :--- | :--- | :--- |
| 1. Crude cellular extract | 1,400 | 10,000 | 100,000 | 10 |
| 2. Precipitation with ammonium sulfate | 280 | 3,000 | 96,000 | 32 |
| 3. Ion-exchange chromatography | 90 | 400 | 80,000 | 200 |
| 4. Size-exclusion chromatography | 80 | 100 | 60,000 | 600 |
| 5. Affinity chromatography | 6 | 3 | 45,000 | 15,000 |

**Definitions for reading the table:**

$$\text{Specific activity} = \frac{\text{total activity}}{\text{total protein}} \qquad \text{Purification fold} = \frac{\text{SA}_{\text{step}}}{\text{SA}_{\text{crude}}} \qquad \text{Yield} = \frac{\text{activity}_{\text{step}}}{\text{activity}_{\text{crude}}}$$

Computed from the table:

| Step | Purification fold | Yield |
| :--- | :--- | :--- |
| Ammonium sulfate | 3.2 | 96 % |
| Ion-exchange | 20 | 80 % |
| Size-exclusion | 60 | 60 % |
| Affinity | 1,500 | 45 % |

* **Every step loses activity but raises specific activity** — purification is a trade of yield for purity.
* **Volume shrinks 240-fold** (1,400 → 6 ml) across the five steps; the volume reduction is what makes the final product usable.
* **The affinity step is where the purity jumps** (600 → 15,000 units/mg, a 25-fold jump in a single step) because selectivity, not capacity, is its mechanism.
* **Report all four numbers at every step** — activity, specific activity, yield, purification fold (Key takeaways, item 4).

---

## 12. Preservation of Protein and Enzymes (2.3)

### 12.1 Protein Storage Conditions

| | Refrigerated at 4 °C | At −20 °C with 25–50 % glycerol or ethylene glycol | Deep-frozen at −20 to −80 °C or in liquid nitrogen | Freeze-dried (lyophilized) |
| :--- | :--- | :--- | :--- | :--- |
| **Shelf life** | ~1 month | ~1 year | Years | Years |
| **Sterile conditions or antimicrobial agent** | Required | Recommended | Usually not required | Not required |
| **Number of times the sample can be used** | Many times | Many times (if it remains unfrozen) | Use single-use aliquots (to prevent freeze-thaw damage) | Divide the sample into single-use vials |

* **Glycerol/ethylene glycol at 25–50 %** is what makes −20 °C viable: it lowers the freezing point so the sample stays liquid and no ice forms.
* **Deep-frozen samples must be single-use aliquots** — repeated freeze-thaw cycles denature the protein.
* **Lyophilized samples are divided into single-use vials** for the same reason: once opened, moisture re-enters.
* **Refrigerated storage needs sterility/antimicrobial protection** because liquid, near-neutral protein at 4 °C grows microbes.

### 12.2 Common Stabilizing Additives

1. **Cryoprotectants** such as glycerol or ethylene glycol, final concentration 20–50 %.
2. **Protease inhibitors**, to prevent proteolytic degradation of the protein/enzyme.
3. **Antimicrobial agents:** sodium azide 0.02–0.05 % (w/v) (azide inhibits peroxidase/HRP) or thimerosal 0.01 % (w/v).
4. **Metal chelators** such as EDTA (1–5 mM), preventing heavy-metal-catalyzed oxidation of cysteine thiols and keeping the protein reduced.
5. **Reducing agents** (antioxidants) such as DTT or 2-mercaptoethanol (1–5 mM), protecting –SH groups and keeping the protein reduced.
6. **Carrier protein:** dilute proteins/enzymes (< 1 mg/mL), especially multi-subunit ones, tend to lose activity; add a carrier protein, usually BSA (bovine serum albumin) at 1–5 mg/mL (0.1–0.5 %).

* **Azide is a peroxidase inhibitor** — never add it to an HRP-based assay, and never to the target enzyme if it inactivates that enzyme.
* **EDTA + reducing agent pair** with the extraction buffer rules in [[04_Protein_and_Enzyme_Recovery_Techniques#1. Downstream Processing Strategy: Activity-Centered Workflow|04 §1]] (PMSF/EDTA for proteases, DTT/β-mercaptoethanol for disulfides).
* **Carrier protein matters for dilute solutions** — at < 1 mg/mL protein adsorbs irreversibly onto container surfaces and loses activity, which is why a bulk inert protein is added.
* **Glycerol is a problem for some downstream steps:** it raises apparent ionic strength and interferes with IEX, so it is added for storage, not for the purification steps.

### 12.3 Antibody Storage Conditions

* **Typical concentration:** ~1 mg/mL.
* **4 °C:** stable for days to weeks.
* **−20 °C:** add 50 % glycerol or ethylene glycol; avoid repeated freeze–thaw cycles; stable for months to 1 year; an antimicrobial agent may be added.
* **Antibody conjugates:** store at −20 °C with glycerol or ethylene glycol for 1–2 years; use single-use aliquots.
* **Example:** Pierce's stabilizer allows peroxidase conjugates to be stored at 4 °C for 18 months, even at 10 ng/mL.

### 12.4 Key Takeaways (2.3 slide)

1. **Know the target.** Location, stability, pI, molecular size, activity and affinity guide the process.
2. **Recover and clarify.** Disruption, extraction, precipitation and filtration concentrate the sample but offer limited resolution.
3. **Combine orthogonal separations.** IEX separates by charge, HIC by hydrophobicity, affinity by binding, and SEC by size.
4. **Track performance.** Measure activity, specific activity, yield and purification fold at every step.
5. **Preserve activity.** Control temperature, choose suitable additives and avoid repeated freeze–thaw cycles.

---

## Related

* [[00_MOC_Prot_and_Enzyme|MOC — Protein & Enzyme]]
* [[04_Protein_and_Enzyme_Recovery_Techniques|04 — Protein & Enzyme Recovery Techniques]] — the upstream Release → Enrich → Condition stages that feed these columns
* [[06_Enzyme_Immobilization|06 — Enzyme Immobilization]] — what the purified enzyme is used for after purification
* [[lab/PROTOCOL_Sweet_Potato_Amylase_Detailed|Lab — Sephadex resin choice, hydration, void volume]] — SEC in practice
* [[lab/LAB_PROTOCOL_Sweet_Potato_Amylase_Purification_and_Activity_Assay|Lab — Sweet Potato Amylase]] — AS cut, dialysis, Sephadex, specific activity in practice
* [[lab/Supplementary|Supplementary — Sephadex bed volumes, swelling, load rule]]
