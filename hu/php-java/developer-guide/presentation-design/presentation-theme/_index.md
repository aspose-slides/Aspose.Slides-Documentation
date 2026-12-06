---
title: "Prezentációs témák kezelése PHP-ben"
linktitle: "Prezentációs Téma"
type: docs
weight: 10
url: /hu/php-java/presentation-theme/
keywords:
- "PowerPoint téma"
- "prezentációs téma"
- "dia téma"
- "téma beállítása"
- "téma módosítása"
- "téma kezelése"
- "külső téma"
- "THMX"
- "témaszín"
- "kiegészítő paletta"
- "téma betűtípus"
- "téma stílus"
- "téma effektus"
- "PowerPoint"
- "OpenDocument"
- "prezentáció"
- "PHP"
- "Aspose.Slides"
description: "Mester prezentációs témák az Aspose.Slides for PHP (Java) használatával a PowerPoint fájlok létrehozásához, testreszabásához és konvertálásához konzisztens márkázással."
---
## **Bevezetés**

A prezentációs téma egy koordinált szín-, betűtípus-, háttérstílus-, kitöltés-, vonal- és effektuskészletet definiál. A téma‑tudatos objektumok ezekre a megosztott definíciókra hivatkoznak ahelyett, hogy minden vizuális tulajdonságot rögzített értékként tárolnának, így egy téma‑csere egyszerre sok objektumot frissíthet.

