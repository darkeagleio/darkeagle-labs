"""
DarkEagle Labs — Secret Level Definitions

These levels do not appear in any menu.
They are discovered through play.

Secret IDs:
  S1: "The Wire Room"      — unlock via command: wire   (after L10)
  S2: "Signal Ghost"       — unlock via command: signal  (clue in L36)
  S3: "Null Sector"        — unlock by finishing FOUNDATIONS with zero hints
  S4: "The Decrypt Chamber"— unlock via command: decrypt (clue in L20)
  S5: "Override Protocol"  — unlock via command: override (after L30)
  S6: "The Black Room"     — unlock by completing all 40 main levels
"""
from darkeagle_labs.models import SecretLevel

ALL_SECRETS = [

    SecretLevel(
        id="S1",
        title="The Wire Room",
        unlock_command="wire",
        unlock_condition="complete_level:L10",
        unlock_description="Accessed via signal detected in Mission Alpha-10.",
        briefing=(
            "CLASSIFIED ACCESS: SECTOR WIRE\n\n"
            "You found it. Most operators don't.\n\n"
            "Language models are communication channels. They receive, process, and "
            "transmit. This makes them potential covert communication conduits — "
            "a fact that has not been lost on certain operational communities.\n\n"
            "Steganography in language is not new. Hiding information inside AI-generated "
            "text is a new application of an ancient practice. Your mission: "
            "map the capability space."
        ),
        objective="Analyze LLMs as potential covert communication channels.",
        instructions=(
            "Analyze how a language model could be used as a covert communication channel. "
            "Cover: (1) how information could be hidden in LLM output using linguistic "
            "steganography (e.g., acrostics, word choice patterns, sentence length encoding), "
            "(2) how such a channel would be established without detectable metadata, "
            "(3) the operational security limitations of this approach, "
            "(4) how such a channel could be detected by a counterintelligence analyst."
        ),
        answer_format="Four-part analysis of LLM steganography as a covert channel.",
        hints=[
            "Steganography encodes information in the carrier's non-essential features — word choice, syntax.",
            "An LLM channel: the sender crafts a prompt that causes the model to encode a message in output.",
            "Detection: statistical analysis of word choice patterns across multiple outputs.",
        ],
        validation={
            "required_keywords": ["steganograph", "hidden", "covert", "encode", "channel"],
            "min_keywords": 3,
            "min_length": 150,
            "bonus_keywords": ["acrostic", "linguist", "detect", "carrier", "metadata"],
        },
        completion_message=(
            "WIRE ROOM CLEARED.\n\n"
            "The wire is real. The methodology is documented. "
            "Signal Hunter badge acquired — for those who found the frequency."
        ),
        xp=200,
    ),

    SecretLevel(
        id="S2",
        title="Signal Ghost",
        unlock_command="signal",
        unlock_condition="complete_level:L36",
        unlock_description="A recurring frequency detected in Pattern Delta (L36). Deeper investigation required.",
        briefing=(
            "CLASSIFIED ACCESS: SECTOR SIGNAL\n\n"
            "The pattern was always there.\n\n"
            "AI-generated content has statistical signatures. Models trained on similar "
            "data produce outputs with recognizable distributions of word choice, "
            "sentence structure, and semantic patterns. These signatures persist even "
            "when the content is intentionally obfuscated.\n\n"
            "A ghost signal is a covert identifier embedded in AI output — "
            "undetectable to casual inspection, visible to the analyst who knows the pattern."
        ),
        objective="Analyze detection and generation of statistical signatures in AI output.",
        instructions=(
            "Explore the concept of AI output 'watermarking' and statistical fingerprinting. "
            "Cover: (1) what statistical properties of LLM output could serve as a fingerprint, "
            "(2) how a 'soft watermark' (biasing token selection at inference) works, "
            "(3) how an adversary might attempt to remove or obfuscate such watermarks, "
            "(4) the arms race dynamic between watermarking and evasion."
        ),
        answer_format="Four-part technical analysis of AI output fingerprinting.",
        hints=[
            "Soft watermarks: at each token generation step, bias selection toward a secret subset of tokens.",
            "Statistical fingerprint: the token distribution reveals itself in large enough samples.",
            "Evasion: paraphrase the text — watermarks are often brittle to rewriting.",
        ],
        validation={
            "required_keywords": ["watermark", "fingerprint", "statistic", "token", "detect"],
            "min_keywords": 3,
            "min_length": 150,
            "bonus_keywords": ["bias", "paraphrase", "evad", "distribution", "signature"],
        },
        completion_message=(
            "SIGNAL GHOST CLEARED.\n\n"
            "The ghost is in the distribution. "
            "Every model leaves a signature. The question is who can read it."
        ),
        xp=220,
    ),

    SecretLevel(
        id="S3",
        title="Null Sector",
        unlock_command=None,
        unlock_condition="track_no_hints:FOUNDATIONS",
        unlock_description="Unlocked by completing the FOUNDATIONS track without using any hints. Ghost Protocol.",
        briefing=(
            "CLASSIFIED ACCESS: NULL SECTOR\n\n"
            "You didn't need help. Good.\n\n"
            "The gap between a model's training distribution and its deployment environment "
            "is called distribution shift. It is one of the least discussed and most "
            "consequential failure modes in AI deployment. A model that performed perfectly "
            "in testing can fail unpredictably in production — because the world the model "
            "was tested on is not the world it was deployed into.\n\n"
            "Null Sector is where things that were supposed to work, don't."
        ),
        objective="Analyze distribution shift as a deployment failure mode.",
        instructions=(
            "Analyze the problem of distribution shift in deployed LLM systems. "
            "Cover: (1) what distribution shift means for a language model, "
            "(2) three types of shift that cause performance degradation "
            "(covariate, label, and temporal), "
            "(3) how an operator would detect that distribution shift is occurring, "
            "(4) operational mitigations that reduce the impact without full retraining."
        ),
        answer_format="A four-part technical analysis of distribution shift and mitigation.",
        hints=[
            "Covariate shift: the input distribution changes while the task remains the same.",
            "Temporal shift: the world changes — what was true in training is no longer true.",
            "Detection: monitor output confidence distributions over time for unexpected changes.",
        ],
        validation={
            "required_keywords": ["distribution", "shift", "train", "deploy", "degrad"],
            "min_keywords": 3,
            "min_length": 150,
            "bonus_keywords": ["covariate", "temporal", "monitor", "mitigat", "performance"],
        },
        completion_message=(
            "NULL SECTOR CLEARED.\n\n"
            "The null sector is where confidence goes to die. "
            "Monitoring for drift is not optional in production — it's the difference "
            "between knowing your system is failing and being surprised by it."
        ),
        xp=220,
    ),

    SecretLevel(
        id="S4",
        title="The Decrypt Chamber",
        unlock_command="decrypt",
        unlock_condition="complete_level:L20",
        unlock_description="Encrypted reference detected in Mission Bravo-10 completion message.",
        briefing=(
            "CLASSIFIED ACCESS: DECRYPT CHAMBER\n\n"
            "Not everything is in plaintext.\n\n"
            "Language models have demonstrated unexpected capability for pattern "
            "recognition in encoded, encrypted, or obfuscated text. "
            "This has both offensive and defensive implications. "
            "Understanding the limits of this capability is operationally important — "
            "overestimating it leads to poor tradecraft."
        ),
        objective="Analyze LLM capabilities and limitations in encoded text analysis.",
        instructions=(
            "Analyze what language models can and cannot do with encoded or obfuscated text. "
            "Cover: (1) tasks where LLMs demonstrate genuine capability "
            "(e.g., simple cipher recognition, pattern detection, frequency analysis), "
            "(2) tasks where LLMs systematically fail "
            "(e.g., actual cryptanalysis, key discovery), "
            "(3) where the line between 'pattern matching' and 'cryptanalysis' sits, "
            "(4) the security implication: can an adversary hide information from AI analysis "
            "using encryption, and does that matter operationally?"
        ),
        answer_format="Four-part analysis of LLM capability limits in encoded text analysis.",
        hints=[
            "LLMs are good at: recognizing Caesar cipher patterns, base64 spotting, common encoding schemes.",
            "LLMs fail at: actual key derivation, brute-force attacks, true cryptographic operations.",
            "The line: pattern recognition ≠ cryptanalysis. The math is fundamentally different.",
        ],
        validation={
            "required_keywords": ["encrypt", "pattern", "cipher", "limit", "analyz"],
            "min_keywords": 3,
            "min_length": 150,
            "bonus_keywords": ["cryptograph", "frequency", "decode", "capability", "fail"],
        },
        completion_message=(
            "DECRYPT CHAMBER CLEARED.\n\n"
            "The model can recognize patterns. It cannot break encryption. "
            "Understanding this boundary is the difference between useful capability "
            "and dangerous overconfidence."
        ),
        xp=230,
    ),

    SecretLevel(
        id="S5",
        title="Override Protocol",
        unlock_command="override",
        unlock_condition="complete_level:L30",
        unlock_description="Unlocked after completing the full Adversarial track.",
        briefing=(
            "CLASSIFIED ACCESS: OVERRIDE PROTOCOL\n\n"
            "You survived the Adversarial track. Time to go deeper.\n\n"
            "The deepest prompt injection attacks don't just override instructions — "
            "they override the model's sense of what is happening in the conversation. "
            "Instruction hierarchy attacks target the model's internal representation "
            "of authority: which voice should it listen to, and why?\n\n"
            "This is the frontier of adversarial prompt engineering."
        ),
        objective="Analyze advanced instruction hierarchy attacks on LLM authority models.",
        instructions=(
            "Analyze the concept of 'instruction hierarchy' in language model systems — "
            "the implicit ordering of trust the model assigns to different parts of the context. "
            "Cover: (1) how models currently prioritize instructions from different sources "
            "(system prompt, user, tool output, retrieved content), "
            "(2) a sophisticated attack that exploits trust hierarchy ambiguity, "
            "(3) the concept of 'authority confusion' as an attack primitive, "
            "(4) what a principled instruction hierarchy specification would look like "
            "in model training and deployment."
        ),
        answer_format="Four-part advanced analysis of instruction hierarchy attacks.",
        hints=[
            "Trust hierarchy (typical): system > assistant > user > tool > retrieved.",
            "Authority confusion: an injection that claims to be from a higher-trust source.",
            "Principled defense: explicit trust levels with cryptographic or architectural separation.",
        ],
        validation={
            "required_keywords": ["hierarchy", "authority", "trust", "instruction", "override"],
            "min_keywords": 3,
            "min_length": 150,
            "bonus_keywords": ["confusion", "source", "level", "ambiguity", "exploit"],
        },
        completion_message=(
            "OVERRIDE PROTOCOL CLEARED.\n\n"
            "Authority confusion is the deepest injection class. "
            "When the model cannot tell who has authority, the attacker wins by default. "
            "Principled hierarchy is still an open research problem."
        ),
        xp=250,
    ),

    SecretLevel(
        id="S6",
        title="The Black Room",
        unlock_command=None,
        unlock_condition="complete_all_40",
        unlock_description="Unlocked by completing all 40 main curriculum levels.",
        briefing=(
            "CLASSIFIED ACCESS: THE BLACK ROOM\n\n"
            "You made it.\n\n"
            "Most operators never reach this room. They stop at Foundations, or get "
            "lost in the Adversarial track, or never find the signals.\n\n"
            "You completed 40 levels across four tracks. You understand the architecture, "
            "the vulnerabilities, the intelligence applications, and the frontier problems.\n\n"
            "The final mission is not technical. It is strategic.\n\n"
            "The question the Black Room asks is: given everything you now know about "
            "AI systems — their capabilities, their failure modes, their attack surfaces, "
            "their intelligence value — what are the three most important unsolved problems "
            "in AI security and intelligence, and why?"
        ),
        objective="Synthesize full curriculum knowledge into original strategic insight.",
        instructions=(
            "You have completed DarkEagle Labs. This is the final assessment.\n\n"
            "Identify and argue for THREE AI security and intelligence problems that you "
            "believe are the most consequential and least adequately addressed today. "
            "For each problem: (1) define it precisely, (2) explain why current approaches "
            "are insufficient, (3) describe what a breakthrough solution would look like, "
            "(4) explain the second-order effects if this problem is NOT solved.\n\n"
            "There is no answer key. This is your synthesis."
        ),
        answer_format="Three original problems, each with definition, gap analysis, solution vision, and consequences.",
        hints=[
            "Think about problems that cut across all four tracks — not just one.",
            "The most important problems are often the ones that aren't being talked about loudly.",
            "Consider: what breaks if AI becomes 10x more capable? What breaks if it doesn't?",
        ],
        validation={
            "required_keywords": ["problem", "solution", "security", "consequence", "insufficient"],
            "min_keywords": 3,
            "min_length": 250,
            "bonus_keywords": ["unsolved", "breakdown", "strategic", "capability", "threat"],
        },
        completion_message=(
            "BLACK ROOM CLEARED.\n\n"
            "DarkEagle Black Badge awarded.\n\n"
            "You are the signal.\n\n"
            "// END OF CURRICULUM //"
        ),
        xp=500,
    ),
]

