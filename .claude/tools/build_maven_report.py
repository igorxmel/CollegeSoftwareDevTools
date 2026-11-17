"""Собрать отчёт по ПЗ № 24 (Maven) в .docx и README.md задания.

Листинги читаются из файлов решения, поэтому отчёт не может разойтись с кодом.
Результаты команд в таблицах получены запуском Maven на этих же проектах.

Usage:
    python .claude/tools/build_maven_report.py
"""

from pathlib import Path

import report_base as rb

TASK = Path(__file__).resolve().parents[2] / "Task 24th Maven Dependencies"
SOLUTION = TASK / "Solution"
CALC = SOLUTION / "CalculatorApp"
JSON_APP = SOLUTION / "ProductJsonApp"
OUT = SOLUTION / "ПЗ-24_Maven.docx"
README = TASK / "README.md"

NUMBER = 24
TITLE = "Управление зависимостями и сборка проекта с помощью Maven"
TOPIC = f"Тема: {TITLE}"

INTRO = (
    "Два Maven-проекта на Java. CalculatorApp делает калькулятор с четырьмя операциями, "
    "подключает JUnit 5, запускает тесты и собирает jar. ProductJsonApp подключает две "
    "библиотеки, Jackson и JUnit 5, читает каталог кроссовок Dream Sneakers из JSON и "
    "собирается в запускаемый jar."
)

GOAL = (
    "Изучить возможности системы автоматизации сборки Maven, научиться подключать внешние "
    "библиотеки, управлять зависимостями проекта и выполнять основные операции сборки "
    "средствами инструментальной среды разработки."
)

TASKS = [
    "Создать Maven-проект, изучить структуру и назначение основных каталогов, создать "
    "класс Calculator с четырьмя математическими операциями.",
    "Добавить в проект зависимость JUnit 5 через pom.xml, обновить зависимости и "
    "убедиться, что библиотека доступна в тестовых классах.",
    "Создать тестовый класс CalculatorTest не менее чем с четырьмя тестами, запустить "
    "их через Maven и изучить результаты.",
    "Выполнить команды mvn clean, mvn compile и mvn package, изучить назначение каждой и "
    "найти созданный JAR-файл в каталоге target.",
    "Создать небольшой Java-проект с двумя внешними библиотеками (JUnit 5 и Jackson), "
    "реализовать небольшой функционал на них, выполнить сборку и проверить работу.",
]

THEORY = [
    "Maven это инструмент автоматизации сборки Java-проектов. Он задаёт структуру "
    "проекта, подключает сторонние библиотеки, компилирует исходный код, запускает "
    "тесты и собирает готовый пакет.",

    "Главный файл настроек это pom.xml. В нём указаны название и версия проекта, "
    "зависимости и параметры сборки. Библиотека описывается тремя полями: groupId это "
    "организация или группа, выпустившая библиотеку, artifactId название самой "
    "библиотеки, version её версия. По этим трём значениям Maven находит нужный jar в "
    "центральном репозитории и скачивает его в локальный.",

    "Сборка делится на фазы, и каждая следующая включает предыдущие. Команда mvn clean "
    "удаляет результаты прошлой сборки, mvn compile компилирует код, mvn test запускает "
    "тесты, mvn package собирает jar, mvn install кладёт собранный проект в локальный "
    "репозиторий Maven.",
]

STRUCTURE = [
    "Оба проекта имеют стандартную структуру Maven. Исходный код приложения лежит в "
    "src/main/java, ресурсы в src/main/resources, тесты в src/test/java, настройки в "
    "pom.xml. Результат сборки Maven складывает в каталог target.",
]

TREE = """Solution/
    CalculatorApp/                         задания 1-4
        pom.xml
        src/main/java/ru/college/calculator/Calculator.java
        src/test/java/ru/college/calculator/CalculatorTest.java
    ProductJsonApp/                        задание 5
        pom.xml
        src/main/java/ru/college/catalog/Product.java
        src/main/java/ru/college/catalog/CatalogService.java
        src/main/java/ru/college/catalog/Main.java
        src/main/resources/products.json
        src/test/java/ru/college/catalog/CatalogServiceTest.java
    ПЗ-24_Maven.docx"""

RUN_STEPS = [
    ("Нужны JDK 21 или новее и Maven. Перейти в первый проект:", "cd Solution/CalculatorApp"),
    ("Запустить тесты:", "mvn clean test"),
    ("Собрать jar, он появится в target:", "mvn package"),
    ("Перейти ко второму проекту, собрать его и запустить jar:",
     "cd ../ProductJsonApp"),
    ("", "mvn clean package"),
    ("", "java -jar target/ProductJsonApp-1.0.jar"),
]
RUN_AFTER = (
    "Maven скачает JUnit и Jackson из центрального репозитория при первой сборке, "
    "поэтому нужен интернет. Каталог target в репозиторий не попадает."
)

