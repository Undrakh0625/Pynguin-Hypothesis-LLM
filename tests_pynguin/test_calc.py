#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_19 = calc_.scholarship(gpa_val=1, credits=2094.01, has_violation=False)
    assert var_19 == 0
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-3513)


def test_1():
    var_19 = calc_.scholarship(gpa_val=1, credits=2094.01, has_violation=False)
    assert var_19 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores=())


def test_2():
    var_25 = calc_.gpa(scores=(False,))
    assert var_25 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_3():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-1, credits=list, has_violation=-3421)


def test_4():
    var_19 = calc_.scholarship(gpa_val=3.0, credits=2332.17, has_violation=())
    assert var_19 == 50
    with pytest.raises(ValueError):
        calc_.total_score(
            att=True,
            lab=var_19,
            quiz1=var_19,
            quiz2=complex(-1618.154328, 2203.96931),
            exam=var_19,
        )


def test_5():
    var_29 = calc_.letter_grade(score=42)
    assert var_29 == "F"


def test_6():
    var_19 = calc_.scholarship(gpa_val=3.0, credits=2332.17, has_violation=())
    assert var_19 == 50
    with pytest.raises(ValueError):
        calc_.total_score(att=-1471, lab=var_19, quiz1=(), quiz2=var_19, exam=var_19)


def test_7():
    var_19 = calc_.scholarship(gpa_val=1, credits=2094.01, has_violation=False)
    assert var_19 == 0


def test_8():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"=\xe3g\t\xb7\tc\xd4o\x97\x13\x02")


def test_9():
    var_19 = calc_.scholarship(gpa_val=3.8, credits=60, has_violation=())
    assert var_19 == 100
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_19, credits=-3833, has_violation=var_19)


def test_10():
    var_0 = set
    with pytest.raises(ValueError):
        calc_.total_score(
            att=487,
            lab=-4405.26,
            quiz1={var_0, True, var_0},
            quiz2=b"g\xca\x95j\x8d;\xc4",
            exam=var_0,
        )


def test_11():
    var_19 = calc_.scholarship(gpa_val=1, credits=2094.01, has_violation=False)
    assert var_19 == 0
    var_49 = False
    var_50 = calc_.scholarship(gpa_val=3.0, credits=var_19, has_violation=var_49)
    assert var_50 == 50
    var_71 = lambda *args, **kwargs: True
    var_72 = calc_.scholarship(gpa_val=var_49, credits=var_49, has_violation=var_71)
    assert var_72 == 0


def test_12():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=True, credits=-3883.89, has_violation=lambda *args, **kwargs: -2418
        )


def test_13():
    var_19 = calc_.scholarship(gpa_val=3.8, credits=60, has_violation=())
    assert var_19 == 100
    with pytest.raises(ValueError):
        calc_.total_score(
            att=True,
            lab=var_19,
            quiz1={"C": "`ZQ\r!\\3:75", "A": True},
            quiz2=var_19,
            exam="@\x0bJ\\M>qy2Z}",
        )


def test_14():
    var_19 = calc_.scholarship(gpa_val=3.8, credits=60, has_violation=())
    assert var_19 == 100
    var_63 = calc_.letter_grade(score=var_19)
    assert var_63 == "A"


def test_15():
    var_19 = calc_.scholarship(gpa_val=1, credits=2094.01, has_violation=False)
    assert var_19 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=True, lab=-3200.28, quiz1="7Y", quiz2=var_19, exam=-50)


def test_16():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b'I\xb0\xe1"\xa3\xab\x0f9\xa3')


def test_17():
    var_19 = calc_.scholarship(gpa_val=1, credits=2094.01, has_violation=False)
    assert var_19 == 0
    var_39 = True
    var_40 = calc_.total_score(
        att=False, lab=var_19, quiz1=var_19, quiz2=var_19, exam=var_39
    )
    assert var_40 == 1


def test_18():
    var_19 = calc_.scholarship(gpa_val=1, credits=2094.01, has_violation=False)
    assert var_19 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=True, lab=var_19, quiz1=-722, quiz2=var_19, exam=var_19)


def test_19():
    var_19 = calc_.scholarship(gpa_val=3.0, credits=2332.17, has_violation=())
    assert var_19 == 50
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"2Y\xb5\x02\xdd\xa5f\x81\xc4\xe4Khoo\xf9\xdc")


def test_20():
    var_19 = calc_.scholarship(gpa_val=1, credits=2094.01, has_violation=False)
    assert var_19 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_19,
            lab=True,
            quiz1=True,
            quiz2=-1615.97,
            exam=complex(-2222.053523, -4472.0),
        )


def test_21():
    var_19 = calc_.scholarship(gpa_val=1, credits=2094.01, has_violation=False)
    assert var_19 == 0
    var_39 = bytes
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_19, lab=var_19, quiz1=var_19, quiz2=4664.23, exam=var_39
        )


def test_22():
    var_19 = calc_.scholarship(gpa_val=3.0, credits=2332.17, has_violation=())
    assert var_19 == 50


def test_23():
    var_19 = 7
    with pytest.raises(ValueError):
        calc_.total_score(att=3.4, lab=var_19, quiz1=var_19, quiz2=var_19, exam=1045.51)


def test_24():
    var_19 = calc_.scholarship(gpa_val=3.8, credits=60, has_violation=())
    assert var_19 == 100


def test_25():
    var_19 = -294
    var_39 = False
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_39, lab=var_39, quiz1=var_39, quiz2=False, exam=var_19
        )


def test_26():
    var_19 = calc_.scholarship(gpa_val=1, credits=2094.01, has_violation=False)
    assert var_19 == 0
    var_49 = False
    var_71 = calc_.scholarship(gpa_val=3.4, credits=var_19, has_violation=var_49)
    assert var_71 == 50


def test_27():
    var_19 = 1289
    var_49 = False
    var_71 = calc_.scholarship(gpa_val=3.4, credits=var_19, has_violation=var_49)
    assert var_71 == 70


@pytest.mark.xfail(strict=True)
def test_28():
    var_67 = False
    var_68 = calc_.scholarship(gpa_val=3.8, credits=var_67, has_violation=var_67)
    assert var_68 == 50
    var_69 = calc_.gpa
    calc_.letter_grade(score=var_69)
