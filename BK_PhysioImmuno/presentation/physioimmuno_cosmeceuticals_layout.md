# Anti-aging facial cosmeceuticals from skin anatomy — deck layout

Requirement (`Efforts/_Todo.md` line 72): 25/11 — BK_PhysioImmuno: Research based on skin anatomy to design anti-aging facial cosmeceuticals — presentation (slides only).
Framing: physiology (majority) + immunology.

Source on disk: `Atlas/BK/BK_PhysioImmuno/_pdf/Chapter 05 - Cutaneous Biology.pdf` (20 pages), `_study_guide/Chapter 05 - Cutaneous Biology.md` (523 lines); `Chapter 01` §Integumentary System, §Immunology Pillar; `Chapter 02` §Paracrine Signaling, §Biological Rhythms & Circadian Clock Control.
Sources outside the chapter (to be added to Zotero by you before any claim goes in):
- Solá P, et al. *Targeting lymphoid-derived IL-17 signaling to delay skin aging.* Nat. Aging 3:688–704 (2023). DOI 10.1038/s43587-023-00431-z. PMID 37291218. Open access.
- Bonjoch J, et al. *Noncircadian BMAL1–YAP activity amplifies persistent inflammation in aged epidermis.* Nat. Aging 6:1781–1799 (2026). DOI 10.1038/s43587-026-01192-1. Abstract only on this machine.

Mechanism set chosen: **1 old + 1 new** — the chapter's photoaging cascade, and the dermal IL-17 → epidermal NF-κB axis. BMAL1–YAP stays as one supporting slide, framed as what the epidermis does gene-regulatorily in response to the IL-17 signal.

## The rule for every claim

Each mechanism is written as a chain, and each chain link is one sentence a non-specialist can follow:

**what happens → where it happens (named layer) → what you see in the mirror → what has to reach that layer → what can reach it (the gates) → what the product does.**

A claim goes on a slide only if every link in its chain is stated. If a link is inference, the slide says so.

## Part A — Anatomy as the constraint (5 slides)

1. **Title.**
2. **Design question.** A product applied to the surface has to reach the layer where the damage is. That is the whole design problem.
3. **Epidermis, 4 strata.** corneum (barrier) / granulosum (lipid processing) / spinosum (cohesion + immune surveillance) / basale (renewal, melanocytes).
4. **Dermis.** collagen = strength, elastin = elasticity, hyaluronic acid = water, plus blood vessels and nerves. The dermis is where the immune cells live (mast cell, dermal dendrocyte, macrophage) — Chapter 5's own statement.
5. **The gates.** Three routes across the barrier (between cells, through cells, via follicles and glands); two paired size/chemistry gates (MW ≤ 500 Da and logP 1–3); three bypasses when an active is excluded (nanocarrier, microneedle, chemical enhancer).

## Part B — Two mechanisms (6 slides)

### Mechanism 1 — old, from Chapter 5 §XV: photoaging

Chain, one sentence per link:
1. Sunlight hits the skin.
2. Sunlight makes reactive oxygen species in the skin.
3. ROS switch on a signalling protein called AP-1.
4. AP-1 makes the skin produce more MMP, the enzyme that cuts collagen.
5. Collagen gets fragmented, so the dermal network loses its structure.
6. What you see: wrinkles, loss of firmness, coarse texture.
7. Site: the dermal collagen network. The signal starts in the epidermis.
8. Two ways to intervene: stop it upstream (filters and radical scavengers at the surface and in the epidermis) and rebuild downstream (retinoids and peptides promoting collagen transcription).
9. Permeation: filters act at the surface, so they do not need to penetrate. Scavengers and retinoids have to enter the epidermis; that is where the gates apply.

### Mechanism 2 — new, from Solá 2023: dermal IL-17 driving epidermal inflammation

Chain, one sentence per link:
1. In aged skin, immune cells in the **dermis** — T helper cells, γδ T cells, innate lymphoid cells — switch to making a lot of IL-17.
2. IL-17 travels the short distance from the dermis up to the **epidermis**, where keratinocytes receive it.
3. In the keratinocytes it acts through NF-κB, the same inflammatory switch that Chapter 2's fever loop uses (IL-1/IL-6/TNF-α → COX-2 → PGE2), and Chapter 5's acne cascade uses for the pustule.
4. The result is a persistent low-grade inflammation: the epidermis loses its normal functions and keeps the inflammatory program on.
5. What you see: in the aged mice the epidermis was thinner and the stratum corneum thicker; hair follicles regrew less.
6. When IL-17 was blocked with antibodies in aged mice, the inflammatory state of the skin dropped, the epidermis thickened, the cornified layer thinned, and follicles regrew better. Non-immune dermal cells (fibroblasts, endothelial cells, Schwann cells) showed the biggest anti-inflammatory response.
7. Site: two sites, dermis (where the IL-17 comes from) and epidermis (where it acts). A product acting on this axis has to reach both.
8. The authors' own speculation on why IL-17 goes up: the aged barrier is impaired, so external microorganisms get in and drive the inflammatory polarization of lymphoid cells. That makes the barrier arm of the product a mechanistic intervention, not a cosmetic one.
9. Honest limits: mouse study, antibody blockade, systemic; IL-17 is a host-defence cytokine, so suppressing it is not free. No topical is proven to do what the antibody did.

### The supporting slide — BMAL1–YAP, as the epidermis's response

