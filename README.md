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

## Хэсэг B: Hypothesis

`tests_hypothesis/test_properties.py`-д 17 шинж чанар бичсэн. Таван өөр төрөл ашигласан:

| Төрөл | Шинж чанарууд |
|---|---|
| Гаралтын олонлог | `test_letter_grade_in_valid_set`, `test_scholarship_in_valid_set` |
| Муж / инвариант | `test_gpa_between_0_and_4`, `test_total_score_between_0_and_100` |
| Монотон | `test_letter_grade_monotonic`, `test_scholarship_monotonic_in_gpa` |
| Метаморф | `test_gpa_unchanged_when_list_doubled`, `test_total_score_exam_increase_adds_delta` |
| Алдааны гэрээ | `test_letter_grade_rejects_out_of_range`, `test_gpa_empty_raises`, `test_scholarship_rejects_bad_gpa`, `test_scholarship_rejects_negative_credits`, `test_total_score_rejects_bad_att/lab/quiz1/quiz2/exam` |

`total_score`-ийн алдааны гэрээг талбар бүрд тусад нь шалгасан. `outside(lo, hi)` гэдэг strategy бичээд тухайн талбарт мужаас доош эсвэл дээш утга үүсгэдэг, харин бусад дөрвөн талбарыг мужид нь үүсгэдэг. Хэрэв таван талбарыг бүгдийг нэг дор өргөн мужаас үүсгэвэл ихэнх тохиолдолд өөр талбар эхэлж `ValueError` өгөөд алдаа нуугдчихна.

### Олдсон сөрөг жишээ

`pytest tests_hypothesis` → `1 failed, 16 passed` (`results/hypothesis-bug.txt`):

```text
E       Failed: DID NOT RAISE <class 'ValueError'>
E       Failing test case: test_total_score_rejects_bad_lab(
E           att=0.0,  # or any other generated value
E           lab=41.0,
E           q1=0.0,  # or any other generated value
E           q2=0.0,  # or any other generated value
E           exam=0.0,  # or any other generated value
E       )
```

Hypothesis хамгийн жижиг жишээ рүү хумиж `lab=41.0`, бусдыг нь 0 болгосон. Спецификацид «лаб 0-40, гадуур бол ValueError» гэж байгаа ч `total_score(0, 41, 0, 0, 0)` алдаа өгөхгүй 41 буцааж байна. Кодыг харахад лабын шалгалт `lab > 50` гэж бичигдсэн, тэгэхээр 40 < lab ≤ 50 утгууд нэвтэрч гардаг. Энэ нь «буцаах утга үргэлж 0-100» гэсэн шаардлагыг ч зөрчдөг: `total_score(10, 50, 10, 10, 30)` нь 110 болно.

`test_total_score_between_0_and_100` ногоон гарсан нь үүнийг барьж чадаагүй, учир нь би тэнд оролтыг зөвхөн спекийн мужид үүсгэсэн. Шинж ногоон байх нь алдаагүй гэсэн үг биш, оролтоо хаанаас авч байгаагаас их зүйл шалтгаална.

### Сөрөг жишээг тогтоосон нь (B2)

Олдсон жишээ зөвхөн `.hypothesis/` хавтсанд хадгалагддаг бөгөөд тэр нь `.gitignore`-д байгаа. Багш clone хийгээд ажиллуулахад санамсаргүй үүсгэлт заавал дахин олно гэх баталгаа байхгүй. Тиймээс тестэд `@example(att=0.0, lab=41.0, q1=0.0, q2=0.0, exam=0.0)` нэмж жишээг үргэлж шалгагддаг болгосон, мөн `@pytest.mark.xfail(strict=True, reason=...)` тавьсан. `strict=True` учраас хэн нэгэн `calc.py`-г засвал тест XPASS болж улаан гарна, тэгэхээр xfail-ийг арилгахыг сануулна. `calc.py`-д хүрээгүй.

```text
16 passed, 1 xfailed
results/cov-hypothesis.json: Line 38/39 = 97.4%  Branch 29/30 = 96.7%
```

Хамрагдаагүй ганц мөр нь `calc.py:63` буюу `raise ValueError("Лаб 0-40 хооронд")`. Hypothesis `@example`-ийг санамсаргүй жишээнээс өмнө ажиллуулдаг, `lab=41` дээр шууд унахаар тест тэндээ зогсож `lab < 0`, `lab > 50` гэсэн жишээнүүд үүсгэгддэггүй. Тэгэхээр лабын шалгалтын `raise` мөр огт ажиллахгүй үлдэж байгаа нь xfail тестийн гаж нөлөө юм.

