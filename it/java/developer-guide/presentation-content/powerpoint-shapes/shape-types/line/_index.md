---
title: Aggiungi forme di linea alle presentazioni in Java
linktitle: Linea
type: docs
weight: 50
url: /it/java/line/
aliases:
  - /it/java/Line/
keywords:
- linea
- creare linea
- aggiungere linea
- linea semplice
- configurare linea
- personalizzare linea
- stile tratteggiato
- punta di freccia
- PowerPoint
- presentazione
- Java
- Aspose.Slides
description: "Aggiungi linee orizzontali e frecce alle diapositive PowerPoint in Java con Aspose.Slides per Java. Personalizza lo spessore della linea, i motivi di tratteggio, i colori e le punte di freccia."
---
## **Panoramica**

Aspose.Slides per Java consente di disegnare linee sulle diapositive PowerPoint e formattarle in Java. Gli esempi seguenti utilizzano la stessa linea orizzontale per mostrare come vengono impostate la posizione e la lunghezza e come il tratto e le frecce ne modificano l'aspetto.

## **Crea una linea semplice**

Usa [addAutoShape](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addAutoShape-int-float-float-float-float-) con [ShapeType.Line](https://reference.aspose.com/slides/java/com.aspose.slides/shapetype/#Line) per disegnare una linea nella prima diapositiva. La linea inizia a 50 punti dal bordo sinistro e a 150 punti dall'alto. Una larghezza di 300 punti e un'altezza pari a zero la fanno estendere orizzontalmente verso destra.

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

## **Crea una linea a forma di freccia**

Usa [getLineFormat](https://reference.aspose.com/slides/java/com.aspose.slides/shape/#getLineFormat--) per formattare la linea e impostare i suoi punti estremi in modo indipendente. In questo esempio, un piccolo ovale segna l'estremità sinistra e una lunga freccia triangolare punta verso destra. Il tratto color marrone è spesso 10 punti, con una striscia spessa tra due strisce sottili e uno schema puntinato‑tratteggiato ripetuto.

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

## **Confronta le larghezze delle punte di freccia**

[setWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setWidth-double-) imposta lo spessore della linea in punti. In ciascuna estremità, lo stile della punta determina la forma, la lunghezza ne imposta la dimensione lungo la linea e la larghezza ne imposta la dimensione trasversale. [setBeginArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setBeginArrowheadWidth-byte-) e [setEndArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setEndArrowheadWidth-byte-) accettano ciascuno una dimensione relativa predefinita proveniente da [LineArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` o `Wide`. Seleziona uno stile di punta visibile in ciascuna estremità che desideri formattare. Con `None`, l'impostazione della larghezza non ha alcun effetto visibile su quell'estremità.

Questo esempio disegna quattro linee di 6 punti con punte triangolari di lunghezza media. Solo le larghezze delle punte cambiano. L'ultima linea combina una punta iniziale stretta con una punta finale ampia.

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

Dall'alto verso il basso, PowerPoint mostra due punte strette, due punte medie, due punte larghe e una punta sinistra stretta accoppiata a una punta destra larga.

![Quattro linee orizzontali di uguale spessore con diverse larghezze di punte iniziali e finali](arrowhead-widths.png)

## **FAQ**

**Come posso fare in modo che una linea rimanga collegata alle forme quando si muovono?**

Usa un [Connector](https://reference.aspose.com/slides/java/com.aspose.slides/connector/) e [collega le sue estremità alle forme](/slides/it/java/connector/). Una linea semplice resta al suo posto quando le forme si muovono.

**Come posso leggere la formattazione della linea che PowerPoint visualizza quando una linea eredita le impostazioni del tema?**

Leggi le [proprietà effettive](/slides/it/java/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformateffectivedata/) fornisce le impostazioni del tratto risolte e [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ilinefillformateffectivedata/) fornisce le impostazioni di riempimento risolte.

**Posso impedire agli utenti di spostare o ridimensionare una linea?**

Sì. Usa [getAutoShapeLock](https://reference.aspose.com/slides/java/com.aspose.slides/autoshape/#getAutoShapeLock--) per [bloccare lo spostamento, il ridimensionamento o entrambi](/slides/it/java/applying-protection-to-presentation/).