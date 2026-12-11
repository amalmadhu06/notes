from gen import flow, cards, vs, matrix, pyramid, cycle, stack, scale, box, table, fml

N = 6
TITLE = "Presentations, Group Discussions and Interviews"
SUB = "Speaking skills for the seminar room, the GD round and the interview chair"
SYL = "Planning and delivering presentations, slide design, handling questions, stage fear, group discussion, interview types and techniques, STAR method"
ABLE = [
    "How to plan a talk: purpose, audience, structure (tell them what you will tell them).",
    "Slide design rules: 10/20/30, 6×6, one idea per slide, contrast and font size.",
    "Delivery: voice, pace, pauses, eye contact, posture, handling questions and nerves.",
    "What evaluators look for in a group discussion, and the roles people play.",
    "Interview types (structured, behavioural, technical, stress, panel) and the STAR method.",
    "The common traps and answers for each.",
]


def SECTIONS():
    s = []
    s.append(("Planning a presentation", f"""
{flow([("Purpose", "inform, persuade, train, update?"), ("Audience", "who, how many, what they know"),
       ("Key message", "one sentence they must remember"), ("Structure", "opening, body (3 points), close"),
       ("Visuals", "slides, demo, handouts"), ("Rehearse", "time it, out loud")],
      "Six steps to plan a talk.")}
{stack([("Opening (10–15%)", "hook, purpose, roadmap of the talk"), ("Body (70–80%)", "2–4 main points, each with evidence"),
        ("Close (10%)", "summary, key message, call to action"), ("Q&amp;A", "prepared answers, backup slides")],
       "The classic three-part structure.", title="Talk")}
{box("oneline", "<b>Tell them what you will tell them, tell them, then tell them what you told them.</b> Repetition helps listeners, who cannot reread a talk.")}
{cards([("Story / anecdote", "a short real story that leads into the problem"), ("Startling fact", "“UPI handled over 13 billion transactions in one month.”"),
        ("Question", "“How many of you lost a payment last month?”"), ("Quote or visual", "a striking image or a short quote")],
       "Four ways to open a talk (the hook).", cols=4)}
{box("trap", "Do not open with an apology (“Sorry, I am not well prepared”) or a long self-introduction. The first 30 seconds decide attention.")}
"""))

    s.append(("Designing slides", f"""
{cards([("10/20/30 rule", "Guy Kawasaki: 10 slides, 20 minutes, 30-point minimum font (for pitches)"),
        ("6×6 rule", "at most about 6 bullets per slide, 6 words per bullet"),
        ("One idea per slide", "the slide title states the point as a sentence"),
        ("Contrast", "dark text on light background (or the reverse); no red–green pairs"),
        ("Visuals over text", "chart, diagram or photo beats a paragraph"),
        ("Consistent design", "same fonts, colours, positions throughout")],
       "Slide design rules often asked in exams.")}
{vs(["Full paragraphs read aloud from the slide", "10 bullets in 14-point font", "Animated text flying in from every side",
     "Title “Results”", "Low contrast: yellow on white"],
    ["Key phrases; you speak the detail", "3–5 bullets, large font (24–30 pt or more)", "Simple builds only when they help",
     "Title “Retries cut failures by 18%”", "High contrast, readable from the back"],
    "Slide habits.", "✗ Death by PowerPoint", "✓ Clear slides")}
{box("tip", "A rough pace is <b>1–2 minutes per slide</b>. For a 20-minute talk that is about 10–20 slides. The <b>assertion–evidence</b> model: a full-sentence claim as the slide title, a visual as evidence below it.")}
"""))

    s.append(("Delivery: voice and body", f"""
{cards([("Voice", "volume to reach the back; vary pitch; no monotone"), ("Pace", "about 120–160 words per minute; slow down for key points"),
        ("Pauses", "pause before and after the key message; replaces “umm”"), ("Eye contact", "look at people in all parts of the room, 3–5 s each"),
        ("Posture", "stand straight, weight on both feet, open hands"), ("Movement", "purposeful; do not pace or rock")],
       "Delivery habits.")}
{table(["Delivery method", "When it fits", "Risk"], [
    ["<b>Extempore</b> (extemporaneous)", "most talks: prepared, rehearsed, spoken from notes / key points", "needs practice"],
    ["<b>Impromptu</b>", "no preparation: a sudden “say a few words”", "rambling"],
    ["<b>Manuscript</b>", "exact words matter: legal statements, press releases", "reading, no eye contact"],
    ["<b>Memorised</b>", "short toasts, openings", "forgetting, sounding robotic"],
], ["28%", "47%", "25%"])}
{box("trap", "<b>Extempore</b> in formal public-speaking terms means <b>prepared but not memorised</b>, delivered from notes. <b>Impromptu</b> means with no preparation. Exams test this difference; in everyday Indian usage “extempore” is often used for impromptu.")}
"""))

    s.append(("Stage fear and handling questions", f"""
<p>Nervousness (glossophobia) is normal. The body’s stress response gives a fast heartbeat and a dry
mouth. You cannot remove it, but you can manage it.</p>
{cards([("Prepare and rehearse", "rehearse aloud 3+ times; know your first two minutes cold"),
        ("Breathe", "slow belly breathing: in for 4, out for 6"),
        ("Reframe", "treat the energy as excitement, not fear"),
        ("Arrive early", "check the projector, mic and clicker"),
        ("Find friendly faces", "speak to them first"),
        ("Focus on the message", "not on yourself")],
       "Managing stage fear.")}
{flow([("Listen fully", "do not interrupt"), ("Repeat / rephrase", "so everyone hears it"), ("Answer briefly", "to the whole room"),
       ("Check", "“Does that answer it?”")],
      "Handling a question.")}
{box("tip", "If you do not know an answer: say so honestly, offer to find out, and follow up. Never bluff. For a hostile question, stay calm, acknowledge the concern and answer the facts.")}
"""))

    s.append(("Group discussion (GD)", f"""
<p>A <b>GD</b> is a selection round in which 8–12 candidates discuss a topic for about 15–20 minutes while
evaluators watch. It tests communication, reasoning, leadership and teamwork, <b>not</b> who talks most.</p>
{cards([("Factual", "“Impact of UPI on small businesses”"), ("Abstract", "“Red”, “Zero”, “A blank sheet”"),
        ("Controversial", "“Should social media be regulated?”"), ("Case-based", "a short business problem to solve")],
       "Types of GD topics.", cols=4)}
{table(["Evaluators look for", "What it looks like"], [
    ["Content and knowledge", "relevant facts, examples, data"],
    ["Communication", "clear, concise points; good listening"],
    ["Leadership", "starting well, bringing the group back on track, summarising"],
    ["Teamwork", "building on others: “Adding to Riya’s point…”, inviting quiet members"],
    ["Logical reasoning", "structured arguments, cause and effect"],
    ["Composure", "calm under interruption; no aggression"],
], ["35%", "65%"])}
{vs(["Shouting over others", "Speaking very often with no new point", "Silence for the whole GD", "Personal attacks",
     "Only repeating what others said"],
    ["Enter politely at a pause", "Fewer, sharper points with facts", "Speak at least 3–4 quality times",
     "Disagree with the point, not the person", "Summarise and add a new angle"],
    "GD behaviour.", "✗ Hurts your score", "✓ Helps your score")}
{box("tip", "Initiating and summarising carry extra weight, but only if done well. A wrong or weak opening hurts more than speaking second with a strong point.")}
"""))

    s.append(("Interviews: types", f"""
{table(["Type", "What happens"], [
    ["<b>Structured</b>", "same questions in the same order for every candidate; fair and comparable"],
    ["<b>Unstructured</b>", "free conversation; flexible but harder to compare"],
    ["<b>Behavioural</b>", "“Tell me about a time when…”; past behaviour predicts future behaviour"],
    ["<b>Situational</b>", "“What would you do if…”; a hypothetical scenario"],
    ["<b>Technical</b>", "coding, system design, domain knowledge"],
    ["<b>Stress</b>", "deliberate pressure or rudeness to see how you react"],
    ["<b>Panel</b>", "several interviewers at once"],
    ["<b>Exit</b>", "when an employee leaves; to learn why"],
], ["24%", "76%"])}
{box("trap", "<b>Behavioural</b> = past (“Tell me about a time…”). <b>Situational</b> = hypothetical future (“What would you do if…”). Exams mix them up.")}
"""))

    s.append(("The STAR method and common questions", f"""
{flow([("Situation", "context: when, where"), ("Task", "your responsibility or goal"),
       ("Action", "what YOU did, step by step"), ("Result", "outcome with numbers; what you learned")],
      "STAR: how to answer a behavioural question.")}
{fml('''Q: "Tell me about a time you handled a production incident."
S: Payment success rate dropped from 98% to 80% during a sale.
T: I was on call and had to restore it quickly.
A: I checked dashboards, traced it to a bad config, rolled it back,
   and informed the support team.
R: Success rate was back to 98% in 25 minutes; I added a config check
   to the deploy pipeline so it could not recur.''')}
{table(["Question", "What they want"], [
    ["Tell me about yourself", "a 60–90 s pitch: present role, past, why this job"],
    ["Your greatest weakness", "a real but non-fatal weakness and what you are doing about it"],
    ["Why should we hire you?", "match 2–3 of your strengths to their needs, with proof"],
    ["Where do you see yourself in 5 years?", "growth that fits the company"],
    ["Do you have any questions for us?", "always ask 1–2 thoughtful questions"],
], ["40%", "60%"])}
{box("tip", "Spend most of a STAR answer on <b>Action</b> and <b>Result</b>; say “I”, not “we”, for your part; quantify the result.")}
"""))

    s.append(("Interview etiquette, online and offline", f"""
{cards([("Before", "research the company and role; re-read your résumé; prepare STAR stories; test camera and mic"),
        ("During", "on time (online: join 5 min early), formal dress, good posture, listen fully, ask to clarify"),
        ("After", "thank-you email within 24 hours; follow up politely if no reply after the stated time")],
       "Before, during and after the interview.")}
{box("tip", "Online interviews: camera at eye level, face lit from the front, plain background, notifications off, look at the camera (not the screen) when making a key point.")}
{box("trap", "Salary talk: let them raise it first if you can; know the market range; give a range based on research. Never lie about a current offer or salary.")}
"""))
    return s