## Хэсэг C: LLM — хоёр AI

Хоёр AI-д ижил prompt өгсөн, prompt-ууд `prompts/`-д байгаа. Prompt-д «хүлээгдэх үр дүнг кодоос биш спецификациас гарга» гэж тусгайлан бичсэн. Үгүй бол AI кодыг уншаад одоогийн зан төлөвийг зөв гэж үзэх магадлалтай.

### AI 1: ChatGPT (Codex)

Эхний ажиллуулалт: `1 failed, 50 passed` (`results/pytest-ai1-first.txt`). Давталтын өмнө ч хамралт 100% байсан тул Missing хоосон. Тэгэхээр давталтад ChatGPT-ээс «аль заагийг дутуу шалгасан бэ» гэж асуусан. Тэр 3 тохиолдол бүхий тест болон бүх оноо дүүрсэн `total_score(10, 50, 10, 10, 30)`-ийн тестийг нэмсэн. Шинэ тест мөн улаан гарсан (`results/pytest-ai1-iter.txt`: `1 failed, 53 passed, 1 xfailed`).

| Тест | Алдааны мөр | Аль нь буруу | Юу хийсэн |
|---|---|---|---|
| `test_total_score_rejects_values_outside_range[0-40.01-0-0-0]` | `Failed: DID NOT RAISE <class 'ValueError'>` | Код: спек лаб 0-40, код 50 хүртэл хүлээн авдаг | `pytest.param(..., marks=xfail(strict=True))`, устгаагүй |
| `test_extra_total_score_rejects_lab_above_specified_maximum` | `Failed: DID NOT RAISE <class 'ValueError'>` | Код: lab=50-г хүлээн авч 110 буцаадаг, спекийн «үргэлж 0-100»-г ч зөрчинө | `@pytest.mark.xfail(strict=True)`, устгаагүй |

Hallucination (AI-ийн хүлээлт спекийг зөрчсөн) тест гараагүй.

| | Тест | Line % | Branch % |
|---|---|---|---|
| Давталтын өмнө (`cov-ai1-before.json`) | 50 passed, 1 xfailed | 39/39 = 100.0% | 30/30 = 100.0% |
| Давталтын дараа (`cov-ai1-after.json`) | 53 passed, 2 xfailed | 39/39 = 100.0% | 30/30 = 100.0% |

ChatGPT нуугдсан алдааг эхний prompt дээрээ олсон. Спецификацийн «лаб 0-40» гэдгээс заагийн гаднах утга `40.01`-ийг гаргаж ирээд `ValueError` хүлээсэн. Pynguin кодыг ажиллуулаад гаралтыг тэмдэглэдэг бол AI спецификацийг уншиж «юу байх ёстой» гэдгийг мэддэг. Тиймээс спек өгсөн үед л олох боломжтой. Хамралт давталтын өмнө ч, дараа ч 100% байсан ч давталт нэг шинэ алдааны тохиолдол нэмсэн. Хамралтын тоо өөрчлөгдөөгүй ч тестийн чанар сайжирсан.

### AI 2: Gemini (Auto)

Эхний ажиллуулалт: `4 failed, 58 passed` (`results/pytest-ai2-first.txt`). Давталтын дараа нэмэлт тестүүд дээр дахиад 3 улаан гарсан (`results/pytest-ai2-iter.txt`: `3 failed, 84 passed, 2 xfailed`).

| Тест | Алдааны мөр | Аль нь буруу | Юу хийсэн |
|---|---|---|---|
| `test_gpa_valid[scores2-2.4]` | `assert 2.0 == 2.4` | AI: A,B,C,D,F = (4+3+2+1+0)/5 = 2.0 | Хүлээлтийг 2.0 болгож зассан |
| `test_gpa_valid[scores5-2.5]` | `assert 1.5 == 2.5` | AI: C,D = (2+1)/2 = 1.5 | Хүлээлтийг 1.5 болгож зассан |
| `test_total_score_out_of_range_raises[5-41-5-5-15]` | `DID NOT RAISE <class 'ValueError'>` | Код: спек лаб 0-40 | `xfail(strict=True)`, устгаагүй |
| `test_total_score_out_of_range_raises[5-50-5-5-15]` | `DID NOT RAISE <class 'ValueError'>` | Код: спек лаб 0-40 | `xfail(strict=True)`, устгаагүй |
| `test_extra_gpa_all_grade_boundaries[scores0-2.5]` | `assert 2.0 == 2.5` | AI: 20/10 = 2.0 | Хүлээлтийг 2.0 болгож зассан |
| `test_extra_gpa_all_grade_boundaries[scores1-2.0]` | `assert 1.5 == 2.0` | AI: 12/8 = 1.5 | Хүлээлтийг 1.5 болгож зассан |
| `test_extra_total_score_float_boundaries_raise[5-40.01-5-5-15]` | `DID NOT RAISE <class 'ValueError'>` | Код: спек лаб 0-40 | `xfail(strict=True)`, устгаагүй |

