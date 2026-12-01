---
title: WordArt hatások létrehozása és alkalmazása Pythonon keresztül Java-val
linktitle: WordArt
type: docs
weight: 110
url: /hu/python-java/wordart/
keywords:
- WordArt
- WordArt létrehozása
- WordArt sablon
- WordArt effektus
- árnyékhatás
- tükröződés hatás
- ragyogás hatás
- WordArt átalakítás
- 3D hatás
- külső árnyék hatás
- belső árnyék hatás
- PowerPoint
- prezentáció
- Python
- Java
- Aspose.Slides
description: "WordArt hatásokat hozhat létre és testreszabhat az Aspose.Slides for Python via Java segítségével. Ez a lépésről‑lépésre útmutató segít a fejlesztőknek professzionális szöveggel gazdagabbá tenni a prezentációkat Pythonon keresztül Java‑val."
---
## **Áttekintés**

A WordArt hatások lehetővé teszik a szöveg stílusának beállítását kitöltésekkel, körvonalakkal, árnyékokkal, tükröződésekkel, ragyogással, átalakításokkal és 3D formázással. Ez a cikk bemutatja, hogyan hozhatók létre és testre szabhatók ezek a hatások PowerPoint‑prezentációkban az Aspose.Slides for Python via Java segítségével, Microsoft Office telepítése nélkül.

## **Egyszerű WordArt sablon létrehozása és alkalmazása szövegre**

Az alábbi példák egyszerű WordArt stílust hoznak létre a szöveg, betűtípus, minta kitöltés és körvonal beállításával.

Minden példa új prezentációt hoz létre, és egy téglalapot ad az első diára; bemeneti fájl nem szükséges. Az első példában a szöveg "Aspose.Slides". A alakzat pozíciója és méretei pontokban vannak megadva:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    auto_shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200)
    text_frame = auto_shape.getTextFrame()

    portion = text_frame.getParagraphs().get_Item(0).getPortions().get_Item(0)
    portion.setText("Aspose.Slides")
finally:
    presentation.dispose()
```

Állítsa a betűtípust Arial Black-ra 36 pontra, hogy a formázás jobban látható legyen:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FontData, Presentation, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    auto_shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200)

    portion = auto_shape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0)
    portion.setText("Aspose.Slides")
    font = FontData("Arial Black")
    portion.getPortionFormat().setLatinFont(font)
    portion.getPortionFormat().setFontHeight(36)
finally:
    presentation.dispose()
```

Alkalmazzon egy [SmallGrid](https://reference.aspose.com/slides/python-java/aspose.slides/patternstyle/#SmallGrid) mintát sötét narancssárga előtérrel és fehér háttérrel, majd adjon hozzá egy 1 pont széles fekete szövegkontúrt:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, FontData, PatternStyle, Presentation, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    auto_shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200)

    portion = auto_shape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0)
    portion.setText("Aspose.Slides")
    font = FontData("Arial Black")
    portion.getPortionFormat().setLatinFont(font)
    portion.getPortionFormat().setFontHeight(36)

    portion.getPortionFormat().getFillFormat().setFillType(FillType.Pattern)
    dark_orange = Color(255, 140, 0)
    portion.getPortionFormat().getFillFormat().getPatternFormat().getForeColor().setColor(dark_orange)
    portion.getPortionFormat().getFillFormat().getPatternFormat().getBackColor().setColor(Color.WHITE)
    portion.getPortionFormat().getFillFormat().getPatternFormat().setPatternStyle(PatternStyle.SmallGrid)

    portion.getPortionFormat().getLineFormat().setWidth(1)
    portion.getPortionFormat().getLineFormat().getFillFormat().setFillType(FillType.Solid)
    portion.getPortionFormat().getLineFormat().getFillFormat().getSolidFillColor().setColor(Color.BLACK)
finally:
    presentation.dispose()
