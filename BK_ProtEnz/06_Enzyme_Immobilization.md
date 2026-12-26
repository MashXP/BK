# 06 — Enzyme Immobilization

**Module:** 06
**Parent:** [[00_MOC_Prot_and_Enzyme|Index / MOC]] | **Previous:** [[05_Protein_Purification_and_Preservation|05 — Protein Purification & Preservation]] | **Next:** [[07_Protein_and_Enzyme_Analysis|07 — Protein & Enzyme Analysis]]
**Topics:** Why Immobilize (5 benefits), Multi-Enzyme Cascades, Enzyme Applications in Food/Industry and Biotechnology, Classification of Immobilization Methods (Entrapment vs Binding), Enzyme Entrapment (formats, materials, limitations), Calcium–Alginate Gel Entrapment, Continuous Reactors (fluidized bed, packed bed/recycle), Physical Adsorption Case Study
**Lecture:** 25 Nov 2026

---

## 1. Immobilized Enzymes: What It Buys

```
   surface │  Enzyme 1 ⋆ → Intermediate 1
           │  Enzyme 2 ⋆ → Intermediate 2
           │  Enzyme 3 ⋆ →  Active Product
           │        substrate arrow, step by step
```

* **⋆ = the active site** of each immobilized enzyme, held on a support; the substrate enters the cascade at the top and the product leaves at the bottom.
* **Benefits:**
  1. **Simplify separation** of the enzyme from the product stream.
  2. **Stop the reaction by removing the biocatalyst**, without denaturing it.
  3. **Enable enzyme reuse**, potentially lowering process costs.
  4. **May improve thermal or operational stability.**
  5. **Enable multi-enzyme reaction cascades** — several enzymes fixed in one place, passing intermediates directly to each other.
* **Caveat (slide footnote):** immobilization **can alter enzyme properties**; the outcome depends on the support and the method. There is no universal guarantee of higher stability or retained activity.
* **The core trade:** activity per gram of catalyst usually drops, while operational lifetime, reuse, and product-stream cleanliness improve.

---

## 2. Enzyme Applications (2 lecture slides)

### 2.1 Food and Industry

| Industry | Enzyme | Typical source | Function |
| :--- | :--- | :--- | :--- |
| **Textiles** | Amylase | Bacteria, fungi | Remove starch sizing before dyeing |
| **Leather** | Protease, lipase | Bacteria, fungi | Remove proteins and fats during hide processing |
| **Meat** | Papain, bromelain | Plants | Tenderize meat |
| **Cheese** | Chymosin | Calf or microbial/recombinant | Cleave κ-casein and coagulate milk |
| **Juice and wine** | Pectinase | Fungi | Hydrolyze pectin to improve clarification |
| **Confectionery** | Invertase | Yeast | Hydrolyze sucrose to glucose and fructose |
| **Sweeteners** | Glucose isomerase | Bacteria | Convert glucose to fructose |
| **Dairy desserts** | Lactase | Fungi, bacteria | Hydrolyze lactose; reduce crystallization |

* **Slide footnote:** examples of enzyme applications; immobilization is **process-dependent** — the same enzyme is immobilized in some processes (glucose isomerase for fructose syrup, in a packed bed) and used free in others (papain tenderizing meat).

### 2.2 Biotechnology

| Industry | Enzyme | Function |
| :--- | :--- | :--- |
| **Baking** | Amylases, lipases, glucose oxidase | Modify dough handling and product texture |
| **Detergents** | Alkaline proteases, lipases | Hydrolyze protein and fat stains |
| **Biosensors** | Glucose oxidase | Detect glucose in an immobilized-enzyme electrode |
| **Diagnostics** | Alkaline phosphatase, peroxidase | Enzyme labels in immunoassays, including ELISA |
| **Food processing** | Lactase, proteases | Process lactose-containing foods or modify proteins |
| **Pharmaceutical synthesis** | Reductases, isomerases, dioxygenases | Stereoselective synthesis of pharmaceutical intermediates |

* **Biosensors are an immobilization application by definition** — the enzyme has to be fixed on the electrode for the device to work.
* **Diagnostics use enzymes as labels**, not as catalysts in a process: the readout is the enzyme's activity on a conjugated antibody (see [[05_Protein_Purification_and_Preservation#12.3 Antibody Storage Conditions|05 §12.3]] for conjugate storage).
* **Stereoselective synthesis** is where enzyme catalysis beats chemistry: the enzyme makes one enantiomer, which is what a drug intermediate needs.

---

## 3. Methods of Enzyme Immobilization

```
                        Methods of enzyme immobilization
                                  │
                 ┌────────────────┴────────────────┐
                 ▼                                 ▼
             Entrapment                         Binding
                 │                                 │
      ┌──────────┼──────────┐          ┌──────────┴──────────┐
      ▼          ▼          ▼          ▼                     ▼
  Gel         Fibre      Micro-    Support binding      Cross-linking
entrapment  entrapment encapsulation      │                   │
      │          │          │      ┌──────┼──────┬──────┐    │
      ▼          ▼          ▼      ▼      ▼      ▼      ▼    ▼
   (whole matrix  (fibrous    (membrane  (Bio)affinity Physical Ionic Covalent  forms:
   network traps   matrix)     shell)    binding       adsorption binding binding Crystallization
   the enzyme)                                     Direct
                                                  Co-crystallization
                                                  Copolymerization after
                                                  chemical modification
```

