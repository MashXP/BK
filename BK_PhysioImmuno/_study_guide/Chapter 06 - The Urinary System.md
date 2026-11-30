# Chapter 06: The Urinary System

## Course Information & Topic Context
- **Institution**: Vietnam National University Ho Chi Minh City – Ho Chi Minh City University of Technology (HCMUT / VNU-HCM)
- **Subject**: Physiology and Immunology
- **Topic**: The Urinary System – Renal Anatomy, Urine Formation, Glomerular Filtration, Tubular Reabsorption and Secretion, and the Countercurrent Urine-Concentrating Mechanism
- **Reference**: `_pdf/Chapter 06 - The Urinary System.pdf`

---

## Chapter Overview & Architectural Logic

The lecture runs from gross anatomy down to molecular transport, then out again to the clinical readout:

```
                              THE URINARY SYSTEM
                                       │
         ┌─────────────────────────────┼─────────────────────────────┐
         ▼                             ▼                             ▼
 ANATOMY                        PHYSIOLOGY                      READOUT
 (macro → micro)                (the 3 processes)               (urine + clearance)
  ├── Organs: kidney,           ├── Glomerular filtration       ├── Physical & chemical
      ureter, bladder,              (GFR, Starling forces)          characteristics of urine
      urethra                   ├── Tubular reabsorption        ├── Clearance
  ├── Renal architecture:       ├── Tubular secretion           └── Micturition
      cortex, medulla,          └── Countercurrent multiplier
          nephron, pelvis            (medullary osmotic gradient)
```

The organizing logic is a **pipeline**: blood enters the filtration unit, a filtrate is formed, the filtrate is modified by reabsorption and secretion, the modified filtrate is concentrated by the medullary gradient, stored, and expelled. Every clinical marker in the lecture is a signature of one of these pipeline stages.

---

## Section I: Main Function of the Urinary System

Three declared functions, in increasing order of physiological ambition:

| # | Function | Level | Meaning |
|---|---|---|---|
| **1** | **Cleaning the blood** | Organ level | Plasma is continuously screened as it passes through the kidneys |
| **2** | **Ridding the body of wastes** | Metabolic level | Metabolic end-products (urea, creatinine, uric acid) are exported from the body |
| **3** | **Homeostatic balance** | Systemic level | Volume, osmolarity, pH, and electrolyte composition of the internal environment are held within limits |

The third function places the urinary system inside the homeostasis framework of the course: the kidney is not just an excretory organ, it is a **regulator of the internal environment** — the same principle developed in [[Chapter 02 - Homeostasis]].

### Anatomical arrangement (macro view)

```
        AORTA                INFERIOR VENA CAVA
          │                        ▲
          ▼                        │
      ┌───────┐              ┌───────┐
      │KIDNEY │─────────────▶│KIDNEY │   renal artery in,
      └───┬───┘              └───┬───┘   renal vein out
          │                      │
       URETER                 URETER      peristaltic descent
          └──────────┬───────────┘
                 URINARY BLADDER         storage
                     │
                  URETHRA                terminal exit
```

---

## Section II: Physical Characteristics of Urine

Normal values, and the factors that shift them:

| Characteristic | Normal value |
|---|---|
| **Color** | Pale yellow to deep amber |
| **Odor** | Odorless |
| **Volume** | 750–2000 mL/24 hour |
| **pH** | 4.5–8.0 |
| **Specific gravity** | 1.003–1.032 |
| **Osmolarity** | 40–1350 mOsmol/kg |
| **Urobilinogen** | 0.2–1.0 mg/100 mL |
| **White blood cells** | 0–2 HPF |
| **Leukocyte esterase** | None |
| **Protein** | None or trace |
| **Bilirubin** | <0.3 mg/100 mL |
| **Ketones/Nitrites** | None |
| **Blood/Glucose** | None |

### Reading the color scale

The slide pairs the table with a colour gradient running **hydrated → dehydrated**: pale yellow at the top, saturated yellow in the middle, brown at the bottom. Colour is a **visual proxy for osmolarity and specific gravity** — the same axis the kidney controls.

```
   Hydrated ──▶  pale yellow  (low osmolarity, low specific gravity)
                yellow
   Dehydrated ▶  deep amber / brown (high osmolarity, high specific gravity)
```

