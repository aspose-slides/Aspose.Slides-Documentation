---
title: Přidat tvary čar do prezentací v Javě
linktitle: Čára
type: docs
weight: 50
url: /cs/java/line/
aliases:
  - /cs/java/Line/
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
- Java
- Aspose.Slides
description: "Přidejte vodorovné čáry a šipky do snímků PowerPoint v Javě pomocí Aspose.Slides for Java. Přizpůsobte šířku čáry, vzory čerchování, barvy a šípky."
---
## **Přehled**

Aspose.Slides for Java umožňuje kreslit čáry na snímcích PowerPoint a formátovat je v jazyce Java. Níže uvedené příklady používají stejnou vodorovnou čáru k ukázce, jak se nastavuje její poloha a délka a jak její tah a šipky mění vzhled.

## **Vytvoření jednoduché čáry**

Použijte [addAutoShape](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addAutoShape-int-float-float-float-float-) s [ShapeType.Line](https://reference.aspose.com/slides/java/com.aspose.slides/shapetype/#Line) k nakreslení čáry na první snímek. Čára začíná 50 bodů od levého okraje a 150 bodů od horního okraje. Šířka 300 bodů a výška nula způsobí, že se rozprostře vodorovně doprava.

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

## **Vytvoření čáry se šipkou**

Použijte [getLineFormat](https://reference.aspose.com/slides/java/com.aspose.slides/shape/#getLineFormat--) k nastylování čáry a nezávislému nastavení jejích koncových bodů. V tomto příkladu krátké oválové označení značí levý konec a dlouhá trojúhelníková šipka směřuje doprava. Mahagonový tah je široký 10 bodů, s tlustým pruhem mezi dvěma tenkými pruhy a opakujícím se vzorem čerch‑tečkování.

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

## **Porovnání šířek šipek**

[setWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setWidth-double-) nastavuje tloušťku čáry v bodech. Na každém konci určuje styl šipky tvar, délka nastavuje její velikost podél čáry a šířka její velikost napříč čárou. [setBeginArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setBeginArrowheadWidth-byte-) a [setEndArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setEndArrowheadWidth-byte-) používají předdefinovanou relativní velikost z [LineArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` nebo `Wide`. Vyberte viditelný styl šipky na každém konci, který chcete formátovat. S `None` nastavení šířky nemá na daném konci žádný viditelný efekt.

Tento příklad vykreslí čtyři čáry o tloušťce 6 bodů s středně dlouhými trojúhelníkovými šipkami. Pouze šířky šipek se mění. Poslední čára kombinuje úzkou počáteční šipku se širokou koncovou šipkou.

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

Shora dolů PowerPoint zobrazuje dvě úzké šipky, dvě střední šipky, dvě široké šipky a úzkou levou šipku spárovanou se širokou pravou šipkou.

![Čtyři vodorovné čáry stejné tloušťky s různými šířkami počátečních a koncových šipek](arrowhead-widths.png)

## **Často kladené otázky**

**Jak mohu zajistit, aby čára zůstala připojena k tvarům, když se pohybují?**

Použijte [Connector](https://reference.aspose.com/slides/java/com.aspose.slides/connector/) a [připojit její koncové body k tvarům](/slides/cs/java/connector/). Jednoduchá čára zůstane na místě, když se tvary pohybují.

**Jak mohu přečíst formátování čáry, které PowerPoint zobrazuje, když čára dědí nastavení motivu?**

Přečtěte si [efektivní vlastnosti](/slides/cs/java/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformateffectivedata/) vám poskytuje vyřešená nastavení tahu a [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ilinefillformateffectivedata/) vám poskytuje vyřešená nastavení výplně.

**Mohu zabránit uživatelům v přesunu nebo změně velikosti čáry?**

Ano. Použijte [getAutoShapeLock](https://reference.aspose.com/slides/java/com.aspose.slides/autoshape/#getAutoShapeLock--) k [uzamknout přesun, změnu velikosti nebo obojí](/slides/cs/java/applying-protection-to-presentation/).