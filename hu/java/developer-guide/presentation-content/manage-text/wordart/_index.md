---
title: WordArt hatások létrehozása és alkalmazása Java-ban
linktitle: WordArt
type: docs
weight: 110
url: /hu/java/wordart/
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
- Java
- Aspose.Slides
description: "WordArt hatások létrehozása és testreszabása az Aspose.Slides for Java-ban. Ez a lépésről‑lépésre útmutató segít a fejlesztőknek professzionális szöveggel gazdagítani a prezentációkat Java‑ban."
---
## **Áttekintés**

A WordArt hatások lehetővé teszik a szöveg formázását töltésekkel, körvonalakkal, árnyékokkal, tükröződésekkel, ragyogással, átalakításokkal és 3D formázással. Ez a cikk elmagyarázza, hogyan hozhatók létre és testreszabhatók ezek a hatások PowerPoint‑prezentációkban az Aspose.Slides for Java használatával, anélkül, hogy a Microsoft Office telepítve lenne.

## **Egyszerű WordArt sablon létrehozása és alkalmazása szövegre**

A következő példák egyszerű WordArt stílust hoznak létre a szöveg, a betűtípus, a minta kitöltés és a körvonal beállításával.

Minden példa egy új prezentációt hoz létre, és egy téglalapot ad az első diájához; bemeneti fájl nem szükséges. Az első példa a szöveget „Aspose.Slides” -re állítja. A forma pozíciója és méretei pontokban vannak meghatározva:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape autoShape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);
    ITextFrame textFrame = autoShape.getTextFrame();

    IPortion portion = textFrame.getParagraphs().get_Item(0).getPortions().get_Item(0);
    portion.setText("Aspose.Slides");
} finally {
    presentation.dispose();
}
```

Állítsa be a betűtípust Arial Black-ra 36 pont méretben, hogy a formázás jobban látható legyen:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape autoShape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

    IPortion portion = autoShape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0);
    portion.setText("Aspose.Slides");
    FontData font = new FontData("Arial Black");
    portion.getPortionFormat().setLatinFont(font);
    portion.getPortionFormat().setFontHeight(36);
} finally {
    presentation.dispose();
}
```

Alkalmazzon egy [SmallGrid](https://reference.aspose.com/slides/java/com.aspose.slides/patternstyle/#SmallGrid) mintát sötét narancssárga előtérrel és fehér háttérrel, majd adjon hozzá egy fekete szöveg körvonalat 1 pont szélességgel:

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape autoShape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

    IPortion portion = autoShape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0);
    portion.setText("Aspose.Slides");
    FontData font = new FontData("Arial Black");
    portion.getPortionFormat().setLatinFont(font);
    portion.getPortionFormat().setFontHeight(36);

    portion.getPortionFormat().getFillFormat().setFillType(FillType.Pattern);
    Color darkOrange = new Color(255, 140, 0);
    portion.getPortionFormat().getFillFormat().getPatternFormat().getForeColor().setColor(darkOrange);
    portion.getPortionFormat().getFillFormat().getPatternFormat().getBackColor().setColor(Color.WHITE);
    portion.getPortionFormat().getFillFormat().getPatternFormat().setPatternStyle(PatternStyle.SmallGrid);

    portion.getPortionFormat().getLineFormat().setWidth(1);
    portion.getPortionFormat().getLineFormat().getFillFormat().setFillType(FillType.Solid);
    portion.getPortionFormat().getLineFormat().getFillFormat().getSolidFillColor().setColor(Color.BLACK);
} finally {
    presentation.dispose();
}
```

Az eredményül kapott szöveg:

![Az egyszerű WordArt sablon](WordArt_template.png)

## **Más WordArt hatások alkalmazása**

A következő példák bemutatják, hogyan alkalmazhatók árnyékok, tükröződések, ragyogás, átalakítások és 3D hatások a szövegre.

### **Külső árnyék hatások alkalmazása**

A külső árnyék mélységet ad azáltal, hogy a szöveg mögé helyez egy árnyékot. Színezését, irányát, távolságát, elmosódási sugarát, méretarányát és döntését testre szabhatja.

Ez a példa meghívja a [enableOuterShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#enableOuterShadowEffect--) metódust, és egy fekete árnyékot állít be 4 pont elmosódási sugárral, 230 fokos iránnyal és 30 pont távolsággal. A 100-as méretarány megőrzi az árnyék méretét, míg a vízszintes döntés 20 fokkal döntja el. Az alfa transzformáció 32 %-os átlátszatlanságot állít be:

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape autoShape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

    IPortion portion = autoShape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0);
    portion.setText("Aspose.Slides");
    FontData font = new FontData("Arial Black");
    portion.getPortionFormat().setLatinFont(font);
    portion.getPortionFormat().setFontHeight(36);

    portion.getPortionFormat().getEffectFormat().enableOuterShadowEffect();
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().getShadowColor().setColor(Color.BLACK);
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setScaleHorizontal(100);
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setScaleVertical(100);
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setBlurRadius(4);
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setDirection(230);
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setDistance(30);
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setSkewHorizontal(20);
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setSkewVertical(0);
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().getShadowColor().getColorTransform().add(ColorTransformOperation.SetAlpha, 0.32f);
} finally {
    presentation.dispose();
}
```

