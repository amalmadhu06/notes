from gen import flow, cards, vs, matrix, pyramid, cycle, stack, scale, box, table, fml

N = 5
TITLE = "Business Correspondence: Emails, Letters, Memos and Minutes"
SUB = "Writing the everyday documents of working life, with the right format and tone"
SYL = "Email etiquette, formal letters (formats, parts, types), memos, circulars, notices, agenda and minutes of meetings, résumé and cover letter"
ABLE = [
    "How to structure a professional email and the etiquette rules MCQs test (To, CC, BCC, Reply All).",
    "The parts of a formal letter and the block, modified-block and semi-block formats.",
    "Direct vs indirect plans for good news, routine requests and bad news.",
    "The difference between a memo, circular, notice and letter.",
    "How to write an agenda, a notice of meeting and minutes; quorum.",
    "How to write a résumé and cover letter that pass both an ATS and a human.",
]


def SECTIONS():
    s = []
    s.append(("Professional email", f"""
{stack([("Subject line", "specific: what + action + date"), ("Greeting", "“Hi Priya,” / “Dear Mr Rao,”"),
        ("Purpose (BLUF)", "first line: what you want"), ("Details", "short paragraphs or bullets"),
        ("Action and deadline", "who does what by when"), ("Closing", "“Regards,” / “Thanks,”"),
        ("Signature", "name, role, team, phone")],
       "The anatomy of a professional email.", title="Email")}
{vs(["Subject: “Hi” or “Urgent!!!”", "Main request hidden in paragraph 3", "ALL CAPITALS (reads as shouting)",
     "Reply All to 200 people for “Thanks”", "Attachment mentioned, not attached"],
    ["Subject: “Approval needed: AWS budget by Fri 13 Dec”", "BLUF: Bottom Line Up Front", "Normal case; bold one key word if needed",
     "Reply only to the sender", "Attach first, then write the email"],
    "Email habits.", "✗ Poor", "✓ Professional")}
{table(["Field", "Use it for"], [
    ["<b>To</b>", "people who must read and act"],
    ["<b>CC</b> (carbon copy)", "people who should know but need not act; all recipients can see CC"],
    ["<b>BCC</b> (blind carbon copy)", "hide recipients from each other, e.g. a mail to many external people; protects their addresses"],
], ["30%", "70%"])}
{box("tip", "<b>BLUF</b> (Bottom Line Up Front): put the request or conclusion in the first one or two lines. Keep one topic per email so it can be tracked and forwarded.")}
{box("trap", "Using <b>CC</b> to send a mail to 300 external customers exposes everyone’s address: a privacy breach. Use <b>BCC</b>. Also, BCC recipients who press Reply All can reveal that they were copied.")}
"""))

    s.append(("Tone: you-attitude and positive wording", f"""
<p><b>You-attitude</b> means writing from the reader’s point of view: what they get, what they need to do.</p>
{table(["Writer-centred (“I/we”)", "Reader-centred (“you”)"], [
    ["“We are pleased to announce our new portal.”", "“You can now check your claim status online, 24×7.”"],
    ["“I need the report by Friday.”", "“Could you send the report by Friday, so your numbers are in the board deck?”"],
    ["“You failed to attach the invoice.”", "“The invoice was not attached; could you resend it?”"],
], ["50%", "50%"])}
{box("trap", "You-attitude does <b>not</b> mean using “you” everywhere. In <b>negative</b> situations, “you” can sound like blame (“You made an error”). Then use a neutral or passive form: “An error occurred in the invoice.”")}
{scale([(0.1, "Rude", "“Send it now.”"), (0.4, "Blunt", "“Send the file.”"), (0.7, "Polite", "“Please send the file.”"),
        (0.88, "Courteous", "“Could you send the file by 4 pm? Thanks.”")],
       "Tone from rude to courteous.", left="harsh", right="courteous")}
"""))

    s.append(("Formal letters: parts and layouts", f"""
{stack([("Letterhead / sender’s address", "organisation name, address"), ("Date", "11 December 2026"),
        ("Reference number", "optional: Ref: HR/2026/115"), ("Inside address", "recipient’s name, title, address"),
        ("Attention line", "optional: Attn: Purchase Manager"), ("Salutation", "Dear Ms Iyer,"),
        ("Subject line", "Subject: Order of 20 laptops"), ("Body", "opening, details, closing paragraph"),
        ("Complimentary close", "Yours sincerely,"), ("Signature block", "signature, name, designation"),
        ("Enclosures / CC", "Encl: quotation; cc: Accounts")],
       "Parts of a formal business letter, in order.", title="Formal letter")}
{cards([("Full block", "every line starts at the left margin; no indents. Most common and modern."),
        ("Modified block", "date, close and signature start at the centre; paragraphs not indented."),
        ("Semi-block", "like modified block, but each paragraph is indented.")],
       "Three common letter layouts.")}
{table(["Salutation", "Matching close (British/Indian usage)"], [
    ["Dear Sir / Dear Madam (name unknown)", "Yours faithfully,"],
    ["Dear Mr Rao (name known)", "Yours sincerely,"],
    ["Dear Priya (friendly, known)", "Best regards, / Kind regards,"],
], ["55%", "45%"])}
{box("trap", "In British and Indian usage: <b>name unknown → “Yours faithfully”</b>, <b>name known → “Yours sincerely”</b>. American usage uses “Sincerely” for both. Note: in the <b>full block</b> format, nothing is indented and nothing is centred.")}
"""))

    s.append(("Planning messages: direct vs indirect", f"""
{flow([("Good news / routine", "direct: main point first"), ("Request", "direct: request first, then reasons, then a polite close"),
       ("Bad news / refusal", "indirect: buffer → reasons → bad news → alternative → goodwill close"),
       ("Persuasion", "indirect: AIDA")],
      "Which plan fits which message.")}
{flow([("Buffer", "neutral, friendly opening; no false hope"), ("Reasons", "explain the facts first"),
       ("Bad news", "state it clearly but briefly, often in the middle"), ("Alternative", "what you can offer"),
       ("Goodwill close", "forward-looking, positive")],
      "The indirect plan for bad news (the “buffer” method).")}
{cards([("Attention", "grab interest: a striking fact or question"), ("Interest", "show how it helps the reader"),
        ("Desire", "make them want it: benefits, proof"), ("Action", "clear next step: “Reply by Friday to book a demo”")],
       "AIDA: the persuasive (sales) plan.", cols=4)}
{box("tip", "Complaint (claim) letters use the <b>direct</b> plan: state the problem clearly, give facts (order number, date), say what you want, and stay polite. An <b>adjustment letter</b> is the company’s reply to a claim.")}
"""))

    s.append(("Memos, circulars and notices", f"""
{table(["Document", "Audience", "Key features"], [
    ["<b>Memo</b> (memorandum)", "internal, inside the organisation", "TO, FROM, DATE, SUBJECT header; no salutation or complimentary close; brief"],
    ["<b>Circular</b>", "internal, a large group at once", "same message to many; numbered; e.g. holiday list, new policy"],
    ["<b>Notice</b>", "a group; often displayed on a board or portal", "title “NOTICE”, date, short, issued by an authority, signed"],
    ["<b>Letter</b>", "usually external", "full letter format with salutation and close"],
], ["20%", "30%", "50%"])}
{fml('''MEMORANDUM
TO:      All Backend Engineers
FROM:    Anita Rao, Engineering Manager
DATE:    11 December 2026
SUBJECT: On-call rota for the year-end freeze

From 20 December, the on-call rota will change to 12-hour shifts...''')}
{box("trap", "A memo has <b>no salutation</b> (“Dear…”) and <b>no complimentary close</b> (“Yours sincerely”). It is internal. If an option says memos go to external clients, it is wrong.")}
"""))

    s.append(("Meetings: notice, agenda and minutes", f"""
{flow([("Notice", "date, time, venue / link, who should attend"), ("Agenda", "ordered list of items to discuss"),
       ("Meeting", "chair runs it; secretary records"), ("Minutes", "official record of decisions and actions"),
       ("Action follow-up", "owners and deadlines tracked")],
      "The life of a formal meeting.")}
{table(["Term", "Meaning"], [
    ["<b>Agenda</b>", "list of items to be discussed, in order; sent before the meeting with the notice"],
    ["<b>Minutes</b>", "the written, official record of what was decided, by whom, and actions"],
    ["<b>Quorum</b>", "the minimum number of members who must be present for decisions to be valid"],
    ["<b>Chairperson</b>", "runs the meeting and keeps order"],
    ["<b>Motion / resolution</b>", "a formal proposal; once passed by vote it becomes a resolution"],
    ["<b>AOB</b>", "Any Other Business: last item on the agenda"],
    ["<b>Adjournment</b>", "the meeting stops and continues later"],
], ["25%", "75%"])}
{cards([("Verbatim minutes", "every word recorded; legal or parliamentary settings"),
        ("Narrative minutes", "a summary of the discussion and decisions"),
        ("Resolution / action minutes", "only decisions and actions with owners and deadlines; most common in companies")],
       "Kinds of minutes.")}
{box("tip", "Minutes are written in the <b>past tense</b>, in the <b>third person</b>, and record decisions and action items with <b>owner and deadline</b>. They are approved (confirmed) at the next meeting.")}
"""))

    s.append(("Résumé and cover letter", f"""
{stack([("Header", "name, phone, email, LinkedIn/GitHub, city"), ("Summary", "2–3 lines: role, years, strengths"),
        ("Experience", "reverse chronological; impact bullets"), ("Skills", "languages, tools, cloud"),
        ("Projects", "what, how, result"), ("Education", "degree, institute, year"),
        ("Certifications / awards", "only relevant ones")],
       "A standard reverse-chronological résumé.", title="Résumé")}
{vs(["“Responsible for payment APIs.”", "“Worked on performance.”", "Photo, age, religion, marital status",
     "Fancy two-column design with tables and icons", "Five pages long"],
    ["“Built a retry service that cut failed UPI payments by 18%.”", "“Cut p95 latency from 900 ms to 250 ms.”",
     "Only job-relevant information", "Simple layout that an ATS can parse", "1 page (fresher), 2 pages (experienced)"],
    "Résumé bullets and layout.", "✗ Weak", "✓ Strong")}
{box("tip", "Write bullets as <b>Action verb + task + measurable result</b> (the STAR or XYZ idea: “Accomplished X, as measured by Y, by doing Z”). Match keywords from the job description so the <b>ATS</b> (Applicant Tracking System) finds them.")}
{box("tip", "A <b>CV</b> (curriculum vitae) is a long, complete academic record (publications, teaching). A <b>résumé</b> is a short, targeted summary for a job. A <b>cover letter</b>: why this job, what you offer (2–3 proofs), a request for an interview, in under one page.")}
"""))
    return s


