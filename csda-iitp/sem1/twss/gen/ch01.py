from gen import flow, cards, vs, matrix, pyramid, cycle, stack, scale, box, table, fml

N = 1
TITLE = "Communication Basics: Process, Barriers and Listening"
SUB = "What communication really is, why messages fail, and how to listen and read people well"
SYL = "Process and models of communication, verbal and non-verbal channels, barriers, the 7 Cs, listening and feedback"
ABLE = [
    "The parts of the communication process: sender, encoding, channel, decoding, receiver, feedback and noise.",
    "The difference between linear, interactive and transactional models.",
    "The kinds of barriers (semantic, physical, psychological, cultural, organisational) and how to remove them.",
    "The <b>7 Cs</b> of effective communication and how to spot which one is broken.",
    "Formal vs informal networks, and the direction of flow (upward, downward, horizontal, grapevine).",
    "Active listening, kinds of non-verbal cues, and the often-misquoted 7-38-55 rule.",
]


def SECTIONS():
    s = []
    s.append(("What communication is and why it matters", f"""
<p>Communication is the <b>transfer of meaning</b> from one person to another so that the other person
<b>understands</b> it the way you meant it. Sending words is not enough. If the listener understood
something else, communication has failed, even if every word was correct.</p>
<p>The word comes from the Latin <i>communis</i>, meaning “common”. The aim is to build a <b>common
understanding</b>. At work, engineers spend a large part of their day reading, writing, explaining and
listening. A brilliant design that nobody understands does not get built.</p>
{cards([("Inform", "Share facts: a status update, a bug report, a release note."),
        ("Instruct", "Tell someone how to do something: a runbook, an installation guide."),
        ("Persuade", "Get someone to agree or act: a proposal, a pitch, a design review."),
        ("Build relations", "Trust, morale and teamwork: thanks, feedback, small talk.")],
       "The four main purposes of workplace communication.", cols=4)}
{box("oneline", "Communication is successful only when the <b>receiver’s understanding matches the sender’s intention</b>.")}
{box("analogy", "Ordering at a busy dhaba. You say “one plain dosa, less oil”. If the waiter shouts “one masala dosa” to the kitchen, your words were clear but the meaning got lost. The <b>result</b> on the plate is the real test of communication.")}
"""))

    s.append(("The communication process, step by step", f"""
<p>Every message passes through the same steps. Each step is a place where meaning can be lost.</p>
{flow([("Sender", "has an idea"), ("Encoding", "turns the idea into words, pictures, gestures"),
       ("Message + channel", "email, call, meeting, chat"), ("Decoding", "receiver turns symbols back into meaning"),
       ("Receiver", "understands and reacts")],
      "The basic process. Noise can enter at every step; feedback goes back from receiver to sender.",
      sub="↺ Feedback travels back from receiver to sender  ·  Noise can disturb any step")}
{table(["Element", "What it means", "Example"], [
    ["<b>Sender</b> (source)", "the person who starts the message", "a team lead"],
    ["<b>Encoding</b>", "choosing words, symbols, format", "writing a short Slack message"],
    ["<b>Message</b>", "the content itself, verbal or non-verbal", "“Release is moved to Friday”"],
    ["<b>Channel</b> (medium)", "the path the message travels on", "Slack, email, phone, notice board"],
    ["<b>Decoding</b>", "receiver interprets the symbols", "a developer reads and understands"],
    ["<b>Receiver</b>", "the person the message is meant for", "the team"],
    ["<b>Feedback</b>", "the receiver’s response; it closes the loop", "“Got it, I will update the plan”"],
    ["<b>Noise</b>", "anything that distorts or blocks the message", "a noisy room, jargon, a bad mood"],
], ["20%", "45%", "35%"])}
{box("tip", "If an MCQ asks “which element <b>completes</b> the communication cycle” or “tells the sender the message was understood”, the answer is <b>feedback</b>.")}
{box("trap", "<b>Channel</b> and <b>medium</b> are used almost as the same thing. <b>Noise</b> is not only sound: a confusing word, a headache or a prejudice is also noise (semantic, physiological and psychological noise).")}
"""))

    s.append(("Models of communication", f"""
<p>Different models show the process with different levels of detail. Exams like to ask which model added what.</p>
{cards([("Linear (Shannon–Weaver, 1949)", "One way: sender → channel → receiver. Introduced the idea of noise. No feedback. Built for telephone signals."),
        ("Interactive (Schramm, 1954)", "Two way, in turns. Feedback is added. Each side has a field of experience; meaning is shared only where the fields overlap."),
        ("Transactional (Barnlund, 1970)", "Both people send and receive at the same time. Context, culture and relationship shape meaning. Closest to a real conversation.")],
       "Three families of models, from simple to realistic.")}
<p><b>Aristotle’s model</b> is the oldest: speaker, speech, occasion, audience, effect. It is a model of
<b>public speaking</b> and persuasion, so it is speaker-centred. <b>Berlo’s SMCR model</b> (1960) lists
Source, Message, Channel, Receiver and says both source and receiver need matching communication skills,
attitudes, knowledge, social system and culture.</p>
{scale([(0.08, "Aristotle", "speaker-centred, persuasion"), (0.33, "Shannon–Weaver", "linear, adds noise"),
        (0.6, "Schramm", "adds feedback, field of experience"), (0.9, "Barnlund", "transactional, simultaneous")],
       "From one-way to fully two-way models.", left="one-way", right="two-way and simultaneous")}
{box("trap", "Shannon and Weaver gave us <b>noise</b>, not feedback. Feedback is the big addition of the <b>interactive</b> (Schramm) model. The <b>transactional</b> model is the one where sending and receiving happen <b>simultaneously</b>.")}
"""))

    s.append(("Verbal and non-verbal communication", f"""
<p><b>Verbal</b> communication uses words, spoken or written. <b>Non-verbal</b> communication uses everything
else. Non-verbal signals often tell people how you <b>feel</b>, and when the two disagree, people tend to
believe the non-verbal one.</p>
{cards([("Kinesics", "body movement: gestures, posture, facial expression, eye contact"),
        ("Proxemics", "use of space and distance between people"),
        ("Paralanguage", "how you say it: tone, pitch, pace, volume, pauses, “umm”"),
        ("Chronemics", "use of time: punctuality, waiting, how long you speak"),
        ("Haptics", "touch: handshake, pat on the back"),
        ("Artifacts", "appearance and objects: dress, ID card, office layout")],
       "The six kinds of non-verbal communication named in most textbooks.")}
<h3>Hall’s four distances (proxemics)</h3>
{table(["Zone", "Distance (approx.)", "Used for"], [
    ["Intimate", "0 – 45 cm (0 – 1.5 ft)", "family, close friends"],
    ["Personal", "45 cm – 1.2 m (1.5 – 4 ft)", "friends, a one-to-one chat"],
    ["Social", "1.2 – 3.6 m (4 – 12 ft)", "colleagues, business meetings, interviews"],
    ["Public", "more than 3.6 m (12 ft)", "lectures, speeches"],
], ["20%", "35%", "45%"])}
<h3>The 7-38-55 rule and why it is misquoted</h3>
<p>Albert Mehrabian’s studies (1967) found that when a speaker talked about <b>feelings or attitudes</b> and the
words did not match the tone and face, listeners judged the feeling about <b>7%</b> from words, <b>38%</b> from
tone of voice and <b>55%</b> from facial expression. Mehrabian himself warned that this does <b>not</b> apply
to all communication. A technical explanation is carried mostly by its words.</p>
{fml("Mehrabian (feelings/attitudes only, words and tone in conflict):\n   words 7%  +  tone of voice 38%  +  face/body 55%  =  100%")}
{box("trap", "“93% of all communication is non-verbal” is a <b>popular myth</b>. The 7-38-55 split holds only for messages about <b>liking or feelings</b> where the cues disagree. If an option says “always” or “all communication”, it is the wrong option.")}
{box("analogy", "A colleague says “Sure, no problem” with folded arms, a sigh and no eye contact. The words say yes; the paralanguage and kinesics say no. People will believe the sigh.")}
"""))

    s.append(("Channels, formal and informal networks", f"""
<p>Messages in an organisation flow in four directions:</p>
{table(["Direction", "From → to", "Typical messages"], [
    ["<b>Downward</b>", "manager → team", "instructions, policies, goals, feedback"],
    ["<b>Upward</b>", "team → manager", "reports, suggestions, complaints, status"],
    ["<b>Horizontal</b> (lateral)", "peer → peer, same level", "coordination between teams"],
    ["<b>Diagonal</b> (cross-wise)", "different level, different department", "a developer asking the finance head"],
], ["25%", "30%", "45%"])}
<p><b>Formal</b> communication follows the official chain (reporting lines, minutes, circulars). <b>Informal</b>
communication, called the <b>grapevine</b>, spreads through personal links. The grapevine is fast and often
mostly accurate, but it carries rumours and cannot be controlled.</p>
{cards([("Wheel", "everyone talks through one central person; fast for simple tasks, centralised"),
        ("Chain", "messages pass along a line, level by level; slow, distortion grows"),
        ("Circle", "each talks to two neighbours; slow, everyone equal"),
        ("All-channel (star)", "everyone talks to everyone; best for complex problems and morale")],
       "Common communication networks in small groups.", cols=4)}
<h3>Choosing a channel: media richness</h3>
{scale([(0.05, "Notice / report", "lean, permanent"), (0.3, "Email", "lean, written record"),
        (0.55, "Phone call", "voice + tone"), (0.8, "Video call", "voice, face"), (0.97, "Face to face", "richest")],
       "Media richness: richer channels carry more cues and instant feedback.", left="lean", right="rich")}
{box("tip", "Use a <b>rich</b> channel (face to face, video) for sensitive, complex or emotional messages: bad news, conflict, performance feedback. Use a <b>lean</b> channel (email, report) for routine facts and anything that needs a <b>record</b>.")}
{box("trap", "The <b>grapevine</b> is an <b>informal</b> network. It is not always false: research found much of it is accurate. The trap option says “grapevine is always false and must be banned”.")}
"""))

    s.append(("Barriers to communication", f"""
<p>A barrier is anything that stops the meaning from reaching the receiver correctly. Learn the types; MCQs
give a situation and ask which type it is.</p>
{cards([("Semantic / language", "jargon, ambiguous words, poor translation, same word with two meanings"),
        ("Physical / environmental", "noise, distance, bad network, poor lighting, broken projector"),
        ("Psychological / emotional", "anger, stress, fear, prejudice, closed mind, poor attention"),
        ("Physiological", "illness, hearing problem, fatigue, hunger"),
        ("Cultural", "different norms on eye contact, time, gestures, directness"),
        ("Organisational", "too many levels, rigid rules, unclear roles, information overload")],
       "Six common barrier types.")}
<p>Two famous perception barriers: <b>filtering</b> (the sender changes the message to look good, for example
a team hiding a delay from the boss) and <b>selective perception</b> (the receiver hears only what fits their
own views). <b>Information overload</b> happens when the receiver gets more than they can process.</p>
{vs(["Use team-only jargon with a client", "Send a 40-line email for a two-line update",
     "Give bad news by chat", "Assume silence means agreement", "Speak while the listener is distracted"],
    ["Define terms or use plain words", "Put the main point first and keep it short",
     "Give bad news face to face or on a call", "Ask for feedback: “Does this plan work for you?”",
     "Pick a time and place without noise"],
    "Turning common barriers into good habits.", "✗ Creates a barrier", "✓ Removes it")}
{box("tip", "Situation → barrier type: “client did not understand the acronym” = <b>semantic</b>; “call kept dropping” = <b>physical</b>; “he was angry and ignored the facts” = <b>psychological</b>; “message passed through six levels and changed” = <b>organisational</b>; “nodding means no in her culture” = <b>cultural</b>.")}
"""))

    s.append(("The 7 Cs of effective communication", f"""
<p>The 7 Cs are a checklist for any message, written or spoken. They are asked in almost every soft-skills exam.</p>
{cycle([("Clear", "one idea, plain words"), ("Concise", "no extra words"), ("Concrete", "facts, numbers, specifics"),
        ("Correct", "accurate facts, grammar, tone"), ("Coherent", "logical flow, connected points"),
        ("Complete", "all the info needed to act"), ("Courteous", "polite, respectful, reader-first")],
       "The 7 Cs. Some books use “Consideration” in place of “Coherent”.", center="7 Cs")}
{table(["Broken C", "Weak sentence", "Fixed sentence"], [
    ["Concise", "“At this point in time we are of the opinion that…”", "“We think…”"],
    ["Concrete", "“The page is quite slow.”", "“The page takes 6.2 s to load on 4G.”"],
    ["Complete", "“Meeting tomorrow.”", "“Design review, Tue 12 Dec, 3 pm, Room B2.”"],
    ["Clear", "“Fix it ASAP and loop back on the thing.”", "“Please fix the login bug by 5 pm today.”"],
    ["Courteous", "“You failed to send the file.”", "“I could not find the file; could you resend it?”"],
], ["17%", "41%", "42%"])}
{box("trap", "Two lists exist. Older books (Cutlip and Center) list <b>Clarity, Completeness, Conciseness, Concreteness, Correctness, Consideration, Courtesy</b>. Newer lists swap Consideration for <b>Coherence</b>. “Creativity” and “Complexity” are <b>never</b> among the 7 Cs.")}
{box("analogy", "A good railway announcement is the 7 Cs in action: “Train 12627, Karnataka Express, will arrive on platform 4 at 10:35, 20 minutes late.” Clear, concise, concrete, complete and correct.")}
"""))

    s.append(("Listening: the half of communication we ignore", f"""
<p><b>Hearing</b> is physical: sound reaches the ear. <b>Listening</b> is mental: you pay attention, understand,
remember and respond. You can hear without listening.</p>
{flow([("Receiving", "hear and attend"), ("Understanding", "make sense of the words"),
       ("Remembering", "store what matters"), ("Evaluating", "judge facts vs opinions"),
       ("Responding", "feedback, verbal or non-verbal")],
      "The HURIER-style stages of listening (receive, understand, remember, evaluate, respond).")}
{table(["Type", "What the listener does"], [
    ["<b>Active</b> / empathetic", "full attention, nods, paraphrases, asks questions, understands feelings"],
    ["<b>Critical</b> (evaluative)", "judges logic, evidence and claims; used in design reviews"],
    ["<b>Appreciative</b>", "listens for enjoyment: music, a story"],
    ["<b>Selective</b>", "hears only the parts they want (a barrier)"],
    ["<b>Pseudo-listening</b>", "pretends to listen; nods but is thinking of something else"],
    ["<b>Passive</b>", "hears but does not engage or respond"],
], ["28%", "72%"])}
<h3>Active listening techniques</h3>
{cards([("Paraphrase", "“So you are saying the API fails only on large files?”"),
        ("Ask open questions", "“What happened just before the crash?”"),
        ("Do not interrupt", "let the speaker finish the thought"),
        ("Show attention", "eye contact, nod, lean in, put the phone away"),
        ("Reflect feelings", "“You sound worried about the deadline.”"),
        ("Summarise", "repeat the key decisions at the end")],
       "Six habits of an active listener.")}
{fml("Thinking speed vs speaking speed (common textbook figures):\n   people speak about 125–150 words per minute\n   people can process about 400–500 words per minute\n   → the spare time makes the mind wander; active listening fills it")}
{box("trap", "Listening is <b>not</b> the same as hearing, and active listening does <b>not</b> mean agreeing. Paraphrasing checks understanding; it does not mean you accept the point.")}
"""))

    s.append(("Feedback: giving and receiving", f"""
<p>Feedback closes the communication loop. At work it also means comments on someone’s performance.
Good feedback is <b>specific, timely, about behaviour (not the person), and actionable</b>.</p>
{cards([("Situation", "When and where: “In Monday’s client demo…”"),
        ("Behaviour", "What you saw: “…you skipped the security slide…”"),
        ("Impact", "The effect: “…so the client asked three security questions we were not ready for.”")],
       "The SBI model for giving feedback.")}
{vs(["“You are careless.” (personal)", "Feedback three months later", "Only criticism, no way forward",
     "Public criticism in a big meeting"],
    ["“Two tests were missing in this PR.” (behaviour)", "Feedback within a day or two",
     "“Next time, add a test for each edge case.”", "Private, one-to-one, calm tone"],
    "Weak vs useful feedback.", "✗ Weak feedback", "✓ Useful feedback")}
<p><b>Receiving feedback:</b> listen fully, do not defend at once, ask for an example, thank the person,
and decide what to act on. The <b>Johari window</b> (Luft and Ingham, 1955) explains why feedback helps:</p>
{matrix("Known to others  →  not known to others (left to right)", "Known to self (top) / not known (bottom)",
        [("Open (arena)", "known to me and to others; grows as we share and get feedback"),
         ("Hidden (façade)", "I know, others do not; shrinks when I share (self-disclosure)"),
         ("Blind spot", "others see it, I do not; shrinks when I ask for feedback"),
         ("Unknown", "nobody knows yet; found through new experiences")],
        "The Johari window. Feedback shrinks the blind spot; self-disclosure shrinks the hidden area.")}
{box("tip", "Johari MCQs: <b>feedback from others</b> reduces the <b>blind</b> area; <b>self-disclosure</b> reduces the <b>hidden</b> area. Both make the <b>open</b> area bigger.")}
"""))

    s.append(("Cross-cultural communication", f"""
<p>Teams in Indian IT often work with clients in the US, Europe and Japan. Culture changes how direct people
are, how they treat time and how they show disagreement.</p>
{table(["Idea", "One side", "Other side"], [
    ["Edward Hall: <b>context</b>", "<b>Low-context</b> (USA, Germany): meaning is in the words; be explicit",
     "<b>High-context</b> (Japan, India, Arab countries): meaning is in relationship, tone, situation"],
    ["Hall: <b>time</b>", "<b>Monochronic</b>: one thing at a time, strict schedules (Germany)",
     "<b>Polychronic</b>: many things at once, flexible time (India, Latin America)"],
    ["Hofstede: <b>power distance</b>", "Low: juniors challenge bosses openly (Denmark)",
     "High: respect for hierarchy, less open disagreement (India, Malaysia)"],
    ["Hofstede: <b>individualism</b>", "Individualist: “I”, personal goals (USA)", "Collectivist: “we”, group harmony (China, India)"],
], ["24%", "38%", "38%"])}
{box("analogy", "A German client writes “The build failed. Fix it by noon.” An Indian engineer may read this as rude. It is just low-context, direct style. A Japanese client might say “This may be a little difficult” when they mean “no”: high-context style.")}
{box("tip", "In a global team: avoid idioms and slang, write dates as 12 Dec 2026 (not 12/12), state time zones, confirm decisions in writing, and never read silence as agreement.")}
"""))
    return s