### Factors that change urine characteristics

- **Water intake** — drives volume, osmolarity, specific gravity
- **Exercise** — shifts perfusion, fluid loss, solute load
- **Environmental temperature** — sweating competes with renal water excretion
- **Nutrient intake** — sets the solute and acid load that urine must carry

### The "None" rows as a diagnostic screen

The second half of the table is a **urinalysis dipstick panel**: leukocyte esterase, protein, bilirubin, ketones, nitrites, blood, and glucose are all *absent* in normal urine. Their appearance is a signal of a specific failure:

| Abundance | Suggests |
|---|---|
| **Protein** | Filtration-barrier damage (glomerular), reduced tubular reabsorption |
| **Glucose** | Filtered load exceeds tubular reabsorptive capacity |
| **Blood / WBC / leukocyte esterase** | Infection or inflammation of the urinary tract |
| **Nitrites** | Bacterial activity (UTI) |
| **Ketones** | Metabolic shift to fat oxidation |
| **Bilirubin** | Hepatic/biliary involvement, not primary renal disease |

---

## Section III: Macroscopic Anatomy — The Four Organs

| Organ | Definition (as given in the lecture) |
|---|---|
| **Kidneys** | **Primary filtration and urine production units** |
| **Ureters** | **Muscular tubes propelling urine via peristaltic waves** |
| **Urinary Bladder** | **Expandable storage sac lined with transitional epithelium** |
| **Urethra** | **Terminal conduit controlled by internal and external sphincters** |

The functional split is clean: the **kidney produces**, the **ureter transports**, the **bladder stores**, the **urethra releases**.

```
   PRODUCTION      TRANSPORT       STORAGE           RELEASE
   Kidney    ──▶   Ureter    ──▶   Bladder     ──▶   Urethra
   filtration      peristalsis     transitional       internal + external
   urine output    waves           epithelium         sphincters
```

Two structural details carry functional weight:

- **Transitional epithelium** in the bladder is the tissue that permits expansion — the storage function is a tissue-architecture property, not a muscle property.
- **Two sphincters** at the urethra — the **internal** sphincter (involuntary) and the **external** sphincter (voluntary) — make voiding a controllable act. This is the anatomical basis of the micturition reflex.

---

## Section IV: Renal Architecture

Four named structural regions, from outside in:

| Structure | Definition |
|---|---|
| **Renal Cortex** | **Outer region housing glomeruli for initial blood filtration** |
| **Renal Medulla** | **Inner region containing renal pyramids and loops of Henle** |
| **Nephrons** | **Over 1 million functional filtration units per kidney** |
| **Renal Pelvis** | **Central funnel collecting modified urine for the ureter** |

```
      CORTEX      ← glomeruli (filtration)
      MEDULLA     ← pyramids + loops of Henle (concentration)
      RENAL PELVIS← collecting funnel → ureter
      FIBROUS CAPSULE / MINOR & MAJOR CALYCES → pelvis → ureter
```

The spatial division is the mechanistic key to the whole chapter:

- **Cortex** = the filtration zone (glomeruli live here)
- **Medulla** = the concentration zone (loops of Henle and the osmotic gradient live here)
- **Pelvis → calyces → ureter** = pure conduit, no modification

The **nephron** is the bridge: it starts in the cortex (glomerulus + proximal tubule), dips into the medulla (loop of Henle), and returns to the cortex (distal tubule → collecting duct), which runs down through the medulla to deliver urine to the pelvis.

---

## Section V: The Nephron — The Functional Unit

| Property | Statement |
|---|---|
| **1 million units** | Present per kidney |
| **Filtrate modification** | Transforms **blood plasma into urine** |
| **Cortical prevalence** | **85% reside primarily in the cortex** |
| **Vascular supply** | Driven by **afferent and efferent arterioles** |

```
   AFFERENT ARTERIOLE ──▶ GLOMERULAR CAPSULE ──▶ EFFERENT ARTERIOLE
                              (filtration)            │
                                  │                  ▼
                                  ▼            PERITUBULAR CAPILLARY NETWORK
                          PROXIMAL CONVOLUTED           ▲
                              TUBULE                    │
                                  │                     │
                                  ▼                     │
                              LOOP OF THE NEPHRON ──────┘
                                  │
                                  ▼
                          DCT → COLLECTING DUCT
                                  │
                                  ▼
                          URINE FLOWS INTO RENAL PAPILLA
```

