---
title: Alakzat-hatások alkalmazása prezentációkban Androidon
linktitle: Alakzat hatás
type: docs
weight: 30
url: /hu/androidjava/shape-effect/
keywords:
- alakzat hatás
- árnyék hatás
- visszaverődés hatás
- ragyogás hatás
- lágy szélek hatás
- hatásformátum
- PowerPoint
- prezentáció
- Android
- Java
- Aspose.Slides
description: "Alakítsa át PPT és PPTX fájljait fejlett alakzat-hatásokkal az Aspose.Slides for Android via Java használatával—hozzon létre lenyűgöző, professzionális diákat másodpercek alatt."
---
## **Bevezetés**

Miközben a PowerPoint hatásait arra lehet használni, hogy egy alakzat kiemelkedjen, különböznek a [kitöltésektől](/slides/hu/androidjava/shape-formatting/#gradient-fill) vagy kontúroktól. A PowerPoint hatásaival hiteles visszaverődéseket hozhatunk létre egy alakzaton, kiterjeszthetjük az alakzat ragyogását stb.

![Alakzat hatás](shape-effect.png)

A PowerPoint hat hatást biztosít, amelyeket alakzatokra lehet alkalmazni. Egy vagy több hatást is alkalmazhat egy alakzatra.

Néhány hatáskombináció jobban néz ki, mint mások. Emiatt a PowerPoint a **Preset** menüpont alatt kínál beállításokat. Az Preset lehetőségek két vagy több hatás kombinációi, amelyekről ismert, hogy jól mutatnak. Így egy előre beállítást kiválasztva nem kell időt vesztegetni a különböző hatások tesztelésével vagy kombinálásával, hogy jó kombinációt találjon.

Az Aspose.Slides a [EffectFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/) osztály alatt biztosít tulajdonságokat és metódusokat, amelyek lehetővé teszik, hogy ugyanazokat a hatásokat alkalmazza a PowerPoint prezentációk alakzataira.

## **Árnyék hatás alkalmazása**

Az Aspose.Slides for Android via Java külső és belső árnyékokat támogat alakzatokhoz. Testreszabhatja a színüket, irányukat, távolságukat és elmosódási sugárukat, hogy illeszkedjenek a prezentációja designjához.

### **Külső árnyék alkalmazása**

Használjon külső árnyékot, hogy egy kártya vagy panel kiemelkedjen a diátér háttérrel szemben. Az árnyék túlnyúlik az alakzat szélén, ami az érzetet kelti, mintha az alakzat a dia fölött lenne. Állítsa be a színét, irányát, távolságát és az elmosódási sugárát, hogy megfeleljen a sablon megvilágításának és stílusának.

Ez a Java kód bemutatja, hogyan lehet alkalmazni a [külső árnyék hatást](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getOuterShadowEffect--) egy téglalapra:

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableOuterShadowEffect();
    shape.getEffectFormat().getOuterShadowEffect().getShadowColor().setColor(Color.rgb(169, 169, 169));
    shape.getEffectFormat().getOuterShadowEffect().setDistance(10);
    shape.getEffectFormat().getOuterShadowEffect().setDirection(45);

    presentation.save("shadow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![Árnyék hatás](shadow_effect.png)

#### **Az árnyék irányának szabályozása alakzat forgatásakor**

Alapértelmezés szerint a külső árnyék az alakzattal együtt forog. Ahhoz, hogy különböző forgatásokkal rendelkező alakzatok ugyanabból az irányból legyenek megvilágítva, hívja meg a [setRotateShadowWithShape](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioutershadow/#setRotateShadowWithShape-boolean-) metódust `false` értékkel, és használja a [setDirection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioutershadow/#setDirection-float-) metódust, hogy árnyékaik ugyanazt az irányt kapják.

A példa két kék nyilat hoz létre, szürke árnyékokkal, amelyek 42 ponttal jobbra vannak eltolva (0°). Ezután duplikálja a diát, és mindkét nyilat 90°-kal óramutató járásával megegyező irányban forgatja.

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide before = presentation.getSlides().get_Item(0);

    IAutoShape left = before.getShapes().addAutoShape(ShapeType.RightArrow, 55, 130, 110, 60);
    left.getFillFormat().setFillType(FillType.Solid);
    left.getFillFormat().getSolidFillColor().setColor(Color.rgb(70, 130, 180));
    left.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    left.getEffectFormat().enableOuterShadowEffect();
    IOuterShadow shadow = left.getEffectFormat().getOuterShadowEffect();
    shadow.getShadowColor().setColor(Color.rgb(128, 128, 128));
    shadow.setDirection(0);
    shadow.setDistance(42);
    shadow.setBlurRadius(0);
    shadow.setRotateShadowWithShape(true);

    IShape right = before.getShapes().addClone(left);
    right.setX(395);
    right.getEffectFormat().getOuterShadowEffect().setRotateShadowWithShape(false);

    ISlide after = presentation.getSlides().addClone(before);
    for (IShape arrow : after.getShapes()) {
        arrow.setRotation(90);
    }

    presentation.save("arrow_shadows.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

A második dián a bal nyíl árnyéka lefelé vetül, míg a jobb nyíl árnyéka továbbra is jobbra mutat. A beállított irány 0° maradt mindkét árnyéknál.

![PowerPoint megjelenítés 90° forgatás előtt és után. Mindkét árnyék jobbra kezdett. Forgatás után az árnyék a bal nyíl alá kerül, a jobb nyíl mellett marad.](arrow-shadow-rotation.png)

### **Belső árnyék alkalmazása**

Egy sablon vizuális stílusának reprodukálásakor használjon belső árnyékot, hogy egy kártya vagy panel mélyedett megjelenést kapjon. A külső árnyék kívülre nyúlik, és azt a benyomást kelt, hogy az alakzat kiemelkedik, míg a belső árnyék az élén belül árnyékolja.

Hívja meg a [enableInnerShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#enableInnerShadowEffect--) metódust, majd konfigurálja a [getInnerShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getInnerShadowEffect--) által visszaadott árnyékot. A nagyobb elmosódási sugár értékek lágyabb szegélyeket eredményeznek.

Ez a Java példa egy világoskék kártyát hoz létre sötétszürke belső árnyékkal, és PPTX fájlként menti. Az árnyék iránya 225 fok, távolsága 7 pont, elmosódási sugara 6 pont:

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 200, 100);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(Color.rgb(173, 216, 230));
    shape.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    shape.getEffectFormat().enableInnerShadowEffect();
    IInnerShadow shadow = shape.getEffectFormat().getInnerShadowEffect();
    shadow.getShadowColor().setColor(Color.rgb(105, 105, 105));
    shadow.setDirection(225);
    shadow.setDistance(7);
    shadow.setBlurRadius(6);

    presentation.save("inner_shadow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![Világoskék téglalap belső árnyékkal](inner_shadow_effect.png)

A belső árnyék eltávolításához hívja meg a [disableInnerShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#disableInnerShadowEffect--) metódust az alakzat effektusformátumán.

### **Előre beállított árnyék alkalmazása, módosítása és eltávolítása**

Hívja meg a [enablePresetShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#enablePresetShadowEffect--) metódust, és használja a [setPreset](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ipresetshadow/#setPreset-int-) metódust egy [PresetShadowType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/presetshadowtype/) kiválasztásához. A stílusok váltásához változtassa meg a presetet ugyanazon alakzaton. Hívja meg a [disablePresetShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#disablePresetShadowEffect--) metódust az árnyék eltávolításához, miközben megőrződik a kitöltés és a körvonal.

Ez a példa négy szakaszt mutat egymás mellett egy dián. Mindkét árnyék 10 ponttal van eltolva. 225° irány az első árnyékot a téglalap bal felső részébe helyezi, 45° pedig a másodikat a jobb alsó részbe.

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    presentation.getSlideSize().setSize(800, 120, SlideSizeScaleType.DoNotScale);
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    IAutoShape shape = shapes.addAutoShape(ShapeType.Rectangle, 15, 30, 170, 60);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(Color.rgb(70, 130, 180));
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid);
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(Color.rgb(0, 0, 139));
    shape.getTextFrame().setText("No shadow");
    shape.getTextFrame().getParagraphs().get_Item(0).getParagraphFormat().getDefaultPortionFormat().setFontHeight(14);
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shape.getEffectFormat().enablePresetShadowEffect();
    IPresetShadow shadow = shape.getEffectFormat().getPresetShadowEffect();
    shadow.setPreset(PresetShadowType.TopLeftDropShadow);
    shadow.setDistance(10);
    shadow.setDirection(225);
    shape.getTextFrame().setText("TopLeftDropShadow");
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shadow.setPreset(PresetShadowType.BottomRightDropShadow);
    shadow.setDirection(45);
    shape.getTextFrame().setText("BottomRightDropShadow");
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shape.getEffectFormat().disablePresetShadowEffect();
    shape.getTextFrame().setText("No shadow");

    presentation.save("preset_shadows.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

| Eredeti | Első előre beállított | Második előre beállított | Eltávolítás után |
| :---: | :---: | :---: | :---: |
| ![Nincs árnyék](preset_shadow_original.png) | ![Bal felső árnyék](preset_shadow_top_left.png) | ![Jobb alsó árnyék](preset_shadow_bottom_right.png) | ![Nincs árnyék eltávolítás után](preset_shadow_removed.png) |

## **Visszaverődés hatás alkalmazása**

Aspose.Slides for Android via Java segítségével a visszaverődés hatást úgy alkalmazhatja, hogy tükrözött visszaverődést ad az alakzatokhoz, beállítva a távolságot, átlátszóságot és méretet. Ez a hatás javítja a prezentációk esztétikáját azáltal, hogy az alakzatok kifinomultabb megjelenést kapnak. Egyszerű kóddal könnyen megvalósítható, lehetővé téve a gyors alkalmazást több elemre a konzisztens dizájn érdekében.

Ez a Java kód bemutatja, hogyan lehet alkalmazni a [visszaverődés hatást](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getReflectionEffect--) egy alakzatra:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableReflectionEffect();
    shape.getEffectFormat().getReflectionEffect().setRectangleAlign(RectangleAlignment.Bottom);
    shape.getEffectFormat().getReflectionEffect().setDirection(90);
    shape.getEffectFormat().getReflectionEffect().setDistance(40);
    shape.getEffectFormat().getReflectionEffect().setBlurRadius(2);

    presentation.save("reflection_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![Visszaverődés hatás](reflection_effect.png)

### **A visszaverődés elhalványodásának vezérlése**

A [setStartPosAlpha](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ireflection/#setStartPosAlpha-float-) és a [setEndPosAlpha](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ireflection/#setEndPosAlpha-float-) határozza meg, **hol** kezdődik és végződik az elhalványodás, a gradiens mentén a távolság százalékában. A [setStartReflectionOpacity](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ireflection/#setStartReflectionOpacity-float-) és a [setEndReflectionOpacity](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ireflection/#setEndReflectionOpacity-float-) határozza meg, **milyen átlátszatlan** a visszaverődés ezeknél a pozícióknál. Például, ha a pozíciók 0% és 50%, az átlátszatlanság 80% és 0%, a visszaverődés 80% átlátszatlansággal kezdődik, és a gradiens közepén teljesen átlátszó lesz.

A [setDirection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ireflection/#setDirection-float-) állítja be a szöget, amelynél a visszaverődés el van tolva az alakzattól. A [setFadeDirection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ireflection/#setFadeDirection-float-) a szöget állítja be, amely mentén az átlátszatlanság változik. A példa az összes öt visszaverődést a téglalapok alá helyezi, és méretét, távolságát és elmosódását azonosnak tartja.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    presentation.getSlideSize().setSize(720, 200, SlideSizeScaleType.DoNotScale);
    ISlide slide = presentation.getSlides().get_Item(0);

    // Kezdő pozíció (%), vég pozíció (%), kezdő átlátszatlanság (%), vég átlátszatlanság (%), elhalványodás szöge (fok).
    int[][] settings = {
        {0, 100, 80, 0, 90},
        {50, 100, 80, 0, 90},
        {0, 50, 80, 0, 90},
        {0, 100, 50, 25, 90},
        {0, 100, 80, 0, 0}
    };

    for (int i = 0; i < settings.length; i++) {
        int[] fade = settings[i];
        int x = 16 + 144 * i;

        IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, x, 48, 112, 62);
        shape.getEffectFormat().enableReflectionEffect();
        IReflection reflection = shape.getEffectFormat().getReflectionEffect();
        reflection.setRectangleAlign(RectangleAlignment.Bottom);
        reflection.setDirection(90);
        reflection.setDistance(6);
        reflection.setScaleHorizontal(100);
        reflection.setScaleVertical(-100);
        reflection.setBlurRadius(0);
        reflection.setStartPosAlpha(fade[0]);
        reflection.setEndPosAlpha(fade[1]);
        reflection.setStartReflectionOpacity(fade[2]);
        reflection.setEndReflectionOpacity(fade[3]);
        reflection.setFadeDirection(fade[4]);
    }

    presentation.save("reflection_fade.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![Öt felcímkézett téglalap egy sorban. Az első négy visszaverődés lefelé halványul, az utolsó jobbra.](reflection_fade.png)

- **Kiindulási alap.** Az átlátszatlanság 80%-ról 0%-ra csökken a visszaverődés teljes magasságában.
- **Későbbi kezdés.** A felső felét 80% átlátszatlanságban tartja. Az elhalványodás a középpontban kezdődik.
- **Korábbi befejezés.** A visszaverődés a középpontban éri el a 0% átlátszatlanságot, a alsó felét átlátszóvá téve.
- **Különböző átlátszatlanságok.** Az elhalványodás a teljes magasságot lefedi, 50% átlátszatlanságtól 25%-ig, így az alsó él látható marad.
- **Vízszintes elhalványodás.** Hasonlítsa össze az utolsó téglalapot a bal szélső kiindulási alappal. Mindkét visszaverődés 90°-ra lefelé van eltolva. A fade szög 90°-ról 0°-ra való változtatás a gradiens jobbra fordítja.

## **Ragyogás hatás alkalmazása**

Aspose.Slides for Android via Java segítségével a ragyogás hatást úgy alkalmazhatja, hogy lágy, fénylő aurát ad az alakzatok köré, beállítva például a színt és a méretet. Ez a hatás segít kiemelni az alakzatokat és vonzó, szemre valók vizuális elemeket ad a prezentációhoz. Könnyen megvalósítható minimális kóddal, javítja a diák általános megjelenését.

Ez a Java kód bemutatja, hogyan lehet alkalmazni a [ragyogás hatást](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getGlowEffect--) egy alakzatra:

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableGlowEffect();
    shape.getEffectFormat().getGlowEffect().getColor().setColor(Color.MAGENTA);
    shape.getEffectFormat().getGlowEffect().setRadius(15);

    presentation.save("glow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![Ragyogás hatás](glow_effect.png)

## **Lágy szélek hatás alkalmazása**

Aspose.Slides for Android via Java segítségével a lágy szélek hatást úgy alkalmazhatja, hogy egy sima, elmosódott átmenetet hoz létre az alakzat szélén. Ez a hatás finomabb és kifinomultabb megjelenést ad, tökéletes dizájnokhoz, amelyeknek enyhe, lágyabb megjelenésre van szükségük. A paraméterek, például a sugár könnyen módosíthatók, hogy a kívánt hatást elérje a prezentáció különböző alakzatai között.

Ez a Java kód bemutatja, hogyan lehet alkalmazni a [lágy szélek hatást](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getSoftEdgeEffect--) egy alakzatra:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 150);
    shape.getEffectFormat().enableSoftEdgeEffect();
    shape.getEffectFormat().getSoftEdgeEffect().setRadius(8);

    presentation.save("soft_edges_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![Lágy szélek hatás](soft_edges_effect.png)

## **Elmosódás hatás alkalmazása**

Használja az alakzat elmosódást, hogy lágyabbá tegye az alakzat kitöltését és körvonalát, miközben az alakzat szerkeszthető marad. Hívja meg a [setBlurEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#setBlurEffect-double-boolean-) metódust az alakzat effektusformátumán. A sugár pontban (1/72 hüvelyk) mérve: használjon nem negatív értéket, a nagyobb értékek erősebb elmosódást eredményeznek. A nulla sugár változatlan megjelenést hagy.

A [getGrow](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iblur/#getGrow--) beállítás szabályozza a hatás látható határait. `false` esetén az elmosódás az eredeti festett határokra, beleértve a körvonalat, van vágva. `true` esetén az elmosódás meghaladhatja ezeket a határokat. Egyik beállítás sem változtatja az alakzat pozícióját vagy méretét.

Az alábbi összehasonlítás ugyanazt a kitöltést, körvonalat és alakzati méreteket használja. A felső sor `grow = false`; az alsó sor `grow = true`.

![Eredeti téglalap elmosódási sugárokkal 5 és 15 pont, a grow ki- és bekapcsolva](shape_blur_comparison.png)

Ez a Java példa egy narancssárga téglalapot hoz létre sötétkék körvonaljal, 5 pontos elmosódást alkalmaz, majd egy 15 pontos elmosódásra frissíti a [setBlurEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#setBlurEffect-double-boolean-) metódus újrafelhívásával. Mindkét elmosódott állapotot menti, majd meghívja a [disableBlurEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#disableBlurEffect--) metódust, és menti az alakzatot elmosódás nélkül.

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 80, 160, 100);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(Color.rgb(255, 165, 0));
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid);
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(Color.rgb(0, 0, 139));
    shape.getLineFormat().setWidth(8);

    shape.getEffectFormat().setBlurEffect(5, false);
    presentation.save("shape_blur_5.pptx", SaveFormat.Pptx);

    shape.getEffectFormat().setBlurEffect(15, true);
    presentation.save("shape_blur_15.pptx", SaveFormat.Pptx);

    shape.getEffectFormat().disableBlurEffect();
    presentation.save("shape_blur_removed.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Az alakzat elmosódás a kitöltést és a körvonalat együtt érinti. A lágy szélek hatás a forma élét halványítja, míg az árnyék elmosódás csak az árnyékot lágyítja. A képet átalakító hatások a kép tartalmára hatnak; ez a példa közvetlenül az alakzat effektusformátumára alkalmaz elmosódást anélkül, hogy az alakzatot képpé konvertálná.

## **Kitöltés átfedés alkalmazása**

Egy alakzat [getFillFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishape/#getFillFormat--) metódusa visszaadja az alap kitöltés beállításait. Hívja meg a [enableFillOverlayEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#enableFillOverlayEffect--) metódust, hogy második kitöltést adjon hozzá. A [getFillOverlayEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#getFillOverlayEffect--) által visszaadott átfedésen a [getFillFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifilloverlay/#getFillFormat--) metódust használva állítsa be az átfedés színét. Az [setBlend](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifilloverlay/#setBlend-int-) metódus egy [FillBlendMode](https://reference.aspose.com/slides/androidjava/com.aspose.slides/fillblendmode/) értéket vesz, amely szabályozza, hogyan kombinálódik a két kitöltés.

A példa az eredeti kék téglalapot megtartja összehasonlításként. Egy másolatra szilárd korall átfedést alkalmaz, a következő másolaton csak a keverési módot változtatja. Az utolsó másolaton a [disableFillOverlayEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#disableFillOverlayEffect--) eltávolítja az átfedést, hogy látható legyen az alap kitöltés.

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    IAutoShape original = shapes.addAutoShape(ShapeType.Rectangle, 10, 15, 140, 90);
    original.getFillFormat().setFillType(FillType.Solid);
    original.getFillFormat().getSolidFillColor().setColor(Color.rgb(80, 140, 200));
    original.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    IShape multiply = shapes.addClone(original);
    multiply.setX(170);
    multiply.getEffectFormat().enableFillOverlayEffect();
    IFillOverlay overlay = multiply.getEffectFormat().getFillOverlayEffect();
    overlay.getFillFormat().setFillType(FillType.Solid);
    overlay.getFillFormat().getSolidFillColor().setColor(Color.rgb(200, 100, 80));
    overlay.setBlend(FillBlendMode.Multiply);

    IShape screen = shapes.addClone(multiply);
    screen.setX(330);
    screen.getEffectFormat().getFillOverlayEffect().setBlend(FillBlendMode.Screen);

    IShape removed = shapes.addClone(multiply);
    removed.setX(490);
    removed.getEffectFormat().disableFillOverlayEffect();

    presentation.save("fill_overlay.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

PowerPointban a `Multiply` elmosó mód sötétíti a kék téglalapot, a `Screen` világosítja. Az átfedés eltávolítása után az utolsó téglalap megegyezik az eredetivel.

![Négy téglalap PowerPointban, balról jobbra: eredeti kék, sötétített Multiply használatával, világosított Screen használatával, és újra kék az átfedés eltávolítása után](fill_overlay_comparison.png)

## **FAQ**

**Alkalmazhatok több hatást ugyanarra az alakzatra?**

Igen, különböző hatásokat, például árnyékot, visszaverődést és ragyogást kombinálhat egyetlen alakzatra, hogy dinamikusabb megjelenést érjen el.

**Milyen alakzatokra alkalmazhatok hatásokat?**

Különféle alakzatokra alkalmazhat hatásokat, többek között automatikus alakzatokra, diagramokra, táblázatokra, képekre, SmartArt objektumokra, OLE objektumokra és egyebekre.

**Alkalmazhatok hatásokat csoportos alakzatokra?**

Igen, hatásokat lehet alkalmazni csoportos alakzatokra. A hatás az egész csoportra lesz alkalmazva.