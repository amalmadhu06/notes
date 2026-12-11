from gen import flow, cards, vs, matrix, pyramid, cycle, stack, scale, box, table, fml

N = 2
TITLE = "Technical Writing: Principles, Style and Language"
SUB = "How technical writing differs from other writing, and the sentence-level habits that make it clear"
SYL = "Nature and features of technical writing, audience and purpose, writing process, style, plain language, voice, grammar, punctuation, readability"
ABLE = [
    "What makes technical writing different from literary or general writing.",
    "How to analyse audience and purpose before you write.",
    "The stages of the writing process: prewriting, drafting, revising, editing, proofreading.",
    "Plain-language rules: short sentences, active voice, concrete words, no wordiness.",
    "Common grammar and punctuation errors that MCQs test.",
    "How to work out the Fog index, Flesch Reading Ease and Flesch–Kincaid grade.",
]


def SECTIONS():
    s = []
    s.append(("What technical writing is", f"""
<p><b>Technical writing</b> explains specialised information so that a particular reader can
<b>understand it and act on it</b>. Manuals, API docs, reports, proposals, specs, SOPs, release notes and
research papers are all technical writing.</p>
{vs(["Aims to entertain or express feelings", "Many meanings welcome (ambiguity is art)",
     "Ornate style, figures of speech", "Reader reads for pleasure, start to end", "Writer’s voice is central"],
    ["Aims to inform, instruct or persuade", "Exactly one meaning: no ambiguity",
     "Plain, precise, objective style", "Reader skims, searches, acts", "Reader’s task is central"],
    "Literary writing vs technical writing.", "Literary / creative", "Technical")}
{cards([("Accuracy", "facts, numbers and units must be right"), ("Clarity", "one meaning only"),
        ("Conciseness", "no extra words"), ("Objectivity", "facts over feelings; impersonal tone"),
        ("Audience focus", "written for a known reader and purpose"), ("Accessibility", "headings, lists, visuals so the reader finds things fast")],
       "Six features of good technical writing.")}
{box("oneline", "Technical writing is <b>reader-centred</b>: it is judged by whether the reader can <b>understand and act</b>, not by how it sounds.")}
{box("analogy", "An IRCTC refund rule page is technical writing. A poem about a train journey is literary writing. You want the refund page to have exactly one meaning.")}
"""))

    s.append(("Audience and purpose analysis", f"""
<p>Before writing, answer two questions: <b>who will read this</b> and <b>what should they do after reading</b>.</p>
{cards([("Experts", "same field; want depth, data, equations; jargon is fine"),
        ("Technicians", "hands-on; want steps, specs, diagrams"),
        ("Managers / executives", "want the decision, cost, risk, timeline; read the summary only"),
        ("Lay readers", "no background; need plain words, analogies, definitions")],
       "The four classic audience types.", cols=4)}
<p>A document often has a <b>primary audience</b> (who acts on it), a <b>secondary audience</b> (who is
affected or advises) and sometimes <b>gatekeepers</b> (who approve it, like a legal team).</p>
{table(["Purpose", "Reader should…", "Example"], [
    ["Inform", "know something", "a monthly status report"],
    ["Instruct", "do something step by step", "an installation guide"],
    ["Persuade", "agree or approve", "a project proposal"],
    ["Record", "have a reference later", "minutes, a change log"],
], ["20%", "35%", "45%"])}
{box("tip", "If an MCQ says “the CFO will read only the first page”, the answer is to put the <b>decision, cost and recommendation first</b> (an executive summary), not to add more technical detail.")}
"""))

    s.append(("The writing process", f"""
{flow([("Prewriting", "audience, purpose, research, outline"), ("Drafting", "write fast, do not polish yet"),
       ("Revising", "big changes: content, order, missing parts"), ("Editing", "sentences, words, style, consistency"),
       ("Proofreading", "typos, spelling, numbers, format")],
      "The five stages. Revising is about content; proofreading is the final surface check.")}
<p>Prewriting tools: <b>brainstorming</b>, <b>mind maps</b> (clustering), <b>freewriting</b>, the
<b>5W1H questions</b> (who, what, when, where, why, how) and an <b>outline</b>.</p>
{box("trap", "<b>Revising ≠ proofreading.</b> Revising changes <b>what</b> you say (add a section, reorder points). Proofreading fixes <b>surface</b> errors (spelling, a missing full stop) and comes last.")}
{box("tip", "Write first, edit later. Editing while drafting slows you down and kills the flow of ideas.")}
"""))

    s.append(("Plain language: the core rules", f"""
<p>Plain language means the reader can <b>find</b> what they need, <b>understand</b> it the first time and
<b>use</b> it. India’s and many other governments now ask for plain language in public documents.</p>
{cards([("Short sentences", "aim for an average of 15–20 words; one idea per sentence"),
        ("Active voice", "say who does what: “The server sends the email.”"),
        ("Common words", "“use” not “utilise”, “start” not “commence”"),
        ("Strong verbs", "“decide” not “make a decision”; avoid nominalisations"),
        ("Positive form", "“Stay on the path” not “Do not leave the path”"),
        ("Lists and headings", "break long text; one topic per paragraph")],
       "Six plain-language rules.")}
{table(["Wordy", "Plain"], [
    ["in order to", "to"], ["due to the fact that", "because"], ["at this point in time", "now"],
    ["a large number of", "many"], ["prior to", "before"], ["make an assumption", "assume"],
    ["is able to", "can"], ["with regard to", "about"], ["it is important to note that", "(delete)"],
], ["55%", "45%"])}
{box("trap", "<b>Nominalisation</b> = turning a verb into a noun (“implementation of”, “make a decision”). It makes sentences longer and vaguer. The fix is to use the verb: “implement”, “decide”.")}
{box("analogy", "Plain language is like a good auto-rickshaw driver’s directions: “Take the second left after the petrol pump.” Not “Proceed in a westerly direction subsequent to the fuel dispensing facility.”")}
"""))

    s.append(("Active and passive voice", f"""
<p>In the <b>active voice</b>, the doer comes first: <b>“The script deletes old logs.”</b> In the
<b>passive voice</b>, the action comes first and the doer may vanish: <b>“Old logs are deleted (by the
script).”</b></p>
{flow([("Active", "Subject (doer) + verb + object"), ("Example", "“The team fixed the bug.”"),
       ("Passive", "Object + be + past participle (+ by doer)"), ("Example", "“The bug was fixed (by the team).”")],
      "Active vs passive structure.")}
{table(["Use active when…", "Passive is fine when…"], [
    ["the doer matters (who is responsible)", "the doer is unknown or unimportant"],
    ["writing instructions (imperative: “Click Save”)", "the action or result matters more: lab methods"],
    ["you want shorter, clearer sentences", "you want to avoid blame in a tactful message"],
], ["50%", "50%"])}
{box("tip", "Research papers traditionally used the passive in the <b>Methods</b> section (“The samples were heated…”). Modern style guides (APA, IEEE) now accept active voice with “we”. Instructions always use the <b>imperative</b> mood.")}
{box("trap", "“Mistakes were made” is passive and hides <b>who</b> made them. In an incident report this is weak; say who did what.")}
"""))

    s.append(("Words: precision, jargon and bias-free language", f"""
<p>Choose the word that has exactly one meaning for your reader.</p>
{table(["Problem", "Example", "Fix"], [
    ["<b>Vague</b>", "“The system is fast.”", "“The system returns results in 200 ms.”"],
    ["<b>Ambiguous</b>", "“Send the file to the client with errors.”", "“Send the client the file that has errors.”"],
    ["<b>Jargon</b> for outsiders", "“We’ll shard the DB.”", "“We will split the database across servers.”"],
    ["<b>Redundancy</b>", "“past history”, “end result”, “each and every”", "“history”, “result”, “each”"],
    ["<b>Clichés</b>", "“at the end of the day”", "delete or say it plainly"],
    ["<b>Biased</b> language", "“chairman”, “manpower”", "“chair”, “staff / workforce”"],
], ["20%", "40%", "40%"])}
<h3>Commonly confused words</h3>
{table(["Pair", "Meaning"], [
    ["affect / effect", "affect = verb (to influence); effect = noun (a result)"],
    ["its / it’s", "its = belongs to it; it’s = it is"],
    ["principal / principle", "principal = main, head; principle = a rule or belief"],
    ["complement / compliment", "complement = completes; compliment = praise"],
    ["fewer / less", "fewer = countable (fewer bugs); less = uncountable (less memory)"],
    ["i.e. / e.g.", "i.e. = that is (restates); e.g. = for example (gives examples)"],
    ["ensure / insure", "ensure = make sure; insure = buy insurance"],
], ["35%", "65%"])}
{box("trap", "“The update had a big <b>affect</b>” is wrong: use <b>effect</b> (noun). “Less errors” is wrong: errors are countable, so <b>fewer errors</b>.")}
"""))

    s.append(("Sentence and grammar errors MCQs love", f"""
{table(["Error", "Wrong", "Right"], [
    ["Subject–verb agreement", "“The list of bugs <b>are</b> long.”", "“The list of bugs <b>is</b> long.” (subject = list)"],
    ["Dangling modifier", "“After running the test, the server crashed.”", "“After we ran the test, the server crashed.”"],
    ["Misplaced modifier", "“She almost fixed all the bugs.”", "“She fixed almost all the bugs.”"],
    ["Run-on / comma splice", "“The build failed, we restarted it.”", "“The build failed, so we restarted it.” / use a semicolon"],
    ["Fragment", "“Because the API timed out.”", "“The job failed because the API timed out.”"],
    ["Pronoun reference", "“The app calls the API and it crashes.”", "say which one: “the app crashes”"],
    ["Parallelism", "“Install, configuring and to test”", "“Install, configure and test”"],
], ["24%", "38%", "38%"])}
{box("tip", "<b>Parallel structure</b> is tested a lot in list questions: every item in a list should start with the same grammatical form (all verbs, or all nouns).")}
{box("trap", "Collective nouns like “team”, “data” and “none” confuse students. In Indian and British usage “the team is” and “the team are” are both seen; in exams, follow the <b>head noun</b> rule: “one of the servers <b>is</b> down” (subject = one).")}
"""))

    s.append(("Punctuation for technical documents", f"""
{cards([("Comma", "separates list items and clauses; the serial (Oxford) comma before “and” avoids ambiguity"),
        ("Semicolon ;", "joins two complete, related sentences; or separates list items that contain commas"),
        ("Colon :", "introduces a list, an explanation or an example after a complete sentence"),
        ("Hyphen -", "joins compound modifiers: “real-time data”, “user-friendly”"),
        ("En dash –", "ranges: “pages 10–15”, “2020–2024”"),
        ("Apostrophe ’", "possession (the server’s log) and contractions (it’s); never plurals (“APIs”, not “API’s”)")],
       "Six marks you will use daily.")}
{box("trap", "“Three API’s” is wrong: plurals of acronyms take no apostrophe, so “three APIs”. A colon must follow a <b>complete</b> sentence: “The steps are: install, run” is wrong in strict style; “Follow these steps: install, run” is right.")}
{box("tip", "Numbers: in technical writing use numerals for measurements, units and anything above nine (5 MB, 12 users); spell out a number that <b>starts a sentence</b> (“Twelve users reported…”). Always leave a space between number and unit: “5 GB”, not “5GB” (SI style).")}
"""))

    s.append(("Readability formulas", f"""
<p>Readability formulas estimate how hard a text is, from sentence length and word length. They do not
measure accuracy or logic, only surface difficulty.</p>
{fml('''Gunning Fog index = 0.4 × [ (words ÷ sentences) + 100 × (complex words ÷ words) ]
   complex word = 3 or more syllables (not counting names, jargon, -ed/-es endings)
   result ≈ years of schooling needed; aim for about 8–12 for general readers

Flesch Reading Ease = 206.835 − 1.015 × (words ÷ sentences)
                              − 84.6 × (syllables ÷ words)
   0–100 scale: HIGHER = EASIER (60–70 = plain English; below 30 = very hard)

Flesch–Kincaid Grade = 0.39 × (words ÷ sentences)
                     + 11.8 × (syllables ÷ words) − 15.59
   result = US school grade needed''')}
<h3>Worked example</h3>
{fml('''Text: 100 words, 5 sentences, 150 syllables, 10 complex words
   words per sentence = 100 ÷ 5 = 20
   syllables per word = 150 ÷ 100 = 1.5
Fog  = 0.4 × (20 + 100 × 10/100) = 0.4 × (20 + 10) = 12
FRE  = 206.835 − 1.015 × 20 − 84.6 × 1.5
     = 206.835 − 20.3 − 126.9 = 59.6   (fairly difficult)
FK   = 0.39 × 20 + 11.8 × 1.5 − 15.59 = 7.8 + 17.7 − 15.59 = 9.9''')}
{scale([(0.1, "0–30", "very difficult (legal, academic)"), (0.4, "50–60", "fairly difficult"),
        (0.62, "60–70", "plain English"), (0.9, "90–100", "very easy (age 11)")],
       "Flesch Reading Ease: higher scores mean easier text.", left="hard", right="easy")}
{box("trap", "Fog and Flesch–Kincaid: <b>higher = harder</b>. Flesch Reading Ease: <b>higher = easier</b>. Mixing these up is the most common error.")}
"""))

    s.append(("Making documents easy to scan", f"""
{cards([("Headings", "descriptive: “How to reset your password”, not “Section 3”"),
        ("Lists", "numbered for steps in order; bullets for items in no order"),
        ("Tables", "for comparing items across the same attributes"),
        ("Visuals", "diagrams, charts and screenshots, each numbered with a caption"),
        ("White space", "short paragraphs (3–5 lines) and margins"),
        ("Consistency", "same term for the same thing; a style guide")],
       "Design elements that help readers scan.")}
{stack([("Title", "says exactly what the page is"), ("Purpose / summary", "1–3 lines: what and why"),
        ("Prerequisites", "what you need first"), ("Numbered steps", "one action per step, imperative"),
        ("Expected result", "what the reader should see"), ("Troubleshooting", "common errors and fixes")],
       "A standard skeleton for instructions or a how-to page.", title="Instruction document")}
{box("tip", "Each step in an instruction should have <b>one action</b>, start with a verb and give the result: “Click <b>Save</b>. The status changes to Saved.” Put warnings <b>before</b> the step they apply to, not after.")}
"""))
    return s


