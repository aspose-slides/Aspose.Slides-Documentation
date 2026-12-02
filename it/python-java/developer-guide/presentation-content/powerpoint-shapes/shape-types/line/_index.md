---
title: Aggiungi forme di linea alle presentazioni in Python via Java
linktitle: Linea
type: docs
weight: 50
url: /it/python-java/line/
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
description: "Aggiungi linee orizzontali e frecce alle diapositive PowerPoint in Python con Aspose.Slides per Python via Java. Personalizza larghezza della linea, pattern di tratteggio, colori e punte di freccia."
---
## **Panoramica**

Aspose.Slides for Python via Java ti consente di disegnare linee sulle diapositive PowerPoint e di formattarle in Python. Gli esempi seguenti utilizzano la stessa linea orizzontale per mostrare come viene impostata la sua posizione e lunghezza e come il suo tratto e le punte delle frecce ne cambiano l'aspetto.

## **Crea una linea semplice**

Usa [addAutoShape](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addAutoShape) con [ShapeType.Line](https://reference.aspose.com/slides/python-java/aspose.slides/shapetype/#Line) per disegnare una linea sulla prima diapositiva. La linea inizia a 50 punti dal bordo sinistro e a 150 punti dall'alto. Una larghezza di 300 punti e un'altezza pari a zero la fanno estendere orizzontalmente verso destra.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0)

    presentation.save("PlainLine.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **Crea una linea a forma di freccia**

Usa [getLineFormat](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getLineFormat) per formattare la linea e impostare i suoi estremi indipendentemente. In questo esempio, un piccolo ovale segna l'estremità sinistra e una lunga freccia triangolare punta verso destra. Il tratto color marrone è largo 10 punti, con una striscia spessa tra due strisce sottili e un pattern tratto-punto ripetuto.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, LineArrowheadLength, LineArrowheadStyle, LineDashStyle, LineStyle, Presentation, PresetColor, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    arrow = slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0)
    line_format = arrow.getLineFormat()

    line_format.setStyle(LineStyle.ThickBetweenThin)
    line_format.setWidth(10)
    line_format.setDashStyle(LineDashStyle.DashDot)
    line_format.getFillFormat().setFillType(FillType.Solid)
    line_format.getFillFormat().getSolidFillColor().setPresetColor(PresetColor.Maroon)

    line_format.setBeginArrowheadStyle(LineArrowheadStyle.Oval)
    line_format.setBeginArrowheadLength(LineArrowheadLength.Short)
    line_format.setEndArrowheadStyle(LineArrowheadStyle.Triangle)
    line_format.setEndArrowheadLength(LineArrowheadLength.Long)

    presentation.save("ArrowLine.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **Confronta le larghezze delle punte delle frecce**

[setWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setWidth) imposta lo spessore della linea in punti. In ogni estremità, lo stile della freccia determina la forma, la lunghezza ne definisce la dimensione lungo la linea e la larghezza ne definisce la dimensione trasversalmente alla linea. [setBeginArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setBeginArrowheadWidth) e [setEndArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setEndArrowheadWidth) accettano ciascuno una dimensione relativa predefinita da [LineArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` o `Wide`. Seleziona uno stile di freccia visibile per ciascuna estremità che desideri formattare. Con `None`, l'impostazione della larghezza non ha alcun effetto visibile in quella estremità.

Questo esempio disegna quattro linee da 6 punti con punte di freccia triangolari di lunghezza media. Solo le larghezze delle punte cambiano. L'ultima linea combina una punta di partenza stretta con una punta finale larga.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import LineArrowheadLength, LineArrowheadStyle, LineArrowheadWidth, Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    narrow = LineArrowheadWidth.Narrow
    medium = LineArrowheadWidth.Medium
    wide = LineArrowheadWidth.Wide
    widths = [(narrow, narrow), (medium, medium), (wide, wide), (narrow, wide)]

    y = 60
    for begin_width, end_width in widths:
        line = slide.getShapes().addAutoShape(ShapeType.Line, 50, y, 300, 0)
        line_format = line.getLineFormat()
        line_format.setWidth(6)
        line_format.setBeginArrowheadStyle(LineArrowheadStyle.Triangle)
        line_format.setEndArrowheadStyle(LineArrowheadStyle.Triangle)
        line_format.setBeginArrowheadLength(LineArrowheadLength.Medium)
        line_format.setEndArrowheadLength(LineArrowheadLength.Medium)
        line_format.setBeginArrowheadWidth(begin_width)
        line_format.setEndArrowheadWidth(end_width)
        y += 50

    presentation.save("ArrowheadWidths.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

Dall'alto verso il basso, PowerPoint mostra due punte strette, due punte medie, due punte larghe e una punta sinistra stretta accoppiata con una punta destra larga.

![Quattro linee orizzontali di spessore uguale con diverse larghezze delle punte iniziali e finali](arrowhead-widths.png)

## **Domande frequenti**

**Come posso fare in modo che una linea rimanga collegata alle forme quando si spostano?**

Usa un [Connector](https://reference.aspose.com/slides/python-java/aspose.slides/connector/) e [collega le sue estremità alle forme](/slides/it/python-java/connector/). Una linea semplice rimane al suo posto quando le forme si spostano.

**Come posso leggere la formattazione della linea che PowerPoint mostra quando una linea eredita le impostazioni del tema?**

Leggi le [proprietà effettive](/slides/it/python-java/shape-effective-properties/). [LineFormat.getEffective](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#getEffective) restituisce le impostazioni di tratto risolte, incluse le impostazioni di riempimento effettive.

**Posso impedire agli utenti di spostare o ridimensionare una linea?**

Sì. Usa [getAutoShapeLock](https://reference.aspose.com/slides/python-java/aspose.slides/autoshape/#getAutoShapeLock) per [blocca spostamento, ridimensionamento o entrambi](/slides/it/python-java/applying-protection-to-presentation/).