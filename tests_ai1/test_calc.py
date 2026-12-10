import pytest
import calc


@pytest.mark.parametrize(
    ("score", "expected"),
    [
        (0, "F"),
        (59.99, "F"),
        (60, "D"),
        (69.99, "D"),
        (70, "C"),
        (79.99, "C"),
        (80, "B"),
        (89.99, "B"),
        (90, "A"),
        (100, "A"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, 100.01])
def test_letter_grade_rejects_scores_outside_range(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@pytest.mark.parametrize(
    ("scores", "expected"),
    [
        ([100], 4),
        ([89.99], 3),
        ([79.99], 2),
        ([69.99], 1),
        ([59.99], 0),
        ([100, 90, 80, 70, 60, 0], 14 / 6),
    ],
)
def test_gpa(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


def test_gpa_rejects_empty_scores():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize("scores", [[-0.01], [100.01]])
def test_gpa_rejects_scores_outside_range(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


@pytest.mark.parametrize(
    ("gpa_val", "credits", "has_violation", "expected"),
    [
        (4, 15, False, 100),
        (3.8, 15, False, 100),
        (3.8, 14, False, 70),
        (3.4, 12, False, 70),
        (3.4, 11, False, 50),
        (3.0, 0, False, 50),
        (2.99, 20, False, 0),
        (4, 15, True, 0),
        (3.4, 12, True, 0),
        (3.0, 0, True, 0),
    ],
)
def test_scholarship_tiers_and_violation(
    gpa_val, credits, has_violation, expected
):
    assert calc.scholarship(gpa_val, credits, has_violation) == expected


@pytest.mark.parametrize(
    ("gpa_val", "credits"),
    [
        (-0.01, 12),
        (4.01, 12),
        (3.5, -1),
    ],
)
def test_scholarship_rejects_values_outside_range(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam", "expected"),
    [
        (0, 0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30, 100),
        (10, 0, 0, 0, 0, 10),
        (0, 40, 0, 0, 0, 40),
        (0, 0, 10, 0, 0, 10),
        (0, 0, 0, 10, 0, 10),
        (0, 0, 0, 0, 30, 30),
    ],
)
def test_total_score_boundaries(att, lab, quiz1, quiz2, exam, expected):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert result == expected
    assert 0 <= result <= 100


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam"),
    [
        (-0.01, 0, 0, 0, 0),
        (10.01, 0, 0, 0, 0),
        (0, -0.01, 0, 0, 0),
        pytest.param(0, 40.01, 0, 0, 0, marks=pytest.mark.xfail(strict=True,
            reason="Код буруу: спек лаб 0-40, calc.py 50 хүртэл хүлээн авдаг")),
        (0, 0, -0.01, 0, 0),
        (0, 0, 10.01, 0, 0),
        (0, 0, 0, -0.01, 0),
        (0, 0, 0, 10.01, 0),
        (0, 0, 0, 0, -0.01),
        (0, 0, 0, 0, 30.01),
    ],
)
def test_total_score_rejects_values_outside_range(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)
@pytest.mark.parametrize(
    ("gpa_val", "credits", "expected"),
    [
        (3.79, 15, 70),
        (3.39, 12, 50),
        (2.99, 15, 0),
    ],
)
def test_extra_scholarship_just_below_gpa_cutoffs(gpa_val, credits, expected):
    assert calc.scholarship(gpa_val, credits, False) == expected


def test_extra_total_score_rejects_lab_above_specified_maximum():
    with pytest.raises(ValueError):
        calc.total_score(10, 50, 10, 10, 30)

@pytest.mark.parametrize(
    ("gpa_val", "credits", "expected"),
    [
        (3.79, 15, 70),
        (3.39, 12, 50),
        (2.99, 15, 0),
    ],
)
def test_extra_scholarship_just_below_gpa_cutoffs(gpa_val, credits, expected):
    assert calc.scholarship(gpa_val, credits, False) == expected


def test_extra_total_score_rejects_lab_above_specified_maximum():
    with pytest.raises(ValueError):
        calc.total_score(10, 50, 10, 10, 30)
