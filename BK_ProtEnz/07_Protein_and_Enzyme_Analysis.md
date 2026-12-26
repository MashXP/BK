# 07 — Protein & Enzyme Analysis

**Module:** 07  
**Parent:** [[00_MOC_Prot_and_Enzyme|Index / MOC]] | **Previous:** [[06_Enzyme_Immobilization|06 — Enzyme Immobilization]] | **Next:** [[08_Final_Exam_Cheat_Sheet|08 — Final Exam Cheat-Sheet]]  
**Topics:** PAGE (SDS vs Native), Gel Polymerization Chemistry, Migration Physics, Gel Pore Size (T/C), Laemmli Stacking, Molecular-Weight Determination by $R_f$, Western Blotting, 2DGE, MALDI-TOF/MS, Qualitative Activity Assays (agar plate, zymogram), Quantitative Protein Assays (Beer–Lambert, A₂₈₀, Biuret, BCA, Lowry, ELISA), Enzyme-Activity Quantification (unit U, discontinuous vs continuous)  
**Lectures:** 2 Dec 2026, 9 Dec 2026

---

## 1. Identification of Proteins/Enzymes (4.1)

Lecture agenda: 4.1.1 SDS-PAGE / Native PAGE, 4.1.2 Western blotting, 4.1.3 2DGE, 4.1.4 MALDI-TOF/MS.

### 1.1 Polyacrylamide Gel Electrophoresis (PAGE) — what it is used for (4.1.1)

* Determine protein molecular weight (kDa, based on total amino acids) by molecular separation and comparison with a protein standard (kDa).
* Predict tertiary structure involving S–S bonds.
* Predict whether a protein has quaternary structure.

### 1.2 Polyacrylamide gel formation chemistry

| Component | Role |
| :--- | :--- |
| Acrylamide | Monomer; polymerizes into polyacrylamide chains |
| Methylenebisacrylamide | Cross-linker; joins chains into a porous network |
| Persulfate ($\text{S}_2\text{O}_8^{2-}$) | Generates sulfate radicals that initiate polymerization |
| TEMED (tetramethylethylenediamine) | Catalysts free-radical formation |

* Free radicals catalyze polymerization of the acrylamide/bis network.
* Network formation is an **endothermic** polymerization reaction — cast gels at **room temperature**.
* Refrigeration slows the reaction; refrigerate the gel **only after it has solidified**.

### 1.3 General principles of migration

$$v = Ez/f$$

$$f = 6\pi\eta r$$

* $v$: migration velocity of the protein (or molecule) in the electric field; $E$: field strength; $Z$: protein charge; $f$: frictional coefficient.
* $f$ depends on the viscosity of the medium ($\eta$) and the radius of the protein ($r$).
* Migration velocity is **directly proportional to charge** and **inversely proportional to molecular weight**.

| Condition | Activity | Separation basis |
| :--- | :--- | :--- |
| Denaturing (SDS-PAGE) | Proteins lose activity | Molecular weight (kDa) only |
| NON-denaturing (native PAGE) | Proteins retain activity | Spatial structure, molecular weight, and surface charge |

### 1.4 Denaturing conditions: SDS + β-mercaptoethanol

* Protein is dissolved in SDS (sodium dodecyl sulfate); negatively charged SDS molecules form complexes with the protein.
* The protein is denatured and its surface becomes fully negatively charged — **one SDS molecule binds to two amino acid residues** — so charge is proportional to protein molecular size.
* Consequence: migration velocity depends on molecular size only; smaller proteins migrate faster than larger proteins.
* β-Mercaptoethanol is a **reducing agent** that breaks disulfide bonds within and between polypeptide chains, promoting unfolding in the presence of SDS.
* SDS-PAGE of samples treated with β-mercaptoethanol (in the loading buffer) allows estimation of protein molecular weight (kDa).

### 1.5 Gel pore size: T/C concentration

* The migration distance of a protein in SDS-PAGE also depends on the gel pore size.
* $T = \%$ acrylamide $+ \%$ bisacrylamide; $C = \%$ bisacrylamide.
* Pore size is **smaller at a higher %T**.
* $T$ ranges from 6–15 % depending on the molecular size of the protein: the **smaller the protein, the higher the gel concentration** used.

