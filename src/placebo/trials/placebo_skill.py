"""Make a fake Skill for a real one.

Same name style, same description, so Claude loads it just as often.
Same length in tokens. The body is plausible, general advice that has nothing
to do with the task. If the real Skill can't beat this, it isn't helping.
"""


def make_placebo(skill_dir: str, out_dir: str) -> None:
    raise NotImplementedError
