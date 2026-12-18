from placebo.trials.stats import pass_hat_k


def test_pass_hat_k_all_pass():
    assert pass_hat_k(5, 5, 5) == 1.0


def test_pass_hat_k_one_fail():
    assert pass_hat_k(5, 4, 5) == 0.0
    assert pass_hat_k(5, 4, 1) == 0.8
