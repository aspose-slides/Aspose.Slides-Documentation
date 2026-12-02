---
title: Vonalformák hozzáadása prezentációkhoz JavaScriptben
linktitle: Vonal
type: docs
weight: 50
url: /hu/nodejs-java/line/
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
- Node.js
- JavaScript
- Aspose.Slides
description: "Vízszintes vonalakat és nyilakat ad hozzá PowerPoint diákhoz JavaScriptben az Aspose.Slides for Node.js via Java segítségével. Testreszabhatja a vonalvastagságot, a szaggatott mintákat, a színeket és a nyílfejeket."
---
## **Áttekintés**

Az Aspose.Slides for Node.js via Java lehetővé teszi, hogy vonalakat rajzoljon PowerPoint diákra, és formázza őket JavaScriptben. Az alábbi példák ugyanazt a vízszintes vonalat használják, hogy bemutassák, hogyan állítható be a pozíciója és hossza, valamint hogyan változtatja meg a vonal megjelenését a vonalvastagság és a nyílfejek.

## **Egyszerű vonal létrehozása**

Használja az [addAutoShape](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addAutoShape) a [ShapeType.Line](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapetype/#Line)-val, hogy egy vonalat rajzoljon az első diára. A vonal 50 ponttal balról és 150 ponttal felülről kezdődik. 300 pont szélesség és nulla magasság teszi lehetővé, hogy vízszintesen jobbra nyúljon.

```javascript
const slides = require("aspose.slides.via.java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    slide.getShapes().addAutoShape(slides.ShapeType.Line, 50, 150, 300, 0);

    presentation.save("PlainLine.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Nyíl alakú vonal létrehozása**

Használja a [getLineFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getLineFormat)-t a vonal formázásához, és állítsa be a végpontokat külön-külön. Ebben a példában egy rövid ovális jelöli a bal végét, és egy hosszú háromszög alakú nyílfej mutat jobbra. A bordó színű vonal 10 pont széles, vastag csíkkal két vékony csík között, és ismétlődő vonal‑pont mintázattal.

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const arrow = slide.getShapes().addAutoShape(slides.ShapeType.Line, 50, 150, 300, 0);
    const lineFormat = arrow.getLineFormat();

    lineFormat.setStyle(java.newByte(slides.LineStyle.ThickBetweenThin));
    lineFormat.setWidth(10);
    lineFormat.setDashStyle(java.newByte(slides.LineDashStyle.DashDot));
    lineFormat.getFillFormat().setFillType(java.newByte(slides.FillType.Solid));
    lineFormat.getFillFormat().getSolidFillColor().setPresetColor(java.newByte(slides.PresetColor.Maroon));

    lineFormat.setBeginArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Oval));
    lineFormat.setBeginArrowheadLength(java.newByte(slides.LineArrowheadLength.Short));
    lineFormat.setEndArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Triangle));
    lineFormat.setEndArrowheadLength(java.newByte(slides.LineArrowheadLength.Long));

    presentation.save("ArrowLine.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Nyílfej szélességek összehasonlítása**

[setWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setWidth) beállítja a vonal vastagságát pontban. Minden végén a nyílfej stílusa határozza meg a formát, a hossz határozza meg a méretét a vonalon, a szélesség pedig a vonalon átívelő méretét. A [setBeginArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setBeginArrowheadWidth) és a [setEndArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setEndArrowheadWidth) egy-egy előre meghatározott relatív méretet vesznek a [LineArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` vagy `Wide`. Válassza ki a kívánt látható nyílfej stílust minden végén, amelyet formázni szeretne. A `None` esetén a szélesség beállítás nem érhető tetten az adott végén.

Ez a példa négy, 6 pont vastagságú vonalat rajzol közepes hosszú háromszög nyílfejekkel. Csak a nyílfejek szélessége változik. Az utolsó vonal egy keskeny kezdő nyílfejet és egy széles záró nyílfejet kombinál.

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const narrow = slides.LineArrowheadWidth.Narrow;
    const medium = slides.LineArrowheadWidth.Medium;
    const wide = slides.LineArrowheadWidth.Wide;
    const widths = [[narrow, narrow], [medium, medium], [wide, wide], [narrow, wide]];

    let y = 60;
    for (const pair of widths) {
        const line = slide.getShapes().addAutoShape(slides.ShapeType.Line, 50, y, 300, 0);
        const format = line.getLineFormat();
        format.setWidth(6);
        format.setBeginArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Triangle));
        format.setEndArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Triangle));
        format.setBeginArrowheadLength(java.newByte(slides.LineArrowheadLength.Medium));
        format.setEndArrowheadLength(java.newByte(slides.LineArrowheadLength.Medium));
        format.setBeginArrowheadWidth(java.newByte(pair[0]));
        format.setEndArrowheadWidth(java.newByte(pair[1]));
        y += 50;
    }

    presentation.save("ArrowheadWidths.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Fentről lefelé a PowerPoint két keskeny nyílfejet, két közepes nyílfejet, két széles nyílfejet, valamint egy bal oldali keskeny nyílfejet, amely egy jobb oldali széles nyílfejhez párosul, jelenít meg.

![Négy egyenlő vastagságú vízszintes vonal különböző kezdő és záró nyílfej szélességekkel](arrowhead-widths.png)

## **GYIK**

**Hogyan lehet úgy megőrizni, hogy egy vonal a formákhoz rögzítve maradjon, amikor azok mozognak?**

Használjon egy [Connector](https://reference.aspose.com/slides/nodejs-java/aspose.slides/connector/) és [csatlakoztassa a végpontjait a formákhoz](/slides/hu/nodejs-java/connector/). Egy egyszerű vonal a formák mozgása esetén a helyén marad.

**Hogyan olvasható a vonal formázása, amelyet a PowerPoint jelenít meg, amikor egy vonal örökli a téma beállításait?**

Olvassa el a [hatékony tulajdonságokat](/slides/hu/nodejs-java/shape-effective-properties/). A [LineFormatEffectiveData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#getEffective) megadja a feloldott vonalbeállításokat, a `LineFillFormatEffectiveData` pedig a feloldott kitöltési beállításokat.

**Megakadályozhatom, hogy a felhasználók mozgatják vagy átméretezzék a vonalat?**

Igen. Használja a [getAutoShapeLock](https://reference.aspose.com/slides/nodejs-java/aspose.slides/autoshape/#getAutoShapeLock) a [zárolja a mozgást, az átméretezést vagy mindkettőt](/slides/hu/nodejs-java/applying-protection-to-presentation/) funkcióval.