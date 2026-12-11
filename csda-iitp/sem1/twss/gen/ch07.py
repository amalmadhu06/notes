from gen import flow, cards, vs, matrix, pyramid, cycle, stack, scale, box, table, fml

N = 7
TITLE = "Soft Skills at Work: EI, Teams, Leadership, Conflict and Time"
SUB = "The people skills that decide how far your technical skills take you"
SYL = "Soft vs hard skills, self-awareness, emotional intelligence, teamwork and team stages, leadership styles, conflict management, negotiation, time and stress management, motivation, professional ethics"
ABLE = [
    "The difference between soft and hard skills, and the SWOT tool for self-assessment.",
    "Goleman’s five components of emotional intelligence.",
    "Tuckman’s team stages and Belbin’s team roles.",
    "Leadership styles (Lewin, Goleman, situational) and when each fits.",
    "The five Thomas–Kilmann conflict modes and negotiation terms (BATNA, ZOPA).",
    "Time-management tools (Eisenhower, Pareto, Pomodoro, SMART) and motivation theories (Maslow, Herzberg).",
]


def SECTIONS():
    s = []
    s.append(("Soft skills vs hard skills", f"""
{vs(["Technical, job-specific: Python, SQL, Kubernetes", "Easy to measure with tests and certificates",
     "Learned in courses", "Can become outdated"],
    ["Interpersonal and personal: communication, teamwork, adaptability", "Harder to measure; seen in behaviour",
     "Built through practice and feedback", "Transfer to every job"],
    "Hard skills vs soft skills.", "Hard skills", "Soft skills")}
{cards([("Communication", "speaking, writing, listening"), ("Teamwork", "collaboration, reliability"),
        ("Adaptability", "handling change"), ("Problem solving", "critical thinking, creativity"),
        ("Work ethic", "ownership, punctuality, integrity"), ("Emotional intelligence", "self-control, empathy")],
       "Soft skills employers rank highly.")}
<h3>Self-assessment: SWOT</h3>
{matrix("Helpful → Harmful (left to right)", "Internal (top) / External (bottom)",
        [("Strengths", "internal and helpful: strong in backend design, calm in incidents"),
         ("Weaknesses", "internal and harmful: avoids public speaking, weak at estimates"),
         ("Opportunities", "external and helpful: new payments team hiring, company pays for courses"),
         ("Threats", "external and harmful: tools changing fast, strong competition for roles")],
        "Personal SWOT analysis.")}
{box("trap", "In SWOT, <b>strengths and weaknesses are internal</b> (about you), <b>opportunities and threats are external</b> (the environment). “A new job opening” is an opportunity, not a strength.")}
"""))

    s.append(("Emotional intelligence", f"""
<p><b>Emotional intelligence (EI or EQ)</b> is the ability to recognise and manage your own emotions and to
recognise and influence the emotions of others. Daniel Goleman made it popular in 1995; the term came from
Salovey and Mayer (1990).</p>
{cycle([("Self-awareness", "know your emotions and their effect"), ("Self-regulation", "control impulses, think before acting"),
        ("Motivation", "inner drive beyond money or status"), ("Empathy", "understand others’ feelings"),
        ("Social skills", "build relationships, influence, manage conflict")],
       "Goleman’s five components of emotional intelligence.", center="Emotional intelligence")}
{table(["Component", "At work it looks like…"], [
    ["Self-awareness", "“I get short-tempered when I am tired; I will review this PR tomorrow.”"],
    ["Self-regulation", "staying calm when a client shouts during an outage"],
    ["Motivation", "learning a new tool because it interests you, not because you were told"],
    ["Empathy", "noticing a quiet teammate is struggling and checking in"],
    ["Social skills", "getting two teams to agree on an API contract"],
], ["25%", "75%"])}
{box("tip", "The first <b>three</b> components (self-awareness, self-regulation, motivation) are <b>personal</b> competence; <b>empathy</b> and <b>social skills</b> are <b>social</b> competence.")}
"""))

    s.append(("Teams: stages and roles", f"""
{flow([("Forming", "polite, unsure; roles unclear"), ("Storming", "conflict over ideas and roles"),
       ("Norming", "agreement on rules and ways of working"), ("Performing", "high trust, high output"),
       ("Adjourning", "task ends; team breaks up")],
      "Tuckman’s stages of team development (1965; adjourning added in 1977).")}
{box("trap", "The order is <b>Forming → Storming → Norming → Performing</b> (then Adjourning). Conflict (<b>storming</b>) comes <b>before</b> agreement (<b>norming</b>), and it is a normal stage, not a sign of failure.")}
<h3>Belbin’s nine team roles</h3>
{table(["Group", "Roles"], [
    ["<b>Action-oriented</b>", "Shaper (drives), Implementer (turns plans into action), Completer–Finisher (polishes, checks details)"],
    ["<b>People-oriented</b>", "Coordinator (chairs, delegates), Teamworker (supports, keeps harmony), Resource Investigator (explores outside contacts)"],
    ["<b>Thought-oriented</b>", "Plant (creative ideas), Monitor–Evaluator (judges options), Specialist (deep expertise)"],
], ["25%", "75%"])}
{cards([("Clear goal", "everyone knows what success looks like"), ("Psychological safety", "people can admit mistakes without fear (Google’s Project Aristotle found this the top factor)"),
        ("Defined roles", "who owns what (RACI)"), ("Open communication", "regular, honest updates")],
       "What makes teams effective.", cols=4)}
{box("tip", "<b>RACI</b>: Responsible (does the work), Accountable (owns the result; only <b>one</b> person), Consulted (gives input), Informed (kept updated).")}
"""))

    s.append(("Leadership styles", f"""
{scale([(0.08, "Autocratic", "leader decides alone"), (0.5, "Democratic", "leader decides with the team"),
        (0.92, "Laissez-faire", "team decides; leader hands off")],
       "Lewin’s three leadership styles (1939).", left="leader control", right="team freedom")}
{table(["Goleman’s style", "In one phrase", "Works when…"], [
    ["Coercive (commanding)", "“Do what I tell you.”", "a crisis, an outage"],
    ["Authoritative (visionary)", "“Come with me.”", "a new direction is needed"],
    ["Affiliative", "“People come first.”", "healing rifts, low morale"],
    ["Democratic", "“What do you think?”", "building buy-in, using team ideas"],
    ["Pacesetting", "“Do as I do, now.”", "a skilled, motivated team needs quick results"],
    ["Coaching", "“Try this.”", "developing people for the long term"],
], ["30%", "30%", "40%"])}
<p><b>Situational leadership</b> (Hersey and Blanchard): adjust style to the follower’s readiness:
<b>telling</b> (directing) → <b>selling</b> (coaching) → <b>participating</b> (supporting) →
<b>delegating</b>, as competence and commitment grow. <b>Transformational</b> leaders inspire with a vision;
<b>transactional</b> leaders use rewards and penalties for performance. <b>Servant</b> leadership puts the
team’s growth first.</p>
{box("trap", "No single style is “always best”. Options with “always” are usually wrong. In an outage, a directive style is right; for a senior, skilled team, delegating is right.")}
"""))

    s.append(("Conflict management", f"""
{matrix("Cooperativeness: low (left) → high (right)", "Assertiveness: high (top) / low (bottom)",
        [("Competing", "win–lose; assert your view. Use in emergencies or for vital, unpopular decisions."),
         ("Collaborating", "win–win; find a solution meeting both sides’ needs. Best for important issues with time."),
         ("Avoiding", "lose–lose; postpone or sidestep. Use for trivial issues or to cool down."),
         ("Accommodating", "lose–win; give in. Use when the issue matters more to the other side.")],
        "Thomas–Kilmann conflict modes. Compromising (split the difference) sits in the middle.")}
{cards([("Task conflict", "about the work: design choices, priorities; can improve decisions"),
        ("Relationship conflict", "personal friction; usually harms teams"),
        ("Process conflict", "about how work is done: who does what, deadlines")],
       "Three kinds of workplace conflict.")}
{box("tip", "Thomas–Kilmann has <b>five</b> modes: competing, collaborating, compromising, avoiding, accommodating. <b>Collaborating</b> is high assertive + high cooperative; <b>avoiding</b> is low on both; <b>compromising</b> is moderate on both.")}
{box("analogy", "Two teams both want the only staging server this week. Competing: one team grabs it. Accommodating: one team gives it up. Compromising: each gets it for half the week. Collaborating: you spin up a second environment so both get what they need.")}
"""))

    s.append(("Negotiation", f"""
{table(["Term", "Meaning"], [
    ["<b>BATNA</b>", "Best Alternative To a Negotiated Agreement: what you will do if this deal fails. A strong BATNA = more power."],
    ["<b>Reservation point</b>", "your walk-away point: the worst deal you will accept"],
    ["<b>ZOPA</b>", "Zone Of Possible Agreement: the overlap between both sides’ reservation points"],
    ["<b>Anchoring</b>", "the first number put on the table pulls the final deal towards it"],
], ["25%", "75%"])}
{cards([("Separate people from the problem", "attack the problem, not the person"),
        ("Focus on interests, not positions", "ask why they want it"),
        ("Invent options for mutual gain", "brainstorm before deciding"),
        ("Use objective criteria", "market data, standards, precedent")],
       "Principled negotiation (Fisher and Ury, <i>Getting to Yes</i>, 1981).", cols=2)}
{fml('''ZOPA example (salary):
  Candidate's minimum (reservation) = ₹28 LPA
  Company's maximum (reservation)   = ₹32 LPA
  ZOPA = ₹28 to ₹32 LPA  (width ₹4 LPA)
  If the company's maximum were ₹26 LPA, there is NO ZOPA: no deal is possible.''')}
{box("trap", "<b>Distributive</b> negotiation = fixed pie, win–lose (haggling over price). <b>Integrative</b> negotiation = grow the pie, win–win (trade things each side values differently).")}
"""))

    s.append(("Time management", f"""
{matrix("Urgent (left) → Not urgent (right)", "Important (top) / Not important (bottom)",
        [("Q1: Do now", "crises, a production outage, a deadline today"),
         ("Q2: Schedule", "planning, learning, exercise, relationships; the most valuable quadrant"),
         ("Q3: Delegate", "interruptions, some meetings and calls"),
         ("Q4: Eliminate", "time-wasters: endless scrolling, trivial busywork")],
        "The Eisenhower (urgent–important) matrix, popularised by Stephen Covey.")}
{cards([("Pareto (80/20)", "about 80% of results come from about 20% of efforts; find the vital few"),
        ("Pomodoro", "25 minutes focused work + 5 minutes break; after 4, a longer 15–30 minute break"),
        ("Parkinson’s law", "work expands to fill the time available; set tighter deadlines"),
        ("Time blocking", "reserve calendar blocks for deep work")],
       "Four popular time tools.", cols=4)}
{cards([("Specific", "clear and well defined"), ("Measurable", "you can track progress"),
        ("Achievable", "realistic with your resources"), ("Relevant", "matters to the bigger goal"),
        ("Time-bound", "has a deadline")],
       "SMART goals (George Doran, 1981).", cols=5)}
{box("trap", "<b>Urgent ≠ important.</b> Many urgent things (pings, most calls) are not important (Q3). Effective people protect <b>Q2</b>: important but not urgent.")}
"""))

    s.append(("Motivation and stress", f"""
{pyramid([("Self-actualisation", "growth, reaching your potential"), ("Esteem", "respect, recognition, status"),
          ("Love / belonging", "friends, team, family"), ("Safety", "job security, health, savings"),
          ("Physiological", "food, water, sleep, shelter")],
         "Maslow’s hierarchy of needs (1943): lower needs first, top to bottom shown here.")}
{vs(["Salary, company policy, supervision, working conditions, job security", "Absence causes dissatisfaction",
     "Presence only prevents dissatisfaction"],
    ["Achievement, recognition, the work itself, responsibility, growth", "Presence causes satisfaction",
     "These actually motivate"],
    "Herzberg’s two-factor theory (1959).", "Hygiene factors", "Motivators")}
{box("tip", "Herzberg: a pay rise removes <b>dissatisfaction</b> but does not by itself create long-term <b>motivation</b>. McGregor’s <b>Theory X</b> assumes people dislike work and need control; <b>Theory Y</b> assumes people seek responsibility.")}
<h3>Stress</h3>
<p><b>Eustress</b> is positive stress that helps performance (a challenging launch). <b>Distress</b> is
harmful stress. The <b>Yerkes–Dodson law</b> says performance rises with arousal up to a point, then falls: an
inverted U.</p>
{cards([("Plan and prioritise", "use the Eisenhower matrix; break big tasks down"),
        ("Physical habits", "sleep, exercise, regular breaks"),
        ("Talk", "to your manager about load; ask for help early"),
        ("Boundaries", "fixed off-hours; notifications off")],
       "Healthy ways to manage work stress.", cols=4)}
"""))

    s.append(("Professional ethics and etiquette", f"""
{cards([("Integrity", "honest reports, no hidden mistakes, credit others’ work"),
        ("Confidentiality", "protect customer data and company secrets (NDAs, DPDP Act 2023)"),
        ("Accountability", "own your errors; blameless postmortems focus on systems"),
        ("Conflict of interest", "disclose it, e.g. a relative bidding for your vendor contract"),
        ("Respect", "inclusive language; no harassment (POSH Act 2013)"),
        ("Digital etiquette", "mute on calls, respond within agreed times, no late-night pings without need")],
       "Ethics and etiquette at work.")}
{box("tip", "If asked to do something unethical (for example, hide a data leak from a client), the professional answer is to <b>refuse and escalate</b> through the proper channel (manager, compliance, whistle-blower policy).")}
{box("analogy", "Ethics at work is like following signals in traffic even at 2 am when no policeman is watching. Integrity is what you do when nobody checks.")}
"""))
    return s