T1_NOTE = (
    "Проект CalculatorApp имеет структуру из методички: src/main/java для кода, "
    "src/test/java для тестов, в корне pom.xml. В pom.xml заданы groupId ru.college, "
    "artifactId CalculatorApp, версия 1.0-SNAPSHOT, описание проекта и версия Java 21 "
    "через maven.compiler.release. Класс Calculator содержит методы add, subtract, "
    "multiply и divide, деление на ноль отклоняется исключением."
)

DEPS_HEADER = ["Библиотека", "groupId", "artifactId", "Версия", "Область"]
T2_ROWS = [
    ["JUnit 5", "org.junit.jupiter", "junit-jupiter", "5.14.4", "test"],
]
T2_NOTE = (
    "Зависимость добавлена в раздел dependencies файла pom.xml. Область test значит, "
    "что библиотека нужна только при тестировании и в собранный jar не попадает. После "
    "добавления Maven скачал JUnit в локальный репозиторий, и импорт org.junit.jupiter "
    "в тестовом классе заработал."
)

T3_NOTE = (
    "Тестовый класс CalculatorTest лежит в src/test/java и содержит шесть тестов: по "
    "одному на каждую операцию, на деление на ноль и на остаток от деления, который "
    "добавлен позже в задании 4. Перед каждым тестом метод с @BeforeEach создаёт новый "
    "Calculator. Ошибочное деление проверяется через assertThrows."
)

CMD_HEADER = ["Команда", "Что делает", "Результат"]
CMD_ROWS = [
    ["mvn clean", "удаляет каталог target с прошлой сборкой",
     "BUILD SUCCESS, каталога target нет"],
    ["mvn compile", "компилирует src/main/java в target/classes",
     "Compiling 1 source file, BUILD SUCCESS, появился target/classes"],
    ["mvn test", "компилирует код и тесты и запускает тесты",
     "Tests run: 5, Failures: 0, Errors: 0, BUILD SUCCESS"],
    ["mvn package", "запускает тесты и собирает jar",
     "BUILD SUCCESS, файл target/CalculatorApp-1.0-SNAPSHOT.jar"],
]
T4_NOTE = (
    "Команды выполнены по очереди на проекте CalculatorApp. Каждая следующая фаза "
    "включает предыдущие: mvn package сам компилирует код и запускает тесты, поэтому "
    "при падении теста jar не собирается."
)
T4_CHANGE = (
    "В конце задания код изменён: в Calculator добавлен метод remainder и тест к нему. "
    "После повторного mvn clean package Maven заново скомпилировал класс и тесты, запустил "
    "уже шесть тестов вместо пяти, и jar пересобрался. Значит, Maven учитывает "
    "изменения в исходном коде."
)

T5_NOTE = (
    "Проект ProductJsonApp работает с каталогом Dream Sneakers: те же шесть моделей, что "
    "в каталоге лендинга из работ по веб-программированию. Каталог лежит в "
    "src/main/resources/products.json. Две внешние библиотеки подключены через pom.xml."
)
T5_ROWS = [
    ["Jackson Databind", "com.fasterxml.jackson.core", "jackson-databind", "2.23.0",
     "compile"],
    ["JUnit 5", "org.junit.jupiter", "junit-jupiter", "5.14.4", "test"],
]
T5_JACKSON = (
    "Jackson читает JSON в список записей Product и пишет его обратно. Класс "
    "CatalogService умеет разобрать JSON, отфильтровать модели в наличии и по "
    "категории, посчитать сумму цен и записать список в JSON. Main читает каталог из "
    "ресурсов и печатает статистику."
)
T5_BUILD = (
    "Для запуска jar в pom.xml добавлены два плагина. maven-jar-plugin прописывает в "
    "манифест главный класс и путь к библиотекам lib/, maven-dependency-plugin при "
    "package копирует Jackson в target/lib. После mvn clean package шесть тестов "
    "проходят, а jar запускается командой java -jar."
)
T5_RESULT_HEADER = ["Проверка", "Результат"]
T5_RESULT_ROWS = [
    ["mvn clean package", "Tests run: 6, Failures: 0, BUILD SUCCESS"],
    ["java -jar target/ProductJsonApp-1.0.jar",
     "Models: 6\nIn stock: 5\nTotal price of models in stock: 40330\nRunning models: 2\nи JSON "
     "пяти моделей в наличии"],
]

