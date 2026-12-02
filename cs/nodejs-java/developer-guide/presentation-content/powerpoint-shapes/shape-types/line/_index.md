---
title: Přidat tvary čar do prezentací v JavaScriptu
linktitle: Čára
type: docs
weight: 50
url: /cs/nodejs-java/line/
keywords:
- čára
- vytvořit čáru
- přidat čáru
- jednoduchá čára
- konfigurovat čáru
- přizpůsobit čáru
- styl čerchování
- šipka
- PowerPoint
- prezentace
- Node.js
- JavaScript
- Aspose.Slides
description: "Přidejte vodorovné čáry a šipky do snímků PowerPointu v JavaScriptu pomocí Aspose.Slides pro Node.js via Java. Přizpůsobte šířku čáry, vzory čárek, barvy a šipky."
---
## **Přehled**

Aspose.Slides for Node.js via Java vám umožňuje kreslit čáry na snímcích PowerPointu a formátovat je v JavaScriptu. Níže uvedené příklady používají stejnou vodorovnou čáru k ukázce, jak jsou nastavena její pozice a délka a jak její obrys a šipky mění vzhled.

## **Vytvořit jednoduchou čáru**

Použijte [addAutoShape](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addAutoShape) s [ShapeType.Line](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapetype/#Line) k vykreslení čáry na první snímek. Čára začíná 50 bodů od levého okraje a 150 bodů od horního okraje. Šířka 300 bodů a výška nula způsobí, že se rozprostře vodorovně doprava.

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

## **Vytvořit čáru se šipkou**

Použijte [getLineFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getLineFormat) k formátování čáry a nastavení jejích koncových bodů nezávisle. V tomto příkladu krátký ovál označuje levý konec a dlouhý trojúhelníkový hrot šipky ukazuje doprava. Bordó obrys má šířku 10 bodů, s tlustým pruhom mezi dvěma tenkými pruhy a opakujícím se vzorem čerch a tečka.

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

## **Porovnat šířky hrotů šipek**

[setWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setWidth) nastavuje tloušťku čáry v bodech. Na každém konci určuje styl hrotu tvar, délka nastavuje jeho velikost podél čáry a šířka nastavuje jeho velikost napříč čárou. [setBeginArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setBeginArrowheadWidth) a [setEndArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setEndArrowheadWidth) každá přijímá předdefinovanou relativní velikost z [LineArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` nebo `Wide`. Vyberte viditelný styl hrotu šipky na každém konci, který chcete formátovat. S hodnotou `None` nastavení šířky nemá na tom konci žádný viditelný efekt.

Tento příklad vykresluje čtyři 6‑bodové čáry s trojúhelníkovými šipkami střední délky. Pouze šířka hrotů se mění. Poslední čára kombinuje úzký počáteční hrot se širokým koncovým hrotem.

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

Shora dolů PowerPoint zobrazuje dva úzké hroty šipek, dva střední hroty, dva široké hroty a úzký levý hrot spárovaný s širokým pravým hrotem.

![Čtyři vodorovné čáry stejné tloušťky s různými šířkami počátečních a koncových hrotů šipek](arrowhead-widths.png)

## **Často kladené otázky**

**Jak mohu zajistit, aby čára zůstala připojena k objektům, když se pohybují?**

Použijte [Connector](https://reference.aspose.com/slides/nodejs-java/aspose.slides/connector/) a [připojit jeho koncové body k objektům](/slides/cs/nodejs-java/connector/). Jednoduchá čára zůstane na místě, když se objekty pohybují.

**Jak mohu přečíst formátování čáry, které PowerPoint zobrazuje, když čára dědí nastavení motivu?**

Přečtěte si [efektivní vlastnosti](/slides/cs/nodejs-java/shape-effective-properties/). [LineFormatEffectiveData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#getEffective) vám poskytne rozřešená nastavení obrysu a `LineFillFormatEffectiveData` vám poskytne rozřešená nastavení výplně.

**Mohu zabránit uživatelům v přesouvání nebo změně velikosti čáry?**

Ano. Použijte [getAutoShapeLock](https://reference.aspose.com/slides/nodejs-java/aspose.slides/autoshape/#getAutoShapeLock) k [uzamknout pohyb, změnu velikosti nebo obojí](/slides/cs/nodejs-java/applying-protection-to-presentation/).