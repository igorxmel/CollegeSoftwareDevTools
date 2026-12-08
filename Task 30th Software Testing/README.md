# ПЗ №30. Тестирование и документирование результатов

Проверен консольный модуль резерва Dream Sneakers из ИС-28. Сравнение проведено для `before` и `after`. В отчёте есть 10 сценариев, 5 подробных тест-кейсов, баг-репорт о статусе резерва, таблица итераций и результат автотеста.

Для воспроизведения автотеста из папки `Solution` нужны Java и javac версии 17 или новее. Выполни в PowerShell:

~~~powershell
$src = '../../Task 28th Static Code Analysis/Solution/after/src/main/java'
$out = Join-Path $env:TEMP ('is30-classes-' + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $out | Out-Null
$files = Get-ChildItem -LiteralPath $src -Recurse -Filter '*.java' |
    ForEach-Object FullName
javac --release 17 -d $out $files
if ($LASTEXITCODE) { throw 'Java compilation failed' }
java ReservationSmokeTest.java $out
~~~

Ожидаемый результат — `TC-06 PASS: Reserved: true`.

[Методичка](Task.docx) · [Отчёт](Solution/ПЗ-30.docx)
