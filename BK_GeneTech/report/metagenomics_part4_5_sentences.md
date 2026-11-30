# Gene Technology in Metagenomics — Parts 4 & 5, elementary sentences + citations

Skeleton sentences. Expand into your own prose. Skeleton not submittable as-is.
Each sub-section has one citation. Every DOI below was checked against Crossref and resolves.

## 4. Mining "Microbial Dark Matter" (3–4 pages)

### 4.1 Novel Tool Discovery: atypical CRISPR-Cas systems, recombinases, RTs

- Most microbes no one can grow in a lab. About 99 percent. Their genes are still in the DNA we read from soil and sea. No lab bug has them. Mining is pulling a gene out of that DNA.
- Scientists read DNA from dirt. They find CRISPR systems no microbe in a lab has ever given us. Burstein did this in 2016. New Cas genes, from bugs we cannot grow.
- Small Cas is the prize. Big Cas (SpCas9, about 1300 amino acids) does not fit in a delivery virus called AAV. Small Cas (Cas12f, about 300 amino acids) does fit. Small means the tool goes into the patient cell.
- Tiny gene editors come from transposons. TnpB is about 400 amino acids. It is the ancestor of Cas12. Nature found it in 2021.
- Phage DNA carries recombinases. A recombinase cuts two DNA sites and swaps them in place. phiC31 puts a gene in one spot in a human cell. No random insert. That is a cloning route that needs no restriction enzyme and no ligase.
- Functional screens find enzymes by what they do, not by what they look like. Grow the metagenome library on plates. Put a substrate in the plate. A colony that changes colour holds the enzyme. Screening finds the PCR enzyme you can buy next year.
- Landing line: gene technology is what makes metagenome DNA usable. Cloning, viral delivery, and plate screens take a gene out of the data and put it in a lab tube.

**Cite:** Burstein D, et al. 2016. New CRISPR–Cas systems from uncultivated microbes. *Nature* 542:237–241. DOI: 10.1038/nature21059
**Support:** Savage DF. 2019. Cas14: Big Advances from Small CRISPR Proteins. *Biochemistry* 58:1024–1025. DOI: 10.1021/acs.biochem.9b00035 · Sharrar A, et al. 2024. Viral Delivery of Compact CRISPR-Cas12f for Gene Editing Applications. *CRISPR J* 7:150–155. DOI: 10.1089/crispr.2024.0010 · Karvelis T, et al. 2021. Transposon-associated TnpB is a programmable RNA-guided DNA endonuclease. *Nature* 599:692–696. DOI: 10.1038/s41586-021-04058-1 · Guha T, Calos M. 2020. Nucleofection of phiC31 Integrase Protein Mediates Sequence-Specific Genomic Integration in Human Cells. *J Mol Biol* 432:3950–3955. DOI: 10.1016/j.jmb.2020.04.019 · Harrington LB, Burstein D, Chen F, et al. 2018. Programmed DNA destruction by miniature CRISPR-Cas14 enzymes. *Science* 362:839–842. DOI: 10.1126/science.aav4294 · Amann RI, Ludwig W, Schleifer KH. 1995. Phylogenetic identification and in situ detection of individual microbial cells without cultivation. *Microbiol Rev* 59:143–169. DOI: 10.1128/mr.59.1.143-169.1995 · Torsvik V, Goksøyr J, Daae FL. 1990. High diversity in DNA of soil bacteria. *Appl Environ Microbiol* 56:782–787. DOI: 10.1128/aem.56.3.782-787.1990 · Rinke C, et al. 2013. Insights into the phylogeny and coding potential of microbial dark matter. *Nature* 499:431–437. DOI: 10.1038/nature12352

### 4.2 Biosynthetic Gene Clusters (BGCs): refactoring silent pathways