### 1.6 Discontinuous Laemmli buffer system

* Stacking gel Tris-HCl pH 6.8; resolving gel Tris-HCl pH 8.8; electrode buffer Tris-glycine pH 8.3.
* Glycine has three charge states (positive, uncharged, negative) depending on pH relative to its pI ($\text{pK}_1$ 2.3, $\text{pK}_2$ 9.6); at pH 6.8 glycine is electrically neutral and migrates very slowly.
* Protein is weakly negatively charged at pH 6.8.
* The glycine and Cl⁻ fronts **trap and stack proteins at the start line** before the resolving gel separates them.

### 1.7 Native PAGE

* Polyacrylamide electrophoresis **without** the denaturing agents SDS and β-mercaptoethanol.
* Native proteins may retain tertiary or quaternary structure and migrate according to their **total surface charge**; they can exhibit activity such as catalysis or ligand binding.
* Native electrophoresis is commonly run in parallel: one gel is **stained to locate bands**, the other is left **unstained to test activity**.
* Comparing Native vs SDS-PAGE vs SDS-PAGE + β-mercaptoethanol lanes determines tertiary and quaternary structure.

### 1.8 Determining molecular weight on the gel

```
 Gel: lane 1 = M_r standards, lane 2 = unknown protein
   Start line (−) at top
   Standards: Myosin 200,000 / β-Galactosidase 116,250 / Phosphorylase b 97,400 /
   BSA 66,200 / Ovalbumin 45,000 / Carbonic anhydrase 31,000 /
   Soybean trypsin inhibitor 21,500 / Lysozyme 14,400
   Stop line: bromophenol blue (+) at bottom
 Plot: log M_r (y) vs relative migration in cm (x); unknown read off the calibration line
```

$$R_f = R_{\text{protein}} / R_{\text{dye}}$$

* $R_{\text{protein}}$: protein migration distance; $R_{\text{dye}}$: migration distance of the bromophenol blue dye (M = 500 Da); $R_f$: average migration distance of the protein on the gel.
* Calibration: plot log $M_r$ of the standards against relative migration; the unknown's band position interpolates onto the line.

### 1.9 Western blotting (4.1.2)

* Used to identify the "correct", active spatial folding of a protein through specific antigen–antibody binding.
* Proteins without a particular activity can be identified by immunoblotting, similarly to ELISA: the target protein is the antigen; use an antibody previously raised against all or part of it (an epitope) for specific binding.
* Requires a commercially available antibody corresponding to the protein.
* High sensitivity: detects protein in a sample at low amounts ≥ 0.1 ng.
* Signals: monochromatic color, fluorescence, or radioactive.
* Labeling enzyme: alkaline phosphatase (ALKP); monochromatic-color substrate: NBT (nitro-blue tetrazolium) / BCIP (5-bromo-4-chloro-3-indolyl phosphate); or a fluorescence / chemiluminescent system (chemiluminescent substrate → light).
* The gel is not stained with CBB (Coomassie Brilliant Blue); protein bands are transferred to a nitrocellulose membrane.

Basic steps:

1. Prepare the sample: completely denature the protein in SDS (without β-mercaptoethanol).
2. Separate by SDS-PAGE; a gradient gel is preferable to a single acrylamide/bisacrylamide concentration.
3. Use nitrocellulose (hydrophobic binding) or PVDF (hydrophobic and polar binding) membranes; pore sizes 0.1, 0.2, 0.45 µm — 0.1 and 0.2 µm suit proteins < 20 kDa.
4. Electrotransfer onto the membrane: binding is hydrophobic, so the running buffer contains salt; for nitrocellulose add methanol to increase polar binding.
5. Block with BSA or skim milk to reduce nonspecific binding of the primary antibody.
6. Incubate with a secondary antibody against the primary antibody; wash away unbound secondary.
7. Develop the signal: the secondary is conjugated to an enzyme (e.g. alkaline phosphatase, peroxidase); incubate with the substrate → monochromatic color or fluorescence.
8. Compare the blotted bands with those on the SDS-PAGE gel.

### 1.10 Two-dimensional gel electrophoresis, 2DGE (4.1.3)