Az Aspose.Slides‑ben a prezentációszintű témához a [Presentation::getMasterTheme](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/) nyújt hozzáférést. Egy prezentáció alacsonyabb szinteken is tartalmazhat téma‑felülírásokat. Egy master a [MasterThemeManager::getOverrideTheme](https://reference.aspose.com/slides/php-java/aspose.slides/masterthememanager/) segítségével felülírhatja a prezentáció témáját, míg egy elrendezés vagy egy egyedi dia a [BaseOverrideThemeManager::getOverrideTheme](https://reference.aspose.com/slides/php-java/aspose.slides/baseoverridethememanager/) segítségével felülírhatja a örökölt témát. Gyakorlatban egy dia hatékony témája ezen öröklődési lánc mentén kerül feloldásra: prezentációs téma, master‑felülírás, elrendezés‑felülírás és dia‑felülírás.

![A téma összetevői: színek, betűkészletek, háttérstílusok és effektek](theme-constituents.png)

Az alábbi szakaszok a leggyakoribb téma‑munkafolyamatokat mutatják be: téma vizsgálata, színek és betűkészletek módosítása, téma másolása vagy alkalmazása, háttér‑ és effektus‑stílusok frissítése, valamint a hatékony értékek olvasása az öröklődés és a felülírások feloldása után.

## **Téma vizsgálata**

A [MasterTheme](https://reference.aspose.com/slides/php-java/aspose.slides/mastertheme/) objektum a téma színsémáját, betűkészlet‑sémáját és formátumsémáját a [MasterTheme::getColorScheme](https://reference.aspose.com/slides/php-java/aspose.slides/mastertheme/), a [MasterTheme::getFontScheme](https://reference.aspose.com/slides/php-java/aspose.slides/mastertheme/) és a [MasterTheme::getFormatScheme](https://reference.aspose.com/slides/php-java/aspose.slides/mastertheme/) segítségével teszi elérhetővé. Ezeknek a gyűjteményeknek a vizsgálata a módosítások előtt különösen hasznos, ha a prezentáció egy külső forrásból származik, mivel a stílusbejegyzések száma és tartalma változhat.

Az alábbi példa beolvassa a fő téma‑tulajdonságokat, és jelentést készít arról, hogy hány háttér‑, kitöltés‑, vonal‑ és effektus‑stílus van tárolva a témában:

```php
use aspose\slides\Presentation;

$presentation = new Presentation("input.pptx");
try {
    $theme = $presentation->getMasterTheme();

    echo "Theme name: " . $theme->getName() . PHP_EOL;
    echo "Accent 1: " . $theme->getColorScheme()->getAccent1()->getColor() . PHP_EOL;
    echo "Major Latin font: " . $theme->getFontScheme()->getMajor()->getLatinFont()->getFontName() . PHP_EOL;
    echo "Minor Latin font: " . $theme->getFontScheme()->getMinor()->getLatinFont()->getFontName() . PHP_EOL;
    echo "Background fill styles: " . java_values($theme->getFormatScheme()->getBackgroundFillStyles()->size()) . PHP_EOL;
    echo "Fill styles: " . java_values($theme->getFormatScheme()->getFillStyles()->size()) . PHP_EOL;
    echo "Line styles: " . java_values($theme->getFormatScheme()->getLineStyles()->size()) . PHP_EOL;
    echo "Effect styles: " . java_values($theme->getFormatScheme()->getEffectStyles()->size()) . PHP_EOL;
} finally {
    $presentation->dispose();
}
```

Ha egy fájl több master‑t használ, ne feltételezzük, hogy minden dia ugyanazzal a hatékony témával rendelkezik. Vizsgáljuk meg a diával összefüggő master‑t, és használjuk a később ebben a cikkben bemutatott hatékony‑téma munkafolyamatot, ha elrendezési vagy diafelülírások is jelen vannak.

### **Hatékony kitöltési és vonal‑stílusok lekérése egy adott színhez**

A téma‑stílusok összehasonlításához anélkül, hogy azokat alakzatokra alkalmaznánk, hívd meg a [createThemeEffective](https://reference.aspose.com/slides/php-java/aspose.slides/baseoverridethememanager/#createThemeEffective) metódust a dia téma‑kezelőjén. Az eredményül kapott téma `getFormatScheme`‑jével hívd meg a `getFillStyles` és a `getLineStyles` metódusokat.

Mindkét metódus a `styleColor`‑t használja a megadott értéken alapuló színek feloldásához. A téma fényesebb vagy sötétebb árnyalatok előállításához transzformációkat alkalmazhat. A rögzített színek változatlanok maradhatnak.

Az alábbi példa egy új prezentáció alapértelmezett témájának kitöltési és vonal‑stílusait hasonlítja össze piros és kék színek esetén.

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $theme = $slide->getThemeManager()->createThemeEffective();
    $scheme = $theme->getFormatScheme();

    foreach ([java("java.awt.Color")->RED, java("java.awt.Color")->BLUE] as $styleColor) {
        echo "Style color: " . $styleColor . PHP_EOL;

        $fillIterator = $scheme->getFillStyles($styleColor)->iterator();
        while (java_values($fillIterator->hasNext())) {
            $fill = $fillIterator->next();
            $fillType = java_values($fill->getFillType());
            echo "Fill type: " . $fillType . PHP_EOL;

            if ($fillType == FillType::Solid) {
                echo "  Color: " . $fill->getSolidFillColor() . PHP_EOL;
            } elseif ($fillType == FillType::Gradient) {
                $stopIterator = $fill->getGradientFormat()->getGradientStops()->iterator();
                while (java_values($stopIterator->hasNext())) {
                    $stop = $stopIterator->next();
                    echo "  Gradient stop color: " . $stop->getColor() . PHP_EOL;
                }
            }
        }

        $lineIterator = $scheme->getLineStyles($styleColor)->iterator();
        while (java_values($lineIterator->hasNext())) {
            $line = $lineIterator->next();
            $fill = $line->getFillFormat();
            $fillType = java_values($fill->getFillType());
            echo "Line width: " . java_values($line->getWidth()) . " pt, fill type: " . $fillType . PHP_EOL;

            if ($fillType == FillType::Solid) {
                echo "  Color: " . $fill->getSolidFillColor() . PHP_EOL;
            } elseif ($fillType == FillType::Gradient) {
                $stopIterator = $fill->getGradientFormat()->getGradientStops()->iterator();
                while (java_values($stopIterator->hasNext())) {
                    $stop = $stopIterator->next();
                    echo "  Gradient stop color: " . $stop->getColor() . PHP_EOL;
                }
            }
        }
    }
} finally {
    $presentation->dispose();
}
```

Az alapértelmezett témában a pirosról kékre váltás megváltoztatja a szilárd kitöltés színeit, a színátmenet‑állomás színeit és a vonal színeit. A vonalvastagságok változatlanok maradnak: 0,75, 2 és 3 pont. Más témák más eredményeket produkálhatnak.

Ezek a metódusok a hatékony téma‑stílusokat vizsgálják meg anélkül, hogy a témát módosítanák vagy a stílusokat alakzatokra alkalmaznák. A helyi formázás felülírhatja ezeket a stílusokat. Egy alakzat végső megjelenésének vizsgálatához lásd a [Shape Effective Properties](/slides/hu/php-java/shape-effective-properties/) oldalt.

## **Téma színeinek módosítása**

A téma‑tudatos kitöltések, vonalak és szövegek egy logikai színre hivatkozhatnak a [SchemeColor](https://reference.aspose.com/slides/php-java/aspose.slides/schemecolor/) felsorolásból. Ha a [ColorScheme](https://reference.aspose.com/slides/php-java/aspose.slides/colorscheme/) megfelelő bejegyzését módosítod, minden objektum, amely még mindig arra a téma‑színre hivatkozik, az új érték szerint lesz feloldva. Azok az objektumok, amelyek közvetlen RGB‑színt használnak, nem változnak a téma‑szín frissítésekor.

Az alábbi vég‑vég példában létrehozunk egy alakzatot, amely az `Accent4`‑et használja, megváltoztatjuk a téma `Accent4` színét pirosra, elmentjük a prezentációt, újra megnyitjuk, és kiírjuk a hatékony kitöltési színt:

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\SchemeColor;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 10, 10, 100, 100);
    $shape->getFillFormat()->setFillType(FillType::Solid);
    $shape->getFillFormat()->getSolidFillColor()->setSchemeColor(SchemeColor::Accent4);

    $presentation->getMasterTheme()->getColorScheme()->getAccent4()->setColor(java("java.awt.Color")->RED);

    $presentation->save("theme-color.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}

$savedPresentation = new Presentation("theme-color.pptx");
try {
    $savedSlide = $savedPresentation->getSlides()->get_Item(0);

    $savedShape = $savedSlide->getShapes()->get_Item(0);
    $effectiveColor = $savedShape->getFillFormat()->getEffective()->getSolidFillColor();
    echo sprintf("Effective fill color: A=%d, R=%d, G=%d, B=%d", java_values($effectiveColor->getAlpha()), java_values($effectiveColor->getRed()), java_values($effectiveColor->getGreen()), java_values($effectiveColor->getBlue())) . PHP_EOL;
} finally {
    $savedPresentation->dispose();
}
```

Mivel a téglalap továbbra is az `Accent4`‑hez van kapcsolva, látható színe pirosra változik a téma módosítása után. Ha a séma‑színt közvetlen színre cseréled az alakzaton, a későbbi `Accent4` módosítások már nem befolyásolják azt a kitöltést.

### **Színek használata a kiegészítő palettából**

A PowerPoint egy téma‑színből könnyebb és sötétebb változatokat származtat a színtranszformációk alkalmazásával. Az Aspose.Slides ezeket a transzformációkat a [ColorTransformOperation](https://reference.aspose.com/slides/php-java/aspose.slides/colortransformoperation/) felsorolásban teszi elérhetővé.

![A fő téma színei és a kiegészítő palettából generált világosabb és sötétebb színek](additional-palette-colors.png)

**1** – A fő téma színei.

**2** – A fő téma színeiből előállított világosabb és sötétebb változatok.

Az alábbi példa hat téglalapot hoz létre az `Accent4` alapján, ötön alkalmaz luminancia‑transzformációkat, majd elmenti az eredményt:

```php
use aspose\slides\ColorTransformOperation;
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\SchemeColor;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape1 = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 10, 10, 50, 50);
    $shape1->getFillFormat()->setFillType(FillType::Solid);
    $shape1->getFillFormat()->getSolidFillColor()->setSchemeColor(SchemeColor::Accent4);

    $shape2 = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 10, 70, 50, 50);
    $shape2->getFillFormat()->setFillType(FillType::Solid);
    $shape2->getFillFormat()->getSolidFillColor()->setSchemeColor(SchemeColor::Accent4);
    $shape2->getFillFormat()->getSolidFillColor()->getColorTransform()->add(ColorTransformOperation::MultiplyLuminance, 0.2);
    $shape2->getFillFormat()->getSolidFillColor()->getColorTransform()->add(ColorTransformOperation::AddLuminance, 0.8);

    $shape3 = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 10, 130, 50, 50);
    $shape3->getFillFormat()->setFillType(FillType::Solid);
    $shape3->getFillFormat()->getSolidFillColor()->setSchemeColor(SchemeColor::Accent4);
    $shape3->getFillFormat()->getSolidFillColor()->getColorTransform()->add(ColorTransformOperation::MultiplyLuminance, 0.4);
    $shape3->getFillFormat()->getSolidFillColor()->getColorTransform()->add(ColorTransformOperation::AddLuminance, 0.6);

    $shape4 = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 10, 190, 50, 50);
    $shape4->getFillFormat()->setFillType(FillType::Solid);
    $shape4->getFillFormat()->getSolidFillColor()->setSchemeColor(SchemeColor::Accent4);
    $shape4->getFillFormat()->getSolidFillColor()->getColorTransform()->add(ColorTransformOperation::MultiplyLuminance, 0.6);
    $shape4->getFillFormat()->getSolidFillColor()->getColorTransform()->add(ColorTransformOperation::AddLuminance, 0.4);

    $shape5 = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 10, 250, 50, 50);
    $shape5->getFillFormat()->setFillType(FillType::Solid);
    $shape5->getFillFormat()->getSolidFillColor()->setSchemeColor(SchemeColor::Accent4);
    $shape5->getFillFormat()->getSolidFillColor()->getColorTransform()->add(ColorTransformOperation::MultiplyLuminance, 0.75);

    $shape6 = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 10, 310, 50, 50);
    $shape6->getFillFormat()->setFillType(FillType::Solid);
    $shape6->getFillFormat()->getSolidFillColor()->setSchemeColor(SchemeColor::Accent4);
    $shape6->getFillFormat()->getSolidFillColor()->getColorTransform()->add(ColorTransformOperation::MultiplyLuminance, 0.5);

    $presentation->save("theme-color-palette.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

Ezek a változatok a téma‑színen alapulnak. Ha az `Accent4` később változik, a transzformált színek újraszámításra kerülnek az új `Accent4` értékből.

### **A `SchemeColor` értékek leképezése a `ColorScheme` helyekre**

A [SchemeColor](https://reference.aspose.com/slides/php-java/aspose.slides/schemecolor/) felsorolás a `Text1`, `Background1`, `Text2` és `Background2` értékeket használja, míg a [ColorScheme](https://reference.aspose.com/slides/php-java/aspose.slides/colorscheme/) ugyanazokat a témahelyeket `Dark1`, `Light1`, `Dark2` és `Light2` néven teszi közzé. A leképezés rögzített:

* `Text1` = `Dark1`
* `Background1` = `Light1`
* `Text2` = `Dark2`
* `Background2` = `Light2`

Ezek ugyanazon témahelyek alternatív nevei; nem dinamikusan konvertált értékek.

## **Téma betűkészleteinek módosítása**

Egy téma‑betűkészlet tartalmaz egy fő betűkészlet‑csoportot a címsorokhoz és egy másodlagos betűkészlet‑csoportot a törzsszöveghez. A [FontScheme::getMajor](https://reference.aspose.com/slides/php-java/aspose.slides/fontscheme/) és a [FontScheme::getMinor](https://reference.aspose.com/slides/php-java/aspose.slides/fontscheme/) metódusok teszik ezeket a készleteket elérhetővé.

A PowerPoint‑kompatibilis téma‑betűazonosítók a szövegformázásban használhatók:

* `+mn-lt` – Törzsszöveg Latin (Minor Latin Font)
* `+mj-lt` – Címsor Latin (Major Latin Font)
* `+mn-ea` – Törzsszöveg Kelet‑Ázsiai (Minor East Asian Font)
* `+mj-ea` – Címsor Kelet‑Ázsiai (Major East Asian Font)
* `+mn-cs` – Törzsszöveg Összetett írásrendszer (Minor Complex Script Font)
* `+mj-cs` – Címsor Összetett írásrendszer (Major Complex Script Font)

Az alábbi példa létrehoz egy címsort, amely a fő Latin téma‑betűt használ, és egy törzssort, amely a másodlagos Latin téma‑betűt használja. Ezután megváltoztatja a téma betűit, és elmenti az eredményt:

```php
use aspose\slides\FontData;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $heading = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 40, 40, 500, 60);
    $heading->getTextFrame()->setText("Theme heading");
    $heading->getTextFrame()->getParagraphs()->get_Item(0)->getPortions()->get_Item(0)->getPortionFormat()->setLatinFont(new FontData("+mj-lt"));

    $body = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 40, 120, 500, 60);
    $body->getTextFrame()->setText("Theme body text");
    $body->getTextFrame()->getParagraphs()->get_Item(0)->getPortions()->get_Item(0)->getPortionFormat()->setLatinFont(new FontData("+mn-lt"));

    $presentation->getMasterTheme()->getFontScheme()->getMajor()->setLatinFont(new FontData("Aptos Display"));
    $presentation->getMasterTheme()->getFontScheme()->getMinor()->setLatinFont(new FontData("Arial"));

    $presentation->save("theme-fonts.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

A címsor a fő betűt követi, a törzsszöveg a másodlagos betűt. Azok a szövegek, amelyek explicit betűnevet tartalmaznak a témaazonosító helyett, nem váltanak automatikusan, ha a téma‑betűkészlet megváltozik.

A fő és a másodlagos betűgyűjtemények tartalmazhatnak betűtérképeket egyedi írásrendszerekhez, például cirill, arab, japán, grúz és thaana. Ezeknek a vizsgálatához, hozzáadásához, cseréjéhez vagy eltávolításához lásd a [Script‑Specific Theme Fonts](/slides/hu/php-java/script-specific-font-mappings/) oldalt.

{{% alert color="info" title="Tip" %}}

További információkért a prezentáció‑betűkről lásd a [PowerPoint Fonts](/slides/hu/php-java/powerpoint-fonts/) oldalt.

{{% /alert %}}

### **Téma‑betűhivatkozások feloldása**

Szöveg vizsgálatakor a [FontData::getFontName](https://reference.aspose.com/slides/php-java/aspose.slides/fontdata/) visszaadhat egy téma‑hivatkozást, például `+mn-lt`, ahelyett, hogy betűcsaládnevet adna vissza. Hívd meg a [FontData::getFontName](https://reference.aspose.com/slides/php-java/aspose.slides/fontdata/) metódust a megfelelő hatékony téma‑adatokkal, hogy feloldjad ezt a hivatkozást. A `+mj` és `+mn` előtagok a fő és a másodlagos betűkészletet választják; a `-lt`, `-ea` és `-cs` utótagok a latin, kelet‑ázsiai és összetett írásrendszer betűket választják.

Szerezz hatékony témát a [Slide::createThemeEffective](https://reference.aspose.com/slides/php-java/aspose.slides/slide/) metódussal azon objektumon, amelynek a témája a vizsgált szövegre vonatkozik. Általános szöveg esetén hívd meg ezt a metódust a dián, hogy a kontextus tartalmazza a dia örökölt témáját és a helyi felülírásokat. Elrendezést vagy master‑t vizsgálva használd annak saját hatékony témáját. Ne tételezd fel, hogy az első master témája minden diára érvényes.

Az alábbi példa létrehoz egy szövegrészt, amely kifejezetten a másodlagos Latin betűt hivatkozza. Egy slide‑betűkészletet inicializál a [OverrideTheme::initFontSchemeFromInherited](https://reference.aspose.com/slides/php-java/aspose.slides/overridetheme/) segítségével, és beállítja a fő és másodlagos Latin családokat `Arial`‑ra és `Calibri`‑ra, hogy az eredmény bemeneti fájl nélkül reprodukálható legyen.

```php
use aspose\slides\FontData;
use aspose\slides\Presentation;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $theme = $slide->getThemeManager()->getOverrideTheme();
    $theme->initFontSchemeFromInherited();
    $theme->getFontScheme()->getMajor()->setLatinFont(new FontData("Arial"));
    $theme->getFontScheme()->getMinor()->setLatinFont(new FontData("Calibri"));

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 20, 20, 400, 60);
    $shape->getTextFrame()->setText("Text using the minor theme font");

    $portion = $shape->getTextFrame()->getParagraphs()->get_Item(0)->getPortions()->get_Item(0);
    $portion->getPortionFormat()->setLatinFont(new FontData("+mn-lt"));

    $font = $portion->getPortionFormat()->getLatinFont();
    $effectiveTheme = $slide->createThemeEffective();
    echo $font->getFontName() . " -> " . $font->getFontName($effectiveTheme) . PHP_EOL;

    $explicitFont = new FontData("Verdana");
    echo $explicitFont->getFontName() . " -> " . $explicitFont->getFontName($effectiveTheme) . PHP_EOL;
} finally {
    $presentation->dispose();
}
```

A kimenet `+mn-lt -> Calibri`, majd `Verdana -> Verdana`. A tárolt hivatkozás változatlan marad, míg a kifejezett családnév változatlanul visszatér. Ha a rész `+mj-lt`‑t használna, ebben a témában `Arial`‑ra oldódna fel.

A témahivatkozás feloldása meghatározza a téma által megadott betűcsaládot. Nem ellenőrzi a betűk elérhetőségét vagy a renderelés során végbemenő betűcsere‑ vagy glyph‑fallback tényezőket. Lásd a [Font Selection Sequence](/slides/hu/php-java/font-selection-sequence/) és a [Font Substitution](/slides/hu/php-java/font-substitution/) oldalakat a különálló lépésekhez.

## **Téma másolása vagy alkalmazása**

Az alábbi munkafolyamatok különböző téma‑kapcsolt problémákat oldanak meg.

### **Külső téma alkalmazása egy masterhez tartozó diákra**

Használd a [MasterSlide::applyExternalThemeToDependingSlides](https://reference.aspose.com/slides/php-java/aspose.slides/masterslide/) metódust, ha egy PowerPoint témafájlt (`.thmx`) szeretnél egy adott masterhez tartozó diák újraformázásához használni. Válaszd ki a master‑t a [Presentation::getMasters](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/) gyűjteményből, amelyet a [MasterSlideCollection](https://reference.aspose.com/slides/php-java/aspose.slides/masterslidecollection/) képvisel, és add át a témafájl elérési útját a metódusnak.

A metódus a következő műveleteket hajtja végre:

1. Létrehoz egy új master‑diát a kiválasztott master alapján.
1. Alkalmazza a külső témát az új masterre.
1. Hozzárendeli az új master‑t minden olyan diához, amely korábban a kiválasztott masterhez tartozott.
1. Visszaadja az újonnan létrehozott [MasterSlide](https://reference.aspose.com/slides/php-java/aspose.slides/masterslide/) objektumot.

Az alábbi példa külső témát alkalmaz az első masterhez tartozó diákra, és elmenti a prezentációt:

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("presentation.pptx");
try {
    $selectedMaster = $presentation->getMasters()->get_Item(0);
    $themedMaster = $selectedMaster->applyExternalThemeToDependingSlides("corporate-theme.thmx");

    echo "Created master: " . java_values($themedMaster->getName()) . PHP_EOL;

    $presentation->save("presentation-with-external-theme.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

Érvénytelen, sérült vagy nem támogatott téma [PptxReadException](https://reference.aspose.com/slides/php-java/aspose.slides/pptxreadexception/)-t okozhat. Érvényesítsd a felhasználók által megadott útvonalakat, kezeld a fájlrendszer‑hozzáférési hibákat, és csak akkor mentsd a prezentációt, ha a téma sikeresen alkalmazásra került.

Csak a kiválasztott masterhez tartozó diákok kerülnek átállításra. Más master‑hez tartozó diákok megtartják a meglévő master‑eiket és témáikat. A téma‑tudatos színek, betűk, kitöltések, vonalak, háttér‑ és effektus‑stílusok a külső téma szerint kerülnek feloldásra. A közvetlenül hozzárendelt színek, betűk, kitöltések és egyéb explicit formázások változatlanok maradhatnak. Az elrendezés‑ és dia‑szintű felülírások szintén felülbírálhatják az új master‑ből örökölt értékeket.

A téma hivatkozhat olyan betűkre, amelyek nincsenek telepítve a futtatási környezetben. A konzisztens renderelés és export érdekében telepítsd a szükséges betűket, biztosítsd őket [egyedi betűforrások](/slides/hu/php-java/custom-font/) segítségével, vagy konfiguráld a [betűcsere](/slides/hu/php-java/font-substitution/) beállításait.

Ez egy közvetlen master‑szintű munkafolyamat: a metódus egy `.thmx` fájl elérési útját várja, és nem igényel manuális slide‑ vagy layout‑szintű téma‑felülírások létrehozását.

### **Különböző külső témák alkalmazása több‑master‑es prezentációban**

Ha a releváns master előre nem ismert, szerezd meg egy reprezentatív dia segítségével a [Slide::getLayoutSlide](https://reference.aspose.com/slides/php-java/aspose.slides/slide/) és a [LayoutSlide::getMasterSlide](https://reference.aspose.com/slides/php-java/aspose.slides/layoutslide/) metódusokkal. Tárold el az eredeti master referenciákat a témák alkalmazása előtt, mert minden hívás egy új master‑t hoz létre a prezentációban.

Az alábbi példa két szekcióból származó diák segítségével megtalálja a master‑eket, majd mindegyik csoporthoz különböző külső témát alkalmaz:

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("multi-master-presentation.pptx");
try {
    if (java_values($presentation->getSlides()->size()) < 5) {
        echo "The presentation does not contain the expected representative slides." . PHP_EOL;
    } else {
        $firstGroupMaster = $presentation->getSlides()->get_Item(0)->getLayoutSlide()->getMasterSlide();
        $secondGroupMaster = $presentation->getSlides()->get_Item(4)->getLayoutSlide()->getMasterSlide();

        if (java_values($firstGroupMaster->getSlideId()) === java_values($secondGroupMaster->getSlideId())) {
            echo "The representative slides use the same master." . PHP_EOL;
        } else {
            $firstThemedMaster = $firstGroupMaster->applyExternalThemeToDependingSlides("blue-theme.thmx");
            $secondThemedMaster = $secondGroupMaster->applyExternalThemeToDependingSlides("green-theme.thmx");

            echo "First themed master: " . java_values($firstThemedMaster->getName()) . PHP_EOL;
            echo "Second themed master: " . java_values($secondThemedMaster->getName()) . PHP_EOL;

            $presentation->save("multi-master-with-external-themes.pptx", SaveFormat::Pptx);
        }
    }
} finally {
    $presentation->dispose();
}
```

Az első hívás csak a `$firstGroupMaster`‑hez tartozó diákokra hat, a második csak a `$secondGroupMaster`‑hez. Más master‑hez tartozó diákok nincsenek újbóli stílusozva.

### **Forrástéma megőrzése diák áthelyezésekor**

Ha egy diát egy másik prezentációba szeretnél áthelyezni, miközben az eredeti megjelenését megőrzöd, klónozd a forrás‑master‑t a célprezentációba a [MasterSlideCollection::addClone](https://reference.aspose.com/slides/php-java/aspose.slides/masterslidecollection/) segítségével, majd klónozd a diát a [SlideCollection::addClone](https://reference.aspose.com/slides/php-java/aspose.slides/slidecollection/) és a klónozott master segítségével. Így a master, annak elrendezései és a kapcsolódó téma is átkerül.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$source = new Presentation("source-theme.pptx");
try {
    $target = new Presentation("target.pptx");
    try {
        $sourceSlide = $source->getSlides()->get_Item(0);

        $sourceMaster = $sourceSlide->getLayoutSlide()->getMasterSlide();
        $clonedMaster = $target->getMasters()->addClone($sourceMaster);

        $target->getSlides()->addClone($sourceSlide, $clonedMaster, true);

        $target->save("theme-preserved.pptx", SaveFormat::Pptx);
    } finally {
        $target->dispose();
    }
} finally {
    $source->dispose();
}
```

Ez a preferált munkafolyamat, ha a forrásdia meg kell, hogy ugyanúgy nézzen ki a célhelyen is. A tartalom egyszerű klónozása egy nem kapcsolódó cél‑masterre megváltoztathatja a téma‑vezérelt színeket, betűket, háttereket és effekteket.

### **Témaértékek alkalmazása meglévő diára**

Ha a cél‑dia a saját master‑én és elrendezésén marad, inicializálj egy dia‑szintű felülírást a forrástémából. A [OverrideTheme::initColorSchemeFrom](https://reference.aspose.com/slides/php-java/aspose.slides/overridetheme/), a [OverrideTheme::initFontSchemeFrom](https://reference.aspose.com/slides/php-java/aspose.slides/overridetheme/) és a [OverrideTheme::initFormatSchemeFrom](https://reference.aspose.com/slides/php-java/aspose.slides/overridetheme/) metódusok másolják a három fő téma‑komponenst a felülírásba.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$source = new Presentation("source-theme.pptx");
try {
    $target = new Presentation("target.pptx");
    try {
        $targetSlide = $target->getSlides()->get_Item(0);

        $overrideTheme = $targetSlide->getThemeManager()->getOverrideTheme();
        $overrideTheme->initColorSchemeFrom($source->getMasterTheme()->getColorScheme());
        $overrideTheme->initFontSchemeFrom($source->getMasterTheme()->getFontScheme());
        $overrideTheme->initFormatSchemeFrom($source->getMasterTheme()->getFormatScheme());

        $target->save("theme-applied-to-slide.pptx", SaveFormat::Pptx);
    } finally {
        $target->dispose();
    }
} finally {
    $source->dispose();
}
```

Ez megváltoztatja az adott dia által használt témát anélkül, hogy a többi dia által örökölt témát érintené. A helyi felülírás eltávolításához és az örökölt értékek visszaállításához hívd meg az [OverrideTheme::clear](https://reference.aspose.com/slides/php-java/aspose.slides/overridetheme/) metódust.

### **Téma‑felülírás alkalmazása egy elrendezésre**

Az elrendezés‑szintű felülírás azokra a diákra vonatkozik, amelyek azt az elrendezést használják, hacsak egy adott dia saját felülírást nem tartalmaz. Az ugyanazok a inicializációs metódusok a [LayoutSlideThemeManager](https://reference.aspose.com/slides/php-java/aspose.slides/layoutslidethememanager/) segítségével is használhatók:

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$source = new Presentation("source-theme.pptx");
try {
    $target = new Presentation("target.pptx");
    try {
        $targetSlide = $target->getSlides()->get_Item(0);
        
        $overrideTheme = $targetSlide->getLayoutSlide()->getThemeManager()->getOverrideTheme();
        $overrideTheme->initColorSchemeFrom($source->getMasterTheme()->getColorScheme());
        $overrideTheme->initFontSchemeFrom($source->getMasterTheme()->getFontScheme());
        $overrideTheme->initFormatSchemeFrom($source->getMasterTheme()->getFormatScheme());

        $target->save("theme-applied-to-layout.pptx", SaveFormat::Pptx);
    } finally {
        $target->dispose();
    }
} finally {
    $source->dispose();
}
```

Használj master‑ vagy prezentáció‑szintű témát, ha sok elrendezésnek és diáknak ugyanazt az alaptervet kell megosztania; egy elrendezés‑felülírást, ha egy elrendezés‑családnak különböző stílusokra van szüksége; és egy dia‑felülírást csak valódi kivételekhez. A túlzott dia‑szintű felülírások megnehezítik a későbbi globális téma‑változások előrejelzését.

## **Téma háttérstílusok frissítése**

A téma háttér‑kitöltései a [FormatScheme::getBackgroundFillStyles](https://reference.aspose.com/slides/php-java/aspose.slides/formatscheme/)‑ben vannak tárolva. A PowerPoint a felhasználói felületen több háttér‑választást kínálhat, mint a ténylegesen tárolt kitöltés‑definíciók száma, mivel a felület kombinálhatja a téma‑kitöltéseket a téma‑színekkel és egyéb stílushivatkozásokkal.

![PowerPoint háttérstílus galéria egy prezentációs témához](presentation-design_8.png)

Mielőtt háttérstílust használnál, vizsgáld meg a tárolt gyűjteményt és az aktuális [Background::getStyleIndex](https://reference.aspose.com/slides/php-java/aspose.slides/background/) értéket. A `0` index azt jelenti, hogy nincs téma‑kitöltés; a pozitív értékek téma‑háttér‑stílus‑referenciák. Ez eltér attól, amikor a PHP‑gyűjteményben indexelünk, ahol a `get_Item(0)` az első tárolt elemet jelenti. Ne feltételezd, hogy minden prezentáció ugyanannyi háttér‑kitöltés‑stílussal rendelkezik.

Az alábbi példa jelentést készít a rendelkezésre álló háttér‑kitöltések számáról, egy téma‑háttér‑referenciát ad az első master‑nek, majd elmenti a prezentációt:

```php
use aspose\slides\BackgroundType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("input.pptx");
try {
    $backgroundStyleCount = java_values($presentation->getMasterTheme()->getFormatScheme()->getBackgroundFillStyles()->size());
    echo "Background fill styles: " . $backgroundStyleCount . PHP_EOL;
    if ($backgroundStyleCount === 0) {
        throw new RuntimeException("The presentation theme does not contain background fill styles.");
    }

    $masterSlide = $presentation->getMasters()->get_Item(0);
    $masterSlide->getBackground()->setType(BackgroundType::Themed);
    $masterSlide->getBackground()->setStyleIndex(1);

    $presentation->save("theme-background.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

A látható eredmény a master által hivatkozott téma‑bejegyzéstől, valamint az elrendezés‑ vagy dia‑szintű háttér‑felülírásoktól függ. Ha egy dia saját háttérrel rendelkezik, a csak a master háttér módosítása nem feltétlenül változtatja meg azt a diát. Használd a [Background::getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/background/)‑t, ha a végső, öröklődés után alkalmazott háttérre van szükséged.

{{% alert color="warning" title="Warning" %}}

Ne keverd a stílusindexet a nulla‑bázisú gyűjtemény‑indexeléssel. Kerüld a különböző fájlokból eredő stílusszámok kódba kemény beágyazását, mivel a téma‑stílusdefiníciók prezentációnként eltérnek.

{{% /alert %}}

{{% alert color="info" title="Tip" %}}

Közvetlen háttérformázáshoz és háttér‑öröklődéshez lásd a [Presentation Background](/slides/hu/php-java/presentation-background/) oldalt.

{{% /alert %}}

## **Témaeffektusok frissítése**

A téma‑formátumsémája különálló kitöltés‑, vonal‑ és effektus‑stílus‑gyűjteményeket tartalmaz, amelyeket a [FormatScheme::getFillStyles](https://reference.aspose.com/slides/php-java/aspose.slides/formatscheme/), a [FormatScheme::getLineStyles](https://reference.aspose.com/slides/php-java/aspose.slides/formatscheme/) és a [FormatScheme::getEffectStyles](https://reference.aspose.com/slides/php-java/aspose.slides/formatscheme/) exponálnak. A tipikus Office‑témák gyakran három fő stílusbejegyzést tartalmaznak, amelyek vizuálisan a finom, közepes és erőteljes formázásnak felelnek meg, de a kódnak minden gyűjteményt vizsgálni kell, ahelyett, hogy rögzített számra számítana.

![Finom, közepes és erőteljes témaeffektek ugyanazon alakzaton](presentation-design_10.png)

PHP‑ben ezeknek a gyűjteményeknek az indexelése nulla‑bázisú: a `get_Item(0)` az első tárolt stílust, a `get_Item(2)` a harmadikat jelenti. Egy alakzat stílus‑referencia‑indexei egy külön koncepció, amely a [ShapeStyle](https://reference.aspose.com/slides/php-java/aspose.slides/shapestyle/)‑ben érhető el. Egy téma‑stílus módosítása azokat az alakzatokat érinti, amelyek hivatkoznak arra; a közvetlen formázással rendelkező alakzatok változatlanok maradhatnak.

Az alábbi példa ellenőrzi, hogy a szükséges stílusbejegyzések léteznek‑e, módosítja az első vonal‑stílust, a harmadik kitöltés‑stílust, engedélyezi a külső árnyékot a harmadik effektus‑stílusban, és elmenti az eredményt:

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("Subtle_Moderate_Intense.pptx");
try {
    $formatScheme = $presentation->getMasterTheme()->getFormatScheme();
    if (java_values($formatScheme->getLineStyles()->size()) < 1 || java_values($formatScheme->getFillStyles()->size()) < 3 || java_values($formatScheme->getEffectStyles()->size()) < 3) {
        throw new RuntimeException("The theme does not contain the style entries required by this example.");
    }

    $formatScheme->getLineStyles()->get_Item(0)->getFillFormat()->setFillType(FillType::Solid);
    $formatScheme->getLineStyles()->get_Item(0)->getFillFormat()->getSolidFillColor()->setColor(java("java.awt.Color")->RED);
    $formatScheme->getFillStyles()->get_Item(2)->setFillType(FillType::Solid);
    $formatScheme->getFillStyles()->get_Item(2)->getSolidFillColor()->setColor(new Java("java.awt.Color", 34, 139, 34));
    $effectFormat = $formatScheme->getEffectStyles()->get_Item(2)->getEffectFormat();
    $effectFormat->enableOuterShadowEffect();
    $effectFormat->getOuterShadowEffect()->setDistance(10.0);

    $presentation->save("theme-effects.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

Az ezekre a helyekre hivatkozó alakzatok esetén az első téma‑vonal‑stílus piros lesz, a harmadik téma‑kitöltés‑stílus szilárd erdőzöld, és a harmadik effektus‑stílus egy 10 pont távolságú külső árnyékot kap. A pontos vizuális eredmény továbbra is attól függ, hogy mely helyeket hivatkozik az egyes alakzat, és hogy a közvetlen formázás felülírja‑e a témát.

![Téma‑effektus‑stílusok módosítás után: vonal, kitöltés és árnyék beállítások](presentation-design_11.png)

## **Kitöltési és vonal‑stílusok kiválasztása alakzatra**

Az alakzat a [ShapeStyle::setFillStyleIndex](https://reference.aspose.com/slides/php-java/aspose.slides/shapestyle/#setFillStyleIndex) és a [ShapeStyle::setLineStyleIndex](https://reference.aspose.com/slides/php-java/aspose.slides/shapestyle/#setLineStyleIndex) metódusok segítségével függetlenül választhatja ki saját kitöltését és körvonalát. Mindkét metódus esetén az `1` index az első bejegyzést jelöli a megfelelő téma‑gyűjteményben (`get_Item(0)`), a `2` index a másodikat (`get_Item(1)`).

Az alábbi példa két kitöltési stílust (arany és égkék) és két vonal‑stílust (sötétkék 6 pt, sötétvörös 12 pt) hoz létre egy új prezentáció alapértelmezett témájában. A diát három szakaszban menti, hogy össze tudd hasonlítsd az eredményeket a PowerPoint‑ban.

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $styles = $presentation->getMasterTheme()->getFormatScheme();

    $goldFill = $styles->getFillStyles()->get_Item(0);
    $goldFill->setFillType(FillType::Solid);
    $goldFill->getSolidFillColor()->setColor(new Java("java.awt.Color", 255, 215, 0));
    $blueFill = $styles->getFillStyles()->get_Item(1);
    $blueFill->setFillType(FillType::Solid);
    $blueFill->getSolidFillColor()->setColor(new Java("java.awt.Color", 135, 206, 235));

    $thinLine = $styles->getLineStyles()->get_Item(0);
    $thinLine->getFillFormat()->setFillType(FillType::Solid);
    $thinLine->getFillFormat()->getSolidFillColor()->setColor(new Java("java.awt.Color", 0, 0, 139));
    $thinLine->setWidth(6);
    $thickLine = $styles->getLineStyles()->get_Item(1);
    $thickLine->getFillFormat()->setFillType(FillType::Solid);
    $thickLine->getFillFormat()->getSolidFillColor()->setColor(new Java("java.awt.Color", 139, 0, 0));
    $thickLine->setWidth(12);

    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();
    $left = $shapes->addAutoShape(ShapeType::Rectangle, 100, 205, 200, 130);
    $right = $shapes->addAutoShape(ShapeType::Rectangle, 420, 205, 200, 130);
    $left->getShapeStyle()->setFillStyleIndex(1);
    $right->getShapeStyle()->setFillStyleIndex(2);
    $left->getShapeStyle()->setLineStyleIndex(1);
    $right->getShapeStyle()->setLineStyleIndex(1);
    $presentation->save("01-initial.pptx", SaveFormat::Pptx);

    $right->getShapeStyle()->setLineStyleIndex(2);
    $presentation->save("02-line-changed.pptx", SaveFormat::Pptx);

    $goldFill->getSolidFillColor()->setColor(new Java("java.awt.Color", 46, 139, 87));
    $presentation->save("03-theme-changed.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

| Kezdeti stílusok | A jobb körvonal módosítása | Az első téma‑kitöltés szerkesztése |
|:---:|:---:|:---:|
| ![Arany és égkék téglalapok, illeszkedő vékony sötétkék körvonalakkal](theme-style-initial.png) | ![Az égkék téglalap most vastag sötétvörös körvonalat kap](theme-style-line-changed.png) | ![A bal téglalap most zöld, a körvonalak változatlanok](theme-style-fill-changed.png) |

A különböző vonal‑stílus kiválasztása csak a jobb téglalap körvonalát változtatja. Az első téma‑kitöltés szerkesztése minden olyan alakzatot frissít, amely azt használja. Itt csak a bal téglalap válik zöldre.

Egy meglévő alakzaton egy helyi kitöltési szín, vonalszín vagy vonalvastagság felülírhatja a téma‑stílus megfelelő részét. Ha egy stílusindex módosítása nem hoz látható változást, ellenőrizd az alakzat [közvetlen formázását](/slides/hu/php-java/shape-formatting/).

## **Megállapítás, hogy egy hatékony szilárd kitöltés téma‑színt használ‑e**

Egy kitöltés tárolható közvetlenül egy objektumon, vagy örökölhető egy bekezdéstől, elrendezéstől, master‑től, téma‑stílustól vagy egyéb formázási szintről. Hívd meg a [FillFormat::getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/fillformat/) metódust, hogy ezt a hierarchiát egyetlen változhatatlan hatékony kitöltési adatba feloldja. Először ellenőrizd a `getFillType` eredményét. Csak ha az `FillType::Solid`, olvasd a szilárd‑kitöltés tulajdonságait.

Szilárd kitöltés esetén a `getSolidFillColor` visszaadja a végső renderelt RGB‑értéket az öröklődés, a téma‑lekérdezés és a színtranszformációk alkalmazása után. A `getSolidFillSchemeColor` metódus a megfelelő logikai [SchemeColor](https://reference.aspose.com/slides/php-java/aspose.slides/schemecolor/) helyet adja vissza, például `Text1` vagy `Accent6`. A `SchemeColor::NotDefined` érték azt jelenti, hogy a hatékony szilárd kitöltés nem egy séma‑színen alapul. Egy olyan munkafolyamatban, ahol a kitöltések vagy téma‑színek, vagy közvetlen RGB‑színek, ez az érték közvetlen RGB‑kitöltést jelöl.

Ne csak a helyi [ColorFormat::getSchemeColor](https://reference.aspose.com/slides/php-java/aspose.slides/colorformat/) értéket használd a kitöltés osztályozásához. Például egy szövegrésznek nincs helyi séma‑színe (`NotDefined`), de a hatékony kitöltése örökölhet téma‑színt, és `Text1` vagy `Accent6`‑ra feloldódik. Ezzel szemben a `getSolidFillSchemeColor` megmondja, mely logikai téma‑hely hozta létre a hatékony színt, de nem jelzi, hogy ez a hely honnan származik (objektum, bekezdés, elrendezés, master vagy más szint).

Az alábbi példa betölti a prezentációt, ellenőrzi a forma‑ és szövegrész‑kitöltéseket, kiírja minden végső RGB‑értéket és a hozzá tartozó séma‑színt, valamint megjelöli azokat a szilárd kitöltéseket, amelyek nem követik a téma‑szín‑változtatásokat:

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SchemeColor;

$auditFill = function (string $objectName, $localFill): void {
    $effectiveFill = $localFill->getEffective();

    if (java_values($effectiveFill->getFillType()) != FillType::Solid) {
        echo $objectName . ": fill type = " . java_values($effectiveFill->getFillType()) . "; not a solid fill." . PHP_EOL;
        return;
    }

    $rgb = $effectiveFill->getSolidFillColor();
    $effectiveSchemeColor = java_values($effectiveFill->getSolidFillSchemeColor());
    $localSchemeColor = java_values($localFill->getSolidFillColor()->getSchemeColor());

    echo sprintf("%s: RGB = #%02X%02X%02X", $objectName, java_values($rgb->getRed()), java_values($rgb->getGreen()), java_values($rgb->getBlue())) . PHP_EOL;
    echo $objectName . ": local scheme = " . $localSchemeColor . ", effective scheme = " . $effectiveSchemeColor . PHP_EOL;

    if ($effectiveSchemeColor == SchemeColor::NotDefined) {
        echo $objectName . ": direct RGB or another non-scheme fill; audit as theme-independent." . PHP_EOL;
    } else {
        echo $objectName . ": theme-dependent through " . $effectiveSchemeColor . "." . PHP_EOL;
    }
};

$autoShapeClass = new JavaClass("com.aspose.slides.AutoShape");
$presentation = new Presentation("input.pptx");
try {
    $slideCount = java_values($presentation->getSlides()->size());
    for ($slideIndex = 0; $slideIndex < $slideCount; $slideIndex++) {
        $slide = $presentation->getSlides()->get_Item($slideIndex);

        $shapeCount = java_values($slide->getShapes()->size());
        for ($shapeIndex = 0; $shapeIndex < $shapeCount; $shapeIndex++) {
            $shape = $slide->getShapes()->get_Item($shapeIndex);
            $shapeName = "Slide " . ($slideIndex + 1) . ", shape " . ($shapeIndex + 1);
            $auditFill($shapeName, $shape->getFillFormat());

            if (java_instanceof($shape, $autoShapeClass)) {
                $paragraphCount = java_values($shape->getTextFrame()->getParagraphs()->getCount());
                for ($paragraphIndex = 0; $paragraphIndex < $paragraphCount; $paragraphIndex++) {
                    $paragraph = $shape->getTextFrame()->getParagraphs()->get_Item($paragraphIndex);

                    $portionCount = java_values($paragraph->getPortions()->getCount());
                    for ($portionIndex = 0; $portionIndex < $portionCount; $portionIndex++) {
                        $portion = $paragraph->getPortions()->get_Item($portionIndex);
                        $portionName = $shapeName . ", paragraph " . ($paragraphIndex + 1) . ", portion " . ($portionIndex + 1);
                        $auditFill($portionName, $portion->getPortionFormat()->getFillFormat());
                    }
                }
            }
        }
    }
} finally {
    $presentation->dispose();
}
```

A `NotDefined` ág egy audit listát ad a szilárd kitöltésekről, amelyek nem fognak reagálni a téma‑színhelyek változására. Ezeket az objektumokat akkor ellenőrizd, amikor a prezentációnak új márkastratégiát kell követnie. A jelentett RGB‑érték továbbra is a jelenlegi megjelenést mutatja, míg a séma‑érték magyarázza, hogy a megjelenés kapcsolódik‑e a témához.

A hatékony‑formátum objektumok pillanatképek. Miután megváltoztattad a prezentáció témáját, egy téma‑felülírást vagy bármely öröklött formázást, hívd meg újra a `getEffective`‑et, és olvasd ki az új hatékony kitöltési adatot, mielőtt összehasonlítanád vagy jelentené a színeket.

## **Hatékony témaértékek olvasása**

A nyers témaobjektumok azt mutatják, hogy mi van definiálva egy adott szinten. A hatékony értékek azt mutatják, hogy egy dia vagy alakzat valójában mit használ az öröklődés és a helyi felülírások feloldása után. Diára a [BaseOverrideThemeManager::createThemeEffective](https://reference.aspose.com/slides/php-java/aspose.slides/baseoverridethememanager/) hívása, háttérre a [Background::getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/background/), kitöltésre pedig a [FillFormat::getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/fillformat/) használható.

Az alábbi példa beolvassa a hatékony témát, a háttért és az első forma kitöltését egy diához:

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;

$presentation = new Presentation("input.pptx");
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $effectiveTheme = $slide->getThemeManager()->createThemeEffective();
    $effectiveBackground = $slide->getBackground()->getEffective();

    echo "Effective major Latin font: " . $effectiveTheme->getFontScheme()->getMajor()->getLatinFont()->getFontName() . PHP_EOL;
    echo "Effective minor Latin font: " . $effectiveTheme->getFontScheme()->getMinor()->getLatinFont()->getFontName() . PHP_EOL;
    echo "Effective background fill type: " . java_values($effectiveBackground->getFillFormat()->getFillType()) . PHP_EOL;

    if (java_values($slide->getShapes()->size()) > 0) {
        $effectiveFill = $slide->getShapes()->get_Item(0)->getFillFormat()->getEffective();
        echo "First shape effective fill type: " . java_values($effectiveFill->getFillType()) . PHP_EOL;
        if (java_values($effectiveFill->getFillType()) == FillType::Solid) {
            $effectiveColor = $effectiveFill->getSolidFillColor();
            echo sprintf("First shape effective fill color: A=%d, R=%d, G=%d, B=%d", java_values($effectiveColor->getAlpha()), java_values($effectiveColor->getRed()), java_values($effectiveColor->getGreen()), java_values($effectiveColor->getBlue())) . PHP_EOL;
        }
    }
} finally {
    $presentation->dispose();
}
```

Használd a hatékony adatokat renderelési diagnosztikához, validáláshoz és összehasonlításokhoz. Ha csak a [Presentation::getMasterTheme](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/)‑t vizsgálod, kihagyhatsz egy master‑, layout‑, slide‑ vagy shape‑felülírást, amely megváltoztatja a végső megjelenést.

## **GYIK**

**Az külső téma alkalmazása minden diára a prezentációban hat?**

Nem. A [MasterSlide::applyExternalThemeToDependingSlides](https://reference.aspose.com/slides/php-java/aspose.slides/masterslide/) csak azoknak a diáknak a master‑t cseréli, amelyek az adott master‑hez tartoznak. A más master‑t használó diák megtartják a meglévő témáikat.

**Alkalmazhatok témát egyetlen diára anélkül, hogy a master‑t módosítanám?**

Igen. Használd a dia [SlideThemeManager](https://reference.aspose.com/slides/php-java/aspose.slides/slidethememanager/)‑ét, és inicializáld a felülírási témát. A változás csak arra a diára vonatkozik; a többi dia továbbra is a meglévő témáit örökli.

**Mi a legbiztonságosabb módja egy téma átvitelének az egyik prezentációból a másikba?**

Amikor egy diát áthelyezel, és meg akarod őrizni a forrás‑megjelenést, klónozd a forrás‑master‑t a célba, majd klónozd a diát a master‑rel a [MasterSlideCollection::addClone](https://reference.aspose.com/slides/php-java/aspose.slides/masterslidecollection/) és a [SlideCollection::addClone](https://reference.aspose.com/slides/php-java/aspose.slides/slidecollection/) segítségével. Így a master, az elrendezések és a téma együtt marad.

**Hogyan láthatom a hatékony értékeket az öröklődés és a felülírások után?**

Használd a [BaseOverrideThemeManager::createThemeEffective](https://reference.aspose.com/slides/php-java/aspose.slides/baseoverridethememanager/) metódust egy dia vagy layout téma esetén, valamint a megfelelő hatékony‑adat metódusokat a formátumobjektumokhoz, mint a [Background::getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/background/) és a [FillFormat::getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/fillformat/). Ezek az API‑k a feloldott értékeket adják vissza az öröklődés és a felülírások alkalmazása után.