from gen import flow, cards, vs, matrix, pyramid, cycle, stack, scale, box, table, fml

N = 3
TITLE = "Reports, Proposals and Technical Descriptions"
SUB = "How to plan, structure and write the documents engineers produce most often"
SYL = "Types of reports, report structure, front and back matter, executive summary, proposals, technical description, process description, manuals, SOPs, visuals"
ABLE = [
    "The kinds of reports: informational vs analytical, formal vs informal, and common workplace reports.",
    "The parts of a formal report, in order, and what goes in each.",
    "How an executive summary differs from an abstract and an introduction.",
    "Types of proposals (solicited, unsolicited, internal, external) and their sections.",
    "How to write a technical (mechanism) description and a process description.",
    "How to choose the right visual: table, bar, line, pie, flowchart, Gantt chart.",
]


def SECTIONS():
    s = []
    s.append(("What a report is", f"""
<p>A <b>report</b> is an organised, factual document written for a specific reader to <b>record, inform or
help a decision</b>. Reports are based on evidence: data, tests, observations or research.</p>
{matrix("Informal (memo, email, short) → Formal (long, front and back matter)", "Analytical (top) / Informational (bottom)",
        [("Short analytical", "recommendation report, a short feasibility note, justification memo"),
         ("Long analytical", "feasibility study, research report, project evaluation"),
         ("Short informational", "progress / status report, trip report, incident log"),
         ("Long informational", "annual report, compliance report, technical documentation")],
        "Two ways to classify reports.")}
{table(["Report", "What it does"], [
    ["<b>Progress / status</b>", "what is done, what is next, problems, against the plan"],
    ["<b>Feasibility</b>", "is the idea technically, financially and legally possible? recommends go / no-go"],
    ["<b>Recommendation</b>", "compares options against criteria and recommends one"],
    ["<b>Incident / accident</b>", "what happened, impact, root cause, actions taken, prevention"],
    ["<b>Laboratory / test</b>", "aim, method, results, discussion, conclusion"],
    ["<b>Trip / visit</b>", "purpose, what was seen or learned, follow-up actions"],
    ["<b>Investigative</b>", "finds facts about a problem, often without recommending"],
], ["30%", "70%"])}
{box("oneline", "<b>Informational</b> reports present facts. <b>Analytical</b> reports also <b>interpret</b> the facts and give conclusions and recommendations.")}
"""))

    s.append(("Planning a report", f"""
{flow([("Define the problem", "write a one-line purpose statement"), ("Know the reader", "who decides, what they know"),
       ("Collect data", "primary: tests, surveys; secondary: papers, docs"), ("Analyse", "find patterns, compare options"),
       ("Outline", "headings in order"), ("Write and revise", "draft, then edit")],
      "Six steps to plan a report.")}
<p><b>Primary data</b> is collected first-hand (experiments, interviews, surveys, logs). <b>Secondary data</b>
already exists (journal papers, government statistics, vendor documentation).</p>
<h3>Direct vs indirect order</h3>
{vs(["Starts with background and method", "Builds up evidence step by step", "Conclusion and recommendation at the end",
     "Use when the reader may resist, or the news is bad"],
    ["Starts with the conclusion or recommendation", "Gives reasons and evidence after", "Saves busy readers time",
     "Use when the reader expects or welcomes the result"],
    "Indirect (inductive) vs direct (deductive) order.", "Indirect order", "Direct order")}
{box("tip", "Most workplace readers are busy, so the <b>direct</b> order is the default. Use <b>indirect</b> when you must persuade a sceptical reader or give bad news.")}
"""))

    s.append(("Structure of a formal report", f"""
{stack([("Title page", "title, author, recipient, date"), ("Letter / memo of transmittal", "covering note handing over the report"),
        ("Table of contents", "headings with page numbers"), ("List of figures and tables", "if there are many visuals"),
        ("Executive summary / abstract", "the whole report in brief"), ("Introduction", "purpose, scope, background, method"),
        ("Body (discussion)", "findings, data, analysis, under headings"), ("Conclusions", "what the findings mean"),
        ("Recommendations", "what should be done, by whom"), ("References", "sources cited"),
        ("Appendices", "raw data, long tables, code, forms"), ("Glossary / index", "terms and look-up")],
       "The usual order of a formal report: front matter, main body, back matter.", title="Formal report")}
{table(["Group", "Parts"], [
    ["<b>Front matter</b>", "title page, transmittal, contents, lists of figures and tables, executive summary / abstract"],
    ["<b>Main body</b>", "introduction, discussion / findings, conclusions, recommendations"],
    ["<b>Back matter</b>", "references, appendices, glossary, index"],
], ["25%", "75%"])}
{box("trap", "<b>Conclusions</b> say what the findings <b>mean</b> (“Option B costs 30% less and meets all criteria”). <b>Recommendations</b> say what to <b>do</b> (“Adopt Option B from Q1”). Do not mix them. And <b>never</b> put new findings in the conclusion.")}
{box("tip", "Appendices hold material that supports but would interrupt the body: raw data, survey forms, long code. Every appendix must be <b>referred to</b> in the body.")}
"""))

    s.append(("Executive summary, abstract and introduction", f"""
{table(["", "Executive summary", "Abstract", "Introduction"], [
    ["Reader", "managers, decision makers", "researchers, readers scanning papers", "every reader of the body"],
    ["Contains", "problem, key findings, conclusions, <b>recommendations</b>, cost", "purpose, method, main results, conclusion", "purpose, scope, background, method, plan of the report"],
    ["Length", "about 5–10% of the report; often 1 page", "usually 150–250 words, one paragraph", "as needed"],
    ["Stands alone?", "yes: can be read instead of the report", "yes", "no: leads into the body"],
], ["16%", "30%", "28%", "26%"])}
{cards([("Descriptive abstract", "says what the document is about (topics covered); no results. Short, like a table of contents in prose."),
        ("Informative abstract", "gives purpose, method, results and conclusions. Most research papers use this.")],
       "Two kinds of abstract.", cols=2)}
{box("trap", "Write the executive summary and abstract <b>last</b>, after the report is complete, but place them <b>first</b>. They should contain <b>no new information</b>, no references and no undefined abbreviations.")}
{box("analogy", "An executive summary is like the trailer of a film for a producer who must decide whether to fund it: the main story, the result and the cost, in two minutes.")}
"""))

    s.append(("Proposals", f"""
<p>A <b>proposal</b> is a persuasive document that offers to solve a problem or do work, and asks for
<b>approval, money or a contract</b>.</p>
{matrix("Internal (inside the organisation) → External (to a client / funder)", "Solicited (top) / Unsolicited (bottom)",
        [("Solicited internal", "your manager asks for a plan to migrate logs to a new tool"),
         ("Solicited external", "reply to a client’s RFP (request for proposal) or a funding call"),
         ("Unsolicited internal", "you propose automating test setup on your own initiative"),
         ("Unsolicited external", "you pitch a service to a company that did not ask")],
        "Four kinds of proposal.")}
{stack([("Title / cover", "project name, to, from, date"), ("Summary", "problem, solution, cost, benefit"),
        ("Problem / need statement", "why this matters now, with evidence"), ("Objectives", "SMART goals"),
        ("Proposed solution / method", "what you will do and how"), ("Schedule", "tasks and milestones (Gantt)"),
        ("Budget", "itemised costs"), ("Qualifications", "why your team can do it"),
        ("Evaluation", "how success is measured"), ("Conclusion / call to action", "ask for approval")],
       "The common sections of a proposal.", title="Proposal")}
{box("tip", "An <b>RFP</b> (Request for Proposal) leads to a <b>solicited</b> proposal. It usually fixes the format and the evaluation criteria, so follow it exactly. <b>RFQ</b> asks for a price quote; <b>RFI</b> only asks for information.")}
{box("trap", "Unsolicited proposals must work harder on the <b>need / problem statement</b>, because the reader did not know they had a problem worth paying for.")}
"""))

    s.append(("Technical (mechanism) description", f"""
<p>A <b>technical description</b> explains what an object, device or system <b>is</b>: its parts, how they
fit and what each does. A <b>process description</b> explains how something <b>happens</b> or <b>works</b>
over time.</p>
{flow([("Introduction", "define it, state its purpose, overall look"), ("Overview of parts", "list the main parts"),
       ("Part by part", "for each: shape, size, material, function"), ("Conclusion", "how the parts work together; one cycle")],
      "Structure of a technical description.")}
{vs(["Explains what happens, so readers understand", "Third person, often present tense, may be passive",
     "Reader may not do anything", "“The water is heated to 100 °C and turns to steam.”"],
    ["Tells the reader what to do", "Second person, imperative mood",
     "Reader performs the steps", "“Heat the water to 100 °C.”"],
    "Process description vs instructions.", "Process description", "Instructions")}
{box("tip", "Organise a description by a principle the reader can follow: <b>spatial</b> (top to bottom, outside to inside), <b>functional</b> (by what each part does) or <b>chronological</b> (for processes).")}
{box("analogy", "Describing a pressure cooker: body, lid, gasket, whistle (weight valve) and safety valve, each with its job. That is a mechanism description. Explaining how pressure builds and the whistle releases steam is a process description.")}
"""))

    s.append(("Manuals, SOPs and documentation", f"""
{cards([("User manual", "how to use a product; task-based, for end users"),
        ("Installation guide", "set up the product; prerequisites and steps"),
        ("SOP", "Standard Operating Procedure: the approved way to do a routine task, the same way each time"),
        ("Runbook", "step-by-step ops guide for a known situation, e.g. failover"),
        ("API reference", "every endpoint, parameter, response, error"),
        ("Release notes", "what changed in a version: new, fixed, known issues")],
       "Common documentation types for engineers.")}
<p>The ISO/IEC/IEEE 26514 standard covers user documentation. A popular framework, <b>Diátaxis</b>,
separates documentation into four kinds: <b>tutorials</b> (learning), <b>how-to guides</b> (tasks),
<b>reference</b> (information) and <b>explanation</b> (understanding).</p>
{box("tip", "Safety notices use a fixed order of severity (ANSI Z535 / ISO 3864 style): <b>DANGER</b> (will cause death or serious injury) &gt; <b>WARNING</b> (could cause death or serious injury) &gt; <b>CAUTION</b> (could cause minor injury or damage) &gt; <b>NOTE / NOTICE</b> (useful information, no hazard).")}
"""))

    s.append(("Visuals: choosing the right one", f"""
{table(["To show…", "Use"], [
    ["exact values to look up, compare items on many attributes", "<b>Table</b>"],
    ["compare quantities across categories", "<b>Bar / column chart</b>"],
    ["a trend over time", "<b>Line graph</b>"],
    ["parts of a whole (few parts, adding to 100%)", "<b>Pie chart</b>"],
    ["relationship between two numeric variables", "<b>Scatter plot</b>"],
    ["steps and decisions in a process", "<b>Flowchart</b>"],
    ["tasks over time and their overlap", "<b>Gantt chart</b>"],
    ["structure, reporting lines", "<b>Organisation chart</b>"],
], ["65%", "35%"])}
{box("tip", "Every visual needs a <b>number and caption</b> (Table 2, Figure 3), must be <b>referred to in the text</b> before it appears, and should have labelled axes with units. Tables have the caption <b>above</b>; figures usually have it <b>below</b>.")}
{box("trap", "Pie charts are poor for more than about 5–6 slices or for comparing similar values. A truncated y-axis (not starting at zero) on a bar chart exaggerates differences: a classic misleading graph.")}
"""))

    s.append(("Report writing style and checklist", f"""
{cards([("Objective", "facts and evidence; no emotional words"), ("Impersonal", "third person is common; avoid “I feel”"),
        ("Consistent tense", "past tense for what was done; present for what is true now"),
        ("Headings", "numbered (1, 1.1, 1.2) for long reports"), ("Accurate numbers", "units, significant figures, sources"),
        ("Recommendations", "specific, practical, linked to findings")],
       "Style rules for reports.")}
{fml('''Report checklist
  [ ] purpose stated in the introduction
  [ ] summary written last, placed first, no new information
  [ ] every figure and table numbered, captioned and cited in text
  [ ] conclusions follow from findings; recommendations follow from conclusions
  [ ] all sources cited; appendices referred to in the body''')}
"""))
    return s


