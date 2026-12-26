---
tags:
  - protenz
  - cheat-sheet
  - final
---

# 08 — Final Exam Cheat-Sheet (Modules 01–07)

**Module:** 08
**Parent:** [[00_MOC_Prot_and_Enzyme|Index / MOC]] | **Previous:** [[07_Protein_and_Enzyme_Analysis|07 — Protein & Enzyme Analysis]]
**Topics:** Exam compression of modules 01–07: central dogma & amino acids, structure & folding, catalysis & kinetics, recovery, purification & preservation, immobilization, analysis.

Outlines + comparison tables. One block per module, 07 → 01. Bench procedures live in the lab notes, not here.

---

## Module 07 — Protein & Enzyme Analysis

1. **What PAGE answers** — molecular weight in kDa against standards; predict S–S-bond tertiary structure; predict quaternary structure.
2. **Gel chemistry** — acrylamide = monomer; methylenebisacrylamide = cross-linker; persulfate = radical initiator; TEMED = catalyst. Polymerization is endothermic: cast at room temperature, refrigerate only after the gel solidifies.
3. **Migration physics** — $v = Ez/f$ with $f = 6\pi\eta r$. Velocity rises with charge $Z$, falls with radius $r$ and medium viscosity $\eta$; inversely proportional to molecular weight.
4. **Denaturing vs native** — SDS-PAGE strips activity and separates on molecular weight only; native PAGE keeps activity and separates on charge, shape, and size.
5. **SDS + β-mercaptoethanol** — one SDS binds two residues, so charge is proportional to size and migration depends on size only (small = fast); β-ME is the reducing agent that breaks S–S bonds within and between chains.
6. **Gel pore size (T/C)** — $T$ = %acrylamide + %bis, $C$ = %bis. Higher %T → smaller pores. Range 6–15 %: the smaller the protein, the higher the gel concentration.
7. **Laemmli stacking** — stacking gel Tris-HCl pH 6.8, resolving gel pH 8.8, electrode buffer Tris-glycine pH 8.3. Glycine (pK₁ 2.3, pK₂ 9.6) is neutral and slow at pH 6.8; the glycine and Cl⁻ fronts trap and stack proteins at the start line before separation.
8. **Native PAGE run** — no SDS/β-ME; proteins keep tertiary/quaternary structure and migrate on total surface charge; they can show catalysis or ligand binding. Run parallel gels: one stained to locate bands, one unstained to test activity. Lane comparison (native vs SDS vs SDS+β-ME) reveals tertiary and quaternary structure.
9. **MW by $R_f$** — $R_f = R_{\text{protein}} / R_{\text{dye}}$ (bromophenol blue dye front, M = 500 Da). Plot log $M_r$ of standards against migration distance; interpolate the unknown. Standards: myosin 200,000 / β-galactosidase 116,250 / phosphorylase b 97,400 / BSA 66,200 / ovalbumin 45,000 / carbonic anhydrase 31,000 / soybean trypsin inhibitor 21,500 / lysozyme 14,400.
10. **Western blot purpose** — identifies the correct, active spatial folding via antigen–antibody binding (same logic as ELISA: target = antigen, antibody raised against an epitope); needs a commercial antibody; sensitivity ≥ 0.1 ng; signal as color, fluorescence, or radioactivity; gel is NOT CBB-stained; bands transfer to a membrane.
11. **Western steps** — (1) denature in SDS without β-ME; (2) separate by SDS-PAGE, gradient gel preferred; (3) choose membrane: nitrocellulose (hydrophobic) or PVDF (hydrophobic + polar), pores 0.1/0.2/0.45 µm — 0.1–0.2 µm for proteins < 20 kDa; (4) electrotransfer, hydrophobic binding, salt in running buffer, methanol added for nitrocellulose; (5) block with BSA or skim milk; (6) primary antibody, then enzyme-conjugated secondary (alkaline phosphatase or peroxidase), wash unbound; (7) develop with substrate — ALKP + NBT/BCIP gives monochromatic color, or fluorescence/chemiluminescence; (8) compare blotted bands with the SDS-PAGE gel.
12. **2DGE** — dimension 1: isoelectric focusing (IEF) in a pH gradient; proteins migrate until pH = pI, giving pI determination. Dimension 2: the IEF gel sits on top of the SDS-PAGE gel; plot of decreasing $M_r$ (vertical) vs decreasing pI (horizontal). Stain with Coomassie or fluorescent dye to compare samples.
13. **pI anchors (TABLE 3-6)** — pepsin < 1.0; egg albumin 4.6; serum albumin 4.9; urease 5.0; β-lactoglobulin 5.2; hemoglobin 6.8; myoglobin 7.0; chymotrypsinogen 9.5; cytochrome c 10.7; lysozyme 11.0.
14. **MALDI-TOF/MS** — apply matrix to sample, dry; laser pulse ionizes; ions pass extraction/earth grids, drift region, then a field-free flight tube; flight time depends on ion mass; detector spectrum compared against a library of known substances.
15. **Qualitative activity** — agar plate: drop enzyme sample on substrate-containing agar; a clear zone forms as substrate disappears (zone grows 0 h → 72 h). Zymogram: native-PAGE gel sandwiched onto a substrate layer; a clear band marks the enzyme position.
16. **Beer–Lambert** — $\log I_0/I = \varepsilon(\lambda) \cdot L \cdot c$: absorbance (OD) is linear in concentration; $L$ = cuvette path (usually 1 cm); $\varepsilon$ = molar absorption coefficient (M⁻¹ cm⁻¹). Light path: source → filter → cuvette → detector.
17. **Direct A₂₈₀** — absorption comes from Trp and Tyr (Phe negligible; Trp > Tyr); quick and easy; max measurable 4 mg/mL; less accurate than colored assays; DNA interferes. Corrections: mixed sample mg/mL = OD₂₈₀; purified with known $\varepsilon$: mg/mL = OD₂₈₀/$\varepsilon$; DNA/RNA-contaminated: mg/mL = 1.55·OD₂₈₀ − 0.76·OD₂₆₀.
18. **Protein quantification assays** — comparison table below.
19. **Activity unit (U)** — amount of enzyme converting 1 µmol substrate (or producing 1 µmol product) per minute at specified temperature and pH.
20. **Assay modes** — DISCONTINUOUS: stop the reaction after a set time, then measure substrate consumed/product formed. CONTINUOUS: measure continuously over time.
21. **Bromelain/casein example** — Folin–Ciocalteu tyrosine release; tyrosine standard 45 mg/100 mL; IU = µg tyrosine released per minute; total activity = (450 × 0.5 × ΔOD_M) / (10 × ΔOD_T × 0.2) UI/mL.