Az eredményül kapott szöveg:

![A külső árnyék hatás](outer_shadow_effect.png)

{{% alert color="info" title="Note" %}}
- Amikor a külső és az előre beállított árnyékok együtt vannak használva, csak a külső árnyék kerül alkalmazásra.
- Ha a külső és a belső árnyékok egyszerre vannak használva, a kapott hatás a PowerPoint verziójától függ. Például a PowerPoint 2013-ban a hatás duplázódik, míg a PowerPoint 2007-ben csak a külső árnyék alkalmazódik.
{{% /alert %}}

### **Tükrözés hatások alkalmazása**

A tükrözés a szöveg egy tükrözött másolatát hozza létre. Pozícióját, méretarányát, elmosódását és átlátszatlanságát állíthatja be a megjelenés szabályozásához.

Ez a példa meghívja a [enableReflectionEffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#enableReflectionEffect--) metódust, és függőlegesen tükrözi a tükrözést -100 %-os méretarányban. 0,5 pont elmosódási sugarat és 4,72 pont távolságot használ. Az átlátszatlanság 60 %-ról 0,9 %-ra csökken a 0 % és 60 % közötti pozíciók között:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape autoShape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

    IPortion portion = autoShape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0);
    portion.setText("Aspose.Slides");
    FontData font = new FontData("Arial Black");
    portion.getPortionFormat().setLatinFont(font);
    portion.getPortionFormat().setFontHeight(36);

    portion.getPortionFormat().getEffectFormat().enableReflectionEffect();
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setBlurRadius(0.5);
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setDistance(4.72);
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setStartPosAlpha(0f);
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setEndPosAlpha(60f);
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setDirection(90);
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setScaleHorizontal(100);
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setScaleVertical(-100);
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setStartReflectionOpacity(60f);
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setEndReflectionOpacity(0.9f);
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setRectangleAlign(RectangleAlignment.BottomLeft);
} finally {
    presentation.dispose();
}
```

Az eredményül kapott szöveg:

![A tükrözés hatás](reflection_effect.png)

Lásd a [A tükrözés elhalványulásának szabályozása](/slides/hu/java/shape-effect/#control-the-reflection-fade) című oldalt a színátmeneti pozíciók, átlátszatlansági értékek és elhalványulási szögek vizuális összehasonlításáért.

### **Ragyogás hatások alkalmazása**

A ragyogás a szöveg köré puha színes körvonalat ad. Színét, átlátszatlanságát és sugarát állíthatja a hatás szabályozásához.

Ez a példa meghívja a [enableGlowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#enableGlowEffect--) metódust, és egy vörös ragyogást alkalmaz 54 %-os átlátszatlansággal és 7 pont sugarral:

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape autoShape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

    IPortion portion = autoShape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0);
    portion.setText("Aspose.Slides");
    FontData font = new FontData("Arial Black");
    portion.getPortionFormat().setLatinFont(font);
    portion.getPortionFormat().setFontHeight(36);

    portion.getPortionFormat().getEffectFormat().enableGlowEffect();
    portion.getPortionFormat().getEffectFormat().getGlowEffect().getColor().setColor(Color.RED);
    portion.getPortionFormat().getEffectFormat().getGlowEffect().getColor().getColorTransform().add(ColorTransformOperation.SetAlpha, 0.54f);
    portion.getPortionFormat().getEffectFormat().getGlowEffect().setRadius(7);
} finally {
    presentation.dispose();
}
```

Az eredményül kapott szöveg:

![A ragyogás hatás](glow_effect.png)

### **WordArt átalakítások alkalmazása**

A WordArt átalakítások hajlítják, nyújtják vagy torzítják a szövegtömböt.