The nephron is defined by what it **does to plasma**: it is a filtrate-modification machine, not a urine-making machine. The entire chapter's physiology is the arithmetic of that transformation.

Two structural facts matter for the physiology that follows:

- **85% cortical nephrons** — most nephrons stay shallow; the long-loop nephrons that reach deep into the medulla are the minority, and they are the ones that generate the concentrating gradient.
- **Afferent and efferent arterioles** — filtration pressure is set by a **two-gate vascular system**. Constricting the afferent gate lowers filtration pressure; constricting the efferent gate raises it. This is the lever the kidney uses to control GFR.
- The **peritubular capillary network** wraps the tubules and is the destination of everything reabsorbed — reabsorption has a vascular exit, not a urinary one.

---

## Section VI: Net Filtration Pressure

**NFP = 10 mm Hg**

Three pressures, two pushing out, two holding back:

| Pressure | Value | Direction | Role |
|---|---|---|---|
| **GBHP** — Glomerular Blood Hydrostatic Pressure | **55 mm Hg** | → outward | **Forces fluid out** of the glomerular capillary into the capsule |
| **BCOP** — Blood Colloid Osmotic Pressure | **30 mm Hg** | ← inward | **Draws water back in** (plasma proteins hold water in the vessel) |
| **CHP** — Capsular Hydrostatic Pressure | **15 mm Hg** | ← opposing | **Resists new filtrate** (the fluid already in the capsule pushes back) |

```
   FAVORING FILTRATION        OPPOSING FILTRATION
   GBHP    55 mm Hg           BCOP    30 mm Hg
                              CHP     15 mm Hg
   ─────────────────          ─────────────────
        +55                        −45
                              ─────────────────
                              Net = −45
                              ─────────────────
   NFP = 55 − 30 − 15 = 10 mm Hg   → net filtration pressure
```

NFP is the **sum of osmotic and hydrostatic pressures** across the glomerular wall. The single number 10 mm Hg is what drives the entire daily filtrate load.

The Starling structure is identical to the capillary-exchange equation used for the systemic microcirculation: hydrostatic pressure pushes out, colloid osmotic pressure pulls in, and the opposing hydrostatic pressure in the receiving compartment subtracts. Here the "receiving compartment" is Bowman's capsule.

Because filtration depends on a pressure difference, anything that changes arteriolar tone, plasma protein content, or capsular pressure changes filtration:

| Perturbation | Effect on NFP |
|---|---|
| Afferent arteriole constricts | GBHP falls → **NFP falls** → GFR falls |
| Efferent arteriole constricts | GBHP rises → **NFP rises** → GFR rises |
| Plasma protein loss (low BCOP) | Opposing force falls → **NFP rises** |
| Urinary obstruction (back-pressure in capsule) | CHP rises → **NFP falls** → filtration stops |

---

## Section VII: Tubular Function — Secretion and Reabsorption

Segment-by-segment assignment:

| Segment | Function (as stated) |
|---|---|
| **PCT** (proximal convoluted tubule) | **Recovers 100% of glucose and amino acids** |
| **Loop of Henle** | **Extracts water and sodium** |
| **DCT** (distal convoluted tubule) | **Fine-tunes calcium and sodium** |
| **Secretion** | **Actively clears toxins and excess H⁺** |

### The two directions of tubular transport

```
   TUBULAR LUMEN          TUBULE CELL        INTERSTITIAL SPACE      BLOODSTREAM
   ────────────           ─────────          ─────────────────       ──────────
   Na⁺, K⁺, Ca²⁺, Mg²⁺,   ════╗
   Cl⁻, HCO₃⁻, H₂O,              ═══════════════════════════════▶  TO BLOOD
   glucose, amino acids,         (reabsorption)
   lactate, urea, uric acid
   PO₄³⁻, H⁺, NH₃, creatinine
   ════╗  (secretion)
       ═══════════════════════════════▶  INTO LUMEN: K⁺, H⁺, NH₃, urea,
                                         uric acid, creatinine, some drugs
```

### The apical cotransport engine

The PCT cell diagram shows the mechanism as a repeating pattern: solute + Na⁺ enter the cell apically, Na⁺ exits basolaterally, and the solute follows into the interstitial space:

