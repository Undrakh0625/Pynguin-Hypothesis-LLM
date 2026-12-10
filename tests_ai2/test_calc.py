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
def test_letter_grade_boundaries_and_valid(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("invalid_score", [-0.01, -1, -100, 100.01, 101, 150])
def test_letter_grade_out_of_range_raises(invalid_score):
    with pytest.raises(ValueError):
        calc.letter_grade(invalid_score)


@pytest.mark.parametrize(
    ("scores", "expected"),
    [
        ([100], 4.0),
        ([0], 0.0),
        ([90, 80, 70, 60, 0], 2.0),  # AI буруу: (4+3+2+1+0)/5 = 2.0, AI 2.4 гэж бичсэн
        ([95, 85], 3.5),
        ([89.99, 59.99], 1.5),
        ([79.99, 69.99], 1.5),  # AI буруу: C+D = (2+1)/2 = 1.5, AI 2.5 гэж бичсэн
    ],
)
def test_gpa_valid(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


@pytest.mark.parametrize("invalid_scores", [[], [-1], [105], [90, -5]])
def test_gpa_invalid_raises(invalid_scores):
    with pytest.raises(ValueError):
        calc.gpa(invalid_scores)


@pytest.mark.parametrize(
    ("gpa_val", "credits", "has_violation", "expected"),
    [
        (4.0, 15, False, 100),
        (3.8, 15, False, 100),
        (3.8, 14, False, 70),
        (3.79, 15, False, 70),
        (3.4, 12, False, 70),
        (3.4, 11, False, 50),
        (3.39, 12, False, 50),
        (3.0, 0, False, 50),
        (2.99, 20, False, 0),
        (0.0, 0, False, 0),
        (4.0, 20, True, 0),
        (3.5, 15, True, 0),
    ],
)
def test_scholarship_boundaries_and_rules(gpa_val, credits, has_violation, expected):
    assert calc.scholarship(gpa_val, credits, has_violation) == expected


@pytest.mark.parametrize(
    ("gpa_val", "credits", "has_violation"),
    [
        (-0.01, 15, False),
        (4.01, 15, False),
        (3.5, -1, False),
        (-1.0, -1, True),
        (4.5, 10, True),
    ],
)
def test_scholarship_out_of_range_raises(gpa_val, credits, has_violation):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, has_violation)


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam", "expected"),
    [
        (0, 0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30, 100),
        (5, 20, 5, 5, 15, 50),
        (10, 0, 0, 0, 0, 10),
        (0, 40, 0, 0, 0, 40),
        (0, 0, 10, 0, 0, 10),
        (0, 0, 0, 10, 0, 10),
        (0, 0, 0, 0, 30, 30),
    ],
)
def test_total_score_boundaries_and_valid(att, lab, quiz1, quiz2, exam, expected):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert result == expected
    assert 0 <= result <= 100


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam"),
    [
        (-1, 20, 5, 5, 15),
        (11, 20, 5, 5, 15),
        (5, -1, 5, 5, 15),
        pytest.param(5, 41, 5, 5, 15, marks=pytest.mark.xfail(strict=True,
            reason="Код буруу: спек лаб 0-40, calc.py 50 хүртэл хүлээн авдаг")),
        pytest.param(5, 50, 5, 5, 15, marks=pytest.mark.xfail(strict=True,
            reason="Код буруу: спек лаб 0-40, calc.py 50 хүртэл хүлээн авдаг")),
        (5, 20, -1, 5, 15),
        (5, 20, 11, 5, 15),
        (5, 20, 5, -1, 15),
        (5, 20, 5, 11, 15),
        (5, 20, 5, 5, -1),
        (5, 20, 5, 5, 31),
    ],
)
def test_total_score_out_of_range_raises(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@pytest.mark.parametrize(
    ("gpa_val", "credits", "has_violation", "expected"),
    [
        (3.8, 12, False, 70),
        (3.79, 12, False, 70),
        (3.4, 0, False, 50),
        (3.39, 0, False, 50),
        (3.0, 15, False, 50),
        (3.0, 12, False, 50),
        (2.99, 15, False, 0),
        (2.99, 12, False, 0),
        (2.99, 0, False, 0),
    ],
)
def test_extra_scholarship_credit_and_gpa_combinations(
    gpa_val, credits, has_violation, expected
):
    assert calc.scholarship(gpa_val, credits, has_violation) == expected


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam"),
    [
        (10.01, 20, 5, 5, 15),
        (-0.01, 20, 5, 5, 15),
        pytest.param(5, 40.01, 5, 5, 15, marks=pytest.mark.xfail(strict=True,
            reason="Код буруу: спек лаб 0-40, calc.py 50 хүртэл хүлээн авдаг")),
        (5, -0.01, 5, 5, 15),
        (5, 20, 10.01, 5, 15),
        (5, 20, -0.01, 5, 15),
        (5, 20, 5, 10.01, 15),
        (5, 20, 5, -0.01, 15),
        (5, 20, 5, 5, 30.01),
        (5, 20, 5, 5, -0.01),
    ],
)
def test_extra_total_score_float_boundaries_raise(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam", "expected"),
    [
        (0.01, 0, 0, 0, 0, 0.01),
        (0, 0.01, 0, 0, 0, 0.01),
        (0, 0, 0.01, 0, 0, 0.01),
        (0, 0, 0, 0.01, 0, 0.01),
        (0, 0, 0, 0, 0.01, 0.01),
        (9.99, 39.99, 9.99, 9.99, 29.99, 99.95),
    ],
)
def test_extra_total_score_fractional_bounds(att, lab, quiz1, quiz2, exam, expected):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert result == pytest.approx(expected)
    assert 0 <= result <= 100


@pytest.mark.parametrize(
    ("scores", "expected"),
    [
        ([90, 89.99, 80, 79.99, 70, 69.99, 60, 59.99, 0, 100], 2.0),  # AI буруу: 20/10 = 2.0
        ([89.99, 80.0, 79.99, 70.0, 69.99, 60.0, 59.99, 0.0], 1.5),  # AI буруу: 12/8 = 1.5
    ],
)
def test_extra_gpa_all_grade_boundaries(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)