REMEMBER = [
    "Hard = technical, measurable; soft = interpersonal, transferable.",
    "SWOT: S/W internal; O/T external.",
    "Goleman EI: self-awareness, self-regulation, motivation, empathy, social skills.",
    "Tuckman: forming → storming → norming → performing → adjourning.",
    "Belbin: 9 roles in action, people and thought groups. RACI: one Accountable.",
    "Lewin: autocratic, democratic, laissez-faire. No style is always best.",
    "Thomas–Kilmann: competing, collaborating, compromising, avoiding, accommodating.",
    "BATNA = your fallback; ZOPA = overlap of reservation points.",
    "Eisenhower: protect Q2 (important, not urgent). Pomodoro 25 + 5.",
    "Maslow 5 levels; Herzberg hygiene vs motivators; Yerkes–Dodson inverted U.",
]
FORMULAS = """ZOPA = [seller min, buyer max] if min ≤ max
ZOPA width = buyer max − seller min
Pomodoro cycle = 4 × (25 + 5) − 5 + long break
Pareto: ~80% results from ~20% causes
Team links = n(n − 1) / 2
SMART = Specific, Measurable, Achievable,
        Relevant, Time-bound"""
SYMPTOMS = [
    ("team argues about roles after the kick-off", "storming stage"),
    ("team agrees on working rules", "norming stage"),
    ("leader decides alone in an outage", "autocratic / coercive (right in a crisis)"),
    ("both sides fully satisfied", "collaborating (win–win)"),
    ("split the difference", "compromising"),
    ("your fallback if the deal fails", "BATNA"),
    ("important but not urgent work", "Eisenhower Q2: schedule it"),
    ("pay rise stops complaints but does not inspire", "Herzberg hygiene factor"),
    ("understanding a teammate’s feelings", "empathy (EI)"),
    ("new team opening in your company", "opportunity (external) in SWOT"),
]