| Assay | Chemistry | Read at | Range / sensitivity | Watch for |
| :--- | :--- | :--- | :--- | :--- |
| **A₂₈₀** | Trp/Tyr absorbance | OD₂₈₀ | ≤ 4 mg/mL | DNA interference; use the 1.55/0.76 correction |
| **Biuret** | Cu²⁺ binds peptide bonds; purple complex (K/Na-tartrate stabilizes) | 540–560 nm | 1–10 mg/mL | low sensitivity; Gornall 1949; basis of Lowry and BCA |
| **BCA** | Cys/cystine/Tyr/Trp reduce Cu²⁺ → Cu⁺; 2 bicinchoninic acid (BCA) molecules chelate Cu⁺, purple | 562 nm | — | reducing agents in the sample make it inaccurate |
| **Lowry** | Cu⁺ + Folin (phosphomolybdic/phosphotungstic) acids → deep blue | 500–750 nm | < 0.2 mg/mL | more sensitive than Biuret; Lowry 1951 |
| **ELISA** | antigen–antibody + enzyme label; OD ∝ concentration | colored product | < 1 ng / 100 µL | formats: direct, indirect, sandwich, competitive |

---

## Module 06 — Enzyme Immobilization

1. **Five benefits** — simplify separation of enzyme from product; stop the reaction by removing the biocatalyst without denaturing it; enable reuse and lower cost; may improve thermal/operational stability; enable multi-enzyme cascades (enzymes fixed in one place pass intermediates directly).
2. **Caveat** — immobilization can alter enzyme properties; outcome depends on support and method; activity per gram usually drops while lifetime, reuse, and product cleanliness improve.
3. **Food & industry enzymes** (source) — amylase (bacteria/fungi; textiles: remove starch sizing); protease/lipase (bacteria/fungi; leather: hide processing); papain/bromelain (plants; meat tenderizing); chymosin (calf or microbial/recombinant; cheese: cleaves κ-casein, coagulates milk); pectinase (fungi; juice/wine clarification); invertase (yeast; confectionery: sucrose → glucose + fructose); glucose isomerase (bacteria; glucose → fructose sweeteners); lactase (fungi/bacteria; dairy desserts, reduces crystallization). Immobilization is process-dependent: glucose isomerase runs immobilized in a packed bed, papain is used free.
4. **Biotech enzymes** — baking (amylases, lipases, glucose oxidase); detergents (alkaline proteases, lipases hydrolyze stains); biosensors (glucose oxidase on an electrode — immobilization by definition); diagnostics (ALP, peroxidase as enzyme labels in ELISA); pharma (reductases, isomerases, dioxygenases — stereoselective synthesis of one enantiomer).
5. **Method tree** — Entrapment (gel, fibre, microencapsulation: physical confinement, no covalent bond) vs Support binding ((bio)affinity, physical adsorption, ionic, covalent) plus Cross-linking (covalent enzyme–enzyme aggregates; forms: crystallization, direct co-crystallization, copolymerization after chemical modification).
6. **Strength ladder** — physical adsorption weak (high leakage) < ionic binding weak–moderate (salt/pH sensitive) < covalent binding strong (low leakage, most likely to damage the active site); (bio)affinity = strong specificity, released by competition; cross-linking strong, no support needed; adsorption is the mildest and least durable.
7. **Entrapment mechanism** — porous matrix or membrane retains the enzyme while substrates and products diffuse; formats: gel (cross-linked lattice), fibre (fibrous matrix), microcapsule (membrane shell). Materials: alginate, agar, κ-carrageenan, collagen, cellulose, synthetic polymers (mix enzyme + polymer solution, then gel/polymerize); porous silica or ceramics — if surface interactions dominate, it is adsorption, not entrapment.
8. **Entrapment limitations** — enzyme leakage if pores/capsules are oversized; diffusion limits substrate access and product release (apparent $K_m$ rises with matrix thickness); beads weaken or swell; activity/stability depend on enzyme, matrix, conditions. Fixes: optimize pore size and bead dimensions, or switch to surface binding/membrane.
9. **Ca–alginate beads** — drip 1–2 % sodium alginate + enzyme through a needle into a 2 % CaCl₂ bath (≈ 0.18 M); droplets gel on contact into beads; chemistry: $2\,\text{Alg-COO}^-\text{Na}^+ + \text{Ca}^{2+} \rightarrow (\text{Alg-COO}^-)_2\text{Ca}^{2+} + 2\,\text{Na}^+$ — Ca²⁺ bridges two carboxylates into a cross-linked lattice; optimize bead composition and curing conditions.
10. **Fluidized-bed reactor** — feed in continuously, product out; upward flow suspends enzyme-bearing particles; improves mixing, removes channelling; suitability depends on fluid viscosity; shear and particle abrasion limit catalyst lifetime.
11. **Packed-bed / recycle reactor** — stationary bed in a column; substrate flows through, product exits continuously; monitor pressure drop, channelling, mass-transfer limits; a recycle stream re-passes effluent to raise conversion; no bead abrasion, but bead-surface transfer is diffusion-limited.
12. **Adsorption case study** — disperse 50 mg carrier in 1 mL of 50 mM glycine buffer pH 8 with NPST-AK15 protease; incubate overnight at 4 °C with gentle shaking; recover particles by centrifugation, wash twice, collect unbound enzyme; measure protein in unbound fractions and washings; assay free and immobilized activity; activity-based immobilization yield = activity on particles / activity offered (protein loading counts mass; denatured orientation still adsorbs). Record × g, rotor, and time when reproducing.

---

## Module 05 — Protein Purification & Preservation