REMEMBER = [
    "Technical writing is reader-centred, accurate, clear, concise, objective.",
    "Know your audience (expert, technician, manager, lay) and purpose (inform, instruct, persuade, record).",
    "Process: prewrite → draft → revise (content) → edit (style) → proofread (surface).",
    "Plain language: short sentences (15–20 words), active voice, common words, strong verbs.",
    "Active voice names the doer; passive is fine when the doer does not matter.",
    "Avoid nominalisations, redundancy, clichés, biased words.",
    "affect (verb) / effect (noun); fewer (countable) / less (uncountable); i.e. restates / e.g. examples.",
    "Plural acronyms: APIs, not API’s. Hyphen for compound modifiers, en dash for ranges.",
    "Fog and FK: higher = harder. Flesch Reading Ease: higher = easier.",
    "Warnings go before the step. One action per step.",
]
FORMULAS = """Fog = 0.4 × [w/s + 100 × complex/w]
FRE = 206.835 − 1.015 × (w/s)
            − 84.6 × (syl/w)
FK  = 0.39 × (w/s) + 11.8 × (syl/w)
            − 15.59
w/s = words per sentence; target 15-20
complex word = 3+ syllables
% cut = (old − new) ÷ old × 100"""
SYMPTOMS = [
    ("a busy manager will read only the first page", "executive summary: decision first"),
    ("“make a decision”, “implementation of”", "nominalisation → use the verb"),
    ("“the bug was fixed” — who fixed it?", "passive hides the doer → active voice"),
    ("“After running the test, the server crashed”", "dangling modifier"),
    ("list items in mixed forms", "faulty parallelism"),
    ("the higher the score, the easier the text", "Flesch Reading Ease"),
    ("score equals years of schooling", "Gunning Fog / Flesch–Kincaid"),
    ("adding a section or reordering points", "revising, not proofreading"),
    ("“three API’s”", "wrong apostrophe → APIs"),
    ("instructions with warnings", "put the warning before the step"),
]