Bonjoch 2026 shows what happens inside the keratinocyte once the IL-17 signal arrives: IL-17 activates YAP by a route that does not use the Hippo pathway (noncanonical p-Y357), and in aged epidermis BMAL1 — a circadian clock protein — partners with YAP at enhancers of inflammation genes, partly co-regulated by NF-κB, so the inflammatory program gets amplified. The anatomical inputs are the aged tissue stiffness and the dermal IL-17. The practical consequences for the product: YAP is not druggable topically, so the actionable levers stay upstream (IL-17, NF-κB, barrier integrity), and the clock protein link gives a timing argument for a split AM/PM regimen. Chapter 2's circadian section is the physiology anchor for that argument.

## Part C — Actives screened against the anatomy (4 slides)

10. **The screening table** — columns: MW, logP, route available, layer reached, mechanism addressed. This table is the proof that the design is anatomy-based.
11. **Class A — passes both gates.** Retinoids, L-ascorbic acid, niacinamide, azelaic acid, salicylic acid, glycolic acid, arbutin, ferulic acid, resveratrol. Every MW and logP marked `verify`.
12. **Class B — fails the size gate (> 500 Da).** Hyaluronic acid (native kDa range), peptides, ceramides (~1 kDa, and their job is mortar repair at the interface), coenzyme Q10, enzymes, growth factors. Each needs a stated bypass: vesicle, microneedle, enhancer, or accept surface-only action.
13. **Class C — surface film, no permeation intent.** Organic and mineral UV filters. This is the chapter's surface-cover targeting logic, and it is where Mechanism 1's upstream intervention lives.
14. **The tension worth naming.** Retinoids are extremely lipophilic, far above the stated 1–3 logP window, yet Chapter 5 states retinoids penetrate the corneum. Ascorbic acid is below the window (hydrophilic) and needs acidic formulation. The gates are rules of thumb for intact corneum, and the actives the chapter credits sit at the edges. Say this on the slide: it is what keeps the deck honest.

## Part D — Mapping actives to the two mechanisms (3 slides)

15. **Mechanism 1 map** — nodes UV, ROS, AP-1, MMP, collagen; for each, what intervention class acts there, at which layer, by which route.
16. **Mechanism 2 map** — nodes: dermal lymphoid IL-17 output, IL-17 receptor/NF-κB in keratinocytes, barrier integrity as the upstream trigger. For each, what the product can plausibly do, and what it cannot.
17. **Evidence tier.** Direct in Chapter 5: photoprotection, retinoid/peptide collagen transcription, barrier reconstitution. From Solá 2023: IL-17 up in aged dermis, antibody blockade reverses inflammatory state and anatomical measures. Inference only: that a topical active reaches the dermis at a concentration that affects that axis. Slide 17 states which tier each claim is in.

## Part E — Product spec (3 slides)

18. **Regimen as anatomy.** Morning: antioxidant + photoprotection (Mechanism 1, nodes UV/ROS). Night: retinoid + peptide (Mechanism 1, collagen transcription), in a vehicle that controls irritation. Always: barrier lipids at the 1:1:1 ceramide : cholesterol : FFA ratio, humectant, pH 4.5–5.5 (Mechanism 2, upstream trigger). Each slot lists route + layer + mechanism node.
19. **The honest exclusions.** Size-excluded actives and the bypass each needs; YAP as a non-target; IL-17 blockade as a drug, not a cosmetic claim.
20. **Closing rules.** 6 design rules from the chapter: layer chemistry sets the rules; 3 routes with distinct selectivity; 2 gates; vehicle microstructure controls localization, release, tolerability; bypass when the rule excludes; therapy targets cascade nodes. Plus the one rule added by the new mechanism: a product aimed at an inflammatory node has to reach the layer where the signal is made, not only the layer where the damage shows.

Total: 20 slides.

## Plausibility checks for a non-specialist

The links that a general audience will accept, stated plainly:
- Sun makes wrinkles, sunscreen prevents them: accepted, and Mechanism 1's chain explains why.
- Age thins the epidermis and thickens the top layer; a barrier cream restores the top layer: accepted, and Mechanism 2 makes the barrier the cause-side, not the effect-side.
- Immune cells in the deep layer send a signal to the surface layer: the "dermis sends, epidermis receives" phrasing carries this, and it is exactly what Chapter 5 already says about the dermis being the immunologically active compartment.
- Anything about genes, enhancers, clock proteins: needs the BMAL1–YAP slide to stay short, one sentence, framed as "the cell's response", not as the mechanism.

The links a general audience will not accept, and how the deck handles them:
- "A cream blocks IL-17 the way an antibody did" — not supported. Slide 17 marks it as inference, and slide 19 states it as an exclusion.
- "Low-molecular-weight hyaluronic acid reaches the dermis" — size gate. Slide 12 states the bypass, not the claim.
- Numbers on the slides that are not backed — every MW and logP in slides 11–13 is marked `verify` until sourced.

## Initiatives, in order

1. **Add the two papers to Zotero** so the deck's claims carry citekeys, per the citation rule in `AGENTS.md`. Zotero is off-limits for reading per your instruction, so this is your action, and it needs to happen before the mechanism-2 slides are written.
2. **Verify the active inventory** for slides 11–13: MW, logP, which gate each fails. Agree the source list first.
3. **Fill the screening table** (slide 10) from the verified inventory.
4. **Complete the two mechanism maps** (slides 15–16) — node, layer, route, intervention class, evidence tier.
5. **Assign vehicles** (slide 18) once the inventory is split into classes A/B/C.
6. **Write slide text last**, in your wording, one line per slide, with each chain link checked.

Open items: slide count is a layout choice, not a requirement; solo vs group not stated (`Chapter 01` scheme: 50% projects = 2 group tasks + 2 personal tasks, 50% open-note handwritten exam); deck format not stated.
