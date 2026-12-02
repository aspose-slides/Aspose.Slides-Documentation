---
title: Adicionar formas de linha a apresentações em PHP
linktitle: Linha
type: docs
weight: 50
url: /pt/php-java/line/
aliases:
  - /pt/php-java/Line/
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
- PHP
- Aspose.Slides
description: "Adicionar linhas horizontais e setas aos slides do PowerPoint em PHP com Aspose.Slides for PHP via Java. Personalize a largura da linha, padrões de traço, cores e pontas de seta."
---
## **Visão geral**

Aspose.Slides for PHP via Java permite desenhar linhas em slides do PowerPoint e formatá‑las em PHP. Os exemplos abaixo usam a mesma linha horizontal para mostrar como sua posição e comprimento são definidos e como seu traço e pontas de seta alteram sua aparência.

## **Criar uma Linha Simples**

Use [addAutoShape](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addAutoShape) com [ShapeType::Line](https://reference.aspose.com/slides/php-java/aspose.slides/shapetype/#Line) para desenhar uma linha no primeiro slide. A linha inicia 50 pontos da borda esquerda e 150 pontos do topo. Uma largura de 300 pontos e altura zero fazem com que ela se estenda horizontalmente para a direita.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $slide->getShapes()->addAutoShape(ShapeType::Line, 50, 150, 300, 0);

    $presentation->save("PlainLine.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Criar uma Linha em Forma de Seta**

Use [getLineFormat](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getLineFormat) para estilizar a linha e definir seus pontos finais independentemente. Neste exemplo, uma oval curta marca a extremidade esquerda e uma ponta de seta triangular longa aponta para a direita. O traço marrom tem 10 pontos de largura, com uma faixa espessa entre duas faixas finas e um padrão pontilhado‑traçado repetido.

```php
use aspose\slides\FillType;
use aspose\slides\LineArrowheadLength;
use aspose\slides\LineArrowheadStyle;
use aspose\slides\LineDashStyle;
use aspose\slides\LineStyle;
use aspose\slides\Presentation;
use aspose\slides\PresetColor;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $arrow = $slide->getShapes()->addAutoShape(ShapeType::Line, 50, 150, 300, 0);
    $lineFormat = $arrow->getLineFormat();

    $lineFormat->setStyle(LineStyle::ThickBetweenThin);
    $lineFormat->setWidth(10);
    $lineFormat->setDashStyle(LineDashStyle::DashDot);
    $lineFormat->getFillFormat()->setFillType(FillType::Solid);
    $lineFormat->getFillFormat()->getSolidFillColor()->setPresetColor(PresetColor::Maroon);

    $lineFormat->setBeginArrowheadStyle(LineArrowheadStyle::Oval);
    $lineFormat->setBeginArrowheadLength(LineArrowheadLength::Short);
    $lineFormat->setEndArrowheadStyle(LineArrowheadStyle::Triangle);
    $lineFormat->setEndArrowheadLength(LineArrowheadLength::Long);

    $presentation->save("ArrowLine.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Comparar Larguras das Pontas de Seta**

[setWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setWidth) define a espessura da linha em pontos. Em cada extremidade, o estilo da ponta de seta determina a forma, o comprimento define seu tamanho ao longo da linha, e a largura define seu tamanho transversal. [setBeginArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setBeginArrowheadWidth) e [setEndArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setEndArrowheadWidth) recebem cada um um tamanho relativo predefinido de [LineArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` ou `Wide`. Selecione um estilo de ponta de seta visível em cada extremidade que deseja formatar. Com `None`, a configuração de largura não tem efeito visível naquela extremidade.

Este exemplo desenha quatro linhas de 6 pontos com pontas de seta triangulares de comprimento médio. Apenas as larguras das pontas de seta são alteradas. A última linha combina uma ponta de seta inicial estreita com uma ponta de seta final larga.

```php
use aspose\slides\LineArrowheadLength;
use aspose\slides\LineArrowheadStyle;
use aspose\slides\LineArrowheadWidth;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $narrow = LineArrowheadWidth::Narrow;
    $medium = LineArrowheadWidth::Medium;
    $wide = LineArrowheadWidth::Wide;
    $widths = [[$narrow, $narrow], [$medium, $medium], [$wide, $wide], [$narrow, $wide]];

    $y = 60;
    foreach ($widths as $pair) {
        $line = $slide->getShapes()->addAutoShape(ShapeType::Line, 50, $y, 300, 0);
        $format = $line->getLineFormat();
        $format->setWidth(6);
        $format->setBeginArrowheadStyle(LineArrowheadStyle::Triangle);
        $format->setEndArrowheadStyle(LineArrowheadStyle::Triangle);
        $format->setBeginArrowheadLength(LineArrowheadLength::Medium);
        $format->setEndArrowheadLength(LineArrowheadLength::Medium);
        $format->setBeginArrowheadWidth($pair[0]);
        $format->setEndArrowheadWidth($pair[1]);
        $y += 50;
    }

    $presentation->save("ArrowheadWidths.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

De cima para baixo, o PowerPoint exibe duas pontas de seta estreitas, duas pontas de seta medianas, duas pontas de seta largas e uma ponta de seta esquerda estreita combinada com uma ponta de seta direita larga.

![Quatro linhas horizontais de espessura igual com larguras diferentes de pontas de seta de início e fim](arrowhead-widths.png)

## **FAQ**

**Como posso fazer uma linha permanecer anexada a formas quando elas se movem?**

Use a [Connector](https://reference.aspose.com/slides/php-java/aspose.slides/connector/) e [anexe seus pontos finais às formas](/slides/pt/php-java/connector/). Uma linha simples permanece no lugar quando as formas se movem.

**Como posso ler a formatação da linha que o PowerPoint exibe quando uma linha herda configurações de tema?**

Leia as [propriedades efetivas](/slides/pt/php-java/shape-effective-properties/). Chame [getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#getEffective) no formato da linha para ler as configurações de traço resolvidas, em seguida leia seu formato de preenchimento para as configurações de preenchimento resolvidas.

**Posso impedir que os usuários movam ou redimensionem uma linha?**

Sim. Use [getAutoShapeLock](https://reference.aspose.com/slides/php-java/aspose.slides/autoshape/#getAutoShapeLock) para [bloquear movimento, redimensionamento ou ambos](/slides/pt/php-java/applying-protection-to-presentation/).