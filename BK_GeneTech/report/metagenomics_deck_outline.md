# Gene Tech Metagenomics — Whole-Group Deck Outline

Presentation: 15–20 min + 10–15 min Q&A. 4 presenters, 21 slides, ~18 min speaking.
Source of content: G5 - GENE TECH REPORT - METAGENOMICS.docx (sections 1–7).
Note: the older metagenomics_pres_plan.md listed metabolic modeling (HUMAnN/GSMM) under part 5, but the final report only covers annotation + pLMs; this outline follows the report.

## Opener (all)

1. Title — report title, group number, members. Visual: none, keep clean.
2. Roadmap — 4 boxes: Why metagenomics → Platforms → Functional mining → Dark matter & AI → Challenges. One line per presenter.

## Presenter A — Parts 1–2 (~5 min, slides 3–7)

3. The culture-independent shift — ~99% of microbes uncultivable; direct eDNA extraction replaces culturing; recombinant DNA + sequencing as the enabling gene-tech stack. Visual: culturing vs metagenomics split diagram.
4. Scope of metagenomic mining — functional discovery, pathway reconstruction, tool mining (CRISPR example). One sentence + one example.
5. Sequencing platforms — Illumina (depth/accuracy) vs PacBio HiFi/Nanopore (read length, MAG closure) vs hybrid. Visual: 3-column comparison table.
6. Sample prep biases — extraction efficiency, host DNA depletion, GC-bias/chimeras, low-biomass contamination. Visual: bias icons along a workflow arrow.
7. Assembly → binning → QC — metaSPAdes/MEGAHIT → MetaBAT2 binning → CheckM quality. Visual: 3-step pipeline diagram (the key slide of part 2).

## Presenter B — Part 3 (~4.5 min, slides 8–11)

8. Functional metagenomics: the workflow — environmental DNA → library → expression → screen → hit. Visual: horizontal pipeline, anchors the whole part.
9. Screening approaches — sequence-based (homology) vs function-based (activity assays); trade-off: speed vs novelty. Visual: 2-panel comparison.
10. Expression systems — fosmid/BAC vectors, surrogate hosts (E. coli, Streptomyces), codon bias fix. Visual: vector schematic.
11. High-throughput assays + applications — fluorogenic substrates, droplet sorting; what has been discovered (novel enzymes/antibiotics). Visual: droplet-sorting sketch + 2–3 application names.

## Presenter C — Parts 4–5 (~5 min, slides 12–16)

12. Mining microbial dark matter: novel tools — atypical CRISPR-Cas, recombinases, reverse transcriptases found outside cultivated lineages. Visual: 3 example cards.
13. BGCs: refactoring silent pathways — genome mining → identify silent cluster → heterologous expression → new antibiotic/metabolite. Visual: 4-step flow diagram (strongest slide of the part).
14. Viral metagenomics — phage auxiliary metabolic genes, horizontal gene transfer reshaping community function. Visual: phage → host gene transfer diagram.
15. Annotation on fragmented MAGs — gene prediction (Prodigal) as the bridge from assembly to function. Visual: fragmented contigs → ORF calls → annotation.
16. Protein language models — ESM-style models infer structure/function with no homolog; enables zero-homology target annotation. Visual: sequence → embedding → function prediction.

## Presenter D — Parts 6–7 (~4 min, slides 17–20)

17. Bottlenecks — assembly chimeras, rare-species capture, functional validation gap. Visual: 3 problem cards.
18. Standardization — benchmark datasets, metadata standards (MISAG/MIMAG-style QC). One line each.
19. Future directions — spatial metagenomics, single-cell multi-omics, AI-driven enzyme design. Visual: horizon/road image, 3 labels.
20. Conclusion + handoff to Q&A — one-sentence thesis: metagenomics moved from sequence census to functional discovery engine; thanks + group members.
21. Q&A placeholder slide (optional, group photo/title repeat).


## Design rules for everyone

- ≤ 6 bullets/slide, ≤ 7 words/bullet; diagrams over prose.
- One idea per slide; the pipeline diagrams (slides 7, 8, 13) carry the technical load.

## Q&A prep (especially for parts 4–5)

- pLMs: hallucination risk, how predictions get validated (wet-lab assays, structure predictors)?
- BGCs: how do you prove a silent cluster actually makes a compound (heterologous expression + MS)?
- MAGs: completeness/contamination thresholds (CheckM), can you trust gene calls on fragmented bins?
- Dark matter: why are these genes "dark" — divergence, or just absence from databases?
