from gen import flow, cards, vs, matrix, pyramid, cycle, stack, scale, box, table, fml

N = 4
TITLE = "Research Papers, Citation and Academic Integrity"
SUB = "How a research paper is built, how to cite sources, and how to stay clear of plagiarism"
SYL = "IMRaD structure, title and abstract, literature review, referencing styles (IEEE, APA, MLA), plagiarism and its types, peer review, research ethics"
ABLE = [
    "The IMRaD structure and what goes in each section of a research paper.",
    "How to write a good title, abstract and keywords.",
    "How to cite in IEEE, APA and MLA styles and tell them apart at a glance.",
    "The kinds of plagiarism, including self-plagiarism, and how to avoid them.",
    "Quoting vs paraphrasing vs summarising.",
    "How peer review works and what research misconduct (FFP) means.",
]


def SECTIONS():
    s = []
    s.append(("The research paper and IMRaD", f"""
<p>Most scientific and engineering papers follow <b>IMRaD</b>: <b>I</b>ntroduction, <b>M</b>ethods,
<b>R</b>esults <b>a</b>nd <b>D</b>iscussion. Each section answers one question.</p>
{table(["Section", "Question it answers", "Typical tense"], [
    ["<b>Introduction</b>", "Why did you do this? What is the gap?", "present (known facts), past (earlier studies)"],
    ["<b>Methods</b>", "What did you do, and how? (enough to repeat it)", "past"],
    ["<b>Results</b>", "What did you find? (facts, tables, figures, no interpretation)", "past"],
    ["<b>Discussion</b>", "What does it mean? limits, comparison, future work", "present and past"],
], ["20%", "50%", "30%"])}
{stack([("Title", "short, specific, key terms"), ("Authors and affiliations", "who and where"),
        ("Abstract", "the paper in ~150–250 words"), ("Keywords", "4–6 terms for indexing"),
        ("Introduction", "context → gap → contribution"), ("Related work", "often a separate section in CS"),
        ("Methods", "data, setup, algorithm, metrics"), ("Results", "tables and figures"),
        ("Discussion", "meaning, limitations"), ("Conclusion", "main takeaways, future work"),
        ("Acknowledgements", "funding, helpers"), ("References", "every source cited")],
       "The full anatomy of a typical paper.", title="Research paper")}
{box("oneline", "IMRaD mirrors the scientific method: <b>question → method → findings → meaning</b>.")}
{box("trap", "The <b>Results</b> section reports what you found <b>without interpretation</b>. Explaining why it happened belongs in the <b>Discussion</b>.")}
"""))

    s.append(("Title, abstract and keywords", f"""
{vs(["“A Study on Some Aspects of Machine Learning”", "“Novel Approach for Better Results”",
     "Abstract with citations and undefined acronyms", "Abstract that only says what the paper is about"],
    ["“Detecting UPI Fraud with Graph Neural Networks on 2 Million Transactions”",
     "Title names method, task and data", "Abstract that stands alone, no citations", "States the key result with a number"],
    "Weak vs strong titles and abstracts.", "✗ Weak", "✓ Strong")}
{flow([("Context", "1 sentence"), ("Problem / gap", "1 sentence"), ("What we did", "method, 1–2 sentences"),
       ("Main result", "with numbers"), ("Implication", "why it matters")],
      "A five-move structure for an informative abstract.")}
{box("tip", "Keywords help search engines and indexing databases (Scopus, IEEE Xplore). Do not just repeat the title words; add synonyms readers might search for.")}
"""))

    s.append(("Literature review", f"""
<p>A <b>literature review</b> surveys what is already known, groups it, compares it and shows the
<b>gap</b> your work fills. It is not a list of summaries one after another.</p>
{vs(["Paper by paper: “Smith (2019) did X. Lee (2020) did Y.”", "Only describes", "Ignores papers that disagree",
     "No link to your work"],
    ["Theme by theme: “Two main approaches exist: rule-based [1–3] and learning-based [4–7].”", "Compares and evaluates",
     "Includes conflicting results", "Ends with the gap your paper fills"],
    "Descriptive vs synthesised literature review.", "✗ Annotated list", "✓ Synthesis")}
{cards([("Primary source", "original research: journal articles, conference papers, theses, patents, datasets"),
        ("Secondary source", "discusses primary work: review articles, textbooks, encyclopaedias"),
        ("Tertiary source", "points to sources: indexes, bibliographies, databases like Scopus")],
       "Source types.")}
{box("tip", "Judge a source with the <b>CRAAP</b> test: <b>C</b>urrency, <b>R</b>elevance, <b>A</b>uthority, <b>A</b>ccuracy, <b>P</b>urpose. Prefer peer-reviewed journals and top conferences over blogs.")}
"""))

    s.append(("Quoting, paraphrasing and summarising", f"""
{table(["Method", "What you do", "Citation needed?"], [
    ["<b>Quotation</b>", "copy exact words inside quotation marks", "yes, with page number in APA/MLA"],
    ["<b>Paraphrase</b>", "restate one idea fully in your own words and structure, about the same length", "yes"],
    ["<b>Summary</b>", "give the main idea of a longer text in far fewer words", "yes"],
], ["20%", "55%", "25%"])}
{box("trap", "A paraphrase that just swaps a few words for synonyms but keeps the original sentence structure is called <b>patchwriting</b> (mosaic plagiarism). It is plagiarism <b>even with a citation</b>.")}
{box("tip", "Common knowledge (“Delhi is the capital of India”, “water boils at 100 °C at sea level”) does not need a citation. Specific data, figures, claims and ideas from others always do.")}
"""))

    s.append(("Citation styles: IEEE, APA and MLA", f"""
<p>A <b>citation</b> marks a source in the text; the <b>reference list</b> gives full details at the end.</p>
{table(["Style", "Used in", "In-text", "Reference list order"], [
    ["<b>IEEE</b>", "engineering, CS", "numbers in square brackets: [1], [2]–[4]", "by order of first citation (numbered)"],
    ["<b>APA</b> (7th ed.)", "psychology, social science, education", "author–date: (Sharma, 2023) or Sharma (2023)", "alphabetical by author surname"],
    ["<b>MLA</b> (9th ed.)", "humanities, languages", "author–page: (Sharma 45)", "alphabetical; titled “Works Cited”"],
    ["<b>Chicago</b>", "history, publishing", "footnotes, or author–date", "bibliography, alphabetical"],
    ["<b>Harvard</b>", "many UK universities", "author–date: (Sharma 2023)", "alphabetical"],
], ["14%", "26%", "32%", "28%"])}
{fml('''IEEE journal article:
[1] A. Sharma and R. Iyer, "Fast UPI fraud detection," IEEE Trans. Inf.
    Forensics Security, vol. 18, no. 3, pp. 120-131, Mar. 2023.

APA 7 journal article:
Sharma, A., & Iyer, R. (2023). Fast UPI fraud detection. IEEE Transactions
    on Information Forensics and Security, 18(3), 120-131.
    https://doi.org/10.xxxx/xxxxx''')}
<p>A <b>DOI</b> (Digital Object Identifier) is a permanent link for a paper. Reference managers like
<b>Zotero</b>, <b>Mendeley</b>, <b>EndNote</b> and <b>BibTeX</b> (with LaTeX) format references automatically.</p>
{box("tip", "APA in-text: one or two authors → name both (Sharma &amp; Iyer, 2023); <b>three or more</b> → first author + <b>et al.</b> from the first citation (APA 7). <b>et al.</b> means “and others”.")}
{box("trap", "In IEEE, the number goes by <b>order of first appearance</b> in the text, <b>not</b> alphabetically. The same source keeps the same number every time it is cited.")}
"""))

    s.append(("Plagiarism and its types", f"""
<p><b>Plagiarism</b> is presenting someone else’s words, ideas, data, code or images as your own without
proper credit. Intent does not matter: careless copying is still plagiarism.</p>
{cards([("Direct / verbatim", "copy text word for word with no quotes or citation"),
        ("Mosaic / patchwriting", "mix copied phrases with your words; keep the original structure"),
        ("Paraphrasing without credit", "restate ideas in your own words but give no citation"),
        ("Self-plagiarism", "reuse your own published work as new without citing it (text recycling, duplicate publication)"),
        ("Accidental", "forget a citation or mix up notes and sources"),
        ("Source-based", "cite a source you never read, or fake / wrong citations")],
       "Common types of plagiarism.")}
<h3>India: UGC Regulations, 2018</h3>
<p>The UGC (Promotion of Academic Integrity and Prevention of Plagiarism in Higher Educational
Institutions) Regulations, 2018 set <b>levels</b> by the share of similar text (excluding common
knowledge, quotes with citations, references, etc.):</p>
{table(["Similarity", "Level", "Consequence for students (thesis)"], [
    ["up to 10%", "Level 0", "minor similarity; no penalty"],
    ["above 10% to 40%", "Level 1", "resubmit a revised script within 6 months"],
    ["above 40% to 60%", "Level 2", "debarred from resubmitting for one year"],
    ["above 60%", "Level 3", "registration for the programme cancelled"],
], ["25%", "20%", "55%"])}
{box("trap", "A similarity score from Turnitin or iThenticate is <b>not</b> a plagiarism verdict. Properly quoted and cited text also matches. A human must check the matches.")}
"""))

    s.append(("Peer review and publication", f"""
{flow([("Submit", "to a journal or conference"), ("Editor check", "scope, format; may desk-reject"),
       ("Peer review", "2–3 experts review"), ("Decision", "accept / minor / major revision / reject"),
       ("Revise and respond", "point-by-point reply"), ("Publish", "DOI assigned")],
      "The peer-review pipeline.")}
{table(["Type", "Who knows whom"], [
    ["<b>Single-blind</b>", "reviewers know the authors; authors do not know reviewers (most common)"],
    ["<b>Double-blind</b>", "neither side knows the other"],
    ["<b>Open</b>", "both identities known; reviews may be published"],
], ["25%", "75%"])}
{box("tip", "Avoid <b>predatory journals</b>: they charge fees, promise fast publication and do little or no peer review. In India, check the UGC-CARE list and indexing in Scopus or Web of Science.")}
"""))

    s.append(("Research ethics and misconduct", f"""
{cards([("Fabrication", "making up data or results that were never obtained"),
        ("Falsification", "changing, omitting or manipulating data, images or methods so results look different"),
        ("Plagiarism", "using others’ work without credit")],
       "FFP: the three forms of research misconduct (US Office of Research Integrity definition).")}
<p>Other questionable practices: <b>p-hacking</b> (running many tests until one is significant),
<b>HARKing</b> (Hypothesising After Results are Known), <b>gift / honorary authorship</b>,
<b>salami slicing</b> (splitting one study into many small papers), and not disclosing a
<b>conflict of interest</b>.</p>
{box("tip", "Authorship (ICMJE criteria): a person should have made a substantial contribution, helped write or revise, approved the final version and agreed to be accountable. Just providing funds or lab space earns an <b>acknowledgement</b>, not authorship.")}
{box("analogy", "Fabrication is writing the cricket score without watching the match. Falsification is watching it but changing a few runs so your team wins.")}
"""))
    return s