```
   LUMEN  →  Na⁺ + solute  →  CELL  →  solute → INTERSTITIUM → BLOOD
                    │
                    ▼
              Na⁺ exits via Na⁺/K⁺ ATPase (basolateral)
              consuming ATP, bringing K⁺ back in
```

Cotransport pairs listed in the slide: **Na⁺ with Cl⁻, Ca²⁺, amino acids, glucose, PO₄³⁺, Mg²⁺**, plus H⁺ counter-transport, and free H₂O following.

The driving engine is the basolateral **Na⁺/K⁺ ATPase** — secondary active transport. Na⁺ leaves the cell using ATP; the resulting Na⁺ gradient pulls luminal solute into the cell with it.

### What the segments recover

| List | Contents |
|---|---|
| **Reabsorbed at PCT** (upper box) | Glucose, amino acids, proteins, vitamins, lactate, urea, uric acid — with Na⁺, K⁺, Ca²⁺, Mg²⁺, Cl⁻, HCO₃⁻, H₂O |
| **Secreted into tubule** | Na⁺, Cl⁻, H₂O; K⁺ and H⁺; NH₃; urea, uric acid, creatinine, **some drugs** |
| **Final urine content** | Urea, uric acid, creatinine, H₂O |

The key asymmetry: PCT reabsorbs **everything useful quantitatively** ("100% of glucose and amino acids"), so any glucose appearing in urine means the filtered load exceeded the reabsorptive ceiling — not that reabsorption "turned off".

Segment division of labour:

- **PCT** — bulk recovery, 100% of organics
- **Loop of Henle** — water and sodium extraction (the concentration work)
- **DCT** — fine-tuning of Ca²⁺ and Na⁺ (the regulation work, hormone-controlled)
- **Secretion** — active disposal of toxins, H⁺, K⁺, NH₃, creatinine, and drugs

The secretion list contains **"some drugs"** — renal secretion is a route of drug elimination, and it is the mechanism behind drug interactions at the tubular level.

---

## Section VIII: Countercurrent Multiplier — Urine Concentration

| Component | Statement |
|---|---|
| **Descending loop** | **Permeable only to water** |
| **Ascending loop** | **Actively pumps out sodium** |
| **Medullary gradient** | **Reaches 1200 mOsmol/kg** |
| **Vasa recta** | **Preserves the hyperosmotic environment** |

### The gradient, as the slide numbers it

```
   CORTEX                              MEDULLA / PAPILLA
   300 ──▶ 400 ──▶ 500 ──▶ 600 ──▶ 700 ──▶ 800 ──▶ 900 ──▶ 1000 ──▶ 1100 ──▶ 1200

   Descending limb (water leaves, Na⁺/Cl⁻ enters):
        tubular fluid 300 → 1200 as it descends

   Ascending limb (Na⁺/Cl⁻ pumped out, water cannot follow):
        tubular fluid 1200 → 1000 → ... → 100 as it ascends
```

Interstitial osmolarity rises **300 → 1200 mOsmol/kg** from cortex to deep medulla. Tubular fluid follows the same rise on the way down (osmotic equilibrium with the interstitium) and then falls on the way up, ending **dilute** — the diluting segment.

### Why it is a multiplier

```
   1. Descending loop: water exits → filtrate concentrates
   2. Ascending loop: Na⁺/Cl⁻ pumped out, wall impermeable to water
      → interstitium gains solute, filtrate loses solute
   3. The added solute raises the gradient → more water leaves
      the descending limb → more solute available → step 2 is stronger
   4. Loop: small single effect multiplied into a large gradient (1200)
```

The single effect (salt pumped out of the ascending limb) is small. The **U-turn geometry plus flow** turns it into a 4-fold gradient. This is the mechanism that sets the ceiling of urine osmolarity, matching the **40–1350 mOsmol/kg** range in the urine-characteristics table: 40 with maximal dilution, ~1200–1350 with maximal concentration.

### Vasa recta — the counter-current exchanger

The vasa recta are the medullary capillaries that pick up water and solute **without washing out the gradient**: blood descends, gains solute, ascends, loses solute, and leaves with the gradient intact. They **preserve the hyperosmotic environment** the multiplier built — a rescue of the gradient, not a producer of it.

