# Лаборатори №13: Автомат тест үүсгэлт — Pynguin, Hypothesis, LLM (F.CSA313)

Овог нэр: Эрдэнэцогт Ундрах
Оюутны код: B252270135

## Орчин

`python3 --version`:
```text
Python 3.12.16
```

`pip freeze | grep -iE "pynguin|hypothesis|pytest|mutmut"`:
```text
hypothesis==6.170.36
mutmut==3.10.0
pynguin==0.48.0
pytest==8.4.2
pytest-cov==7.1.0
```

## Хэсэг A: Pynguin

Pynguin-ийг 60 секундын хайлттай ажиллуулсан (`--maximum-search-time 60 -v`), лог нь `results/pynguin-run.txt`-д байгаа. 29 тест үүсгэснээс 28 нь давж, 1 нь xfailed болсон (`results/pytest-pynguin.txt`). `covpct.py`-аар хамралтыг салгаж харахад:

```text
results/cov-pynguin.json: Line 39/39 = 100.0%  Branch 30/30 = 100.0%
```

### Тестүүдийг уншаад ажигласан зүйл

Хэдэн тестийг нээж харлаа:

```python
def test_5():
    var_29 = calc_.letter_grade(score=42)
    assert var_29 == "F"

def test_17():
    var_19 = calc_.scholarship(gpa_val=1, credits=2094.01, has_violation=False)
    assert var_19 == 0
    var_39 = True
    var_40 = calc_.total_score(att=False, lab=var_19, quiz1=var_19, quiz2=var_19, exam=var_39)
    assert var_40 == 1

def test_4():
    var_19 = calc_.scholarship(gpa_val=3.0, credits=2332.17, has_violation=())
    assert var_19 == 50
    with pytest.raises(ValueError):
        calc_.total_score(att=True, lab=var_19, quiz1=var_19,
                          quiz2=complex(-1618.154328, 2203.96931), exam=var_19)
```

`test_5`, `test_17` хоёр функц юу буцааснаа л бичиж авсан байна (`"F"`, `1`). Өөрөөр хэлбэл Pynguin спецификацийг харахгүй, кодын одоогийн гаралтыг хадгалдаг regression маягийн тест бичдэг. Хэрэв код анхнаасаа буруу байсан бол тэр буруу утгыг ч «зөв» гэж хадгалчихна.

Хүний бичсэн тесттэй харьцуулахад нэлээд өөр. Хувьсагчийн нэр `var_19`, `var_40` гэх мэт юу ч хэлэхгүй, тестийн нэр `test_0`…`test_28`. Оролтууд нь бодит амьдралд гарахгүй утгууд: `credits=2094.01`, `has_violation=()`, `exam=True`, `complex(...)`, bytes, dict. Нэг тест дотор хамааралгүй функцуудыг хольсон, жишээ нь `test_17`-д `scholarship`-ийн гаралтыг `total_score`-д оруулсан. Би өөрөө бичсэн бол функц бүрийг тусад нь, зааг утгууд дээр нь шалгах байсан.

`ValueError` хүлээдэг тестүүд ч заагийг шалгадаггүй. `test_4`-д алдаа `quiz1=50`-аас болж гарч байгаа, тэгэхээр бусад талбар зөв шалгагдаж байгаа эсэхийг энэ тест хэлж чадахгүй.

### xfail яагаад тавигдсан бэ

```python
@pytest.mark.xfail(strict=True)
def test_28():
    var_67 = False
    var_68 = calc_.scholarship(gpa_val=3.8, credits=var_67, has_violation=var_67)
    assert var_68 == 50
    var_69 = calc_.gpa
    calc_.letter_grade(score=var_69)
```

Энд Pynguin `letter_grade`-д тоо биш `calc_.gpa` функцийг өөрийг нь өгсөн. Функцийг 0-тэй харьцуулах боломжгүй тул `TypeError` гарна. Спецификацид зөвхөн `ValueError` гэж байгаа учраас Pynguin өөр төрлийн exception-ийг хүлээгдээгүй гэж үзээд xfail тавьсан. Энэ нь алдаа олсон гэсэн үг биш, оролт нь угаасаа буруу төрөлтэй.

### Pynguin нуугдсан алдааг олсон уу?

Олоогүй. 29 тестээс `total_score`-ийн буцаах утгыг шалгадаг ганц тест нь `test_17`, тэр нь бүх оролт мужид байгаа энгийн тохиолдол (нийлбэр 1). Бусад `total_score` тестүүд бүгд `ValueError` хүлээдэг бөгөөд аль нэг талбар нь хэт том, сөрөг эсвэл буруу төрлийн байна. Тэгэхээр алдааг барьсан тест ч, алдаатай утгыг зөв гэж хадгалсан тест ч байхгүй. Pynguin-д oracle байхгүй, одоогийн гаралтыг л тэмдэглэдэг тул «энэ буруу байна» гэж хэлж чадахгүй.

Сонирхолтой нь хамралт 100% гарсан ч алдаа олдоогүй. Бүх мөр, бүх салаа ажилласан гэдэг нь кодыг зөв ажилласан гэсэн үг биш, зүгээр л ажиллуулсан гэсэн үг юм байна.