QA = [
    ("Which is a soft skill?",
     "Active listening", ["Writing SQL queries", "Configuring Kubernetes", "Training a neural network"],
     "Listening is interpersonal."),
    ("In a personal SWOT analysis, which two are internal?",
     "Strengths and weaknesses", ["Opportunities and threats", "Strengths and opportunities", "Weaknesses and threats"],
     "S and W are about you; O and T are external."),
    ("Which is <b>not</b> one of Goleman’s five components of emotional intelligence?",
     "Technical expertise", ["Self-awareness", "Empathy", "Self-regulation"], "The five are self-awareness, self-regulation, motivation, empathy and social skills."),
    ("The correct order of Tuckman’s stages is:",
     "Forming, storming, norming, performing", ["Forming, norming, storming, performing",
     "Storming, forming, norming, performing", "Norming, forming, performing, storming"], "Conflict before agreement."),
    ("The leadership style in which the leader gives the team almost full freedom is:",
     "Laissez-faire", ["Autocratic", "Democratic", "Coercive"], "French for “let do”."),
    ("In the Thomas–Kilmann model, the mode that is high on both assertiveness and cooperativeness is:",
     "Collaborating", ["Compromising", "Avoiding", "Accommodating"], "Win–win."),
    ("BATNA stands for:",
     "Best Alternative To a Negotiated Agreement", ["Basic Agreement To Negotiate Again",
     "Best Agreement Through Negotiated Arbitration", "Balanced Approach To New Agreements"], "Your fallback option."),
    ("In the Eisenhower matrix, “important but not urgent” tasks should be:",
     "Scheduled", ["Done immediately", "Delegated", "Eliminated"], "Quadrant 2: plan time for them."),
    ("The base of Maslow’s hierarchy is:",
     "Physiological needs", ["Self-actualisation", "Esteem", "Belonging"], "Food, water, sleep, shelter."),
    ("In the RACI matrix, how many people should be <b>Accountable</b> for a task?",
     "Exactly one", ["As many as needed", "None", "At least three"], "One owner of the result."),
]
QB = [
    ("Two weeks after kick-off, team members argue about who owns the API design and whose approach is right. Which stage is this?",
     "Storming", ["Forming", "Norming", "Adjourning"], "Conflict over roles and ideas = storming."),
    ("Production is down and customers cannot pay. Which leadership style fits best for the next hour?",
     "Directive (autocratic / coercive): clear quick decisions", ["Laissez-faire: let everyone decide",
     "Democratic vote on every step", "Affiliative: focus on feelings first"], "Crises need fast, clear direction."),
    ("Two teams need the one staging server. You set up a second environment so both teams get full access. Which mode is this?",
     "Collaborating", ["Compromising", "Competing", "Avoiding"], "Both sides fully satisfied = win–win."),
    ("A teammate is quiet and slow this week. You notice and ask privately if everything is okay. Which EI component is this?",
     "Empathy", ["Self-regulation", "Self-awareness", "Motivation"], "Understanding others’ feelings."),
    ("A client shouts at you during an outage call. You stay calm and focus on the fix. Which EI component is shown?",
     "Self-regulation", ["Empathy", "Motivation", "Social skills"], "Controlling your own reactions."),
    ("You get a ₹5 LPA raise. You stop complaining, but you do not feel more motivated. Which theory explains this?",
     "Herzberg’s two-factor theory: pay is a hygiene factor", ["Maslow: you reached self-actualisation",
     "Tuckman’s storming stage", "Pareto principle"], "Hygiene factors prevent dissatisfaction but do not motivate."),
    ("Your day is full of Slack pings that feel urgent but do not move your goals. According to Eisenhower, these are mostly:",
     "Urgent but not important (delegate or limit)", ["Important and urgent (do now)",
     "Important but not urgent (schedule)", "Neither (they are always Q4)"], "Q3: interruptions."),
    ("You have a written offer of ₹30 LPA from another company while negotiating with a new one. What is that offer?",
     "Your BATNA", ["The ZOPA", "An anchor set by the employer", "A hygiene factor"], "Your best alternative if this negotiation fails."),
    ("A senior engineer with high skill and high commitment joins your team. In situational leadership, which style suits?",
     "Delegating", ["Telling", "Selling", "Coercive"], "High readiness → delegate."),
]
QC = [
    ("Conflict in the storming stage means the team has failed.", "F", "Storming is a normal stage before norming."),
    ("In SWOT, threats are external factors.", "T", "Opportunities and threats come from the environment."),
    ("Herzberg classified salary as a motivator.", "F", "Salary is a hygiene factor."),
    ("Compromising means each side gives up something to reach a middle point.", "T", "Split the difference."),
    ("Laissez-faire leadership is always the most effective style.", "F", "No style is always best; it depends on the team and situation."),
    ("A Pomodoro is 25 minutes of focused work.", "T", "Followed by a 5-minute break."),
    ("The Yerkes–Dodson law says performance always rises as stress rises.", "F", "It rises to a point and then falls (inverted U)."),
    ("Empathy is part of social competence in Goleman’s model.", "T", "Empathy and social skills are social competence."),
]
QD = [
    ("A candidate will not accept less than ₹24 LPA; the company will not pay more than ₹27 LPA. What is the width of the ZOPA?",
     "₹3 LPA", ["₹51 LPA", "₹24 LPA", "No ZOPA"], "27 − 24 = 3."),
    ("Seller’s minimum is ₹50,000 and buyer’s maximum is ₹45,000. What is the ZOPA?",
     "There is no ZOPA", ["₹45,000 to ₹50,000", "₹5,000", "₹95,000"], "Buyer’s max is below seller’s min: no overlap."),
    ("How much focused work time is in 4 Pomodoros?",
     "100 minutes", ["120 minutes", "25 minutes", "80 minutes"], "4 × 25 = 100."),
    ("4 Pomodoros with 5-minute breaks between them (no break after the last). Total elapsed time?",
     "115 minutes", ["100 minutes", "120 minutes", "125 minutes"], "4 × 25 + 3 × 5 = 100 + 15 = 115."),
    ("By the Pareto principle, if 50 bugs cause most crashes, about how many of the 50 cause around 80% of crashes?",
     "About 10", ["About 40", "About 25", "About 2"], "20% of 50 = 10."),
    ("A team of 7 people all talk to each other. How many one-to-one links are there?",
     "21", ["7", "42", "14"], "7 × 6 / 2 = 21."),
    ("How many team roles did Belbin define?",
     "9", ["5", "4", "12"], "Nine roles in three groups."),
    ("How many stages does Tuckman’s model have, including adjourning?",
     "5", ["4", "3", "6"], "Forming, storming, norming, performing, adjourning."),
    ("How many conflict modes are in the Thomas–Kilmann model?",
     "5", ["4", "3", "6"], "Competing, collaborating, compromising, avoiding, accommodating."),
]
HOW = ("<b>32–36:</b> you have finished the course notes; revise all seven revision sheets. <b>26–31:</b> reread Sections 3, 5 and 7. "
       "<b>Below 26:</b> reread the whole chapter; theories and names are easy marks once memorised.")
