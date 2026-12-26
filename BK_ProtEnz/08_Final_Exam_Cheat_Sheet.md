---
tags:
  - protenz
  - cheat-sheet
  - final
---

# 08 — Final Exam Cheat-Sheet (Modules 01–07)

**Module:** 08
**Parent:** [[00_MOC_Prot_and_Enzyme|Index / MOC]] | **Previous:** [[07_Protein_and_Enzyme_Analysis|07 — Protein & Enzyme Analysis]]
**Topics:** Exam compression of modules 01–07, most recent lecture first.
**Reader:** A student reviewing for the final exam after reading modules 01–07.
**Date:** 26 Dec 2026
**Purpose:** Find and check every exam-critical fact from the course before the final exam.

## Overview

This sheet compresses every exam-critical fact from modules 01–07 into one scannable reference. Each module is a set of numbered subsections, each carrying one topic: short bullets, comparison tables, and trap callouts. Use it to find and check facts. The module files hold the full explanations, and bench procedures live in the [[lab/LAB_PROTOCOL_Sweet_Potato_Amylase_Purification_and_Activity_Assay|lab notes]].

## Contents

- [[#Module 07 — Protein & Enzyme Analysis|Module 07 — Protein & Enzyme Analysis]]
- [[#Module 06 — Enzyme Immobilization|Module 06 — Enzyme Immobilization]]
- [[#Module 05 — Protein Purification & Preservation|Module 05 — Protein Purification & Preservation]]
- [[#Module 04 — Protein & Enzyme Recovery Techniques|Module 04 — Protein & Enzyme Recovery Techniques]]
- [[#Module 03 — Enzyme Catalysis & Kinetics|Module 03 — Enzyme Catalysis & Kinetics]]
- [[#Module 02 — Protein Structure & Folding|Module 02 — Protein Structure & Folding]]
- [[#Module 01 — Central Dogma, Amino Acids & Peptides|Module 01 — Central Dogma, Amino Acids & Peptides]]

## How to read this sheet

- **Bold.** The bold phrase at the start of every bullet names the term or fact to remember. Bold also marks some numbered items, table row labels, and short sub-block labels.
- **Numbered list.** Steps that must happen in order.
- **Bullet.** An unordered set of related facts; one idea per bullet.
- **Table.** A comparison across shared attributes; every table carries a header row.
- **Trap callout.** A blockquote starting with the word "Trap" flags a pitfall that changes what you answer or do on the exam or at the bench.
- **Arrow (→).** Direction, sequence, or flow.

## Module 07 — Protein & Enzyme Analysis

This module answers two exam questions: which proteins are in the sample (identification), and how much protein or enzyme activity is present (assays).

### 07.1 — The four identification tools

| Tool | Question it answers | Basis |
| :--- | :--- | :--- |
| **PAGE** (polyacrylamide gel electrophoresis) | molecular weight, S–S bonds, quaternary structure | charge and size migrating in an electric field |
| **Western blot** | is this specific protein present, correctly folded? | antigen–antibody binding after gel separation |
| **2DGE** (two-dimensional gel electrophoresis) | how diverse is the sample? | pI (isoelectric point) in the first dimension, molecular weight in the second |
| **MALDI-TOF/MS** (matrix-assisted laser desorption/ionization time-of-flight mass spectrometry) | what is the mass, and does it match a known library? | ion flight time recorded as a mass spectrum |

### 07.2 — PAGE: gel chemistry

- **Monomer.** Acrylamide polymerizes into polyacrylamide chains.
- **Cross-linker.** Methylenebisacrylamide joins the chains into a porous network.
- **Initiator.** Persulfate (S₂O₈²⁻) generates the sulfate radicals that start polymerization.
- **Catalyst.** TEMED (tetramethylethylenediamine) catalyzes free-radical formation.
- **Casting.** Polymerization is endothermic: cast gels at room temperature. Refrigerate only after the gel has solidified, because refrigeration slows the reaction.

### 07.3 — PAGE: migration physics

- **Velocity law.** $v = Ez/f$ with friction $f = 6\pi\eta r$ ($E$ field strength, $Z$ charge, $\eta$ viscosity, $r$ radius).
- **Proportionality.** Velocity rises with charge and falls with molecular weight.
- **SDS coating.** One SDS (sodium dodecyl sulfate) molecule binds two residues, so charge is proportional to size; migration then depends on size only, and smaller proteins run faster.
- **β-Mercaptoethanol.** A reducing agent: it breaks disulfide bonds within and between chains, completing unfolding in SDS.

| Condition | Activity | Separation basis |
| :--- | :--- | :--- |
| **Denaturing (SDS-PAGE)** | lost | molecular weight only |
| **Native PAGE** | retained | charge, shape, and size |

### 07.4 — PAGE: gel choice and Laemmli stacking

- **Pore size.** $T$ = %acrylamide + %bisacrylamide; $C$ = %bisacrylamide. Higher %T gives smaller pores.
- **Selection rule.** Use 6–15 % T; the smaller the protein, the higher the gel concentration.
- **Buffer system.** Stacking gel Tris-HCl pH 6.8; resolving gel pH 8.8; electrode buffer Tris-glycine pH 8.3.
- **Stacking mechanism.** Glycine (pK₁ 2.3, pK₂ 9.6) is electrically neutral and slow at pH 6.8, where proteins carry a weak negative charge. The glycine and Cl⁻ fronts trap and stack proteins at the start line; the resolving gel then separates them.

### 07.5 — Native PAGE and structure inference

- **No denaturants.** Run without SDS and β-mercaptoethanol; proteins keep tertiary/quaternary structure and can show catalysis or ligand binding.
- **Basis.** Native proteins migrate according to their total surface charge.
- **Parallel-gel design.** Stain one gel to locate bands; leave the other unstained to test activity.
- **Structure readout.** Compare native vs SDS vs SDS+β-ME lanes to determine tertiary and quaternary structure.

### 07.6 — Molecular weight from the gel

- **Relative front.** $R_f = R_{\text{protein}} / R_{\text{dye}}$; the dye front is bromophenol blue (M = 500 Da).
- **Calibration.** Plot log $M_r$ of the standards against migration distance; interpolate the unknown's band position onto the line.
- **Standards.** Myosin 200,000 / β-galactosidase 116,250 / phosphorylase b 97,400 / BSA 66,200 / ovalbumin 45,000 / carbonic anhydrase 31,000 / soybean trypsin inhibitor 21,500 / lysozyme 14,400.

### 07.7 — Western blotting

- **Purpose.** Identifies the correct, active spatial folding through antigen–antibody binding. It also identifies proteins lacking a particular activity, by the same logic as ELISA (enzyme-linked immunosorbent assay): the target is the antigen, and the antibody was raised against an epitope.
- **Requirements.** A commercially available antibody against the protein. High sensitivity: detects ≥ 0.1 ng. Signals are monochromatic color, fluorescence, or radioactive.
- **Transfer.** The gel is not CBB (Coomassie Brilliant Blue)-stained; protein bands transfer to a nitrocellulose or PVDF (polyvinylidene difluoride) membrane.

1. Denature the sample completely in SDS, without β-mercaptoethanol.
2. Separate by SDS-PAGE; a gradient gel is preferable to a single acrylamide concentration.
3. Choose the membrane: nitrocellulose (hydrophobic binding) or PVDF (hydrophobic + polar binding); pores 0.1/0.2/0.45 µm, and 0.1–0.2 µm suits proteins < 20 kDa.
4. Electrotransfer onto the membrane: binding is hydrophobic, so the running buffer contains salt; add methanol for nitrocellulose to increase polar binding.
5. Block with BSA (bovine serum albumin) or skim milk to reduce nonspecific binding of the primary antibody.
6. Incubate with the primary antibody, then an enzyme-conjugated secondary (alkaline phosphatase or peroxidase); wash away unbound secondary.
7. Develop the signal: alkaline phosphatase with NBT (nitro-blue tetrazolium) / BCIP (5-bromo-4-chloro-3-indolyl phosphate) gives monochromatic color; a fluorescence or chemiluminescent system gives light.
8. Compare the blotted bands with those on the SDS-PAGE gel.

### 07.8 — 2DGE and pI anchors

- **Dimension 1 — isoelectric focusing (IEF).** Electrophorese in a gel with a pH gradient; proteins carry different charges, migrate toward opposite electrodes, and stop at pH = pI. IEF determines pI.
- **Dimension 2 — SDS-PAGE.** The IEF gel sits on top of the SDS gel; the 2D plot shows decreasing $M_r$ (vertical) against decreasing pI (horizontal).
- **Reading.** Stain with Coomassie blue or fluorescent dyes to compare samples.
- **pI anchors.** Pepsin < 1.0; egg albumin 4.6; serum albumin 4.9; urease 5.0; β-lactoglobulin 5.2; hemoglobin 6.8; myoglobin 7.0; chymotrypsinogen 9.5; cytochrome c 10.7; lysozyme 11.0.

### 07.9 — MALDI-TOF/MS

1. Apply matrix to the sample and allow it to dry.
2. Irradiate the dried spot with a laser (UV pulse).
3. Sample molecules ionize, leave their position, and pass the extraction and earth grids, the drift region, and the field-free flight tube under high vacuum.
4. Ion flight time depends on ion mass until the detector registers a signal (mass spectrum: time of flight vs mass/charge).
5. Compare the resulting spectrum against a library of spectra of known substances.

### 07.10 — Qualitative activity assays

- **Agar plate.** Drop the enzyme sample onto substrate-containing agar; a clear zone forms as the substrate disappears, and the zone grows over 0 h → 72 h.
- **Zymogram.** Separate protein bands by native PAGE, sandwich the gel onto a substrate layer; a clear band marks the enzyme position.

### 07.11 — Quantitative protein assays

- **Beer–Lambert law.** $\log I_0/I = \varepsilon(\lambda) \cdot L \cdot c$: absorbance (OD) is linear in concentration. $L$ is the cuvette path length (usually 1 cm); $\varepsilon$ is the molar absorption coefficient (M⁻¹ cm⁻¹). Instrument path: source → filter → cuvette (quartz or plastic) → detector.
- **Direct A₂₈₀.** Absorption comes from Trp and Tyr side chains (Phe negligible; Trp > Tyr). Quick and easy; maximum measurable concentration 4 mg/mL; less accurate than colored assays; DNA interferes.
- **A₂₈₀ corrections.** Mixed sample: mg/mL = OD₂₈₀. Purified protein with known $\varepsilon$: mg/mL = OD₂₈₀/$\varepsilon$. DNA/RNA-contaminated: mg/mL = 1.55·OD₂₈₀ − 0.76·OD₂₆₀.

| Assay | Chemistry | Read at | Range / sensitivity | Watch for |
| :--- | :--- | :--- | :--- | :--- |
| **A₂₈₀** | Trp/Tyr absorbance | OD₂₈₀ | ≤ 4 mg/mL | DNA interference; use the 1.55/0.76 correction |
| **Biuret** | Cu²⁺ binds peptide bonds; purple complex (K/Na-tartrate stabilizes) | 540–560 nm | 1–10 mg/mL | low sensitivity; Gornall 1949; basis of Lowry and BCA |
| **BCA** | Cys/cystine/Tyr/Trp reduce Cu²⁺ → Cu⁺; 2 bicinchoninic acid (BCA) molecules chelate Cu⁺, purple | 562 nm | — | reducing agents in the sample make it inaccurate |
| **Lowry** | Cu⁺ + Folin (phosphomolybdic/phosphotungstic) acids → deep blue | 500–750 nm | < 0.2 mg/mL | more sensitive than Biuret; Lowry 1951 |
| **ELISA** | antigen–antibody + enzyme label; OD ∝ concentration | colored product | < 1 ng / 100 µL | formats: direct, indirect, sandwich, competitive |

- **Standard-curve examples (slides).** Biuret: Y = 0.0427x − 0.0057 (absorbance vs mg/mL), R² = 0.9974. Lowry at 750 nm: y = 0.0142x + 0.0229 (BSA µg/mL), R² = 0.9982.

### 07.12 — Enzyme activity: units and modes

- **Activity unit (U).** The amount of enzyme converting 1 µmol substrate into product, or producing 1 µmol product, in 1 minute at specified temperature and pH.
- **Discontinuous mode.** Stop the reaction after a specified time; then determine substrate consumed or product formed.
- **Continuous mode.** Determine substrate consumed or product formed continuously over time.
- **Bromelain/casein example.** Folin–Ciocalteu tyrosine release; tyrosine standard 45 mg/100 mL; IU = µg tyrosine released per minute, per 1 mL solution or 1 mg mixture; total activity = (450 × 0.5 × ΔOD_M) / (10 × ΔOD_T × 0.2) IU/mL.

## Module 06 — Enzyme Immobilization

This module covers what fixing enzymes to a support buys you (separation, reuse, stability), what it costs, and how each immobilization method works.

### 06.1 — Why immobilize

- **Separation.** Simplifies separating the enzyme from the product stream.
- **Stop by removal.** Quench the reaction by removing the biocatalyst, without denaturing it.
- **Reuse.** Enable enzyme reuse, potentially lowering process costs.
- **Stability.** May improve thermal or operational stability.
- **Cascades.** Enable multi-enzyme cascades: several enzymes fixed in one place pass intermediates directly to each other.

> **Trap.** Immobilization can alter enzyme properties; the outcome depends on the support and the method. Activity per gram usually drops while operational lifetime, reuse, and product-stream cleanliness improve.

### 06.2 — Where enzymes are used

**Food and industry:**

| Industry | Enzyme | Typical source | Function |
| :--- | :--- | :--- | :--- |
| **Textiles** | amylase | bacteria, fungi | remove starch sizing before dyeing |
| **Leather** | protease, lipase | bacteria, fungi | remove proteins and fats during hide processing |
| **Meat** | papain, bromelain | plants | tenderize meat |
| **Cheese** | chymosin | calf or microbial/recombinant | cleave κ-casein and coagulate milk |
| **Juice and wine** | pectinase | fungi | hydrolyze pectin to improve clarification |
| **Confectionery** | invertase | yeast | hydrolyze sucrose to glucose and fructose |
| **Sweeteners** | glucose isomerase | bacteria | convert glucose to fructose |
| **Dairy desserts** | lactase | fungi, bacteria | hydrolyze lactose; reduce crystallization |

- **Process dependence.** The same enzyme is immobilized in some processes (glucose isomerase for fructose syrup, in a packed bed) and used free in others (papain tenderizing meat).

**Biotechnology / other applications:**

| Industry | Enzyme | Function |
| :--- | :--- | :--- |
| **Baking** | amylases, lipases, glucose oxidase | modify dough handling and product texture |
| **Detergents** | alkaline proteases, lipases | hydrolyze protein and fat stains |
| **Biosensors** | glucose oxidase | detect glucose on an immobilized-enzyme electrode |
| **Diagnostics** | alkaline phosphatase, peroxidase | enzyme labels in immunoassays, including ELISA |
| **Food processing** | lactase, proteases | process lactose-containing foods or modify proteins |
| **Pharmaceutical synthesis** | reductases, isomerases, dioxygenases | stereoselective synthesis of pharmaceutical intermediates |

- **Why these count.** Biosensors are immobilization by definition (the enzyme must sit on the electrode). Diagnostics use enzymes as labels, not process catalysts. Stereoselective synthesis is where enzyme catalysis beats chemistry: one enantiomer, as a drug intermediate needs.

### 06.3 — The method tree

- **Top split.** Entrapment = physical confinement inside a matrix, no covalent bond. Binding = the enzyme attaches to something. Cross-linking joins enzymes to each other (and to a support) with covalent links.
- **Binding subtypes.** Ordered by bond strength: (bio)affinity, physical adsorption, ionic binding, covalent binding.
- **Cross-linking forms.** Crystallization, direct co-crystallization, copolymerization after chemical modification; the product is a solvent-insoluble aggregate.

| Method | Attachment | Strength | Leakage risk |
| :--- | :--- | :--- | :--- |
| **Physical adsorption** | surface forces (van der Waals, hydrophobic) | weak | high |
| **Ionic binding** | electrostatic to a charged support | weak–moderate | moderate (salt/pH sensitive) |
| **Covalent binding** | covalent bonds to activated support | strong | low |
| **(Bio)affinity binding** | specific ligand, reversible | strong specificity | low at binding pH; released by competition |
| **Entrapment** | none — size exclusion by matrix | matrix-dependent | high if pores are oversized |
| **Cross-linking** | covalent enzyme–enzyme links | strong | low; no support needed |

- **Extremes.** Adsorption is the mildest and least durable (mild conditions, easy desorption under flow). Covalent binding is the most durable and the most likely to damage the active site, because it consumes surface residues.

### 06.4 — Entrapment

- **Mechanism.** Physical confinement in a porous matrix or membrane; the matrix retains the enzyme while substrates and products diffuse.
- **Formats.** Gel entrapment (cross-linked lattice), fibre entrapment (fibrous matrix), microencapsulation (membrane shell).
- **Organic materials.** Alginate, agar, κ-carrageenan, collagen, cellulose, synthetic polymers: mix enzyme with the polymer solution, then gel or polymerize.
- **Inorganic option.** Porous silica or ceramics; the enzyme loads into pores.
- **Determinants.** Retention depends on pore size, matrix chemistry, and enzyme size.

> **Trap.** Entrapment in porous silica is adsorption, not entrapment, when surface interactions dominate — the salt/pH sensitivity of adsorption then applies.

- **Leakage.** Occurs if pores or capsules do not retain the enzyme.
- **Diffusion.** Limits substrate access and product release; apparent $K_m$ rises with matrix thickness.
- **Bead durability.** Beads may weaken or swell under demanding conditions; activity and stability depend on enzyme, matrix, and conditions.
- **Response.** Optimize pore size and bead dimensions, or switch to surface binding or a membrane system.

### 06.5 — Ca–alginate beads

- **Recipe.** Draw 1–2 % sodium alginate + enzyme into a syringe; drip through a needle into a 2 % CaCl₂ bath (≈ 0.18 M). Droplets gel on contact into beads.
- **Gelation chemistry.** $2\,\text{Alg-COO}^-\text{Na}^+ + \text{Ca}^{2+} \rightarrow (\text{Alg-COO}^-)_2\text{Ca}^{2+} + 2\,\text{Na}^+$ — Ca²⁺ bridges two carboxylate groups, turning the linear polymer into a cross-linked lattice that traps the enzyme.
- **Optimization.** Tune bead composition and curing conditions.

### 06.6 — Continuous reactors

| Reactor | How it runs | Watch for |
| :--- | :--- | :--- |
| **Fluidized bed** | upward flow suspends enzyme-bearing particles; feed enters, product leaves continuously | mixing improves and channelling disappears, but suitability depends on fluid viscosity; shear and particle abrasion limit catalyst lifetime |
| **Packed bed / recycle** | stationary bed in a column; substrate flows through; a recycle stream re-passes effluent to raise conversion | pressure drop, channelling, mass-transfer limits; no bead abrasion, but bead-surface transfer is diffusion-limited |

### 06.7 — Adsorption case study

1. Disperse 50 mg carrier in 1 mL of 50 mM glycine buffer (pH 8) containing NPST-AK15 protease.
2. Incubate overnight at 4 °C with gentle shaking.
3. Recover particles by centrifugation; wash twice with glycine buffer; collect the unbound enzyme.
4. Measure protein in the unbound fractions and washings.
5. Assay free and immobilized enzyme activity; calculate activity-based immobilization yield and protein loading.

- **Yield logic.** The protein not found in unbound fractions and washings is what bound to the carrier; activity on the particles divided by activity offered gives the activity-based yield.
- **Why pH 8 and 4 °C.** Glycine at pH 8 sets the electrostatic condition for adsorption; cold incubation protects the protease while the slow binding runs overnight.
- **Protein vs activity.** Protein can adsorb in a denatured, inactive orientation; loading counts mass, but the activity-based yield says whether immobilization worked.

> **Trap.** Record relative centrifugal force (× g), rotor, and time when reproducing the method — the same × g at a different rotor radius is not the same pelleting.

## Module 05 — Protein Purification & Preservation

This module covers the four chromatography methods that purify the product, how to track purity step by step, and how to store the enzyme without losing activity.

### 05.1 — Chromatography fundamentals

- **Principle.** The mobile phase (liquid buffer) carries the sample over the stationary phase (packed gel); components interact with the gel to different extents and leave at different rates.
- **Purity metric.** Assessed by specific activity (units/mg protein).
- **Instrument line.** Reservoir → safety loop → column → detector (UV A₂₈₀) → fraction collector. The safety loop keeps packed gel from being pushed out when flow stops.
- **Gels.** Porous beads of polysaccharide (agarose, dextran) or polyacrylamide. Beads absorb buffer and swell, so the settled bed volume is swollen, not dry; pore size defines each grade's separation range.

### 05.2 — Choosing a method

| Method | Separation basis | Binding conditions | Elution | Typical role |
| :--- | :--- | :--- | :--- | :--- |
| **IEX** (ion-exchange) | net charge | low ionic strength; pH away from pI | increase salt or change pH | capture / intermediate |
| **HIC** (hydrophobic interaction) | surface hydrophobicity | high salt (1–1.5 M ammonium sulfate, AS) | decrease salt | intermediate |
| **Affinity** | specific ligand binding | conditions favor binding | competing ligand, pH, or salt | capture; high purity |
| **SEC** (size-exclusion) | molecular size | no binding | isocratic buffer | polishing / desalting |

- **Orthogonal sequence.** AS precipitation → HIC → desalting/buffer exchange → IEX → SEC. "Orthogonal" means each step separates on a different physical property, so a contaminant surviving one step faces a new selection pressure in the next.
- **Why HIC first.** The AS pellet redissolves in high-salt buffer, exactly HIC's binding condition; HIC tolerates large volumes and high ionic strength.
- **Why desalt in between.** IEX needs low ionic strength.
- **Why SEC last.** It binds nothing and gives isocratic, native-state polishing.

### 05.3 — Column workflow and chromatogram

1. Pack the column with gel.
2. Equilibrate with a suitable buffer.
3. Prepare the sample in the same buffer, otherwise binding conditions change at the bed surface and the load binds unevenly.
4. Load the sample.
5. Wash with buffer to remove unbound proteins.
6. Elute the target with an appropriate elution buffer.
7. Monitor fractions by A₂₈₀ or an activity assay: A₂₈₀ locates protein peaks; the activity assay locates the functional peak, which is what matters for an enzyme.

- **Phase order.** Equil → Loading/flow-through → Wash → Elution → Strip → Sanitization/store.
- **Landmarks.** Loading shows an OD plateau of 2.0–2.7, dropping once the load enters the bed; the elution peak sits at ≈ 24 CV; a sharp strip peak at ≈ 33 CV removes material bound too tightly.
- **Units.** The x-axis is column volumes (CV), so phase boundaries hold for any column size.

### 05.4 — Ion-exchange chromatography (IEX)

**Choosing the gel.**

- **Charge rule.** pH < pI: the protein is positively charged; pH > pI: negatively charged.
- **Exchanger naming.** A cation exchanger bears negative (−) groups and binds positive proteins; an anion exchanger bears positive (+) groups and binds negative proteins. The gel name names the ion it binds.
- **Gel choice.** Pick from the protein's pI and its pH stability range: the operating pH must put the protein on the wanted side of pI and inside the native-fold range.
- **Matrices.** Polystyrene/polyacrylic/polyphenolic resins; cellulose; dextran (Sephadex) or agarose (Sepharose).
- **Functional groups.** Basic groups carrying (+) charge (weak, medium, or strong) make anion exchangers; acidic groups carrying (−) charge make cation exchangers.

**Loading conditions.**

- **Short bed.** Low column height.
- **Low salt at load.** 10–50 mM buffer; added salt ions compete with the protein for the charged groups.
- **Load 10–20 %.** Overloading saturates the bed; excess protein breaks through unresolved.

**Elution.**

- **Gradient elution.** Linearly increasing salt gives one smooth peak per binding strength and better resolution.
- **Stepwise elution.** Cheaper coarse cuts: 2–4 CV per step, a 4 CV high-salt wash, then 5 CV re-equilibration.
- **Order and mechanism.** Proteins elute in order of binding strength, weakly bound first; competing Na⁺ or Cl⁻ ions in the gradient displace bound proteins. Proteins with the same charge as the resin do not bind and come out in the flow-through.

**Worked pI example.** Peptide Met-Ala-Asn-Cys-His-Glu-Ser-Thr-Glu-Arg with pKa values His 6.0, Glu 4.1 (×2), Cys 8.3, Arg 12.5, N-terminal amine 8.0, C-terminal carboxyl 3.1.

- **Result.** Slide value pI = ΣpKa/N = 6.6; positive below 6.6 (cation exchanger at pH 5.5), negative above (anion exchanger at pH 8).
- **Caveat.** Tabulated pKa values are free-residue solution values, not the shifted values a residue has inside a folded protein.

### 05.5 — Hydrophobic interaction chromatography (HIC)

- **Basis.** Hydrophobic patches on the protein surface interact with hydrophobic ligands on the gel.
- **Load.** Apply the sample in high-salt buffer, usually 1–1.5 M ammonium sulfate.
- **Elute.** Decreasing salt gradient; the least hydrophobic, most weakly bound proteins elute first.
- **Slide order.** Cytochrome C → RNase A → lysozyme → α-chymotrypsin (increasing surface hydrophobicity).
- **Advantages.** Large sample volumes; tolerates high ionic strength straight after AS precipitation (no desalting needed); mild and non-denaturing, protein elutes in low salt; resolves hydrophobicity variants of the same protein; useful when other chromatographic methods are unsuitable.
- **Inverse of IEX.** HIC binds in high salt and elutes in low salt; IEX binds in low salt and elutes in high salt.

### 05.6 — Affinity chromatography

- **Design rule.** A weak but highly specific, reversible interaction between target and immobilized ligand; conditions strong enough to capture the protein, yet mild enough to release it. Only the target is retained; the rest washes through.
- **Capacity.** Highest purity gain per step: the slide table's final affinity step gives 1,500-fold.

| Immobilized ligand | Purifies |
| :--- | :--- |
| **Antigen** | antibodies |
| **Antibody** | antigens |
| **Carbohydrate** | sugar-binding proteins (lectins, IgM…) |
| **Substrate or substrate analog** | enzymes |
| **Reversible inhibitor** | enzymes |
| **Metal ion (Ni²⁺/Co²⁺; immobilized metal-affinity chromatography, IMAC)** | His-tagged recombinant proteins |

- **Elution options.** A competing ligand with higher affinity at high concentration (gentlest: free ligand competes the target off); acidic or alkaline pH (denaturation risk — neutralize fractions immediately); or a high-salt buffer.
- **Affi-Gel Blue (dye ligand).** Agarose covalently coupled to Cibacron Blue F3GA dye; ≥ 1.9 mg dye/mL gel; binds ~11 mg albumin/mL gel; 50–100 mesh (150–300 µm). The dye mimics NAD⁺ and binds dinucleotide-binding sites, purifying nucleotide-dependent enzymes; elute with a nucleotide cofactor (NAD⁺, ATP). The charged, aromatic planar dye can also act as an IEX or HIC medium.

### 05.7 — Size-exclusion chromatography (SEC)

- **Basis.** Beads with pores of defined size; separation by molecular size (hydrodynamic radius).
- **Order.** Large molecules are excluded from the pores and elute first; smaller molecules enter the pores and are delayed.
- **Mode.** Native-state: no binding, no salt gradient, isocratic buffer.
- **Mass.** Estimates the native (assembled oligomer) mass with calibration standards — not the SDS-PAGE subunit mass.
- **Second job.** Desalting and buffer exchange; the G-25 spin column is SEC chemistry with the target eluting in the void.
- **Practical limits.** Resin grade decides the fractionation range; void volume fraction $V_0/V_t \approx 0.33\text{–}0.375$; load ≤ 1–2 % of column volume.

### 05.8 — Tracking purification

- **Specific activity.** Total activity ÷ total protein.
- **Purification fold.** Specific activity (SA)_step ÷ SA_crude.
- **Yield.** Activity_step ÷ activity_crude.
- **Reporting rule.** Report all four numbers at every step: activity, specific activity, yield, purification fold.

| Step | Volume (mL) | Total protein (mg) | Activity (U) | Specific activity (U/mg) | Fold | Yield |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **Crude extract** | 1,400 | 10,000 | 100,000 | 10 | 1 | 100 % |
| **AS precipitation** | 280 | 3,000 | 96,000 | 32 | 3.2 | 96 % |
| **Ion-exchange** | 90 | 400 | 80,000 | 200 | 20 | 80 % |
| **Size-exclusion** | 80 | 100 | 60,000 | 600 | 60 | 60 % |
| **Affinity** | 6 | 3 | 45,000 | 15,000 | 1,500 | 45 % |

- **The trade.** Every step loses activity but raises specific activity; purification trades yield for purity.
- **Volume.** Shrinks 240-fold across the five steps (1,400 → 6 mL); the volume reduction is what makes the final product usable.
- **The affinity jump.** Specific activity jumps 600 → 15,000 U/mg in one step (25-fold) because selectivity, not capacity, is its mechanism.

### 05.9 — Preservation

| Condition | Shelf life | Sterility / antimicrobial | Uses |
| :--- | :--- | :--- | :--- |
| **Refrigerated 4 °C** | ~1 month | required (microbes grow in liquid, near-neutral protein) | many times |
| **−20 °C + 25–50 % glycerol or ethylene glycol** | ~1 year | recommended | many times, if it remains unfrozen |
| **Deep-frozen −20 to −80 °C or liquid N₂** | years | usually not required | single-use aliquots (freeze–thaw denatures) |
| **Freeze-dried (lyophilized)** | years | not required | single-use vials (moisture re-enters once opened) |

- **Why glycerol works.** 25–50 % lowers the freezing point, so the sample stays liquid and no ice forms.

**Stabilizing additives.**

- **Cryoprotectant.** Glycerol or ethylene glycol, final concentration 20–50 %.
- **Protease inhibitors.** Prevent proteolytic degradation.
- **Antimicrobials.** Sodium azide 0.02–0.05 % (w/v), or thimerosal 0.01 % (w/v).
- **Metal chelator.** EDTA 1–5 mM prevents heavy-metal-catalyzed oxidation of cysteine thiols.
- **Reducing agent.** DTT (dithiothreitol) or 2-mercaptoethanol 1–5 mM protects –SH groups and keeps the protein reduced.
- **Carrier protein.** BSA 1–5 mg/mL (0.1–0.5 %) when protein < 1 mg/mL: dilute multi-subunit proteins adsorb irreversibly onto container surfaces and lose activity.

> **Trap.** Azide inhibits peroxidase/HRP (horseradish peroxidase) — never add it to an HRP-based assay, or to the target enzyme if azide inactivates that enzyme. Glycerol raises apparent ionic strength and interferes with IEX: add it for storage, not for purification steps.

- **Typical concentration.** ~1 mg/mL.
- **4 °C.** Stable for days to weeks.
- **−20 °C.** Add 50 % glycerol or ethylene glycol; avoid repeated freeze–thaw; stable months to 1 year; an antimicrobial agent may be added.
- **Conjugates.** Store at −20 °C with glycerol or ethylene glycol for 1–2 years, in single-use aliquots.
- **Example.** Pierce's stabilizer keeps peroxidase conjugates stable 18 months at 4 °C, even at 10 ng/mL.

### 05.10 — Five key takeaways

1. **Know the target.** Location, stability, pI, molecular size, activity, and affinity guide the process.
2. **Recover and clarify.** Disruption, extraction, precipitation, and filtration concentrate the sample but offer limited resolution.
3. **Combine orthogonal separations.** IEX separates by charge, HIC by hydrophobicity, affinity by binding, SEC by size.
4. **Track performance.** Measure activity, specific activity, yield, and purification fold at every step.
5. **Preserve activity.** Control temperature, choose suitable additives, and avoid repeated freeze–thaw cycles.

## Module 04 — Protein & Enzyme Recovery Techniques

This module covers getting the enzyme out of the cell in active form and into a buffer fit for the next step: release, enrich, condition.

### 04.1 — Strategy: release → enrich → condition

- **Why it is hard.** Proteins are thermodynamically metastable: denaturation, aggregation, autolysis, proteolytic cleavage. Engineer the whole workflow around preserving catalytic activity and native conformation.
- **Release.** Disrupt cells with the minimum necessary mechanical or chemical shear; suspend in protective extraction buffer; centrifuge or filter to clarify coarse debris immediately.
- **Protective buffer.** Controlled pH at the native optimum, osmolarity, ionic strength; reducing agents DTT/β-mercaptoethanol prevent non-native disulfide crosslinking; protease inhibitors PMSF (phenylmethylsulfonyl fluoride) and EDTA (metalloproteases); glycerol as cryoprotectant.
- **Enrich.** Cost-effective bulk fractionation: fractional salting-out ((NH₄)₂SO₄), organic solvents, or isoelectric precipitation. Precipitate the target while impurities stay soluble — or precipitate the major contaminants first. Redissolve the pellet in the smallest practical volume.
- **Condition.** Desalt via dialysis, spin columns, or tangential flow filtration; buffer-exchange into the downstream mobile phase; clarify by 0.22/0.45 µm filtration to protect chromatography resin beds.

**Know-your-target checklist.**

- **Location.** Intracellular (cytoplasm, inner membrane, outer membrane, periplasm, mitochondria and membranes) or extracellular.
- **Physicochemical.** Solubility; molecular mass (kDa); 3D structure; oligomeric state; isoelectric point (pI); affinity interactions with specific ligands.
- **Chemical and biological.** Catalytic activity plus a reliable assay; inhibitors; susceptibility to oxidation and protease cleavage; cofactors, metal ions, pH and temperature stability.

### 04.2 — Matching disruption to the sample

| Sample | Structural barrier | Practical pretreatment | Critical control |
| :--- | :--- | :--- | :--- |
| **Animal tissue** | extracellular matrix, collagen/elastin, adipose | mince/dice cold at 4 °C; trim connective tissue; pre-homogenize in buffered medium | prevent temperature spikes; avoid foaming (surface denaturation) |
| **Plant tissue** | rigid cellulose/hemicellulose wall, pectin, polyphenols | snap-freeze; pulverize under liquid N₂; add PVPP (polyvinylpolypyrrolidone) | inhibit polyphenol oxidase (PPO); prevent phenolic browning |
| **Yeast / fungi** | thick β-glucan, chitin, mannoprotein wall | lyticase/zymolyase or high-shear bead milling | reaction time; osmotic support (sorbitol/sucrose) during spheroplast formation |
| **Bacteria** | peptidoglycan sacculus (thick Gram+; thin + outer membrane Gram−) | centrifugal harvest; wash to remove broth metabolites; homogeneous resuspension | biomass density; lysate viscosity (liberated genomic DNA) |

- **CFPS extract.** Cell-free protein synthesis extracts come from the same lysis: high-pressure homogenization or sonication → centrifugation removes debris and chromosomal DNA → clarify and store. Liquid route adds energy substrates (ATP/GTP/NTPs) + DNA plasmid; the on-demand route lyophilizes pellets co-packaged with DNA constructs and rehydrates with water/buffer (Vilkhovoy et al., 2020).

### 04.3 — Mechanical disruption

- **Grinding — best for.** Coarse, fibrous, resilient tissue: skeletal muscle, plant leaves, roots, seeds.
- **Grinding — equipment.** Chilled mortar and pestle with quartz sand or alumina; Waring blender; Polytron rotor-stator homogenizer.
- **Grinding — rules.** Pulverize frozen under liquid N₂ (~−196 °C) so water is glass-solid and cell walls shatter without enzymatic autolysis; pre-chill hardware to ≤ 4 °C; work in 10–15 s bursts with cooling intervals on ice.
- **Sonication — mechanism.** 20–50 kHz electrical energy becomes acoustic vibration via a piezoelectric transducer. Rarefaction pulls dissolved gas into microbubbles; at resonance size they collapse violently, and microjets plus shock waves give shear stress $\tau > 10^3$ MPa that rips lipid bilayers and peptidoglycan.
- **Sonication — pulse rule.** Always sonicate in pulsed mode (2–5 s ON, 5–10 s OFF), submerged in an ice-water slurry, to prevent thermal denaturation.

| Modality | Contact | Energy distribution | Cross-contamination | Heat |
| :--- | :--- | :--- | :--- | :--- |
| **Direct probe** | probe inserted into the tube | high intensity at the tip; sharp gradient | high risk; requires probe cleaning | intense localized heat at the tip |
| **Cup horn / bath** | indirect via water bath | diffuse acoustic intensity | negligible (closed microtube) | moderate heating of the bath liquid |
| **Covaris AFA** | indirect acoustic focal lensing | centered, focused high-density zone | zero (sealed isothermal vials) | strictly isothermal (refrigerated circulation) |

### 04.4 — Chemical and enzymatic lysis

- **Detergent principle.** Detergents are amphiphilic surfactants: they intercalate into membranes, solubilize lipid bilayers, and form mixed detergent-lipid-protein micelles above the critical micelle concentration (CMC).

| Detergent | Class | Strength | Properties and applications |
| :--- | :--- | :--- | :--- |
| **Triton X-100** | non-ionic (octylphenol ethoxylate) | mild, non-denaturing | disrupts lipid-lipid and lipid-protein contacts without breaking native fold; ideal for functional enzymes and membrane proteins |
| **SDS** (sodium dodecyl sulfate) | anionic | strong denaturant | binds ~1.4 g SDS/g protein stoichiometrically; linearizes chains with uniform negative charge; destroys enzymatic activity; standard for SDS-PAGE |
| **CHAPS** | zwitterionic (sulfobetaine steroid) | intermediate | rigid steroid ring prevents deep denaturation; retains native quaternary complexes and activity; high CMC (~8 mM) makes it easy to dialyze out |

- **Lysozyme.** Cleaves β(1→4) glycosidic bonds between NAM (N-acetylmuramic acid) and NAG (N-acetylglucosamine) in bacterial peptidoglycan.
- **Zymolyase / lyticase.** Cleave β(1→3)-glucan linkages in yeast cell walls (S. cerevisiae, P. pastoris).
- **Cellulase / pectinase.** Hydrolyze plant structural polysaccharides.
- **Trade-off.** Gentle, zero mechanical shear, preserves labile complexes; but 15–60 min incubation latency, a temperature trade-off (25–37 °C activity vs 4 °C stability), cost, and a foreign protein impurity to remove downstream.

### 04.5 — Centrifugation

- **RCF (relative centrifugal force) formula.** $\text{RCF} \approx 1.118\times10^{-5} \cdot r_{\text{cm}} \cdot (\text{RPM})^2$, in × g; $r_{\text{cm}}$ is the radius from spindle to tube bottom/outer edge.

| Parameter | Fixed-angle rotor (20–45°) | Swing-out rotor (buckets, 90°) |
| :--- | :--- | :--- |
| **Path length** | short: particles strike the outer wall and slide to the outer base | long: particles migrate through the full fluid column |
| **Efficiency** | high (low k-factor, short sedimentation time) | lower (longer transit across the column) |
| **Pellet** | smeared along the outer wall; risk of resuspension on pour-off | flat, compact at the tube bottom; clean supernatant decanting |
| **Best for** | rapid pelleting of cells, bacteria, homogenate debris, precipitates | density gradients (sucrose/CsCl), phase partition, deep-well microplates |

1. **500 × g, 10 min** → pellet: whole cells, nuclei, large cytoskeletal fragments.
2. **10,000 × g, 20 min** → pellet: mitochondria, lysosomes, peroxisomes, chloroplasts.
3. **100,000 × g, 60 min** (ultracentrifuge) → pellet: microsomes (ER fragments), small vesicles, ribosomes; the supernatant is the cytosol with soluble enzymes.

- **Density gradient.** Layer the sample on a pre-formed sucrose/glycol gradient (e.g., 15–30 %); spin; pipette off the resolved bands from the top.
- **Gradient basis.** Particles band by sedimentation rate (size and mass), not by pelleting; the native state is preserved and sample volumes stay small.
- **Gradient requirements.** A gradient maker and a swing-out rotor: the long fluid column is what lets bands form.
- **Benchtop centrifuge.** 5–10 k RPM, 5–7 k × g, ambient or refrigerated: pellets bacteria, yeast, animal/plant cells, nuclei, dense precipitate flakes.
- **High-speed centrifuge.** 20–28 k RPM, 60–100 k × g, refrigerated sealed: most protein precipitates, partial membrane fractions, large viruses.
- **Ultracentrifuge.** 100–150 k RPM, 800–900 k × g, high vacuum plus armored casing: membrane fractions, ribosomes/polysomes, macromolecules/DNA, viruses.

### 04.6 — Filtration, desalting, dialysis

- **Ultrafiltration principle.** A semi-permeable membrane with a molecular weight cut-off (MWCO: 3/10/30/100 kDa) retains molecules larger than the rating; solvent, salts, and small peptides pass through.
- **Golden rule.** Choose MWCO ≤ MW_target/3 to guarantee > 95 % retention.
- **Diafiltration.** Buffer exchange in 2–3 wash cycles, without the diffusion delays of dialysis tubing.
- **Why not evaporate.** Most proteins are heat-sensitive; ultrafiltration is far gentler than removing water by vacuum evaporation.
- **Economics.** Fast; concentrates large volumes quickly; the most economical way to concentrate and partially purify at the same time, with little loss of product or activity.
- **Angled membranes.** Shear along the membrane surface, thinning the boundary layer (δ_C < δ_F), reducing concentration polarization and fouling.
- **Flat membranes.** Run as stirred cells: gas pressure drives liquid through while magnetic stirring limits surface polarization.
- **TFF vs dead-end.** Tangential flow filtration (TFF) runs feed parallel to the membrane and sweeps retained molecules away, keeping flux high; dead-end filtration lets a filter cake build up and flux drops.

> **Trap.** A faster-filtering device is worthless if protein leaks into the filtrate: a colored filtrate means protein loss.

- **Industrial flow.** Fermenter → centrifugation → precoat filters → microfiltration (0.22–0.45 µm) or ultrafiltration (kDa-rated) → finishing & formulation.
- **G-25 desalting basis.** Sephadex G-25: proteins are excluded from the gel pores and elute first; salts enter the pores and elute later.
- **G-25 operations.** Equilibrate by centrifugation → load the protein-in-salt sample on the bed → centrifuge and collect the protein below (~5-minute purification).
- **G-25 vs ultrafiltration.** Ultrafiltration keeps the protein by retention and passes salt into the filtrate; G-25 splits protein and salt into different fractions by path length through the porous gel.
- **Dialysis principle.** The bag sits in buffer; small molecules (salts, precipitants) diffuse out down the concentration gradient until equilibrium; the cutoff is set by pore size (MWCO).
- **Dialysis practice.** Buffer volume ≥ 100× the sample; change the buffer 2–3 times (e.g., after 2–4 h, then overnight); dialyze at 4 °C with gentle stirring.
- **Headspace tip.** Leave headspace in the tubing: water flows in as the sample is concentrated.

### 04.7 — Precipitation

- **Mechanism.** Precipitants strip the hydration shell or neutralize surface charge, so protein–protein interactions dominate and aggregates form. Soluble proteins are stabilized by charged surfaces and a hydration layer.

| Solvent | Ratio | Temperature |
| :--- | :--- | :--- |
| **Ethanol** | 3 volumes ice-cold ethanol : 1 volume sample | ≤ 4 °C, ideally ≤ −5 °C |
| **Acetone** | 4 volumes acetone : 1 volume sample | pre-chill to −20 °C |

- **Solvent mechanism.** Solvents lower the dielectric constant of water, strengthening attractions between protein molecules and reducing their hydration. Risk: ready denaturation, especially when warm.
- **AS profile.** Ammonium sulfate is gentle, cheap, selective, and bacteriostatic — the standard salting-out agent. Most proteins precipitate near full saturation (~4 M); no heat is released on dissolving; low density (1.25 g/cm³) eases centrifugation.
- **Salting-out mechanism.** NH₄⁺ and SO₄²⁻ ions sequester water molecules; exposed hydrophobic patches associate and proteins precipitate.
- **Fractional cuts.** Serum + 0.8 M AS precipitates fibrinogen; raising to 2.4 M precipitates serum albumin.
- **Reference anchors.** Grams of AS per litre (20 °C) to raise saturation: 0 → 20 % = 114 g/L; 0 → 100 % = 767 g/L (full table on the slide).
- **Volume equation.** $V_{\text{salt}} = V_0 (S_2 - S_1)/(1 - S_2)$; empirical endpoint: add salt a few grains at a time until dry crystals remain.
- **Isoelectric rule.** At pH = pI the net charge is zero: no electrostatic repulsion, solubility minimal (sharp minimum on the solubility-pH curve). pH > pI gives net negative; pH < pI gives net positive.
- **Isoelectric character.** Precipitation is slow and incomplete, but it is the least denaturing of all methods.
- **Isoelectric example.** β-lactoglobulin (pI ≈ 5.2) precipitates when the sample is adjusted to pH = pI.

| Precipitant | Mechanism | Effect |
| :--- | :--- | :--- |
| **PEG** (polyethylene glycol) | neutral polymer; binds/excludes water (volume exclusion); little heat released | non-denaturing; often retains activity |
| **Protamine sulfate** | small highly basic peptide (Arg/Lys-rich); precipitates nucleic acids and nucleoprotein complexes (ribosomes) | mild |
| **Heavy metal salts** (e.g., Hg²⁺) | cross-linking | denaturing |
| **TCA** (trichloroacetic acid) | strong-acid precipitation at ~6 % (w/v) | irreversible denaturation |

> **Trap.** TCA is for analysis only, never for active protein.

## Module 03 — Enzyme Catalysis & Kinetics

This module covers how enzymes lower activation barriers, the Michaelis–Menten rate law and its regimes, and how inhibitors distort the rate equation.

### 03.1 — Biological catalysts

- **Effect.** Macromolecular biocatalysts accelerating reaction rates 10⁵–10¹⁷-fold without undergoing permanent chemical change or being consumed.
- **Composition.** Vast majority are globular proteins; catalytic RNA molecules are ribozymes (ribosome peptidyl transferase center; group I/II self-splicing introns).
- **History.** Spallanzani digestion experiments (late 18th c.) → Payen & Persoz isolate diastase/amylase → Buchner 1897 cell-free fermentation.

| EC | Class | Reaction | Examples |
| :---: | :--- | :--- | :--- |
| **1** | Oxidoreductases | redox via transfer of electrons, H⁻, or H• | dehydrogenases, oxidases, reductases, peroxidases |
| **2** | Transferases | move functional groups (phosphate, methyl, acyl) donor → acceptor | kinases, transaminases, methyltransferases |
| **3** | Hydrolases | cleave covalent bonds by adding H₂O | proteases, lipases, amylases, phosphatases |
| **4** | Lyases | non-hydrolytic cleavage/forming; create double bonds or rings | decarboxylases, aldolases, dehydratases |
| **5** | Isomerases | rearrange groups within one molecule | racemases, epimerases, mutases, cis-trans isomerases |
| **6** | Ligases | join two molecules, coupled to ATP cleavage | DNA ligases, synthetases, carboxylases |
| **7** | Translocases | move ions or molecules across membranes | ABC transporters, ATP synthases |

### 03.2 — Reaction energetics

- **Barrier.** Activation energy ΔG‡ is the free-energy gap between ground-state reactants and the transition state, where bonds are half-breaking and half-forming.
- **Eyring equation.** $k = (k_B T/h)\exp(-\Delta G^\ddagger/RT)$: the rate constant depends exponentially on the barrier.
- **Arrhenius form.** $k = A\exp(-E_a/RT)$, with $k_B T/h \approx 6.2\times10^{12}\ \text{s}^{-1}$ at 25 °C playing the role of the pre-exponential $A$.
- **Half-life.** First-order decay gives $t_{1/2} = \ln 2 / k = 0.693/k$.
- **Barrier math.** At 25 °C, RT = 2.48 kJ/mol; cutting ΔG‡ from 100 to 80 kJ/mol multiplies the rate by $\exp(20/2.48) \approx 3200$ (example: t½ ≈ 10 h uncatalyzed vs 11.4 s catalyzed).
- **Rate-determining step.** Rate is set by the highest single step, not the number of steps; a lower multi-step path beats a single high barrier.

- **ΔG° invariant.** The standard free-energy change is fixed by reactant/product energies; since ΔG° = −RT ln K_eq, the equilibrium ratio is unaffected.
- **Bidirectional.** Enzymes lower the barrier equally for forward and reverse reactions; they only speed up reaching equilibrium.

> **Trap.** An enzyme changes rate only. Never claim it shifts equilibrium, ΔG°, or K_eq.

### 03.3 — Transition-state stabilization

- **Pauling principle.** Active sites are chemically and structurally complementary to the transition state, not the ground-state substrate.
- **Initial binding.** Substrate recruitment relies on weak non-covalent contacts: hydrogen bonds, electrostatic attraction, hydrophobic contacts, van der Waals forces.
- **Catalytic intermediates.** The enzyme replaces one high barrier with discrete lower barriers through complexes: E + S ⇌ ES → EP ⇌ E + P (EP = enzyme–product complex).
- **Thermodynamic pitfall.** If the enzyme bound the substrate too tightly (K_d ≪ 1), the ES complex would sit in a deep well and raise the effective activation barrier.

> **Trap.** Optimal catalysis needs moderate substrate affinity plus maximal transition-state stabilization. Binding substrate too tightly slows catalysis.

### 03.4 — Measuring kinetics

- **Definition.** Enzyme kinetics characterizes how velocity depends on [E], [S], cofactors, activators, inhibitors, temperature, and pH.
- **Protocol.** Mix fixed enzyme concentration [E]_T with varying substrate [S]; monitor product accumulation or substrate depletion continuously by spectrophotometry.
- **Initial velocity.** Take $v_0 = d[P]/dt$ from the linear slope, before significant substrate depletion (< 10 %) or reverse reaction/product inhibition.
- **Plot.** Construct the hyperbolic saturation curve of $v_0$ vs [S].

### 03.5 — Michaelis–Menten kinetics

- **Scheme.** E + S ⇌ ES → E + P, with k₁ (M⁻¹s⁻¹), k₋₁ (s⁻¹), and k_cat (s⁻¹; k_cat = turnover number).

1. Define initial velocity: $v_0 = d[P]/dt = k_{cat}[ES]$; the unknown [ES] must be expressed in measurable quantities.
2. Apply the steady-state assumption (Briggs–Haldane): $d[ES]/dt \approx 0$, so formation $k_1[E][S]$ equals breakdown $(k_{-1}+k_{cat})[ES]$; this gives $K_m = (k_{-1}+k_{cat})/k_1$.
3. Apply enzyme conservation: $[E]_T = [E] + [ES]$.
4. Substitute and solve: $v_0 = k_{cat}[E]_T[S]/(K_m+[S]) = V_{max}[S]/(K_m+[S])$, with $V_{max} = k_{cat}[E]_T$ at saturation.

| Regime | Condition | Velocity | Order | Enzyme state |
| :--- | :--- | :--- | :--- | :--- |
| **Low [S]** | [S] ≪ Km | $v_0 \approx (V_{max}/K_m)[S]$ | 1st | mostly free enzyme; rate increases linearly |
| **Half-saturation** | [S] = Km | $v_0 = V_{max}/2$ | mixed | half the active sites occupied |
| **Saturated [S]** | [S] ≫ Km | $v_0 \approx V_{max}$ | 0th | fully saturated; plateau set by k_cat |

- **Km as affinity.** When $k_{cat} \ll k_{-1}$, $K_m \approx K_d = k_{-1}/k_1$; a smaller Km means higher apparent substrate-binding affinity.

### 03.6 — Linearisations

| Plot | y | x | Slope | y-intercept |
| :--- | :--- | :--- | :--- | :--- |
| **Lineweaver–Burk** | $1/v_0$ | $1/[\text{S}]$ | $K_m/V_{max}$ | $1/V_{max}$ |
| **Eadie–Hofstee** | $v_0$ | $v_0/[\text{S}]$ | $-K_m$ | $V_{max}$ |
| **Hanes–Woolf** | $[S]/v_0$ | $[S]$ | $K_m/V_{max}$ | $1/V_{max}$ |

- **Discipline.** The reciprocal plot is a diagnostic classifier for inhibition type from line geometry; it magnifies low-[S] scatter, so fit quantitative parameters by nonlinear regression on the hyperbola.

### 03.7 — Diffusion limit on k_cat/Km

- **Name.** $k_{cat}/K_m$ is the catalytic efficiency (specificity constant, M⁻¹s⁻¹): the enzyme's substrate-capture speed.
- **Collision rate.** Smoluchowski: $k_{coll} = 4\pi N_A (r_E + r_S)(D_E + D_S) \approx 10^{10}\ \text{M}^{-1}\text{s}^{-1}$ (r ≈ 500 pm, D ≈ 10⁻⁹ m²/s).
- **Ceiling.** Orientation requirements, steric gating, and an activation barrier lower the observed limit to $10^8$–$10^9$ M⁻¹s⁻¹.
- **Perfect enzymes.** At the ceiling, enzymes are kinetically perfect (diffusion-limited); far below it, chemistry rather than capture is rate-limiting.
- **Worked value.** 500 s⁻¹ / 20 µM = 2.5×10⁷ M⁻¹s⁻¹ = 2.5 % of the diffusion ceiling.

### 03.8 — Reversible inhibition

- **Scheme.** E + I ⇌ EI (K_i); ES + I ⇌ ESI (K_i′).
- **Multipliers.** $\alpha = 1 + [I]/K_i$ and $\alpha' = 1 + [I]/K_i'$.
- **Rate law.** $v = V_{max}[S]/(\alpha K_m + \alpha'[S])$.
- **Apparent parameters.** $V_{max}^{app} = V_{max}/\alpha'$; $K_m^{app} = (\alpha/\alpha')K_m$.

| Type | Binds | Vmax | Km | k_cat/Km | Reversed by [S]? |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Competitive** | free E (active site); EI is the dead-end complex, ESI is not formed | unchanged | up (αKm) | down | yes |
| **Pure noncompetitive** | E and ES, equal affinity | down (Vmax/α) | unchanged | down | no |
| **Uncompetitive** | ES only → ESI | down (Vmax/α′) | down (Km/α′) | unchanged | no |
| **Mixed (α > α′)** | E and ES, E favoured | down | up | down | no |
| **Mixed (α′ > α)** | E and ES, ES favoured | down | down | down | no |

- **Lineweaver–Burk diagnostics.** Competitive lines meet on the y-axis (Vmax shared); pure noncompetitive meet on the x-axis (Km shared); uncompetitive lines are parallel; mixed intersect left of the y-axis.
- **Worked geometry.** With α = 2 the slope doubles (Km^app 20 → 40 µM) while the y-intercept stays (Vmax unchanged).
- **Affinity direction rule.** Km^app up → apparent affinity down; Km^app down → apparent affinity up (affinity is inversely related to Km).

## Module 02 — Protein Structure & Folding

This module covers what holds a protein in its native fold, and the geometry of the structures that folding produces.

### 02.1 — Folding thermodynamics

- **Native fold.** The thermodynamically most stable, lowest-free-energy (ΔG < 0) functional conformation; 3D structure dictates biological function.
- **Entropy ledger.** Folding drastically decreases chain disorder (ΔS_chain ≪ 0); the cost is paid by favorable enthalpy (ΔH < 0) and solvent entropy gain (ΔS_solvent ≫ 0).

| Driving force | Mechanism | Impact |
| :--- | :--- | :--- |
| **Hydrophobic effect** | nonpolar side chains bury in the core | releases ordered clathrate water into bulk; ΔS_water > 0; the primary folding driver |
| **Hydrogen bonds** | backbone N–H···O=C contacts | drive and stabilize secondary structures; add core rigidity |
| **Van der Waals** | close packing of densely packed internal atoms | weak individually, massive collectively in the folded core |
| **Salt bridges** | Arg⁺/Lys⁺ with Asp⁻/Glu⁻ | strongest when buried, shielded from the high-dielectric solvent |

### 02.2 — The peptide bond

- **Resonance.** ~40 % double-bond character between C–N: rotation is restricted and six atoms lie coplanar (Cα1–C(=O)–N(H)–Cα2).
- **Stability.** Significantly less reactive and more hydrolysis-resistant than aliphatic esters.
- **Dipole.** Uneven charge separation (O^δ−, N^δ+) gives a permanent dipole of ≈ 3.7 Debye along the peptide unit.
- **Conformation.** > 99.6 % trans to minimize steric clashes between consecutive R-groups; proline is the exception, with ~6 % cis.

### 02.3 — The α-helix

- **Chirality.** Right-handed in standard proteins built from L-amino acids.
- **H-bond scheme.** Regular intrachain bond between the carbonyl oxygen of residue i and the amide proton of residue i+4: C=O_i ··· H–N_{i+4}.
- **Metrics.** 3.6 residues/turn; pitch 5.4 Å (0.54 nm); rise 1.5 Å (0.15 nm) per residue.
- **Dimensions.** Backbone-only diameter 4–5 Å; outer diameter with side chains 10–12 Å; the inner lumen is too small for water or side chains.
- **Side chains.** Project outward and slightly toward the N-terminus, preventing steric clash.
- **Helix dipole.** Parallel peptide dipoles sum along the axis: partial positive (δ+) at the N-terminus, partial negative (δ−) at the C-terminus.
- **Capping.** Acidic residues (Asp⁻, Glu⁻) are favored near the N-terminus; basic residues (Lys⁺, Arg⁺) near the C-terminus, neutralizing the terminal dipoles.
- **Formers.** Alanine and leucine form best: small, unbranched side chains with optimal helical propensity.
- **Breakers.** Proline locks φ ≈ −60°, lacks the backbone amide H for bonding, and kinks the helix; glycine is too conformationally flexible for the rigid backbone.
- **Face spacing.** Residues 3–4 apart (i, i+3/i+4) sit on the same helical face: opposite charges stabilize, like charges repel, Phe/Tyr/Trp stacks stabilize.
- **Amphipathic helix.** Hydrophobic residues every 3–4 residues give an apolar face (buried in core or membrane) and a polar face (toward solvent).
- **DNA reading.** The 10–12 Å outer diameter matches the B-form DNA major groove (~12 Å); outward side chains contact base pairs in transcription factors, zinc fingers, and helix-turn-helix motifs.

### 02.4 — β-sheets and β-turns

- **β-sheet backbone.** Fully extended pleated zig-zag strands (φ ≈ −120 to −140°, ψ ≈ +120 to +140°); inter-strand C=O ··· H–N hydrogen bonds; side chains alternate strictly above and below the sheet plane.

| Feature | Antiparallel β-sheet | Parallel β-sheet |
| :--- | :--- | :--- |
| **Strand direction** | opposite (N→C beside C→N) | same (N→C beside N→C) |
| **H-bond geometry** | linear, ~180° (collinear) | bent, angled |
| **Stability** | higher | lower |
| **Repeat (2 residues)** | 7.0 Å | 6.5 Å |

- **β-turn function.** Reverses chain direction by 180° across 4 amino acid residues; connects antiparallel β-strands and secondary motifs.
- **Turn H-bond.** Intramolecular bond between the carbonyl oxygen of residue i and the amide proton of residue i+3: C=O_i ··· H–N_{i+3}.
- **Conserved positions.** Position 2 is frequently proline (fits the tight turn geometry); position 3 is frequently glycine (small H side chain avoids steric clash).
- **Cis-proline.** X–Pro peptide bonds are ~6 % cis (predominate in type II/VI turns); PPIases (peptidyl prolyl cis-trans isomerases) catalyze trans–cis interconversion, a rate-limiting folding step.

### 02.5 — Tertiary structure

- **Definition.** The complete three-dimensional spatial conformation of a single polypeptide chain; residues distant in the linear sequence meet in space.
- **Stabilizing forces.** Hydrophobic core burial; electrostatic salt bridges (buried or surface); side-chain and backbone hydrogen bonds; van der Waals packing; covalent disulfide bonds (Cys–Cys), the major source of rigidity in extracellular/secreted proteins.

### 02.6 — Fibrous vs globular

| Feature | Fibrous proteins | Globular proteins |
| :--- | :--- | :--- |
| **Shape** | long, elongated, filamentous, rod-like | compact, spherical, folded |
| **Solubility** | insoluble in water (high nonpolar surface) | soluble in aqueous solutions |
| **Structure** | single dominant secondary structural element | complex mixture of α-helices, β-sheets, loops |
| **Primary role** | structural integrity, mechanics, protection | catalysis, regulation, transport, defense |
| **Examples** | α-keratin, collagen, silk fibroin | hemoglobin, myoglobin, proteases, lysozyme |

1. Right-handed α-helix with a hydrophobic heptad repeat (hydrophobic at positions a and d).
2. Two parallel helices intertwine into a left-handed supercoil (coiled coil) via interlocking hydrophobic strips.
3. Staggered antiparallel coiled-coil pairs form protofilaments (D = 20–30 Å).
4. Protofibrils assemble laterally into intermediate filaments / hair macrofibrils.

- **Keratin stabilization.** Extensive covalent disulfide cross-links confer tensile strength, insolubility, and hardness.

### 02.7 — Quaternary structure

- **Definition.** Spatial arrangement and association of two or more discrete polypeptide chains (subunits, protomers) into a functional multi-subunit oligomer; links are non-covalent or disulfide.
- **Homo-oligomers.** Identical subunits (homodimers, homotetramers).
- **Hetero-oligomers.** Distinct subunits (e.g., hemoglobin α₂β₂ heterotetramer).
- **Allosteric advantages.** Cooperativity: conformational changes in one subunit modulate substrate affinity in neighboring subunits.
- **Genetic economy.** Smaller coding sequences minimize transcription/translation errors compared with one massive polypeptide.
- **Metabolic channeling.** Multi-enzyme complexes pass substrates directly between adjacent active sites.

## Module 01 — Central Dogma, Amino Acids & Peptides

This module covers the information flow from gene to protein, and the chemistry of the 20 building blocks.

### 01.1 — Central dogma

- **Classical view.** Linear: DNA →(transcription) mRNA →(translation) protein.
- **Modern view.** A dynamic network: DNA replicates and reverse-transcribes (retroviruses); RNA replicates RNA-dependently (RNA viruses); non-coding RNAs regulate; the polypeptide folds and undergoes post-translational modifications (PTMs) into a functional protein → phenotypic traits.

### 01.2 — Transcription

1. Initiation: the double helix is unwound by the helicase/polymerase complex; the promoter is recognized; a transcription bubble forms.
2. Elongation: RNA polymerase reads the template strand 3′→5′ and synthesizes the nascent mRNA 5′→3′.
3. Termination: termination sequences/signals are reached; RNA polymerase dissociates and the transcript is released.

### 01.3 — Amino acid architecture

- **Building block.** Proteins are linear heteropolymers of L-α-amino acids linked via peptide bonds.
- **Core atom.** Every amino acid except proline has a chiral α-carbon (Cα) bearing H, R, NH₂, and COOH.
- **At pH 7.4.** The zwitterion H₃N⁺–Cα(H)(R)–COO⁻ predominates.
- **Roles.** Polymerization building blocks (condensation forming the peptide backbone); acid–base buffering; structural and physicochemical diversity via the distinctive side chains (R).
- **Numbering.** IUPAC: C1 = COOH, C2 = Cα, C3 = Cβ…; the Greek system starts at Cα (α, β, γ, δ, ε, ζ, η).
- **Chirality.** All standard amino acids are chiral except glycine (R = H).
- **Fischer convention.** With COOH on top: L-isomer has NH₃⁺ on the left (predominant in biological proteins); D-isomer on the right (bacterial cell walls, peptide antibiotics).

### 01.4 — The 20 amino acids

| Group | n | Residues | Signature |
| :--- | :---: | :--- | :--- |
| **Nonpolar aliphatic** | 7 | Gly (G), Ala (A), Pro (P), Val (V), Leu (L), Ile (I), Met (M) | hydrophobic core drivers; Pro has a rigid pyrrolidine ring; Met a thioether |
| **Aromatic** | 3 | Phe (F), Tyr (Y), Trp (W) | hydrophobic; conjugated π rings absorb UV at ~280 nm (Trp > Tyr) |
| **Polar uncharged** | 5 | Ser (S), Thr (T), Cys (C), Asn (N), Gln (Q) | hydrophilic H-bond formers; Cys forms covalent disulfide bonds (–S–S–) |
| **Basic (+)** | 3 | Lys (K), Arg (R), His (H) | net positive at pH ~7.4; His (pKa ≈ 6) acts as general acid/base catalyst |
| **Acidic (−)** | 2 | Asp (D), Glu (E) | second carboxyl group (–COO⁻); net negative at physiological pH |

### 01.5 — Ionization and pI

- **Ladder.** Amino acids are amphoteric di-/triprotic electrolytes: cation (net +1) → zwitterion (net 0) across pK₁ → anion (net −1) across pK₂ as pH rises.
- **Isoelectric point.** pI is the pH where net molecular charge equals zero; pI = (pK₁ + pK₂)/2.
- **Side chains.** For residues with ionizable side chains, pI is the average of the two pKa values flanking the neutral species.

### 01.6 — Peptides

- **Size boundary.** Molecular weight < 10 kDa (typically < 50 amino acids); polypeptides are continuous chains > 10 kDa.
- **Directionality.** Numbered and read strictly from N-terminus → C-terminus.
- **Hormones and pheromones.** Insulin (5.8 kDa), oxytocin (9 aa), glucagon.
- **Neuropeptides.** Substance P transmits pain.
- **Antibiotics.** Polymyxin B disrupts Gram-negative membranes; gramicidin.
- **Toxins and defense.** α-Amanitin inhibits RNA polymerase II; conotoxins block ion channels.

### 01.7 — Conjugated proteins and PTMs

- **Cofactors.** Inorganic ions (Mg²⁺, Fe²⁺, Zn²⁺, Mn²⁺) or complex chemical components.
- **Coenzymes.** Complex organic or metallo-organic cofactors that transiently carry functional groups, often derived from dietary vitamins.
- **Prosthetic groups.** Tightly or covalently bound cofactors/coenzymes essential for catalytic activity (heme in myoglobin/hemoglobin).
- **PTMs.** Phosphorylation (–PO₄²⁻), glycosylation, acetylation, methylation, lipidation.

### 01.8 — Hydrogen bonds

- **Pattern.** D–H···A with donor and acceptor = O or N; highly directional.
- **Strength.** Neutral–neutral (N–H···O=C): 4–6 kJ/mol; charged partner (charge-assisted, salt-bridge linked): 6–10 kJ/mol.
- **Geometry.** Maximum energy at optimized electrostatic alignment: linear, ∠D–H···A ≈ 180°.

## Related

- [[00_MOC_Prot_and_Enzyme|MOC — Protein & Enzyme]] — the course map linking every module.
- [[07_Protein_and_Enzyme_Analysis|07 — Protein & Enzyme Analysis]] — the last lecture block before the exam.
- [[lab/LAB_PROTOCOL_Sweet_Potato_Amylase_Purification_and_Activity_Assay|Lab — Sweet Potato Amylase]] — bench procedures (AS cut, Sephadex, SDS-PAGE, DNS assay) are not compressed here.
