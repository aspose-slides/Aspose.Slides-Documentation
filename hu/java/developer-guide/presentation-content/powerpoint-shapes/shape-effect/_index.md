---
title: Alakzat hatások alkalmazása prezentációkban Java segítségével
linktitle: Alakzat hatás
type: docs
weight: 30
url: /hu/java/shape-effect/
keywords:
- alakzat hatás
- árnyékhatás
- tükrözés hatás
- ragyogás hatás
- lágy szélek hatás
- hatás formátum
- PowerPoint
- prezentáció
- Java
- Aspose.Slides
description: "Alakítsa át PPT és PPTX fájljait fejlett alakzat hatásokkal az Aspose.Slides for Java segítségével – hozzon létre lenyűgöző, professzionális diákot pillanatok alatt."
---
## **Bevezetés**

Miközben a PowerPoint hatásai egy alakzat kiemelésére használhatók, különböznek a [kitöltésektől](/slides/hu/java/shape-formatting/#gradient-fill) vagy a körvonalaktól. PowerPoint hatásokat használva meggyőző tükröződéseket hozhat létre egy alakzaton, elterjesztheti az alakzat ragyogását stb.

![Alakzat hatás](shape-effect.png)

A PowerPoint hat hat effektust biztosít, amelyeket alakzatokra lehet alkalmazni. Alkalmazhat egy vagy több effektust egy alakzatra.

Néhány hatáskombináció jobb hatást eredményez, mint mások. Emiatt a PowerPoint **Preset** (Előre beállított) opciókat kínál. Az előre beállított opciók két vagy több hatás kombinációi, amelyekről ismert, hogy jól néznek ki. Így egy előre beállítást kiválasztva nem kell időt vesztegetnie a különböző hatások tesztelésével vagy kombinálásával egy szép kombináció megtalálásához.

Az Aspose.Slides a [EffectFormat](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/) osztály alatt biztosít tulajdonságokat és metódusokat, amelyek lehetővé teszik ugyanazon hatások alkalmazását a PowerPoint‑prezentációk alakzataira.

## **Árnyékhatás alkalmazása**

Az Aspose.Slides for Java támogatja a külső és belső árnyékokat az alakzatoknál. Testreszabhatja a színüket, irányukat, távolságukat és elmosódási sugárukat, hogy illeszkedjenek a prezentáció tervezéséhez.

### **Külső árnyék alkalmazása**

Használjon külső árnyékot, hogy egy kártya vagy panel kiemelkedjen a dia hátteréből. Az árnyék túlnyúlik az alakzat szélén, így úgy tűnik, mintha az alakzat a dia fölé lenne emelve. Állítsa be a színét, irányát, távolságát és elmosódási sugárát, hogy megfeleljen a sablon megvilágításának és stílusának.

Ez a Java‑kód bemutatja, hogyan alkalmazzon [külső árnyékhatást](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getOuterShadowEffect--) egy téglalapra:

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableOuterShadowEffect();
    shape.getEffectFormat().getOuterShadowEffect().getShadowColor().setColor(new Color(169, 169, 169));
    shape.getEffectFormat().getOuterShadowEffect().setDistance(10);
    shape.getEffectFormat().getOuterShadowEffect().setDirection(45);

    presentation.save("shadow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![Árnyékhatás](shadow_effect.png)

#### **Az árnyék irányának vezérlése, amikor egy alakzat elforog**

Alapértelmezés szerint a külső árnyék együtt forog az alakzattal. Ahhoz, hogy különböző forgatásokkal rendelkező alakzatok ugyanabból az irányból legyenek megvilágítva, hívja meg a [setRotateShadowWithShape](https://reference.aspose.com/slides/java/com.aspose.slides/ioutershadow/#setRotateShadowWithShape-boolean-) metódust `false` értékkel, és használja a [setDirection](https://reference.aspose.com/slides/java/com.aspose.slides/ioutershadow/#setDirection-float-) metódust, hogy az árnyékoknak ugyanazt az irányt adja.

A példa két kék nyilat hoz létre szürke árnyékokkal, amelyek 42 ponttal jobbra vannak eltolva (0°). Ezután megkettőzi a diát, és mindkét nyilat 90°‑kal óramutató járásával megegyező irányba forgatja.

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide before = presentation.getSlides().get_Item(0);

    IAutoShape left = before.getShapes().addAutoShape(ShapeType.RightArrow, 55, 130, 110, 60);
    left.getFillFormat().setFillType(FillType.Solid);
    left.getFillFormat().getSolidFillColor().setColor(new Color(70, 130, 180));
    left.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    left.getEffectFormat().enableOuterShadowEffect();
    IOuterShadow shadow = left.getEffectFormat().getOuterShadowEffect();
    shadow.getShadowColor().setColor(Color.GRAY);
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

A második dián a bal nyíl árnyéka lefelé vetül, míg a jobb nyíl árnyéka továbbra is jobbra mutat. A beállított irány mindkét árnyéknál 0° marad.

![PowerPoint ábrázolás 90° forgatás előtt és után. Mindkét árnyék a jobb oldalon kezdődik. Forgatás után az árnyék a bal nyíl alatt helyezkedik el, míg a jobb nyíl árnyéka továbbra is a jobb oldalon marad.](arrow-shadow-rotation.png)

### **Belső árnyék alkalmazása**

Egy sablon vizuális stílusának újrateremtésekor használjon belső árnyékot, hogy a kártya vagy panel recesszív megjelenést kapjon. A külső árnyék kívülre nyúlik és emelt hatást kelt, míg a belső árnyék az élén belül árnyékol.

Hívja meg a [enableInnerShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#enableInnerShadowEffect--) metódust, majd konfigurálja a [getInnerShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getInnerShadowEffect--) által visszaadott árnyékot. A nagyobb elmosódási sugár értékek lágyabb széleket eredményeznek.

Ez a Java‑példa egy világoskék kártyát hoz létre sötét szürke belső árnyékkal, és PPTX‑fájlba menti. Az árnyék iránya 225°, távolsága 7 pont, elmosódási sugara 6 pont:

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 200, 100);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(new Color(173, 216, 230));
    shape.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    shape.getEffectFormat().enableInnerShadowEffect();
    IInnerShadow shadow = shape.getEffectFormat().getInnerShadowEffect();
    shadow.getShadowColor().setColor(new Color(105, 105, 105));
    shadow.setDirection(225);
    shadow.setDistance(7);
    shadow.setBlurRadius(6);

    presentation.save("inner_shadow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![Világoskék téglalap belső árnyékkal](inner_shadow_effect.png)

A belső árnyék eltávolításához hívja meg a [disableInnerShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#disableInnerShadowEffect--) metódust az alakzat effektusformátumán.

### **Előre beállított árnyék alkalmazása, módosítása és eltávolítása**

Hívja meg a [enablePresetShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#enablePresetShadowEffect--) metódust, és használja a [setPreset](https://reference.aspose.com/slides/java/com.aspose.slides/ipresetshadow/#setPreset-int-) metódust egy [PresetShadowType](https://reference.aspose.com/slides/java/com.aspose.slides/presetshadowtype/) kiválasztásához. Stílus váltásához változtassa meg a presetet ugyanazon az alakzaton. A [disablePresetShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#disablePresetShadowEffect--) metódussal eltávolíthatja az árnyékot, miközben megőrzi a kitöltést és a körvonalat.

Ez a példa négy szakaszt mutat egymás mellett egy dián. Mindkét árnyék 10 ponttal van eltolva. A 225°‑os irány az első árnyékot a téglalap bal felső részére helyezi, a 45°‑os irány a másodikat jobb alsó részre.

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    presentation.getSlideSize().setSize(800, 120, SlideSizeScaleType.DoNotScale);
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    IAutoShape shape = shapes.addAutoShape(ShapeType.Rectangle, 15, 30, 170, 60);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(new Color(70, 130, 180));
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid);
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(new Color(0, 0, 139));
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

| Eredeti | Első előbeállítás | Második előbeállítás | Eltávolítás után |
| :---: | :---: | :---: | :---: |
| ![Nincs árnyék](preset_shadow_original.png) | ![Bal felső árnyék](preset_shadow_top_left.png) | ![Jobb alsó árnyék](preset_shadow_bottom_right.png) | ![Árnyék eltávolítása után](preset_shadow_removed.png) |

## **Tükrözés hatás alkalmazása**

A tükrözés hatás alkalmazásához az Aspose.Slides for Java‑ban hozzáadhat tükörszerű reflexiót az alakzatokhoz, beállítva olyan paramétereket, mint a távolság, átlátszatlanság és méret. Ez a hatás fokozza a prezentációk esztétikáját, professzionálisabbá téve az alakzatokat. Egyszerű kóddal könnyen megvalósítható, így gyorsan alkalmazható több elemre a konzisztens megjelenés érdekében.

Ez a Java‑kód bemutatja, hogyan alkalmazzon [tükrözés‑hatást](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getReflectionEffect--) egy alakzatra:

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

![Tükrözés hatás](reflection_effect.png)

#### **A tükrözés halványodásának vezérlése**

A [setStartPosAlpha](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setStartPosAlpha-float-) és a [setEndPosAlpha](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setEndPosAlpha-float-) határozza meg, **hol** kezdődik és végződik a halványodás, a távolság százalékában megadva. A [setStartReflectionOpacity](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setStartReflectionOpacity-float-) és a [setEndReflectionOpacity](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setEndReflectionOpacity-float-) határozza meg, **mennyire átlátszó** a reflexió az adott pozíciókban. Például, ha a pozíciók 0 % és 50 %, az átlátszatlanságok 80 % és 0 %, a reflexió 80 % átlátszósággal indul, és a gradient felénél teljesen átlátszóvá válik.

A [setDirection](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setDirection-float-) állítja be azt a szöget, amelyben a reflexió eltolódik az alakzattól. A [setFadeDirection](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setFadeDirection-float-) határozza meg azt a szöget, amely mentén az átlátszatlanság változik. A példa öt reflexiót helyez le a téglalapok alá, és azonos méretet, távolságot és elmosódást használ.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    presentation.getSlideSize().setSize(720, 200, SlideSizeScaleType.DoNotScale);
    ISlide slide = presentation.getSlides().get_Item(0);

    // Kezdőpozíció (%), végpozíció (%), kezdő átlátszatlanság (%), vég átlátszatlanság (%), halványulási szög (fok).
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

![Öt feliratott téglalap egy sorban. Az első négy tükrözés lefelé halványul, az utolsó jobbra halványul.](reflection_fade.png)

A szemléltetés öt beállítást mutat balról jobbra.

- **Alapvonal.** Az átlátszatlanság 80 %-ról 0 %-ra csökken a reflexió teljes magasságában.
- **Későbbi kezdés.** A felső felét 80 % átlátszatlanság jellemzi. A halványodás a középső pontban kezdődik.
- **Korábbi befejezés.** A reflexió a középső pontban ér el 0 % átlátszatlanságot, az alsó felét átlátszóvá téve.
- **Különböző átlátszatlanságok.** A halványodás a teljes magasságot lefedi, 50 % átlátszatlansággal kezdve és 25 %-nál ér véget, így az alsó él látható marad.
- **Vízszintes halványodás.** Hasonlítsa össze az utolsó téglalapot a bal szélső alapvonalas reflexióval. Mindkét reflexió 90 °‑os szögben lefelé van eltolva. A halványodási szög 90 °‑ról 0°‑ra változtatása a gradientet jobbra fordítja.

## **Ragyogás hatás alkalmazása**

A ragyogás hatás alkalmazásához egy alakzatra az Aspose.Slides for Java‑ban lágy, fényes aurát adhat az alakzatok köré, szín- és méretbeállításokkal. Ez a hatás segít kiemelni az alakzatokat, és vonzó, szemkáprázó vizuális elemet ad a prezentációnak. Könnyen megvalósítható minimális kóddal, javítva a diák általános megjelenését.

Ez a Java‑kód bemutatja, hogyan alkalmazzon [ragyogás‑hatást](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getGlowEffect--) egy alakzatra:

```java
import com.aspose.slides.*;
import java.awt.Color;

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

A lágy szélek hatás alkalmazásához az Aspose.Slides for Java‑ban sima, elmosódott átmenetet hozhat létre az alakzat szélein. Ez a hatás finomabb, kifinomultabb megjelenést ad, amely ideális olyan tervezésekhez, amelyeknek enyhébb, lágyabb megjelenésre van szükségük. Különböző alakzatok esetén a kívánt hatás eléréséhez egyszerűen állíthatja a radius értékét.

Ez a Java‑kód bemutatja, hogyan alkalmazzon [lágy szélek‑hatást](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getSoftEdgeEffect--) egy alakzatra:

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

## **Elmosás hatás alkalmazása**

Használja az alakzat elmosását, hogy lágyítsa a kitöltést és a körvonalat, miközben az alakzat továbbra is szerkeszthető. Hívja meg a [setBlurEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#setBlurEffect-double-boolean-) metódust az alakzat effektusformátumán. A sugár pontban (1/72 hüvelyk) van megadva: használjon nem negatív értéket, a nagyobb értékek erősebb elmosódást eredményeznek. A nulla sugár változatlan megjelenést hagy.

A [getGrow](https://reference.aspose.com/slides/java/com.aspose.slides/iblur/#getGrow--) beállítás szabályozza a hatás látható határait. `false` értékkel az elmosódás az eredeti festett határokra (beleértve a körvonalat) lesz vágva. `true` értékkel az elmosódás túlnyúlhat ezen határokon. egyik beállítás sem változtatja meg az alakzat helyzetét vagy méreteit.

Az alábbi összehasonlítás ugyanazt a kitöltést, körvonalat és alakzateméretet használja. A felső sor `grow = false`; az alsó sor `grow = true`.

![Eredeti téglalap összehasonlítva 5 és 15 pont elmosódási sugárral, a növekedés letiltott és engedélyezett állapottal](shape_blur_comparison.png)

Ez a Java‑példa egy narancssárga téglalapot hoz létre sötétkék körvonallal, 5 pontos elmosódást alkalmaz, majd a [setBlurEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#setBlurEffect-double-boolean-) újbóli meghívásával 15‑pontos elmosódásra frissíti. Mindkét elmosódott állapotot elmenti, majd a [disableBlurEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#disableBlurEffect--) meghívásával elmenti az alakzatot elmosódás nélkül.

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 80, 160, 100);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(new Color(255, 165, 0));
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid);
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(new Color(0, 0, 139));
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

Az alakzatelmosás egyszerre érinti a kitöltést és a körvonalat. A lágy szélek hatás a forma széleit halványítja, míg az árnyék elmosódása csak az árnyékot lágyítja. A képtranszformációs hatások a kép tartalmára hatnak; ebben a példában a elmosódás közvetlenül az alakzat effektusformátumára kerül, átalakítás nélkül.

## **Kitöltés felülírás alkalmazása**

Az alakzat [getFillFormat](https://reference.aspose.com/slides/java/com.aspose.slides/ishape/#getFillFormat--) metódusa visszaadja az alap kitöltési beállításokat. Hívja meg a [enableFillOverlayEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#enableFillOverlayEffect--) metódust, hogy második kitöltést adjon hozzá. A [getFillOverlayEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#getFillOverlayEffect--) által visszaadott overlayen használja a [getFillFormat](https://reference.aspose.com/slides/java/com.aspose.slides/ifilloverlay/#getFillFormat--) metódust az overlay színének beállításához. A [setBlend](https://reference.aspose.com/slides/java/com.aspose.slides/ifilloverlay/#setBlend-int-) metódusa egy [FillBlendMode](https://reference.aspose.com/slides/java/com.aspose.slides/fillblendmode/) értéket vesz, amely szabályozza, hogyan kombinálódnak a két kitöltés.

A példa az eredeti kék téglalapot megtartja összehasonlításként. Egy másolatra szilárd korall overlayt alkalmaz, majd a következő másolaton csak a blend módot változtatja. Az utolsó másolaton a [disableFillOverlayEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#disableFillOverlayEffect--) eltávolítja az overlayt, hogy látható legyen az alap kitöltés.

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    IAutoShape original = shapes.addAutoShape(ShapeType.Rectangle, 10, 15, 140, 90);
    original.getFillFormat().setFillType(FillType.Solid);
    original.getFillFormat().getSolidFillColor().setColor(new Color(80, 140, 200));
    original.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    IShape multiply = shapes.addClone(original);
    multiply.setX(170);
    multiply.getEffectFormat().enableFillOverlayEffect();
    IFillOverlay overlay = multiply.getEffectFormat().getFillOverlayEffect();
    overlay.getFillFormat().setFillType(FillType.Solid);
    overlay.getFillFormat().getSolidFillColor().setColor(new Color(200, 100, 80));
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

PowerPointban a `Multiply` sötétíti a kék téglalapot, a `Screen` világosítja. Az overlay eltávolítása után az utolsó téglalap megegyezik az eredetivel.

![Négy téglalap PowerPointban, balról jobbra: eredeti kék, Multiply‑szűrővel sötétítve, Screen‑szűrővel világosítva, és a overlay eltávolítása után újra kék](fill_overlay_comparison.png)

## **GYIK**

**Alkalmazhatok több hatást ugyanarra az alakzatra?**

Igen, több különböző hatást, például árnyékot, tükrözést és ragyogást kombinálhat egyetlen alakzaton, hogy dinamikusabb megjelenést érjen el.

**Milyen alakzatokra alkalmazhatok hatásokat?**

Alkalmazhat hatásokat különféle alakzatokra, beleértve az autoshape‑eket, diagramokat, táblázatokat, képeket, SmartArt objektumokat, OLE objektumokat és egyebeket.

**Alkalmazhatok‑e hatásokat csoportos alakzatokra?**

Igen, hatásokat alkalmazhat csoportos alakzatokra is. A hatás a teljes csoportra lesz hatással.