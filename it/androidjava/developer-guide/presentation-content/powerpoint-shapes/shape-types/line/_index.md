---
title: Aggiungi forme di linea alle presentazioni su Android
linktitle: Linea
type: docs
weight: 50
url: /it/androidjava/line/
aliases:
  - /it/androidjava/Line/
keywords:
- linea
- crea linea
- aggiungi linea
- linea semplice
- configura linea
- personalizza linea
- stile tratteggiato
- punta di freccia
- PowerPoint
- presentazione
- Android
- Java
- Aspose.Slides
description: "Aggiungi linee orizzontali e frecce alle diapositive PowerPoint su Android con Aspose.Slides per Android tramite Java. Personalizza larghezza della linea, modelli di tratteggio, colori e punte di freccia."
---
## **Panoramica**

Aspose.Slides per Android tramite Java consente di disegnare linee nelle diapositive PowerPoint e formattarle in Java. Gli esempi seguenti utilizzano la stessa linea orizzontale per mostrare come impostarne posizione e lunghezza e come il tratto e le punte di freccia ne cambino l’aspetto.

## **Creare una linea semplice**

Usa [addAutoShape](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addAutoShape-int-float-float-float-float-) con [ShapeType.Line](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shapetype/#Line) per disegnare una linea nella prima diapositiva. La linea inizia a 50 punti dal bordo sinistro e a 150 punti dall’alto. Una larghezza di 300 punti e un’altezza pari a zero la fanno estendere orizzontalmente verso destra.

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

## **Creare una linea a forma di freccia**

Usa [getLineFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shape/#getLineFormat--) per stilizzare la linea e impostare indipendentemente i suoi estremi. In questo esempio, un ovale corto segna l’estremità sinistra e una lunga punta di freccia triangolare indica verso destra. Il tratto color marrone è largo 10 punti, con una striscia spessa tra due strisce sottili e un modello dash‑dot ripetuto.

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

## **Confrontare le larghezze delle punte di freccia**

[setWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setWidth-double-) imposta lo spessore della linea in punti. Ad ogni estremità, lo stile della punta di freccia determina la forma, la lunghezza ne definisce la dimensione lungo la linea e la larghezza ne stabilisce la dimensione trasversale. [setBeginArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setBeginArrowheadWidth-byte-) e [setEndArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setEndArrowheadWidth-byte-) accettano ciascuno una dimensione relativa predefinita da [LineArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` o `Wide`. Seleziona uno stile di punta di freccia visibile su ciascuna estremità che desideri formattare. Con `None`, l’impostazione della larghezza non ha effetto visibile su quell’estremità.

Questo esempio disegna quattro linee da 6 punti con punte di freccia triangolari di lunghezza media. Solo le larghezze delle punte cambiano. L’ultima linea combina una punta di partenza stretta con una punta finale larga.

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

Dall’alto verso il basso, PowerPoint mostra due punte di freccia strette, due medie, due larghe e una punta sinistra stretta accoppiata a una punta destra larga.

![Quattro linee orizzontali di spessore uguale con diverse larghezze di punte di freccia iniziali e finali](arrowhead-widths.png)

## **FAQ**

**Come posso fare in modo che una linea rimanga associata alle forme quando queste si muovono?**

Usa un [Connector](https://reference.aspose.com/slides/androidjava/com.aspose.slides/connector/) e [attach its endpoints to the shapes](/slides/it/androidjava/connector/). Una linea semplice rimane al suo posto quando le forme si muovono.

**Come posso leggere la formattazione della linea che PowerPoint mostra quando una linea eredita le impostazioni del tema?**

Leggi le [effective properties](/slides/it/androidjava/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformateffectivedata/) fornisce le impostazioni di tratto risolte, e [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilinefillformateffectivedata/) fornisce le impostazioni di riempimento risolte.

**Posso impedire agli utenti di spostare o ridimensionare una linea?**

Sì. Usa [getAutoShapeLock](https://reference.aspose.com/slides/androidjava/com.aspose.slides/autoshape/#getAutoShapeLock--) per [lock movement, resizing, or both](/slides/it/androidjava/applying-protection-to-presentation/).