# AI 2: Google Gemini (gemini.google.com)

- Загвар: Auto (Gemini-ийн загвар сонгогч дээр "Auto" гэж сонгогдсон байсан)
- Огноо: 2026-12-10

## Prompt 1

Энэ Python модульд орчин үеийн pytest тестүүд бич. Зааг утгууд (boundary values),
алдааны замууд (ValueError), @pytest.mark.parametrize ашигла. Спецификаци нь
модулийн толгойн docstring-д бий — хүлээгдэх үр дүнг кодоос биш СПЕЦИФИКАЦИАС гарга.
Нэг файл: test_calc.py. Зөвхөн `import calc` ашигла. Нэг Python кодын блокоор хариул.
(calc.py-гийн бүтэн кодыг хавсаргасан)

Хариулт → tests_ai2/test_calc.py (8 тест функц, parametrize-тай 62 тохиолдол).

## Prompt 2 — хамралтын давталт

Coverage 100%, term-missing-ийн Missing багана хоосон. Гэхдээ спецификацийн аль заагийг
хангалттай шалгаагүй байна вэ? Нэмэлт тест бич. Зөвхөн ШИНЭ тест функцүүдийг бич, import
болон өмнөх тестүүдийг давтахгүй. Функцийн нэр бүр test_extra_ гэж эхэлнэ. Нэг Python
кодын блокоор хариул.

Хариулт → test_extra_scholarship_credit_and_gpa_combinations, test_extra_total_score_float_boundaries_raise,
test_extra_total_score_fractional_bounds, test_extra_gpa_all_grade_boundaries
