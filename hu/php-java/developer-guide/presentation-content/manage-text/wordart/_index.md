---
title: WordArt hatások létrehozása és alkalmazása PHP-ban
linktitle: WordArt
type: docs
weight: 110
url: /hu/php-java/wordart/
keywords:
- WordArt
- WordArt létrehozása
- WordArt sablon
- WordArt hatás
- árnyék hatás
- tükrözés hatás
- ragyogás hatás
- WordArt átalakítás
- 3D hatás
- külső árnyék hatás
- belső árnyék hatás
- PHP
- Aspose.Slides
description: "WordArt hatások létrehozása és testreszabása az Aspose.Slides for PHP via Java-ban. Ez a lépésről‑lépésre útmutató segít a fejlesztőknek professzionális szöveggel bővíteni a prezentációkat PHP‑ban."
---
## **Áttekintés**

A WordArt hatások lehetővé teszik a szöveg formázását kitöltésekkel, körvonalakkal, árnyékokkal, tükrözésekkel, ragyogással, átalakításokkal és 3D formázással. Ez a cikk bemutatja, hogyan hozhatók létre és testreszabhatók ezek a hatások PowerPoint‑prezentációkban az Aspose.Slides for PHP via Java használatával, anélkül, hogy a Microsoft Office telepítve lenne.

## **Egyszerű WordArt sablon létrehozása és alkalmazása szövegre**

Az alábbi példák egy egyszerű WordArt stílust hoznak létre a szöveg, a betűtípus, a minta kitöltés és a körvonal beállításával.

Minden példa új prezentációt hoz létre, és egy téglalapot ad az első diájához; bemeneti fájl nem szükséges. Az első példa a szöveget "Aspose.Slides"-re állítja. Az alakzat pozíciója és méretei pontban vannak megadva:

```php
use aspose\slides\Presentation;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $autoShape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 20, 20, 400, 200);
    $textFrame = $autoShape->getTextFrame();

    $portion = $textFrame->getParagraphs()->get_Item(0)->getPortions()->get_Item(0);
    $portion->setText("Aspose.Slides");
} finally {
    $presentation->dispose();
}
```

Állítsa be a betűtípust Arial Black-ra 36 pontban, hogy a formázás észrevehetőbb legyen:

```php
use aspose\slides\FontData;
use aspose\slides\Presentation;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $autoShape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 20, 20, 400, 200);

    $portion = $autoShape->getTextFrame()->getParagraphs()->get_Item(0)->getPortions()->get_Item(0);
    $portion->setText("Aspose.Slides");
    $font = new FontData("Arial Black");
    $portion->getPortionFormat()->setLatinFont($font);
    $portion->getPortionFormat()->setFontHeight(36);
} finally {
    $presentation->dispose();
}
```

