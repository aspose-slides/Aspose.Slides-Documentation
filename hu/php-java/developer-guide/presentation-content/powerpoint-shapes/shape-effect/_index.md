---
title: Alakzat effektusok alkalmazása prezentációkban PHP-vel
linktitle: Alakzat effektus
type: docs
weight: 30
url: /hu/php-java/shape-effect/
keywords:
- alakzat effektus
- árnyék effektus
- reflexiós effektus
- fénykibújás effektus
- lágy szélek effektus
- effektus formátum
- PowerPoint
- prezentáció
- PHP
- Aspose.Slides
description: "Alakítsa át PPT és PPTX fájljait fejlett alakzat effektusokkal az Aspose.Slides for PHP via Java segítségével — hozzon létre lenyűgöző, professzionális diákat néhány másodperc alatt."
---
## **Bevezetés**

Miközben a PowerPoint effektusok segítségével egy alakzatot kiemelhetünk, ezek különböznek a [kitöltésektől](/slides/hu/php-java/shape-formatting/#gradient-fill) vagy vonalvonalaktól. A PowerPoint effektusok használatával meggyőző reflexiókat hozhat létre egy alakzaton, elterjesztheti az alakzat fénykibújását stb.

![Shape effect](shape-effect.png)

A PowerPoint hat effektust biztosít, amelyeket alakzatokra lehet alkalmazni. Egy vagy több effektust is alkalmazhat egy alakzatra.

Az effektusok egyes kombinációi jobban néznek ki, mint mások. Emiatt a PowerPoint **Preset** (Előre beállított) beállításokat kínál. Az Előre beállított opciók két vagy több effektus kombinációi, amelyekről tudják, hogy jól mutatnak. Így, ha egy előre beállítást választ, nem kell időt vesztegetnie a különböző effektusok tesztelésével vagy kombinálásával, hogy jó kombinációt találjon.

Az Aspose.Slides a [EffectFormat](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/) osztályon belül tulajdonságokat és metódusokat biztosít, amelyek lehetővé teszik, hogy ugyanazokat az effektusokat alkalmazza a PowerPoint prezentációk alakzataira.

## **Árnyék hatás alkalmazása**

Az Aspose.Slides for PHP via Java külső és belső árnyékot támogat alakzatokhoz. Testreszabhatja a színüket, irányukat, távolságukat és a homálysági sugárukat, hogy megfeleljenek a prezentációja tervezésének.

### **Külső árnyék alkalmazása**

Használjon külső árnyékot, hogy egy kártya vagy panel kiemelkedjen a dia háttérrel szemben. Az árnyék túlnyúlik az alakzat szélén, így az alakzat a dia fölé emelkedettnek tűnik. Állítsa be a színét, irányát, távolságát és homálysági sugárát, hogy megfeleljen a sablon megvilágításának és stílusának.

Ez a PHP kód megmutatja, hogyan kell alkalmazni a [külső árnyék hatás](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getOuterShadowEffect) egy téglalapra:

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::RoundCornerRectangle, 20, 20, 200, 100);
    $shape->getEffectFormat()->enableOuterShadowEffect();
    $shadowColor = new Java("java.awt.Color", 169, 169, 169);
    $shape->getEffectFormat()->getOuterShadowEffect()->getShadowColor()->setColor($shadowColor);
    $shape->getEffectFormat()->getOuterShadowEffect()->setDistance(10);
    $shape->getEffectFormat()->getOuterShadowEffect()->setDirection(45);

    $presentation->save("shadow_effect.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

![Shadow effect](shadow_effect.png)

#### **Az árnyék irányának szabályozása alakzat forgatása esetén**

Alapértelmezés szerint a külső árnyék az alakzattal együtt forog. Ahhoz, hogy a különböző forgatású alakzatok ugyanabból az irányból legyenek megvilágítva, hívja a [setRotateShadowWithShape](https://reference.aspose.com/slides/php-java/aspose.slides/outershadow/#setRotateShadowWithShape) metódust `false` értékkel, és használja a [setDirection](https://reference.aspose.com/slides/php-java/aspose.slides/outershadow/#setDirection) metódust, hogy az árnyékok ugyanazt az irányt kapják.

A példa két kék nyilat hoz létre szürke árnyékokkal, amelyek 42 ponttal jobbra vannak eltolva (0°). Ezután megkettőzi a diát, és mindkét nyilat 90°-kal az óramutató járásával megegyező irányba forgatja.

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $before = $presentation->getSlides()->get_Item(0);
    
    $left = $before->getShapes()->addAutoShape(ShapeType::RightArrow, 55, 130, 110, 60);
    $left->getFillFormat()->setFillType(FillType::Solid);
    $fillColor = new Java("java.awt.Color", 70, 130, 180);
    $left->getFillFormat()->getSolidFillColor()->setColor($fillColor);
    $left->getLineFormat()->getFillFormat()->setFillType(FillType::NoFill);

    $left->getEffectFormat()->enableOuterShadowEffect();
    $shadow = $left->getEffectFormat()->getOuterShadowEffect();
    $shadow->getShadowColor()->setColor(java("java.awt.Color")->GRAY);
    $shadow->setDirection(0);
    $shadow->setDistance(42);
    $shadow->setBlurRadius(0);
    $shadow->setRotateShadowWithShape(true);

    $right = $before->getShapes()->addClone($left);
    $right->setX(395);
    $right->getEffectFormat()->getOuterShadowEffect()->setRotateShadowWithShape(false);

    $after = $presentation->getSlides()->addClone($before);
    foreach ($after->getShapes()->toArray() as $arrow) {
        $arrow->setRotation(90);
    }

    $presentation->save("arrow_shadows.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

A második dián a bal nyíl lefelé vet árnyékot, míg a jobb nyíl továbbra is jobbra vet. A beállított irány mindkét árnyéknál 0° marad.

![PowerPoint megjelenítés 90° forgatás előtt és után. Mindkét árnyék jobbra indul. Forgatás után az árnyék a balra mutató nyíl alá kerül, és a jobb nyíl jobb oldalán marad.](arrow-shadow-rotation.png)

### **Belső árnyék alkalmazása**

Ha egy sablon vizuális stílusát akarja reprodukálni, használjon belső árnyékot, hogy a kártya vagy panel recesszív megjelenést kapjon. A külső árnyék az alakzat külső részén terjed, és emelkedett hatást kölcsönöz, míg a belső árnyék az élek belsejét árnyékolja.

Hívja meg a [enableInnerShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#enableInnerShadowEffect) metódust, majd konfigurálja a [getInnerShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getInnerShadowEffect) által visszaadott árnyékot. A nagyobb homálysági sugárértékek lágyabb éleket eredményeznek.

Ez a PHP példa egy világoskék kártyát hoz létre sötétszürke belső árnyékkal, és PPTX fájlként menti. Az árnyék iránya 225 fok, távolsága 7 pont, a homálysági sugár pedig 6 pont:

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 20, 20, 200, 100);
    $shape->getFillFormat()->setFillType(FillType::Solid);
    $fillColor = new Java("java.awt.Color", 173, 216, 230);
    $shape->getFillFormat()->getSolidFillColor()->setColor($fillColor);
    $shape->getLineFormat()->getFillFormat()->setFillType(FillType::NoFill);

    $shape->getEffectFormat()->enableInnerShadowEffect();
    $shadow = $shape->getEffectFormat()->getInnerShadowEffect();
    $shadowColor = new Java("java.awt.Color", 105, 105, 105);
    $shadow->getShadowColor()->setColor($shadowColor);
    $shadow->setDirection(225);
    $shadow->setDistance(7);
    $shadow->setBlurRadius(6);

    $presentation->save("inner_shadow_effect.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

![Világoskék téglalap belső árnyékkal](inner_shadow_effect.png)

A belső árnyék eltávolításához hívja meg a [disableInnerShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disableInnerShadowEffect) metódust az alakzat effektusformátumán.

### **Előre beállított árnyék alkalmazása, módosítása és eltávolítása**

Hívja meg a [enablePresetShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#enablePresetShadowEffect) metódust, hogy engedélyezze az előre beállított árnyékot. Használja a [setPreset](https://reference.aspose.com/slides/php-java/aspose.slides/presetshadow/#setPreset) metódust egy [PresetShadowType](https://reference.aspose.com/slides/php-java/aspose.slides/presetshadowtype/) kiválasztásához, vagy válasszon egy másik stílust ugyanazon alakzaton. A [disablePresetShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disablePresetShadowEffect) metódus eltávolítja az árnyékot, miközben megőrzi a kitöltést és a vonalat.

Ez a PHP példa a téglalapot minden egyes első három szakasz után klónozza, hogy össze tudja hasonlítani a négy szakaszt egymás mellett egy dián. Mindkét árnyék 10 ponttal van eltolva. A 225°‑os irány az első árnyékot a téglalap felett és balra helyezi, a 45°‑os irány a másodikat alul és jobbra.

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\PresetShadowType;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;
use aspose\slides\SlideSizeScaleType;

$presentation = new Presentation();
try {
    $presentation->getSlideSize()->setSize(800, 120, SlideSizeScaleType::DoNotScale);
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    $shape = $shapes->addAutoShape(ShapeType::Rectangle, 15, 30, 170, 60);
    $shape->getFillFormat()->setFillType(FillType::Solid);
    $fillColor = new Java("java.awt.Color", 70, 130, 180);
    $shape->getFillFormat()->getSolidFillColor()->setColor($fillColor);
    $lineFill = $shape->getLineFormat()->getFillFormat();
    $lineFill->setFillType(FillType::Solid);
    $lineColor = new Java("java.awt.Color", 0, 0, 139);
    $lineFill->getSolidFillColor()->setColor($lineColor);
    $shape->getTextFrame()->setText("No shadow");
    $paragraph = $shape->getTextFrame()->getParagraphs()->get_Item(0);
    $paragraph->getParagraphFormat()->getDefaultPortionFormat()->setFontHeight(14);
    $shapes->addClone($shape);

    $shape->setX(215);
    $effects = $shape->getEffectFormat();
    $effects->enablePresetShadowEffect();
    $shadow = $effects->getPresetShadowEffect();
    $shadow->setPreset(PresetShadowType::TopLeftDropShadow);
    $shadow->setDistance(10);
    $shadow->setDirection(225);
    $shape->getTextFrame()->setText("TopLeftDropShadow");
    $shapes->addClone($shape);

    $shape->setX(415);
    $shadow->setPreset(PresetShadowType::BottomRightDropShadow);
    $shadow->setDirection(45);
    $shape->getTextFrame()->setText("BottomRightDropShadow");
    $shapes->addClone($shape);

    $shape->setX(615);
    $effects->disablePresetShadowEffect();
    $shape->getTextFrame()->setText("No shadow");

    $presentation->save("preset_shadows.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

| Eredeti | Első előre beállítás | Második előre beállítás | Eltávolítás után |
| :---: | :---: | :---: | :---: |
| ![Nincs árnyék](preset_shadow_original.png) | ![Bal felső eső árnyék](preset_shadow_top_left.png) | ![Jobb alsó eső árnyék](preset_shadow_bottom_right.png) | ![Nincs árnyék eltávolítás után](preset_shadow_removed.png) |

## **Reflexiós hatás alkalmazása**

A reflexiós hatás alkalmazásához az Aspose.Slides for PHP via Java-ban hozzáadhat tükörszerű reflexiót alakzatokhoz, beállítva a távolság, átlátszóság és méret paramétereit. Ez a hatás javítja a prezentációk esztétikáját, szebbé és kifinomultabbá téve az alakzatokat. Egyszerű kóddal könnyen megvalósítható, gyorsan alkalmazható több elemre a konzisztens dizájn érdekében.

Ez a PHP kód megmutatja, hogyan kell alkalmazni a [reflexiós hatás](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getReflectionEffect) egy alakzatra:

```php
use aspose\slides\Presentation;
use aspose\slides\RectangleAlignment;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::RoundCornerRectangle, 20, 20, 200, 100);
    $shape->getEffectFormat()->enableReflectionEffect();
    $shape->getEffectFormat()->getReflectionEffect()->setRectangleAlign(RectangleAlignment::Bottom);
    $shape->getEffectFormat()->getReflectionEffect()->setDirection(90);
    $shape->getEffectFormat()->getReflectionEffect()->setDistance(40);
    $shape->getEffectFormat()->getReflectionEffect()->setBlurRadius(2);

    $presentation->save("reflection_effect.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

![Reflection effect](reflection_effect.png)

## **Fénykibújás hatás alkalmazása**

A fénykibújás hatás alkalmazásához az Aspose.Slides for PHP via Java-ban hozzáadhat egy lágy, ragyogó aurát alakzatok köré, beállítva például a színt és a méretet. Ez a hatás segít kiemelni az alakzatokat, és vonzó, szemnek jutó vizuális elemet ad a prezentációnak. Könnyen megvalósítható minimális kóddal, javítva a diák általános megjelenését.

Ez a PHP kód megmutatja, hogyan kell alkalmazni a [fénykibújás hatás](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getGlowEffect) egy alakzatra:

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::RoundCornerRectangle, 20, 20, 200, 100);
    $shape->getEffectFormat()->enableGlowEffect();
    $shape->getEffectFormat()->getGlowEffect()->getColor()->setColor(java("java.awt.Color")->MAGENTA);
    $shape->getEffectFormat()->getGlowEffect()->setRadius(15);

    $presentation->save("glow_effect.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

![Glow effect](glow_effect.png)

## **Lágy szélek hatás alkalmazása**

A lágy szélek hatás alkalmazásához az Aspose.Slides for PHP via Java-ban sima, elmosódott átmenetet hozhat létre egy alakzat szélei körül. Ez a hatás finomabb és kifinomultabb megjelenést ad, tökéletes olyan tervezésekhez, amelyeknek enyhébb, lágyabb megjelenésre van szükségük. A sugár paramétereket könnyen állíthatja, hogy a kívánt hatást elérje különböző alakzatoknál a prezentációban.

Ez a PHP kód megmutatja, hogyan kell alkalmazni a [lágy szélek hatás](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getSoftEdgeEffect) egy alakzatra:

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::RoundCornerRectangle, 20, 20, 200, 150);
    $shape->getEffectFormat()->enableSoftEdgeEffect();
    $shape->getEffectFormat()->getSoftEdgeEffect()->setRadius(8);

    $presentation->save("soft_edges_effect.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

![Soft edges effect](soft_edges_effect.png)

## **Elmosódás hatás alkalmazása**

Használjon alakzat elmosódást, hogy lágyítsa az alakzat kitöltését és körvonalát, miközben az alakzat szerkeszthető marad. Hívja meg a [setBlurEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#setBlurEffect) metódust az alakzat effektusformátumán. A sugár pontban (1/72 hüvelyk) mérve van: használjon nem negatív értéket, a nagyobb értékek erősebb elmosódást eredményeznek. A nulla sugár változatlan megjelenést hagy.

A [getGrow](https://reference.aspose.com/slides/php-java/aspose.slides/blur/#getGrow) beállítás szabályozza a hatás látható határait. `false` esetén az elmosódás az eredeti festett határokra, beleértve a körvonalat, van vágva. `true` esetén az elmosódás túlnyúlhat ezeken a határokon. Egyik beállítás sem változtatja meg az alakzat pozícióját vagy méretét.

Az alábbi összehasonlítás ugyanazt a kitöltést, körvonalat és alakzati méreteket használja mindvégig. A felső sorban `grow = false`; az alsó sorban `grow = true`.

![Original rectangle compared with blur radii of 5 and 15 points, with grow disabled and enabled](shape_blur_comparison.png)

Ez a PHP példa egy narancssárga téglalapot hoz létre sötétkék körvonallal, 5 pontos elmosódást alkalmaz, majd ugyanazt a téglalapot 15 pontos elmosódásra frissíti a [setBlurEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#setBlurEffect) újbóli meghívásával. Mindkét elmosódott állapotot elmenti, majd meghívja a [disableBlurEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disableBlurEffect) metódust, és elmenti az alakzatot elmosódás nélkül.

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 100, 80, 160, 100);
    $shape->getFillFormat()->setFillType(FillType::Solid);
    $fillColor = new Java("java.awt.Color", 255, 165, 0);
    $shape->getFillFormat()->getSolidFillColor()->setColor($fillColor);
    $shape->getLineFormat()->getFillFormat()->setFillType(FillType::Solid);
    $lineColor = new Java("java.awt.Color", 0, 0, 139);
    $shape->getLineFormat()->getFillFormat()->getSolidFillColor()->setColor($lineColor);
    $shape->getLineFormat()->setWidth(8);

    $shape->getEffectFormat()->setBlurEffect(5, false);
    $presentation->save("shape_blur_5.pptx", SaveFormat::Pptx);

    $shape->getEffectFormat()->setBlurEffect(15, true);
    $presentation->save("shape_blur_15.pptx", SaveFormat::Pptx);

    $shape->getEffectFormat()->disableBlurEffect();
    $presentation->save("shape_blur_removed.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

Az alakzat elmosódása egyszerre a kitöltést és a körvonalat érinti. A lágy szélek hatás elhalványítja az alakzat széleit, míg az árnyék elmosódása csak az árnyékot lágyítja. A képátalakító hatások a képtartalmon működnek; ez a példa közvetlenül az alakzat effektusformátumára alkalmaz elmosódást anélkül, hogy az alakzatot képpé konvertálná.

## **Kitöltés átfedés alkalmazása**

Egy alakzat [getFillFormat](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getFillFormat) metódusa visszaadja az alap kitöltési beállításokat. Hívja meg az [enableFillOverlayEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#enableFillOverlayEffect) metódust, hogy egy második kitöltést adjon hozzá. Használja a [getFillFormat](https://reference.aspose.com/slides/php-java/aspose.slides/filloverlay/#getFillFormat) metódust az [getFillOverlayEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getFillOverlayEffect) által visszaadott átfedésen, hogy beállítsa az átfedés színét. Az [setBlend](https://reference.aspose.com/slides/php-java/aspose.slides/filloverlay/#setBlend) metódusa egy [FillBlendMode](https://reference.aspose.com/slides/php-java/aspose.slides/fillblendmode/) értéket vesz, amely szabályozza, hogyan kombinálódik a két kitöltés.

A példa megőrzi az eredeti kék téglalapot összehasonlításként. Egy másolatra szilárd korall átfedést alkalmaz, majd a következő másolaton csak a keverési módot változtatja. Az utolsó másolaton a [disableFillOverlayEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disableFillOverlayEffect) eltávolítja az átfedést, hogy megjelenítse az alap kitöltést.

```php
use aspose\slides\FillBlendMode;
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    $original = $shapes->addAutoShape(ShapeType::Rectangle, 10, 15, 140, 90);
    $original->getFillFormat()->setFillType(FillType::Solid);
    $original->getFillFormat()->getSolidFillColor()->setColor(new Java("java.awt.Color", 80, 140, 200));
    $original->getLineFormat()->getFillFormat()->setFillType(FillType::NoFill);

    $multiply = $shapes->addClone($original);
    $multiply->setX(170);
    $multiply->getEffectFormat()->enableFillOverlayEffect();
    $overlay = $multiply->getEffectFormat()->getFillOverlayEffect();
    $overlay->getFillFormat()->setFillType(FillType::Solid);
    $overlay->getFillFormat()->getSolidFillColor()->setColor(new Java("java.awt.Color", 200, 100, 80));
    $overlay->setBlend(FillBlendMode::Multiply);

    $screen = $shapes->addClone($multiply);
    $screen->setX(330);
    $screen->getEffectFormat()->getFillOverlayEffect()->setBlend(FillBlendMode::Screen);

    $removed = $shapes->addClone($multiply);
    $removed->setX(490);
    $removed->getEffectFormat()->disableFillOverlayEffect();

    $presentation->save("fill_overlay.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

PowerPointban a `Multiply` elsötétíti a kék téglalapot, a `Screen` pedig felvilágosítja. Az átfedés eltávolítása után az utolsó téglalap megegyezik az eredetivel.

![Four rectangles in PowerPoint, from left to right: original blue, darkened with Multiply, lightened with Screen, and blue again after removing the overlay](fill_overlay_comparison.png)

## **GYIK**

**Alkalmazhatok több effektust ugyanarra az alakzatra?**

Igen, különböző effektusokat, például árnyékot, reflexiót és fénykibújást kombinálhat egyetlen alakzaton, hogy dinamikusabb megjelenést érjen el.

**Milyen alakzatokra alkalmazhatok effektusokat?**

Különféle alakzatokra alkalmazhat effektusokat, beleértve az autoshape-eket, diagramokat, táblázatokat, képeket, SmartArt objektumokat, OLE objektumokat és még sok másra.

**Alkalmazhatok effektusokat csoportosított alakzatokra?**

Igen, csoportosított alakzatokra is alkalmazhat effektusokat. Az effektus az egész csoportra vonatkozik.