* Assesses protein diversity in a sample: separation according to charge (pI) and molecular weight (kDa); the gel is stained with Coomassie blue or fluorescent dyes to compare samples.
* **Dimension 1 — isoelectric focusing (IEF):** electrophorese in a gel with a pH gradient; proteins carry different charges and migrate toward opposite electrodes, stopping at pH = pI; IEF allows determination of protein pI.
* **pI reference (TABLE 3-6):** pepsin < 1.0; egg albumin 4.6; serum albumin 4.9; urease 5.0; β-lactoglobulin 5.2; hemoglobin 6.8; myoglobin 7.0; chymotrypsinogen 9.5; cytochrome c 10.7; lysozyme 11.0.
* **Dimension 2 — SDS-PAGE:** the IEF gel is placed on the SDS polyacrylamide gel; the 2D plot has decreasing $M_r$ (vertical) against decreasing pI (horizontal).

### 1.11 MALDI-TOF / MS (4.1.4)

* **Principle:** a UV pulse hits the target plate carrying the sample + matrix; matrix ions, protein ions and biological debris ions pass the ionization region (extractor grid, earth grid), the drift region and the field-free ion flight region; the ion detector records a mass spectrum (time of flight vs mass/charge).
* Basic steps:
  1. Apply matrix to the sample and allow it to dry.
  2. Irradiate the dried sample spot with a laser.
  3. Sample molecules are ionized, leave their original position, and travel through a high-vacuum, field-free tube at different times.
  4. Ion flight time depends on ion mass until the detector registers a signal.
  5. The resulting spectrum is compared with a library of spectra of known substances.

---

## 2. Qualitative Analysis of Enzyme Activity (4.2.1)

### 2.1 Agar plate method

* Apply a drop of sample solution containing enzyme onto an agar plate containing substrate.
* A **clear zone** forms as the substrate disappears.
* Indicates the presence of enzyme in the sample (plate time series 0 h / 24 h / 48 h / 72 h shows zone growth).

### 2.2 Zymogram

* Separate protein bands by **native PAGE**.
* Sandwich the enzyme-containing native PAGE gel onto a substrate layer.
* A clear band indicates the position of the enzyme protein band (lanes 1–5, kD markers 65 / 45 / 34; panel A native PAGE, panel B activity overlay).

---

## 3. Quantitative Analysis (4.2.2)

### 3.1 Determination of protein concentration by OD — Beer–Lambert law

$$\log I_0/I = \varepsilon(\lambda) \cdot L \cdot c$$

* Light source → filter → cuvette (quartz or plastic, path length $L$) → detector records absorbance.
* $\log I_0/I$ is absorbance, also called optical density (OD); $L$: cuvette path length, usually 1 cm; $c$: concentration of substance in the cuvette; $\varepsilon$: molar absorption coefficient at wavelength $\lambda$, in M⁻¹ cm⁻¹ when concentration is 1 M.
* Beer–Lambert law: a linear relationship between light absorbance at wavelength $\lambda$ and the concentration of a substance.

### 3.2 Direct OD at 280 nm

* Maximum measurable protein concentration: 4 mg/mL.
* Quick and easy to perform.
* Less accurate than methods measuring absorption by colored compounds.
* Interference from other impurities such as DNA.
* Absorption at 280 nm comes from Trp and Tyr side chains (Phe negligible); spectra show Trp > Tyr > Phe molar absorptivity.

| Sample situation | Concentration formula |
| :--- | :--- |
| Mixed protein samples | mg/mL = OD at 280 nm (1 cm path) |
| Purified protein with known $\varepsilon$ | mg/mL = OD at 280 nm / $\varepsilon$ |
| Protein potentially contaminated with DNA or RNA | mg/mL = (1.55 × OD₂₈₀) − 0.76 × OD₂₆₀ |

### 3.3 Biuret method

* Cu²⁺ ions bind to **peptide bonds** in proteins to form a complex.
* In alkaline conditions (KOH and NaOH) the protein–Cu complex is **purple** and absorbs at **540–560 nm**.
* K,Na-tartrate stabilizes the color of the complex.
* The longest-established method: first introduced by A.G. Gornall (Canada) in 1949.
* Low sensitivity; used for samples with high protein content (1–10 mg protein/mL).
* Forms the basis for other protein quantification methods such as LOWRY and BCA.
* Standard curve example: Y = 0.0427x − 0.0057, R² = 0.9974 (absorbance vs mg/mL).