QUESTIONS = [
    ("Что такое Maven и для чего он используется?",
     "Инструмент автоматизации сборки Java-проектов. Он задаёт структуру проекта, "
     "подключает библиотеки, компилирует код, запускает тесты и собирает пакет."),
    ("Для чего предназначен файл pom.xml?",
     "Это описание проекта: имя, версия, зависимости и настройки сборки. Maven "
     "работает по нему и больше ничего не требует."),
    ("Что такое зависимость проекта?",
     "Внешняя библиотека, которая нужна проекту. Её описывают в pom.xml, и Maven сам "
     "скачивает её и все библиотеки, от которых зависит она."),
    ("Что обозначают GroupId, ArtifactId и Version?",
     "GroupId это организация или группа, выпустившая библиотеку, ArtifactId название "
     "библиотеки, Version её версия. Вместе они однозначно определяют jar в репозитории."),
    ("Для чего используется команда mvn clean?",
     "Она удаляет каталог target, то есть результаты прошлой сборки, чтобы новая шла с "
     "чистого листа."),
    ("Чем отличаются команды compile, test и package?",
     "compile только компилирует исходный код. test дополнительно компилирует и "
     "запускает тесты. package выполняет всё это и собирает jar, при упавших тестах "
     "сборка останавливается."),
    ("Где хранятся результаты сборки проекта?",
     "В каталоге target в корне проекта: классы в target/classes, отчёты тестов в "
     "target/surefire-reports, jar прямо в target."),
    ("Какие преимущества дает автоматизация сборки?",
     "Одинаковая сборка у всех разработчиков, автоматическая загрузка библиотек нужных "
     "версий, запуск тестов при каждой сборке и меньше ручных ошибок."),
]

ANSWERS_NOTE = "Ответы на контрольные вопросы методички."

CONCLUSION = [
    "В ходе работы изучена система сборки Maven: создан проект со стандартной "
    "структурой, описана зависимость JUnit 5 в pom.xml, написаны тесты и выполнены "
    "команды mvn clean, compile, test и package. Найден собранный jar в каталоге target, "
    "а после изменения кода повторная сборка показала, что Maven учитывает правки.",

    "Во втором проекте подключены две библиотеки, Jackson и JUnit 5. Область зависимости "
    "test оставила JUnit вне итогового jar, а плагины сборки позволили запускать jar "
    "вместе с Jackson командой java -jar. Главное, что стоит учитывать: версию "
    "библиотеки лучше указывать явно и проверять на актуальность.",
]


def md_table(header, rows):
    lines = ["| " + " | ".join(header) + " |", "| " + " | ".join("---" for _ in header) + " |"]
    lines += ["| " + " | ".join(c.replace("\n", " ") for c in row) + " |" for row in rows]
    return "\n".join(lines)


