"""Numbers for the leaderboard.

pass^k uses the estimator from tau-bench: comb(successes, k) / comb(trials, k).
Rates get Wilson intervals. Differences between arms get paired bootstrap intervals over tasks.
"""

from math import comb


def pass_hat_k(trials: int, successes: int, k: int) -> float:
    if trials < k:
        raise ValueError("need at least k trials")
    return comb(successes, k) / comb(trials, k)


def verdict(bare: float, placebo: float, natural: float, forced: float) -> str:
    """Turn four success rates into a plain verdict for a Skill.

    content effect = forced - placebo
    trigger loss   = forced - natural
    context effect = placebo - bare
    """
    raise NotImplementedError
