---
title: Vonal alakzatok hozzáadása Androidos prezentációkhoz
linktitle: Vonal
type: docs
weight: 50
url: /hu/androidjava/line/
aliases:
  - /hu/androidjava/Line/
keywords:
- vonal
- vonal létrehozása
- vonal hozzáadása
- egyszerű vonal
- vonal beállítása
- vonal testreszabása
- szaggatott stílus
- nyílfej
- PowerPoint
- prezentáció
- Android
- Java
- Aspose.Slides
description: "Vízszintes vonalak és nyilak hozzáadása Androidon futó PowerPoint diákhoz az Aspose.Slides for Android via Java segítségével. Testreszabhatja a vonalvastagságot, a szaggatott mintákat, a színeket és a nyílfejeket."
---
## **Áttekintés**

Az Aspose.Slides for Android via Java lehetővé teszi, hogy vonalakat rajzoljunk PowerPoint diákra, és formázzuk őket Java‑ban. Az alábbi példák ugyanazt a vízszintes vonalat használják annak bemutatására, hogyan állítható be a pozíciója és hossza, valamint hogyan változtatja meg a vonal megjelenését a vonalstílus és a nyílfejek.

## **Egyszerű vonal létrehozása**

Használja az [addAutoShape](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addAutoShape-int-float-float-float-float-) metódust a [ShapeType.Line](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shapetype/#Line) értékkel, hogy vonalat rajzoljon az első dián. A vonal 50 ponttal a bal szélről és 150 ponttal a tetejéről kezdődik. 300 pont szélesség és nulla magasság teszi lehetővé, hogy vízszintesen jobbra nyúljon.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0);

    presentation.save("PlainLine.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Nyíllal ellátott vonal létrehozása**

Használja a [getLineFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shape/#getLineFormat--) metódust a vonal stílusának meghatározásához és a végpontjainak független beállításához. Ebben a példában egy rövid ovális jelöli a bal végét, és egy hosszú háromszög alakú nyílfej mutat jobbra. A bordó vonal 10 pont széles, vastag csíkkal két vékony csík között és ismétlődő pont-vonal mintával.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape arrow = slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0);
    ILineFormat lineFormat = arrow.getLineFormat();

    lineFormat.setStyle(LineStyle.ThickBetweenThin);
    lineFormat.setWidth(10);
    lineFormat.setDashStyle(LineDashStyle.DashDot);
    lineFormat.getFillFormat().setFillType(FillType.Solid);
    lineFormat.getFillFormat().getSolidFillColor().setPresetColor(PresetColor.Maroon);

    lineFormat.setBeginArrowheadStyle(LineArrowheadStyle.Oval);
    lineFormat.setBeginArrowheadLength(LineArrowheadLength.Short);
    lineFormat.setEndArrowheadStyle(LineArrowheadStyle.Triangle);
    lineFormat.setEndArrowheadLength(LineArrowheadLength.Long);

    presentation.save("ArrowLine.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Nyílfej szélességek összehasonlítása**

[setWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setWidth-double-) beállítja a vonal vastagságát pontban. Minden végén a nyílfej stílusa meghatározza a formát, a hossz beállítja a méretét a vonalon, a szélesség a vonalon keresztül mért méretet. A [setBeginArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setBeginArrowheadWidth-byte-) és a [setEndArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setEndArrowheadWidth-byte-) egy előre definiált relatív méretet vesz fel a [LineArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` vagy `Wide`. Válasszon látható nyílfej stílust minden végén, amelyet formázni szeretne. A `None` esetén a szélesség beállítás nem hat a végre.

Ez a példa négy, 6 pont vastagságú vonalat rajzol közepes hosszú háromszög alakú nyílfejekkel. Csak a nyílfejek szélessége változik. Az utolsó vonal egy keskeny kezdő nyílfejet kombinál egy széles végső nyílfejjel.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    byte narrow = LineArrowheadWidth.Narrow;
    byte medium = LineArrowheadWidth.Medium;
    byte wide = LineArrowheadWidth.Wide;
    byte[][] widths = { { narrow, narrow }, { medium, medium }, { wide, wide }, { narrow, wide } };

    int y = 60;
    for (byte[] pair : widths) {
        IAutoShape line = slide.getShapes().addAutoShape(ShapeType.Line, 50, y, 300, 0);
        ILineFormat format = line.getLineFormat();
        format.setWidth(6);
        format.setBeginArrowheadStyle(LineArrowheadStyle.Triangle);
        format.setEndArrowheadStyle(LineArrowheadStyle.Triangle);
        format.setBeginArrowheadLength(LineArrowheadLength.Medium);
        format.setEndArrowheadLength(LineArrowheadLength.Medium);
        format.setBeginArrowheadWidth(pair[0]);
        format.setEndArrowheadWidth(pair[1]);
        y += 50;
    }

    presentation.save("ArrowheadWidths.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Fentről lefele a PowerPoint két keskeny nyílfejet, két közepes nyílfejet, két széles nyílfejet és egy balra keskeny, jobbra széles nyílfejet jelenít meg.

![Négy egyenlő vastagságú vízszintes vonal különböző kezdő és végnyílfej szélességekkel](arrowhead-widths.png)

## **GYIK**

**Hogyan lehet egy vonalat a formákhoz rögzíteni, amikor azok mozognak?**

Használjon egy [Connector](https://reference.aspose.com/slides/androidjava/com.aspose.slides/connector/) és [csatlakoztassa végpontjait a formákhoz](/slides/hu/androidjava/connector/). Egy egyszerű vonal a formák mozgása közben is a helyén marad.

**Hogyan olvashatom a vonal formázását, amelyet a PowerPoint jelenít meg, amikor a vonal örökli a sablonbeállításokat?**

Olvassa el a [hatékony tulajdonságok](/slides/hu/androidjava/shape-effective-properties/). Az [ILineFormatEffectiveData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformateffectivedata/) a feloldott vonalstílus beállításait adja, és az [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilinefillformateffectivedata/) a feloldott kitöltési beállításokat adja.

**Megakadályozhatom-e, hogy a felhasználók mozgatják vagy átméretezzék a vonalat?**

Igen. Használja a [getAutoShapeLock](https://reference.aspose.com/slides/androidjava/com.aspose.slides/autoshape/#getAutoShapeLock--) a [mozgás, átméretezés vagy mindkettő](/slides/hu/androidjava/applying-protection-to-presentation/) zárolásához.