---

## Section IX: Calculating Urine Formation per Day

The complete cascade from cardiac output to daily urine volume:

| Stage | Flow per minute | Derivation |
|---|---|---|
| **Renal blood flow** | **1050 mL/min** | Cardiac output ≈ **5000 mL/min**, of which **21%** flows through the kidney → `5000 * 0.21 = 1050` |
| **Renal plasma flow** | **578 mL/min** | Blood flow × (1 − hematocrit). Hematocrit 45% → plasma fraction 55% → `1050 * 0.55 = 578` |
| **GFR** | **110 mL/min** | Plasma flow × the fraction entering Bowman's capsule (**19%**) → `578 * 0.19 = 110` |
| **Urine** | **0.9 mL/min → 1296 mL/day** | GFR × the fraction **not** reabsorbed (**0.8%**) → `110 * 0.08 = 0.9 mL/min`; `0.9 * 60 * 24 = 1296 mL/day` |

```
   CARDIAC OUTPUT  5000 mL/min
         │ × 0.21
         ▼
   RENAL BLOOD FLOW  1050 mL/min
         │ × 0.55   (hematocrit 45% → plasma 55%)
         ▼
   RENAL PLASMA FLOW  578 mL/min
         │ × 0.19   (19% of plasma enters Bowman's capsule)
         ▼
   GFR  110 mL/min   ← filtrate formed
         │ × 0.008   (only 0.8% of filtrate is NOT reabsorbed)
         ▼
   URINE  0.9 mL/min
         │ × 60 × 24
         ▼
   1296 mL/day
```

### The magnitude argument

The numbers make the kidney's role explicit:

- **110 mL/min of filtrate** = **158 L/day** filtered
- **1296 mL/day** of urine = **0.8%** of the filtrate leaves the body
- **99.2% of the filtrate is reabsorbed**

```
   FILTRATE FORMED   158 L/day   (110 mL/min × 60 × 24)
   REABSORBED         ~157 L/day  (99.2%)
   URINE              ~1.3 L/day  (0.8%)
```

The kidney processes a volume an order of magnitude larger than it excretes. Urine volume is the **residual** of a reabsorption system operating near saturation, so small changes in reabsorption produce large relative changes in urine output.

The final output, **1296 mL/day**, sits inside the normal range stated in Section II (**750–2000 mL/24 h**) — the calculation reproduces the clinical range.

---


## Section X: Endocrine Control — The RAAS Pathway

Four ordered steps:

| Step | Event | Statement |
|---|---|---|
| **1** | **Renin release** | Triggered by **low blood pressure** |
| **2** | **ACE conversion** | Creates **active Angiotensin II in lungs** |
| **3** | **Vasoconstriction** | **Instantly raises blood pressure** |
| **4** | **Aldosterone** | Stimulates **sustained sodium retention** |

### The cascade

```
   LOW BLOOD PRESSURE / LOW Na⁺
              │
              ▼
   MACULA DENSEA senses low fluid flow or low Na⁺ concentration
              │
              ▼
   JUXTAGLOMERULAR CELLS secrete renin → into blood
              │
              ▼
   RENIN acts on ANGIOTENSINOGEN (liver releases angiotensinogen into blood)
              │
              ▼
          ANGIOTENSIN I
              │
              ▼
   ACE (angiotensin-converting enzyme, in pulmonary blood / lungs)
              │
              ▼
          ANGIOTENSIN II  ──────────▶ WIDESPREAD VASOCONSTRICTION (instant ↑ BP)
              │
              ▼
   ADRENAL CORTEX → ALDOSTERONE
              │
              ▼
   Na⁺ uptake on the apical membrane of DCT & collecting duct cells
   (sustained sodium retention)
```

The diagram adds the parallel arm: **ADH causes aquaporins to move to the collecting duct plasma membrane, increasing water reabsorption**.

### Two timescales, one axis

Step 3 and step 4 act on the same variable — blood pressure/volume — at two different speeds:

```
   VASOCONSTRICTION   fast, instant      → raises pressure by vessel tone
   ALDOSTERONE        slow, sustained     → raises pressure by Na⁺ (and so water) retention
```

The system therefore has an immediate lever (vascular tone) and a durable lever (sodium inventory). Angiotensin II is the node that drives both.

