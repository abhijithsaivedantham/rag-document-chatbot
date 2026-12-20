from app.metrics import precision_recall_f1


def close(a, b):
    return abs(a - b) < 1e-9


def test_normal_case():
    p, r, f1 = precision_recall_f1(8, 12, 2)
    assert close(p, 0.4) and close(r, 0.8)
    assert close(f1, 2 * 0.4 * 0.8 / 1.2)


def test_perfect_score():
    assert precision_recall_f1(5, 0, 0) == (1.0, 1.0, 1.0)


def test_nothing_flagged_does_not_crash():
    assert precision_recall_f1(0, 0, 10) == (0, 0, 0)


def test_all_zero_does_not_crash():
    assert precision_recall_f1(0, 0, 0) == (0, 0, 0)


def test_flagged_but_all_wrong():
    p, r, f1 = precision_recall_f1(0, 5, 5)
    assert p == 0 and r == 0 and f1 == 0