```

Az eredményül kapott szöveg:

![Az egyszerű WordArt sablon](WordArt_template.png)

## **Más WordArt hatások alkalmazása**

Az alábbi példák bemutatják, hogyan alkalmazhatók árnyékok, tükröződések, ragyogás, átalakítások és 3D hatások a szövegre.

### **Külső árnyék hatások alkalmazása**

Egy külső árnyék mélységet ad azzal, hogy a szöveg mögé helyezi az árnyékot. Testreszabhatja a színét, irányát, távolságát, elmosódási sugárát, méretét és dőlésszögét.

Ez a példa meghívja a [enableOuterShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enableOuterShadowEffect) metódust, és egy fekete árnyékot állít be 4 pont elmosódási sugárral, 230 fokos iránnyal és 30 pont távolsággal. A 100-as méretezési értékek megőrzik az árnyék méretét, míg a vízszintes dőlésszög 20 fokkal döntja el. Az alfa transzformáció 32 % átlátszatlanságot állít be:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import ColorTransformOperation, FontData, Presentation, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    auto_shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200)

    portion = auto_shape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0)
    portion.setText("Aspose.Slides")
    font = FontData("Arial Black")
    portion.getPortionFormat().setLatinFont(font)
    portion.getPortionFormat().setFontHeight(36)

    portion.getPortionFormat().getEffectFormat().enableOuterShadowEffect()
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().getShadowColor().setColor(Color.BLACK)
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setScaleHorizontal(100)
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setScaleVertical(100)
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setBlurRadius(4)
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setDirection(230)
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setDistance(30)
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setSkewHorizontal(20)
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setSkewVertical(0)
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().getShadowColor().getColorTransform().add(ColorTransformOperation.SetAlpha, 0.32)
finally:
    presentation.dispose()
```

Az eredményül kapott szöveg:

![A külső árnyék effektus](outer_shadow_effect.png)

{{% alert color="info" title="Note" %}}
- Ha a külső és az előre definiált árnyékokat együtt használják, csak a külső árnyék kerül alkalmazásra.
- Ha a külső és a belső árnyékok egyszerre vannak használatban, az eredményes effektus a PowerPoint 2013‑ban duplázódik, míg a PowerPoint 2007‑ben csak a külső árnyék kerül alkalmazásra.
{{% /alert %}}

### **Tükröződés hatások alkalmazása**

A tükröződés a szöveg tükrözött másolatát hozza létre. Pozíciójának, méretének, elmosódásának és átlátszatlanságának beállításával szabályozhatja a megjelenését.

Ez a példa meghívja a [enableReflectionEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enableReflectionEffect) metódust, és függőlegesen tükrözi a reflexiót -100 %-os mérettel. 0,5‑pont elmosódási sugárral és 4,72‑pont távolsággal használja. Az átlátszatlanság 60 %-ról 0,9 %-ra csökken a 0 % és 60 % közötti pozíciók között a reflexió mentén:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FontData, Presentation, RectangleAlignment, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    auto_shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200)

    portion = auto_shape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0)
    portion.setText("Aspose.Slides")
    font = FontData("Arial Black")
    portion.getPortionFormat().setLatinFont(font)
    portion.getPortionFormat().setFontHeight(36)

    portion.getPortionFormat().getEffectFormat().enableReflectionEffect()
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setBlurRadius(0.5)
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setDistance(4.72)
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setStartPosAlpha(0)
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setEndPosAlpha(60)
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setDirection(90)
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setScaleHorizontal(100)
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setScaleVertical(-100)
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setStartReflectionOpacity(60)
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setEndReflectionOpacity(0.9)
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setRectangleAlign(RectangleAlignment.BottomLeft)
finally:
    presentation.dispose()
```

![A tükröződés effektus](reflection_effect.png)

A vizuális összehasonlításhoz a gradient pozíciók, átlátszatlansági értékek és halványodási szögek tekintetében lásd a [A tükröződés halványodásának vezérlése](/slides/hu/python-java/shape-effect/#control-the-reflection-fade).

### **Ragyogás hatások alkalmazása**

Egy ragyogás puha színes körvonalat ad a szöveg köré. Szín, átlátszatlanság és sugár beállításával szabályozhatja az effektust.

Ez a példa meghívja a [enableGlowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enableGlowEffect) metódust, és egy 54 %-os átlátszatlanságú, 7 pont sugárú piros ragyogást alkalmaz:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import ColorTransformOperation, FontData, Presentation, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    auto_shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200)

    portion = auto_shape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0)
    portion.setText("Aspose.Slides")
    font = FontData("Arial Black")
    portion.getPortionFormat().setLatinFont(font)
    portion.getPortionFormat().setFontHeight(36)

    portion.getPortionFormat().getEffectFormat().enableGlowEffect()
    portion.getPortionFormat().getEffectFormat().getGlowEffect().getColor().setColor(Color.RED)
    portion.getPortionFormat().getEffectFormat().getGlowEffect().getColor().getColorTransform().add(ColorTransformOperation.SetAlpha, 0.54)
    portion.getPortionFormat().getEffectFormat().getGlowEffect().setRadius(7)
finally:
    presentation.dispose()
```

![A ragyogás effektus](glow_effect.png)

### **WordArt átalakítások alkalmazása**

A WordArt átalakítások hajlítják, nyújtják vagy torzítják a szövegrészt.

