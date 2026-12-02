---
title: Lägg till linjeformer i presentationer på Android
linktitle: Linje
type: docs
weight: 50
url: /sv/androidjava/line/
aliases:
  - /sv/androidjava/Line/
keywords:
- linje
- skapa linje
- lägga till linje
- enkel linje
- konfigurera linje
- anpassa linje
- streckstil
- pilspets
- PowerPoint
- presentation
- Android
- Java
- Aspose.Slides
description: "Lägg till horisontella linjer och pilar i PowerPoint-bilder på Android med Aspose.Slides för Android via Java. Anpassa linjebredd, streckmönster, färger och pilspetsar."
---
## **Översikt**

Aspose.Slides för Android via Java låter dig rita linjer på PowerPoint‑bilder och formatera dem i Java. Exemplen nedan använder samma horisontella linje för att visa hur dess position och längd sätts samt hur dess linjefärg och pilspetsar ändrar dess utseende.

## **Skapa en enkel linje**

Använd [addAutoShape](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addAutoShape-int-float-float-float-float-) med [ShapeType.Line](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shapetype/#Line) för att rita en linje på den första bilden. Linjen börjar 50 punkter från vänstra kanten och 150 punkter från toppen. En bredd på 300 punkter och en höjd på noll gör att den sträcker sig horisontellt åt höger.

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

## **Skapa en pilformad linje**

Använd [getLineFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shape/#getLineFormat--) för att formatera linjen och ställa in dess ändpunkter oberoende av varandra. I detta exempel markerar en kort oval den vänstra änden och en lång triangulär pilspets pekar åt höger. Den kastanjefärgade linjen är 10 punkter bred, med ett tjockt streck mellan två tunna streck och ett upprepande streck‑punkt‑mönster.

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

## **Jämför pilspetsbreddar**

[setWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setWidth-double-) anger linjens tjocklek i punkter. Vid varje ände bestämmer pilspetsens stil formen, längden sätter dess storlek längs linjen och bredden sätter dess storlek tvärs över linjen. [setBeginArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setBeginArrowheadWidth-byte-) och [setEndArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setEndArrowheadWidth-byte-) tar var för sig en fördefinierad relativ storlek från [LineArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` eller `Wide`. Välj en synlig pilspetsstil för varje ände du vill formatera. Med `None` har breddinställningen ingen synlig effekt på den änden.

Detta exempel ritar fyra linjer på 6 punkter med triangulära pilspetsar av medellängd. Endast pilspetsbredden ändras. Den sista linjen kombinerar en smal startpilspets med en bred slutpilspets.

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

Uppifrån och ner visar PowerPoint två smala pilspetsar, två medelstora pilspetsar, två breda pilspetsar samt en smal vänsterpilspets ihopparad med en bred högrepilspets.

![Fyra horisontella linjer med lika tjocklek och olika start- och slutpilspetsbreddar](arrowhead-widths.png)

## **Vanliga frågor**

**Hur kan jag få en linje att förbli fäst vid former när de rör sig?**

Använd en [Connector](https://reference.aspose.com/slides/androidjava/com.aspose.slides/connector/) och [fäst dess ändpunkter till formerna](/slides/sv/androidjava/connector/). En enkel linje förblir på plats när formerna rör sig.

**Hur kan jag läsa linjens formatering som PowerPoint visar när en linje ärver temainställningar?**

Läs de [effektiva egenskaperna](/slides/sv/androidjava/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformateffectivedata/) ger de lösta linjeinställningarna, och [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilinefillformateffectivedata/) ger de lösta fyllningsinställningarna.

**Kan jag förhindra att användare flyttar eller ändrar storlek på en linje?**

Ja. Använd [getAutoShapeLock](https://reference.aspose.com/slides/androidjava/com.aspose.slides/autoshape/#getAutoShapeLock--) för att [låsa rörelse, storleksändring eller båda](/slides/sv/androidjava/applying-protection-to-presentation/).