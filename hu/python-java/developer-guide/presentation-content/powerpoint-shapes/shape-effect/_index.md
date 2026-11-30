---
title: Alakzat hatások alkalmazása prezentációkban Python via Java használatával
linktitle: Alakzat hatás
type: docs
weight: 30
url: /hu/python-java/shape-effect/
keywords:
- alakzat hatás
- árnyék hatás
- visszaverődési hatás
- fénylő hatás
- puhított szélek hatás
- hatás formátum
- PowerPoint
- prezentáció
- Python
- Java
- Aspose.Slides
description: "Alakítsa át PPT és PPTX fájljait fejlett alakzat hatásokkal az Aspose.Slides for Python via Java használatával—hozzon létre lenyűgöző, professzionális diákat néhány másodperc alatt."
---
## **Bevezetés**

Miközben a PowerPoint hatásai használhatók egy alak kiemelésére, különböznek a [kitöltésektől](/slides/hu/python-java/shape-formatting/#gradient-fill) vagy a körvonalaktól. A PowerPoint hatásainak használatával meggyőző visszaverődéseket hozhat létre egy alakzatban, szórhatja az alakzat fénylő hatását stb.

![Alakzat hatás](shape-effect.png)

A PowerPoint hat hatást biztosít, amelyeket alakzatokra lehet alkalmazni. Egy vagy több hatást is alkalmazhat egy alakzatra.

Bizonyos hatáskombinációk jobban néznek ki, mint mások. Emiatt a PowerPoint a **Preset** alatt kínál lehetőségeket. A Preset beállítások két vagy több hatás kombinációi, amelyek jól mutatnak. Így, ha egy előbeállítást választ, nem kell időt vesztegetnie a különböző hatások tesztelésére vagy kombinálására egy szép kombináció megtalálásához.

Az Aspose.Slides a [EffectFormat](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/) osztály alatt olyan tulajdonságokat és metódusokat biztosít, amelyek lehetővé teszik ugyanazon hatások alkalmazását PowerPoint‑prezentációk alakzataira.

## **Árnyékhatás alkalmazása**

Aspose.Slides for Python via Java támogatja a külső és belső árnyékokat alakzatokhoz. Testreszabhatja azok színét, irányát, távolságát és elmosódási sugarát, hogy illeszkedjen a prezentációja tervezéséhez.

### **Külső árnyék alkalmazása**

Használjon külső árnyékot, hogy egy kártya vagy panel kiemelkedjen a dia háttéréről. Az árnyék túlnyúlik az alakzat szélén, így azt a benyomást kelti, hogy az alakzat a dia felett emelkedik. Állítsa be a színét, irányát, távolságát és elmosódási sugarát, hogy illeszkedjen a sablon megvilágításához és stílusához.

Ez a Python kód bemutatja, hogyan alkalmazhatja a [külső árnyékhatást](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getOuterShadowEffect) egy téglalapra:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100)
    shape.getEffectFormat().enableOuterShadowEffect()
    shape.getEffectFormat().getOuterShadowEffect().getShadowColor().setColor(Color(169, 169, 169))
    shape.getEffectFormat().getOuterShadowEffect().setDistance(10)
    shape.getEffectFormat().getOuterShadowEffect().setDirection(45)

    presentation.save("shadow_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![Árnyékhatás](shadow_effect.png)

#### **Az árnyék irányának vezérlése, amikor egy alakzat forog**

Alapértelmezés szerint a külső árnyék az alakzattal együtt forog. Ahhoz, hogy a különböző forgatással rendelkező alakzatok ugyanabból az irányból legyenek megvilágítva, hívja meg a [setRotateShadowWithShape](https://reference.aspose.com/slides/python-java/aspose.slides/outershadow/#setRotateShadowWithShape) metódust `False` értékkel, és használja a [setDirection](https://reference.aspose.com/slides/python-java/aspose.slides/outershadow/#setDirection) metódust, hogy az árnyékok egy irányba mutassanak.

A példa két kék nyilat hoz létre, szürke árnyékokkal, amelyek 42 ponttal jobbra vannak eltolva (0°). Ezután megkettőzi a diát, és mindkét nyilat 90°-kal az óramutató járásával megegyező irányba forgatja.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    before = presentation.getSlides().get_Item(0)
    
    left = before.getShapes().addAutoShape(ShapeType.RightArrow, 55, 130, 110, 60)
    left.getFillFormat().setFillType(FillType.Solid)
    left.getFillFormat().getSolidFillColor().setColor(Color(70, 130, 180))
    left.getLineFormat().getFillFormat().setFillType(FillType.NoFill)

    left.getEffectFormat().enableOuterShadowEffect()
    shadow = left.getEffectFormat().getOuterShadowEffect()
    shadow.getShadowColor().setColor(Color.GRAY)
    shadow.setDirection(0)
    shadow.setDistance(42)
    shadow.setBlurRadius(0)
    shadow.setRotateShadowWithShape(True)

    right = before.getShapes().addClone(left)
    right.setX(395)
    right.getEffectFormat().getOuterShadowEffect().setRotateShadowWithShape(False)

    after = presentation.getSlides().addClone(before)
    for arrow in after.getShapes():
        arrow.setRotation(90)

    presentation.save("arrow_shadows.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

A második dián a bal nyíl lefelé vet árnyékot, míg a jobb nyíl továbbra is jobbra vet árnyékot. A beállított irány mindkét árnyéknál 0° marad.

![PowerPoint megjelenítés 90°-os forgatás előtt és után. Mindkét árnyék jobbra kezdődik. A forgatás után az árnyék a bal nyíl alá kerül, és a jobb nyíl jobb oldalán marad.](arrow-shadow-rotation.png)

### **Belső árnyék alkalmazása**

Egy sablon vizuális stílusának reprodukálásakor használjon belső árnyékot, hogy egy kártya vagy panel recesszív megjelenést kapjon. A külső árnyék az alakzat külső részén jelenik meg, és emelt hatást kölcsönöz, míg a belső árnyék az éleken belül árnyékol.

Hívja meg a [enableInnerShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enableInnerShadowEffect) metódust, majd állítsa be a [getInnerShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getInnerShadowEffect) által visszaadott árnyékot. A nagyobb elmosódási sugárértékek lágyabb éleket eredményeznek.

Ez a Python példa egy világoskék kártyát hoz létre sötétszürke belső árnyékkal, és PPTX fájlként menti. Az árnyék iránya 225 fok, távolsága 7 pont, elmosódási sugara 6 pont:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 200, 100)
    shape.getFillFormat().setFillType(FillType.Solid)
    shape.getFillFormat().getSolidFillColor().setColor(Color(173, 216, 230))
    shape.getLineFormat().getFillFormat().setFillType(FillType.NoFill)

    shape.getEffectFormat().enableInnerShadowEffect()
    shadow = shape.getEffectFormat().getInnerShadowEffect()
    shadow.getShadowColor().setColor(Color(105, 105, 105))
    shadow.setDirection(225)
    shadow.setDistance(7)
    shadow.setBlurRadius(6)

    presentation.save("inner_shadow_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![Világoskék téglalap belső árnyékkal](inner_shadow_effect.png)

A belső árnyék eltávolításához hívja meg a [disableInnerShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disableInnerShadowEffect) metódust az alakzat effectformat objektumán.

### **Előrebeállított árnyék alkalmazása, módosítása és eltávolítása**

Hívja meg a [enablePresetShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enablePresetShadowEffect) metódust, majd használja a [setPreset](https://reference.aspose.com/slides/python-java/aspose.slides/presetshadow/#setPreset) metódust egy [PresetShadowType](https://reference.aspose.com/slides/python-java/aspose.slides/presetshadowtype/) kiválasztásához. A stílusok váltásához módosítsa az előbeállítást ugyanazon alakzaton. A [disablePresetShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disablePresetShadowEffect) hívásával eltávolíthatja az árnyékot, miközben megőrzi a kitöltést és a körvonalat.

A példa minden lépésben klónozza a téglalapot, így egy dián oldalról oldalra összehasonlíthatja a négy állapotot. Mindkét árnyék 10 ponttal van eltolva. A 225° irány az első árnyékot a téglalap fölé és balra helyezi. A 45° irány a másodikat alulra és jobbra helyezi.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, PresetShadowType, SaveFormat, ShapeType, SlideSizeScaleType
from java.awt import Color

presentation = Presentation()
try:
    presentation.getSlideSize().setSize(800, 120, SlideSizeScaleType.DoNotScale)
    shapes = presentation.getSlides().get_Item(0).getShapes()

    shape = shapes.addAutoShape(ShapeType.Rectangle, 15, 30, 170, 60)
    shape.getFillFormat().setFillType(FillType.Solid)
    shape.getFillFormat().getSolidFillColor().setColor(Color(70, 130, 180))
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid)
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(Color(0, 0, 139))
    text_frame = shape.getTextFrame()
    text_frame.setText("No shadow")
    paragraph_format = text_frame.getParagraphs().get_Item(0).getParagraphFormat()
    paragraph_format.getDefaultPortionFormat().setFontHeight(14)
    shapes.addClone(shape)

    shape.setX(shape.getX() + 200)
    shape.getEffectFormat().enablePresetShadowEffect()
    shadow = shape.getEffectFormat().getPresetShadowEffect()
    shadow.setPreset(PresetShadowType.TopLeftDropShadow)
    shadow.setDistance(10)
    shadow.setDirection(225)
    text_frame.setText("TopLeftDropShadow")
    shapes.addClone(shape)

    shape.setX(shape.getX() + 200)
    shadow.setPreset(PresetShadowType.BottomRightDropShadow)
    shadow.setDirection(45)
    text_frame.setText("BottomRightDropShadow")
    shapes.addClone(shape)

    shape.setX(shape.getX() + 200)
    shape.getEffectFormat().disablePresetShadowEffect()
    text_frame.setText("No shadow")

    presentation.save("preset_shadows.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

| Eredeti | Első előbeállítás | Második előbeállítás | Eltávolítás után |
| :---: | :---: | :---: | :---: |
| ![No shadow](preset_shadow_original.png) | ![TopLeftDropShadow](preset_shadow_top_left.png) | ![BottomRightDropShadow](preset_shadow_bottom_right.png) | ![No shadow after removal](preset_shadow_removed.png) |

## **Visszaverődés hatás alkalmazása**

Aspose.Slides for Python via Java segítségével egy visszaverődés hatást alkalmazhat, amely tükörszerű tükröződést ad az alakzatoknak, és módosíthatja például a távolságot, átlátszóságot és méretet. Ez a hatás javítja a prezentációk esztétikáját, mivel az alakzatok kifinomultabb, fényesebb megjelenést kapnak. Egyszerű kóddal könnyen megvalósítható, lehetővé téve a gyors alkalmazást több elemre a konzisztens tervezés érdekében.

Ez a Python kód bemutatja, hogyan alkalmazhatja a [visszaverődés hatást](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getReflectionEffect) egy alakzatra:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, RectangleAlignment, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100)
    shape.getEffectFormat().enableReflectionEffect()
    shape.getEffectFormat().getReflectionEffect().setRectangleAlign(RectangleAlignment.Bottom)
    shape.getEffectFormat().getReflectionEffect().setDirection(90)
    shape.getEffectFormat().getReflectionEffect().setDistance(40)
    shape.getEffectFormat().getReflectionEffect().setBlurRadius(2)

    presentation.save("reflection_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![Visszaverődés hatás](reflection_effect.png)

## **Fénylés hatás alkalmazása**

Az Aspose.Slides for Python via Java segítségével egy fénylő hatást alkalmazhat egy alakzatra, amely lágy, ragyogó aurát ad az alakzatok köré, és a színt, méretet stb. állíthatja. Ez a hatás segít kiemelni az alakzatokat, és vonzó, szemrevaló vizuális elemet ad a prezentációhoz. Kevés kóddal könnyen megvalósítható, javítva a diák általános megjelenését.

Ez a Python kód bemutatja, hogyan alkalmazhatja a [fénylő hatást](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getGlowEffect) egy alakzatra:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100)
    shape.getEffectFormat().enableGlowEffect()
    shape.getEffectFormat().getGlowEffect().getColor().setColor(Color.MAGENTA)
    shape.getEffectFormat().getGlowEffect().setRadius(15)

    presentation.save("glow_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![Fénylő hatás](glow_effect.png)

## **Puhított szélek hatás alkalmazása**

Az Aspose.Slides for Python via Java segítségével puhább szélek hatást alkalmazhat, amely sima, elmosódott átmenetet hoz létre az alakzat szélein. Ez a hatás finomabb, kifinomultabb megjelenést ad, tökéletes azoknak a terveknek, amelyeknek gyengéd, lágy kinézetre van szükségük. Könnyen beállíthatja a paramétereket, például a sugárértéket, hogy a kívánt hatást elérje a prezentáció különböző alakzatai között.

Ez a Python kód bemutatja, hogyan alkalmazhatja a [puhított szélek hatást](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getSoftEdgeEffect) egy alakzatra:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 150)
    shape.getEffectFormat().enableSoftEdgeEffect()
    shape.getEffectFormat().getSoftEdgeEffect().setRadius(8)

    presentation.save("soft_edges_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![Puhított szélek hatás](soft_edges_effect.png)

## **Elmosódás hatás alkalmazása**

A forma elmosódást használhatja az alakzat kitöltésének és körvonalának lágyításához, miközben az alakzat szerkeszthető marad. Hívja meg a [setBlurEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#setBlurEffect) metódust az alakzat effectformat objektumán. A sugár pontban (1/72 hüvelyk) mérve: használjon nem negatív értéket, a nagyobb értékek erősebb elmosódást eredményeznek. A nulla sugár változatlan megjelenést hagy.

A [getGrow](https://reference.aspose.com/slides/python-java/aspose.slides/blur/#getGrow) beállítás szabályozza a hatás látható határait. `False` esetén az elmosódás az eredeti festett határokra, beleértve a körvonalat, van korlátozva. `True` esetén az elmosódás túlnyúlhat ezeken a határokon. Egyik beállítás sem változtatja meg az alakzat pozícióját vagy méreteit.

A lenti összehasonlítás végig ugyanazt a kitöltést, körvonalat és alakzati méreteket használja. A felső sor `grow = False`; az alsó sor `grow = True`.

![Eredeti téglalap összehasonlítva 5 és 15 pontos elmosódási sugárokkal, a grow letiltva és engedélyezve](shape_blur_comparison.png)

Ez a Python példa egy narancssárga téglalapot hoz létre sötétkék körvonallal, 5 pontos elmosódást alkalmaz, majd egy új [setBlurEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#setBlurEffect) hívással 15 pontos elmosódásra módosítja. Mindkét elmosódott állapotot elmenti, majd meghívja a [disableBlurEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disableBlurEffect) metódust, és elmenti az alakzatot elmosódás nélkül.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 80, 160, 100)
    shape.getFillFormat().setFillType(FillType.Solid)
    shape.getFillFormat().getSolidFillColor().setColor(Color(255, 165, 0))
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid)
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(Color(0, 0, 139))
    shape.getLineFormat().setWidth(8)

    shape.getEffectFormat().setBlurEffect(5, False)
    presentation.save("shape_blur_5.pptx", SaveFormat.Pptx)

    shape.getEffectFormat().setBlurEffect(15, True)
    presentation.save("shape_blur_15.pptx", SaveFormat.Pptx)

    shape.getEffectFormat().disableBlurEffect()
    presentation.save("shape_blur_removed.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

A forma elmosódás a kitöltést és a körvonalat egyszerre érinti. A puhább szélek hatás az alakzat széleit halványítja, míg az árnyék elmosódás csak az árnyékot lágyítja. A képtranszformációs hatások a képtartalmon működnek; ez a példa közvetlenül az alakzat effectformat objektumára alkalmaz elmosódást anélkül, hogy alakzatot képpé alakítaná.

## **Kitöltő átfedés alkalmazása**

Egy alakzat [getFillFormat](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getFillFormat) metódusa visszaadja az alapvető kitöltési beállításait. Hívja meg a [enableFillOverlayEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enableFillOverlayEffect) metódust egy második kitöltés hozzáadásához. Használja a [getFillFormat](https://reference.aspose.com/slides/python-java/aspose.slides/filloverlay/#getFillFormat) metódust az [getFillOverlayEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getFillOverlayEffect) által visszaadott átfedésen, hogy beállítsa az átfedés színét. A [setBlend](https://reference.aspose.com/slides/python-java/aspose.slides/filloverlay/#setBlend) metódusa egy [FillBlendMode](https://reference.aspose.com/slides/python-java/aspose.slides/fillblendmode/) értéket vesz, amely szabályozza a két kitöltés kombinálását.

A példa megőrzi az eredeti kék téglalapot összehasonlításként. Egy másolatra szilárd korall átfedést alkalmaz, majd a következő másolaton csak a blend mode-ot módosítja. Az utolsó másolaton a [disableFillOverlayEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disableFillOverlayEffect) eltávolítja az átfedést, így láthatóvá válik az alap kitöltés.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillBlendMode, FillType, Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    shapes = presentation.getSlides().get_Item(0).getShapes()

    original = shapes.addAutoShape(ShapeType.Rectangle, 10, 15, 140, 90)
    original.getFillFormat().setFillType(FillType.Solid)
    original.getFillFormat().getSolidFillColor().setColor(Color(80, 140, 200))
    original.getLineFormat().getFillFormat().setFillType(FillType.NoFill)

    multiply = shapes.addClone(original)
    multiply.setX(170)
    multiply.getEffectFormat().enableFillOverlayEffect()
    overlay = multiply.getEffectFormat().getFillOverlayEffect()
    overlay.getFillFormat().setFillType(FillType.Solid)
    overlay.getFillFormat().getSolidFillColor().setColor(Color(200, 100, 80))
    overlay.setBlend(FillBlendMode.Multiply)

    screen = shapes.addClone(multiply)
    screen.setX(330)
    screen.getEffectFormat().getFillOverlayEffect().setBlend(FillBlendMode.Screen)

    removed = shapes.addClone(multiply)
    removed.setX(490)
    removed.getEffectFormat().disableFillOverlayEffect()

    presentation.save("fill_overlay.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

A PowerPointban a `Multiply` elsötétíti a kék téglalapot, a `Screen` pedig világosabbá teszi. Az átfedés eltávolítása után az utolsó téglalap megegyezik az eredetivel.

![Négy téglalap a PowerPointban, balról jobbra: eredeti kék, Multiply-szel elsötétítve, Screen-nel világosítva, és ismét kék az átfedés eltávolítása után](fill_overlay_comparison.png)

## **FAQ**

**Alkalmazhatok több hatást ugyanarra az alakzatra?**

Igen, több különböző hatást, például árnyékot, visszaverődést és fénylést kombinálhat egyetlen alakzaton, hogy dinamikusabb megjelenést érjen el.

**Milyen alakzatokra alkalmazhatok hatásokat?**

Hatásokat különféle alakzatokra alkalmazhat, beleértve az automatikus alakzatokat, diagramokat, táblázatokat, képeket, SmartArt objektumokat, OLE objektumokat és egyebeket.

**Alkalmazhatok hatásokat csoportosított alakzatokra?**

Igen, a csoportosított alakzatokra is alkalmazhat hatásokat. A hatás az egész csoportra lesz alkalmazva.