QA = [
    ("Which is the main aim of technical writing?",
     "To help a specific reader understand and act on information", ["To entertain the reader",
     "To show the writer’s vocabulary", "To leave room for many interpretations"],
     "Technical writing is reader-centred and practical."),
    ("Which stage of the writing process deals with adding missing content and reordering sections?",
     "Revising", ["Proofreading", "Prewriting", "Publishing"], "Revising changes content and structure; proofreading fixes surface errors."),
    ("Which sentence is in the active voice?",
     "The script backs up the database every night.", ["The database is backed up every night.",
     "The database was backed up by the script.", "Backups are taken every night."],
     "The doer (script) is the subject and comes before the verb."),
    ("“Make a decision” and “carry out an investigation” are examples of:",
     "Nominalisation", ["Parallelism", "Dangling modifiers", "Active voice"], "A verb turned into a noun. Use “decide” and “investigate”."),
    ("Which pair is used correctly?",
     "The new cache had a big effect on speed.", ["The new cache had a big affect on speed.",
     "The update will effect all users’ data badly.", "Its a known issue in the release."],
     "Effect is the noun. “Affect” is the verb, and “its” needs to be “it’s” (it is)."),
    ("For the Flesch Reading Ease score, a higher number means the text is:",
     "Easier to read", ["Harder to read", "More accurate", "Longer"], "Flesch Reading Ease: higher = easier."),
    ("A <b>complex word</b> in the Gunning Fog index is a word with:",
     "Three or more syllables", ["More than ten letters", "A technical meaning", "Two or more syllables"],
     "Fog counts words with 3+ syllables (with some exceptions)."),
    ("Which is the correct plural of the acronym API?",
     "APIs", ["API’s", "APIs’", "Api’s"], "Plurals take no apostrophe."),
    ("Which document is written for a <b>lay</b> audience?",
     "A patient information leaflet for a new medicine", ["A research paper for cardiologists",
     "A circuit specification for engineers", "A code review comment for developers"],
     "Lay readers have no specialised background."),
    ("Numbered lists should be used for:",
     "Steps that must be done in order", ["Items with no order", "Long paragraphs of explanation", "Quotations"],
     "Numbers signal sequence; bullets are for unordered items."),
]
QB = [
    ("Your design document will be read by the CFO, who has five minutes. What should you put first?",
     "A short summary with the recommendation, cost and risk", ["The full database schema",
     "A history of the project since 2019", "The list of references"],
     "Executives read the summary; lead with the decision they must make."),
    ("An incident report says: “Mistakes were made and the database was deleted.” What is the main weakness?",
     "The passive voice hides who did what, so the cause is unclear", ["It is too short",
     "It uses too many numbers", "It uses the imperative mood"],
     "Passive voice removes the doer; incident reports need clear responsibility and cause."),
    ("A step in a guide says: “Delete the folder. Warning: this cannot be undone.” What should change?",
     "Move the warning before the step", ["Remove the warning", "Put the warning in the appendix", "Write the step in passive voice"],
     "Readers act as they read; the warning must come before the action."),
    ("A developer writes: “After deploying the patch, the error rate dropped.” What is wrong?",
     "Dangling modifier: the error rate did not deploy the patch", ["Subject–verb agreement",
     "A comma splice", "Nothing; it is correct"],
     "The opening phrase has no doer; it seems to attach to “the error rate”."),
    ("A list reads: “The tool lets you upload files, editing records and to export reports.” How do you fix it?",
     "Make it parallel: “upload files, edit records and export reports”", ["Add a semicolon after files",
     "Use passive voice for all three", "Change “lets” to “let”"],
     "All items should share the same grammatical form."),
    ("A sentence reads: “The list of open defects are getting longer.” What is the error?",
     "Subject–verb agreement: the subject is “list”, so “is”", ["A misplaced modifier", "A dangling modifier",
     "An apostrophe error"], "The head noun is the singular “list”."),
    ("Your API guide is for experienced backend engineers. Which approach fits best?",
     "Precise technical terms, code samples and reference tables", ["Long analogies explaining what a server is",
     "A story-style narrative", "Only screenshots with no text"],
     "Write to the audience’s level; experts want precision and reference material."),
    ("A colleague’s sentence: “Due to the fact that the server is in a state of overload at this point in time, requests fail.” Best rewrite?",
     "“Requests fail because the server is overloaded.”", ["“Requests are failing due to the fact of overload.”",
     "“At this point in time, overload causes failure states.”", "“The server, which is in a state of overload, now fails.”"],
     "Remove wordy phrases and the nominalisation."),
    ("A writer keeps fixing commas while writing the first draft and never finishes. What is the best advice?",
     "Draft first, then revise and edit in separate passes", ["Proofread each sentence before writing the next",
     "Skip prewriting", "Use more passive voice"],
     "Mixing drafting and editing slows writing; separate the stages."),
]
QC = [
    ("In technical writing, ambiguity is acceptable if the style is elegant.", "F", "Technical writing needs one meaning only."),
    ("A higher Gunning Fog index means the text is harder to read.", "T", "Fog estimates years of schooling; higher = harder."),
    ("Proofreading should be done before revising content.", "F", "Revise content first; proofread last."),
    ("Instructions are normally written in the imperative mood.", "T", "“Click Save”, “Restart the server”."),
    ("“Fewer” is used with countable nouns and “less” with uncountable nouns.", "T", "Fewer bugs, less memory."),
    ("The passive voice is always wrong in technical writing.", "F", "It is fine when the doer is unknown or unimportant, as in many lab methods."),
    ("“i.e.” introduces examples, while “e.g.” restates.", "F", "It is the other way: i.e. = that is; e.g. = for example."),
    ("A semicolon can join two complete, closely related sentences.", "T", "That is its main use."),
]
QD = [
    ("A paragraph has 240 words in 12 sentences. What is the average sentence length?",
     "20 words", ["12 words", "24 words", "28.8 words"], "240 ÷ 12 = 20."),
    ("A text has 100 words, 5 sentences and 10 words of three or more syllables. What is its Gunning Fog index?",
     "12", ["8", "10", "30"], "0.4 × (100/5 + 100 × 10/100) = 0.4 × (20 + 10) = 12."),
    ("A text has 200 words, 20 sentences and 20 complex words. What is its Fog index?",
     "8", ["4", "12", "10"], "0.4 × (10 + 10) = 8."),
    ("A text has 100 words, 5 sentences and 150 syllables. What is its Flesch Reading Ease score (nearest whole number)?",
     "60", ["70", "45", "80"], "206.835 − 1.015 × 20 − 84.6 × 1.5 = 206.835 − 20.3 − 126.9 = 59.6 ≈ 60."),
    ("Same text: 20 words per sentence and 1.5 syllables per word. What is the Flesch–Kincaid grade (one decimal)?",
     "9.9", ["7.8", "12.0", "17.7"], "0.39 × 20 + 11.8 × 1.5 − 15.59 = 7.8 + 17.7 − 15.59 = 9.91."),
    ("A sentence is cut from 30 words to 18 words. By what percentage was it shortened?",
     "40%", ["12%", "60%", "18%"], "(30 − 18) ÷ 30 = 12 ÷ 30 = 0.4."),
    ("In a 40-sentence report, 12 sentences are passive. What share is passive?",
     "30%", ["12%", "28%", "48%"], "12 ÷ 40 = 0.30."),
    ("If you lower the words per sentence from 25 to 15 (all else equal), by how much does the Fog index fall?",
     "4 points", ["10 points", "2.5 points", "0.4 points"], "Fog changes by 0.4 × (25 − 15) = 0.4 × 10 = 4."),
    ("By the Flesch Reading Ease scale, which score band is usually called “plain English”?",
     "60–70", ["0–30", "30–50", "90–100"], "60–70 is standard plain English; 90–100 is very easy."),
]
HOW = ("<b>32–36:</b> ready for Chapter 3 (Reports and Proposals). <b>26–31:</b> redo the readability numericals in "
       "Section 9 and the grammar table in Section 7. <b>Below 26:</b> reread Sections 4, 5 and 9.")
