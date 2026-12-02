---
title: "Adicionar formas de linha a apresentações em Python"
linktitle: "Linha"
type: docs
weight: 50
url: /pt/python-net/line/
keywords:
- "linha"
- "criar linha"
- "adicionar linha"
- "linha simples"
- "configurar linha"
- "personalizar linha"
- "estilo de traço"
- "ponta de seta"
- "PowerPoint"
- "apresentação"
- "Python"
- "Aspose.Slides"
description: "Adicionar linhas horizontais e setas aos slides do PowerPoint em Python com Aspose.Slides for Python via .NET. Personalize a largura da linha, padrões de traço, cores e pontas de seta."
---
## **Visão geral**

Aspose.Slides for Python via .NET permite desenhar linhas em slides do PowerPoint e formatá‑las em Python. Os exemplos abaixo usam a mesma linha horizontal para mostrar como sua posição e comprimento são definidos e como seu traço e pontas de seta alteram sua aparência.

## **Criar uma Linha Simples**

Use [add_auto_shape](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_auto_shape/) com [ShapeType.LINE](https://reference.aspose.com/slides/python-net/aspose.slides/shapetype/) para desenhar uma linha no primeiro slide. A linha começa a 50 pontos da borda esquerda e 150 pontos do topo. Uma largura de 300 pontos e altura zero fazem com que ela se estenda horizontalmente para a direita.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, 150, 300, 0)

    presentation.save("PlainLine.pptx", slides.export.SaveFormat.PPTX)
```

## **Criar uma Linha com Seta**

Use [line_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/line_format/) para estilizar a linha e definir seus pontos finais de forma independente. Neste exemplo, um oval curto marca a extremidade esquerda e uma longa seta triangular aponta para a direita. O traço bordô tem 10 pontos de largura, com uma faixa espessa entre duas faixas finas e um padrão pontilhado‑tracejado repetido.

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

## **Comparar Larguras das Pontas de Seta**

[width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/width/) define a espessura da linha em pontos. Em cada extremidade, o estilo da ponta de seta determina a forma, o comprimento define seu tamanho ao longo da linha, e a largura define seu tamanho transversal à linha. [begin_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/begin_arrowhead_width/) e [end_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/end_arrowhead_width/) cada um aceita um tamanho relativo predefinido de [LineArrowheadWidth](https://reference.aspose.com/slides/python-net/aspose.slides/linearrowheadwidth/): `NARROW`, `MEDIUM` ou `WIDE`. Selecione um estilo de ponta de seta visível em cada extremidade que você deseja formatar. Com `NONE`, a configuração de largura não tem efeito visível naquela extremidade.

Este exemplo desenha quatro linhas de 6 pontos com pontas de seta triangulares de comprimento médio. Apenas as larguras das pontas de seta mudam. A última linha combina uma ponta de seta inicial estreita com uma ponta de seta final larga.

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

De cima para baixo, o PowerPoint mostra duas pontas de seta estreitas, duas pontas de seta médias, duas pontas de seta largas e uma ponta de seta estreita à esquerda combinada com uma ponta de seta larga à direita.

![Quatro linhas horizontais de espessura igual com diferentes larguras de pontas de seta iniciais e finais](arrowhead-widths.png)

## **Perguntas Frequentes**

**Como posso fazer uma linha permanecer anexada às formas quando elas se movem?**

Use um [Connector](https://reference.aspose.com/slides/python-net/aspose.slides/connector/) e [attach its endpoints to the shapes](/slides/pt/python-net/connector/). Uma linha simples permanece no lugar quando as formas se movem.

**Como posso ler a formatação da linha que o PowerPoint exibe quando uma linha herda as configurações de tema?**

Leia as [propriedades efetivas](/slides/pt/python-net/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilineformateffectivedata/) fornece as configurações de traço resolvidas, e [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilinefillformateffectivedata/) fornece as configurações de preenchimento resolvidas.

**Posso impedir que os usuários movam ou redimensionem uma linha?**

Sim. Use [auto_shape_lock](https://reference.aspose.com/slides/python-net/aspose.slides/autoshape/auto_shape_lock/) para [lock movement, resizing, or both](/slides/pt/python-net/applying-protection-to-presentation/).