REMEMBER = [
    "IMRaD = Introduction, Methods, Results and Discussion.",
    "Results report facts; Discussion interprets them.",
    "Abstract stands alone: ~150–250 words, no citations, includes the main result.",
    "Literature review should synthesise by theme and end with the gap.",
    "Quote = exact words + quotes; paraphrase = own words and structure; summary = shorter. All need citation.",
    "IEEE = numbered [1] in order of appearance. APA = (Author, year), alphabetical list. MLA = (Author page), Works Cited.",
    "APA 7: three or more authors → et al. from the first citation.",
    "Self-plagiarism and patchwriting are plagiarism too.",
    "UGC 2018 levels: ≤10% L0, 10–40% L1, 40–60% L2, >60% L3.",
    "Misconduct = FFP: fabrication, falsification, plagiarism.",
]
FORMULAS = """Similarity % = matched words ÷ total × 100
UGC 2018: ≤10 L0 | 10-40 L1
          40-60 L2 | >60 L3
IEEE  : [n], order of first citation
APA 7 : (Surname, Year); 3+ → et al.
MLA 9 : (Surname page)
Paper: Title → Abstract → I → M → R → D"""
SYMPTOMS = [
    ("numbers in square brackets in the text", "IEEE style"),
    ("(Author, year) and alphabetical reference list", "APA style"),
    ("(Author page) and a “Works Cited” page", "MLA style"),
    ("reusing your own earlier paper without citing", "self-plagiarism"),
    ("synonyms swapped, structure kept", "patchwriting / mosaic plagiarism"),
    ("making up data", "fabrication"),
    ("cropping an image so a band disappears", "falsification"),
    ("neither author nor reviewer knows the other", "double-blind review"),
    ("explaining why results happened", "Discussion section"),
    ("enough detail for another lab to repeat it", "Methods section"),
]

