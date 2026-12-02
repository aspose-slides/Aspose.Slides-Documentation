---
title: Adicionar Formas de Linha a Apresentações em JavaScript
linktitle: Linha
type: docs
weight: 50
url: /pt/nodejs-java/line/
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
- Node.js
- JavaScript
- Aspose.Slides
description: "Adicione linhas horizontais e setas aos slides do PowerPoint em JavaScript com Aspose.Slides para Node.js via Java. Personalize a largura da linha, padrões de traço, cores e pontas de seta."
---
## **Visão geral**

Aspose.Slides for Node.js via Java permite desenhar linhas em slides do PowerPoint e formatá‑las em JavaScript. Os exemplos abaixo usam a mesma linha horizontal para mostrar como sua posição e comprimento são definidos e como seu traço e pontas de seta alteram sua aparência.

## **Criar uma linha simples**

Use [addAutoShape](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addAutoShape) com [ShapeType.Line](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapetype/#Line) para desenhar uma linha no primeiro slide. A linha começa 50 pontos da borda esquerda e 150 pontos do topo. Uma largura de 300 pontos e altura zero fazem com que ela se estenda horizontalmente para a direita.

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

## **Criar uma linha em forma de seta**

Use [getLineFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getLineFormat) para estilizar a linha e definir seus pontos finais independentemente. Neste exemplo, um oval curto marca a extremidade esquerda e uma longa ponta de seta triangular aponta para a direita. O traço marrom tem 10 pontos de espessura, com uma faixa grossa entre duas faixas finas e um padrão de traço‑ponto repetido.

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

## **Comparar larguras das pontas de seta**

[setWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setWidth) define a espessura da linha em pontos. Em cada extremidade, o estilo da ponta de seta determina a forma, o comprimento define seu tamanho ao longo da linha, e a largura define seu tamanho transversal à linha. [setBeginArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setBeginArrowheadWidth) e [setEndArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setEndArrowheadWidth) aceitam um tamanho relativo predefinido de [LineArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` ou `Wide`. Selecione um estilo de ponta de seta visível em cada extremidade que deseja formatar. Com `None`, a configuração de largura não tem efeito visível naquela extremidade.

Este exemplo desenha quatro linhas de 6 pontos com pontas de seta triangulares de comprimento médio. Apenas as larguras das pontas de seta mudam. A última linha combina uma ponta de seta inicial estreita com uma ponta de seta final larga.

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

De cima para baixo, o PowerPoint mostra duas pontas de seta estreitas, duas pontas de seta médias, duas pontas de seta largas e uma ponta de seta esquerda estreita emparelhada com uma ponta de seta direita larga.

![Four horizontal lines of equal thickness with different starting and ending arrowhead widths](arrowhead-widths.png)

## **FAQ**

**Como posso fazer com que uma linha fique anexada a formas quando elas são movidas?**

Use um [Connector](https://reference.aspose.com/slides/nodejs-java/aspose.slides/connector/) e [anexar seus pontos finais às formas](/slides/pt/nodejs-java/connector/). Uma linha simples permanece no lugar quando as formas se movem.

**Como posso ler a formatação da linha que o PowerPoint exibe quando uma linha herda as configurações de tema?**

Leia as [propriedades efetivas](/slides/pt/nodejs-java/shape-effective-properties/). [LineFormatEffectiveData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#getEffective) fornece as configurações de traço resolvidas, e `LineFillFormatEffectiveData` fornece as configurações de preenchimento resolvidas.

**Posso impedir que usuários movam ou redimensionem uma linha?**

Sim. Use [getAutoShapeLock](https://reference.aspose.com/slides/nodejs-java/aspose.slides/autoshape/#getAutoShapeLock) para [bloquear movimento, redimensionamento ou ambos](/slides/pt/nodejs-java/applying-protection-to-presentation/).