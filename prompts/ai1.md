# AI 1: ChatGPT (Codex, macOS desktop app)

- Загвар: 6 Luna (High) — апп-ын загвар сонгогч дээр харагдсан нэр
- Огноо: 2026-12-10

## Prompt 1

Энэ Python модульд орчин үеийн pytest тестүүд бич. Зааг утгууд (boundary values),
алдааны замууд (ValueError), @pytest.mark.parametrize ашигла. Спецификаци нь
модулийн толгойн docstring-д бий — хүлээгдэх үр дүнг кодоос биш СПЕЦИФИКАЦИАС гарга.
Нэг файл: test_calc.py. Зөвхөн `import calc` ашигла.

Хариулт: Codex ажлын хавтсаас calc.py олдсонгүй гээд тест бичээгүй (би кодыг хавсаргаагүй байсан).

## Prompt 2

calc.py-гийн код доор. test_calc.py бич, нэг Python кодын блокоор хариул.
(calc.py-гийн бүтэн кодыг хавсаргасан)

Хариулт → tests_ai1/test_calc.py (9 тест функц, parametrize-тай 51 тохиолдол).

## Prompt 3 — хамралтын давталт

Coverage 100%, term-missing-ийн Missing багана хоосон. Гэхдээ спецификацийн аль заагийг
хангалттай шалгаагүй байна вэ? Нэмэлт тест бич. Зөвхөн ШИНЭ тест функцүүдийг бич, import
болон өмнөх тестүүдийг давтахгүй. Функцийн нэр бүр test_extra_ гэж эхэлнэ. Нэг Python
кодын блокоор хариул.

Хариулт → test_extra_scholarship_just_below_gpa_cutoffs, test_extra_total_score_rejects_lab_above_specified_maximum