1. **Chromatography principle** — separates mixture components as they pass over a solid support; mobile phase = liquid buffer carrying the sample, stationary phase = packed gel; components interact with the gel to different extents, so they leave at different rates.
2. **Purity metric** — assessed by specific activity (units/mg protein).
3. **Instrument line** — reservoir → safety loop → column → detector (UV A₂₈₀) → fraction collector; the safety loop keeps packed gel from being pushed out when flow stops.
4. **Gels** — porous beads of polysaccharide (agarose, dextran) or polyacrylamide; beads absorb buffer and swell, so the settled bed volume is swollen, not dry; pore size defines each grade's separation range.
5. **Four methods, one crude feed** — IEX (net charge/pI), HIC (surface hydrophobicity), affinity (specific binding, $K_d$) are capture or intermediate steps; SEC binds nothing, so it is the final polishing step. Selection table below.
6. **Orthogonal sequence** — AS precipitation → HIC → desalting/buffer exchange → IEX → SEC. Each step selects on a different physical property; HIC first because the AS pellet redissolves in high-salt buffer (HIC's binding condition); desalting because IEX needs low ionic strength; SEC last (isocratic, native).
7. **Column workflow (7 steps)** — pack → equilibrate with buffer → prepare sample in the same buffer (else binding conditions change at the bed surface) → load → wash unbound proteins → elute target with elution buffer → monitor fractions by A₂₈₀ or activity assay.
8. **Chromatogram phases** — Equil → Loading/flow-through (OD plateau 2.0–2.7, drops once load enters the bed) → Wash → Elution (peak ≈ 24 CV) → Strip (sharp peak ≈ 33 CV, removes too-tightly bound material) → Sanitization/store; x-axis is column volumes (CV), so phase boundaries hold for any column size.
9. **IEX charge rule** — pH < pI: protein positive; pH > pI: protein negative. Cation exchanger bears (−) groups and binds positive proteins; anion exchanger bears (+) groups and binds negative proteins; the gel name names the ion it binds/exchanges. Choose the gel from pI AND the protein's pH stability range.
10. **IEX matrices & groups** — polystyrene/polyacrylic/polyphenolic resins; cellulose; dextran (Sephadex) or agarose (Sepharose). Basic (+) groups (weak/medium/strong) → anion exchangers; acidic (−) groups → cation exchangers.
11. **IEX conditions** — short gel bed; low-ionic-strength buffer 10–50 mM at load (salt ions compete for charged groups); load only 10–20 % of maximum binding capacity (overloading saturates the bed and protein breaks through).
12. **IEX elution** — linearly increasing salt gradient (one smooth peak per binding strength, better resolution) or stepwise switches (cheaper, coarse 2–4 cv cuts, 4 cv high-salt wash, 5 cv re-equilibration); proteins elute in order of binding strength, weakly bound first; same-charge-as-resin proteins do not bind and come out in the flow-through.
13. **pI from sequence (worked slide)** — peptide Met-Ala-Asn-Cys-His-Glu-Ser-Thr-Glu-Arg with pKa His 6.0, Glu 4.1 ×2, Cys 8.3, Arg 12.5, N-term 8.0, C-term 3.1: slide result pI = ΣpKa/N = 6.6; positive at pH < 6.6 (cation exchanger at pH 5.5), negative at pH > 6.6 (anion exchanger at pH 8); tabulated pKa are free-residue solution values, not shifted in-protein values.
14. **HIC operation** — basis: hydrophobic patches on the protein surface vs hydrophobic ligands on the gel; load in high salt (usually 1–1.5 M ammonium sulfate), elute on a decreasing salt gradient; least hydrophobic/weakly bound elutes first; slide order: cytochrome C → RNase A → lysozyme → α-chymotrypsin (increasing hydrophobicity).
15. **HIC advantages** — large sample volumes; tolerates high ionic strength straight after AS precipitation (no desalting needed); mild, non-denaturing, protein elutes in low salt; resolves hydrophobicity variants of the same protein; load/wash order is the inverse of IEX.
16. **Affinity design rule** — weak but highly specific, reversible interaction between target and immobilized ligand; only the target is retained, the rest washes through; conditions strong enough to capture, mild enough to release. Highest capacity for purity per step (final AC step in the slide table: 1,500-fold).
17. **Affinity ligands** — antigen → antibodies; antibody → antigens; carbohydrate → sugar-binding proteins (lectins, IgM); substrate or substrate analog → enzymes; reversible inhibitor → enzymes; metal ion Ni²⁺/Co²⁺ (IMAC) → His-tagged recombinant proteins.
18. **Affinity elution** — competing ligand with higher affinity at high concentration (gentlest: free ligand competes the target off); acidic or alkaline pH (denaturation risk — neutralize fractions immediately); or high-salt buffer.
19. **Affi-Gel Blue (dye ligand)** — agarose covalently coupled to Cibacron Blue F3GA dye; ≥ 1.9 mg dye/mL gel; binds ~11 mg albumin/mL gel; 50–100 mesh (150–300 µm); the dye mimics NAD⁺ and binds dinucleotide-binding sites, purifying nucleotide-dependent enzymes; elute with NAD⁺/ATP; can also act non-specifically as IEX or HIC medium (charged groups + aromatic planar ring).
20. **SEC operation** — beads with pores of defined size; separation by molecular size (hydrodynamic radius); large molecules are excluded from pores and elute first; native-state method: no binding, no salt gradient, isocratic buffer; estimates native (assembled oligomer) mass with calibration standards, not the SDS-PAGE subunit mass; also used for desalting and buffer exchange (the G-25 spin column is SEC chemistry with the target in the void).
21. **SEC practical limits** — resin grade sets the fractionation range; void volume fraction $V_0/V_t \approx 0.33\text{–}0.375$; load ≤ 1–2 % of column volume.
22. **Purification table math** — specific activity = total activity / total protein; purification fold = SA_step / SA_crude; yield = activity_step / activity_crude. Report all four numbers (activity, SA, yield, fold) at every step.
23. **Slide table results** — raw inputs (volume mL / protein mg / activity U): crude 1,400 / 10,000 / 100,000; AS 280 / 3,000 / 96,000; IEX 90 / 400 / 80,000; SEC 80 / 100 / 60,000; affinity 6 / 3 / 45,000. Derived SA: 10 → 32 → 200 → 600 → 15,000; folds 3.2 / 20 / 60 / 1,500; yields 96 / 80 / 60 / 45 %; volume shrinks 240-fold (1,400 → 6 mL). Every step loses activity but raises specific activity — purification trades yield for purity; the affinity step is where purity jumps (25-fold in one step) because selectivity, not capacity, is its mechanism.
24. **Storage conditions** — 4 °C: ~1 month, many uses, sterile conditions or antimicrobial agent required (microbes grow); −20 °C with 25–50 % glycerol or ethylene glycol: ~1 year, stays liquid (freezing point lowered), no ice; deep-frozen −20 to −80 °C or liquid nitrogen: years, single-use aliquots (freeze–thaw denatures); lyophilized: years, divided into single-use vials (moisture re-enters once opened).
25. **Stabilizing additives** — cryoprotectants glycerol/ethylene glycol 20–50 %; protease inhibitors; antimicrobials sodium azide 0.02–0.05 % (w/v) or thimerosal 0.01 %; metal chelator EDTA 1–5 mM (blocks heavy-metal-catalyzed Cys oxidation); reducing agents DTT or β-mercaptoethanol 1–5 mM (protects –SH); carrier protein BSA 1–5 mg/mL (0.1–0.5 %) when protein < 1 mg/mL — dilute multi-subunit proteins adsorb irreversibly to container surfaces and lose activity.
26. **Additive traps** — azide inhibits peroxidase/HRP (never in HRP-based assays); glycerol raises apparent ionic strength and interferes with IEX (add for storage, not for purification steps).
27. **Antibody storage** — typical ~1 mg/mL; 4 °C stable days to weeks; −20 °C with 50 % glycerol/ethylene glycol for months to 1 year, avoid freeze–thaw, antimicrobial optional; conjugates: −20 °C + glycerol, 1–2 years, single-use aliquots; example: Pierce stabilizer keeps peroxidase conjugates 18 months at 4 °C even at 10 ng/mL.
28. **Five key takeaways** — know the target (location, stability, pI, size, activity, affinity); recover and clarify (limited resolution); combine orthogonal separations (charge / hydrophobicity / binding / size); track performance (activity, SA, yield, fold at every step); preserve activity (temperature, additives, no repeated freeze–thaw).

| Method | Separation basis | Binding conditions | Elution | Typical role |
| :--- | :--- | :--- | :--- | :--- |
| **IEX** | net charge | low ionic strength; pH away from pI | increase salt or change pH | capture / intermediate |
| **HIC** | surface hydrophobicity | high salt (1–1.5 M AS) | decrease salt | intermediate |
| **Affinity** | specific ligand binding | conditions favor binding | competing ligand, pH, or salt | capture; high purity |
| **SEC** | molecular size | no binding | isocratic buffer | polishing / desalting |

---

## Module 04 — Protein & Enzyme Recovery Techniques

1. **Why recovery is hard** — proteins are thermodynamically metastable macromolecular assemblies prone to denaturation, aggregation, autolysis, and proteolytic cleavage; engineer the whole workflow around preserving catalytic activity and native conformation.
2. **Three-stage workflow** — Release (disrupt cells with minimum shear, extract into cold protective buffer, clarify coarse debris immediately) → Enrich (fractional precipitation, redissolve pellet in the smallest practical volume) → Condition (desalt/dialyze, buffer-exchange into the downstream mobile phase, clarify by 0.22/0.45 µm filtration to protect resin beds).
3. **Protective extraction buffer** — controlled pH at the native optimum, osmolarity, ionic strength; reducing agents DTT/β-mercaptoethanol prevent non-native disulfide crosslinking; protease inhibitors PMSF and EDTA (metalloproteases); glycerol as cryoprotectant/polyol.
4. **Know-your-target checklist** — location in the source (intracellular: cytoplasm, inner/outer membrane, periplasm, mitochondria; or extracellular); solubility, molecular mass, 3D structure, oligomeric state, pI, ligand affinity; catalytic activity plus a reliable assay; inhibitors; oxidation and protease susceptibility; cofactors, metal ions, pH and temperature stability.
5. **Barriers by sample type** — animal: ECM, collagen/elastin, adipose → mince/dice cold at 4 °C, trim connective tissue, avoid foaming (surface denaturation); plant: rigid cellulose/hemicellulose wall, pectin, polyphenols → snap-freeze, pulverize under liquid N₂, add PVPP to adsorb polyphenols, inhibit PPO browning; yeast/fungi: β-glucan/chitin/mannoprotein wall → lyticase/zymolyase or high-shear bead milling with osmotic support (sorbitol/sucrose); bacteria: peptidoglycan sacculus (thick Gram+, thin + outer membrane Gram−) → wash pellet, control biomass density and lysate viscosity (genomic DNA).
6. **CFPS extract pipeline** — cell lysis (high-pressure homogenization or sonication) → centrifugation removes debris and chromosomal DNA → clarify and store; Path A liquid-coupled: add energy substrates (ATP/GTP/NTPs) + DNA plasmid; Path B on-demand: lyophilize pellets co-packaged with DNA constructs, rehydrate with water/buffer (Vilkhovoy et al., 2020).
7. **Mechanical grinding** — coarse, fibrous, resilient tissue (muscle, leaves, roots, seeds); chilled mortar and pestle with quartz sand/alumina, Waring blender, or Polytron rotor-stator; pulverize frozen under liquid N₂ (~−196 °C) so water is glass-solid and walls shatter without autolysis; pre-chill hardware to ≤ 4 °C; work in 10–15 s bursts with ice cooling to stop frictional heat.
8. **Sonication mechanism** — 20–50 kHz electrical energy becomes acoustic vibration via piezoelectric transducer; cavitation: rarefaction pulls dissolved gas into microbubbles → at resonance size, compressive cycles collapse them violently → microjets and shock waves give shear stress $\tau > 10^3$ MPa that rips lipid bilayers and peptidoglycan.
9. **Sonication rules & modalities** — always pulsed (2–5 s ON, 5–10 s OFF) in an ice-water slurry. Direct probe: high intensity at the tip, sharp gradient, high aerosol/cross-contamination risk, localized heat; cup horn/bath: diffuse intensity via water bath, negligible aerosol, moderate heating; Covaris AFA: focused acoustic zone, strictly isothermal (refrigerated circulation), zero contact/cross-contamination.
10. **Detergent chemistry** — amphiphilic surfactants intercalate into membranes, solubilize bilayers, form mixed detergent-lipid-protein micelles above the CMC. Triton X-100 (non-ionic, octylphenol ethoxylate): mild, disrupts lipid-lipid/lipid-protein contacts without breaking native fold — ideal for functional enzymes and membrane proteins; SDS (anionic): strong denaturant, binds ~1.4 g/g protein stoichiometrically, linearizes chains with uniform negative charge, destroys activity (standard for SDS-PAGE); CHAPS (zwitterionic sulfobetaine steroid): intermediate, rigid ring blocks deep denaturation, retains native quaternary complexes and activity, high CMC (~8 mM) so easy to dialyze out.
11. **Enzymatic lysis** — lysozyme cleaves β(1→4) glycosidic bonds between NAM and NAG in bacterial peptidoglycan; zymolyase/lyticase cleave β(1→3)-glucan in yeast walls; cellulase/pectinase hydrolyze plant polysaccharides. Pros: gentle, zero shear, preserves labile complexes; cons: 15–60 min incubation latency, temperature trade-off (25–37 °C vs 4 °C stability), cost, and a foreign protein impurity to remove downstream.
12. **RCF formula** — $\text{RCF} \approx 1.118\times10^{-5} \cdot r_{\text{cm}} \cdot (\text{RPM})^2$, expressed in × g; $r_{\text{cm}}$ = radius from spindle to tube bottom/outer edge.
13. **Rotors** — fixed-angle (20–45° slots): short path, particles strike the outer wall and slide to the outer base — fast, high-efficiency pelleting of cells/debris/precipitates, but smeared wall pellet that can resuspend on pour-off; swing-out (buckets hang vertical, swing to 90° horizontal): long path through the full fluid column — slower, but flat compact pellet at the bottom for clean decanting, and the required geometry for density gradients.
14. **Differential centrifugation** — 500 × g, 10 min → pellet 1: whole cells, nuclei, coarse cytoskeleton; 10,000 × g, 20 min → pellet 2: mitochondria, lysosomes, peroxisomes, chloroplasts; 100,000 × g, 60 min (ultracentrifuge) → pellet 3: microsomes (ER fragments), small vesicles, ribosomes; final supernatant = cytosol with soluble enzymes.
15. **Density-gradient centrifugation** — sample layered on a pre-formed sucrose/glycol gradient (e.g., 15–30 %); particles migrate until they band; resolution by sedimentation rate (size and mass), not pelleting; native state preserved, small volumes; needs a gradient maker and a swing-out rotor (the long fluid column is what lets bands form); fill → load on top → spin → pipette off bands from the top.
16. **Centrifuge classes** — low-speed benchtop: 5–10 k RPM, 5–7 k × g, ambient/refrigerated (cells, bacteria, nuclei, dense precipitate flakes); high-speed: 20–28 k RPM, 60–100 k × g, refrigerated sealed (most protein precipitates, partial membrane fractions, large viruses); ultracentrifuge/micro-ultra: 100–150 k RPM, 800–900 k × g, high vacuum + armored casing (membranes, ribosomes/polysomes, macromolecules/DNA, viruses).
17. **Spin-column ultrafiltration** — semi-permeable membrane with a Molecular Weight Cut-Off (3/10/30/100 kDa) retains molecules above the rating, passes solvent, salts, small peptides; golden rule: MWCO ≤ MW_target/3 guarantees > 95 % retention; centrifugal diafiltration exchanges buffer in 2–3 wash cycles without dialysis delays; fast, large volumes concentrated quickly, most economical concentration + partial purification at once; far gentler than vacuum evaporation for heat-sensitive proteins.
18. **Membrane hydrodynamics & devices** — angled membranes shear along the surface, thinning the boundary layer (δ_C < δ_F), reducing concentration polarization and fouling; flat membranes run as stirred cells (gas pressure drives flow, magnetic stirring limits polarization); TFF runs feed parallel and sweeps retained molecules away (high flux) while dead-end filtration builds a filter cake (flux drops); a faster device is worthless if protein leaks — a colored filtrate means protein loss.
19. **Industrial clarification flow** — fermenter → centrifugation → precoat filters → microfiltration (0.22–0.45 µm) or ultrafiltration (kDa-rated) → finishing & formulation.
20. **G-25 spin-column desalting** — Sephadex G-25: proteins are excluded from gel pores and elute FIRST, salts enter the pores and elute later; three operations — equilibrate by centrifugation, load protein-in-salt on the bed, centrifuge and collect protein below; ~5-minute purification; contrast with ultrafiltration (which keeps protein by retention and passes salt into the filtrate — G-25 splits them into different fractions by path length).
21. **Dialysis** — bag sits in buffer; small molecules (salts, precipitants) diffuse out down the gradient until equilibrium; cutoff set by pore size (MWCO); uses: desalting and buffer exchange; practical: buffer volume ≥ 100× sample, change buffer 2–3 times (e.g., after 2–4 h, then overnight), 4 °C with gentle stirring; leave headspace in the tubing — water flows in as the sample concentrates.
22. **Precipitation principle** — precipitants strip the hydration shell or neutralize surface charge, so protein–protein interactions dominate and aggregates precipitate.
23. **Organic solvents** — always cold: ethanol 3 volumes ice-cold per 1 volume sample (≤ 4 °C, ideally ≤ −5 °C); acetone 4 volumes per 1 volume sample (pre-chill to −20 °C). Mechanism: solvents lower water's dielectric constant, strengthening protein-protein attraction and reducing hydration; risk: ready denaturation, especially when warm.
24. **Ammonium sulfate (AS)** — gentle, cheap, selective, the standard salting-out agent; most proteins precipitate near full saturation (~4 M); no heat on dissolving; low density (1.25 g/cm³) eases centrifugation; non-denaturing and bacteriostatic; proteins precipitate at different % saturations → fractional precipitation. Mechanism: NH₄⁺ and SO₄²⁻ sequester water, exposed hydrophobic patches associate. Serum example: 0.8 M AS → fibrinogen; 2.4 M → serum albumin.
25. **AS arithmetic** — grams of AS per litre (20 °C) to raise saturation: 0 → 20 % = 114 g/L; 0 → 100 % = 767 g/L; volume of saturated solution to add: $V_{\text{salt}} = V_0 (S_2 - S_1)/(1 - S_2)$; empirical endpoint: add salt a few grains at a time until dry crystals remain.
26. **Isoelectric precipitation** — at pH = pI net charge is zero, electrostatic repulsion vanishes, solubility is minimal (sharp minimum on the solubility-pH curve); pH > pI net negative, pH < pI net positive; precipitation is slow and incomplete but the LEAST denaturing method; example: β-lactoglobulin (pI ≈ 5.2) precipitates at pH = pI.
27. **Other precipitants** — PEG: neutral polymer, binds/excludes water (volume exclusion), little heat released, non-denaturing, often retains activity; protamine sulfate: small highly basic Arg/Lys-rich peptide, precipitates nucleic acids and nucleoprotein complexes (ribosomes), mild; heavy metal salts (Hg²⁺): cross-linking, denaturing; TCA: strong acid at ~6 % (w/v), irreversible denaturation — for ANALYSIS ONLY, never for active protein.

---

## Module 03 — Enzyme Catalysis & Kinetics

1. **What enzymes do** — macromolecular biocatalysts accelerating rates 10⁵–10¹⁷-fold without being consumed or permanently changed; vast majority are globular proteins; catalytic RNA = ribozymes (ribosome peptidyl transferase, self-splicing introns).
2. **Historical arc** — Spallanzani digestion experiments (late 18th c.) → Payen & Persoz isolate diastase/amylase → Buchner 1897 cell-free fermentation.
3. **EC classification** — table below (classes 1–6 plus translocases as EC 7).
4. **Activation energy** — the ΔG‡ barrier between ground-state reactants and the transition state (bonds half-breaking, half-forming); rate is exponential in the barrier: Eyring $k = (k_B T/h)\exp(-\Delta G^\ddagger/RT)$; Arrhenius form $k = A\exp(-E_a/RT)$ with $k_B T/h \approx 6.2\times10^{12}\ \text{s}^{-1}$ at 25 °C playing the role of $A$.
5. **Barrier math that matters** — at 25 °C, RT = 2.48 kJ/mol; cutting ΔG‡ from 100 to 80 kJ/mol multiplies rate by $\exp(20/2.48) \approx 3.2\times10^3$ (~3200×); rate is set by the highest single step (rate-determining), not the number of steps, so a lower multi-step path beats one high barrier; half-life for first-order decay: $t_{1/2} = \ln 2 / k = 0.693/k$.
6. **Equilibrium untouched** — ΔG° is fixed by reactant/product free-energy difference; since ΔG° = −RT ln K_eq, the equilibrium ratio is unaffected; enzymes lower the barrier equally in both directions, so they only speed up reaching equilibrium.
7. **Transition-state stabilization (Pauling)** — active sites are complementary to the TRANSITION state, not the ground-state substrate; E–S binding starts weak (H-bonds, electrostatic, hydrophobic, vdW); binding substrate too tightly (K_d ≪ 1) drops ES into a deep well and RAISES the effective activation barrier — the thermodynamic pitfall; optimum = moderate affinity + maximal TS stabilization.
8. **Initial-velocity protocol** — fixed [E]_T, varying [S]; monitor product/substrate by spectrophotometry; take $v_0 = d[P]/dt$ from the linear slope before significant depletion (< 10 %) or reverse reaction/product inhibition; plot the hyperbolic $v_0$ vs [S] saturation curve.
9. **Michaelis–Menten in 4 steps** — scheme E + S ⇌ ES → E + P with k₁ (M⁻¹s⁻¹), k₋₁ and k_cat (s⁻¹; k_cat = turnover number); (1) $v_0 = k_{cat}[ES]$; (2) steady state (Briggs–Haldane) $d[ES]/dt \approx 0$: formation $k_1[E][S]$ = breakdown $(k_{-1}+k_{cat})[ES]$, giving $K_m = (k_{-1}+k_{cat})/k_1$; (3) enzyme conservation $[E]_T = [E] + [ES]$; (4) substitute → $v_0 = k_{cat}[E]_T[S]/(K_m+[S]) = V_{max}[S]/(K_m+[S])$ with $V_{max} = k_{cat}[E]_T$ at saturation. The full catalytic scheme runs through an enzyme–product complex (EP) with discrete lower barriers: E + S ⇌ ES → EP ⇌ E + P.
10. **Three substrate regimes** — table below.
11. **Km as affinity metric** — when $k_{cat} \ll k_{-1}$, $K_m \approx K_d = k_{-1}/k_1$; smaller Km = higher apparent affinity.
12. **Linearisations** — Lineweaver–Burk: $1/v_0$ vs $1/[S]$, slope $K_m/V_{max}$, y-intercept $1/V_{max}$, x-intercept $-1/K_m$; Eadie–Hofstee: $v_0$ vs $v_0/[S]$, slope $-K_m$, y-intercept $V_{max}$; Hanes–Woolf: $[S]/v_0$ vs $[S]$, slope $K_m/V_{max}$, y-intercept $1/V_{max}$.
13. **Plot discipline** — the reciprocal plot is a diagnostic classifier for inhibition type from line geometry; it magnifies low-[S] scatter, so fit quantitative parameters by nonlinear regression on the hyperbola.
14. **Diffusion limit on k_cat/Km** — $k_{cat}/K_m$ is the catalytic efficiency (specificity constant, M⁻¹s⁻¹), the enzyme's substrate-capture speed. Smoluchowski collision rate $k_{coll} = 4\pi N_A (r_E + r_S)(D_E + D_S) \approx 10^{10}\ \text{M}^{-1}\text{s}^{-1}$ (r ≈ 500 pm, D ≈ 10⁻⁹ m²/s); orientation, steric gating, and barriers lower the observed ceiling to $10^8$–$10^9$; enzymes at the ceiling are kinetically perfect (diffusion-limited); far below → chemistry, not capture, is rate-limiting. Worked: 500 s⁻¹ / 20 µM = 2.5×10⁷ M⁻¹s⁻¹ = 2.5 % of the ceiling.
15. **Inhibition formalism** — E + I ⇌ EI (Ki), ES + I ⇌ ESI (Ki′); multipliers $\alpha = 1 + [I]/K_i$ and $\alpha' = 1 + [I]/K_i'$; rate law $v = V_{max}[S]/(\alpha K_m + \alpha'[S])$; apparent parameters $V_{max}^{app} = V_{max}/\alpha'$ and $K_m^{app} = (\alpha/\alpha')K_m$; boundary cases: α′ = 1 (I binds E only) → competitive; α = α′ (equal affinity) → pure noncompetitive; α = 1 (I binds ES only) → uncompetitive.
16. **Four inhibition types** — table below.
17. **Lineweaver–Burk diagnostics** — competitive lines meet on the y-axis (Vmax shared); pure noncompetitive meet on the x-axis (Km shared); uncompetitive lines are parallel; mixed intersect left of the y-axis. Worked: α = 2 doubles the slope (Km^app 20 → 40 µM) with the same y-intercept (Vmax unchanged).
18. **Affinity direction rule** — Km^app up → apparent affinity down; Km^app down → apparent affinity up (affinity is inversely related to Km).

| EC | Class | Reaction | Examples |
| :---: | :--- | :--- | :--- |
| **1** | Oxidoreductases | redox via electron/H⁻/H• transfer | dehydrogenases, oxidases, peroxidases |
| **2** | Transferases | move functional groups (phosphate, methyl, acyl) | kinases, transaminases |
| **3** | Hydrolases | cleave bonds by adding H₂O | proteases, lipases, amylases, phosphatases |
| **4** | Lyases | non-hydrolytic cleavage/forming; double bonds or rings | decarboxylases, aldolases, dehydratases |
| **5** | Isomerases | rearrange within one molecule | racemases, epimerases, mutases |
| **6** | Ligases | join two molecules using ATP cleavage | DNA ligases, synthetases, carboxylases |
| **7** | Translocases | move ions/molecules across membranes | ABC transporters, ATP synthases |

| Regime | Condition | Velocity | Order | Enzyme state |
| :--- | :--- | :--- | :--- | :--- |
| **Low [S]** | [S] ≪ Km | $v_0 \approx (V_{max}/K_m)[S]$ | 1st | mostly free enzyme; linear rate |
| **Half-saturation** | [S] = Km | $v_0 = V_{max}/2$ | mixed | half the active sites occupied |
| **Saturated [S]** | [S] ≫ Km | $v_0 \approx V_{max}$ | 0th | fully saturated; plateau set by k_cat |

| Type | Binds | Vmax | Km | k_cat/Km | Reversed by [S]? |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Competitive** | free E (active site); EI dead-end | unchanged | up (αKm) | down | yes |
| **Pure noncompetitive** | E and ES, equal affinity | down (Vmax/α) | unchanged | down | no |
| **Uncompetitive** | ES only → ESI | down (Vmax/α′) | down (Km/α′) | unchanged | no |
| **Mixed** | E and ES, unequal affinity | down | up or down | down | no |

---

## Module 02 — Protein Structure & Folding

1. **Native fold** — the thermodynamically most stable, lowest-free-energy (ΔG < 0) functional conformation; 3D structure dictates biological function.
2. **Entropy ledger** — folding slashes chain conformational entropy (ΔS_chain ≪ 0); the cost is paid by favorable enthalpy (ΔH < 0) and solvent entropy gain (ΔS_solvent ≫ 0).
3. **Driving forces** — hydrophobic effect FIRST: burying nonpolar side chains releases ordered clathrate water into bulk, ΔS_water > 0; backbone H-bonds drive secondary structure; van der Waals dispersion from dense core packing adds massive collective stabilization; salt bridges (Arg⁺/Lys⁺ with Asp⁻/Glu⁻) are strongest when buried in the low-dielectric core.
4. **Peptide bond** — resonance gives ~40 % double-bond character between C–N: rotation restricted, six atoms coplanar (Cα1–C(=O)–N(H)–Cα2); far less hydrolysis-prone than esters; permanent dipole ≈ 3.7 Debye; conformation > 99.6 % trans to avoid R-group clashes (proline exception: ~6 % cis).
5. **α-helix metrics** — right-handed for L-amino acids; intrachain H-bond C=O_i ··· H–N_{i+4}; 3.6 residues/turn; pitch 5.4 Å; rise 1.5 Å/residue; backbone-only diameter 4–5 Å, outer diameter with side chains 10–12 Å; core too tight for water or side chains; R groups project outward and slightly toward the N-terminus.
6. **Helix dipole & capping** — parallel peptide dipoles sum along the axis: δ+ at the N-terminus, δ− at the C-terminus; acidic residues (Asp⁻, Glu⁻) favor the N-terminus, basic (Lys⁺, Arg⁺) the C-terminus, neutralizing the terminal dipoles.
7. **Formers vs breakers** — Ala and Leu form best (small, unbranched); Pro breaks (rigid pyrrolidine locks φ ≈ −60°, lacks the backbone amide H for bonding, kinks the helix); Gly breaks (high conformational entropy makes the rigid backbone unfavorable).
8. **Face spacing & amphipathic helices** — residues 3–4 apart (i, i+3/i+4) sit on the same helical face: opposite charges (Glu⁻···Lys⁺) stabilize, like charges repel, Phe/Tyr/Trp stacks stabilize; hydrophobic residues every 3–4 residues create an amphipathic helix — apolar face buried in core or membrane, polar face toward solvent.
9. **Helix reads DNA** — the 10–12 Å outer diameter matches the B-form DNA major groove (~12 Å width and depth); outward side chains contact base pairs in sequence-specific DNA-binding proteins (transcription factors, zinc fingers, helix-turn-helix).
10. **β-sheet** — fully extended pleated zig-zag strands (φ ≈ −120 to −140°, ψ ≈ +120 to +140°); inter-strand C=O ··· H–N H-bonds; side chains alternate strictly above and below the sheet plane.
11. **Antiparallel vs parallel** — table below.
12. **β-turns** — reverse chain direction 180° across 4 residues; connect antiparallel strands and motifs; stabilized by the C=O_i ··· H–N_{i+3} intramolecular H-bond; position 2 frequently Pro (fits the tight turn geometry), position 3 frequently Gly (small H avoids clash); X–Pro bonds are ~6 % cis (type II/VI turns); PPIases (peptidyl prolyl cis-trans isomerases) catalyze the interconversion — a rate-limiting folding step.
13. **Tertiary structure** — complete 3D conformation of a single polypeptide; residues distant in sequence meet in space; stabilized by hydrophobic core burial, salt bridges, side-chain/backbone H-bonds, vdW packing, and covalent disulfides (Cys–Cys; major rigidity in extracellular/secreted proteins).
14. **Fibrous vs globular** — table below.
15. **α-keratin hierarchy** — right-handed α-helix with hydrophobic heptad repeat (a, d) → two parallel helices wrap into a LEFT-handed coiled coil via interlocking hydrophobic strips → staggered antiparallel pairs form protofilaments (D = 20–30 Å) → protofibrils → intermediate filament/hair macrofibril; extensive disulfide cross-links give tensile strength, insolubility, hardness.
16. **Quaternary structure** — spatial arrangement of two or more subunits (protomers) into a functional oligomer; homo-oligomers (identical subunits: homodimers, homotetramers) vs hetero-oligomers (distinct, e.g., hemoglobin α₂β₂); advantages: allosteric regulation and cooperativity (one subunit's change modulates neighbors' affinity), genetic economy (smaller coding sequences, fewer errors), metabolic channeling (direct substrate transfer between adjacent active sites).

| | Antiparallel β-sheet | Parallel β-sheet |
| :--- | :--- | :--- |
| Strand direction | opposite (N→C beside C→N) | same (N→C beside N→C) |
| H-bond geometry | linear, ~180° | bent, angled |
| Stability | higher | lower |
| Repeat (2 residues) | 7.0 Å | 6.5 Å |

| Feature | Fibrous | Globular |
| :--- | :--- | :--- |
| Shape | long, elongated, filamentous | compact, spherical |
| Solubility | insoluble (nonpolar surface) | soluble in water |
| Structure | one dominant secondary element | mixture of α, β, loops |
| Role | structural, mechanical, protection | catalysis, regulation, transport, defense |
| Examples | α-keratin, collagen, silk fibroin | hemoglobin, myoglobin, proteases, lysozyme |

---

## Module 01 — Central Dogma, Amino Acids & Peptides

1. **Classical dogma** — DNA →(transcription) mRNA →(translation) protein, linear.
2. **Modern view** — a dynamic network: DNA replicates and reverse-transcribes (retroviruses); RNA replicates RNA-dependently (RNA viruses); non-coding RNAs regulate; the polypeptide folds and undergoes PTMs into a functional protein → phenotypic traits.
3. **Transcription stages** — initiation: double helix unwound by helicase/polymerase complex, promoter recognition, transcription bubble forms; elongation: RNA polymerase reads the template 3′→5′ and synthesizes mRNA 5′→3′; termination: termination signals reached, polymerase dissociates, transcript released.
4. **Amino acid build** — proteins are linear heteropolymers of L-α-amino acids joined by peptide bonds; every amino acid except proline has a chiral Cα bearing H, R, NH₂, COOH; at pH 7.4 the zwitterion H₃N⁺–Cα(H)(R)–COO⁻ predominates; roles: polymerization building blocks, acid–base buffering, structural/physicochemical diversity via R.
5. **Numbering** — IUPAC: C1 = COOH, C2 = Cα, C3 = Cβ…; Greek letters start at Cα (α, β, γ, δ, ε, ζ, η).
6. **Chirality & Fischer convention** — all standard amino acids chiral except glycine (R = H); with COOH on top, L-isomer has NH₃⁺ on the LEFT (predominant in proteins), D-isomer on the RIGHT (bacterial cell walls, peptide antibiotics).
7. **Five side-chain groups** — counts 7 + 3 + 5 + 3 + 2 = 20; table below.
8. **Ionization ladder** — amphoteric electrolyte: cation (net +1) → zwitterion (net 0) across pK₁ → anion (net −1) across pK₂ as pH rises.
9. **Isoelectric point** — pI = pH where net charge = 0; pI = (pK₁ + pK₂)/2; for residues with ionizable side chains, average the two pKa values flanking the neutral species.
10. **Peptides** — MW < 10 kDa (typically < 50 residues); numbered and read strictly N-terminus → C-terminus; roles: hormones/pheromones (insulin 5.8 kDa, oxytocin 9 aa, glucagon), neuropeptides (substance P — pain transmission), antibiotics (polymyxin B disrupts Gram-negative membranes, gramicidin), toxins/defense (α-amanitin inhibits RNA pol II, conotoxins block ion channels).
11. **Polypeptide vs conjugated proteins** — polypeptide = continuous chain > 10 kDa; cofactors: inorganic ions (Mg²⁺, Fe²⁺, Zn²⁺, Mn²⁺) or complex components; coenzymes: complex organic/metallo-organic carriers of functional groups, often vitamin-derived; prosthetic groups: tightly or covalently bound cofactors essential for catalysis (heme in myoglobin/hemoglobin); PTMs: phosphorylation, glycosylation, acetylation, methylation, lipidation.
12. **Hydrogen bonding** — D–H···A with donor and acceptor = O or N; neutral–neutral (N–H···O=C) 4–6 kJ/mol; charge-assisted (salt-bridge linked) 6–10 kJ/mol; maximum strength at linear alignment, ∠D–H···A ≈ 180°; highly directional.

| Group | n | Residues | Signature |
| :--- | :---: | :--- | :--- |
| **Nonpolar aliphatic** | 7 | Gly, Ala, Pro, Val, Leu, Ile, Met | hydrophobic core drivers; Pro rigid pyrrolidine ring; Met thioether |
| **Aromatic** | 3 | Phe, Tyr, Trp | hydrophobic; conjugated π rings absorb UV at ~280 nm (Trp > Tyr) |
| **Polar uncharged** | 5 | Ser, Thr, Cys, Asn, Gln | hydrophilic H-bond formers; Cys makes covalent disulfides (–S–S–) |
| **Basic (+)** | 3 | Lys, Arg, His | positive at pH ~7.4; His pKa ≈ 6 acts as general acid/base catalyst |
| **Acidic (−)** | 2 | Asp, Glu | second carboxyl (–COO⁻); negative at physiological pH |

---

## Related

* [[00_MOC_Prot_and_Enzyme|MOC — Protein & Enzyme]]
* [[07_Protein_and_Enzyme_Analysis|07 — Protein & Enzyme Analysis]] — last lecture block before the exam
* [[lab/LAB_PROTOCOL_Sweet_Potato_Amylase_Purification_and_Activity_Assay|Lab — Sweet Potato Amylase]] — bench procedures (AS cut, Sephadex, SDS-PAGE, DNS assay) are not compressed here
