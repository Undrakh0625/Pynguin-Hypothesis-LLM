# Лаборатори №13: Автомат тест үүсгэлт — Pynguin, Hypothesis, LLM (F.CSA313)

- **Овог, нэр:** Э.Ундрах
- **Оюутны код:** B252270135

## Орчны мэдээлэл

### `python3 --version`
```text
Python 3.12.16
```

### `pip freeze | grep -iE "pynguin|hypothesis|pytest|mutmut"`
```text
hypothesis==6.170.36
mutmut==3.10.0
pynguin==0.48.0
pytest==8.4.2
pytest-cov==7.1.0
```

---

## Хэсэг A: Pynguin — хайлтад суурилсан үүсгэлт

Ажиллуулалт: `pynguin --project-path . --module-name calc --output-path tests_pynguin --maximum-search-time 60 -v` (лог: `results/pynguin-run.txt`).

| Үзүүлэлт | Утга | Эх файл |
|---|---|---|
| Үүссэн тест | 29 (`28 passed, 1 xfailed`) | `results/pytest-pynguin.txt` |
| Line % | 39/39 = 100.0% | `python covpct.py results/cov-pynguin.json` |
| Branch % | 30/30 = 100.0% | `python covpct.py results/cov-pynguin.json` |

### Үүссэн тестүүдийн ажиглалт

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

- **Assertion-ууд regression маягийн.** `test_5`, `test_17` нь функц тухайн оролтод юу буцааснаа л тэмдэглэсэн (`== "F"`, `== 1`). Pynguin спецификацийг уншдаггүй тул «ийм байх ёстой» биш, «одоо ийм байна» гэдгийг хадгалдаг. Код өөрчлөгдвөл эдгээр тест үүнийг барина, харин код анхнаасаа буруу байвал буруу утгыг «зөв» гэж хадгална.
- **Хүний бичсэн тестээс ялгаа:** хувьсагчийн нэр утгагүй (`var_19`, `var_40`), оролт санамсаргүй бөгөөд бодит амьдралд гарахгүй (`credits=2094.01`, `has_violation=()`, `exam=True`, `complex(...)`, `bytes`, `dict`), нэг тест дотор хамааралгүй функцуудыг хольсон (`test_17`: `scholarship`-ийн гаралтыг `total_score`-ийн оролт болгосон). Тестийн нэр (`test_0`…`test_28`) юуг шалгаж байгааг хэлдэггүй.
- **`ValueError` тестүүд зааг утгыг шалгадаггүй.** `test_4`-д алдаа нь `quiz1=50`-аас болж гарсан; бусад талбарын заагийг тусад нь шалгасан тест байхгүй. `pytest.raises(ValueError)` нь аль нөхцөлөөс алдаа гарсныг ялгадаггүй.

### `@pytest.mark.xfail(strict=True)` яагаад тавигдсан бэ

```python
@pytest.mark.xfail(strict=True)
def test_28():
    var_67 = False
    var_68 = calc_.scholarship(gpa_val=3.8, credits=var_67, has_violation=var_67)
    assert var_68 == 50
    var_69 = calc_.gpa
    calc_.letter_grade(score=var_69)
```

Pynguin `letter_grade`-д тоо биш, `calc_.gpa` **функцийг өөрийг нь** дамжуулсан. `score < 0` харьцуулалт функц ба тоон дээр `TypeError` өгдөг. Pynguin спецификацид байгаа `ValueError`-ээс өөр exception гарахад түүнийг хүлээгдээгүй зан төлөв гэж үзээд тестийг xfail болгодог. Энэ нь алдаа олсон гэсэн үг биш: оролт нь спецификацийн төрлөөс (тоо) гадуур тул `TypeError` гарах нь зөв.

### Pynguin нуугдсан алдааг олсон уу?

**Үгүй.** 29 тестийн дотроос `total_score`-ийн буцаах утгыг шалгасан ганц тест нь `test_17` бөгөөд түүний оролт бүгд спецификацийн мужид байгаа (нийлбэр 1). Бусад `total_score` тестүүд нь `ValueError`-ийг хүлээдэг бөгөөд хаа нэг талбар нь хэт том, сөрөг эсвэл буруу төрлийн утгатай. Иймд алдаатай зан төлөвийг «зөв» гэж assert хийж хадгалсан тест ч, алдааг илрүүлсэн тест ч алга. Pynguin-ий assertion нь одоогийн зан төлөвийг тэмдэглэдэг учраас «буруу» гэж хэлэх чадваргүй: түүнд oracle байхгүй.

Line болон Branch хамралт 100% гарсан ч алдаа олдоогүй. Энэ нь кодын бүх мөр, бүх салаа ажилласныг л харуулдаг, харин тэдгээр нь спецификацийн дагуу зөв ажилласныг батлахгүй. Хамралт нь «кодыг ажиллуулсан уу» гэсэн асуултад хариулдаг, «зөв үү» гэсэн асуултад хариулдаггүй.
