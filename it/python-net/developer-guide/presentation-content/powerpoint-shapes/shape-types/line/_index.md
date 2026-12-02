---
title: Aggiungi forme di linea alle presentazioni in Python
linktitle: Linea
type: docs
weight: 50
url: /it/python-net/line/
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
- Python
- Aspose.Slides
description: "Aggiungi linee orizzontali e frecce alle diapositive PowerPoint in Python con Aspose.Slides for Python via .NET. Personalizza larghezza della linea, modelli di tratteggio, colori e punte di freccia."
---
## **Panoramica**

Aspose.Slides for Python via .NET ti consente di disegnare linee su diapositive PowerPoint e formattarle in Python. Gli esempi seguenti usano la stessa linea orizzontale per mostrare come impostare la posizione e la lunghezza e come il tratto e le punte cambiano l'aspetto.

## **Crea una Linea Semplice**

Usa [add_auto_shape](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_auto_shape/) con [ShapeType.LINE](https://reference.aspose.com/slides/python-net/aspose.slides/shapetype/) per disegnare una linea nella prima diapositiva. La linea inizia a 50 punti dal bordo sinistro e a 150 punti dall'alto. Una larghezza di 300 punti e un'altezza pari a zero la fanno estendere orizzontalmente verso destra.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, 150, 300, 0)

    presentation.save("PlainLine.pptx", slides.export.SaveFormat.PPTX)
```

## **Crea una Linea a Forma di Freccia**

Usa [line_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/line_format/) per formattare la linea e impostare i suoi estremi in modo indipendente. In questo esempio, un piccolo ovale segna l'estremità sinistra e una lunga freccia triangolare punta a destra. Il tratto color marrone è largo 10 punti, con una striscia spessa tra due strisce sottili e un motivo tratto-punto ripetuto.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    arrow = slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, 150, 300, 0)
    line_format = arrow.line_format

    line_format.style = slides.LineStyle.THICK_BETWEEN_THIN
    line_format.width = 10
    line_format.dash_style = slides.LineDashStyle.DASH_DOT
    line_format.fill_format.fill_type = slides.FillType.SOLID
    line_format.fill_format.solid_fill_color.color = "Maroon"

    line_format.begin_arrowhead_style = slides.LineArrowheadStyle.OVAL
    line_format.begin_arrowhead_length = slides.LineArrowheadLength.SHORT
    line_format.end_arrowhead_style = slides.LineArrowheadStyle.TRIANGLE
    line_format.end_arrowhead_length = slides.LineArrowheadLength.LONG

    presentation.save("ArrowLine.pptx", slides.export.SaveFormat.PPTX)
```

## **Confronta le Larghezze delle Punte delle Frecce**

[width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/width/) imposta lo spessore della linea in punti. Ad ogni estremità, lo stile della punta della freccia determina la forma, la lunghezza definisce la sua dimensione lungo la linea e la larghezza definisce la sua dimensione trasversale. [begin_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/begin_arrowhead_width/) e [end_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/end_arrowhead_width/) prendono ciascuno una dimensione relativa predefinita da [LineArrowheadWidth](https://reference.aspose.com/slides/python-net/aspose.slides/linearrowheadwidth/): `NARROW`, `MEDIUM` o `WIDE`. Seleziona uno stile di punta della freccia visibile a ciascuna estremità che desideri formattare. Con `NONE`, l'impostazione della larghezza non ha effetto visibile su quell'estremità.

Questo esempio disegna quattro linee da 6 punti con punte triangolari di lunghezza media. Solo le larghezze delle punte cambiano. L'ultima linea combina una punta iniziale stretta con una punta finale larga.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    narrow = slides.LineArrowheadWidth.NARROW
    medium = slides.LineArrowheadWidth.MEDIUM
    wide = slides.LineArrowheadWidth.WIDE
    widths = [(narrow, narrow), (medium, medium), (wide, wide), (narrow, wide)]

    y = 60
    for start_width, end_width in widths:
        line = slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, y, 300, 0)
        line_format = line.line_format
        line_format.width = 6
        line_format.begin_arrowhead_style = line_format.end_arrowhead_style = slides.LineArrowheadStyle.TRIANGLE
        line_format.begin_arrowhead_length = line_format.end_arrowhead_length = slides.LineArrowheadLength.MEDIUM
        line_format.begin_arrowhead_width = start_width
        line_format.end_arrowhead_width = end_width
        y += 50

    presentation.save("ArrowheadWidths.pptx", slides.export.SaveFormat.PPTX)
```

Dall'alto verso il basso, PowerPoint mostra due punte strette, due punte medie, due punte larghe e una punta sinistra stretta accoppiata a una punta destra larga.

![Quattro linee orizzontali di uguale spessore con diverse larghezze di punte iniziali e finali](arrowhead-widths.png)

## **FAQ**

**Come posso fare in modo che una linea rimanga collegata alle forme quando si spostano?**

Usa un [Connector](https://reference.aspose.com/slides/python-net/aspose.slides/connector/) e [collega le sue estremità alle forme](/slides/it/python-net/connector/). Una linea semplice rimane al suo posto quando le forme si spostano.

**Come posso leggere la formattazione della linea che PowerPoint visualizza quando una linea eredita le impostazioni del tema?**

Leggi le [proprietà effettive](/slides/it/python-net/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilineformateffectivedata/) fornisce le impostazioni di tratto risolte, e [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilinefillformateffectivedata/) fornisce le impostazioni di riempimento risolte.

**Posso impedire agli utenti di spostare o ridimensionare una linea?**

Sì. Usa [auto_shape_lock](https://reference.aspose.com/slides/python-net/aspose.slides/autoshape/auto_shape_lock/) per [bloccare lo spostamento, il ridimensionamento o entrambi](/slides/it/python-net/applying-protection-to-presentation/).