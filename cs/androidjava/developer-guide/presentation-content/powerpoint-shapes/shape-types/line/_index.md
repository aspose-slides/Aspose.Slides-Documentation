---
title: Přidat tvary čar do prezentací na Androidu
linktitle: Čára
type: docs
weight: 50
url: /cs/androidjava/line/
aliases:
  - /cs/androidjava/Line/
keywords:
- čára
- vytvořit čáru
- přidat čáru
- prostá čára
- konfigurovat čáru
- přizpůsobit čáru
- styl čerchování
- šipka
- PowerPoint
- prezentace
- Android
- Java
- Aspose.Slides
description: "Přidejte vodorovné čáry a šipky do snímků PowerPoint na Androidu pomocí Aspose.Slides pro Android via Java. Přizpůsobte šířku čáry, vzory čárek, barvy a hlavice šipek."
---
## **Přehled**

Aspose.Slides for Android via Java vám umožňuje kreslit čáry na snímcích PowerPoint a formátovat je v jazyce Java. Níže uvedené příklady používají stejnou vodorovnou čáru k ukázce, jak se nastavuje její poloha a délka a jak její tah a šipky mění její vzhled.

## **Vytvoření prosté čáry**

Použijte [addAutoShape](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addAutoShape-int-float-float-float-float-) s [ShapeType.Line](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shapetype/#Line) k nakreslení čáry na první snímek. Čára začíná 50 bodů od levého okraje a 150 bodů od horního. Šířka 300 bodů a výška nula ji rozšiřuje vodorovně doprava.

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

## **Vytvoření čáry ve tvaru šipky**

Použijte [getLineFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shape/#getLineFormat--) k naformátování čáry a nastavení jejích koncových bodů nezávisle. V tomto příkladu krátký ovál označuje levý konec a dlouhá trojúhelníková šipka ukazuje doprava. Červenohnědý tah má šířku 10 bodů, s tlustým pruhom mezi dvěma tenkými pruhy a opakujícím se vzorem tečka‑čára.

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

## **Porovnání šířek hrotů šipek**

[setWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setWidth-double-) nastavuje tloušťku čáry v bodech. Na každém konci určuje styl šipky tvar, délka nastavuje její velikost podél čáry a šířka její velikost napříč čárou. [setBeginArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setBeginArrowheadWidth-byte-) a [setEndArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setEndArrowheadWidth-byte-) přijímají předdefinovanou relativní velikost z [LineArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` nebo `Wide`. Vyberte viditelný styl šipky na každém konci, který chcete formátovat. Při `None` nastavení šířky nemá na tom konci žádný viditelný efekt.

Tento příklad vykreslí čtyři 6‑bodové čáry s trojúhelníkovými šipkami střední délky. Pouze šířky šipek se mění. Poslední čára kombinuje úzký počáteční hrot se širokým koncovým hrotem.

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

Shora dolů PowerPoint ukazuje dvě úzké šipky, dvě střední šipky, dvě široké šipky a úzký levý hrot spárovaný se širokým pravým hrotem.

![Čtyři vodorovné čáry stejné tloušťky s různými šířkami počátečních a koncových hrotů šipek](arrowhead-widths.png)

## **Často kladené dotazy**

**Jak mohu zajistit, aby čára zůstala připojena k objektům při jejich přesunu?**

Použijte [Konektor](https://reference.aspose.com/slides/androidjava/com.aspose.slides/connector/) a [připojte její koncové body k objektům](/slides/cs/androidjava/connector/). Prostá čára zůstane na místě, když se objekty přesunou.

**Jak mohu přečíst formátování čáry, které PowerPoint zobrazuje, když čára dědí nastavení motivu?**

Přečtěte si [efektivní vlastnosti](/slides/cs/androidjava/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformateffectivedata/) vám poskytuje vyřešená nastavení tahu a [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilinefillformateffectivedata/) vám poskytuje vyřešená nastavení výplně.

**Mohu zabránit uživatelům v přesunu nebo změně velikosti čáry?**

Ano. Použijte [getAutoShapeLock](https://reference.aspose.com/slides/androidjava/com.aspose.slides/autoshape/#getAutoShapeLock--) k [uzamknout přesun, změnu velikosti nebo obojí](/slides/cs/androidjava/applying-protection-to-presentation/).