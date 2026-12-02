---
title: Adicionar formas de linha a apresentações em .NET
linktitle: Linha
type: docs
weight: 50
url: /pt/net/line/
aliases:
  - /pt/net/Line/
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
- .NET
- C#
- Aspose.Slides
description: "Adicione linhas horizontais e setas aos slides do PowerPoint em C# com Aspose.Slides para .NET. Personalize a largura da linha, padrões de traço, cores e pontas de seta."
---
## **Visão geral**

Aspose.Slides for .NET permite desenhar linhas em slides do PowerPoint e formatá‑las em C#. Os exemplos abaixo usam a mesma linha horizontal para mostrar como sua posição e comprimento são definidos e como seu traço e pontas de seta alteram sua aparência.

## **Criar uma linha simples**

Use [AddAutoShape](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addautoshape/) com [ShapeType.Line](https://reference.aspose.com/slides/net/aspose.slides/shapetype/) para desenhar uma linha no primeiro slide. A linha começa 50 pontos a partir da borda esquerda e 150 pontos a partir do topo. Uma largura de 300 pontos e uma altura zero fazem com que ela se estenda horizontalmente para a direita.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

slide.Shapes.AddAutoShape(ShapeType.Line, 50, 150, 300, 0);

presentation.Save("PlainLine.pptx", SaveFormat.Pptx);
```

## **Criar uma linha em forma de seta**

Use [LineFormat](https://reference.aspose.com/slides/net/aspose.slides/shape/lineformat/) para estilizar a linha e definir seus pontos finais independentemente. Neste exemplo, um oval curto marca a extremidade esquerda e uma ponta de seta triangular longa aponta para a direita. O traço marrom tem 10 pontos de espessura, com uma faixa grossa entre duas faixas finas e um padrão pontilhado‑tracejado repetido.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var arrow = slide.Shapes.AddAutoShape(ShapeType.Line, 50, 150, 300, 0);
var lineFormat = arrow.LineFormat;

lineFormat.Style = LineStyle.ThickBetweenThin;
lineFormat.Width = 10;
lineFormat.DashStyle = LineDashStyle.DashDot;
lineFormat.FillFormat.FillType = FillType.Solid;
lineFormat.FillFormat.SolidFillColor.Color = Color.Maroon;

lineFormat.BeginArrowheadStyle = LineArrowheadStyle.Oval;
lineFormat.BeginArrowheadLength = LineArrowheadLength.Short;
lineFormat.EndArrowheadStyle = LineArrowheadStyle.Triangle;
lineFormat.EndArrowheadLength = LineArrowheadLength.Long;

presentation.Save("ArrowLine.pptx", SaveFormat.Pptx);
```

## **Comparar larguras das pontas de seta**

[Width](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/width/) define a espessura da linha em pontos. Em cada extremidade, o estilo da ponta de seta determina a forma, o comprimento define seu tamanho ao longo da linha e a largura define seu tamanho transversal à linha. [BeginArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/beginarrowheadwidth/) e [EndArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/endarrowheadwidth/) recebem um tamanho relativo predefinido de [LineArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` ou `Wide`. Selecione um estilo de ponta de seta visível em cada extremidade que deseja formatar. Com `None`, a configuração de largura não tem efeito visível nessa extremidade.

Este exemplo desenha quatro linhas de 6 pontos com pontas de seta triangulares de comprimento médio. Apenas as larguras das pontas de seta mudam. A última linha combina uma ponta de seta inicial estreita com uma ponta de seta final larga.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var narrow = LineArrowheadWidth.Narrow;
var medium = LineArrowheadWidth.Medium;
var wide = LineArrowheadWidth.Wide;
var widths = new[] { (narrow, narrow), (medium, medium), (wide, wide), (narrow, wide) };

var y = 60;
foreach (var (startWidth, endWidth) in widths)
{
    var line = slide.Shapes.AddAutoShape(ShapeType.Line, 50, y, 300, 0);
    var format = line.LineFormat;
    format.Width = 6;
    format.BeginArrowheadStyle = format.EndArrowheadStyle = LineArrowheadStyle.Triangle;
    format.BeginArrowheadLength = format.EndArrowheadLength = LineArrowheadLength.Medium;
    format.BeginArrowheadWidth = startWidth;
    format.EndArrowheadWidth = endWidth;
    y += 50;
}

presentation.Save("ArrowheadWidths.pptx", SaveFormat.Pptx);
```

De cima para baixo, o PowerPoint mostra duas pontas de seta estreitas, duas pontas de seta médias, duas pontas de seta largas e uma ponta de seta esquerda estreita emparelhada com uma ponta de seta direita larga.

![Quatro linhas horizontais de espessura igual com larguras de pontas de seta diferentes no início e no fim](arrowhead-widths.png)

## **Perguntas frequentes**

**Como posso fazer com que uma linha permaneça anexada a formas quando elas se movem?**  
Use um [Connector](https://reference.aspose.com/slides/net/aspose.slides/connector/) e [anexe seus pontos finais às formas](/slides/pt/net/connector/). Uma linha simples permanece no lugar quando as formas se movem.

**Como posso ler a formatação da linha que o PowerPoint exibe quando uma linha herda as configurações de tema?**  
Leia as [propriedades efetivas](/slides/pt/net/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilineformateffectivedata/) fornece as configurações de traço resolvidas, e [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilinefillformateffectivedata/) fornece as configurações de preenchimento resolvidas.

**Posso impedir que os usuários movam ou redimensionem uma linha?**  
Sim. Use [AutoShapeLock](https://reference.aspose.com/slides/net/aspose.slides/autoshape/autoshapelock/) para [bloquear movimento, redimensionamento ou ambos](/slides/pt/net/applying-protection-to-presentation/).