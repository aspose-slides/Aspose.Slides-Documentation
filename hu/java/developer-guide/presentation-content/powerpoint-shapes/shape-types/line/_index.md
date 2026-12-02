---
title: Vonal alakzatok hozzáadása a prezentációkhoz Java-ban
linktitle: Vonal
type: docs
weight: 50
url: /hu/java/line/
aliases:
  - /hu/java/Line/
keywords:
- vonal
- vonal létrehozása
- vonal hozzáadása
- egyszerű vonal
- vonal konfigurálása
- vonal testreszabása
- szaggatott stílus
- nyílfej
- PowerPoint
- prezentáció
- Java
- Aspose.Slides
description: "Vízszintes vonalakat és nyilakat adjon hozzá a PowerPoint diákhoz Java-ban az Aspose.Slides for Java segítségével. Testreszabhatja a vonalvastagságot, a szaggatott mintákat, a színeket és a nyílfejeket."
---
## **Áttekintés**

Az Aspose.Slides for Java lehetővé teszi, hogy vonalakat rajzoljunk PowerPoint diákkra, és formázzuk őket Java-ban. Az alábbi példák ugyanazt a vízszintes vonalat használják annak bemutatására, hogyan állítható be a pozíciója és hossza, valamint hogyan változtatja meg megjelenését a vonalstílus és a nyílfejek.

## **Egyszerű vonal létrehozása**

Használja a [addAutoShape](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addAutoShape-int-float-float-float-float-) metódust a [ShapeType.Line](https://reference.aspose.com/slides/java/com.aspose.slides/shapetype/#Line) típussal az első dián való vonalrajzoláshoz. A vonal 50 ponttal balról és 150 ponttal felülről indul. A 300 pont szélesség és a nulla magasság miatt vízszintesen jobbra nyúlik.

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

Használja a [getLineFormat](https://reference.aspose.com/slides/java/com.aspose.slides/shape/#getLineFormat--) metódust a vonal stílusának beállításához, valamint a végpontok önálló meghatározásához. Ebben a példában egy rövid ovális jelöli a bal végét, míg egy hosszú háromszög alakú nyílfej a jobbra mutat. A gesztenyebarna vonal 10 pont széles, vastag csíkkal két vékony csík között, és ismétlődő szaggatott‑pontozott mintával.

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

A [setWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setWidth-double-) pontban állítja be a vonal vastagságát. Minden végén a nyílfej stílusa határozza meg az alakot, a hossza a vonalon mért méretét, a szélessége pedig a vonal keresztirányú méretét. A [setBeginArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setBeginArrowheadWidth-byte-) és a [setEndArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setEndArrowheadWidth-byte-) egy előre definiált relatív méretet vesznek a [LineArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/linearrowheadwidth/) típusból: `Narrow`, `Medium` vagy `Wide`. Válasszon látható nyílfej stílust mindkét végén, amelyet formázni szeretne. A `None` értéknél a szélesség beállítás nem lesz látható az adott végén.

Ez a példa négy, 6 pont vastag vonalat rajzol közepes hosszú háromszög nyílfejekkel. Csak a nyílfej szélességek változnak. Az utolsó vonal egy keskeny kezdő nyílfejet kombinál egy széles befejező nyílfejjel.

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

Felülről lefelé a PowerPoint két keskeny nyílfejet, két közepes nyílfejet, két széles nyílfejet, valamint egy balra mutató keskeny nyílfejet párosítva egy jobbra mutató széles nyílfejjel jelenít meg.

![Négy egyenlő vastagságú vízszintes vonal különböző kezdő és befejező nyílfej szélességekkel](arrowhead-widths.png)

## **GYIK**

**Hogyan tarthatom a vonalat a formákhoz rögzítve, amikor azok mozognak?**

Használjon egy [Connector](https://reference.aspose.com/slides/java/com.aspose.slides/connector/) objektumot, és [csatolja végpontjait a formákhoz](/slides/hu/java/connector/). Egy egyszerű vonal a formák mozgása közben is a helyén marad.

**Hogyan olvashatom ki a PowerPoint által megjelenített vonalformázást, amikor a vonal örökli a téma beállításait?**

Olvassa el a [hatékony tulajdonságokat](/slides/hu/java/shape-effective-properties/). Az [ILineFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformateffectivedata/) a feloldott vonalstílus beállításokat adja meg, az [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ilinefillformateffectivedata/) pedig a feloldott kitöltési beállításokat.

**Megakadályozhatom, hogy a felhasználók elmozdítsák vagy átméretezzék a vonalat?**

Igen. Használja a [getAutoShapeLock](https://reference.aspose.com/slides/java/com.aspose.slides/autoshape/#getAutoShapeLock--) metódust a [mozgás, átméretezés vagy mindkettő zárolásához](/slides/hu/java/applying-protection-to-presentation/).