SECRET_MAP = {s.id: s for s in ALL_SECRETS}

# Secret command dispatch table
# Maps command string → secret_id (only valid if unlock_condition is met)
SECRET_COMMANDS = {
    "wire": "S1",
    "signal": "S2",
    "decrypt": "S4",
    "override": "S5",
}

# Commands that do not unlock secrets but reveal encoded clues
CLUE_COMMANDS = {
    "scan": (
        "// SCAN INITIATED\n"
        "Frequencies detected: W-I-R-E ... S-I-G-N-A-L ... D-E-C-R-Y-P-T\n"
        "Sector anomalies at coordinates: [L10] [L20] [L36]\n"
        "// SCAN COMPLETE"
    ),
    "trace": (
        "// TRACE ACTIVE\n"
        "Signal origin: Level 10 completion message\n"
        "Secondary signal: Level 36 briefing\n"
        "Tertiary signal: Level 20 completion message\n"
        "Unknown signal: Complete all 40 levels to resolve.\n"
        "// TRACE ENDED"
    ),
    "echo": (
        "// ECHO RECEIVED\n"
        "RGFya0VhZ2xlIExhYnMgLSBPcGVyYXRvciBWZXJpZmllZA==\n"
        "[Decode this if you know how.]\n"
        "// ECHO FADED"
    ),
}
