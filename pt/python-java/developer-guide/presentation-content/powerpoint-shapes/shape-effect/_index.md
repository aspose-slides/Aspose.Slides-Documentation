---
title: Aplicar Efeitos de Forma em Apresentações Usando Python via Java
linktitle: Efeito de Forma
type: docs
weight: 30
url: /pt/python-java/shape-effect/
keywords:
- efeito de forma
- efeito de sombra
- efeito de reflexo
- efeito de brilho
- efeito de bordas suaves
- formato de efeito
- PowerPoint
- apresentação
- Python
- Java
- Aspose.Slides
description: "Transforme seus arquivos PPT e PPTX com efeitos de forma avançados usando Aspose.Slides para Python via Java—crie slides impressionantes e profissionais em segundos."
---
## **Introdução**

Embora os efeitos no PowerPoint possam ser usados para fazer uma forma se destacar, eles diferem de [preenchimentos](/slides/pt/python-java/shape-formatting/#gradient-fill) ou contornos. Usando efeitos do PowerPoint, você pode criar reflexos convincentes em uma forma, espalhar o brilho da forma, etc.

![Efeito de forma](shape-effect.png)

O PowerPoint fornece seis efeitos que podem ser aplicados a formas. Você pode aplicar um ou mais efeitos a uma forma.

Algumas combinações de efeitos ficam melhores que outras. Por esse motivo, o PowerPoint oferece opções em **Preset**. As opções de Preset são combinações de dois ou mais efeitos que se sabe que ficam bem. Dessa forma, ao selecionar um preset, você não precisará perder tempo testando ou combinando diferentes efeitos para encontrar uma boa combinação.

Aspose.Slides fornece propriedades e métodos na classe [EffectFormat](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/) que permitem aplicar os mesmos efeitos a formas em apresentações do PowerPoint.

## **Aplicar um Efeito de Sombra**

Aspose.Slides para Python via Java oferece suporte a sombras externas e internas para formas. Você pode personalizar a cor, direção, distância e raio de desfoque para corresponder ao design da sua apresentação.

### **Aplicar uma Sombra Externa**

Use uma sombra externa para fazer um cartão ou painel se destacar do fundo do slide. A sombra se estende além das bordas da forma, criando a impressão de que a forma está elevada acima do slide. Ajuste sua cor, direção, distância e raio de desfoque para combinar com a iluminação e o estilo do seu modelo.

Este código Python mostra como aplicar o [efeito de sombra externa](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getOuterShadowEffect) a um retângulo:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100)
    shape.getEffectFormat().enableOuterShadowEffect()
    shape.getEffectFormat().getOuterShadowEffect().getShadowColor().setColor(Color(169, 169, 169))
    shape.getEffectFormat().getOuterShadowEffect().setDistance(10)
    shape.getEffectFormat().getOuterShadowEffect().setDirection(45)

    presentation.save("shadow_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![Efeito de Sombra](shadow_effect.png)

#### **Controlar a Direção da Sombra Quando uma Forma Gira**

Por padrão, a sombra externa gira com a forma. Para fazer com que formas com rotações diferentes pareçam iluminadas da mesma direção, chame [setRotateShadowWithShape](https://reference.aspose.com/slides/python-java/aspose.slides/outershadow/#setRotateShadowWithShape) com `False` e use [setDirection](https://reference.aspose.com/slides/python-java/aspose.slides/outershadow/#setDirection) para dar às sombras a mesma direção.

O exemplo cria duas setas azuis com sombras cinzas deslocadas 42 pontos para a direita (0°). Em seguida duplica o slide e gira ambas as setas 90° no sentido horário.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    before = presentation.getSlides().get_Item(0)
    
    left = before.getShapes().addAutoShape(ShapeType.RightArrow, 55, 130, 110, 60)
    left.getFillFormat().setFillType(FillType.Solid)
    left.getFillFormat().getSolidFillColor().setColor(Color(70, 130, 180))
    left.getLineFormat().getFillFormat().setFillType(FillType.NoFill)

    left.getEffectFormat().enableOuterShadowEffect()
    shadow = left.getEffectFormat().getOuterShadowEffect()
    shadow.getShadowColor().setColor(Color.GRAY)
    shadow.setDirection(0)
    shadow.setDistance(42)
    shadow.setBlurRadius(0)
    shadow.setRotateShadowWithShape(True)

    right = before.getShapes().addClone(left)
    right.setX(395)
    right.getEffectFormat().getOuterShadowEffect().setRotateShadowWithShape(False)

    after = presentation.getSlides().addClone(before)
    for arrow in after.getShapes():
        arrow.setRotation(90)

    presentation.save("arrow_shadows.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

No segundo slide, a seta à esquerda projeta sua sombra para baixo, enquanto a seta à direita ainda projeta sua sombra para a direita. A direção configurada permanece 0° para ambas as sombras.

![Renderização do PowerPoint antes e depois de uma rotação de 90°. Ambas as sombras começam à direita. Após a rotação, a sombra move‑se abaixo da seta esquerda e permanece à direita da seta direita.](arrow-shadow-rotation.png)

### **Aplicar uma Sombra Interna**

Ao reproduzir a aparência visual de um modelo, use uma sombra interna para dar a um cartão ou painel uma aparência rebaixada. Uma sombra externa se estende fora da forma e faz com que ela pareça elevada, enquanto uma sombra interna sombreia o interior de suas bordas.

Chame [enableInnerShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enableInnerShadowEffect), depois configure a sombra retornada por [getInnerShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getInnerShadowEffect). Valores maiores de raio de desfoque produzem bordas mais suaves.

Este exemplo Python cria um cartão azul claro com uma sombra interna cinza escura e o salva como um arquivo PPTX. A direção da sombra é 225 graus, sua distância é 7 pontos e o raio de desfoque é 6 pontos:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 200, 100)
    shape.getFillFormat().setFillType(FillType.Solid)
    shape.getFillFormat().getSolidFillColor().setColor(Color(173, 216, 230))
    shape.getLineFormat().getFillFormat().setFillType(FillType.NoFill)

    shape.getEffectFormat().enableInnerShadowEffect()
    shadow = shape.getEffectFormat().getInnerShadowEffect()
    shadow.getShadowColor().setColor(Color(105, 105, 105))
    shadow.setDirection(225)
    shadow.setDistance(7)
    shadow.setBlurRadius(6)

    presentation.save("inner_shadow_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![Retângulo azul claro com sombra interna](inner_shadow_effect.png)

Para remover a sombra interna, chame [disableInnerShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disableInnerShadowEffect) no formato de efeito da forma.

### **Aplicar, Alterar e Remover uma Sombra Predefinida**

Chame [enablePresetShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enablePresetShadowEffect), então use [setPreset](https://reference.aspose.com/slides/python-java/aspose.slides/presetshadow/#setPreset) para selecionar um [PresetShadowType](https://reference.aspose.com/slides/python-java/aspose.slides/presetshadowtype/). Para trocar de estilo, altere o preset na mesma forma. Chame [disablePresetShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disablePresetShadowEffect) para remover a sombra mantendo o preenchimento e o contorno.

O exemplo clona o retângulo em cada etapa para que você possa comparar os quatro estados lado a lado em um slide. Ambas as sombras são deslocadas em 10 pontos. Uma direção de 225° coloca a primeira sombra acima e à esquerda do retângulo. Uma direção de 45° coloca a segunda sombra abaixo e à direita.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, PresetShadowType, SaveFormat, ShapeType, SlideSizeScaleType
from java.awt import Color

presentation = Presentation()
try:
    presentation.getSlideSize().setSize(800, 120, SlideSizeScaleType.DoNotScale)
    shapes = presentation.getSlides().get_Item(0).getShapes()

    shape = shapes.addAutoShape(ShapeType.Rectangle, 15, 30, 170, 60)
    shape.getFillFormat().setFillType(FillType.Solid)
    shape.getFillFormat().getSolidFillColor().setColor(Color(70, 130, 180))
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid)
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(Color(0, 0, 139))
    text_frame = shape.getTextFrame()
    text_frame.setText("No shadow")
    paragraph_format = text_frame.getParagraphs().get_Item(0).getParagraphFormat()
    paragraph_format.getDefaultPortionFormat().setFontHeight(14)
    shapes.addClone(shape)

    shape.setX(shape.getX() + 200)
    shape.getEffectFormat().enablePresetShadowEffect()
    shadow = shape.getEffectFormat().getPresetShadowEffect()
    shadow.setPreset(PresetShadowType.TopLeftDropShadow)
    shadow.setDistance(10)
    shadow.setDirection(225)
    text_frame.setText("TopLeftDropShadow")
    shapes.addClone(shape)

    shape.setX(shape.getX() + 200)
    shadow.setPreset(PresetShadowType.BottomRightDropShadow)
    shadow.setDirection(45)
    text_frame.setText("BottomRightDropShadow")
    shapes.addClone(shape)

    shape.setX(shape.getX() + 200)
    shape.getEffectFormat().disablePresetShadowEffect()
    text_frame.setText("No shadow")

    presentation.save("preset_shadows.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

| Original | Primeiro preset | Segundo preset | Após remoção |
| :---: | :---: | :---: | :---: |
| ![Sem sombra](preset_shadow_original.png) | ![TopLeftDropShadow](preset_shadow_top_left.png) | ![BottomRightDropShadow](preset_shadow_bottom_right.png) | ![Sem sombra após remoção](preset_shadow_removed.png) |

## **Aplicar um Efeito de Reflexo**

Para aplicar um efeito de reflexo no Aspose.Slides para Python via Java, você pode adicionar um reflexo semelhante a espelho nas formas, ajustando parâmetros como distância, transparência e tamanho. Esse efeito aprimora a estética das suas apresentações ao dar às formas uma aparência mais polida e sofisticada. É fácil de implementar com código simples, permitindo aplicação rápida em vários elementos para um design consistente.

Este código Python mostra como aplicar o [efeito de reflexo](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getReflectionEffect) a uma forma:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, RectangleAlignment, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100)
    shape.getEffectFormat().enableReflectionEffect()
    shape.getEffectFormat().getReflectionEffect().setRectangleAlign(RectangleAlignment.Bottom)
    shape.getEffectFormat().getReflectionEffect().setDirection(90)
    shape.getEffectFormat().getReflectionEffect().setDistance(40)
    shape.getEffectFormat().getReflectionEffect().setBlurRadius(2)

    presentation.save("reflection_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![Efeito de Reflexo](reflection_effect.png)

### **Controlar o Desbotamento da Reflexão**

[setStartPosAlpha](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setStartPosAlpha) e [setEndPosAlpha](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setEndPosAlpha) especificam **onde** o desbotamento começa e termina, como porcentagens da distância ao longo do gradiente. [setStartReflectionOpacity](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setStartReflectionOpacity) e [setEndReflectionOpacity](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setEndReflectionOpacity) especificam **quão opaca** a reflexão é nesses pontos. Por exemplo, com posições de 0% e 50% e opacidades de 80% e 0%, a reflexão começa com 80% de opacidade e torna‑se totalmente transparente na metade do gradiente.

[setDirection](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setDirection) define o ângulo em que a reflexão é deslocada da forma. [setFadeDirection](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setFadeDirection) define o ângulo ao longo do qual a opacidade muda. O exemplo coloca as cinco reflexões abaixo de seus retângulos e mantém sua escala, distância e desfoque idênticos.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, RectangleAlignment, SaveFormat, ShapeType, SlideSizeScaleType

presentation = Presentation()
try:
    presentation.getSlideSize().setSize(720, 200, SlideSizeScaleType.DoNotScale)
    slide = presentation.getSlides().get_Item(0)

    # Posição inicial (%), posição final (%), opacidade inicial (%), opacidade final (%), ângulo de desbotamento (graus).
    settings = [
        (0, 100, 80, 0, 90),
        (50, 100, 80, 0, 90),
        (0, 50, 80, 0, 90),
        (0, 100, 50, 25, 90),
        (0, 100, 80, 0, 0),
    ]

    for i, (start_pos, end_pos, start_opacity, end_opacity, fade_angle) in enumerate(settings):
        x = 16 + 144 * i
        shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, x, 48, 112, 62)
        shape.getEffectFormat().enableReflectionEffect()
        reflection = shape.getEffectFormat().getReflectionEffect()
        reflection.setRectangleAlign(RectangleAlignment.Bottom)
        reflection.setDirection(90)
        reflection.setDistance(6)
        reflection.setScaleHorizontal(100)
        reflection.setScaleVertical(-100)
        reflection.setBlurRadius(0)
        reflection.setStartPosAlpha(start_pos)
        reflection.setEndPosAlpha(end_pos)
        reflection.setStartReflectionOpacity(start_opacity)
        reflection.setEndReflectionOpacity(end_opacity)
        reflection.setFadeDirection(fade_angle)

    presentation.save("reflection_fade.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![Cinco retângulos rotulados em uma linha. As quatro primeiras reflexões desbotam para baixo e a última desbota para a direita.](reflection_fade.png)

A ilustração mostra as cinco configurações da esquerda para a direita.

- **Linha de base.** A opacidade diminui de 80% para 0% ao longo de toda a altura da reflexão.
- **Início mais tardio.** A metade superior permanece em 80% de opacidade. O desbotamento começa na metade.
- **Fim mais cedo.** A reflexão atinge 0% de opacidade na metade, deixando a metade inferior transparente.
- **Opacidades diferentes.** O desbotamento cobre toda a altura, começando com 50% de opacidade e terminando com 25%, de modo que a borda inferior permanece visível.
- **Desbotamento horizontal.** Compare o último retângulo com a linha de base à esquerda. Ambas as reflexões são deslocadas para baixo em 90°. Alterar o ângulo de desbotamento de 90° para 0° vira o gradiente para a direita.

## **Aplicar um Efeito de Brilho**

Para aplicar um efeito de brilho a uma forma no Aspose.Slides para Python via Java, você pode adicionar uma aura suave e luminosa ao redor das formas, ajustando propriedades como cor e tamanho. Esse efeito ajuda a fazer as formas se destacarem e adiciona um elemento visual atrativo à sua apresentação. É fácil de implementar com código mínimo, melhorando a aparência geral dos seus slides.

Este código Python mostra como aplicar o [efeito de brilho](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getGlowEffect) a uma forma:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100)
    shape.getEffectFormat().enableGlowEffect()
    shape.getEffectFormat().getGlowEffect().getColor().setColor(Color.MAGENTA)
    shape.getEffectFormat().getGlowEffect().setRadius(15)

    presentation.save("glow_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![Efeito de Brilho](glow_effect.png)

## **Aplicar um Efeito de Bordas Suaves**

Para aplicar um efeito de bordas suaves no Aspose.Slides para Python via Java, você pode criar uma transição lisa e desfocada ao redor das bordas de uma forma. Esse efeito confere um aspecto mais sutil e refinado, ideal para designs que requerem uma aparência delicada. Você pode ajustar facilmente parâmetros como raio para obter o efeito desejado em diversas formas da sua apresentação.

Este código Python mostra como aplicar o [efeito de bordas suaves](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getSoftEdgeEffect) a uma forma:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 150)
    shape.getEffectFormat().enableSoftEdgeEffect()
    shape.getEffectFormat().getSoftEdgeEffect().setRadius(8)

    presentation.save("soft_edges_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![Efeito de bordas suaves](soft_edges_effect.png)

## **Aplicar um Efeito de Desfoque**

Use desfoque na forma para suavizar o preenchimento e o contorno da forma enquanto mantém a forma editável. Chame [setBlurEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#setBlurEffect) no formato de efeito da forma. O raio é medido em pontos (1/72 polegada): use um valor não negativo, sendo que valores maiores produzem desfoque mais forte. Um raio de zero deixa a aparência inalterada.

A configuração [getGrow](https://reference.aspose.com/slides/python-java/aspose.slides/blur/#getGrow) controla os limites visíveis do efeito. Com `False`, o desfoque é recortado aos limites pintados originais, incluindo o contorno. Com `True`, o desfoque pode se estender além desses limites. Nenhuma das configurações altera a posição ou as dimensões da forma.

A comparação abaixo usa o mesmo preenchimento, contorno e dimensões da forma em todas as demonstrações. A linha superior usa `grow = False`; a linha inferior usa `grow = True`.

![Retângulo original comparado com raios de desfoque de 5 e 15 pontos, com crescimento desativado e ativado](shape_blur_comparison.png)

Este exemplo Python cria um retângulo laranja com contorno azul escuro, aplica um desfoque de 5 pontos e, em seguida, atualiza para um desfoque de 15 pontos chamando [setBlurEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#setBlurEffect) novamente. Ele salva ambos os estados desfocados, depois chama [disableBlurEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disableBlurEffect) e salva a forma sem desfoque.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 80, 160, 100)
    shape.getFillFormat().setFillType(FillType.Solid)
    shape.getFillFormat().getSolidFillColor().setColor(Color(255, 165, 0))
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid)
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(Color(0, 0, 139))
    shape.getLineFormat().setWidth(8)

    shape.getEffectFormat().setBlurEffect(5, False)
    presentation.save("shape_blur_5.pptx", SaveFormat.Pptx)

    shape.getEffectFormat().setBlurEffect(15, True)
    presentation.save("shape_blur_15.pptx", SaveFormat.Pptx)

    shape.getEffectFormat().disableBlurEffect()
    presentation.save("shape_blur_removed.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

O desfoque da forma afeta o preenchimento e o contorno juntos. Um efeito de bordas suaves desfoca as bordas da forma, enquanto o desfoque da sombra suaviza apenas a sombra. Efeitos de transformação de imagem operam no conteúdo da imagem; este exemplo aplica desfoque diretamente ao formato de efeito da forma sem converter a forma em imagem.

## **Aplicar uma Sobreposição de Preenchimento**

O método [getFillFormat](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getFillFormat) de uma forma retorna suas configurações de preenchimento base. Chame [enableFillOverlayEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enableFillOverlayEffect) para adicionar um segundo preenchimento. Use [getFillFormat](https://reference.aspose.com/slides/python-java/aspose.slides/filloverlay/#getFillFormat) na sobreposição retornada por [getFillOverlayEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getFillOverlayEffect) para definir a cor da sobreposição. Seu método [setBlend](https://reference.aspose.com/slides/python-java/aspose.slides/filloverlay/#setBlend) recebe um valor [FillBlendMode](https://reference.aspose.com/slides/python-java/aspose.slides/fillblendmode/) que controla como os dois preenchimentos se combinam.

O exemplo mantém o retângulo azul original para comparação. Aplica uma sobreposição sólida coral a uma cópia, depois altera apenas o modo de mesclagem na cópia seguinte. Na última cópia, [disableFillOverlayEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disableFillOverlayEffect) remove a sobreposição revelando o preenchimento base.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillBlendMode, FillType, Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    shapes = presentation.getSlides().get_Item(0).getShapes()

    original = shapes.addAutoShape(ShapeType.Rectangle, 10, 15, 140, 90)
    original.getFillFormat().setFillType(FillType.Solid)
    original.getFillFormat().getSolidFillColor().setColor(Color(80, 140, 200))
    original.getLineFormat().getFillFormat().setFillType(FillType.NoFill)

    multiply = shapes.addClone(original)
    multiply.setX(170)
    multiply.getEffectFormat().enableFillOverlayEffect()
    overlay = multiply.getEffectFormat().getFillOverlayEffect()
    overlay.getFillFormat().setFillType(FillType.Solid)
    overlay.getFillFormat().getSolidFillColor().setColor(Color(200, 100, 80))
    overlay.setBlend(FillBlendMode.Multiply)

    screen = shapes.addClone(multiply)
    screen.setX(330)
    screen.getEffectFormat().getFillOverlayEffect().setBlend(FillBlendMode.Screen)

    removed = shapes.addClone(multiply)
    removed.setX(490)
    removed.getEffectFormat().disableFillOverlayEffect()

    presentation.save("fill_overlay.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

No PowerPoint, `Multiply` escurece o retângulo azul e `Screen` clareia. Após a remoção da sobreposição, o último retângulo corresponde ao original.

![Quatro retângulos no PowerPoint, da esquerda para a direita: azul original, escurecido com Multiply, clareado com Screen e azul novamente após remover a sobreposição](fill_overlay_comparison.png)

## **FAQ**

**Posso aplicar vários efeitos à mesma forma?**

Sim, você pode combinar diferentes efeitos, como sombra, reflexo e brilho, em uma única forma para criar uma aparência mais dinâmica.

**A quais formas posso aplicar efeitos?**

É possível aplicar efeitos a diversas formas, incluindo autoshapes, gráficos, tabelas, imagens, objetos SmartArt, objetos OLE e mais.

**Posso aplicar efeitos a formas agrupadas?**

Sim, você pode aplicar efeitos a formas agrupadas. O efeito será aplicado a todo o grupo.