Állítsa be a [setTransform](https://reference.aspose.com/slides/java/com.aspose.slides/textframeformat/#setTransform-byte-) értékét [ArchUpPour](https://reference.aspose.com/slides/java/com.aspose.slides/textshapetype/#ArchUpPour) értékre, hogy a teljes szövegkeretet felfelé ívben hajtsa:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape autoShape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

    ITextFrame textFrame = autoShape.getTextFrame();
    textFrame.setText("Aspose.Slides");
    textFrame.getTextFrameFormat().setTransform(TextShapeType.ArchUpPour);
} finally {
    presentation.dispose();
}
```

Az eredményül kapott szöveg:

![A WordArt átalakítás](transform_effect.png)

{{% alert color="info" title="Note" %}}
Az Aspose.Slides for Java előre definiált [transformation types](https://reference.aspose.com/slides/java/com.aspose.slides/textshapetype/) készletet biztosít.
{{% /alert %}}

### **3D hatások alkalmazása alakzatokra és szövegre**

3D hatásokat alkalmazhat egy alakzatra vagy annak szövegére. A lekanyarítások, extrúziók, világítási és kamera beállítások szabályozzák a végeredményt.

A következő példa a [ThreeDFormat](https://reference.aspose.com/slides/java/com.aspose.slides/threedformat/) használatával körkörös lekanyarításokat, narancssárga extrúziót és sötétvörös körvonalat ad a téglalaphoz. A lekanyarítás méretei, az extrúzió magassága, a körvonal szélessége és mélysége pontokban van megadva. Egy műanyag anyag, a Z tengely körül 40 fokkal forgatott kiegyensúlyozott megvilágítás és egy perspektív kamera határozza meg megjelenését:

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape autoShape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);
    autoShape.getTextFrame().setText("Aspose.Slides");

    autoShape.getThreeDFormat().getBevelBottom().setBevelType(BevelPresetType.Circle);
    autoShape.getThreeDFormat().getBevelBottom().setHeight(10.5);
    autoShape.getThreeDFormat().getBevelBottom().setWidth(10.5);

    autoShape.getThreeDFormat().getBevelTop().setBevelType(BevelPresetType.Circle);
    autoShape.getThreeDFormat().getBevelTop().setHeight(12.5);
    autoShape.getThreeDFormat().getBevelTop().setWidth(11);

    Color orange = new Color(255, 165, 0);
    autoShape.getThreeDFormat().getExtrusionColor().setColor(orange);
    autoShape.getThreeDFormat().setExtrusionHeight(6);

    Color darkRed = new Color(139, 0, 0);
    autoShape.getThreeDFormat().getContourColor().setColor(darkRed);
    autoShape.getThreeDFormat().setContourWidth(1.5);

    autoShape.getThreeDFormat().setDepth(3);

    autoShape.getThreeDFormat().setMaterial(MaterialPresetType.Plastic);

    autoShape.getThreeDFormat().getLightRig().setDirection(LightingDirection.Top);
    autoShape.getThreeDFormat().getLightRig().setLightType(LightRigPresetType.Balanced);
    autoShape.getThreeDFormat().getLightRig().setRotation(0, 0, 40);

    autoShape.getThreeDFormat().getCamera().setCameraType(CameraPresetType.PerspectiveContrastingRightFacing);
} finally {
    presentation.dispose();
}
```

Az eredményül kapott alakzat:

![Az alakzat 3D hatása](shape_3D_effect.png)

