---
title: Diagram adat sorozatok kezelése prezentációkban PHP-ben
linktitle: Adatsorozat
type: docs
url: /hu/php-java/chart-series/
keywords:
- diagram sorozat
- sorozat átfedés
- sorozat szín
- sorozat név
- adatpont
- munkafüzet cella
- sorozat hézag
- negatív érték
- PowerPoint
- prezentáció
- PHP
- Aspose.Slides
description: "Tanulja meg, hogyan kezelje a diagram sorozatokat, adatpontokat, munkafüzet cellákat, formázást, átfedést, hézagméretet és negatív értékeket a prezentációkban PHP‑vel."
---
## **Áttekintés**

A diagram tárolhatja a megjelenített értékeit munkafüzet cellákban vagy közvetlenül numerikus literálként. A [ChartSeries](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/) egy kapcsolódó értékcsoportot képvisel, és minden [ChartDataPoint](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/) egy pontot jelent abban a sorozatban. A [ChartCategory](https://reference.aspose.com/slides/php-java/aspose.slides/chartcategory/) objektumok a sorozatok által megosztott címkéket vagy csoportosítási értékeket biztosítják. Az alapértelmezett adatokkal létrehozott diagramokban a sorozatnevek, kategóriák és pontértékek a diagram munkafüzetéből származó [ChartDataCell](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatacell/) objektumokat használják.

Egy tipikus kategória diagram esetén az alapértelmezett munkafüzet a 0. sort a sorozatnevekhez, a 0. oszlopot a kategórianévekhez, a maradék cellákat pedig a sorozatértékekhez használja. A [ChartDataWorkbook::getCell](https://reference.aspose.com/slides/php-java/aspose.slides/chartdataworkbook/#getCell) metódusnak átadott munkalap‑, sor‑ és oszlopindexek nulláral kezdődnek. Ez a felépítés hasznos, ha alapértelmezett adatokkal hoz létre diagramot, de nem szabad azt feltételezni, hogy minden meglévő diagram ezt a felépítést használja. Betöltött prezentáció esetén ellenőrizze a sorozatok, kategóriák és adatpontok által hivatkozott cellákat a munkafüzetértékek módosítása előtt.

A diagram beállításainak három különböző hatóköre van:

- Sorozat‑szintű beállítások, például a [ChartSeries::getFormat](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#getFormat), az adott sorozat összes pontjának alapértelmezett megjelenését határozzák meg.
- Adatpont‑szintű beállítások, például a [ChartDataPoint::getFormat](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/#getFormat), felülbírálják a sorozat megjelenését egy adott pontnál.
- Csoportbeállítások a kompatibilis sorozatokra vonatkoznak, amelyek ugyanahhoz a [ChartSeriesGroup](https://reference.aspose.com/slides/php-java/aspose.slides/chartseriesgroup/) tartoznak. A csoportot a [ChartSeries::getParentSeriesGroup](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#getParentSeriesGroup) metódussal érheti el, ha például átfedés vagy hézagméret beállítására van szükség.

Ha nincs kifejezett pont‑ vagy sorozat‑kitöltés megadva, a diagram stílusa és témája határozza meg az automatikus megjelenést. Ha mind a sorozat, mind a pont formázása jelen van, a pont formázása érvényesül az adott pontnál.

![diagram-sorozat-powerpoint](chart-series-powerpoint.png)

Egy csoportosított hengerdiagram esetén tekintse meg, hogy a [3D sorozattípus vagy oszlopalak módosítása](/slides/hu/php-java/3d-chart/#change-the-3d-series-type-and-bar-shape) hogyan befolyásolja az első sorozatot.

## **Sorozatértékek beállítása numerikus literálokkal**

Használjon numerikus literálokat, ha a sorozatértékek az alkalmazás adataiból vagy számításaiból származnak, és nincs szükség munkalap‑cellahivatkozásokra. Hívja meg a [setDataSourceTypeForValues](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapointcollection/#setDataSourceTypeForValues) metódust a [DataSourceType::DoubleLiterals](https://reference.aspose.com/slides/php-java/aspose.slides/datasourcetype/) értékkel, mielőtt minden pont [getValue](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/#getValue) eredményét a [setAsLiteralDouble](https://reference.aspose.com/slides/php-java/aspose.slides/doublechartvalue/#setAsLiteralDouble) metódussal állítaná be.

A kollekció beállítása irányítja az adott sorozat összes pontértékének forrástípusát. Minden pontérték [getDataSourceType](https://reference.aspose.com/slides/php-java/aspose.slides/basechartvalue/) metódusa jelzi a kiválasztott típust; ezt a kollekció beállításával módosíthatja. `Worksheet` esetén a [getAsCell](https://reference.aspose.com/slides/php-java/aspose.slides/doublechartvalue/#getAsCell) segítségével érheti el a hivatkozott cellát. `DoubleLiterals` esetén a [getAsLiteralDouble](https://reference.aspose.com/slides/php-java/aspose.slides/doublechartvalue/#getAsLiteralDouble) vagy a `setAsLiteralDouble` használatával olvashat vagy írhatsz közvetlenül számot.

Az alábbi példa egy oszlopdiagramot hoz létre alapértelmezett sorozatokkal és kategóriákkal, majd a számított 10, 20, stb. értékeket rendeli az első sorozat meglévő pontjaihoz. Elmenti a prezentációt, újra megnyitja, és kiírja a tárolt értékeket.

```php
use aspose\slides\ChartType;
use aspose\slides\DataSourceType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $chart = $slide->getShapes()->addChart(ChartType::ClusteredColumn, 20, 20, 500, 300);
    $series = $chart->getChartData()->getSeries()->get_Item(0);

    $series->getDataPoints()->setDataSourceTypeForValues(DataSourceType::DoubleLiterals);
    $pointCount = java_values($series->getDataPoints()->size());
    for ($i = 0; $i < $pointCount; $i++) {
        $series->getDataPoints()->get_Item($i)->getValue()->setAsLiteralDouble(($i + 1) * 10);
    }

    $presentation->save("numeric_literals.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}

$reopenedPresentation = new Presentation("numeric_literals.pptx");
try {
    $reopenedSlide = $reopenedPresentation->getSlides()->get_Item(0);
    $reopenedChart = $reopenedSlide->getShapes()->get_Item(0);
    $reopenedSeries = $reopenedChart->getChartData()->getSeries()->get_Item(0);
    $pointCount = java_values($reopenedSeries->getDataPoints()->size());
    for ($i = 0; $i < $pointCount; $i++) {
        $point = $reopenedSeries->getDataPoints()->get_Item($i);
        echo java_values($point->getValue()->getAsLiteralDouble()), PHP_EOL;
    }
} finally {
    $reopenedPresentation->dispose();
}
```

A pontérték forrástípusa különbözik a [ChartData::getDataSourceType](https://reference.aspose.com/slides/php-java/aspose.slides/chartdata/#getDataSourceType) módtól, amely a diagram belső vagy külső munkafüzet‑konfigurációját határozza meg. A numerikus literálok használata önmagában nem távolítja el a beágyazott munkafüzetet. Ebben a példában a munkafüzet továbbra is elérhető a kategóriacímkék, a sorozatnevek és a többi sorozat számára. Lásd a [Diagram munkafüzet](/slides/hu/php-java/chart-workbook/) oldalát a munkafüzet‑kezeléshez.

Szórt és buborékdiagramok esetén használja a [setDataSourceTypeForXValues](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapointcollection/#setDataSourceTypeForXValues) és a [setDataSourceTypeForYValues](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapointcollection/#setDataSourceTypeForYValues) metódusokat az [getXValue](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/#getXValue) és [getYValue](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/#getYValue) forrásainak kiválasztásához. A buborékdiagramok a [setDataSourceTypeForBubbleSizes](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapointcollection/#setDataSourceTypeForBubbleSizes) metódust is használják a [getBubbleSize](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/#getBubbleSize) forrásához. Állítsa be a vonatkozó forrást `DoubleLiterals`‑re, mielőtt a `setAsLiteralDouble` metódussal számokat rendelne.

## **A diagram sorozatának átfedésének beállítása**

A [ChartSeries::getOverlap](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#getOverlap) azt jelzi, hogy a 2D diagramon a sávok vagy oszlopok mekkora mértékben fednek át egymásra, -100‑tól 100‑ig terjedő százalékban. Ez egy csak‑olvasású leképezés a szülő sorozatcsoport beállításáról. A [ChartSeriesGroup::setOverlap](https://reference.aspose.com/slides/php-java/aspose.slides/chartseriesgroup/#setOverlap) használatával frissítheti a csoport összes kompatibilis sorozatát. Ez a lehetőség olyan diagramtípusokra vonatkozik, amelyek csoportos sávokat vagy oszlopokat jelenítenek meg; nem érinti a kombinált diagramok nem‑kapcsolódó sorozatcsoportjait.

Az alábbi példa beállítja az átfedést azon csoportnál, amelyik az első sorozatot tartalmazza:

```php
$firstSlideIndex = 0;
$firstSeriesIndex = 0;
$overlapPercent = 30;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item($firstSlideIndex);

    // Az új diagram minta sorozatokat, kategóriákat és értékeket tartalmaz.
    $chart = $slide->getShapes()->addChart(ChartType::ClusteredColumn, 20, 20, 500, 200);

    $series = $chart->getChartData()->getSeries()->get_Item($firstSeriesIndex);
    $series->getParentSeriesGroup()->setOverlap($overlapPercent);

    $presentation->save("series_overlap.pptx", SaveFormat::Pptx);
} finally {
    if (!java_is_null($presentation)) {
        $presentation->dispose();
    }
}
```

Az eredmény:

![A sorozat átfedése](series_overlap.png)

## **A sorozat kitöltőszínének módosítása**

Használja a [ChartSeries::getFormat](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#getFormat) metódust az egész sorozat alapértelmezett kitöltésének beállításához. Ha egy pont már rendelkezik explicit kitöltéssel, annak a [ChartDataPoint::getFormat](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/#getFormat) beállítása felülírja a sorozat kitöltését az adott pontnál.

Az alábbi példa egyszínű kék kitöltést alkalmaz az első sorozatra:

```php
$firstSlideIndex = 0;
$firstSeriesIndex = 0;
$blueColor = java("java.awt.Color")->BLUE;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item($firstSlideIndex);

    $chart = $slide->getShapes()->addChart(ChartType::ClusteredColumn, 20, 20, 500, 200);

    $series = $chart->getChartData()->getSeries()->get_Item($firstSeriesIndex);
    $series->getFormat()->getFill()->setFillType(FillType::Solid);
    $series->getFormat()->getFill()->getSolidFillColor()->setColor($blueColor);

    $presentation->save("series_color.pptx", SaveFormat::Pptx);
} finally {
    if (!java_is_null($presentation)) {
        $presentation->dispose();
    }
}
```

Az eredmény:

![A sorozat színe](series_color.png)

## **A sorozat nevének módosítása**

A sorozat neve a diagram adatmunkafüzetben tárolódik, és általában a jelmagyarázatban jelenik meg. Az alapértelmezett munkafüzetben egy csoportosított oszlopdiagram esetén a B1 cella (0‑adik sor, 1‑edik oszlop) tartalmazza az első sorozat nevét. Az alábbi példában a név változók ezt a struktúrát teszik egyértelművé:

```php
$firstSlideIndex = 0;
$worksheetIndex = 0;
$seriesNameRowIndex = 0;
$firstSeriesColumnIndex = 1;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item($firstSlideIndex);

    $chart = $slide->getShapes()->addChart(ChartType::ClusteredColumn, 20, 20, 500, 200);

    $workbook = $chart->getChartData()->getChartDataWorkbook();
    $seriesNameCell = $workbook->getCell($worksheetIndex, $seriesNameRowIndex, $firstSeriesColumnIndex);
    $seriesNameCell->setValue("Revenue");

    $presentation->save("series_name.pptx", SaveFormat::Pptx);
} finally {
    if (!java_is_null($presentation)) {
        $presentation->dispose();
    }
}
```

Frissítheti a már a [ChartSeries::getName](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#getName) által hivatkozott cellát is. Ez a megközelítés elkerüli a konkrét sor és oszlop feltételezését egy meglévő diagramon:

```php
$firstSlideIndex = 0;
$firstSeriesIndex = 0;
$firstNameCellIndex = 0;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item($firstSlideIndex);

    $chart = $slide->getShapes()->addChart(ChartType::ClusteredColumn, 20, 20, 500, 200);

    $series = $chart->getChartData()->getSeries()->get_Item($firstSeriesIndex);
    $seriesNameCell = $series->getName()->getAsCells()->get_Item($firstNameCellIndex);
    $seriesNameCell->setValue("Revenue");

    $presentation->save("series_name.pptx", SaveFormat::Pptx);
} finally {
    if (!java_is_null($presentation)) {
        $presentation->dispose();
    }
}
```

Az eredmény:

![A sorozat neve](series_name.png)

### **Sorozat létrehozása névvel, amely több cellából származik**

Összetett sorozatnév hasznos, ha a termék neve és a jelentési időszak külön munkafüzet‑cellákban van tárolva. Például a `Product A` B1‑ben és a `2026` C1‑ben egyetlen sorozatnevébe kombinálható, miközben mindkét rész továbbra is a forráscellához kapcsolódik.

Használja a [ChartDataWorkbook::getCellCollection](https://reference.aspose.com/slides/php-java/aspose.slides/chartdataworkbook/#getCellCollection) metódust a névtartomány lekéréséhez, majd adja át ezt a kollekciót a [ChartSeriesCollection::add](https://reference.aspose.com/slides/php-java/aspose.slides/chartseriescollection/#add) metódusnak. A `skipHiddenCells` argumentum azt szabályozza, hogy a rejtett cellák is szerepeljenek‑e: `true` kizárja őket, míg `false` belefoglalja. Ez a példa `false`‑t használ, hogy a névtartomány minden celláját felvegye.

Az alábbi példa egy prezentációt hoz létre egy sorozattal és két adatponttal. A B1:C1 tartomány csak a sorozatnevet adja, az A2:A3 a kategória‑címkéket, a B2:B3 pedig a numerikus értékeket.

```php
use aspose\slides\ChartType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $chart = $slide->getShapes()->addChart(ChartType::ClusteredColumn, 50, 50, 620, 180);

    $chart->getChartData()->getSeries()->clear();
    $chart->getChartData()->getCategories()->clear();
    $chart->setLegend(true);

    $workbook = $chart->getChartData()->getChartDataWorkbook();
    $workbook->clear(0);

    // Ez a két cella szolgáltatja a sorozat nevét.
    $workbook->getCell(0, 0, 1, "Product A");
    $workbook->getCell(0, 0, 2, "2026");
    $nameCells = $workbook->getCellCollection('Sheet1!$B$1:$C$1', false);
    $series = $chart->getChartData()->getSeries()->add($nameCells, ChartType::ClusteredColumn);

    // Különálló cellák biztosítják a kategóriákat és a numerikus adatpontokat.
    $northCategory = $workbook->getCell(0, 1, 0, "North");
    $southCategory = $workbook->getCell(0, 2, 0, "South");
    $chart->getChartData()->getCategories()->add($northCategory);
    $chart->getChartData()->getCategories()->add($southCategory);
    $northValue = $workbook->getCell(0, 1, 1, 120);
    $southValue = $workbook->getCell(0, 2, 1, 150);
    $series->getDataPoints()->addDataPointForBarSeries($northValue);
    $series->getDataPoints()->addDataPointForBarSeries($southValue);

    $presentation->save("composite_series_name.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

Az eredményes sorozatnév `Product A 2026`, a két cellaérték között szóközzel. A jelmagyarázat ezt egy bejegyzésként jeleníti meg mindkét oszlop esetén. Az alábbi kép mutatja a végeredményt:

![Oszlopdiagram Északi és Déli értékekkel, valamint a kompozit sorozatnév Product A 2026 a jelmagyarázatban](composite_series_name.png)

### **A sorozatnevek forráscelláinak lekérdezése**

A sorozat nevének forrásának megtalálásához olvassa el a [ChartSeries::getName](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#getName) értékét, és ellenőrizze a [getDataSourceType](https://reference.aspose.com/slides/php-java/aspose.slides/basechartvalue/#getDataSourceType) visszatérési értékét. `Worksheet` esetén a [getCellsAddressInWorkbook](https://reference.aspose.com/slides/php-java/aspose.slides/stringchartvalue/#getCellsAddressInWorkbook) visszaadja a névhez tartozó cellák címét. Ez a cím kizárja a sorozat numerikus értékeit, és nem jelenti a diagram teljes adatintervallumát.

Más forrástípusok esetén a metódus üres karakterláncot ad vissza. A sorozatnak továbbra is lehet neve, például egy karakterlánc‑literál, még ha nincs is munkalap‑címre hivatkozás.

Az alábbi példa feltételezi, hogy a `sample.pptx` első diájának első alakja egy diagram. Néhány sorozatnév munkalap‑cellákból származik, egy pedig karakterlánc‑literál. A példa minden nevet, forrástípust és, ha elérhető, a munkalap‑címét kiírja.

```php
use aspose\slides\DataSourceType;
use aspose\slides\Presentation;

$presentation = new Presentation("sample.pptx");
try {
    $chart = $presentation->getSlides()->get_Item(0)->getShapes()->get_Item(0);

    $seriesCollection = $chart->getChartData()->getSeries();
    $seriesCount = java_values($seriesCollection->size());
    for ($i = 0; $i < $seriesCount; $i++) {
        $name = $seriesCollection->get_Item($i)->getName();
        $address = java_values($name->getCellsAddressInWorkbook());
        $sourceType = java_values($name->getDataSourceType());
        $source = $sourceType == DataSourceType::Worksheet ? "Worksheet" : "StringLiterals";

        echo "Series name: ", $name, PHP_EOL;
        echo "Data source: ", $source, PHP_EOL;
        echo ($address === null || $address === "" ? "No worksheet address is available for this source type." : "Worksheet address: " . $address), PHP_EOL;
    }
} finally {
    $presentation->dispose();
}
```

## **Az automatikus sorozatkitöltő szín lekérdezése**

A [ChartSeries::getAutomaticSeriesColor](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#getAutomaticSeriesColor) visszaadja a sorozatindex és a diagram stílusa alapján kiszámított színt. Ez a szín akkor használatos, amikor a sorozat kitöltése nincs explicit módon definiálva. A metódus meghívása csak a számított színt olvassa ki; nem állít be új kitöltést.

Az alábbi példa kiírja minden alapértelmezett sorozat automatikus színét:

```php
$firstSlideIndex = 0;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item($firstSlideIndex);

    $chart = $slide->getShapes()->addChart(ChartType::ClusteredColumn, 20, 20, 500, 200);

    $seriesCount = java_values($chart->getChartData()->getSeries()->size());
    for ($seriesIndex = 0; $seriesIndex < $seriesCount; $seriesIndex++) {
        $series = $chart->getChartData()->getSeries()->get_Item($seriesIndex);
        $automaticColor = $series->getAutomaticSeriesColor();
        $red = java_values($automaticColor->getRed());
        $green = java_values($automaticColor->getGreen());
        $blue = java_values($automaticColor->getBlue());
        echo "Series " . $seriesIndex . ": java.awt.Color[r=" . $red . ",g=" . $green . ",b=" . $blue . "]" . PHP_EOL;
    }
} finally {
    if (!java_is_null($presentation)) {
        $presentation->dispose();
    }
}
```

Példa kimenet az alapértelmezett diagramstílushoz:

```text
Series 0: java.awt.Color[r=79,g=129,b=189]
Series 1: java.awt.Color[r=192,g=80,b=77]
Series 2: java.awt.Color[r=155,g=187,b=89]
```

A pontos színek a diagram stílusától és témájától függnek.

## **Invertált kitöltőszín beállítása egy diagram sorozathoz**

Oszlop‑, sáv‑ és buborék‑sorozatok esetén a [ChartSeries::setInvertIfNegative](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#setInvertIfNegative) képes a negatív értékeket más kitöltéssel megjeleníteni. Állítsa be a normál sorozatkitöltést egyszínűre, engedélyezze az invertálást, és a negatív érték színét a [ChartSeries::getInvertedSolidFillColor](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#getInvertedSolidFillColor) segítségével adja meg. A negatív számok a munkafüzetben változatlanok maradnak; csak a megjelenített színük változik.

Az alábbi példa lecseréli az alapértelmezett diagramadatot egy sorozatra. A munkalap 0‑as sora a sorozat nevét, a 0‑as oszlop a kategória neveket, az 1‑es oszlop pedig az értékeket tartalmazza:

```php
$firstSlideIndex = 0;
$worksheetIndex = 0;
$headerRowIndex = 0;
$categoryColumnIndex = 0;
$firstSeriesColumnIndex = 1;
$firstDataRowIndex = 1;

$categoryNames = ["Category 1", "Category 2", "Category 3"];
$seriesValues = [-20, 50, -30];
$redColor = java("java.awt.Color")->RED;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item($firstSlideIndex);

    $chart = $slide->getShapes()->addChart(ChartType::ClusteredColumn, 20, 20, 500, 200);
    $chartData = $chart->getChartData();
    $workbook = $chartData->getChartDataWorkbook();

    $chartData->getSeries()->clear();
    $chartData->getCategories()->clear();

    $seriesNameCell = $workbook->getCell($worksheetIndex, $headerRowIndex, $firstSeriesColumnIndex, "Series 1");
    $chartType = $chart->getType();
    $series = $chartData->getSeries()->add($seriesNameCell, $chartType);

    $categoryCount = count($categoryNames);
    for ($categoryIndex = 0; $categoryIndex < $categoryCount; $categoryIndex++) {
        $dataRowIndex = $firstDataRowIndex + $categoryIndex;
        $categoryName = $categoryNames[$categoryIndex];
        $seriesValue = $seriesValues[$categoryIndex];

        $categoryCell = $workbook->getCell($worksheetIndex, $dataRowIndex, $categoryColumnIndex, $categoryName);
        $chartData->getCategories()->add($categoryCell);

        $valueCell = $workbook->getCell($worksheetIndex, $dataRowIndex, $firstSeriesColumnIndex, $seriesValue);
        $series->getDataPoints()->addDataPointForBarSeries($valueCell);
    }

    $automaticSeriesColor = $series->getAutomaticSeriesColor();
    $series->getFormat()->getFill()->setFillType(FillType::Solid);
    $series->getFormat()->getFill()->getSolidFillColor()->setColor($automaticSeriesColor);
    $series->setInvertIfNegative(true);
    $series->getInvertedSolidFillColor()->setColor($redColor);

    $presentation->save("inverted_solid_fill_color.pptx", SaveFormat::Pptx);
} finally {
    if (!java_is_null($presentation)) {
        $presentation->dispose();
    }
}
```

Az eredmény:

![Az invertált egyszínű kitöltőszín](inverted_solid_fill_color.png)

Invertálást egyetlen pont számára is engedélyezhet a [ChartDataPoint::setInvertIfNegative](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/#setInvertIfNegative) metódus segítségével. Az alábbi példában a sorozatnál le van tiltva az invertálás, csak a kijelölt pontnál van engedélyezve, és a pontnak negatív értéket adunk, hogy a hatás látható legyen:

```php
$firstSlideIndex = 0;
$firstSeriesIndex = 0;
$targetDataPointIndex = 2;
$negativeValue = -30;
$redColor = java("java.awt.Color")->RED;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item($firstSlideIndex);

    $chart = $slide->getShapes()->addChart(ChartType::ClusteredColumn, 20, 20, 500, 200);

    $series = $chart->getChartData()->getSeries()->get_Item($firstSeriesIndex);
    $automaticSeriesColor = $series->getAutomaticSeriesColor();
    $series->getFormat()->getFill()->setFillType(FillType::Solid);
    $series->getFormat()->getFill()->getSolidFillColor()->setColor($automaticSeriesColor);
    $series->getInvertedSolidFillColor()->setColor($redColor);
    $series->setInvertIfNegative(false);

    $dataPoint = $series->getDataPoints()->get_Item($targetDataPointIndex);
    $dataPoint->getValue()->getAsCell()->setValue($negativeValue);
    $dataPoint->setInvertIfNegative(true);

    $presentation->save("data_point_invert_color_if_negative.pptx", SaveFormat::Pptx);
} finally {
    if (!java_is_null($presentation)) {
        $presentation->dispose();
    }
}
```

## **Egy adott adatpont értékének törlése**

Egy pont kiürítéséhez anélkül, hogy a többi pontot eltávolítaná, állítsa a mögöttes munkafüzet‑cellát `null`‑ra. Oszlopdiagram esetén a megjelenített érték elérhető a [ChartDataPoint::getValue](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/#getValue) metódussal. Az adatpont a kategóriapozícióban marad, de a diagram a beállított „üres érték” szabályok szerint a pontot üresnek tekinti.

Az alábbi példa csak a második pontot törli az első sorozatban:

```php
$firstSlideIndex = 0;
$firstSeriesIndex = 0;
$targetDataPointIndex = 1;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item($firstSlideIndex);

    $chart = $slide->getShapes()->addChart(ChartType::ClusteredColumn, 20, 20, 500, 200);

    $series = $chart->getChartData()->getSeries()->get_Item($firstSeriesIndex);
    $dataPoint = $series->getDataPoints()->get_Item($targetDataPointIndex);
    $dataPoint->getValue()->getAsCell()->setValue(null);

    $presentation->save("clear_data_point_value.pptx", SaveFormat::Pptx);
} finally {
    if (!java_is_null($presentation)) {
        $presentation->dispose();
    }
}
```

A szórt diagramok külön X és Y cellákat használnak, a buborékdiagramok pedig egy méretcellát is. Törölje csak azt a cellát, amely az eltávolítandó értéket tartalmazza. Ne hívja a [ChartDataPointCollection::clear](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapointcollection/#clear) metódust, ha a többi pontot meg szeretné tartani, mivel ez a metódus az egész sorozat összes adatpontját eltávolítja.

## **Üres cellák megjelenítésének vezérlése**

A rejtett, de értéket tartalmazó cellák különböznek az üres celláktól. A rejtett munkalap‑sorok és -oszlopok adataihoz való hozzáadás vagy kizárás érdekében lásd a [Rejtett sorok és oszlopok adatainak bevétele](/slides/hu/php-java/chart-workbook/#include-data-from-hidden-rows-and-columns) szakaszt.

Egy üres munkafüzet‑cella hiányzó adatot jelent; egy `0`‑t tartalmazó cella ismert numerikus értéket jelent. Hívja meg a [ChartDataCell::setValue](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatacell/#setValue) metódust `null`‑val, hogy a cellát üressé tegye. Egy numerikus nulla továbbra is nulla marad, függetlenül az üres‑cella beállítástól.

Használja a [Chart::setDisplayBlanksAs](https://reference.aspose.com/slides/php-java/aspose.slides/chart/#setDisplayBlanksAs) metódust, hogy kiválassza, a diagram hogyan jelenítse meg az üres cellákat. Ez a beállítás a teljes diagramra vonatkozik. Megváltoztatja, hogyan ábrázolja a diagram a hiányzó értékeket, anélkül, hogy az üres munkafüzet‑cellát nullával vagy interpolált értékkel töltené fel.

Az alábbi önálló példa egy vonaldiagramot hoz létre egy sorozattal, törli a 3‑as nap értékét, majd minden módot külön‑külön ment el. Nem szükséges bemeneti fájl. A [ChartDataWorkbook](https://reference.aspose.com/slides/php-java/aspose.slides/chartdataworkbook/) a 0‑as munkalapot, a 0‑as oszlopot a kategória‑címkékhez, az 1‑es oszlopot az értékekhez használja; a 0‑as sor a sorozat nevét tartalmazza. A végső adatsor `10, 20, empty, 30, 40`.

```php
use aspose\slides\ChartType;
use aspose\slides\DisplayBlanksAsType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $chart = $slide->getShapes()->addChart(ChartType::LineWithMarkers, 40, 40, 640, 400);
    $chartData = $chart->getChartData();
    $workbook = $chartData->getChartDataWorkbook();

    $chartData->getSeries()->clear();
    $chartData->getCategories()->clear();

    $seriesNameCell = $workbook->getCell(0, 0, 1, "Measurements");
    $series = $chartData->getSeries()->add($seriesNameCell, $chart->getType());
    $values = [10, 20, 25, 30, 40];

    for ($i = 0; $i < count($values); $i++) {
        $categoryCell = $workbook->getCell(0, $i + 1, 0, "Day " . ($i + 1));
        $chartData->getCategories()->add($categoryCell);
        $valueCell = $workbook->getCell(0, $i + 1, 1, $values[$i]);
        $series->getDataPoints()->addDataPointForLineSeries($valueCell);
    }

    // Hagyja a 3. napot valóban üresen, miközben megtartja a kategóriát és az adatpontot.
    $workbook->getCell(0, 3, 1)->setValue(null);

    $modes = [DisplayBlanksAsType::Gap, DisplayBlanksAsType::Zero, DisplayBlanksAsType::Span];
    $modeNames = ["Gap", "Zero", "Span"];
    for ($i = 0; $i < count($modes); $i++) {
        $chart->setDisplayBlanksAs($modes[$i]);
        $presentation->save("empty_cells_" . $modeNames[$i] . ".pptx", SaveFormat::Pptx);
    }
} finally {
    $presentation->dispose();
}
```

Minden kimeneti fájl a mentés előtt beállított módot tárolja: `empty_cells_Gap.pptx`, `empty_cells_Zero.pptx` és `empty_cells_Span.pptx`. Ha csak egy verziót szeretne menteni, állítsa be a kívánt módot, és egyszer mentse a prezentációt a módok iterálása helyett.

Az alábbi összehasonlítás ugyanazt az adatot mutatja mindhárom fájlban. A 3‑as nap minden esetben üres a munkafüzetben:

![Vonaldiagramok azonos adatokkal: Gap szakítja a vonalat a 3‑as napon, Zero lecsökkenti a vonalat nullára, és Span összeköti a 2‑es napot a 4‑essel.](display_blanks_as.png)

A látható hatás a diagramtípustól függ. A vonaldiagram esetén mindhárom mód könnyen összehasonlítható. Az oszlop‑ és sávdiagramoknak nincs vonaluk, amely összekötné a hiányzó kategóriát, így a `Span` nem hozhat létre összekötő szegmenst; egy hiányzó oszlop és egy nulla‑magasságú oszlop is hasonlóan nézhet ki. Hasonlóképpen egy csak jelzőkkel ellátott szórt diagramnak nincs összekötő vonala. Ne számítson három különböző eredményre minden diagramtípus esetén; ellenőrizze a kimenetet a saját típusához.

## **A sorozat hézagméretének beállítása**

A hézagméret a szomszédos sáv‑ vagy oszlopkluszterek közötti távolságot jelenti, a sáv vagy oszlop szélességének százalékában kifejezve. Az átfedéshez hasonlóan ez a szülő sorozatcsoporthoz tartozik, nem egyetlen sorozathoz. Hívja meg egyszer a [ChartSeriesGroup::setGapWidth](https://reference.aspose.com/slides/php-java/aspose.slides/chartseriesgroup/#setGapWidth) metódust a csoporthoz. A nagyobb érték nagyobb távolságot hoz létre a klaszterek között; a kisebb érték sűrűbbé teszi őket.

Az alábbi példa módosítja a hézagméretet, és csak a végső prezentációt menti:

```php
$firstSlideIndex = 0;
$firstSeriesIndex = 0;
$gapWidthPercent = 30;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item($firstSlideIndex);

    $chart = $slide->getShapes()->addChart(ChartType::StackedColumn, 20, 20, 500, 200);

    $series = $chart->getChartData()->getSeries()->get_Item($firstSeriesIndex);
    $series->getParentSeriesGroup()->setGapWidth($gapWidthPercent);

    $presentation->save("gap_width_30.pptx", SaveFormat::Pptx);
} finally {
    if (!java_is_null($presentation)) {
        $presentation->dispose();
    }
}
```

Az eredmény:

![A hézagméret](gap_width.png)

## **Sorozati vonalak megjelenítése vagy elrejtése**

A sorozati vonalak vizuálisan összekötik a diagram kapcsolódó részeit. Használja a [ChartSeriesGroup::setSeriesLines](https://reference.aspose.com/slides/php-java/aspose.slides/chartseriesgroup/#setSeriesLines) metódust a támogatott rétegezett sáv‑ és OfPie diagramokban való megjelenítésük vagy elrejtésük beállításához. Kétdimenziós rétegezett sáv‑ és oszlopdiagramokban a vonalak a megfelelő rétegszegélyeket kötik össze a kategóriák között. Pie of Pie és Bar of Pie diagramokban a fő diagramot kapcsolják a másodlagos diagramhoz. Ez a beállítás nem általános összekötő más diagramtípusokhoz.

A csoportot a [ChartSeries::getParentSeriesGroup](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#getParentSeriesGroup) metódussal érheti el. A beállítás minden sorozatra vonatkozik abban a csoportban. A [ChartSeries::hasSeriesLines](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#hasSeriesLines) csak‑olvasású, és tükrözi a szülőcsoport beállítását; a csoport setterét kell meghívni a módosításhoz.

Az alábbi példa egy [ChartType::PieOfPie](https://reference.aspose.com/slides/php-java/aspose.slides/charttype/) diagramot hoz létre alapértelmezett adatokkal. Két prezentációt ment, az egyiket sorozati vonalakkal engedélyezve, a másikat letiltva, összehasonlításképpen.

```php
use aspose\slides\ChartType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $chart = $slide->getShapes()->addChart(ChartType::PieOfPie, 50, 50, 600, 400);
    $series = $chart->getChartData()->getSeries()->get_Item(0);
    $seriesGroup = $series->getParentSeriesGroup();

    $seriesGroup->setSeriesLines(true);
    $presentation->save("series_lines_enabled.pptx", SaveFormat::Pptx);

    $seriesGroup->setSeriesLines(false);
    $presentation->save("series_lines_disabled.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

| Sorozati vonalak engedélyezve | Sorozati vonalak letiltva |
| --- | --- |
| ![Pie of Pie diagram sorozati vonalakkal engedélyezve](series_lines_enabled.png) | ![Pie of Pie diagram sorozati vonalak letiltva](series_lines_disabled.png) |
| A két vonal összeköti a fő tortát a másodlagos tortával. | Mindkét torta látható, de a kapcsolódó vonalak rejtve vannak. |

A sorozati vonalak különböznek az adatcímke‑vezetővonalaktól, amelyek a címkéket kötik az adatpontokhoz; a rácsvonalaktól, amelyek a diagramtengelyek mentén jelölik az intervallumokat; és a vonaldiagram vonalaitól, amelyek az adatértékeket ábrázolják. Ez a beállítás nem irányítja ezeket az elemeket.

## **GYIK**

**Mely diagramtípusok támogatják az adat‑sorozatokat?**

Az összes, a [ChartType](https://reference.aspose.com/slides/php-java/aspose.slides/charttype/) felsorolásban szereplő diagramtípus diagramadatot használ, de sorozataik nem mindegyiknek azonos értékstruktúrája vagy beállítása. Például a kategóriadiagramok kategóriákat és értékeket használnak, a szórt diagramok X‑et és Y‑t, a buborékdiagramok pedig buborékméreteket adnak hozzá. A sorozattípusnak megfelelő adatpont‑létrehozó metódust kell használni. Az átfedés és a hézagméret opciók csak a kompatibilis sáv‑ vagy oszlopcsoportokra vonatkoznak.

**Mi az a diagram‑sorozatcsoport?**

A [ChartSeriesGroup](https://reference.aspose.com/slides/php-java/aspose.slides/chartseriesgroup/) kompatibilis sorozatokat tartalmaz, amelyek csoport‑szintű ábrázolási beállításokat osztanak meg. Egy kombinált diagram több csoportot is tartalmazhat, így egy sorozaton keresztül elérhető csoport módosítása nem feltétlenül változtatja meg a diagram minden sorozatát.

**A frissen létrehozott diagram tartalmaz-e alapértelmezett adatot?**

Igen. Alapértelmezés szerint a [ShapeCollection::addChart](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addChart) mintasorozatot, kategóriát és értéket hoz létre. Ezeket a cellákat szerkesztheti, vagy törölheti mind a sorozat‑, mind a kategória‑kollekciókat, mielőtt teljesen egyedi adathalmazt adna hozzá. Egy túlterhelés akár alapértelmezett adat nélkül is létrehozhat diagramot.

**Hogyan kapcsolódnak a diagramobjektumok a munkafüzet‑cellákhoz?**

A sorozatnevek, a kategória‑címkék és az adatpont‑értékek egy [ChartDataWorkbook](https://reference.aspose.com/slides/php-java/aspose.slides/chartdataworkbook/) celláira hivatkoznak. Egy hivatkozott cella módosítása frissíti a megfelelő diagramelemet. Egyedi adat felépítésekor tartsa a kategóriasorokat és a sorozat‑érték sorokat szinkronban, hogy minden pont a kívánt kategória alá kerüljön.

**Hogyan törölhetek egy pontot a teljes sorozat helyett?**

Állítsa a megfelelő értékcellát `null`‑ra, hogy a pont kategória‑pozíciója üres pontként maradjon. A [ChartDataPointCollection::clear](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapointcollection/#clear) metódust csak akkor használja, ha az összes pontot el szeretné távolítani a sorozatból, mivel ez a metódus minden adatpontot eltávolít a kollekcióból.

**Hogyan jelennek meg az üres pontok?**

Az eredmény a diagramtípustól és a [Chart::setDisplayBlanksAs](https://reference.aspose.com/slides/php-java/aspose.slides/chart/#setDisplayBlanksAs) által beállított módunktól függ. A támogatott diagramok a hiányzó adatot hézagként, nullaként vagy a szomszédos pontok összekapcsolásával jeleníthetik meg. Válassza a saját prezentációja adatjelentésének megfelelő beállítást. Tekintse meg a [Üres cellák megjelenítésének vezérlése](#control-the-display-of-empty-cells) szakaszt a teljes példához és a vizuális összehasonlításhoz.

**Hogyan formázzák a negatív értékeket?**

A támogatott sáv‑, oszlop‑ és buborék‑sorozatok esetén hívja meg a [ChartSeries::setInvertIfNegative](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#setInvertIfNegative) metódust, és állítsa be a [ChartSeries::getInvertedSolidFillColor](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#getInvertedSolidFillColor) által visszaadott színt. Egyéni pont esetén a [ChartDataPoint::setInvertIfNegative](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/#setInvertIfNegative) felülbírálhatja a viselkedést. Ezek a metódusok a formázásra, nem a tárolt numerikus értékekre hatnak.

**Mely formázás nyer, ha a sorozat és a pont is formázva van?**

Az explicit adatpont‑formázás nyer az adott pontnál. A többi pont továbbra is az explicit sorozat‑formázást vagy, ha az nincs definiálva, az automatikus diagram‑stílust és témát használja. A csoport‑beállítások, például az átfedés és a hézagméret, az elrendezést szabályozzák, és nem pont‑szintű formázási felülbírálások.

**Van korlát a diagramban tárolható sorozatok számában?**

Az Aspose.Slides nem alkalmaz különálló, fix sorozatszám‑korlátot. Gyakorlatban a prezentációfájl korlátai, a rendelkezésre álló memória, a renderelési idő és a diagram olvashatósága határozza meg a hasznos határt.

**Mit kell módosítanom, ha az oszlopok túl közel vagy túl messze vannak egymástól?**

Hívja meg a [ChartSeriesGroup::setGapWidth](https://reference.aspose.com/slides/php-java/aspose.slides/chartseriesgroup/#setGapWidth) metódust a megfelelő szülő sorozatcsoporton. Növelje az értéket, ha nagyobb helyet szeretne a klaszterek között, vagy csökkentse, ha közelebb akarja őket hozni.