Alkalmazzon egy [SmallGrid](https://reference.aspose.com/slides/php-java/aspose.slides/patternstyle/#SmallGrid) mintát sötét narancssárga előtérrel és fehér háttérrel, majd adjon hozzá egy fekete szöveg körvonalat 1 pont szélességgel:

```php
use aspose\slides\FillType;
use aspose\slides\FontData;
use aspose\slides\PatternStyle;
use aspose\slides\Presentation;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $autoShape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 20, 20, 400, 200);

    $portion = $autoShape->getTextFrame()->getParagraphs()->get_Item(0)->getPortions()->get_Item(0);
    $portion->setText("Aspose.Slides");
    $font = new FontData("Arial Black");
    $portion->getPortionFormat()->setLatinFont($font);
    $portion->getPortionFormat()->setFontHeight(36);

    $portion->getPortionFormat()->getFillFormat()->setFillType(FillType::Pattern);
    $darkOrange = new Java("java.awt.Color", 255, 140, 0);
    $portion->getPortionFormat()->getFillFormat()->getPatternFormat()->getForeColor()->setColor($darkOrange);
    $portion->getPortionFormat()->getFillFormat()->getPatternFormat()->getBackColor()->setColor(java("java.awt.Color")->WHITE);
    $portion->getPortionFormat()->getFillFormat()->getPatternFormat()->setPatternStyle(PatternStyle::SmallGrid);

    $portion->getPortionFormat()->getLineFormat()->setWidth(1);
    $portion->getPortionFormat()->getLineFormat()->getFillFormat()->setFillType(FillType::Solid);
    $portion->getPortionFormat()->getLineFormat()->getFillFormat()->getSolidFillColor()->setColor(java("java.awt.Color")->BLACK);
} finally {
    $presentation->dispose();
}
```

![Az egyszerű WordArt sablon](WordArt_template.png)

## **Egyéb WordArt hatások alkalmazása**

Az alábbi példák bemutatják, hogyan alkalmazhatók árnyékok, tükrözések, ragyogás, átalakítások és 3D hatások a szövegre.

### **Külső árnyék hatások alkalmazása**

Az külső árnyék mélységet ad a szöveg mögé helyezett árnyékkal. Testreszabhatja a színét, irányát, távolságát, elmosódási sugárát, méretét és ferdeségét.

Ez a példa meghívja a [enableOuterShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#enableOuterShadowEffect) metódust, és beállít egy fekete árnyékot 4 pont elmosódási sugárral, 230 fokos iránnyal és 30 pont távolsággal. A 100‑as méretértékek megőrzik az árnyék méretét, míg a vízszintes ferdeség 20 fokkal dönt. Az alfa transzformáció 32 % átlátszatlanságot állít be:

```php
use aspose\slides\ColorTransformOperation;
use aspose\slides\FontData;
use aspose\slides\Presentation;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $autoShape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 20, 20, 400, 200);

    $portion = $autoShape->getTextFrame()->getParagraphs()->get_Item(0)->getPortions()->get_Item(0);
    $portion->setText("Aspose.Slides");
    $font = new FontData("Arial Black");
    $portion->getPortionFormat()->setLatinFont($font);
    $portion->getPortionFormat()->setFontHeight(36);

    $portion->getPortionFormat()->getEffectFormat()->enableOuterShadowEffect();
    $portion->getPortionFormat()->getEffectFormat()->getOuterShadowEffect()->getShadowColor()->setColor(java("java.awt.Color")->BLACK);
    $portion->getPortionFormat()->getEffectFormat()->getOuterShadowEffect()->setScaleHorizontal(100);
    $portion->getPortionFormat()->getEffectFormat()->getOuterShadowEffect()->setScaleVertical(100);
    $portion->getPortionFormat()->getEffectFormat()->getOuterShadowEffect()->setBlurRadius(4);
    $portion->getPortionFormat()->getEffectFormat()->getOuterShadowEffect()->setDirection(230);
    $portion->getPortionFormat()->getEffectFormat()->getOuterShadowEffect()->setDistance(30);
    $portion->getPortionFormat()->getEffectFormat()->getOuterShadowEffect()->setSkewHorizontal(20);
    $portion->getPortionFormat()->getEffectFormat()->getOuterShadowEffect()->setSkewVertical(0);
    $portion->getPortionFormat()->getEffectFormat()->getOuterShadowEffect()->getShadowColor()->getColorTransform()->add(ColorTransformOperation::SetAlpha, 0.32);
} finally {
    $presentation->dispose();
}
```

![A külső árnyék hatás](outer_shadow_effect.png)

{{% alert color="info" title="Note" %}}
- Ha a külső és a beépített árnyékok együtt vannak használva, csak a külső árnyék lesz alkalmazva.
- Ha a külső és a belső árnyékok egyszerre vannak alkalmazva, a visszakerülő hatás a PowerPoint verziójától függ. Például a PowerPoint 2013-ban a hatás duplázódik, míg a PowerPoint 2007-ben csak a külső árnyék kerül alkalmazásra.
{{% /alert %}}

### **Tükrözési hatások alkalmazása**

A tükrözés egy tükrözött másolatot hoz létre a szövegről. Állítsa be a pozícióját, méretét, elmosódását és átlátszatlanságát a megjelenés szabályozásához.

Ez a példa meghívja a [enableReflectionEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#enableReflectionEffect) metódust, és függőlegesen tükrözi a reflektiót -100 % mérettel. 0,5 pont elmosódási sugár és 4,72 pont távolság van beállítva. Az átlátszatlanság 60 %-ról 0,9 %-ra csökken a 0 % és 60 % közötti pozíciók között a tükrözésen:

```php
use aspose\slides\FontData;
use aspose\slides\Presentation;
use aspose\slides\RectangleAlignment;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $autoShape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 20, 20, 400, 200);

    $portion = $autoShape->getTextFrame()->getParagraphs()->get_Item(0)->getPortions()->get_Item(0);
    $portion->setText("Aspose.Slides");
    $font = new FontData("Arial Black");
    $portion->getPortionFormat()->setLatinFont($font);
    $portion->getPortionFormat()->setFontHeight(36);

    $portion->getPortionFormat()->getEffectFormat()->enableReflectionEffect();
    $portion->getPortionFormat()->getEffectFormat()->getReflectionEffect()->setBlurRadius(0.5);
    $portion->getPortionFormat()->getEffectFormat()->getReflectionEffect()->setDistance(4.72);
    $portion->getPortionFormat()->getEffectFormat()->getReflectionEffect()->setStartPosAlpha(0);
    $portion->getPortionFormat()->getEffectFormat()->getReflectionEffect()->setEndPosAlpha(60);
    $portion->getPortionFormat()->getEffectFormat()->getReflectionEffect()->setDirection(90);
    $portion->getPortionFormat()->getEffectFormat()->getReflectionEffect()->setScaleHorizontal(100);
    $portion->getPortionFormat()->getEffectFormat()->getReflectionEffect()->setScaleVertical(-100);
    $portion->getPortionFormat()->getEffectFormat()->getReflectionEffect()->setStartReflectionOpacity(60);
    $portion->getPortionFormat()->getEffectFormat()->getReflectionEffect()->setEndReflectionOpacity(0.9);
    $portion->getPortionFormat()->getEffectFormat()->getReflectionEffect()->setRectangleAlign(RectangleAlignment::BottomLeft);
} finally {
    $presentation->dispose();
}
```

![A tükrözés hatás](reflection_effect.png)

A gradient pozíciók, átlátszatlanság értékek és elhalás szögek vizuális összehasonlításáért tekintse meg a [A tükrözés elhalásának vezérlése](/slides/hu/php-java/shape-effect/#control-the-reflection-fade) oldalt.

### **Ragyogási hatások alkalmazása**

A ragyogás egy puha színes körvonalat ad a szöveg köré. Állítsa be a színét, átlátszatlanságát és sugarát a hatás szabályozásához.

Ez a példa meghívja a [enableGlowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#enableGlowEffect) metódust, és egy piros ragyogást alkalmaz 54 % átlátszatlansággal és 7 pont sugarú mérettel:

```php
use aspose\slides\ColorTransformOperation;
use aspose\slides\FontData;
use aspose\slides\Presentation;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $autoShape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 20, 20, 400, 200);

    $portion = $autoShape->getTextFrame()->getParagraphs()->get_Item(0)->getPortions()->get_Item(0);
    $portion->setText("Aspose.Slides");
    $font = new FontData("Arial Black");
    $portion->getPortionFormat()->setLatinFont($font);
    $portion->getPortionFormat()->setFontHeight(36);

    $portion->getPortionFormat()->getEffectFormat()->enableGlowEffect();
    $portion->getPortionFormat()->getEffectFormat()->getGlowEffect()->getColor()->setColor(java("java.awt.Color")->RED);
    $portion->getPortionFormat()->getEffectFormat()->getGlowEffect()->getColor()->getColorTransform()->add(ColorTransformOperation::SetAlpha, 0.54);
    $portion->getPortionFormat()->getEffectFormat()->getGlowEffect()->setRadius(7);
} finally {
    $presentation->dispose();
}
```

![A ragyogás hatás](glow_effect.png)

### **WordArt átalakítások alkalmazása**

A WordArt átalakítások hajlítják, nyújtják vagy torzítják a szövegrészt.

Állítsa a [setTransform](https://reference.aspose.com/slides/php-java/aspose.slides/textframeformat/#setTransform) értékét [ArchUpPour](https://reference.aspose.com/slides/php-java/aspose.slides/textshapetype/#ArchUpPour) értékre, hogy a teljes szövegkeretet felfelé ívvel hajlítsa:

```php
use aspose\slides\Presentation;
use aspose\slides\ShapeType;
use aspose\slides\TextShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $autoShape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 20, 20, 400, 200);

    $textFrame = $autoShape->getTextFrame();
    $textFrame->setText("Aspose.Slides");
    $textFrame->getTextFrameFormat()->setTransform(TextShapeType::ArchUpPour);
} finally {
    $presentation->dispose();
}
```

![A WordArt átalakítás](transform_effect.png)

{{% alert color="info" title="Note" %}}
Az Aspose.Slides for PHP via Java egy előre definiált [átalakítás típusok](https://reference.aspose.com/slides/php-java/aspose.slides/textshapetype/) halmazt biztosít.
{{% /alert %}}

### **3D hatások alkalmazása alakzatokra és szövegre**

Alkalmazhat 3D hatásokat egy alakzatra vagy annak szövegére. A rézkarc, kidomborítás, megvilágítás és kamera beállítások szabályozzák a megjelenést.

Az alábbi példa a [ThreeDFormat](https://reference.aspose.com/slides/php-java/aspose.slides/threedformat/) használatával körkörös rézkarcokat, narancs színű kidomborítást és sötétvörös körvonalat ad a téglalaphoz. A rézkarc méretei, a kidomborítás magassága, a körvonal szélessége és a mélység pontban van megadva. Egy műanyag anyag, 40 fokkal a Z tengely körül elforgatott kiegyensúlyozott megvilágítás és egy perspektív kamera határozza meg a megjelenést:

```php
use aspose\slides\BevelPresetType;
use aspose\slides\CameraPresetType;
use aspose\slides\LightRigPresetType;
use aspose\slides\LightingDirection;
use aspose\slides\MaterialPresetType;
use aspose\slides\Presentation;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $autoShape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 20, 20, 400, 200);
    $autoShape->getTextFrame()->setText("Aspose.Slides");

    $autoShape->getThreeDFormat()->getBevelBottom()->setBevelType(BevelPresetType::Circle);
    $autoShape->getThreeDFormat()->getBevelBottom()->setHeight(10.5);
    $autoShape->getThreeDFormat()->getBevelBottom()->setWidth(10.5);

    $autoShape->getThreeDFormat()->getBevelTop()->setBevelType(BevelPresetType::Circle);
    $autoShape->getThreeDFormat()->getBevelTop()->setHeight(12.5);
    $autoShape->getThreeDFormat()->getBevelTop()->setWidth(11);

    $orange = new Java("java.awt.Color", 255, 165, 0);
    $autoShape->getThreeDFormat()->getExtrusionColor()->setColor($orange);
    $autoShape->getThreeDFormat()->setExtrusionHeight(6);

    $darkRed = new Java("java.awt.Color", 139, 0, 0);
    $autoShape->getThreeDFormat()->getContourColor()->setColor($darkRed);
    $autoShape->getThreeDFormat()->setContourWidth(1.5);

    $autoShape->getThreeDFormat()->setDepth(3);

    $autoShape->getThreeDFormat()->setMaterial(MaterialPresetType::Plastic);

    $autoShape->getThreeDFormat()->getLightRig()->setDirection(LightingDirection::Top);
    $autoShape->getThreeDFormat()->getLightRig()->setLightType(LightRigPresetType::Balanced);
    $autoShape->getThreeDFormat()->getLightRig()->setRotation(0, 0, 40);

    $autoShape->getThreeDFormat()->getCamera()->setCameraType(CameraPresetType::PerspectiveContrastingRightFacing);
} finally {
    $presentation->dispose();
}
```

![Az alakzat 3D hatás](shape_3D_effect.png)

Ez a példa hasonló 3D formázást alkalmaz a szövegre a [TextFrameFormat::getThreeDFormat](https://reference.aspose.com/slides/php-java/aspose.slides/textframeformat/#getThreeDFormat) segítségével. Kisebb rézkarcok formálják a betűk széleit, míg a kidomborítás és a megvilágítás mélységet ad a szövegnek:

```php
use aspose\slides\BevelPresetType;
use aspose\slides\CameraPresetType;
use aspose\slides\LightRigPresetType;
use aspose\slides\LightingDirection;
use aspose\slides\MaterialPresetType;
use aspose\slides\Presentation;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $autoShape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 20, 20, 400, 200);
    $textFrame = $autoShape->getTextFrame();
    $textFrame->setText("Aspose.Slides");

    $textFrame->getTextFrameFormat()->getThreeDFormat()->getBevelBottom()->setBevelType(BevelPresetType::Circle);
    $textFrame->getTextFrameFormat()->getThreeDFormat()->getBevelBottom()->setHeight(3.5);
    $textFrame->getTextFrameFormat()->getThreeDFormat()->getBevelBottom()->setWidth(3.5);

    $textFrame->getTextFrameFormat()->getThreeDFormat()->getBevelTop()->setBevelType(BevelPresetType::Circle);
    $textFrame->getTextFrameFormat()->getThreeDFormat()->getBevelTop()->setHeight(4);
    $textFrame->getTextFrameFormat()->getThreeDFormat()->getBevelTop()->setWidth(4);

    $orange = new Java("java.awt.Color", 255, 165, 0);
    $textFrame->getTextFrameFormat()->getThreeDFormat()->getExtrusionColor()->setColor($orange);
    $textFrame->getTextFrameFormat()->getThreeDFormat()->setExtrusionHeight(6);

    $darkRed = new Java("java.awt.Color", 139, 0, 0);
    $textFrame->getTextFrameFormat()->getThreeDFormat()->getContourColor()->setColor($darkRed);
    $textFrame->getTextFrameFormat()->getThreeDFormat()->setContourWidth(1.5);

    $textFrame->getTextFrameFormat()->getThreeDFormat()->setDepth(3);

    $textFrame->getTextFrameFormat()->getThreeDFormat()->setMaterial(MaterialPresetType::Plastic);

    $textFrame->getTextFrameFormat()->getThreeDFormat()->getLightRig()->setDirection(LightingDirection::Top);
    $textFrame->getTextFrameFormat()->getThreeDFormat()->getLightRig()->setLightType(LightRigPresetType::Balanced);
    $textFrame->getTextFrameFormat()->getThreeDFormat()->getLightRig()->setRotation(0, 0, 40);

    $textFrame->getTextFrameFormat()->getThreeDFormat()->getCamera()->setCameraType(CameraPresetType::PerspectiveContrastingRightFacing);
} finally {
    $presentation->dispose();
}
```

![A szöveg 3D hatás](text_3D_effect.png)

{{% alert color="info" title="Note" %}}
Az 3D hatások szövegre vagy azok alakzatra való alkalmazására – és a hatások közötti interakcióra – specifikus szabályok vonatkoznak. Tekintsen egy jelenetre, amely magában foglalja a szöveget és a tartalmazó alakzatot. Egy 3D hatás magában foglalja az objektum 3D ábrázolását és azt a jelenetet, amelyben elhelyezkedik.

- Ha a jelenet mind az alakzatra, mind a szövegre be van állítva, az alakzat jelenete prioritást élvez, és a szöveg jelenete figyelmen kívül marad.
- Ha az alakzatnak nincs saját jelenete, de van 3D ábrázolása, a szöveg jelenete kerül használatra.
- Ha az alakzatnak egyáltalán nincs 3D hatása, akkor laposnak tekintik, és a 3D hatás csak a szövegre kerül alkalmazásra.

A fenti viselkedések a [ThreeDFormat::getLightRig](https://reference.aspose.com/slides/php-java/aspose.slides/threedformat/#getLightRig) és a [ThreeDFormat::getCamera](https://reference.aspose.com/slides/php-java/aspose.slides/threedformat/#getCamera) metódusokra vonatkoznak.
{{% /alert %}}

3D formázási példákért tekintse meg a [PHP használatával 3D hatások létrehozása a prezentációkban](/slides/hu/php-java/3d-presentation/) oldalt.

## **GYIK**

**Használhatok WordArt hatásokat különböző betűtípusokkal vagy írásrendszerekkel (pl. arab, kínai)?**

Igen, az Aspose.Slides for PHP via Java támogatja az Unicode-ot, és működik minden főbb betűtípussal és írásrendszerrel. A WordArt hatások, például az árnyék, a kitöltés és a körvonal, nyelvtől függetlenül alkalmazhatók, bár a betűtípusok elérhetősége és a megjelenítés a rendszer betűtípusaitól függhet.

**Alkalmazhatok WordArt hatásokat a diamester elemekre?**

Igen, a WordArt hatásokat alkalmazhatja a master diák alakzataira, beleértve a címhelyettesítőket, lábléceket vagy háttérszöveget. A master elrendezésen végzett módosítások minden kapcsolódó dián megjelennek.

**A WordArt hatások befolyásolják a prezentáció fájlméretét?**

Igen, de csak kissé. A WordArt hatások, mint az árnyékok, ragyogások és a fokozatos kitöltések némileg növelhetik a fájlméretet a hozzáadott formázási metaadatok miatt, de a különbség általában elhanyagolható.

**Előnézhetem a WordArt hatások eredményét a prezentáció mentése nélkül?**

Igen, a WordArt tartalmú diák képekké (pl. PNG, JPEG) renderelhetők a [Slide::getImage](https://reference.aspose.com/slides/php-java/aspose.slides/slide/#getImage) metódus használatával, vagy az egyes alakzatok a [Shape::getImage](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getImage) metódussal. Ez lehetővé teszi az eredmény előnézetét memóriában vagy a képernyőn a teljes prezentáció mentése vagy exportálása előtt.