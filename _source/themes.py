"""Research theme pages for the Newton Lab site. Each theme becomes /research/<slug>/."""

COLLAB = {
    "pyne": ("Prof Alice Pyne", "University of Sheffield", "High-resolution atomic force microscopy (AFM) of DNA and protein–DNA complexes", "https://pyne-lab.uk/bio"),
    "boulton": ("Prof Simon Boulton", "The Francis Crick Institute", "DNA double-strand break repair and telomere biology", "https://www.crick.ac.uk/research/labs/simon-boulton"),
    "bryant": ("Prof Helen Bryant", "University of Sheffield", "DNA replication and repair, and cancer therapeutics", "https://www.sheffield.ac.uk/smph/people/clinical-medicine/helen-e-bryant"),
    "michieletto": ("Dr Davide Michieletto", "University of Edinburgh", "DNA topology, topoisomerases and polymer physics of the genome", "https://www2.ph.ed.ac.uk/~dmichiel/"),
    "toseland": ("Prof Chris Toseland", "University of Sheffield", "Nuclear organisation, transcription and cancer biophysics", "https://www.sheffield.ac.uk/smph/people/clinical-medicine/chris-toseland"),
    "vanhouten": ("Prof Ben Van Houten", "University of Pittsburgh", "SMADNE: single-molecule analysis of DNA-binding proteins from nuclear extracts", "https://www.mbsb.pitt.edu/people/ben-van-houten"),
    "rusling": ("Dr David Rusling", "University of Portsmouth", "Triplex-forming oligonucleotides for programmable DNA recognition", "https://researchportal.port.ac.uk/en/persons/david-rusling/"),
    "harris": ("Prof Sarah Harris", "University of Sheffield", "Biomolecular simulation of DNA structure, supercoiling and topology", "https://www.sheffield.ac.uk/mps/people/all-academic-staff/sarah-harris"),
    "lumicks": ("LUMICKS", "Industrial partner", "Correlative optical tweezers and fluorescence instrumentation (MRC DiMeN iCASE studentship)", "https://lumicks.com/"),
}

