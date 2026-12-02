---
title: Lägg till linjeformer i presentationer i JavaScript
linktitle: Linje
type: docs
weight: 50
url: /sv/nodejs-java/line/
keywords:
- linje
- skapa linje
- lägg till linje
- enkel linje
- konfigurera linje
- anpassa linje
- streckstil
- pilspets
- PowerPoint
- presentation
- Node.js
- JavaScript
- Aspose.Slides
description: "Lägg till horisontella linjer och pilar i PowerPoint-bilder med JavaScript med Aspose.Slides för Node.js via Java. Anpassa linjebredd, streckmönster, färger och pilspetsar."
---
## **Översikt**

Aspose.Slides för Node.js via Java låter dig rita linjer på PowerPoint‑bilder och formatera dem i JavaScript. Exemplen nedan använder samma horisontella linje för att visa hur dess position och längd ställs in samt hur dess linje och pilspetsar förändrar dess utseende.

## **Skapa en enkel linje**

Använd [addAutoShape](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addAutoShape) med [ShapeType.Line](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapetype/#Line) för att rita en linje på den första bilden. Linjen startar 50 punkter från vänster kant och 150 punkter från toppen. En bredd på 300 punkter och en höjd på noll får den att sträcka sig horisontellt åt höger.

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

## **Skapa en pilformad linje**

Använd [getLineFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getLineFormat) för att styla linjen och sätta dess ändpunkter oberoende av varandra. I det här exemplet markerar en kort oval den vänstra änden och en lång triangulär pilspets pekar åt höger. Den mörkröda linjen är 10 punkter bred, med ett tjockt streck mellan två tunna streck och ett repeterande streck-punkt-mönster.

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

## **Jämför bredd på pilspetsar**

[setWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setWidth) ställer in linjens tjocklek i punkter. Vid varje ände bestämmer pilspetsens stil formen, längden bestämmer dess storlek längs linjen och bredden bestämmer dess storlek tvärs över linjen. [setBeginArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setBeginArrowheadWidth) och [setEndArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setEndArrowheadWidth) tar var och en en fördefinierad relativ storlek från [LineArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` eller `Wide`. Välj en synlig pilspetsstil för varje ände du vill formatera. Med `None` har breddinställningen ingen synlig effekt på den änden.

Detta exempel ritar fyra linjer på 6 punkter med triangulära pilspetsar av medellängd. Endast pilspetsbredden ändras. Den sista linjen kombinerar en smal startpilspets med en bred slutpilspets.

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

Uppifrån och ner visar PowerPoint två smala pilspetsar, två medelstora pilspetsar, två breda pilspetsar samt en smal vänsterpilspets ihopparad med en bred högerpilspets.

![Four horizontal lines of equal thickness with different starting and ending arrowhead widths](arrowhead-widths.png)

## **Vanliga frågor**

**Hur kan jag få en linje att förbli fäst vid former när de flyttas?**

Använd en [Connector](https://reference.aspose.com/slides/nodejs-java/aspose.slides/connector/) och [fäst dess ändpunkter vid formerna](/slides/sv/nodejs-java/connector/). En enkel linje förblir på plats när formerna flyttas.

**Hur kan jag läsa linjens formatering som PowerPoint visar när en linje ärver temainställningar?**

Läs de [effektiva egenskaperna](/slides/sv/nodejs-java/shape-effective-properties/). [LineFormatEffectiveData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#getEffective) ger dig de lösta linjeinställningarna, och `LineFillFormatEffectiveData` ger dig de lösta fyllningsinställningarna.

**Kan jag förhindra att användare flyttar eller ändrar storlek på en linje?**

Ja. Använd [getAutoShapeLock](https://reference.aspose.com/slides/nodejs-java/aspose.slides/autoshape/#getAutoShapeLock) för att [låsa rörelse, storleksändring eller båda](/slides/sv/nodejs-java/applying-protection-to-presentation/).