* **The top split is the mechanism:** **Entrapment** = physical confinement inside a matrix, no covalent bond to the support; **Binding** = the enzyme attaches to something.
* **Support binding has four subtypes** ordered by bond strength: (bio)affinity, physical adsorption, ionic binding, covalent binding.
* **Cross-linking** joins enzymes to each other (and to a support) with covalent links, giving solvent-insoluble aggregates.

| Method | Attachment | Strength | Leakage risk |
| :--- | :--- | :--- | :--- |
| **Physical adsorption** | surface forces (van der Waals, hydrophobic) | weak | high |
| **Ionic binding** | electrostatic to a charged support | weak–moderate | moderate (salt/pH sensitive) |
| **Covalent binding** | covalent bonds to activated support | strong | low |
| **(Bio)affinity binding** | specific ligand, reversible | strong specificity | low at binding pH, released by competition |
| **Entrapment** | none — size exclusion by matrix | matrix-dependent | high if pores are oversized |
| **Cross-linking** | covalent enzyme–enzyme links | strong | low; no support needed |
* **Adsorption is the mildest and the least durable** — mild conditions, no chemistry on the enzyme, and easy desorption under operating flow.
* **Covalent binding is the most durable** — and the one most likely to damage the active site, because it consumes surface residues.

---

## 4. Enzyme Entrapment (3.1)

* **Physical confinement — not necessarily covalent attachment.**
* Enzymes are **retained within beads, fibers, or capsules**.
* A **porous matrix or membrane** retains the enzyme while **allowing substrates and products to diffuse**.
* **Main formats: gel entrapment, microencapsulation, and fiber entrapment.**

```
   Enzyme ●   Carrier matrix ○

   Inclusion in gel     Inclusion in fibre     Inclusion in microcapsule
    ╲ ╱ ╲ ╱ ╲            ┌────────────┐         ╭─────╮  ╭─────╮
     ╱ ●╲● ╲●           │ ●  ●   ●   │         │ ● ● │  │ ● ● │
    ╲● ╱● ╲●            │    ●       │         ╰─────╯  ╰─────╯
     ╲╱● ╲              └────────────┘          membrane shell
   cross-linked lattice   fibrous matrix         around the enzyme
```

### 4.1 Materials for Enzyme Entrapment

* **Organic matrices:** alginate, agar, κ-carrageenan, collagen, cellulose, and synthetic polymers.
  * **Process:** mix enzyme with polymer solution, then **gel or polymerize** to form a matrix.
* **Inorganic porous materials:** porous silica or ceramics.
  * Enzyme may be **loaded into pores**. **If surface interactions dominate, this is better classified as adsorption.**
* **The retention mechanism depends on pore size, matrix chemistry, and enzyme size.**

* **Boundary case worth knowing:** "entrapment in porous silica" is entrapment only if the enzyme is physically trapped in the pore network; if it sticks to the pore walls by surface forces, the method is adsorption, and the salt/pH sensitivity of adsorption applies.

### 4.2 Limitations of Entrapment