REMEMBER = [
    "Communication = shared <b>meaning</b>, judged by the receiver’s understanding.",
    "Process: sender → encode → message/channel → decode → receiver, plus <b>feedback</b> and <b>noise</b>.",
    "Shannon–Weaver = linear + noise; Schramm = adds feedback; Barnlund = transactional, simultaneous.",
    "Non-verbal: kinesics, proxemics, paralanguage, chronemics, haptics, artifacts.",
    "7-38-55 applies only to <b>feelings</b> when words and cues conflict.",
    "Flows: downward, upward, horizontal, diagonal; grapevine = informal.",
    "Barriers: semantic, physical, psychological, physiological, cultural, organisational.",
    "7 Cs: clear, concise, concrete, correct, coherent/consideration, complete, courteous.",
    "Hearing ≠ listening. Active listening = attend, paraphrase, question, summarise.",
    "Johari: feedback shrinks the blind area; disclosure shrinks the hidden area.",
]
FORMULAS = """Mehrabian: words 7% + tone 38% + face 55%
  (feelings only, when cues conflict)
Hall distances: intimate 0-45 cm,
  personal 45 cm-1.2 m, social 1.2-3.6 m,
  public > 3.6 m
Speak ~125-150 wpm; think ~400-500 wpm
SBI feedback = Situation + Behaviour + Impact
All-channel links among n people = n(n-1)/2"""
SYMPTOMS = [
    ("the client did not understand an acronym", "semantic barrier"),
    ("the message changed as it passed through many levels", "organisational barrier / distortion in a chain"),
    ("“which element tells the sender the message was understood”", "feedback"),
    ("words and tone conflict about feelings", "Mehrabian 7-38-55 (non-verbal wins)"),
    ("sending and receiving at the same time", "transactional model (Barnlund)"),
    ("first model to include noise", "Shannon–Weaver (linear)"),
    ("rumour spreading outside official lines", "grapevine (informal network)"),
    ("delivering bad news or a performance issue", "rich channel: face to face or video"),
    ("listener nods but is thinking of lunch", "pseudo-listening"),
    ("others see a habit you do not", "Johari blind spot; ask for feedback"),
]