- A BGC is a row of genes that build one chemical. Most rows are silent. The genes are in the DNA. The chemical is not made.
- Finding the rows: antiSMASH scans a genome and marks NRPS, PKS and RiPP clusters. It compares with the MIBiG list. A cryptic cluster has no known chemical.
- Silent is not gone. Fix the control switch. Swap the native promoter for a strong inducible one. Use CRISPRi to push transcription. Grow the bug with a neighbour. Add a quorum signal. The row is in the data. The switch is what opens it.
- The metagenome needs a host that can read it. A soil cluster often does nothing in *E. coli*. PPTase in a *Streptomyces* host wakes the NRPS. Bitok screened metagenome clones this way.
- Products found without growing the microbe: malacidins. Found from soil DNA. Calcium-dependent antibiotics, active on MRSA and VRE. The microbe was never cultured.
- The pipeline: find the cluster, read it, build the gene, put it in a host that can express it, test the chemical.
- Landing line: gene technology opens silent clusters. A promoter swap, CRISPRi, or a host that can read the cluster turns metagenome rows into a chemical.

**Cite:** Hover B, et al. 2018. Culture-independent discovery of the malacidins as calcium-dependent antibiotics with activity against multidrug-resistant Gram-positive pathogens. *Nat Microbiol* 3:415–422. DOI: 10.1038/s41564-018-0110-1
**Support:** Blin K, et al. 2019. antiSMASH 5.0: updates to the secondary metabolite genome mining pipeline. *Nucleic Acids Res* 47:W81–W87. DOI: 10.1093/nar/gkz310 · Bitok J, et al. 2017. Identification of biosynthetic gene clusters from metagenomic libraries using PPTase complementation in a *Streptomyces* host. *FEMS Microbiol Lett* 364. DOI: 10.1093/femsle/fnx155

### 4.3 Viral Metagenomics: phage AMGs and horizontal gene transfer

- Phages carry extra genes. Genes for the host's metabolism. These are AMGs. The phage takes the host's factory and runs it for phage building.
- The best-known case: cyanophages carry photosynthesis genes, and CP12, which steers carbon away from the Calvin cycle into the pentose phosphate pathway. The phage changes host metabolism on purpose.
- AMGs are a parts box. A promoter that switches on in light. A ribonucleotide reductase. A phosphate gene (phoX). Synthetic biology takes parts out of phage genomes.
- Finding phage DNA in metagenomes: geNomad classifies viruses and plasmids. CheckV scores how complete a viral genome is, and flags the provirus ends.
- HGT breaks prediction. The same gene shows up in far-apart organisms. So you cannot guess what a gene does from the bug that carries it. Mining has to read sequence and structure, not the species name.
- Landing line: gene technology pulls parts out of phage DNA. Promoters, integrases, displayable peptides, and particles that carry DNA.

**Cite:** Thompson LR, et al. 2011. Phage auxiliary metabolic genes and the redirection of cyanobacterial host carbon metabolism. *PNAS* 108:E757–E764. DOI: 10.1073/pnas.1102164108
**Support:** Camargo A, et al. 2023. Identification of mobile genetic elements with geNomad. *Nat Biotechnol* 42:1303–1312. DOI: 10.1038/s41587-023-01953-y · Nayfach S, et al. 2021. CheckV assesses the quality and completeness of metagenome-assembled viral genomes. *Nat Biotechnol* 39:578–585. DOI: 10.1038/s41587-020-00774-7 · Zhu D, et al. 2024. Adaptive expression of phage auxiliary metabolic genes in paddy soils and their contribution toward global carbon sequestration. *PNAS* 121. DOI: 10.1073/pnas.2419798121

## 5. Computational & AI Integration (2–3 pages)

### 5.1 Annotation: gene prediction (Prodigal) on fragmented assemblies

