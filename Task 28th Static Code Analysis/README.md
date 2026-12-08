# ПЗ №28. Анализ качества исходного кода

Для проверки использован учебный модуль резерва Dream Sneakers. Исходная версия с учебными ошибками находится в `Solution/before`, исправленная в `Solution/after`. Обе папки можно открыть в IntelliJ IDEA как отдельные Maven-проекты.

## Проверка

Нужны JDK 17 или новее и [Checkstyle 10.26.1](https://github.com/checkstyle/checkstyle/releases/tag/checkstyle-10.26.1). В PowerShell из папки `Solution` запусти блок целиком. Если путь в переменной $jar пустой или неправильный, PowerShell попросит ввести путь к скачанному JAR. Checkstyle сохраняет результаты в XML, а PowerShell читает их как UTF-8. Настройки кодовой страницы менять не нужно.

~~~powershell
if (!(Test-Path -LiteralPath '.\checkstyle.xml' -PathType Leaf)) {
    throw 'Open the Solution folder for Task 28 first.'
}
$jar = Get-Variable -Name jar -ValueOnly -ErrorAction SilentlyContinue
if (!$jar -or !(Test-Path -LiteralPath $jar -PathType Leaf)) {
    $jar = (Read-Host 'Enter the full path to checkstyle-10.26.1-all.jar').Trim().Trim('"')
}
if (!$jar -or !(Test-Path -LiteralPath $jar -PathType Leaf)) {
    throw "Checkstyle JAR not found: $jar"
}
$jar = (Resolve-Path -LiteralPath $jar).Path
$report = [IO.Path]::GetTempFileName()
try {
    foreach ($version in 'before', 'after') {
        Clear-Content -LiteralPath $report
        $diagnostics = & {
            $ErrorActionPreference = 'Continue'
            $PSNativeCommandUseErrorActionPreference = $false
            java -jar $jar -c checkstyle.xml -f xml -o $report "$version/src/main/java" 2>&1
        }
        $code = $LASTEXITCODE
        [xml]$audit = Get-Content -LiteralPath $report -Raw -Encoding UTF8
        if ($audit.DocumentElement.LocalName -ne 'checkstyle') {
            throw "Checkstyle failed (exit $code): $($diagnostics -join [Environment]::NewLine)"
        }

        $findings = @($audit.SelectNodes('/checkstyle/file/error'))
        if ($code -ne [Math]::Min($findings.Count, 255)) {
            throw "Unexpected Checkstyle exit code: $code."
        }
        foreach ($finding in $findings) {
            $file = [IO.Path]::GetFileName($finding.ParentNode.GetAttribute('name'))
            '{0}:{1}:{2}  {3}' -f $file, $finding.line, $finding.column, $finding.message
        }
        '{0}: {1}' -f $version, $findings.Count
    }
} finally {
    Remove-Item -LiteralPath $report
}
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
