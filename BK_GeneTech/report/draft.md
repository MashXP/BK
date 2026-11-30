## 4. Mining "Microbial Dark Matter"

### 4.1 Novel Tool Discovery: atypical CRISPR-Cas systems, recombinases, RTs

Despite the advancement of microbial culture technology, only less than 1% of environmental microorganisms can be cultured. The reason is due to the diverse living conditions and complex relationship networks, it is impossible to isolate each strains' DNA individually and identify their phylogeny via traditional wet lab methods. A gram of soil contains roughly 10^9 microbial cells, with thousands of species of bacteria (Amann et al. 1995). Direct count on the same soil sample show that 10^8–10^9 bacterial cells are seen, but 10^4–10^6 colonies grow, so recovery is under 1% of what is present (Amann et al. 1995).

To address this issue, Burstein et al. (2016) provided a way to mine DNA from limited resources: genome-resolved metagenomics of environmental communities, along with profile searches on the assembled sequence, discovered Cas genes from organisms we cannot grow, including the first archaeal Cas9 (ARMAN-1 nanoarchaea) and two of the most compact systems yet known, CasX and CasY, and the RNA-guided DNA interference was validated in E. coli. SpCas9 (about 1300 amino acids, roughly 4.1 kb of protein coding sequence) is too large to fit in AAV once the sgRNA and promoter are added. Smaller Cas proteins such as Cas12f/Cas14 (about 300 amino acids, Harrington et al. 2018) are tiny enough to allow packaging, which result in a wider range of suitable targets. 

Another method to identify microbial properties is to perform functional screening identifying them via functions rather than morphology. This allows researchers to cultivate the metagenome as clones in a selected host, so a fosmid or BAC library grown in E. coli carrying environmental DNA that the original host, and the gene is isolated out by the function. The microbe stays uncultured; only its gene is recovered and then cloned for later use. 


### 4.2 Biosynthetic Gene Clusters (BGCs): refactoring silent pathways

BGCs are co-localized clusters of genes that are responsible for the synthesis of the enzymes of one specialized metabolite pathway. Most of these clusters are cryptic under lab conditions, meaning the clusters are still present in their DNA, yet they are not being expressed and no products are made. The silencing of pathways is mainly controlled by regulatory processes such as pathway regulators, global regulators, nutrient signals, and quorum signals. This can be used for applications such as enhancing these regulators or transform these clusters into a host that can express them and inducing certain metabolic pathways to be activated to produce our desired metabolite. 

In order to identify these clusters, a tool called antiSMASH (Blin et al. 2019) is employed to detect BGCs by scanning our assembled sequence for signatures and annotate region types such as NRPS (Non-Ribosomal Peptide Synthetase), PKS (Polyketide Synthase), and RiPP (Ribosomally Synthesized and Post-Translationally Modified Peptide) clusters. AntiSMASH toolkit also have a module called KnownClusterBlast that checks our detected regions against database like MIBiG entries (Minimum Information about a Biosynthetic Gene cluster) for similarity. In most of the cases, these clusters are suprressed until the original promoter is replaced with a different stronger inducing promoter by bioengineering.

One notable interaction is when Bitok et al. (2017) did soil metagenomics in a Streptomyces host and used PPTase complementation to activate the BGCs, making them viable to metagenome screening. If the host were cultured alone without complementation, it would not show up in the screening. Hover et al. (2018) provide a culture-independent case where malacidins was found in soil eDNA for NRPS adenylation-domain sequences, recovered the matching BGC, and expressed it in S. albus. From the example above we can determine that metagenomic BGC can only yield desired metabolite after it is identified, recovered, and expressed in a specific compatible host.

### 4.3 Viral Metagenomics: phage AMGs and horizontal gene transfer

Bacteriophages are known to carry auxiliary metabolic genes (AMGs). AMGs are derived from the host's machinery and are used to hijack the host's machinery, redirecting the host's metabolism in favor of phage survival.

For instance, cyanophages carry photosynthesis genes and CP12 which inhibits the Calvin cycle enzyme complex (PRK/GAPDH), therefore reducing carbon fixation. Along with phage PPP enzymes, inducing the pentose phosphate pathway to benefit the phages by actively creating NADPH and ribose-5-phosphate for nucleotide biosynthesis, redirecting the host's metabolism toward in favor of the phages. (Thompson et al. 2011)

AMGs increase phage survival fitness under specific conditions. They provide phages with accessory-like functions: light-response genes (psbA), ribonucleotide reductase, and phosphate metabolism (phoX). This can be taken advantage of in synthetic biology, where AMGs can be inserted or removed from phage genomes to provide desired molecular functions. Camargo et al. (2023) utilized geNomad to classify viruses and plasmids and identify mobile genetic elements in metagenomic assemblies and CheckV to determine viral genome completeness, remove host contamination.

However, if a homologous gene is also discovered in distantly related organisms, mostly via horizontal gene transfer, its function is rather unprdictable either they're conserved or lost in context. We can conclude that it's not recomend to use taxonomy to determine gene function as it is unreliable, so AMG annotation should rely on sequence, domain, structure, and genomic context.

## 5. Computational & AI Integration

### 5.1 Annotation: gene prediction (Prodigal) on fragmented assemblies

As the computational soft and hardware advances, metagenomics has also benefited in terms of algorithmic improvement. 

A limitation used to be present is that metagenomic reads are short and therefore not much information can be infered to perform a high quality contig assembly. A short contig might cause genes splits across the edges of the contigs, forming incomplete ORFs motifs or even missing start codons for conventional gene finding algorithms to match upon, significantly reducing the chance of the gene being hit. Hyatt et al. (2010) developed a new algorithm called PRODIGAL (Prokaryotic Dynamic Programming Genefinding Algorithm) to predict genes and start codons in prokayotic DNA which vastly improve the speed of annotation. 

Another issue is that the contigs of metagenomic assemblies from different organisms are mixed together making it difficult to differentiate which contigs belong to which genome. MetaBAT2 solves that by grouping the contigs into bins based on tetranucleotide frequency and differential abundance, one for each genome ideally, however bins can still be incomplete, contaminated, or chimeric (Kang et al. 2019) and will be wrongly taxonomically and functionally assigned. Therefore, each bin will then ran through a quality check (CheckM) to determine the completeness of the sequence, contamination ratio; effectively giving the researchers the ability to filter out bad quality MAGs, strengthen the confidence of the annotation result (Parks et al. 2015).

### 5.2 Protein Language Models (pLMs): structure and function for zero-homology targets

Artificial intelligene models are also being utilized in studying metagenomics.  To predict the proteins, the researchers used pLMs (protein Language Model). 

A pLM is trained on millions of protein sequence data. For example, ESM-2 is a pLM in the ESM (Evolutionary Scale Modeling) family (Rives et al. 2021) that performs statistical analysis on the 3D structure of uncharacterized proteins to create language-like representations, which ESMFold - a structure prediction model, used predicts how a protein folds from its initial amino acid sequence, including ones with unknown homology. ESM Metagenomic Atlas has produced more than 617 million metagenomic protein structures, 225 million of which are high-confidence predictions (Lin et al. 2023). The way it works is by finding distant relatives - best similar scored genes from a different species recorded, then aligned small local embeddings from those protein sequence forming embeddings which then allows our hypothetical protein functions to be infered from existing proteins as clues.

pLMs also aid in several other applications such as distant homology search, protein family discover, as well as candidate mining. New proteins families are being discovered everyday, constantly being revised, validated, annotated then refed to the training data, recursively improving the models quality. 
