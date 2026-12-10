"""Лаб 13, Хэсэг B: calc.py-гийн шинж чанарт суурилсан тестүүд (Hypothesis).

Ашигласан шинж чанарын төрлүүд:
  [ГАРАЛТ]   гаралтын олонлог
  [МУЖ]      муж / инвариант
  [МОНОТОН]  монотон
  [МЕТАМОРФ] метаморф
  [ГЭРЭЭ]    алдааны гэрээ (хүчингүй оролтод ValueError)
"""
import pytest
from hypothesis import example, given, strategies as st

import calc

# Спецификацийн дагуу хүчинтэй мужууд
valid_score = st.floats(min_value=0, max_value=100, allow_nan=False)
valid_att = st.floats(min_value=0, max_value=10, allow_nan=False)
valid_lab = st.floats(min_value=0, max_value=40, allow_nan=False)
valid_quiz = st.floats(min_value=0, max_value=10, allow_nan=False)
valid_exam = st.floats(min_value=0, max_value=30, allow_nan=False)


def outside(lo, hi):
    """[lo, hi] мужаас гадуурх утга: доод талаас эсвэл дээд талаас."""
    below = st.floats(max_value=lo, exclude_max=True, allow_nan=False, allow_infinity=False)
    above = st.floats(min_value=hi, exclude_min=True, allow_nan=False, allow_infinity=False)
    return st.one_of(below, above)


# ---------------- letter_grade ----------------

@given(score=valid_score)
def test_letter_grade_in_valid_set(score):  # [ГАРАЛТ]
    assert calc.letter_grade(score) in {"A", "B", "C", "D", "F"}


@given(a=valid_score, b=valid_score)
def test_letter_grade_monotonic(a, b):  # [МОНОТОН] өндөр оноо муу үсэг авахгүй
    lo, hi = min(a, b), max(a, b)
    order = "FDCBA"
    assert order.index(calc.letter_grade(lo)) <= order.index(calc.letter_grade(hi))


@given(score=outside(0, 100))
def test_letter_grade_rejects_out_of_range(score):  # [ГЭРЭЭ]
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# ---------------- gpa ----------------

@given(scores=st.lists(valid_score, min_size=1, max_size=20))
def test_gpa_between_0_and_4(scores):  # [МУЖ]
    assert 0 <= calc.gpa(scores) <= 4


@given(scores=st.lists(valid_score, min_size=1, max_size=20))
def test_gpa_unchanged_when_list_doubled(scores):  # [МЕТАМОРФ] жагсаалтыг давхарлавал голч өөрчлөгдөхгүй
    assert calc.gpa(scores + scores) == pytest.approx(calc.gpa(scores))


def test_gpa_empty_raises():  # [ГЭРЭЭ]
    with pytest.raises(ValueError):
        calc.gpa([])


# ---------------- scholarship ----------------

valid_gpa = st.floats(min_value=0, max_value=4, allow_nan=False)
valid_credits = st.integers(min_value=0, max_value=40)


@given(g=valid_gpa, c=valid_credits, v=st.booleans())
def test_scholarship_in_valid_set(g, c, v):  # [ГАРАЛТ]
    result = calc.scholarship(g, c, v)
    assert result in {0, 50, 70, 100}
    if v:
        assert result == 0


@given(g1=valid_gpa, g2=valid_gpa, c=valid_credits)
def test_scholarship_monotonic_in_gpa(g1, g2, c):  # [МОНОТОН] өндөр голч бага тэтгэлэг авахгүй
    lo, hi = min(g1, g2), max(g1, g2)
    assert calc.scholarship(lo, c, False) <= calc.scholarship(hi, c, False)


@given(g=outside(0, 4), c=valid_credits)
def test_scholarship_rejects_bad_gpa(g, c):  # [ГЭРЭЭ]
    with pytest.raises(ValueError):
        calc.scholarship(g, c, False)


@given(g=valid_gpa, c=st.integers(max_value=-1))
def test_scholarship_rejects_negative_credits(g, c):  # [ГЭРЭЭ]
    with pytest.raises(ValueError):
        calc.scholarship(g, c, False)


# ---------------- total_score ----------------

@given(att=valid_att, lab=valid_lab, q1=valid_quiz, q2=valid_quiz, exam=valid_exam)
def test_total_score_between_0_and_100(att, lab, q1, q2, exam):  # [МУЖ]
    assert 0 <= calc.total_score(att, lab, q1, q2, exam) <= 100


@given(att=valid_att, lab=valid_lab, q1=valid_quiz, q2=valid_quiz,
       exam=st.floats(min_value=0, max_value=20, allow_nan=False),
       delta=st.floats(min_value=0, max_value=10, allow_nan=False))
def test_total_score_exam_increase_adds_delta(att, lab, q1, q2, exam, delta):  # [МЕТАМОРФ]
    before = calc.total_score(att, lab, q1, q2, exam)
    after = calc.total_score(att, lab, q1, q2, exam + delta)
    assert after == pytest.approx(before + delta)


# Алдааны гэрээ ТАЛБАР БҮРД: нэг талбар мужаас гадуур (доод БА дээд), бусад нь мужид.

@given(att=outside(0, 10), lab=valid_lab, q1=valid_quiz, q2=valid_quiz, exam=valid_exam)
def test_total_score_rejects_bad_att(att, lab, q1, q2, exam):  # [ГЭРЭЭ]
    with pytest.raises(ValueError):
        calc.total_score(att, lab, q1, q2, exam)


@pytest.mark.xfail(strict=True, reason="calc.py нь 40 < lab <= 50 утгыг ValueError-гүй хүлээж авдаг (спек: лаб 0-40)")
@given(att=valid_att, lab=outside(0, 40), q1=valid_quiz, q2=valid_quiz, exam=valid_exam)
@example(att=0.0, lab=41.0, q1=0.0, q2=0.0, exam=0.0)
def test_total_score_rejects_bad_lab(att, lab, q1, q2, exam):  # [ГЭРЭЭ]
    with pytest.raises(ValueError):
        calc.total_score(att, lab, q1, q2, exam)


@given(att=valid_att, lab=valid_lab, q1=outside(0, 10), q2=valid_quiz, exam=valid_exam)
def test_total_score_rejects_bad_quiz1(att, lab, q1, q2, exam):  # [ГЭРЭЭ]
    with pytest.raises(ValueError):
        calc.total_score(att, lab, q1, q2, exam)


@given(att=valid_att, lab=valid_lab, q1=valid_quiz, q2=outside(0, 10), exam=valid_exam)
def test_total_score_rejects_bad_quiz2(att, lab, q1, q2, exam):  # [ГЭРЭЭ]
    with pytest.raises(ValueError):
        calc.total_score(att, lab, q1, q2, exam)


@given(att=valid_att, lab=valid_lab, q1=valid_quiz, q2=valid_quiz, exam=outside(0, 30))
def test_total_score_rejects_bad_exam(att, lab, q1, q2, exam):  # [ГЭРЭЭ]
    with pytest.raises(ValueError):
        calc.total_score(att, lab, q1, q2, exam)