QA = [
    ("Which element of the communication process tells the sender whether the message was understood?",
     "Feedback", ["Encoding", "Channel", "Noise"], "Feedback is the receiver’s response; it closes the loop."),
    ("Converting an idea into words, symbols or pictures is called:",
     "Encoding", ["Decoding", "Feedback", "Filtering"], "The sender encodes; the receiver decodes."),
    ("Which model first added <b>feedback</b> to the communication process?",
     "Schramm’s interactive model", ["Shannon–Weaver linear model", "Aristotle’s model", "Lasswell’s model"],
     "Shannon–Weaver introduced noise but was one-way. Schramm made it two-way with feedback."),
    ("The study of how people use space and distance while communicating is called:",
     "Proxemics", ["Kinesics", "Chronemics", "Haptics"], "Proxemics = space. Kinesics = body movement. Chronemics = time. Haptics = touch."),
    ("Tone, pitch, pace and pauses in speech are part of:",
     "Paralanguage", ["Kinesics", "Artifacts", "Proxemics"], "Paralanguage is how something is said, not the words."),
    ("Communication from a team member to the manager, such as a weekly status report, is:",
     "Upward communication", ["Downward communication", "Horizontal communication", "Grapevine"],
     "From a lower level to a higher level is upward."),
    ("The informal network through which rumours spread in an organisation is called the:",
     "Grapevine", ["Chain of command", "Wheel network", "Formal channel"], "Grapevine = informal, fast, uncontrolled."),
    ("Which of these is <b>not</b> one of the 7 Cs of communication?",
     "Creativity", ["Conciseness", "Courtesy", "Concreteness"], "The 7 Cs never include creativity."),
    ("Paraphrasing the speaker’s point (“So you mean…”) is a technique of:",
     "Active listening", ["Selective listening", "Pseudo-listening", "Passive listening"],
     "Paraphrasing checks understanding; it is a core active-listening habit."),
    ("In the Johari window, the area that is known to others but not known to oneself is the:",
     "Blind area", ["Open area", "Hidden area", "Unknown area"], "Others can see it; you cannot. Feedback reduces it."),
]
QB = [
    ("A developer writes to a new client: “We’ll push the hotfix via CI once the PR clears QA.” The client replies, confused. Which barrier is this?",
     "Semantic barrier: jargon the client does not know", ["Physical barrier: the email arrived late",
     "Physiological barrier: the client was tired", "Organisational barrier: too many levels"],
     "Unknown technical words are a language (semantic) barrier."),
    ("Your manager needs to tell a team member that his performance is below expectations. Which channel is best?",
     "A private one-to-one meeting, in person or on video", ["A group email to the whole team",
     "A short chat message", "A notice on the team board"],
     "Sensitive, emotional messages need a rich, private channel."),
    ("A CEO’s message passes through five managers before it reaches the engineers, and by then the meaning has changed. What is the main cause?",
     "Too many levels in a chain network, which distorts the message", ["Noise in the projector",
     "The engineers’ cultural background", "Too much feedback"],
     "Each level filters and changes the message: an organisational barrier typical of a long chain."),
    ("A colleague says “Sure, I am fine with it” but sighs, avoids eye contact and folds her arms. What should you conclude?",
     "Her non-verbal cues suggest she may not really agree; ask gently", ["She fully agrees, because words count most",
     "She is ill and needs rest", "She is using high-context speech, so ignore it"],
     "When words and cues conflict about feelings, non-verbal cues usually carry the true feeling. Check with an open question."),
    ("In a remote call, a German client says “This is wrong. Change it today.” An Indian teammate feels insulted. What best explains this?",
     "Low-context, direct style vs a high-context listener", ["The client is being deliberately rude",
     "A physical barrier in the video call", "Upward communication failure"],
     "Low-context cultures put meaning directly in words; it is a style difference, not rudeness."),
    ("During a design review you keep thinking of your reply while the speaker talks, and you miss his main point. What went wrong?",
     "You were not listening actively; you were preparing a reply instead of attending", ["The speaker used too much feedback",
     "There was a semantic barrier", "This is appreciative listening"],
     "Thinking of your reply while others talk is the classic failure of active listening."),
    ("A manager says to an intern: “You are careless.” Which change best follows the SBI model?",
     "“In yesterday’s report, three numbers were wrong, so the client lost confidence.”",
     ["“You need to be more careful in life.”", "“Everyone thinks you are careless.”", "“Just do better next time.”"],
     "SBI names the situation, the exact behaviour and its impact, not the person’s character."),
    ("A team lead needs every engineer to share ideas freely for a complex architecture problem. Which network fits best?",
     "All-channel network", ["Chain network", "Wheel network centred on the lead", "Formal downward memos only"],
     "All-channel lets everyone talk to everyone, which suits complex problems."),
    ("A project update email has no date, no owner and no next step. Which C is mainly broken?",
     "Completeness", ["Courtesy", "Conciseness", "Correctness"],
     "The reader cannot act because information is missing: incomplete."),
]
QC = [
    ("Hearing and listening mean the same thing.", "F", "Hearing is physical; listening is the mental act of attending and understanding."),
    ("The Shannon–Weaver model introduced the concept of noise.", "T", "It was designed for telephone signals and named noise as a source of distortion."),
    ("According to Mehrabian, 93% of all communication is always non-verbal.", "F", "The 7-38-55 split applies only to feelings or attitudes when cues conflict."),
    ("Feedback in the Johari window reduces the blind area.", "T", "Others tell you what they see and you do not."),
    ("The grapevine is a formal channel of communication.", "F", "It is the informal network."),
    ("In the transactional model, people send and receive messages at the same time.", "T", "That simultaneity is what makes it transactional."),
    ("Active listening means you must agree with the speaker.", "F", "It means you understand; agreement is a separate decision."),
    ("Horizontal communication happens between people at the same level.", "T", "Peer to peer, for coordination."),
]
QD = [
    ("In Mehrabian’s study about feelings, what share of the message was carried by <b>tone of voice</b>?",
     "38%", ["7%", "55%", "93%"], "Words 7%, tone 38%, face and body 55%."),
    ("In Mehrabian’s figures, what <b>total</b> share came from non-verbal cues (tone + face)?",
     "93%", ["55%", "38%", "45%"], "38% + 55% = 93%, but only for feelings and attitudes when cues conflict."),
    ("By Hall’s proxemics, a business meeting with a client normally happens in which distance range?",
     "1.2 m to 3.6 m (social zone)", ["0 to 45 cm (intimate)", "45 cm to 1.2 m (personal)", "More than 7.6 m (far public)"],
     "Social distance is about 1.2 to 3.6 m (4 to 12 ft)."),
    ("In an all-channel network of 6 people, how many two-way links are possible?",
     "15", ["6", "30", "12"], "n(n − 1)/2 = 6 × 5 / 2 = 15."),
    ("A team grows from 4 to 8 members, all talking to each other. By how much do the possible links grow?",
     "From 6 to 28", ["From 4 to 8", "From 6 to 12", "From 12 to 56"],
     "4 × 3 / 2 = 6; 8 × 7 / 2 = 28. Links grow much faster than people."),
    ("How many Cs are there in the “7 Cs” checklist, and how many of them start with “Con”?",
     "7 in total; 3 start with “Con” (concise, concrete, coherent)", ["7 in total; 5 start with “Con”",
     "5 in total; 2 start with “Con”", "7 in total; none start with “Con”"],
     "Clear, Concise, Concrete, Correct, Coherent, Complete, Courteous: concise, concrete and coherent begin with “Con”."),
    ("A speaker talks at 125 words per minute and a listener can process 500 words per minute. What share of the listener’s capacity is used by the speech?",
     "25%", ["50%", "75%", "4%"], "125 / 500 = 0.25. The spare 75% is why minds wander."),
    ("How many quadrants does the Johari window have?",
     "4", ["2", "3", "6"], "Open, hidden, blind, unknown."),
    ("How many kinds of non-verbal communication were listed in these notes (kinesics, proxemics, paralanguage, chronemics, haptics, artifacts)?",
     "6", ["4", "5", "7"], "Six: body movement, space, voice, time, touch and appearance/objects."),
]
HOW = ("<b>32–36:</b> ready for Chapter 2 (Technical Writing Style). <b>26–31:</b> reread the trap boxes and "
       "Sections 3 and 6. <b>Below 26:</b> reread Sections 2, 6 and 7; the process, barriers and 7 Cs carry most marks.")