### How RAAS closes back onto the kidney

The pathway is a **feedback loop through the kidney's own anatomy**:

- **Macula densa** — the sensor, at the point where the tubule passes the glomerulus
- **Juxtaglomerular cells** — on the afferent arteriole, the vascular gate that Section VI identified as the GFR control lever
- **Aldosterone's target** — the **DCT and collecting duct**, the exact segment Section VII assigned to "fine-tunes calcium and sodium"
- **ADH's target** — collecting duct **aquaporins**, the water channel that lets the medullary gradient built by the countercurrent multiplier actually be used

So the gradient is built by the countercurrent multiplier (Section VIII), and ADH decides whether the filtrate is allowed to use it. Without ADH, dilute urine; with ADH, concentrated urine up to the 1200 mOsmol/kg ceiling.

---

## Master Synthesis — Anatomy → Filtration → Modification → Concentration → Control

```
   ANATOMY            FILTRATION          MODIFICATION        CONCENTRATION     CONTROL
   ────────           ──────────          ────────────        ─────────────     ───────
   Cortex:            NFP = 10 mm Hg      PCT 100% glucose    Countercurrent    RAAS
     glomeruli         GBHP 55 /           amino acids         multiplier        renin → Ang II
   Medulla:           BCOP 30 / CHP 15    Loop water + Na⁺    gradient          vasoconstriction
     pyramids,                             DCT Ca²⁺, Na⁺       300→1200          aldosterone
     loops of Henle                        Secretion:          mOsmol/kg         ADH aquaporins
   Nephrons:                                toxins, H⁺,        Vasa recta
     1 million                             drugs                preserves it
   Pelvis → ureter
```

**Design logic of the chapter:**

1. **Structure is zoning.** Cortex = filtration, medulla = concentration, pelvis = conduit. The nephron's path (cortex → medulla → cortex) is what makes the countercurrent geometry possible.
2. **Filtration is a pressure balance, not a secretory act.** NFP = 55 − 30 − 15 = **10 mm Hg**. Only hydrostatic and osmotic forces are involved; the arteriolar gates set GBHP, so GFR is a vascular variable.
3. **Reabsorption is near-total, so urine is the residual.** 110 mL/min filtrate → 0.8% survives as urine → 1296 mL/day, inside the stated 750–2000 mL/24 h range. ~158 L/day filtered, ~1.3 L/day excreted.
4. **Segment specialisation is explicit:** PCT = bulk recovery of organics; Loop = water and Na⁺ extraction; DCT = fine-tuning of Ca²⁺ and Na⁺; secretion = active disposal of toxins, H⁺, K⁺, NH₃, creatinine, drugs.
5. **Concentration needs a gradient and a gate.** The multiplier produces the 300→1200 mOsmol/kg gradient; the vasa recta preserve it; ADH decides whether water uses it. This is what makes the 40–1350 mOsmol/kg urine range physically possible.
6. **Control is hormonal and loops back onto the anatomy.** Low BP/low Na⁺ is sensed by macula densa, renin is released by juxtaglomerular cells on the afferent arteriole, aldosterone acts on the DCT and collecting duct, ADH acts on collecting-duct aquaporins — every control point sits on a structure named earlier in the chapter.
7. **Urine is the readout of the pipeline.** The urinalysis panel (protein, glucose, blood, nitrites, ketones, bilirubin) maps to pipeline stages: filtration-barrier integrity, reabsorptive ceiling, tract infection, metabolic state.

---

## Related Materials

- [[Chapter 02 - Homeostasis]] — the kidney is presented as a homeostatic regulator (function 3), not just an excretory organ
- [[Chapter 03 - Cell Membranes]] — the Na⁺/K⁺ ATPase, secondary active cotransport, and aquaporins in the tubule cell are membrane-level transport mechanisms
- [[Chapter 04 - The Digestive System]] — parallel organ-system treatment: absorption/secretion architecture
- [[Chapter 05 - Cutaneous Biology]] — the skin competes with the kidney for water excretion (environmental temperature, sweating)
- [[Chapter 01 - Introduction to Physiology and Immunology]]
- Source: `_pdf/Chapter 06 - The Urinary System.pdf` (11 pages, PowerPoint export, dated 2026-11-01)
