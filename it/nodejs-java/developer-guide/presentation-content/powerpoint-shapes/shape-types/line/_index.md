---
title: Aggiungi forme di linea alle presentazioni in JavaScript
linktitle: Linea
type: docs
weight: 50
url: /it/nodejs-java/line/
keywords:
- linea
- creare linea
- aggiungere linea
- linea semplice
- configurare linea
- personalizzare linea
- stile tratteggiato
- punta della freccia
- PowerPoint
- presentazione
- Node.js
- JavaScript
- Aspose.Slides
description: "Aggiungi linee orizzontali e frecce alle diapositive PowerPoint in JavaScript con Aspose.Slides per Node.js via Java. Personalizza spessore della linea, modelli di tratteggio, colori e punte delle frecce."
---
## **Panoramica**

Aspose.Slides for Node.js via Java ti consente di disegnare linee nelle diapositive PowerPoint e formattarle in JavaScript. Gli esempi seguenti utilizzano la stessa linea orizzontale per mostrare come impostare la sua posizione e lunghezza e come il tratto e le punte delle frecce ne modificano l'aspetto.

## **Crea una linea semplice**

Usa [addAutoShape](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addAutoShape) con [ShapeType.Line](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapetype/#Line) per disegnare una linea nella prima diapositiva. La linea inizia a 50 punti dal margine sinistro e a 150 punti dall'alto. Una larghezza di 300 punti e un'altezza pari a zero la fanno estendere orizzontalmente verso destra.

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

## **Crea una linea a forma di freccia**

Usa [getLineFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getLineFormat) per formattare la linea e impostare i suoi estremi in modo indipendente. In questo esempio, un piccolo ovale segna l'estremità sinistra e una lunga freccia triangolare punta verso destra. Il tratto color marrone è spesso 10 punti, con una striscia spessa tra due strisce sottili e un motivo trattino-punto ripetuto.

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

## **Confronta le larghezze delle punte delle frecce**

[setWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setWidth) imposta lo spessore della linea in punti. Ad ogni estremità, lo stile della punta della freccia determina la forma, la lunghezza ne definisce la dimensione lungo la linea e la larghezza ne definisce la dimensione trasversale. [setBeginArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setBeginArrowheadWidth) e [setEndArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setEndArrowheadWidth) accettano ciascuno una dimensione relativa predefinita da [LineArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` o `Wide`. Seleziona uno stile di punta di freccia visibile a ciascuna estremità che desideri formattare. Con `None`, l'impostazione della larghezza non ha alcun effetto visibile su quell'estremità.

Questo esempio disegna quattro linee da 6 punti con punte triangolari di lunghezza medio. Solo le larghezze delle punte cambiano. L'ultima linea combina una punta iniziale stretta con una punta finale larga.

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

Dall'alto verso il basso, PowerPoint mostra due punte strette, due punte medie, due punte larghe e una punta sinistra stretta accoppiata a una punta destra larga.

![Quattro linee orizzontali di uguale spessore con diverse larghezze delle punte iniziali e finali](arrowhead-widths.png)

## **FAQ**

**Come posso fare in modo che una linea rimanga collegata alle forme quando queste si spostano?**

Usa un [Connector](https://reference.aspose.com/slides/nodejs-java/aspose.slides/connector/) e [collega le sue estremità alle forme](/slides/it/nodejs-java/connector/). Una linea semplice rimane al suo posto quando le forme si spostano.

**Come posso leggere la formattazione della linea che PowerPoint mostra quando una linea eredita le impostazioni del tema?**

Leggi le [proprietà effettive](/slides/it/nodejs-java/shape-effective-properties/). [LineFormatEffectiveData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#getEffective) ti fornisce le impostazioni del tratto risolte, e `LineFillFormatEffectiveData` ti fornisce le impostazioni di riempimento risolte.

**Posso impedire agli utenti di spostare o ridimensionare una linea?**

Sì. Usa [getAutoShapeLock](https://reference.aspose.com/slides/nodejs-java/aspose.slides/autoshape/#getAutoShapeLock) per [bloccare lo spostamento, il ridimensionamento o entrambi](/slides/it/nodejs-java/applying-protection-to-presentation/).