REMEMBER = [
    "Plan: purpose → audience → key message → structure → visuals → rehearse.",
    "Tell them what you will tell them, tell them, tell them what you told them.",
    "10/20/30 (Kawasaki): 10 slides, 20 min, 30-pt font. 6×6: ≤6 bullets, ≤6 words each.",
    "Speaking pace ≈ 120–160 wpm; ~1–2 min per slide.",
    "Extempore = prepared, from notes; impromptu = no preparation.",
    "Unknown answer: admit, offer to follow up; never bluff.",
    "GD tests quality, reasoning, listening and teamwork, not volume.",
    "Behavioural = past (“a time when”); situational = hypothetical (“what would you do”).",
    "STAR = Situation, Task, Action, Result; most time on Action and Result.",
    "Thank-you mail within 24 hours.",
]
FORMULAS = """Talk: opening 10-15% | body 70-80%
      | close ~10%
Slides ≈ talk minutes ÷ (1 to 2)
Words in talk ≈ minutes × 120-160 wpm
10/20/30: slides | minutes | font pt
6×6: bullets per slide | words per bullet
STAR = Situation + Task + Action + Result"""
SYMPTOMS = [
    ("“Tell me about a time when…”", "behavioural question → STAR"),
    ("“What would you do if…”", "situational question"),
    ("same questions for every candidate", "structured interview"),
    ("interviewer is rude on purpose", "stress interview"),
    ("speech from notes, rehearsed", "extempore"),
    ("asked to speak with no time to prepare", "impromptu"),
    ("10 slides, 20 minutes, 30-pt font", "Guy Kawasaki’s 10/20/30 rule"),
    ("GD member talks the most but adds nothing", "poor GD score; quality over quantity"),
    ("you do not know the answer to a question", "admit, offer to follow up"),
    ("slide full of paragraphs", "“death by PowerPoint”; cut to key phrases"),
]

