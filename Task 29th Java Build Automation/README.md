# ПЗ №29. Автоматизация сборки Java-проекта

Для GitHub Actions использован модуль резерва Dream Sneakers из ИС-28. Maven собирает исполняемый JAR, JUnit 5 проверяет статус резерва и ввод размера.

## Локальная сборка

В папке Solution выполни команды с JDK 17 или новее:

~~~powershell
mvn --batch-mode clean verify
java -jar target/dream-sneakers-reservation.jar
~~~

Ожидается три успешных теста и строка Reserved: true.

## GitHub Actions

Папка Solution опубликована как корень отдельного приватного репозитория. Workflow запускается при push и pull request, проверяет проект и загружает JAR как артефакт.

| Прогон | Результат |
| --- | --- |
| [Исходная сборка](https://github.com/igorxmel/dream-sneakers-ci-is29/actions/runs/48033019261) | Все тесты прошли, JAR загружен. |
| [Намеренная ошибка](https://github.com/igorxmel/dream-sneakers-ci-is29/actions/runs/48033021699) | Тест ожидал 43 вместо 42, упаковка и выгрузка пропущены. |
| [Исправленная сборка](https://github.com/igorxmel/dream-sneakers-ci-is29/actions/runs/48033036886) | Тест исправлен, JAR собран и проверен. |

[Методичка](Task.docx) · [Отчёт](Solution/ПЗ-29.docx)