- Metagenome reads are short. Assemblers stitch them. The result is many short contigs. A gene is often split, on a short contig, with no start codon.
- Prodigal finds genes and start sites in prokaryote DNA. It is fast, and it is built for fragmented sequence.
- A gene call gives the boundaries. Boundaries are what you order and synthesise. Annotation output goes straight into the vector.
- The gap: most gene calls come out as "hypothetical protein". No EC number, no Pfam hit. The sequence is known. The job is not known.
- Quality check first. MetaBAT2 groups contigs into bins, one bin per genome. CheckM scores a bin by marker genes: how complete, how contaminated. A bad bin makes bad gene calls.
- Landing line: annotation is where gene technology starts. A gene call gives the boundaries. The boundaries are what you order, synthesise, and put in a vector.

**Cite:** Hyatt D. et al. 2010. Prodigal: prokaryotic gene recognition and translation initiation site identification. *BMC Bioinformatics* 11:119. DOI: 10.1186/1471-2105-11-119
**Support:** Nurk S. et al. 2017. metaSPAdes: a new versatile metagenomic assembler. *Genome Res* 27:409–418. DOI: 10.1101/gr.213959.116 · Kang D. et al. 2019. MetaBAT 2. *PeerJ* 7:e7359. DOI: 10.7717/peerj.7359 · Parks D. et al. 2014. CheckM. *Genome Res*. DOI: 10.1101/gr.186072.114

### 5.2 Protein Language Models (pLMs): structure and function for zero-homology targets

- A pLM reads millions of protein sequences. It learns which letters sit next to which. It learns what a folded protein looks like. It works on a sequence with no known relative.
- ESM (Evolutionary Scale Modeling) predicts structure for uncharacterized proteins. It predicted 28 million structures in one run. That is the map for genes with no homolog.
- pLMs find distant relatives. A pLM aligns small local embeddings from two protein sequences, and finds a relative that BLAST misses. That is how a gene with no known family gets a function guess.
- pLMs extend Cas mining. Burstein found Cas genes in soil DNA with profile search. A pLM finds distant Cas relatives that alignment misses. Part 4.1 and Part 5.2 are the same work: find the gene, then find its function. (No pLM-only Cas census paper is cited here. If you want one, say so and I will hunt it.)
- pLMs make new families. Cluster the pLM representations, and unknown proteins group into new families. Family is a start for function.
- The loop: gene technology feeds metagenomics. Each gene a pLM finds is cloned and tested. The test result goes into the training data. Next model is better.
- Landing line: gene technology takes the gene a pLM names. The pLM gives the guess, the lab makes the gene.

**Cite:** Lin Z. et al. 2023. Evolutionary-scale prediction of atomic-level protein structure with a language model. *Science* 379:1123–1129. DOI: 10.1126/science.ade2574
**Support:** Johnson SR, Peshwa M, Sun Z, et al. 2024. Sensitive remote homology search by local alignment of small positional embeddings from protein language models. *eLife* 12:e91415. DOI: 10.7554/eLife.91415 · Ferruz N, Schmidt S, Höcker B. 2022. ProtGPT2 is a deep unsupervised language model for protein design. *Nat Commun* 13:4348. DOI: 10.1038/s41467-022-32007-7

### 5.3 Metabolic Modeling: community flux via HUMAnN and GSMMs

One paragraph. Lowest priority. Cut first if the page budget runs over.
- HUMAnN counts pathways in metagenome data. gapseq predicts the pathways in one genome, and builds a metabolic model. CarveMe builds models for many species and for a community, automatically.
- Landing line: gene technology uses the model. The model names the missing pathway step. The missing step is the enzyme you clone.

**Cite:** Zimmermann J, Kaleta C, Waschina S, et al. 2021. gapseq: informed prediction of bacterial metabolic pathways and reconstruction of accurate metabolic models. *Genome Biol* 22:81. DOI: 10.1186/s13059-021-02295-1
**Support:** Machado D, et al. 2018. Fast automated reconstruction of genome-scale metabolic models for microbial species and communities. *Nucleic Acids Res* 46:7542–7553. DOI: 10.1093/nar/gky537

## Citation list (all verified against Crossref)