QA = [
    ("Guy Kawasaki’s 10/20/30 rule means:",
     "10 slides, 20 minutes, 30-point font", ["10 minutes, 20 slides, 30 bullets", "10 bullets, 20 words, 30 slides",
     "10 seconds per slide, 20 slides, 30 minutes"], "For pitch decks."),
    ("A speech prepared in advance and delivered from brief notes is called:",
     "Extempore (extemporaneous)", ["Impromptu", "Manuscript", "Memorised"], "Prepared, not memorised, spoken from notes."),
    ("“Tell me about a time you disagreed with your manager” is a:",
     "Behavioural question", ["Situational question", "Stress question", "Technical question"],
     "It asks about past behaviour."),
    ("In STAR, the “A” stands for:",
     "Action", ["Aim", "Analysis", "Answer"], "Situation, Task, Action, Result."),
    ("An interview where every candidate gets the same questions in the same order is:",
     "Structured", ["Unstructured", "Stress", "Exit"], "Structured for fairness and comparison."),
    ("The fear of public speaking is called:",
     "Glossophobia", ["Claustrophobia", "Acrophobia", "Nomophobia"], "Gloss = tongue."),
    ("In a GD, evaluators value most:",
     "Relevant, well-reasoned points and good listening", ["Speaking the maximum number of times",
     "Interrupting to show confidence", "Staying silent to look calm"], "Quality and teamwork over volume."),
    ("The 6×6 slide guideline suggests:",
     "About 6 bullets per slide and 6 words per bullet", ["6 slides per minute", "6 fonts and 6 colours", "6 images per slide"],
     "A guide to limit text."),
    ("Which part of a talk should state the purpose and give a roadmap?",
     "Opening", ["Close", "Q&amp;A", "Appendix"], "The opening hooks and previews."),
    ("“What would you do if a teammate kept missing deadlines?” is a:",
     "Situational question", ["Behavioural question", "Exit question", "Stress question"], "Hypothetical scenario."),
]
QB = [
    ("During Q&amp;A, someone asks a question you cannot answer. What should you do?",
     "Admit you do not know, offer to find out and follow up", ["Make up a confident answer",
     "Ignore the question", "Say the question is irrelevant"], "Honesty protects credibility."),
    ("Your slides have full paragraphs, and you read them aloud. What is the best fix?",
     "Keep key phrases or visuals on slides and speak the detail", ["Use a smaller font to fit more",
     "Add animations to each line", "Turn your back and read faster"], "Slides support you; they are not a script."),
    ("In a GD, one participant keeps interrupting and shouting. You want to make a point. What is best?",
     "Wait for a pause, enter politely, make a clear point and invite others", ["Shout louder",
     "Stay silent for the rest of the GD", "Criticise the person directly"], "Composure and teamwork score well."),
    ("An interviewer suddenly becomes rude and says your answer is “useless”. What is most likely happening?",
     "A stress interview testing your composure", ["A structured interview", "An exit interview", "A technical error"],
     "Stress interviews create pressure on purpose."),
    ("Your STAR answer spends 2 minutes on the situation and 15 seconds on what you did. What should change?",
     "Spend most of the time on Action and Result", ["Add more background", "Skip the Result",
     "Speak about the team, not yourself"], "Interviewers care most about your actions and outcome."),
    ("A 20-minute conference talk needs slides. About how many?",
     "10 to 20", ["2 to 3", "60 to 80", "100"], "At about 1–2 minutes per slide."),
    ("Before a big demo your hands shake. Which is the most useful step?",
     "Slow breathing and rehearsing the first two minutes until they are automatic", ["Skip rehearsal to stay fresh",
     "Drink lots of coffee", "Apologise to the audience for being nervous"], "Preparation and breathing manage nerves."),
    ("You are asked to “say a few words” at a farewell with no warning. Which delivery is this?",
     "Impromptu", ["Extempore", "Manuscript", "Memorised"], "No preparation time."),
    ("After the interview, what is a good follow-up?",
     "A short thank-you email within 24 hours", ["Calling the interviewer every day",
     "Nothing at all", "Sending your résumé again with no message"], "Polite and timely."),
]
QC = [
    ("In a GD, the person who speaks the most always scores the highest.", "F", "Quality, relevance and teamwork matter."),
    ("Behavioural questions ask about past experiences.", "T", "“Tell me about a time…”"),
    ("Impromptu speaking means speaking with little or no preparation.", "T", "That is the definition."),
    ("Reading every word from your slides is good delivery.", "F", "It kills eye contact and engagement."),
    ("In STAR answers, you should say “we” rather than “I” for your own actions.", "F", "Interviewers want your contribution."),
    ("Pausing before a key point can make it more powerful.", "T", "Pauses add emphasis and replace fillers."),
    ("A panel interview has several interviewers at once.", "T", "That is a panel."),
    ("If you do not know an answer, it is best to bluff confidently.", "F", "Admit it and follow up."),
]
QD = [
    ("At 130 words per minute, how many words does a 15-minute talk contain?",
     "1,950", ["1,300", "2,600", "195"], "130 × 15 = 1,950."),
    ("Your script has 2,400 words and you must finish in 16 minutes. What pace do you need?",
     "150 words per minute", ["120 words per minute", "160 words per minute", "384 words per minute"], "2,400 ÷ 16 = 150."),
    ("For a 30-minute talk, using about 10–15% for the opening, how long should the opening be?",
     "3 to 4.5 minutes", ["10 to 15 minutes", "30 seconds", "8 to 9 minutes"], "10% of 30 = 3; 15% = 4.5."),
    ("Following the 6×6 guideline, what is the most words of bullet text on one slide?",
     "36", ["12", "6", "66"], "6 bullets × 6 words = 36."),
    ("A pitch uses 10 slides in 20 minutes. What is the average time per slide?",
     "2 minutes", ["1 minute", "0.5 minutes", "10 minutes"], "20 ÷ 10 = 2."),
    ("A GD lasts 18 minutes with 9 participants. If time were shared equally, how long would each speak?",
     "2 minutes", ["9 minutes", "1 minute", "3 minutes"], "18 ÷ 9 = 2."),
    ("Your STAR result: page load fell from 5 s to 2 s. What percentage improvement do you quote?",
     "60%", ["40%", "150%", "3%"], "(5 − 2) ÷ 5 = 0.6."),
    ("You rehearse a 12-minute talk 4 times aloud. How many minutes of rehearsal is that?",
     "48", ["16", "3", "60"], "12 × 4 = 48."),
    ("A thank-you email should go within 24 hours. The interview ended at 3 pm Monday. What is the latest time?",
     "3 pm Tuesday", ["3 pm Monday", "9 am Monday", "3 pm Wednesday"], "24 hours later."),
]
HOW = ("<b>32–36:</b> ready for Chapter 7 (Soft Skills at Work). <b>26–31:</b> reread Sections 2, 5 and 7. "
       "<b>Below 26:</b> reread the whole chapter, focusing on the trap boxes.")
