"""News items for the Newton Lab site, newest first.

Each item: slug (image goes in /images/news/<slug>.jpg), date (shown as written), kind (Paper, Talk, Conference, Workshop, Course, Award, Lab news),
title, text, and an optional link. To add an item, copy one of the dicts below and put it at the top.
"""

NEWS = [
    dict(slug="trf2-paper-2026", date="17 December 2026", kind="Paper",
         title="TRF2 bridging paper published in Nature Communications",
         text="Our paper showing that shelterin, through TRF2, tethers distant telomeric DNA repeats with force-resistant bridges is now out in Nature Communications. Congratulations to everyone in the lab and our collaborators who contributed.",
         link="https://www.nature.com/articles/s41467-026-81119-x"),
    dict(slug="smbio-2026-uk-ireland", date="2026", kind="Meeting organisation",
         title="Single-Molecule Biophysics 2026 UK & Ireland Symposium, Sheffield",
         text="We co-organised the Single-Molecule Biophysics 2026 UK & Ireland Symposium at the University of Sheffield, together with Ruby Peters, Prof Alice Pyne and LUMICKS.",
         link="https://sheffield.ac.uk/cmbe/school/events/smbio-2026-uk-ireland"),
    dict(slug="smbionext-2026", date="2026", kind="Meeting organisation",
         title="Next Generation Single-Molecule Biophysics Workshop, Sheffield",
         text="We co-organised the Next Generation Single-Molecule Biophysics Workshop at the University of Sheffield with Ruby Peters, funded by the Physics of Life Network (PoLNET).",
         link="https://www.physicsoflife.org.uk/next-generation-single-molecule-biophysics-smbionext.html"),
    dict(slug="nucleic-acids-forum-2026", date="2026", kind="Talk",
         title="Selected talk at the Nucleic Acids Forum, London",
         text="Matt gave a selected oral presentation at the Nucleic Acids Forum in London.",
         link=None),
    dict(slug="les-houches-2026", date="2026", kind="Talk",
         title="Selected talk at Single-Molecule Biophysics, Les Houches",
         text="Matt gave a selected oral presentation at the Single-Molecule Biophysics meeting in Les Houches, France.",
         link=None),
    dict(slug="c-trap-launch-2025", date="2025", kind="Meeting organisation",
         title="C-Trap optical tweezers launch event, Royce Discovery Centre",
         text="We co-organised the launch event for our new C-Trap correlative optical tweezers at the Royce Discovery Centre, University of Sheffield.",
         link=None),
]