def build():
    doc = rb.new_document()
    rb.title_page(doc, NUMBER, TOPIC)

    rb.heading(doc, "1", "Цель работы")
    rb.para(doc, GOAL)

    rb.heading(doc, "2", "Задание")
    for i, text in enumerate(TASKS, start=1):
        rb.para(doc, f"{i}. {text}")

    rb.heading(doc, "3", "Краткие теоретические сведения")
    for text in THEORY:
        rb.para(doc, text)

    rb.heading(doc, "4", "Ход работы")
    rb.subheading(doc, "4.1", "Структура решения")
    for text in STRUCTURE:
        rb.para(doc, text)
    rb.blank(doc)
    rb.code(doc, TREE)
    rb.blank(doc)

    rb.subheading(doc, "4.2", "Задание 1. Создание Maven-проекта")
    rb.para(doc, T1_NOTE)
    rb.blank(doc)
    rb.listing(doc, CALC / "src/main/java/ru/college/calculator/Calculator.java",
               "Листинг файла Calculator.java:")

    rb.subheading(doc, "4.3", "Задание 2. Подключение внешней библиотеки")
    rb.para(doc, T2_NOTE)
    rb.blank(doc)
    rb.caption(doc, "Таблица 1 - Зависимость проекта CalculatorApp")
    rb.table(doc, DEPS_HEADER, T2_ROWS, [2.6, 3.6, 3.6, 2.2, 4.0])
    rb.blank(doc)
    rb.listing(doc, CALC / "pom.xml", "Листинг файла pom.xml:")

    rb.subheading(doc, "4.4", "Задание 3. Автоматизация тестирования")
    rb.para(doc, T3_NOTE)
    rb.blank(doc)
    rb.listing(doc, CALC / "src/test/java/ru/college/calculator/CalculatorTest.java",
               "Листинг файла CalculatorTest.java:")

    rb.subheading(doc, "4.5", "Задание 4. Сборка проекта")
    rb.para(doc, T4_NOTE)
    rb.blank(doc)
    rb.caption(doc, "Таблица 2 - Команды Maven и их результат")
    rb.table(doc, CMD_HEADER, CMD_ROWS, [3.0, 6.0, 7.0])
    rb.blank(doc)
    rb.para(doc, T4_CHANGE)

    rb.subheading(doc, "4.6", "Задание 5. Проект с двумя библиотеками")
    rb.para(doc, T5_NOTE)
    rb.blank(doc)
    rb.caption(doc, "Таблица 3 - Зависимости проекта ProductJsonApp")
    rb.table(doc, DEPS_HEADER, T5_ROWS, [2.6, 3.6, 3.6, 2.2, 4.0])
    rb.blank(doc)
    rb.para(doc, T5_JACKSON)
    rb.blank(doc)
    rb.listing(doc, JSON_APP / "pom.xml", "Листинг файла pom.xml:")
    rb.listing(doc, JSON_APP / "src/main/java/ru/college/catalog/CatalogService.java",
               "Листинг файла CatalogService.java:")
    rb.listing(doc, JSON_APP / "src/main/java/ru/college/catalog/Main.java",
               "Листинг файла Main.java:")
    rb.listing(doc, JSON_APP / "src/test/java/ru/college/catalog/CatalogServiceTest.java",
               "Листинг файла CatalogServiceTest.java:")
    rb.para(doc, T5_BUILD)
    rb.blank(doc)
    rb.caption(doc, "Таблица 4 - Сборка и запуск ProductJsonApp")
    rb.table(doc, T5_RESULT_HEADER, T5_RESULT_ROWS, [6.0, 10.0])
    rb.blank(doc)

    rb.heading(doc, "5", "Ответы на контрольные вопросы")
    rb.para(doc, ANSWERS_NOTE)
    rb.blank(doc)
    for i, (question, answer) in enumerate(QUESTIONS, start=1):
        rb.para(doc, f"{i}. {question}")
        rb.para(doc, answer)
        rb.blank(doc)

    rb.heading(doc, "6", "Вывод")
    for text in CONCLUSION:
        rb.para(doc, text)

    rb.save(doc, OUT)


def build_readme():
    parts = [f"# ПЗ №{NUMBER}. {TITLE}", "", INTRO, ""]
    parts += ["## Содержание", "",
              "- [Описание решения](#описание-решения)",
              "- [Как запустить](#как-запустить)",
              "- [Разбор заданий](#разбор-заданий)",
              "- [Теоретическая часть](#теоретическая-часть)",
              "- [Ответы на вопросы](#ответы-на-вопросы)", ""]
    parts += ["## Описание решения", "", "```", TREE, "```", ""]
    parts += [t + "\n" for t in STRUCTURE]
    parts += ["## Как запустить", ""]
    for text, cmd in RUN_STEPS:
        if text:
            parts += [text, ""]
        parts += ["```", cmd, "```", ""]
    parts += [RUN_AFTER, ""]

    parts += ["## Разбор заданий", ""]
    parts += ["### Задание 1. Создание проекта", "", T1_NOTE, ""]
    parts += ["### Задание 2. Подключение JUnit 5", "", T2_NOTE, "",
              md_table(DEPS_HEADER, T2_ROWS), ""]
    parts += ["### Задание 3. Тесты", "", T3_NOTE, ""]
    parts += ["### Задание 4. Сборка", "", T4_NOTE, "", md_table(CMD_HEADER, CMD_ROWS), "",
              T4_CHANGE, ""]
    parts += ["### Задание 5. Две библиотеки", "", T5_NOTE, "", md_table(DEPS_HEADER, T5_ROWS), "",
              T5_JACKSON + "\n", T5_BUILD, "", md_table(T5_RESULT_HEADER, T5_RESULT_ROWS), ""]
    parts += ["## Теоретическая часть", ""]
    parts += [t + "\n" for t in THEORY]
    parts += ["## Ответы на вопросы", "", ANSWERS_NOTE, ""]
    for i, (q, a) in enumerate(QUESTIONS, start=1):
        parts += [f"**{i}. {q}**", "", a, ""]
    README.write_text("\n".join(parts).rstrip() + "\n", encoding="utf-8", newline="\n")
    print(f"saved: {README.name}")


if __name__ == "__main__":
    build()
    build_readme()
