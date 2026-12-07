
"""Build the Word report using the captured Checkstyle audit results."""
from pathlib import Path
import sys

from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.shared import Cm

import report_base as rb

TASK = "Task 28th Static Code Analysis"
TOPIC = "Анализ качества исходного кода с использованием инструментальных средств разработки"
ISSUES = (
    ("ReservationApp / импорты", "Оформление", "Импорт java.util.* скрывает список используемых классов.", "Явно импортировать List и HashSet."),
    ("ReservationApp.main", "Оформление", "Имя RequestedSize начинается с заглавной буквы.", "Переименовать в requestedSize."),
    ("ReservationService / импорты", "Читаемость", "Импорт Locale нигде не используется.", "Удалить импорт."),
    ("ReservationService.isReserved", "Ошибка", "Оператор == сравнивает ссылки на строки. Собранная из частей строка не распознаётся.", "Сравнить содержимое через equals()."),
    ("ReservationService.readSize", "Ошибка", "Пустой catch скрывает причину неверного ввода. Программа продолжает работу с размером −1.", "Передать ошибку с пояснением и обработать её в main."),
    ("Sneaker.equals", "Ошибка", "Если equals переопределён без hashCode, HashSet может сохранить два объекта с одним SKU.", "Вычислять hashCode по тому же SKU."),
)
QUESTIONS = (
    ("Чем статический анализ отличается от динамического?",
     "Статический анализ проверяет код без запуска программы. Динамический анализ выполняется во время работы программы и показывает её поведение на конкретных данных."),
    ("Для чего используются SonarLint и SonarQube?",
     "SonarLint, сейчас SonarQube for IDE, показывает замечания прямо в редакторе. SonarQube проверяет проект централизованно, например при сборке, и хранит общую историю результатов."),
    ("Что такое Code Smell?",
     "Это признак того, что код будет сложнее читать или менять. Например, повторяющуюся логику приходится исправлять в нескольких местах, поэтому легко пропустить одну копию."),
    ("Какие ошибки видно без запуска программы?",
     "Можно обнаружить сравнение строк через ==, пустую обработку исключения, неиспользуемые импорты и нарушение контракта equals и hashCode. Набор замечаний зависит от правил инструмента."),
    ("Зачем соблюдать стандарты оформления?",
     "Единые имена и структура упрощают чтение чужого кода. При проверке изменений легче сосредоточиться на логике программы."),
    ("Что такое технический долг и как анализ помогает его уменьшить?",
     "Технический долг состоит из недочётов, которые со временем усложняют исправления и развитие проекта. Повторный анализ позволяет находить такие места, исправлять их и проверять, что замечания исчезли."),
)


def screenshot(doc, source, caption):
    doc.add_picture(str(source), width=Cm(13.6))
    picture = doc.paragraphs[-1]
    picture.alignment = WD_ALIGN_PARAGRAPH.CENTER
    picture.paragraph_format.first_line_indent = Cm(0)
    picture.paragraph_format.keep_with_next = True
    p = rb.para(doc, caption, indent=Cm(0), align=WD_ALIGN_PARAGRAPH.CENTER)
    p.paragraph_format.keep_with_next = False


def build(solution):
    doc = rb.new_document()
    rb.title_page(doc, 28, TOPIC)
    rb.heading(doc, 1, "Цель работы")
    rb.para(doc, "Научиться проверять Java-код статическим анализатором, исправлять найденные проблемы и сравнивать результаты.")
    rb.heading(doc, 2, "Задание", new_page=False)
    rb.para(doc, "Подготовить небольшой проект, найти не менее пяти замечаний, исправить не менее трёх и повторить проверку с теми же правилами.")
    rb.heading(doc, 3, "Краткие теоретические сведения", new_page=False)
    rb.para(doc, "Статический анализ проверяет исходный код без запуска программы. Checkstyle сравнивает код с заданными правилами. SonarQube for IDE (SonarLint) используется для проверки непосредственно в IntelliJ IDEA.")
    rb.heading(doc, 4, "Ход работы", new_page=False)
    rb.subheading(doc, "4.1", "Проект и инструменты")
    rb.para(doc, "Для Dream Sneakers я сделал учебный модуль резерва. ReservationApp запускает проверку на примере двух моделей, ReservationService проверяет статус и читает размер, а Sneaker сравнивает модели по SKU. В папках before и after сохранены две версии проекта. Обе компилируются с javac --release 17.")
    rb.para(doc, "Для воспроизводимого сравнения использован Checkstyle 10.26.1. Обе версии проверены одним файлом checkstyle.xml с шестью правилами. Плагин SonarQube for IDE установлен в IntelliJ IDEA. Запуск анализа в IDEA остановился на стартовом экране, поэтому сравнение в отчёте выполнено с помощью Checkstyle.")
    rb.heading(doc, "4.2", "Первичная проверка")
    rb.para(doc, "Checkstyle проверил три файла и нашёл шесть замечаний. На рисунке показан результат проверки исходной версии.")
    screenshot(doc, solution / "before.png", "Рисунок 1 - Результат Checkstyle до исправлений")
    rb.subheading(doc, "4.3", "Разбор замечаний")
    table = rb.table(doc, ["Класс и метод", "Категория", "Проблема", "Исправление"], ISSUES, [3.9, 2.3, 5.1, 4.7])
    table.rows[0]._tr.get_or_add_trPr().append(OxmlElement("w:tblHeader"))
    for row in table.rows:
        row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
    rb.heading(doc, "4.4", "Исправления и повторная проверка")
    rb.para(doc, "Сработали правила читаемости, оформления и надёжности. Дублирование, безопасность и скорость в этот набор правил не входят. Для выводов по ним нужна отдельная проверка.")
    rb.para(doc, "Я заменил общий импорт на явные, убрал лишний импорт и поправил имя переменной. Затем исправил сравнение статуса, сделал сообщение о неверном размере и добавил hashCode по SKU. Повторный анализ тех же трёх файлов показал ноль замечаний.")
    screenshot(doc, solution / "after.png", "Рисунок 2 - Результат Checkstyle после исправлений")
    rb.para(doc, "При запуске до исправлений строка RESERVED давала Reserved: false, а HashSet сохранял две пары с одним SKU. После исправлений выводится Reserved: true и остаётся одна уникальная пара. При вводе invalid приложение выводит понятное сообщение и заканчивает работу.")
    rb.heading(doc, 5, "Ответы на контрольные вопросы", new_page=True)
    for index, (question, answer) in enumerate(QUESTIONS, 1):
        p = rb.para(doc, f"{index}. {question}")
        p.paragraph_format.keep_with_next = True
        p.paragraph_format.line_spacing = 1.15
        rb.para(doc, answer).paragraph_format.line_spacing = 1.15
    rb.heading(doc, 6, "Вывод", new_page=False)
    rb.para(doc, "Статический анализ помог найти три проблемы оформления и три проблемы надёжности. После исправлений количество замечаний Checkstyle уменьшилось с шести до нуля. Запуск программы подтвердил, что статус распознаётся, одинаковые пары не дублируются в множестве, а ошибочный ввод обрабатывается.")
    doc.save(solution / "ПЗ-28.docx")


if __name__ == "__main__":
    folder = Path(sys.argv[1]) if len(sys.argv) == 2 else Path(__file__).resolve().parents[2] / TASK / "Solution"
    build(folder)