1. Burstein D, et al. 2016. New CRISPR–Cas systems from uncultivated microbes. Nature 542:237–241. 10.1038/nature21059
2. Savage DF. 2019. Cas14: Big Advances from Small CRISPR Proteins. Biochemistry 58:1024–1025. 10.1021/acs.biochem.9b00035
3. Sharrar A, et al. 2024. Viral Delivery of Compact CRISPR-Cas12f for Gene Editing Applications. CRISPR Journal. 10.1089/crispr.2024.0010
4. Karvelis T, et al. 2021. Transposon-associated TnpB is a programmable RNA-guided DNA endonuclease. Nature. 10.1038/s41586-021-04058-1
5. Guha T, Calos M. 2020. Nucleofection of phiC31 Integrase Protein Mediates Sequence-Specific Genomic Integration in Human Cells. J Mol Biol 432:3950–3955. 10.1016/j.jmb.2020.04.019
6. Hover B, et al. 2018. Culture-independent discovery of the malacidins. Nat Microbiol 3:415–422. 10.1038/s41564-018-0110-1
7. Blin K, et al. 2019. antiSMASH 5.0. Nucleic Acids Res 47:W81–W87. 10.1093/nar/gkz310
8. Bitok J, et al. 2017. BGC identification from metagenomic libraries using PPTase complementation. FEMS Microbiol Lett. 10.1093/femsle/fnx155
9. Thompson LR, et al. 2011. Phage auxiliary metabolic genes and the redirection of cyanobacterial host carbon metabolism. PNAS. 10.1073/pnas.1102164108
10. Camargo A, et al. 2023. Identification of mobile genetic elements with geNomad. Nat Biotechnol 42:1303–1312. 10.1038/s41587-023-01953-y
11. Nayfach S, et al. 2021. CheckV. Nat Biotechnol 39:578–585. 10.1038/s41587-020-00774-7
12. Zhu D, et al. 2024. Adaptive expression of phage AMGs in paddy soils. PNAS. 10.1073/pnas.2419798121
13. Hyatt DS, et al. 2010. Prodigal. BMC Bioinformatics. 10.1186/1471-2105-11-119
14. Nurk S, et al. 2017. metaSPAdes. Genome Res. 10.1101/gr.213959.116
15. Kang D, et al. 2019. MetaBAT 2. PeerJ. 10.7717/peerj.7359
16. Parks DH, et al. 2014. CheckM. Genome Res. 10.1101/gr.186072.114
17. Lin Z, et al. 2023. Evolutionary-scale prediction of atomic-level protein structure with a language model. Science. 10.1126/science.ade2574
18. Johnson SR, Peshwa M, Sun Z, et al. 2024. Sensitive remote homology search by local alignment of small positional embeddings from protein language models. eLife 12:e91415. 10.7554/eLife.91415
19. Ferruz N, Schmidt S, Höcker B. 2022. ProtGPT2. Nat Commun 13:4348. 10.1038/s41467-022-32007-7
20. Zimmermann J, Kaleta C, Waschina S, et al. 2021. gapseq. Genome Biol 22:81. 10.1186/s13059-021-02295-1
21. Machado D, et al. 2018. CarveMe. Nucleic Acids Res 46:7542–7553. 10.1093/nar/gky537
22. Harrington LB, Burstein D, Chen F, et al. 2018. Programmed DNA destruction by miniature CRISPR-Cas14 enzymes. Science 362(6416):839–842. 10.1126/science.aav4294
23. Amann RI, Ludwig W, Schleifer KH. 1995. Phylogenetic identification and in situ detection of individual microbial cells without cultivation. Microbiol Rev 59(1):143–169. 10.1128/mr.59.1.143-169.1995
24. Torsvik V, Goksøyr J, Daae FL. 1990. High diversity in DNA of soil bacteria. Appl Environ Microbiol 56(3):782–787. 10.1128/aem.56.3.782-787.1990
25. Rinke C, Schwientek P, Sczyrba A, et al. 2013. Insights into the phylogeny and coding potential of microbial dark matter. Nature 499(7459):431–437. 10.1038/nature12352
