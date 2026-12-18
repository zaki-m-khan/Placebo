# How Skills are tested

Every task runs five ways on the same model with the same prompt. With no Skill, with a fake Skill of the same length and description, with the real Skill left to Claude's choice, with the real Skill forced on, and with a rival Skill.

Three comparisons come out of that. Forced against the fake shows what the instructions add. Forced against natural shows what's lost when Claude doesn't open the Skill. The fake against nothing shows what any extra context does on its own.

Every arm gets a fresh workspace with only its own Skills on disk, plus the same set of everyday neighbour Skills. Each task ships a reference answer that must pass its grader and a wrong answer that must fail it.