Ez a példa hasonló 3D formázást alkalmaz a szövegre a [TextFrameFormat.getThreeDFormat](https://reference.aspose.com/slides/java/com.aspose.slides/textframeformat/#getThreeDFormat--) segítségével. A kisebb lekanyarítások a betűk széleit formálják, míg az extrúzió és a világítás mélységet ad a szövegnek:

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape autoShape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);
    ITextFrame textFrame = autoShape.getTextFrame();
    textFrame.setText("Aspose.Slides");

    textFrame.getTextFrameFormat().getThreeDFormat().getBevelBottom().setBevelType(BevelPresetType.Circle);
    textFrame.getTextFrameFormat().getThreeDFormat().getBevelBottom().setHeight(3.5);
    textFrame.getTextFrameFormat().getThreeDFormat().getBevelBottom().setWidth(3.5);

    textFrame.getTextFrameFormat().getThreeDFormat().getBevelTop().setBevelType(BevelPresetType.Circle);
    textFrame.getTextFrameFormat().getThreeDFormat().getBevelTop().setHeight(4);
    textFrame.getTextFrameFormat().getThreeDFormat().getBevelTop().setWidth(4);

    Color orange = new Color(255, 165, 0);
    textFrame.getTextFrameFormat().getThreeDFormat().getExtrusionColor().setColor(orange);
    textFrame.getTextFrameFormat().getThreeDFormat().setExtrusionHeight(6);

    Color darkRed = new Color(139, 0, 0);
    textFrame.getTextFrameFormat().getThreeDFormat().getContourColor().setColor(darkRed);
    textFrame.getTextFrameFormat().getThreeDFormat().setContourWidth(1.5);

    textFrame.getTextFrameFormat().getThreeDFormat().setDepth(3);

    textFrame.getTextFrameFormat().getThreeDFormat().setMaterial(MaterialPresetType.Plastic);

    textFrame.getTextFrameFormat().getThreeDFormat().getLightRig().setDirection(LightingDirection.Top);
    textFrame.getTextFrameFormat().getThreeDFormat().getLightRig().setLightType(LightRigPresetType.Balanced);
    textFrame.getTextFrameFormat().getThreeDFormat().getLightRig().setRotation(0, 0, 40);

    textFrame.getTextFrameFormat().getThreeDFormat().getCamera().setCameraType(CameraPresetType.PerspectiveContrastingRightFacing);
} finally {
    presentation.dispose();
}
```

Az eredményül kapott szöveg:

![A szöveg 3D hatása](text_3D_effect.png)

{{% alert color="info" title="Note" %}}
A 3D hatások szövegre vagy azok alakzataira való alkalmazását – valamint ezen hatások közötti kölcsönhatást – specifikus szabályok irányítják. Vegyünk figyelembe egy jelenetet, amely mind a szöveget, mind a szöveget tartalmazó alakzatot magában foglalja. A 3D hatás tartalmazza az objektum 3D ábrázolását és azt a jelenetet, amelyben elhelyezkedik.

- Ha a jelenet mind az alakzatra, mind a szövegre be van állítva, az alakzat jelenete előnyben részesül, és a szöveg jelenete figyelmen kívül marad.
- Ha az alakzatnak nincs saját jelenete, de van 3D ábrázolása, a szöveg jelenete kerül felhasználásra.
- Ha az alakzatnak egyáltalán nincs 3D hatása, laposnak tekintik, és a 3D hatás csak a szövegre kerül alkalmazásra.

Ezek a viselkedések a [ThreeDFormat.getLightRig](https://reference.aspose.com/slides/java/com.aspose.slides/threedformat/#getLightRig--) és a [ThreeDFormat.getCamera](https://reference.aspose.com/slides/java/com.aspose.slides/threedformat/#getCamera--) metódusokra vonatkoznak.
{{% /alert %}}

A szöveg lapos és olvasható tartásához a forma 3D formázásának megőrzése közben, tekintse meg a [Keep Text Flat on a 3D Shape](/slides/hu/java/3d-presentation/) oldalt a két beállítás összehasonlításáért és egy teljes Java példáért.

## **GYIK**

**Alkalmazhatok WordArt hatásokat különböző betűtípusokkal vagy írásrendszerekkel (pl. arab, kínai)?**

Igen, az Aspose.Slides for Java támogatja a Unicode‑t, és működik minden főbb betűtípussal és írásrendszerrel. A WordArt hatások, például az árnyék, a kitöltés és a körvonal, nyelvtől függetlenül alkalmazhatók, bár a betűtípusok elérhetősége és a megjelenítés a rendszerszintű betűtípusoktól függhet.

**Alkalmazhatok WordArt hatásokat a dia mester elemeire?**

Igen, WordArt hatásokat alkalmazhat a mesterdiákon lévő alakzatokra, beleértve a címhelyőrzőket, lábléceket vagy a háttérszöveget. A mesterelrendezésen végzett módosítások minden kapcsolódó diára érvényesek lesznek.

**A WordArt hatások befolyásolják a prezentáció fájlméretét?**

Igen, de csak kismértékben. Az árnyékok, a ragyogás és a színátmenetes kitöltésekhez hasonló WordArt hatások némi plusz formázási metaadatot adnak hozzá, ami enyhén növelheti a fájlméretet, de a különbség általában elhanyagolható.

**Előnézhetem a WordArt hatások eredményét a prezentáció mentése nélkül?**

Igen, a WordArt‑ot tartalmazó diák képekké (pl. PNG, JPEG) renderelhetők a [ISlide.getImage](https://reference.aspose.com/slides/java/com.aspose.slides/islide/#getImage--) metódus segítségével, vagy az egyes alakzatok a [IShape.getImage](https://reference.aspose.com/slides/java/com.aspose.slides/ishape/#getImage--) metódussal renderelhetők. Ez lehetővé teszi az eredmény előnézetének megtekintését memóriában vagy képernyőn, mielőtt elmentenék vagy exportálnák a teljes prezentációt.