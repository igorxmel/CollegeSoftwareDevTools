# ПЗ №27. Контейнеризация Java-приложения

Консольная программа Dream Sneakers считает стоимость двух пар и скидку 10%. Во второй версии добавлен расчёт суммы к оплате.

## Как повторить

Нужны JDK 17 или новее с доступными командами `javac` и `jar` и запущенный Docker Desktop. Из папки `Solution` выполни в PowerShell:

~~~powershell
$stage = Join-Path $env:TEMP ('is27-' + [guid]::NewGuid().ToString('N'))
$image = 'dream-sneakers-is27:local'
foreach ($version in 'before', 'after') {
    $context = Join-Path $stage $version
    $classes = Join-Path $context 'classes'
    $container = 'is27-' + $version + '-' + (Split-Path $stage -Leaf)
    New-Item -ItemType Directory -Path $classes -Force | Out-Null
    Copy-Item Dockerfile $context
    javac --release 17 -d $classes "$version/Main.java"
    if ($LASTEXITCODE) { throw 'Ошибка компиляции' }
    jar --create --file "$context/app.jar" --main-class Main -C $classes .
    if ($LASTEXITCODE) { throw 'Ошибка сборки JAR' }
    docker build -t $image $context
    if ($LASTEXITCODE) { throw 'Ошибка сборки образа' }
    docker image ls $image
    docker run --name $container $image
    if ($LASTEXITCODE) { throw 'Ошибка запуска контейнера' }
    docker ps -a --filter "name=$container"
    docker logs $container
    docker rm $container
}
~~~

В обоих запусках сумма до скидки составляет 12 980 ₽, скидка составляет 1 298 ₽. Во втором запуске появляется строка `Payable: 11682.00 RUB`. Статус контейнера после выполнения программы — `Exited (0)`.

[Методичка](Task.docx) · [Отчёт](Solution/ПЗ-27.docx)
