---
title: Alakzat-hatások alkalmazása prezentációkban Python via Java segítségével
linktitle: Alakzat hatás
type: docs
weight: 30
url: /hu/python-java/shape-effect/
keywords:
- alakzat hatás
- árnyék hatás
- tükröző hatás
- fénylő hatás
- puha szélű hatás
- hatás formátum
- PowerPoint
- prezentáció
- Python
- Java
- Aspose.Slides
description: "Alakítsa át PPT és PPTX fájljait fejlett alakzat-hatásokkal az Aspose.Slides for Python via Java segítségével—hozzon létre lenyűgöző, professzionális diákat néhány másodperc alatt."
---
## **Bevezetés**

Míg a PowerPoint‑ban a hatásokat arra lehet használni, hogy egy alakzat kitűnjön, eltérnek a [kitöltésektől](/slides/hu/python-java/shape-formatting/#gradient-fill) vagy a körvonalaktól. A PowerPoint‑hatásokkal meggyőző tükröződéseket hozhat létre egy alakzaton, szórhatja a fénylő hatást, stb.

![Shape effect](shape-effect.png)

A PowerPoint hat hatást kínál, amelyeket alakzatokra lehet alkalmazni. Egy vagy több hatást is alkalmazhat egy alakzatra.

Egyes hatáskombinációk jobban néznek ki, mint mások. Emiatt a PowerPoint **Preset** menüpont alatt opciókat kínál. A Preset opciók két vagy több hatás kombinációi, amelyekről ismert, hogy jól mutatnak. Így egy előre beállítottat kiválasztva nem kell időt vesztegetnie a különböző hatások tesztelésével vagy kombinálásával, hogy jó kombinációt találjon.

Az Aspose.Slides a [EffectFormat](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/) osztály alatt olyan tulajdonságokat és metódusokat biztosít, amelyekkel a PowerPoint‑prezentációkban lévő alakzatokra ugyanazokat a hatásokat alkalmazhatja.

## **Árnyékhatás alkalmazása**

Az Aspose.Slides for Python via Java külső és belső árnyékot támogat az alakzatokhoz. Testreszabhatja azok színét, irányát, távolságát és elmosódási sugarát, hogy megfeleljen a bemutató tervezésének.

### **Külső árnyék alkalmazása**

Használjon külső árnyékot, hogy egy kártya vagy panel kitűnjön a dia háttéréből. Az árnyék túlmutat az alakzat szélein, ezzel a benyomást keltve, hogy az alakzat a dia fölé van emelve. Állítsa be a színét, irányát, távolságát és elmosódási sugarát, hogy megfeleljen a sablon világításának és stílusának.

Ez a Python kód bemutatja, hogyan alkalmazza a [külső árnyék hatást](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getOuterShadowEffect) egy téglalapra:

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

![Shadow effect](shadow_effect.png)

#### **Az árnyék irányának vezérlése, amikor egy alakzat forog**

Alapértelmezés szerint a külső árnyék az alakzattal együtt forog. Ahhoz, hogy a különböző forgású alakzatok ugyanabból az irányból legyenek megvilágítva, hívja meg a [setRotateShadowWithShape](https://reference.aspose.com/slides/python-java/aspose.slides/outershadow/#setRotateShadowWithShape) `False` értékkel, és használja a [setDirection](https://reference.aspose.com/slides/python-java/aspose.slides/outershadow/#setDirection) metódust, hogy ugyanazt az irányt adja az árnyékoknak.

A példa két kék nyilat hoz létre szürke árnyékokkal, amelyek 42 ponttal jobbra vannak eltolva (0°). Ezután duplikálja a diát, és mindkét nyilat 90°‑kal óramutatóval megegyező irányba forgatja.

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

A második dián a bal nyíl lefelé vet árnyékot, míg a jobb nyíl továbbra is jobbra vet árnyékot. A beállított irány mindkét árnyék esetén 0° marad.

![PowerPoint megjelenítés 90° forgatás előtt és után. Mindkét árnyék jobbra kezdi, forgatás után az árnyék a bal nyíl alá kerül, a jobb nyílnál jobbra marad.](arrow-shadow-rotation.png)

### **Belső árnyék alkalmazása**

Sablon vizuális stílusának reprodukálásakor használjon belső árnyékot, hogy a kártya vagy panel mélyedő hatást kapjon. A külső árnyék az alakzaton kívülre terjed, és azt emeltnek mutatja, míg a belső árnyék az élok belsejét árnyékolja.

Az [enableInnerShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enableInnerShadowEffect) meghívásával, majd a [getInnerShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getInnerShadowEffect) által visszaadott árnyék konfigurálásával. A nagyobb elmosódási sugárértékek lágyabb éleket eredményeznek.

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

### **Előre beállított árnyék alkalmazása, módosítása és eltávolítása**

Az [enablePresetShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enablePresetShadowEffect) meghívásával, majd a [setPreset](https://reference.aspose.com/slides/python-java/aspose.slides/presetshadow/#setPreset) használatával válasszon egy [PresetShadowType](https://reference.aspose.com/slides/python-java/aspose.slides/presetshadowtype/). A stílus váltásához módosítsa az előre beállítást ugyanazon az alakzaton. A [disablePresetShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disablePresetShadowEffect) meghívásával eltávolíthatja az árnyékot, miközben megőrzi a kitöltést és a körvonalat.

A példa minden lépésben lemásolja a téglalapot, így egy dián összehasonlíthatja mind a négy állapotot egymás mellett. Mindkét árnyék 10 ponttal van eltolva. A 225° irány az első árnyékot a téglalap fölé és balra helyezi. A 45° irány a másodikat alulra és jobbra helyezi.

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

| Eredeti | Első előre beállítás | Második előre beállítás | Eltávolítás után |
| :---: | :---: | :---: | :---: |
| ![Nincs árnyék](preset_shadow_original.png) | ![Bal felső árnyék](preset_shadow_top_left.png) | ![Jobb alsó árnyék](preset_shadow_bottom_right.png) | ![Nincs árnyék eltávolítás után](preset_shadow_removed.png) |

## **Visszatükröző hatás alkalmazása**

Aspose.Slides for Python via Java esetén visszatükröző hatás alkalmazásához tükörszerű tükröződést adhat alakzatokhoz, beállítva például a távolságot, átlátszóságot és méretet. Ez a hatás javítja a prezentációk esztétikáját, csinosabb és kifinomultabb megjelenést kölcsönözve az alakzatoknak. Egyszerű kóddal könnyen megvalósítható, lehetővé téve a gyors alkalmazást több elemre a konzisztens tervezéshez.

Ez a Python kód bemutatja, hogyan alkalmazza a [tükröző hatást](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getReflectionEffect) egy alakzatra:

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

![Tükröző hatás](reflection_effect.png)

### **A tükrözés halványodásának vezérlése**

[setStartPosAlpha](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setStartPosAlpha) és [setEndPosAlpha](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setEndPosAlpha) határozza meg, **hol** kezdődik és ér véget a halványodás, a távolság százalékában. [setStartReflectionOpacity](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setStartReflectionOpacity) és [setEndReflectionOpacity](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setEndReflectionOpacity) határozza meg, **mennyire átlátszatlan** a tükrözés ezen pozíciókban. Például, ha a pozíciók 0% és 50%, az átlátszatlanság 80% és 0%, a tükrözés 80% átlátszatlansággal kezdődik, és a gradient felénél teljesen átlátszóvá válik.

[setDirection](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setDirection) állítja be azt a szöget, amelyen a tükrözés el van tolva az alakzattól. [setFadeDirection](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setFadeDirection) állítja be azt a szöget, amely mentén az átlátszatlanság változik. A példa az összes öt tükrözést a téglalapjaik alá helyezi, és méretüket, távolságukat és elmosódásukat azonosra állítja.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, RectangleAlignment, SaveFormat, ShapeType, SlideSizeScaleType

presentation = Presentation()
try:
    presentation.getSlideSize().setSize(720, 200, SlideSizeScaleType.DoNotScale)
    slide = presentation.getSlides().get_Item(0)

    # Kezdőpozíció (%), végpozíció (%), kezdő opacitás (%), vég opacitás (%), halványodási szög (fok).
    settings = [
        (0, 100, 80, 0, 90),
        (50, 100, 80, 0, 90),
        (0, 50, 80, 0, 90),
        (0, 100, 50, 25, 90),
        (0, 100, 80, 0, 0),
    ]

    for i, (start_pos, end_pos, start_opacity, end_opacity, fade_angle) in enumerate(settings):
        x = 16 + 144 * i
        shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, x, 48, 112, 62)
        shape.getEffectFormat().enableReflectionEffect()
        reflection = shape.getEffectFormat().getReflectionEffect()
        reflection.setRectangleAlign(RectangleAlignment.Bottom)
        reflection.setDirection(90)
        reflection.setDistance(6)
        reflection.setScaleHorizontal(100)
        reflection.setScaleVertical(-100)
        reflection.setBlurRadius(0)
        reflection.setStartPosAlpha(start_pos)
        reflection.setEndPosAlpha(end_pos)
        reflection.setStartReflectionOpacity(start_opacity)
        reflection.setEndReflectionOpacity(end_opacity)
        reflection.setFadeDirection(fade_angle)

    presentation.save("reflection_fade.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![Öt feliratozott téglalap egy sorban. Az első négy tükrözés lefelé halványul, az utolsó jobbra](reflection_fade.png)

- **Alapvonal.** Az átlátszatlanság 80%-ról 0%-ra csökken a tükrözés teljes magassága alatt.  
- **Később kezdődik.** A felső fele 80% átlátszatlanságú marad. A halványodás a közepénél kezdődik.  
- **Korábban végződik.** A tükrözés a közép alatti részben 0% átlátszatlanságot ér el, az alsó felét átlátszóvá téve.  
- **Különböző átlátszatlanságok.** A halványodás a teljes magasságot lefedi, 50% átlátszatlansággal kezd, és 25%-nál végződik, így az alsó él látható marad.  
- **Vízszintes halványodás.** Hasonlítsa össze az utolsó téglalapot a bal szélső alapvonallal. Mindkét tükrözés 90°-kal lefelé van eltolva. A halványodási szög 90°‑ról 0°‑ra változtatása a gradientet jobbra fordítja.

## **Fénylő hatás alkalmazása**

Aspose.Slides for Python via Java esetén egy alakzatra a fénylő hatás alkalmazásához lágy, ragyogó aurát adhat az alakzat köré, szabályozva például a színt és a méretet. Ez a hatás segít kiemelni az alakzatokat, és vonzó, szemfelkeltő vizuális elemet ad a prezentációhoz. Egyszerűen, minimális kóddal megvalósítható, javítva a diák általános megjelenését.

Ez a Python kód bemutatja, hogyan alkalmazza a [fénylő hatást](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getGlowEffect) egy alakzatra:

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

## **Puha szélű hatás alkalmazása**

Aspose.Slides for Python via Java esetén puha szélű hatás alkalmazásával egy sima, elmosódott átmenetet hozhat létre az alakzat szélein. Ez a hatás finomabb és kifinomultabb megjelenést ad, amely tökéletes a természetesen lágyabb megjelenést igénylő tervekhez. Könnyen állíthatja a paramétereket, például a sugarat, hogy a kívánt hatást elérje a különböző alakzatoknál a prezentációban.

Ez a Python kód bemutatja, hogyan alkalmazza a [puha szélű hatást](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getSoftEdgeEffect) egy alakzatra:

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

![Puha szélű hatás](soft_edges_effect.png)

## **Elmosódás hatás alkalmazása**

Használja az alakzat elmosódását, hogy lágyabbá tegye az alakzat kitöltését és körvonalát, miközben az alakzat szerkeszthető marad. Hívja meg a [setBlurEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#setBlurEffect) metódust az alakzat effectformat objektumán. A sugár pontban (1/72 hüvelyk) van mérve: használjon nem negatív értéket, a nagyobb értékek erősebb elmosódást eredményeznek. A nulla sugár változatlan megjelenést hagy.

A [getGrow](https://reference.aspose.com/slides/python-java/aspose.slides/blur/#getGrow) beállítás szabályozza a hatás látható határait. `False` esetén az elmosódás az eredeti festett határokra (beleértve a körvonalat) lesz levágva. `True` esetén az elmosódás túlnyúlhat ezen határokon. egyik beállítás sem változtatja az alakzat pozícióját vagy méreteit.

Az alábbi összehasonlítás ugyanazt a kitöltést, körvonalat és alakzati méreteket használja minden esetben. A felső sor `grow = False` értéket használ; az alsó sor `grow = True` értéket használ.

![Eredeti téglalap összehasonlítva 5 és 15 pont elmosódási sugárral, a növelés letiltásával és engedélyezésével](shape_blur_comparison.png)

Ez a Python példa egy narancssárga téglalapot hoz létre sötétkék körvonallal, 5 pont elmosódást alkalmaz, majd a [setBlurEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#setBlurEffect) újbóli meghívásával 15 pontra növeli. Mindkét elmosódott állapotot elmenti, majd a [disableBlurEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disableBlurEffect) meghívásával elmenti az alakzatot elmosódás nélkül.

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

Az alakzat elmosódása egyszerre érinti a kitöltést és a körvonalat. A puha szélű hatás az alakzat széleit halványítja, míg az árnyék elmosódása csak az árnyékot lágyítja. A képeken végzett átalakítási hatások a képtartalmon működnek; ez a példa közvetlenül az alakzat effectformat objektumára alkalmaz elmosódást, anélkül, hogy az alakzatot képpé konvertálná.

## **Kitöltés felülírásának alkalmazása**

Egy alakzat [getFillFormat](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getFillFormat) metódusa visszaadja az alap kitöltés beállításait. Hívja meg az [enableFillOverlayEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enableFillOverlayEffect) metódust, hogy második kitöltést adjon hozzá. A [getFillOverlayEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getFillOverlayEffect) által visszaadott átfedésen a [getFillFormat](https://reference.aspose.com/slides/python-java/aspose.slides/filloverlay/#getFillFormat) használatával állítsa be az átfedés színét. A [setBlend](https://reference.aspose.com/slides/python-java/aspose.slides/filloverlay/#setBlend) metódusa egy [FillBlendMode](https://reference.aspose.com/slides/python-java/aspose.slides/fillblendmode/) értéket vesz, amely szabályozza a két kitöltés kombinációját.

A példa az eredeti kék téglalapot megtartja összehasonlításként. Egy másolatra szilárd korall átfedést alkalmaz, majd a következő másolaton csak a keverési módot módosítja. Az utolsó másolaton a [disableFillOverlayEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disableFillOverlayEffect) eltávolítja az átfedést, hogy az alap kitöltést láthatóvá tegye.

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

PowerPointban a `Multiply` sötétíti a kék téglalapot, a `Screen` pedig világosabbá teszi. Az átfedés eltávolítása után az utolsó téglalap megegyezik az eredetivel.

![Négy téglalap PowerPointban, balról jobbra: eredeti kék, `Multiply`‑al sötétítve, `Screen`‑el világosítva, és újra kék az átfedés eltávolítása után](fill_overlay_comparison.png)

## **GYIK**

**Alkalmazhatok több hatást ugyanarra az alakzatra?**

Igen, különböző hatásokat, például árnyékot, tükrözést és fénylést kombinálhat egyetlen alakzaton, hogy dinamikusabb megjelenést érjen el.

**Milyen alakzatokra alkalmazhatok hatásokat?**

Hatásokat különböző alakzatokra alkalmazhat, beleértve az automatikus alakzatokat, diagramokat, táblázatokat, képeket, SmartArt objektumokat, OLE objektumokat és másokat.

**Alkalmazhatok hatásokat csoportosított alakzatokra?**

Igen, hatásokat csoportosított alakzatokra is alkalmazhat. A hatás az egész csoportra vonatkozik.