| | Тест | Line % | Branch % |
|---|---|---|---|
| Давталтын өмнө (`cov-ai2-before.json`) | 60 passed, 2 xfailed | 39/39 = 100.0% | 30/30 = 100.0% |
| Давталтын дараа (`cov-ai2-after.json`) | 86 passed, 3 xfailed | 39/39 = 100.0% | 30/30 = 100.0% |

Gemini ч мөн нуугдсан алдааг эхний удаад олсон, бүр лаб талбарт гурван өөр утга (41, 50, 40.01) ашигласан. Гэхдээ голч тооцоолохдоо 4 удаа алдсан. Үсгийн дүнг зөв гаргаж чадсан ч нийлбэрийг хуваахдаа буруу тоо бичсэн. Энэ нь AI-ийн тестийг шалгалгүйгээр шууд хүлээн авч болохгүйг харуулж байна. Улаан тест бүрийг спектэй тулгаж үзэхгүй бол AI-ийн алдааг кодын алдаа гэж андуурах амархан.

## Харьцуулалт

Тоонууд `python covpct.py results/<файл>.json`-аас, AI-уудынх давталтын дараах файлаас.

| Арга | Line % | Branch % | Нуугдсан алдааг олсон уу? |
|---|---|---|---|
| Pynguin | 39/39 = 100.0% (`cov-pynguin.json`) | 30/30 = 100.0% | Үгүй |
| Hypothesis | 38/39 = 97.4% (`cov-hypothesis.json`) | 29/30 = 96.7% | Тийм, `lab=41.0` |
| AI 1 (ChatGPT, 6 Luna) | 39/39 = 100.0% (`cov-ai1-after.json`) | 30/30 = 100.0% | Тийм, `lab=40.01` ба `lab=50` |
| AI 2 (Gemini, Auto) | 39/39 = 100.0% (`cov-ai2-after.json`) | 30/30 = 100.0% | Тийм, `lab=41`, `50`, `40.01` |

Бүх багцыг хамтад нь ажиллуулахад: `183 passed, 7 xfailed`.

## Дүгнэлт

Pynguin богино хугацаанд 100% хамралттай тест гаргаж өгсөн ч спецификацийг мэдэхгүй учраас алдааг олоогүй, одоо байгаа кодын гаралтыг л тэмдэглэсэн. Тиймээс Pynguin нь кодыг өөрчлөхдөө юу эвдэрснийг мэдэх regression тестэд илүү тохиромжтой юм байна. Hypothesis-ийн хамралт хамгийн бага (97.4% / 96.7%) гарсан ч алдааг олсон, учир нь би спецээс шинж чанар бичиж, оролтыг талбар бүрээр мужийн гадна үүсгэсэн. Гэхдээ эхлээд «буцаах утга 0-100» гэсэн шинжийг хүчинтэй оролтоор л шалгахад ногоон гарсан, тэгэхээр Hypothesis-ийн үр дүн шинж чанараа хэр сайн бичсэнээс их шалтгаална. Хоёр AI хоёулаа спек өгсөн үед алдааг эхний удаад олсон, учир нь тэд «лаб 0-40» гэдгийг уншаад заагийн гаднах утгыг шалгасан. Харин Gemini голчийг дөрвөн удаа буруу тооцсон тул AI-ийн тестийг улаан болгоныг нь спектэй тулгаж, AI буруу юу эсвэл код буруу юу гэдгийг өөрөө шийдэх шаардлагатай. Энэ лабаас хамгийн тод харагдсан зүйл бол хамралт өндөр байх нь алдаа олдоно гэсэн үг биш. Pynguin 100% хамралттай байж алдаагүй гэж үзсэн бол Hypothesis 97.4%-тай байж алдааг олсон. Лекц 9, 11-д үзсэнчлэн хамралт нь кодыг ажиллуулсан эсэхийг л хэмждэг, тестийн oracle буюу хүлээгдэх утга зөв эсэхийг хэмждэггүй. Тиймээс би жижиг, спек нь тодорхой модульд Hypothesis-ийг, хуучин кодыг өөрчлөхийн өмнө Pynguin-ийг, шинэ модульд хурдан тест бичихэд AI-ийг ашиглах боловч AI-ийн тестийг заавал спектэй тулгаж шалгана.
