# ПЗ №28. Анализ качества исходного кода

Для проверки использован учебный модуль резерва Dream Sneakers. Исходная версия с учебными ошибками находится в `Solution/before`, исправленная в `Solution/after`. Обе папки можно открыть в IntelliJ IDEA как отдельные Maven-проекты.

## Проверка

Нужны JDK 17 или новее и [Checkstyle 10.26.1](https://github.com/checkstyle/checkstyle/releases/tag/checkstyle-10.26.1). В PowerShell из папки `Solution` укажи путь к скачанному JAR и запусти проверки.

~~~powershell
$jar = 'C:\Downloads\checkstyle-10.26.1-all.jar'
java -jar $jar -c checkstyle.xml before/src/main/java
java -jar $jar -c checkstyle.xml after/src/main/java
~~~

В первом запуске шесть замечаний, во втором ни одного. Для запуска исправленной программы:

~~~powershell
$out = Join-Path $env:TEMP 'college-is28-java'
$files = Get-ChildItem after/src/main/java -Recurse -Filter '*.java' | ForEach-Object FullName
javac --release 17 -encoding UTF-8 -d $out $files
java -cp $out sneakers.ReservationApp
java -cp $out sneakers.ReservationApp invalid
~~~

Обычный запуск подтверждает резерв и оставляет одну уникальную пару. С аргументом `invalid` выводится сообщение о том, что размер должен быть целым числом.

## SonarQube for IDE

Плагин устанавливается через **Settings → Plugins → Marketplace → SonarQube for IDE**. После открытия проекта можно запустить проверку через **SonarQube for IDE → Analyze with SonarQube for IDE** в контекстном меню папки проекта. Сравнение в отчёте выполнено с помощью Checkstyle.

[Методичка](Task.pdf) · [Отчёт](Solution/ПЗ-28.docx) · [До исправлений](Solution/before.png) · [После исправлений](Solution/after.png)