REMEMBER = [
    "Informational = facts. Analytical = facts + interpretation + recommendations.",
    "Direct order: conclusion first (default). Indirect: evidence first (bad news, sceptical reader).",
    "Formal report: front matter → introduction → body → conclusions → recommendations → back matter.",
    "Letter of transmittal hands over the report; it is front matter.",
    "Executive summary ≈ 5–10% of the report, includes recommendations; abstract ≈ 150–250 words.",
    "Write summary/abstract last, place first, no new information.",
    "Conclusions = meaning. Recommendations = actions.",
    "Proposal types: solicited/unsolicited × internal/external. RFP → solicited.",
    "Mechanism description = what it is; process description = how it happens; instructions = what you do.",
    "Line = trend, bar = compare, pie = parts of whole, Gantt = schedule, flowchart = process.",
]
FORMULAS = """Executive summary ≈ 5-10% of report
Abstract ≈ 150-250 words
Budget total = Σ (quantity × unit cost)
             + overhead % × direct cost
Gantt: project length = longest chain
       of dependent tasks
Pie slice angle = share × 360°"""
SYMPTOMS = [
    ("report that recommends go / no-go on an idea", "feasibility report"),
    ("client sent an RFP and you reply", "solicited external proposal"),
    ("you suggest a new tool to your manager unasked", "unsolicited internal proposal"),
    ("“what should be done next”", "recommendations section"),
    ("covering note handing over the report", "letter / memo of transmittal"),
    ("raw survey data, long code listings", "appendix"),
    ("trend of response time over 12 months", "line graph"),
    ("tasks and milestones over weeks", "Gantt chart"),
    ("explain how a pressure cooker works over time", "process description"),
    ("bad news to a sceptical reader", "indirect order"),
]

