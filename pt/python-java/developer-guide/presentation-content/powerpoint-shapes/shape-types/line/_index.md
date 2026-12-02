---
title: Adicionar Formas de Linha a Apresentações em Python via Java
linktitle: Linha
type: docs
weight: 50
url: /pt/python-java/line/
keywords:
- linha
- criar linha
- adicionar linha
- linha simples
- configurar linha
- personalizar linha
- estilo de traço
- ponta de seta
- PowerPoint
- apresentação
- Python
- Aspose.Slides
description: "Adicione linhas horizontais e setas aos slides do PowerPoint em Python com Aspose.Slides for Python via Java. Personalize a largura da linha, padrões de traço, cores e pontas de seta."
---
## **Visão geral**

Aspose.Slides for Python via Java permite desenhar linhas em slides do PowerPoint e formatá‑las em Python. Os exemplos abaixo usam a mesma linha horizontal para mostrar como sua posição e comprimento são definidos e como seu traço e pontas de seta alteram sua aparência.

## **Criar uma Linha Simples**

Use [addAutoShape](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addAutoShape) com [ShapeType.Line](https://reference.aspose.com/slides/python-java/aspose.slides/shapetype/#Line) para desenhar uma linha no primeiro slide. A linha começa a 50 pontos da borda esquerda e a 150 pontos do topo. Uma largura de 300 pontos e altura zero fazem com que ela se estenda horizontalmente para a direita.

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

## **Criar uma Linha em Forma de Setas**

Use [getLineFormat](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getLineFormat) para estilizar a linha e definir seus pontos finais de forma independente. Neste exemplo, um oval curto marca a extremidade esquerda e uma ponta de seta triangular longa aponta para a direita. O traço marrom tem 10 pontos de espessura, com uma faixa grossa entre duas faixas finas e um padrão de traço‑ponto repetido.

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

## **Comparar Larguras das Pontas de Setas**

[setWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setWidth) define a espessura da linha em pontos. Em cada extremidade, o estilo da ponta da seta determina a forma, o comprimento define seu tamanho ao longo da linha e a largura define seu tamanho transversal. [setBeginArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setBeginArrowheadWidth) e [setEndArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setEndArrowheadWidth) aceitam um tamanho relativo pré‑definido de [LineArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` ou `Wide`. Selecione um estilo de ponta de seta visível em cada extremidade que você deseja formatar. Com `None`, a configuração de largura não tem efeito visível naquela extremidade.

Este exemplo desenha quatro linhas de 6 pontos com pontas de seta triangulares de comprimento médio. Apenas as larguras das pontas de seta mudam. A última linha combina uma ponta de seta inicial estreita com uma ponta de seta final larga.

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

De cima para baixo, o PowerPoint mostra duas pontas de seta estreitas, duas pontas de seta médias, duas pontas de seta largas e uma ponta de seta esquerda estreita emparelhada com uma ponta de seta direita larga.

![Quatro linhas horizontais de espessura igual com diferentes larguras de pontas de seta no início e no fim](arrowhead-widths.png)

## **Perguntas frequentes**

**Como posso fazer uma linha permanecer anexada às formas quando elas se movem?**

Use um [Connector](https://reference.aspose.com/slides/python-java/aspose.slides/connector/) e [attach its endpoints to the shapes](/slides/pt/python-java/connector/). Uma linha simples permanece no lugar quando as formas se movem.

**Como posso ler a formatação da linha que o PowerPoint exibe quando uma linha herda as configurações de tema?**

Leia as [effective properties](/slides/pt/python-java/shape-effective-properties/). [LineFormat.getEffective](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#getEffective) retorna as configurações de traço resolvidas, incluindo as configurações de preenchimento efetivo.

**Posso impedir que os usuários movam ou redimensionem uma linha?**

Sim. Use [getAutoShapeLock](https://reference.aspose.com/slides/python-java/aspose.slides/autoshape/#getAutoShapeLock) para [lock movement, resizing, or both](/slides/pt/python-java/applying-protection-to-presentation/).