QA = [
    ("What does the “M” in IMRaD stand for?",
     "Methods", ["Motivation", "Materials only", "Main results"], "Introduction, Methods, Results and Discussion."),
    ("Which section of a research paper interprets the results and discusses limitations?",
     "Discussion", ["Results", "Methods", "Abstract"], "Results report; Discussion interprets."),
    ("Which citation style uses numbers in square brackets in the order sources first appear?",
     "IEEE", ["APA", "MLA", "Harvard"], "IEEE numbers by first appearance."),
    ("In MLA style, the reference list is titled:",
     "Works Cited", ["Bibliography of Numbers", "References Used", "Endnotes List"], "MLA uses “Works Cited”."),
    ("Reusing large parts of your own published paper in a new paper without citing it is:",
     "Self-plagiarism", ["Fair use", "Paraphrasing", "Peer review"], "It misleads readers about what is new."),
    ("Making up data that was never collected is called:",
     "Fabrication", ["Falsification", "Paraphrasing", "Salami slicing"], "Fabrication = inventing; falsification = altering."),
    ("Which is a <b>primary</b> source?",
     "A journal article reporting an original experiment", ["A textbook chapter summarising a field",
     "An encyclopaedia entry", "A library database index"], "Primary sources report original work."),
    ("In double-blind peer review:",
     "Neither authors nor reviewers know each other’s identity", ["Only the reviewers know the authors",
     "Both identities are public", "There are no reviewers"], "Both sides are hidden."),
    ("A permanent identifier that links to a published paper is the:",
     "DOI", ["ISBN only", "URL shortener", "IP address"], "Digital Object Identifier."),
    ("“et al.” in a citation means:",
     "and others", ["and also", "for example", "that is"], "Latin <i>et alii</i>."),
]
QB = [
    ("A student takes a paragraph from a paper, changes a few words to synonyms, keeps the sentence order and adds a citation. What is this?",
     "Patchwriting, a form of plagiarism even with the citation", ["An acceptable paraphrase",
     "A direct quotation", "Common knowledge"],
     "A real paraphrase changes words and structure."),
    ("A researcher deletes three data points that did not fit the trend and does not mention it. What is this?",
     "Falsification", ["Fabrication", "Self-plagiarism", "Acceptable data cleaning"],
     "Changing or omitting data to alter results is falsification."),
    ("Your literature review reads: “Paper A did X. Paper B did Y. Paper C did Z.” What is the best improvement?",
     "Group papers by theme, compare them and end with the gap", ["Add more papers in the same style",
     "Remove all citations", "Move it to the appendix"], "A review should synthesise, not list."),
    ("Your abstract has three citations and two acronyms that are only defined in Section 3. What should you do?",
     "Remove the citations and define or avoid the acronyms", ["Add more citations", "Move the abstract to the end",
     "Leave it; reviewers will understand"], "An abstract must stand alone."),
    ("Your PhD thesis shows 35% similarity after excluding references and quotes. Under UGC 2018 rules, what level is this?",
     "Level 1: revise and resubmit within six months", ["Level 0: no penalty",
     "Level 2: debarred for a year", "Level 3: registration cancelled"], "Above 10% up to 40% is Level 1."),
    ("A senior professor asks to be listed as an author only because he funded the lab. What is correct?",
     "He should be acknowledged, not listed as an author", ["He must be first author", "He must be listed as corresponding author",
     "List him to avoid conflict"], "Funding alone does not meet authorship criteria; this would be gift authorship."),
    ("You are writing a CS conference paper for IEEE. A source is first cited in your Introduction and again in Section 5. What number does it get in Section 5?",
     "The same number it got in the Introduction", ["A new number", "No number, since it was cited already", "The page number"],
     "A source keeps one number throughout."),
    ("A journal emails you offering publication in 7 days for a fee, with “light review”. What is the risk?",
     "It may be a predatory journal", ["It is a top journal", "It is double-blind review", "It is a solicited proposal"],
     "Fast, fee-based, little review = predatory warning signs."),
    ("You write: “Results show accuracy rose to 94% because the model captured context better.” Which section should the “because” part move to?",
     "Discussion", ["Methods", "Abstract", "References"], "Explanations belong in the Discussion."),
]
QC = [
    ("Plagiarism is only plagiarism if it is done on purpose.", "F", "Accidental plagiarism is still plagiarism."),
    ("Common knowledge does not need a citation.", "T", "Widely known, undisputed facts need no citation."),
    ("IEEE reference lists are arranged alphabetically by author.", "F", "They are numbered in order of first citation."),
    ("APA in-text citations use the author’s surname and the year.", "T", "(Sharma, 2023)."),
    ("A high Turnitin similarity score alone proves plagiarism.", "F", "Quoted, cited and common text also matches; a human must check."),
    ("The Results section should report findings without interpreting them.", "T", "Interpretation is for the Discussion."),
    ("FFP stands for fabrication, falsification and plagiarism.", "T", "The three forms of research misconduct."),
    ("A summary does not need a citation because you used your own words.", "F", "The idea is still someone else’s; cite it."),
]
QD = [
    ("A 4,000-word thesis chapter has 600 words matching other sources (after allowed exclusions). What is the similarity?",
     "15%", ["6%", "60%", "25%"], "600 ÷ 4,000 = 0.15."),
    ("Under UGC 2018, a similarity of exactly 10% falls in which level?",
     "Level 0", ["Level 1", "Level 2", "Level 3"], "Up to 10% is Level 0."),
    ("Under UGC 2018, a thesis with 52% similarity falls in which level?",
     "Level 2", ["Level 1", "Level 3", "Level 0"], "Above 40% up to 60% is Level 2."),
    ("Your abstract has 310 words and the limit is 250. By what percentage must you cut it (nearest whole number)?",
     "19%", ["60%", "24%", "81%"], "(310 − 250) ÷ 310 = 60 ÷ 310 ≈ 0.194."),
    ("A paper cites sources in this order of first appearance: Lee, Kumar, Lee, Adams. In IEEE style, what number does Adams get?",
     "[3]", ["[1]", "[4]", "[2]"], "Lee [1], Kumar [2], Lee again [1], Adams [3]."),
    ("A paper is under review by 3 reviewers. Two recommend accept, one recommends reject. What share recommend accept (nearest whole %)?",
     "67%", ["33%", "50%", "100%"], "2 ÷ 3 ≈ 0.667. The editor still makes the final decision."),
    ("In APA 7, a source by Rao, Singh and Das (2022) is cited in text as:",
     "(Rao et al., 2022)", ["(Rao, Singh, & Das, 2022) every time", "[1]", "(Rao 2022, 14)"],
     "Three or more authors use et al. from the first citation in APA 7."),
    ("How many sections does IMRaD have?",
     "4", ["3", "5", "6"], "Introduction, Methods, Results, Discussion."),
    ("A conference allows 8 pages. Your paper is 9.5 pages. How many pages must you cut?",
     "1.5", ["0.5", "2.5", "9.5"], "9.5 − 8 = 1.5."),
]
HOW = ("<b>32–36:</b> ready for Chapter 5 (Emails, Letters and Memos). <b>26–31:</b> reread the citation table in "
       "Section 5 and the UGC levels in Section 6. <b>Below 26:</b> reread Sections 1, 5 and 6.")