REMEMBER = [
    "Email: clear subject, BLUF, one topic, action + deadline, signature.",
    "To = act; CC = informed, visible; BCC = hidden recipients (use for mass external mail).",
    "You-attitude = reader’s view; avoid “you” in blame.",
    "Name unknown → Yours faithfully; name known → Yours sincerely (British/Indian).",
    "Full block: everything left-aligned, no indents.",
    "Good news, requests, claims → direct. Bad news → indirect (buffer). Persuasion → AIDA.",
    "Memo = internal, TO/FROM/DATE/SUBJECT, no salutation or close.",
    "Agenda before, minutes after. Quorum = minimum attendance for valid decisions.",
    "Minutes: past tense, third person, decisions and owners.",
    "Résumé bullets: action verb + result with numbers; ATS-friendly layout.",
]
FORMULAS = """Email = Subject + BLUF + details
        + action/deadline + close
Bad news: Buffer → Reasons → News
          → Alternative → Goodwill
AIDA: Attention, Interest, Desire, Action
Quorum check: present ≥ required
Bullet: Verb + task + number + impact"""
SYMPTOMS = [
    ("sending one mail to many customers privately", "BCC"),
    ("person must know but not act", "CC"),
    ("“Dear Sir/Madam” closing", "Yours faithfully"),
    ("refusing a customer’s request", "indirect plan with a buffer"),
    ("sales letter structure", "AIDA"),
    ("internal note with TO / FROM / SUBJECT", "memo"),
    ("list of items sent before a meeting", "agenda"),
    ("official record of decisions", "minutes"),
    ("minimum members for a valid decision", "quorum"),
    ("résumé not picked up by the portal", "ATS keywords / simple layout"),
]