### 3.4 BCA method

* Step 1: protein (cysteine, cystine, tyrosine, tryptophan residues) + Cu²⁺ → temperature-dependent reaction under OH⁻ reduces Cu²⁺ to Cu¹⁺.
* Step 2: 2 bicinchoninic acid (BCA) molecules chelate Cu¹⁺ → **BCA–Cu¹⁺ complex, purple, A = 562 nm**.
* BCA = 2,2′-bicinchoninic acid or 4,4′-dicarboxy-2,2′-biquinoline.
* If the protein sample contains other reducing agents, the assay is inaccurate.

### 3.5 Lowry method

* Widely used since 1951 (Lowry, Rosebrough, Farr, Randall — *J. Biol. Chem.* 1951, 193, 265–275, Folin phenol reagent).
* More sensitive than Biuret; linear range < 0.2 mg/mL.
* Two-step reaction: Cu²⁺ is reduced to Cu⁺ by the protein; Cu⁺ then reacts with phosphomolybdic and phosphotungstic acids (Folin–Ciocalteu reagent) forming a deep blue heteropolymolybdenum complex absorbing at **500–750 nm**.
* Standard curve example: absorbance @ 750 nm, y = 0.0142x + 0.0229, R² = 0.9982 (BSA µg/mL).

### 3.6 ELISA — enzyme-linked immunosorbent assay

* Immunological technique quantifying antigen or antibody protein concentrations at extremely low concentrations, < 1 ng / 100 µL.
* The optical density (OD) of the colored product is proportional to the concentration of target protein in the sample.
* Formats: direct, indirect, sandwich, competitive (capture antibody, primary/secondary antibody conjugates, inhibitor antigen).

---

## 4. Quantification of Enzyme Activity (4.3)

### 4.1 Activity unit and assay modes

* **Activity unit (U):** the amount of enzyme required to convert 1 µmol of substrate into product, or produce 1 µmol of product, in 1 minute under specified reaction temperature and pH conditions.
* **DISCONTINUOUS:** after a specified time, stop the reaction and determine the concentration of substrate consumed or product formed.
* **CONTINUOUS:** continuously determine the concentration of substrate consumed or product formed over time.

### 4.2 Discontinuous example — bromelain / casein (Folin–Ciocalteu tyrosine release)

| Component | Tyrosine standard (ml) | Blank (ml) | Sample (ml) |
| :--- | :---: | :---: | :---: |
| 1.2% casein solution in phosphate buffer, 35 °C 5 min | 2.5 | 2.5 | 2.5 |
| 5% trichloroacetic acid | 5 | 5 | — |
| 0.2 N HCl | — | 0.5 | 0.5 |
| Tyrosine standard solution | 0.5 | — | — |
| Pineapple juice containing bromelain | — | — | 0.2 |
| Mix, 35 °C 10 min | | | |
| 5% trichloroacetic acid | — | — | 5 |
| Pineapple juice containing bromelain | 0.2 | 0.2 | — |

* Tyrosine standard: 100 mL tyrosine solution contains 45 mg tyrosine → 0.5 mL contains (45 × 0.5 × 10³)/100 µg.
* Bromelain activity (IU): µg tyrosine released by substrate hydrolysis by the enzyme in 1 mL solution or 1 mg mixture in 1 min.
* Total activity = (450 × 0.5 × ΔOD_M) / (10 × ΔOD_T × 0.2) UI / mL.

---

## Related

* [[00_MOC_Prot_and_Enzyme|MOC — Protein & Enzyme]]
* [[04_Protein_and_Enzyme_Recovery_Techniques|04 — Protein & Enzyme Recovery Techniques]] — where purified samples come from
* [[lab/LAB_PROTOCOL_Sweet_Potato_Amylase_Purification_and_Activity_Assay|Lab — Sweet Potato Amylase]] — SDS-PAGE, zymogram and DNS assay at the bench