* **Enzyme leakage** can occur if pores or capsules do not retain the enzyme.
* **Diffusion** can limit substrate access and product release.
* **Activity and stability** depend on the enzyme, matrix, and operating conditions.
* **Beads may weaken or swell** under demanding conditions.
* **Potential responses:** optimize pore size and bead dimensions, or consider surface binding or a membrane system.
* **Diffusion limitation is the characteristic cost of entrapment** — the enzyme sits behind a matrix, so substrate has to travel to it and product has to travel out; apparent $K_m$ rises with matrix thickness (compare the diffusion ceiling in [[03_Enzyme_Catalysis_and_Kinetics#9. Diffusion Limit on $k_{\text{cat}}/K_m$|03 §9]]).

### 4.3 Example: Calcium–Alginate Gel Entrapment

```
   Syringe
    ┃  ┌─┐
    ┃  │▒│  Alginate + enzyme
    ┃  │▒│
    ┃  └┬┘
    Needle
      ●              1–2 % sodium alginate + enzyme
     ● ● ●
    ┌─────────────┐
    │  2 % CaCl₂  │   droplets drop into the bath →
    │  ▓▓▓▓▓▓▓▓   │   Immobilized biocatalyst beads
    └─────────────┘
```

* **1–2 % sodium alginate + enzyme** drawn into a syringe and dripped through a needle.
* **2 % $\text{CaCl}_2$** bath: the droplets gel on contact and form beads.
* **Chemistry of gelation:**

$$2\,\text{Alg-COO}^- \text{Na}^+ + \text{Ca}^{2+} \rightarrow (\text{Alg-COO}^-)_2\text{Ca}^{2+} + 2\,\text{Na}^+$$

* **$\text{Ca}^{2+}$ crosslinks alginate chains** — divalent calcium bridges two carboxylate groups, turning the linear polymer into a cross-linked gel lattice that traps the enzyme.
* **Optimize bead composition and curing conditions** (slide footnote).
* **Concentration check:** 2 % (w/v) $\text{CaCl}_2$ = 20 g/L ÷ 110.98 g·mol⁻¹ ≈ 0.18 M — the same order as the 0.2 M bath in [[lab/Protocol#Enzyme Immobilization — Ca-alginate beads|Lab Protocol]]; the lab protocol uses 2–3 % sodium alginate against the lecture's 1–2 %.
* **Video reference from the slide:** preparation of alginate beads, https://www.youtube.com/watch?v=oiTVJ91-YxQ

---

## 5. Applications of Immobilized Enzymes: Continuous Reactors

### 5.1 Continuous Operation: Fluidized-Bed Reactor

```
   substrate →   ┌──────────┐  → product
                 │          │
                 │ immobilized│
                 │  enzyme    │
                 │as fluidized│
                 │   bed      │
                 └──╲        ╱┘
                     ╲______╱
```

* **Feed enters continuously; product-containing effluent leaves.**
* **Upward flow suspends enzyme-bearing particles.**
* **Can improve mixing and reduce channeling;** suitability depends on **fluid viscosity**.
* **Shear and particle abrasion may reduce catalyst lifetime.**
* **Why the bed floats:** upward flow balances particle weight, so the beads expand and stay in contact with the fluid, which removes the channelling that a settled bed develops.
* **Cost:** the beads rub against each other, so wear becomes a lifetime limit.

### 5.2 Continuous Operation: Packed-Bed / Recycle Reactor

```
   RECYCLE REACTOR
   ┌────────────┐  ──→ Product Outlet
   │▨▨▨▨▨▨▨▨▨▨▨│
   │▨▨▨▨▨▨▨▨▨▨▨│  ┌ Recycle Stream
   │▨▨▨▨▨▨▨▨▨▨▨│  │
   │▨▨▨▨▨▨▨▨▨▨▨│  │
   │▨▨▨▨▨▨▨▨▨▨▨│  │
   └────────────┘  │
   Immobilized      ↑
   Enzyme Bed       │
   Substrate Inlet ─┘
```

* **Immobilized enzyme particles form a stationary bed in a column.**
* **Substrate flows through the bed; product exits continuously.**
* **Monitor pressure drop, channelling, and mass-transfer limitations.**
* **A recycle stream** (part of the effluent returned to the inlet) raises conversion by re-passing the substrate through the bed.
* **Packed bed vs fluidized bed:** a packed bed has no fluid motion of the beads, so no abrasion, but it develops channelling and pressure drop, and mass transfer to the bead surface is diffusion-limited.

---

## 6. Case Study: Physical Adsorption

1. **Disperse 50 mg carrier in 1 mL of 50 mM glycine buffer (pH 8)** containing **NPST-AK15 protease**. Incubate **overnight at 4 °C** with gentle shaking.
2. **Recover particles by centrifugation and wash twice** with glycine buffer. **Collect unbound enzyme.**
3. **Measure protein in the unbound fractions and washings.**
4. **Assay free and immobilized enzyme activity.**
5. **Calculate activity-based immobilization yield and protein loading.**

* **Slide footnote:** record **relative centrifugal force (× g), rotor, and time** when reproducing the method — the same $\times g$ at a different rotor radius is not the same pelleting.
* **Mass balance logic:** the protein *not* found in the unbound fractions and washings is the protein that bound to the carrier; the activity found on the particles divided by the activity offered is the **activity-based immobilization yield**.
* **Why pH 8 and 4 °C:** glycine buffer at pH 8 sets the electrostatic condition for adsorption, and cold incubation protects the protease while the slow binding runs overnight.
* **Why measure activity, not only protein:** protein can adsorb in a denatured, inactive orientation. Protein loading counts mass; activity-based yield is the number that says whether the immobilization worked.
* **The method is entrapment's opposite:** nothing is enclosed; the enzyme sits on the carrier surface, so it is the method most prone to desorption during operation.

---

## Related

* [[00_MOC_Prot_and_Enzyme|MOC — Protein & Enzyme]]
* [[05_Protein_Purification_and_Preservation|05 — Protein Purification & Preservation]] — the purification and storage stages before immobilization
* [[03_Enzyme_Catalysis_and_Kinetics|03 — Enzyme Catalysis & Kinetics]] — $k_{\text{cat}}/K_m$ and the diffusion ceiling behind entrapment's mass-transfer limit
* [[lab/Protocol#Enzyme Immobilization — Ca-alginate beads|Lab Protocol — Ca-alginate bead preparation]] — the 2–3 % alginate / 0.2 M CaCl₂ recipe, drop-by-drop from 5 cm, storage at 4 °C
* [[lab/Protocol|Lab Protocol — reagent masses for the immobilization stage]]
* [[lab/LAB_PROTOCOL_Sweet_Potato_Amylase_Purification_and_Activity_Assay|Lab — Sweet Potato Amylase]] — the enzyme that gets immobilized in this course's project