QA = [
    ("Which email field hides recipients’ addresses from each other?",
     "BCC", ["CC", "To", "Reply-To"], "Blind carbon copy."),
    ("BLUF in business writing means:",
     "Bottom Line Up Front", ["Brief Letter Using Format", "Business Letter Under File", "Best Language Used First"],
     "Put the key point or request first."),
    ("A memo is mainly used for:",
     "Internal communication within an organisation", ["Letters to external clients", "Legal contracts", "Press releases"],
     "Memos are internal."),
    ("In British and Indian usage, a letter that begins “Dear Sir” should close with:",
     "Yours faithfully", ["Yours sincerely", "Cheers", "Love"], "Name unknown → Yours faithfully."),
    ("In the full block letter format:",
     "All lines start at the left margin", ["The date is centred", "Paragraphs are indented", "The signature is on the right"],
     "Full block = everything left-aligned."),
    ("The list of topics to be discussed in a meeting, sent in advance, is the:",
     "Agenda", ["Minutes", "Quorum", "Memo"], "Agenda comes before; minutes after."),
    ("The minimum number of members needed for a meeting’s decisions to be valid is the:",
     "Quorum", ["Agenda", "Motion", "Chair"], "Quorum."),
    ("AIDA stands for:",
     "Attention, Interest, Desire, Action", ["Aim, Idea, Detail, Answer", "Audience, Intent, Draft, Approve",
     "Attention, Information, Decision, Agreement"], "The classic persuasive sequence."),
    ("Which document is a short, targeted summary of your work history for a specific job?",
     "Résumé", ["CV in the academic sense", "Memo", "Minutes"], "A résumé is short and targeted."),
    ("Writing from the reader’s point of view is called:",
     "You-attitude", ["Passive voice", "Jargon", "Indirect order"], "Focus on the reader’s needs and benefits."),
]
QB = [
    ("You must refuse a long-time client’s request for a free feature. Which plan is best?",
     "Indirect: buffer, reasons, the refusal, an alternative, goodwill close", ["Direct: “No.” in the first line, nothing else",
     "AIDA sales plan", "Send it as a memo"], "Bad news to valued readers uses the indirect plan."),
    ("Your email to the VP has the subject “Update” and the request is in the fourth paragraph. Best fix?",
     "Use a specific subject and put the request in the first line", ["Mark it high priority and resend",
     "Add more background first", "CC the whole company"], "Specific subject + BLUF."),
    ("HR must send a policy change to 2,000 employees at once. Which document fits best?",
     "A circular", ["A cover letter", "A claim letter", "A résumé"], "One message to many internal readers."),
    ("You need to email a webinar invite to 300 external customers. How should you address it?",
     "Put customers in BCC", ["Put all customers in CC", "Put all customers in To", "Send 300 separate faxes"],
     "BCC protects addresses and avoids Reply All storms."),
    ("A manager writes: “You made a mistake in the invoice.” How can it be more tactful?",
     "“There is an error in the invoice; could you check line 4?”", ["“You always make mistakes.”",
     "“YOU MADE A MISTAKE.”", "“Mistake found. Fix.”"], "Avoid blaming “you” in negative messages."),
    ("Only 4 of 12 committee members attend a meeting where the quorum is one-third. What is true?",
     "The quorum is met, so decisions can be made", ["The quorum is not met", "The meeting must be adjourned",
     "Quorum does not matter"], "One-third of 12 = 4; present = 4, so quorum is met."),
    ("Your minutes say: “Ravi will maybe look into the bug sometime.” What is wrong?",
     "No clear owner commitment or deadline for the action", ["It is in the past tense",
     "It names a person", "Minutes should not mention bugs"], "Action items need a clear owner and deadline."),
    ("A résumé bullet reads: “Responsible for database work.” Which rewrite is best?",
     "“Redesigned indexes, cutting report query time from 40 s to 3 s.”", ["“Was responsible for many database things.”",
     "“Database expert and hard worker.”", "“Did database work for 2 years.”"],
     "Action verb + task + measurable result."),
    ("You are writing a complaint about a laptop that arrived damaged. Which approach is best?",
     "Direct: state the problem, give order details, request a replacement, stay polite", ["Indirect with a long buffer about the weather",
     "Angry tone in capital letters", "AIDA plan"], "Claim letters use the direct plan with facts."),
]
QC = [
    ("A memo normally begins with a salutation such as “Dear Sir”.", "F", "Memos have no salutation."),
    ("CC recipients can be seen by all other recipients.", "T", "Only BCC is hidden."),
    ("Minutes are usually written in the future tense.", "F", "Minutes record what happened: past tense."),
    ("The bad-news plan often begins with a neutral buffer.", "T", "The buffer softens the message."),
    ("In full block format, paragraphs are indented.", "F", "Nothing is indented."),
    ("AOB stands for “Any Other Business” and is usually the last agenda item.", "T", "It closes the agenda."),
    ("An ATS-friendly résumé uses complex tables and graphics for every section.", "F", "Simple layouts parse better."),
    ("A cover letter should usually be under one page.", "T", "Short and targeted."),
]
QD = [
    ("A committee has 15 members and the quorum is one-third. What is the minimum attendance?",
     "5", ["3", "7", "10"], "15 ÷ 3 = 5."),
    ("A committee has 20 members; quorum is 40%. Seven attend. How many more are needed?",
     "1", ["0", "3", "8"], "40% of 20 = 8; 8 − 7 = 1."),
    ("A board has 9 members and the quorum is “more than half”. What is the minimum attendance?",
     "5", ["4", "4.5", "6"], "Half of 9 is 4.5; more than half means at least 5."),
    ("You send an email To 2 people, CC 3 people and BCC 4 people. How many people can a To-recipient see on the mail?",
     "5 (the 2 To and 3 CC recipients)", ["9", "2", "4"], "BCC recipients are hidden, so 2 + 3 = 5."),
    ("A team gets 120 emails a day; 30% are “Reply All” messages that did not need everyone. How many unneeded emails is that?",
     "36", ["30", "84", "12"], "0.30 × 120 = 36."),
    ("A résumé bullet says latency fell from 800 ms to 200 ms. What is the percentage reduction?",
     "75%", ["25%", "400%", "60%"], "(800 − 200) ÷ 800 = 0.75."),
    ("A one-page cover letter guideline is about 250–400 words. Your draft is 520 words. How many words, at least, should you cut?",
     "120", ["270", "520", "20"], "520 − 400 = 120."),
    ("AIDA has how many stages?",
     "4", ["3", "5", "6"], "Attention, Interest, Desire, Action."),
    ("The bad-news plan described has how many parts (buffer, reasons, bad news, alternative, goodwill close)?",
     "5", ["3", "4", "6"], "Five parts."),
]
HOW = ("<b>32–36:</b> ready for Chapter 6 (Presentations, GD and Interviews). <b>26–31:</b> reread Sections 1, 3 and 6. "
       "<b>Below 26:</b> reread the whole chapter; correspondence formats are easy marks.")
