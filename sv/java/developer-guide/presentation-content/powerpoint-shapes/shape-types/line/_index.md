---
title: Lägg till linjeformer i presentationer i Java
linktitle: Linje
type: docs
weight: 50
url: /sv/java/line/
aliases:
  - /sv/java/Line/
keywords:
- linje
- skapa linje
- lägg till linje
- vanlig linje
- konfigurera linje
- anpassa linje
- streckstil
- pilspets
- PowerPoint
- presentation
- Java
- Aspose.Slides
description: "Lägg till horisontella linjer och pilar i PowerPoint‑bilder i Java med Aspose.Slides for Java. Anpassa linjebredd, streckmönster, färger och pilspetsar."
---
## **Översikt**

Aspose.Slides for Java låter dig rita linjer på PowerPoint‑bilder och formatera dem i Java. Exemplen nedan använder samma horisontella linje för att visa hur dess position och längd ställs in och hur dess linjeformat och pilspetsar ändrar dess utseende.

## **Skapa en enkel linje**

Använd [addAutoShape](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addAutoShape-int-float-float-float-float-) med [ShapeType.Line](https://reference.aspose.com/slides/java/com.aspose.slides/shapetype/#Line) för att rita en linje på den första bilden. Linjen startar 50 punkter från vänster kant och 150 punkter från toppen. En bredd på 300 punkter och en höjd på noll får den att sträcka sig horisontellt åt höger.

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

Använd [getLineFormat](https://reference.aspose.com/slides/java/com.aspose.slides/shape/#getLineFormat--) för att formatera linjen och sätta dess ändpunkter oberoende. I detta exempel markerar en kort oval den vänstra änden och ett långt triangulärt pilspets pekar åt höger. Den mörkröda linjen är 10 punkter bred, med ett tjockt streck mellan två tunna streck och ett återkommande streck‑punkt‑mönster.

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

## **Jämför bredd på pilspetsar**

[setWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setWidth-double-) sätter linjens tjocklek i punkter. Vid varje ände bestämmer pilspetsstil formen, längden bestämmer dess storlek längs linjen, och bredden bestämmer dess storlek tvärs över linjen. [setBeginArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setBeginArrowheadWidth-byte-) och [setEndArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setEndArrowheadWidth-byte-) tar vardera en fördefinierad relativ storlek från [LineArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` eller `Wide`. Välj en synlig pilspetsstil vid varje ände du vill formatera. Med `None` har breddinställningen ingen synlig effekt på den änden.

Detta exempel ritar fyra 6‑punktslinjer med medellånga triangulära pilspetsar. Endast pilspetsbredden förändras. Den sista linjen kombinerar en smal startpilspets med en bred slutpilspets.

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

Från toppen till botten visar PowerPoint två smala pilspetsar, två medelstora pilspetsar, två breda pilspetsar och en smal vänsterpilspets kombinerad med en bred högerpilspets.

![Fyra horisontella linjer med lika tjocklek och olika start- och slutpilspetsbredd](arrowhead-widths.png)

## **Vanliga frågor**

**Hur kan jag göra så att en linje förblir fäst vid former när de flyttas?**

Använd en [Connector](https://reference.aspose.com/slides/java/com.aspose.slides/connector/) och [fäst dess ändpunkter på formerna](/slides/sv/java/connector/). En enkel linje förblir på plats när formerna flyttas.

**Hur kan jag läsa linjeformatet som PowerPoint visar när en linje ärver temainställningar?**

Läs de [effektiva egenskaper](/slides/sv/java/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformateffectivedata/) ger dig de lösta linjeinställningarna, och [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ilinefillformateffectivedata/) ger dig de lösta fyllningsinställningarna.

**Kan jag förhindra att användare flyttar eller ändrar storlek på en linje?**

Ja. Använd [getAutoShapeLock](https://reference.aspose.com/slides/java/com.aspose.slides/autoshape/#getAutoShapeLock--) för att [låsa rörelse, storleksändring eller båda](/slides/sv/java/applying-protection-to-presentation/).