THEMES = [
    dict(
        slug="optical-tweezers",
        nav="Optical tweezers and single-molecule biophysics",
        title="Optical tweezers and single-molecule biophysics | Newton Lab",
        h1="Optical tweezers and single-molecule biophysics",
        desc="Correlative optical tweezers and confocal fluorescence at the University of Sheffield: we stretch and twist single DNA molecules and watch proteins act on them.",
        card="We hold, stretch and twist single DNA molecules while imaging individual proteins on them, combining force spectroscopy with confocal fluorescence.",
        lede="Optical tweezers let us catch a single DNA molecule between two microscopic beads, control the force and twist on it, and watch individual fluorescent proteins find, bind and process it in real time.",
        sections=[
            ("How optical tweezers work", [
                "Optical tweezers use tightly focused laser beams to trap microscopic beads. By tethering one DNA molecule between two trapped beads, we can stretch it, measure the forces acting on it with piconewton precision, and detect changes in its length as small as a few nanometres, for example when a DNA hairpin or Holliday junction unfolds.",
                "We combine the optical traps with multicolour confocal fluorescence microscopy and microfluidics. Force and fluorescence come from the same molecule at the same moment, so we can connect what a protein is doing (binding, sliding, pausing, cutting) with the mechanical state of the DNA beneath it.",
            ]),
            ("What we measure", [
                "Kymographs, which trace each fluorescent protein along the DNA over time, give us binding and unbinding kinetics, residence times, one-dimensional diffusion and target search, and the moment of cleavage. Force–extension curves report on DNA structure, protein-induced DNA bridging, looping and compaction, and how drugs and other compounds bind DNA. By controlling DNA tension and supercoiling, we test how the mechanical state of DNA in the cell changes what proteins do.",
            ]),
            ("Our instrument and complementary techniques", [
                "Our LUMICKS confocal optical-tweezers microscope is funded by an MRC Mid-range Equipment grant (Principal Investigator: Matt Newton; Co-Investigator: Prof Alice Pyne), with matched funding from the University of Sheffield. Alongside optical tweezers we use high-resolution atomic force microscopy (AFM) with the Pyne lab, single-molecule FRET, and SMADNE (single-molecule analysis of DNA-binding proteins from nuclear extracts) with Prof Ben Van Houten, which lets us study proteins in their native, post-translationally modified state.",
                "We build long, custom DNA substrates carrying the structures proteins meet in cells: single-stranded and gapped DNA, Holliday junctions, RNA hairpins, telomeric repeats, defined DNA damage and supercoiled DNA.",
            ]),
            ("Collaborate with us", [
                "We are part of the Institute for Nucleic Acids and the Centre for Single Molecule Biology at the University of Sheffield. If you work on a DNA- or RNA-binding protein, a nucleic acid structure or a DNA-targeting compound and want to see it one molecule at a time, get in touch.",
            ]),
        ],
        figure=("/images/research/lambda-sytox.jpg", "A single lambda-phage DNA molecule stained with Sytox Orange, held between two optically trapped beads", "Lambda-phage DNA labelled with Sytox Orange."),
        pubs=["holliday-junctions-2022", "cas9-stretching-2019", "star-protocols-2021", "cas9-methods-2022"],
        collab=["pyne", "vanhouten", "lumicks"],
        keywords=["optical tweezers", "single-molecule biophysics", "force spectroscopy", "correlative fluorescence microscopy", "confocal optical tweezers", "kymograph", "DNA–protein interactions"],
    ),
    dict(
        slug="telomeres-shelterin",
        nav="Telomeres, genome stability and ageing",
        title="Single-molecule telomeres, shelterin and T-loops | Newton Lab",
        h1="Telomeres, genome stability and ageing",
        desc="How does shelterin protect chromosome ends? We use single-molecule optical tweezers and AFM to watch shelterin and TRF2 remodel telomeric DNA.",
        card="How the shelterin complex and TRF2 remodel telomeric DNA to protect the ends of our chromosomes.",
        lede="Telomeres protect the ends of our chromosomes from being mistaken for DNA breaks. This protection depends on the six-protein shelterin complex, which remodels telomeric DNA into a looped structure called the T-loop. We use single-molecule biophysics to watch this process directly.",
        sections=[
            ("Why telomeres matter", [
                "If chromosome ends are not protected, DNA repair pathways fuse them together, causing genome instability, cell death, ageing and cancer. T-loops were discovered more than 25 years ago, yet how shelterin assembles at telomeres and how T-loops form and come apart remain open questions.",
            ]),
            ("TRF2 bridges distant telomeric DNA", [
                "We built reconstituted single-molecule assays to watch the full human shelterin complex act on telomeric DNA using optical tweezers and atomic force microscopy. With them, we discovered that shelterin tethers distant telomeric repeats together, looping out the DNA between them. These bridges withstand tens of piconewtons of force, depend on TRF2, and re-form when the force is released. We propose that this tethering is a first step in forming the T-loop (Newton et al., Nature Communications, 2026).",
            ]),
            ("Funding", [
                "This work is funded by a Wellcome Early Career Award to Matt Newton (Single-molecule studies of T-loop formation and telomerase recruitment at telomeres) and an MRC DiMeN PhD studentship on DNA remodelling at telomeres, co-supervised with Prof Alice Pyne.",
            ]),
        ],
        figure=None,
        pubs=["trf2-bridging-2026"],
        collab=["pyne", "boulton"],
        keywords=["telomeres", "shelterin", "TRF2", "TRF1", "T-loop", "telomere end protection", "single-molecule", "optical tweezers", "atomic force microscopy"],
    ),
    dict(
        slug="crispr-cas9-gene-editing",
        nav="Gene editing and CRISPR/Cas9 specificity",
        title="Single-molecule CRISPR/Cas9 and gene editing | Newton Lab",
        h1="Gene editing and CRISPR/Cas9 specificity",
        desc="Single-molecule CRISPR/Cas9: we showed that DNA stretching and negative supercoiling induce genome-wide Cas9 off-target activity, with implications for gene editing.",
        card="How DNA tension and supercoiling change where CRISPR/Cas9 and Cas12a bind and cut, with implications for safe genome editing.",
        lede="CRISPR/Cas9 has transformed biology and medicine, but cutting at unintended off-target sites remains a major safety concern for gene-editing therapies. We study how Cas9 and other CRISPR enzymes find, bind and cut their targets one molecule at a time.",
        sections=[
            ("DNA structure controls Cas9 specificity", [
                "Using an optical-tweezers assay that lets us watch Cas9 on a single DNA molecule, we showed that Cas9 becomes far less specific when DNA is stretched, binding and cutting at off-target sites it normally ignores (Newton et al., Nature Structural & Molecular Biology, 2019). This showed that Cas9 specificity depends on both sequence recognition and the structure of the target DNA.",
            ]),
            ("Negative supercoiling and genome-wide off-targets", [
                "Inside cells, DNA is constantly twisted by processes such as transcription and replication. Using optical tweezers to negatively supercoil DNA, we showed that supercoiling induces Cas9 off-target activity. A next-generation sequencing approach we developed to map supercoiling-dependent off-targets across the genome revealed tens of thousands of previously unknown off-target sites (Newton et al., Molecular Cell, 2023). These findings matter for designing safe and effective gene-editing therapeutics.",
            ]),
            ("Cas12a and target search", [
                "We have also studied how Cas12a searches for and cleaves its targets on force-stretched DNA, and published detailed methods so other labs can measure CRISPR on- and off-target activity with correlative force and fluorescence microscopy.",
            ]),
        ],
        figure=("/images/research/cas9-off-target.jpg", "Kymograph showing fluorescent Cas9 binding at off-target sites along stretched DNA", "CRISPR/Cas9 binding at off-target sites when DNA is stretched (Newton et al., 2019)."),
        pubs=["cas9-supercoiling-2023", "cas9-stretching-2019", "cas12a-2021", "cas9-methods-2022"],
        collab=["boulton"],
        keywords=["CRISPR/Cas9", "Cas9 off-target", "gene editing", "genome editing safety", "Cas12a", "DNA supercoiling", "single-molecule", "optical tweezers"],
    ),
    dict(
        slug="dna-damage-repair",
        nav="DNA damage, repair and cancer",
        title="Single-molecule DNA damage and repair | Newton Lab",
        h1="DNA damage, repair and cancer",
        desc="We watch DNA repair proteins find and process Holliday junctions, double-strand breaks and G-quadruplexes one molecule at a time, using optical tweezers and smFRET.",
        card="How repair enzymes find and process DNA breaks, Holliday junctions and G-quadruplexes.",
        lede="Our DNA is damaged thousands of times a day. Repair enzymes must find each lesion among billions of base pairs and fix it accurately; when they fail, the result is mutation, cancer and ageing. Many cancer therapies work by damaging DNA or blocking its repair. We watch repair proteins at work one molecule at a time to understand how they find and process their targets.",
        sections=[
            ("How repair enzymes find their targets", [
                "We observed, for the first time at single-molecule resolution, the full reaction pathway of the Holliday junction-resolving enzymes endonuclease I and GEN1. Both slide along DNA by one-dimensional diffusion to find junctions, then cleave them within seconds, and recognition depends on the junction's structure (Nature Communications, 2022).",
            ]),
            ("Double-strand break repair and replication stress", [
                "With Prof Simon Boulton's lab, we developed a single-molecule FRET assay showing that the HELQ helicase can strip the protein RPA from single-stranded DNA, an activity important for its role in double-strand break repair (Nature, 2022). We also developed assays measuring how helicases unwind G-quadruplex structures, showing that HLTF unwinds G-quadruplexes in double-stranded DNA (Molecular Cell, 2024).",
            ]),
            ("Current projects", [
                "In an MRC DiMeN iCASE PhD studentship with Prof Helen Bryant and industrial partner LUMICKS, we are studying the mechanisms of DNA repair at the single-molecule level.",
            ]),
            ("Nuclear condensates in cancer", [
                "With Prof Chris Toseland, we used optical tweezers to probe nuclear condensates directly and watch how they respond to mechanical force. We showed that condensates formed by oncogenic ESR1 fusions, found in endocrine-resistant breast cancer, are anchored to chromatin, with important consequences for how they reprogram transcription. A BBSRC-funded PhD project is now studying how the oestrogen receptor controls gene regulation across the genome.",
            ]),
        ],
        figure=None,
        pubs=["holliday-junctions-2022", "helq-2022", "hltf-2024", "esr1-condensates-preprint-2026"],
        collab=["bryant", "boulton", "pyne", "toseland", "lumicks"],
        keywords=["DNA damage", "DNA repair", "double-strand break repair", "Holliday junction", "helicase", "G-quadruplex", "topoisomerase", "genome stability", "nuclear condensates", "ESR1", "breast cancer", "single-molecule", "optical tweezers"],
    ),
    dict(
        slug="genome-organisation",
        nav="Genome organisation",
        title="Genome organisation: cohesin and topoisomerases | Newton Lab",
        h1="Genome organisation",
        desc="Single-molecule studies of genome organisation: how cohesin tethers DNA and how type II topoisomerases untangle it, using optical tweezers.",
        card="How cohesin and topoisomerases tether, fold and untangle DNA to organise the genome.",
        lede="Inside every human cell, about two metres of DNA must be folded, tethered and untangled so that it can be read, copied and shared accurately between daughter cells. We study the molecular machines that organise the genome and control its topology.",
        sections=[
            ("Cohesin tethers DNA molecules", [
                "Cohesin holds sister chromatids together during cell division, which is vital for accurate chromosome segregation. Using optical tweezers, we showed that cohesin complexes tether DNA molecules in the presence of ATP and the cohesin loader Scc2/4, an activity conserved from yeast to humans (Science Advances, 2019). This established a powerful assay for studying how cohesin holds sister chromatids together.",
            ]),
            ("Topoisomerases and DNA topology", [
                "Type II topoisomerases resolve the tangles and twists that build up in DNA during transcription and replication, and they are the targets of widely used anticancer drugs. With Dr Davide Michieletto, we developed optical-tweezers assays to detect and track type II topoisomerases diffusing on DNA. This revealed that salt-dependent binding and diffusion kinetics determine whether the enzyme relaxes or decatenates DNA.",
            ]),
        ],
        figure=None,
        pubs=["topoisomerase-preprint-2025", "cohesin-2019"],
        collab=["michieletto", "harris"],
        keywords=["genome organisation", "cohesin", "SMC complexes", "Scc2/4", "sister chromatid cohesion", "topoisomerase", "DNA topology", "DNA supercoiling", "single-molecule", "optical tweezers"],
    ),
    dict(
        slug="dna-binding-drugs",
        nav="DNA-targeting drugs and therapeutics",
        title="Single-molecule studies of DNA-binding drugs | Newton Lab",
        h1="DNA-targeting drugs and therapeutics",
        desc="Optical-tweezers force spectroscopy reveals how DNA-binding drugs, luminescent probes and triplex-forming oligonucleotides bind DNA: binding mode, affinity and kinetics.",
        card="Measuring how DNA-targeting drugs, luminescent probes and triplex-forming oligonucleotides bind and change DNA.",
        lede="Many anticancer drugs and research probes work by binding DNA. How a compound binds, whether by intercalating between base pairs, sitting in a groove or threading through the double helix, determines what it does in the cell. Single-molecule force spectroscopy reads this out directly.",
        sections=[
            ("Force spectroscopy reveals binding mechanism", [
                "When a compound binds DNA, it changes the molecule's length, stiffness and stability. By stretching single DNA molecules in the presence of a compound while imaging its fluorescence, we can determine binding mode, affinity and kinetics, and how these depend on DNA tension.",
            ]),
            ("Luminescent ruthenium probes", [
                "Combining optical-tweezers force spectroscopy with confocal microscopy, we determined how a ruthenium(II)-based luminescent probe binds DNA. This revealed a DNA-threading, load-and-lock mechanism that is highly sensitive to DNA tension, informing the design of new DNA probes and DNA-targeting drugs (Angewandte Chemie, 2021).",
            ]),
            ("Programmable DNA recognition", [
                "With Dr David Rusling, we are using optical tweezers to study triplex-forming oligonucleotides: short synthetic DNA strands designed to recognise specific sequences in double-stranded DNA, with potential for targeting disease genes.",
            ]),
            ("Work with us", [
                "If you are developing a DNA-binding compound, probe or oligonucleotide therapeutic and want to understand how it engages DNA, we would be glad to talk.",
            ]),
        ],
        figure=None,
        pubs=["ru-probe-2021"],
        collab=["rusling", "bryant"],
        keywords=["DNA-binding drugs", "DNA intercalation", "DNA threading", "luminescent DNA probes", "ruthenium complexes", "triplex-forming oligonucleotides", "force spectroscopy", "single-molecule"],
    ),
]
