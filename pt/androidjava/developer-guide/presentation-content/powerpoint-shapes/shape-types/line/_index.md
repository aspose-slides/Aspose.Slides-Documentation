---
title: "Adicionar formas de linha a apresentações no Android"
linktitle: "Linha"
type: docs
weight: 50
url: /pt/androidjava/line/
aliases:
  - /pt/androidjava/Line/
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
- Android
- Java
- Aspose.Slides
description: "Adicionar linhas horizontais e setas aos slides do PowerPoint no Android com Aspose.Slides para Android via Java. Personalize a largura da linha, padrões de traço, cores e pontas de seta."
---
## **Visão geral**

O Aspose.Slides for Android via Java permite desenhar linhas em slides do PowerPoint e formatá‑las em Java. Os exemplos abaixo usam a mesma linha horizontal para mostrar como sua posição e comprimento são definidos e como seu traço e pontas de seta alteram sua aparência.

## **Criar uma linha simples**

Use [addAutoShape](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addAutoShape-int-float-float-float-float-) com [ShapeType.Line](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shapetype/#Line) para desenhar uma linha no primeiro slide. A linha começa 50 pontos da borda esquerda e 150 pontos do topo. Uma largura de 300 pontos e uma altura zero fazem com que se estenda horizontalmente para a direita.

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

## **Criar uma linha em forma de seta**

Use [getLineFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shape/#getLineFormat--) para estilizar a linha e definir seus pontos de extremidade de forma independente. Neste exemplo, um oval curto marca a extremidade esquerda e uma longa ponta de seta triangular aponta para a direita. O traço marrom tem 10 pontos de espessura, com uma faixa espessa entre duas faixas finas e um padrão repetido de traço‑ponto.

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

## **Comparar larguras das pontas de seta**

[setWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setWidth-double-) define a espessura da linha em pontos. Em cada extremidade, o estilo da ponta de seta determina a forma, o comprimento define seu tamanho ao longo da linha e a largura define seu tamanho transversal à linha. [setBeginArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setBeginArrowheadWidth-byte-) e [setEndArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setEndArrowheadWidth-byte-) recebem um tamanho relativo pré‑definido de [LineArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` ou `Wide`. Selecione um estilo de ponta de seta visível em cada extremidade que deseja formatar. Com `None`, a configuração de largura não tem efeito visível nessa extremidade.

Este exemplo desenha quatro linhas de 6 pontos com pontas de seta triangulares de comprimento médio. Apenas as larguras das pontas de seta mudam. A última linha combina uma ponta de seta inicial estreita com uma ponta de seta final larga.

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

De cima para baixo, o PowerPoint mostra duas pontas de seta estreitas, duas pontas de seta médias, duas pontas de seta largas e uma ponta de seta esquerda estreita combinada com uma ponta de seta direita larga.

![Quatro linhas horizontais de espessura igual com diferentes larguras de pontas de seta de início e fim](arrowhead-widths.png)

## **Perguntas frequentes**

**Como posso fazer uma linha permanecer anexada às formas quando elas se movem?**

Use um [Connector](https://reference.aspose.com/slides/androidjava/com.aspose.slides/connector/) e [anexe seus pontos de extremidade às formas](/slides/pt/androidjava/connector/). Uma linha simples permanece no lugar quando as formas se movem.

**Como posso ler a formatação da linha que o PowerPoint exibe quando uma linha herda as configurações de tema?**

Leia as [propriedades efetivas](/slides/pt/androidjava/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformateffectivedata/) fornece as configurações de traço resolvidas, e [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilinefillformateffectivedata/) fornece as configurações de preenchimento resolvidas.

**Posso impedir que os usuários movam ou redimensionem uma linha?**

Sim. Use [getAutoShapeLock](https://reference.aspose.com/slides/androidjava/com.aspose.slides/autoshape/#getAutoShapeLock--) para [bloquear movimento, redimensionamento ou ambos](/slides/pt/androidjava/applying-protection-to-presentation/).