Állítsa a [setTransform](https://reference.aspose.com/slides/python-java/aspose.slides/textframeformat/#setTransform) értékét [ArchUpPour](https://reference.aspose.com/slides/python-java/aspose.slides/textshapetype/#ArchUpPour) módra, hogy az egész szövegkeretet felfelé ívelje:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, ShapeType, TextShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    auto_shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200)

    text_frame = auto_shape.getTextFrame()
    text_frame.setText("Aspose.Slides")
    text_frame.getTextFrameFormat().setTransform(TextShapeType.ArchUpPour)
finally:
    presentation.dispose()
```

![A WordArt átalakítás](transform_effect.png)

{{% alert color="info" title="Note" %}}
Az Aspose.Slides for Python via Java előre definiált [átalakítási típusokat](https://reference.aspose.com/slides/python-java/aspose.slides/textshapetype/) biztosít.
{{% /alert %}}

### **3D hatások alkalmazása alakzatokra és szövegre**

3D hatásokat lehet alkalmazni egy alakzatra vagy annak szövegére. A rézsúlyok, kiemelés, világítás és kamera beállítások szabályozzák a végeredményt.

Az alábbi példa a [ThreeDFormat](https://reference.aspose.com/slides/python-java/aspose.slides/threedformat/) osztályt használja, hogy körkörös rézsúlyokat, narancssárga kiemelést és sötétvörös körvonalat adjon a téglalaphoz. A rézsúlyok méretei, kiemelés magassága, körvonal szélessége és mélysége pontokban van megadva. Egy műanyag anyag, kiegyensúlyozott megvilágítás, amely 40 fokkal Z tengely körül forog, és egy perspektív kamera határozza meg megjelenését:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BevelPresetType, CameraPresetType, LightRigPresetType, LightingDirection, MaterialPresetType, Presentation, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    auto_shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200)
    auto_shape.getTextFrame().setText("Aspose.Slides")

    auto_shape.getThreeDFormat().getBevelBottom().setBevelType(BevelPresetType.Circle)
    auto_shape.getThreeDFormat().getBevelBottom().setHeight(10.5)
    auto_shape.getThreeDFormat().getBevelBottom().setWidth(10.5)

    auto_shape.getThreeDFormat().getBevelTop().setBevelType(BevelPresetType.Circle)
    auto_shape.getThreeDFormat().getBevelTop().setHeight(12.5)
    auto_shape.getThreeDFormat().getBevelTop().setWidth(11)

    orange = Color(255, 165, 0)
    auto_shape.getThreeDFormat().getExtrusionColor().setColor(orange)
    auto_shape.getThreeDFormat().setExtrusionHeight(6)

    dark_red = Color(139, 0, 0)
    auto_shape.getThreeDFormat().getContourColor().setColor(dark_red)
    auto_shape.getThreeDFormat().setContourWidth(1.5)

    auto_shape.getThreeDFormat().setDepth(3)

    auto_shape.getThreeDFormat().setMaterial(MaterialPresetType.Plastic)

    auto_shape.getThreeDFormat().getLightRig().setDirection(LightingDirection.Top)
    auto_shape.getThreeDFormat().getLightRig().setLightType(LightRigPresetType.Balanced)
    auto_shape.getThreeDFormat().getLightRig().setRotation(0, 0, 40)

    auto_shape.getThreeDFormat().getCamera().setCameraType(CameraPresetType.PerspectiveContrastingRightFacing)
finally:
    presentation.dispose()
```

![Az alakzat 3D effektusa](shape_3D_effect.png)

Ez a példa hasonló 3D formázást alkalmaz a szövegre a [TextFrameFormat.getThreeDFormat](https://reference.aspose.com/slides/python-java/aspose.slides/textframeformat/#getThreeDFormat) metóduson keresztül. A kisebb rézsúlyok a betűk szélét formálják, míg a kiemelés és a világítás mélységet ad a szövegnek:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BevelPresetType, CameraPresetType, LightRigPresetType, LightingDirection, MaterialPresetType, Presentation, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    auto_shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200)
    text_frame = auto_shape.getTextFrame()
    text_frame.setText("Aspose.Slides")

    text_frame.getTextFrameFormat().getThreeDFormat().getBevelBottom().setBevelType(BevelPresetType.Circle)
    text_frame.getTextFrameFormat().getThreeDFormat().getBevelBottom().setHeight(3.5)
    text_frame.getTextFrameFormat().getThreeDFormat().getBevelBottom().setWidth(3.5)

    text_frame.getTextFrameFormat().getThreeDFormat().getBevelTop().setBevelType(BevelPresetType.Circle)
    text_frame.getTextFrameFormat().getThreeDFormat().getBevelTop().setHeight(4)
    text_frame.getTextFrameFormat().getThreeDFormat().getBevelTop().setWidth(4)

    orange = Color(255, 165, 0)
    text_frame.getTextFrameFormat().getThreeDFormat().getExtrusionColor().setColor(orange)
    text_frame.getTextFrameFormat().getThreeDFormat().setExtrusionHeight(6)

    dark_red = Color(139, 0, 0)
    text_frame.getTextFrameFormat().getThreeDFormat().getContourColor().setColor(dark_red)
    text_frame.getTextFrameFormat().getThreeDFormat().setContourWidth(1.5)

    text_frame.getTextFrameFormat().getThreeDFormat().setDepth(3)

    text_frame.getTextFrameFormat().getThreeDFormat().setMaterial(MaterialPresetType.Plastic)

    text_frame.getTextFrameFormat().getThreeDFormat().getLightRig().setDirection(LightingDirection.Top)
    text_frame.getTextFrameFormat().getThreeDFormat().getLightRig().setLightType(LightRigPresetType.Balanced)
    text_frame.getTextFrameFormat().getThreeDFormat().getLightRig().setRotation(0, 0, 40)

    text_frame.getTextFrameFormat().getThreeDFormat().getCamera().setCameraType(CameraPresetType.PerspectiveContrastingRightFacing)
finally:
    presentation.dispose()
```

![A szöveg 3D effektusa](text_3D_effect.png)

{{% alert color="info" title="Note" %}}
3D hatások szövegre vagy alakzataira – és ezek kölcsönhatása – specifikus szabályok szerint működik. Tekintsünk egy jelenetet, amely magában foglalja a szöveget és a tartalmazó alakzatot. Egy 3D effektus magában foglalja az objektum 3D reprezentációját és a benne elhelyezkedő jelenetet.

- Ha a jelenet mind az alakzatra, mind a szövegre be van állítva, az alakzat jelenete előnyben részesül, és a szöveg jelenete figyelmen kívül marad.
- Ha az alakzatnak nincs saját jelenete, de van 3D reprezentációja, akkor a szöveg jelenete kerül felhasználásra.
- Ha az alakzatnak egyáltalán nincs 3D effektusa, laposnak tekintik, és a 3D effektus csak a szövegre kerül alkalmazásra.

Ezek a viselkedések a [ThreeDFormat.getLightRig](https://reference.aspose.com/slides/python-java/aspose.slides/threedformat/#getLightRig) és a [ThreeDFormat.getCamera](https://reference.aspose.com/slides/python-java/aspose.slides/threedformat/#getCamera) metódusokra vonatkoznak.
{{% /alert %}}

A szöveg lapos és olvasható tartásához, miközben megőrzi az alakzat 3D formázását, lásd a [Szöveg laposra tartása 3D alakzaton](/slides/hu/python-java/3d-presentation/) oldalt a két beállítás összehasonlításáért és egy teljes Python példáért.

## **GYIK**

**Használhatok WordArt hatásokat különböző betűtípusokkal vagy írásrendszerekkel (pl. arab, kínai)?**

Igen, az Aspose.Slides for Python via Java támogatja a Unicode-ot, és minden főbb betűtípussal és írásrendszerrel működik. A WordArt hatások, mint az árnyék, kitöltés és körvonal, a nyelvtől függetlenül alkalmazhatók, bár a betűtípus elérhetősége és megjelenítése a rendszer betűtípusaiktól függhet.

**Alkalmazhatok WordArt hatásokat a diamester elemekre?**

Igen, a WordArt hatásokat alkalmazhatja a mesterdiák alakzataira, beleértve a címhelyőrzőket, lábléceket vagy háttérszöveget. A mesterelrendezésen végzett módosítások minden kapcsolódó diára kihatnak.

**A WordArt hatások befolyásolják a prezentáció fájlméretét?**

Enyhén. A WordArt hatások, mint az árnyékok, ragyogások és színátmenetes kitöltések, kismértékben növelhetik a fájlméretet a hozzáadott formázási metaadatok miatt, de a különbség általában elhanyagolható.

**Megtekinthetem a WordArt hatások eredményét anélkül, hogy elmenteném a prezentációt?**

Igen, a WordArt-ot tartalmazó diákat képek (például PNG, JPEG) formájában renderelheti a [Slide.getImage](https://reference.aspose.com/slides/python-java/aspose.slides/slide/#getImage) metódussal, vagy az egyes alakzatokat a [Shape.getImage](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getImage) metódussal. Ez lehetővé teszi, hogy memóriában vagy a képernyőn tekintse meg az eredményt a teljes prezentáció mentése vagy exportálása előtt.