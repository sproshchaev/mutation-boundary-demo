# mutation-boundary-demo

[![Check experiment](https://github.com/sproshchaev/mutation-boundary-demo/actions/workflows/check.yml/badge.svg)](https://github.com/sproshchaev/mutation-boundary-demo/actions/workflows/check.yml)
[![MIT](https://img.shields.io/badge/License-MIT-blue)](LICENSE)

**Сергей Прощаев**

[![Website](https://img.shields.io/badge/prosoft.pages.dev-blue?logo=googlechrome&logoColor=white)](https://prosoft.pages.dev)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-sproshchaev-0A66C2)](https://www.linkedin.com/in/sproshchaev/)
[![Habr](https://img.shields.io/badge/Habr-sproshchaev-65A3BE?logo=habr&logoColor=white)](https://habr.com/ru/users/sproshchaev/)

---

## 1. Что это

Демо к [статье о граничных условиях в тестах](https://habr.com/ru/companies/otus/articles/1114348/). Сравниваем покрытие ветвей JaCoCo и результаты PIT для одного правила скидки до и после добавления теста на пороге.

## 2. Оглавление

- [Что внутри](#3-что-внутри)
- [Требования](#4-требования)
- [Быстрый старт](#5-быстрый-старт)
- [Использование](#6-использование)
- [Ограничения](#7-ограничения)
- [Лицензия](#8-лицензия)
- [Полезные ссылки](#9-полезные-ссылки)

## 3. Что внутри

- `DiscountPolicy.java` содержит правило скидки от 1 000 рублей включительно.
- `DiscountPolicyTest.java` проверяет 999 и 1 001 рубль. `DiscountPolicyBoundaryTest.java` добавляет проверку 1 000 рублей.
- `report.py` читает три вида XML и сравнивает сводку с `expected.txt`.

## 4. Требования

JDK 21, Maven 3.9 и Python 3. Maven должен иметь доступ к зависимостям при первом запуске.

## 5. Быстрый старт

Из корня клона:

```bash
./run.sh
```

## 6. Использование

| Прогон | Тесты JUnit | Ветви JaCoCo | Граничная мутация PIT | Инверсия условия PIT |
| --- | ---: | ---: | --- | --- |
| Два теста по сторонам порога | 2 | 2/2 | `SURVIVED` | `KILLED` |
| Добавлен тест ровно на пороге | 3 | 2/2 | `KILLED` | `KILLED` |

Отчеты лежат в `target/before` и `target/after`. В каждой папке доступны `surefire-reports`, `site/jacoco/jacoco.xml` и `pit-reports/mutations.xml`. Код завершения 1 означает, что сводка разошлась с эталоном.

## 7. Ограничения

PIT настроен на два оператора для одного условия. Число обнаруженных мутаций описывает этот пример и выбранные операторы. Сумма заказа в стенде выражена в целых рублях.

## 8. Лицензия

[MIT](LICENSE).

## 9. Полезные ссылки

- [Статья на Хабре](https://habr.com/ru/companies/otus/articles/1114348/)
- [Операторы мутаций PIT](https://pitest.org/quickstart/mutators/)
- [Счетчики JaCoCo](https://www.jacoco.org/jacoco/trunk/doc/counters.html)