QA = [
    ("A report that presents facts without analysing them or making recommendations is:",
     "An informational report", ["An analytical report", "A proposal", "A feasibility report"],
     "Informational reports only present facts."),
    ("Which part of a formal report is the covering note that hands the report to the reader?",
     "Letter of transmittal", ["Executive summary", "Appendix", "Glossary"], "It transmits (hands over) the report."),
    ("Which section tells the reader what <b>action</b> should be taken?",
     "Recommendations", ["Conclusions", "Introduction", "Abstract"], "Conclusions interpret; recommendations prescribe action."),
    ("An abstract that gives purpose, method, results and conclusion is called:",
     "An informative abstract", ["A descriptive abstract", "An executive summary", "A transmittal"],
     "Informative abstracts include results; descriptive ones do not."),
    ("A proposal written in response to a client’s RFP is:",
     "Solicited", ["Unsolicited", "Informal", "Descriptive"], "The client asked for it."),
    ("Raw data tables and long survey forms are best placed in the:",
     "Appendix", ["Introduction", "Executive summary", "Conclusion"], "Back matter holds supporting material."),
    ("Which visual is best for showing a trend over time?",
     "Line graph", ["Pie chart", "Organisation chart", "Table of contents"], "Line graphs show change over time."),
    ("A document that explains the parts of a device and what each part does is a:",
     "Technical (mechanism) description", ["Process description", "Progress report", "Proposal"],
     "It describes what the object is and its parts."),
    ("Which safety label signals the most serious hazard?",
     "DANGER", ["WARNING", "CAUTION", "NOTE"], "Danger > Warning > Caution > Note."),
    ("When should the executive summary be written?",
     "Last, after the rest of the report is finished", ["First, before collecting data",
     "Before the introduction, as a plan", "Only if the report is short"], "You can summarise only what is complete."),
]
QB = [
    ("Your team must tell the director that a project the director championed has failed its tests. Which order is wise?",
     "Indirect order: context and evidence first, then the conclusion", ["Direct order with the failure in the first line and no context",
     "Only the appendix", "A pie chart with no text"],
     "Bad news to an invested reader is better in indirect order."),
    ("A conclusion section in a draft introduces a new benchmark result not mentioned before. What is the problem?",
     "Conclusions should not contain new findings", ["Conclusions must be in passive voice",
     "Benchmarks belong in the abstract only", "There is no problem"],
     "New data belongs in the body; conclusions draw on what was already presented."),
    ("You noticed that manual test setup wastes 10 hours a week, and you write to your manager suggesting an automation tool. What is this?",
     "An unsolicited internal proposal", ["A solicited external proposal", "An incident report", "A trip report"],
     "Nobody asked (unsolicited) and it stays inside the company (internal)."),
    ("You need to compare four laptop models on price, RAM, weight, battery and warranty. Which visual?",
     "A table", ["A line graph", "A pie chart", "A flowchart"], "Many items × many attributes = table."),
    ("A production outage happened last night. Which report should be written?",
     "Incident report with timeline, impact, root cause and prevention", ["Feasibility report",
     "Unsolicited proposal", "Descriptive abstract"], "Incidents need an incident (postmortem) report."),
    ("A manager asks, “Can we move our app to the cloud within budget and without legal issues?” Which report answers this?",
     "Feasibility report", ["Trip report", "Progress report", "User manual"], "Feasibility = technical, financial, legal possibility."),
    ("A pie chart in your report has 14 slices of similar size. What is the better choice?",
     "A sorted bar chart", ["A bigger pie chart", "A 3D pie chart", "A line graph with no axes"],
     "Too many similar slices; bars compare values more easily."),
    ("Your draft says: “Figure 4 below shows…” but Figure 4 has no caption and no axis units. What should you fix?",
     "Add a numbered caption and labelled axes with units", ["Delete the reference in the text",
     "Move it to the abstract", "Convert it to passive voice"], "Visuals need captions, labels and units."),
    ("A guide explains: “Water is pumped from the tank, filtered, then heated.” The reader is a student who only needs to understand the plant. What kind of writing is this?",
     "Process description", ["Instructions", "Mechanism description", "Proposal"],
     "It explains how something happens; it does not ask the reader to do it."),
]
QC = [
    ("An executive summary may include recommendations.", "T", "Decision makers need the recommendation up front."),
    ("Appendices should never be referred to in the body of the report.", "F", "Every appendix should be referred to in the body."),
    ("A solicited proposal is written without any request from the reader.", "F", "That is an unsolicited proposal."),
    ("A Gantt chart shows tasks against time.", "T", "Bars show the duration and overlap of tasks."),
    ("Conclusions and recommendations mean the same thing.", "F", "Conclusions interpret; recommendations prescribe action."),
    ("Instructions are usually written in the imperative mood.", "T", "“Connect the cable.”"),
    ("The table of contents is part of the back matter.", "F", "It is front matter."),
    ("Analytical reports interpret data and may recommend action.", "T", "That is what makes them analytical."),
]
QD = [
    ("A formal report is 40 pages long. Using the 5–10% guideline, about how long should the executive summary be?",
     "2 to 4 pages", ["10 to 12 pages", "Half a page at most", "20 pages"], "5% of 40 = 2; 10% of 40 = 4."),
    ("A proposal budget has 3 laptops at ₹60,000 each and software at ₹30,000. What is the direct cost?",
     "₹2,10,000", ["₹90,000", "₹1,80,000", "₹2,40,000"], "3 × 60,000 = 1,80,000; + 30,000 = 2,10,000."),
    ("Direct cost is ₹2,00,000 and overhead is charged at 15%. What is the total budget?",
     "₹2,30,000", ["₹2,15,000", "₹3,00,000", "₹2,00,015"], "15% of 2,00,000 = 30,000; total 2,30,000."),
    ("In a pie chart, a category with 25% share gets what angle?",
     "90°", ["25°", "45°", "120°"], "0.25 × 360° = 90°."),
    ("A pie slice measures 72°. What share does it represent?",
     "20%", ["7.2%", "72%", "36%"], "72 ÷ 360 = 0.2."),
    ("Tasks A (3 weeks) → B (4 weeks) must be in order; task C (5 weeks) runs in parallel with A and B. What is the shortest project length?",
     "7 weeks", ["5 weeks", "12 weeks", "4 weeks"], "The longest dependent chain is A + B = 7 weeks; C (5) fits alongside."),
    ("An abstract limit is 250 words. Your draft has 340 words. How many must you cut?",
     "90", ["340", "250", "60"], "340 − 250 = 90."),
    ("A formal report has 12 standard parts listed in these notes. If you drop the glossary/index and the list of figures and tables, how many remain?",
     "10", ["12", "9", "8"], "12 − 2 = 10."),
    ("A progress report says 18 of 24 planned tasks are complete. What percentage is complete?",
     "75%", ["18%", "66%", "80%"], "18 ÷ 24 = 0.75."),
]
HOW = ("<b>32–36:</b> ready for Chapter 4 (Research Writing). <b>26–31:</b> reread the report structure in Section 3 and "
       "the proposal matrix in Section 5. <b>Below 26:</b> reread Sections 3, 4 and 5.")
