---
title: Zastosowanie efektów kształtów w prezentacjach przy użyciu Pythona
linktitle: Efekt kształtu
type: docs
weight: 30
url: /pl/python-net/shape-effect
keywords:
- efekt kształtu
- efekt cienia
- efekt odbicia
- efekt poświaty
- efekt miękkich krawędzi
- format efektu
- PowerPoint
- OpenDocument
- prezentacja
- Python
- Aspose.Slides
description: "Przekształć swoje pliki PPT, PPTX i ODP za pomocą zaawansowanych efektów kształtów korzystając z Aspose.Slides for Python — twórz efektowne, profesjonalne slajdy w kilka sekund."
---
## **Wstęp**

Podczas gdy efekty w programie PowerPoint mogą być użyte do wyróżnienia kształtu, różnią się od [wypełnień](/slides/pl/python-net/shape-formatting/#gradient-fill) lub konturów. Korzystając z efektów PowerPoint, możesz tworzyć przekonujące odbicia na kształcie, rozpraszać poświatę kształtu itp.

![Shape effect](shape-effect.png)

PowerPoint udostępnia sześć efektów, które można zastosować do kształtów. Możesz zastosować jeden lub więcej efektów do kształtu.

Niektóre kombinacje efektów wyglądają lepiej niż inne. Z tego powodu PowerPoint ma opcje w sekcji **Preset**. Opcje Preset to zasadniczo znana, estetycznie dobra kombinacja dwóch lub więcej efektów. Dzięki temu, wybierając preset, nie musisz marnować czasu na testowanie lub łączenie różnych efektów, aby znaleźć dobrą kombinację.

Aspose.Slides udostępnia właściwości i metody w klasie [EffectFormat](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/), które pozwalają zastosować te same efekty do kształtów w prezentacjach PowerPoint.

## **Zastosowanie efektu cienia**

Aspose.Slides for Python via .NET obsługuje cienie zewnętrzne i wewnętrzne dla kształtów. Możesz dostosować ich kolor, kierunek, odległość i promień rozmycia, aby pasowały do projektu Twojej prezentacji.

### **Zastosowanie cienia zewnętrznego**

Użyj cienia zewnętrznego, aby karta lub panel wyróżniały się na tle slajdu. Cień wykracza poza krawędzie kształtu, tworząc wrażenie, że kształt jest podniesiony nad slajd. Dostosuj jego kolor, kierunek, odległość i promień rozmycia, aby pasowały do oświetlenia i stylu Twojego szablonu.

Ten kod w Pythonie pokazuje, jak zastosować [efekt cienia zewnętrznego](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/outer_shadow_effect/) do prostokąta:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 100)
    shape.effect_format.enable_outer_shadow_effect()
    shape.effect_format.outer_shadow_effect.shadow_color.color = slides.Color.dark_gray
    shape.effect_format.outer_shadow_effect.distance = 10
    shape.effect_format.outer_shadow_effect.direction = 45

    presentation.save("shadow_effect.pptx", slides.export.SaveFormat.PPTX)
```

![Efekt cienia](shadow_effect.png)

#### **Kontrola kierunku cienia przy obrocie kształtu**

Domyślnie, [OuterShadow.rotate_shadow_with_shape](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/rotate_shadow_with_shape/) ma wartość `True`, więc cień obraca się razem z kształtem. Aby sprawić, że kształty o różnych obrotach będą oświetlone z tego samego kierunku, ustaw tę właściwość na `False` i nadaj ich cieniom ten sam [kierunek](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/direction/).

Przykład tworzy dwie strzałki z szarymi cieniami przesuniętymi o 42 punkty w prawo (`direction = 0`). Następnie duplikuje slajd i obraca obie strzałki o 90° zgodnie z ruchem wskazówek zegara.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    before = presentation.slides[0]

    left = before.shapes.add_auto_shape(slides.ShapeType.RIGHT_ARROW, 55, 130, 110, 60)
    left.fill_format.fill_type = slides.FillType.SOLID
    left.fill_format.solid_fill_color.color = slides.Color.steel_blue
    left.line_format.fill_format.fill_type = slides.FillType.NO_FILL

    left.effect_format.enable_outer_shadow_effect()
    shadow = left.effect_format.outer_shadow_effect
    shadow.shadow_color.color = slides.Color.gray
    shadow.direction = 0
    shadow.distance = 42
    shadow.blur_radius = 0
    shadow.rotate_shadow_with_shape = True

    right = before.shapes.add_clone(left)
    right.x = 395
    right.effect_format.outer_shadow_effect.rotate_shadow_with_shape = False

    after = presentation.slides.add_clone(before)
    for arrow in after.shapes:
        arrow.rotation = 90

    presentation.save("arrow_shadows.pptx", slides.export.SaveFormat.PPTX)
```

Na drugim slajdzie lewa strzałka rzuca cień w dół, podczas gdy prawa strzałka nadal rzuca cień w prawo. Skonfigurowany kierunek pozostaje 0° dla obu cieni.

![Renderowanie PowerPoint przed i po obrocie o 90°. Oba cienie zaczynają się po prawej stronie. Po obrocie cień przesuwa się pod lewą strzałkę i pozostaje po prawej stronie prawej strzałki.](arrow-shadow-rotation.png)

### **Zastosowanie cienia wewnętrznego**

Podczas odtwarzania wizualnego stylu szablonu użyj cienia wewnętrznego, aby nadać karcie lub panelowi wklęsły wygląd. Cień zewnętrzny rozciąga się poza kształt i sprawia, że wydaje się podniesiony, podczas gdy cień wewnętrzny przyciemnia wewnętrzną część krawędzi.

Wywołaj [enable_inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_inner_shadow_effect/), a następnie skonfiguruj [inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/inner_shadow_effect/). Większe wartości promienia rozmycia dają bardziej miękkie krawędzie.

Ten przykład w Pythonie tworzy jasno niebieską kartę z ciemnoszarym cieniem wewnętrznym i zapisuje ją jako plik PPTX:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 200, 100)
    shape.fill_format.fill_type = slides.FillType.SOLID
    shape.fill_format.solid_fill_color.color = slides.Color.light_blue
    shape.line_format.fill_format.fill_type = slides.FillType.NO_FILL

    shape.effect_format.enable_inner_shadow_effect()
    shadow = shape.effect_format.inner_shadow_effect
    shadow.shadow_color.color = slides.Color.dim_gray
    shadow.direction = 225
    shadow.distance = 7
    shadow.blur_radius = 6

    presentation.save("inner_shadow_effect.pptx", slides.export.SaveFormat.PPTX)
```

![Jasnoniebieski prostokąt z cieniem wewnętrznym](inner_shadow_effect.png)

Aby usunąć cień wewnętrzny, wywołaj [disable_inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_inner_shadow_effect/) na formacie efektów kształtu.

### **Zastosowanie, zmiana i usunięcie cienia Preset**

Wywołaj [enable_preset_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_preset_shadow_effect/) i ustaw właściwość [preset](https://reference.aspose.com/slides/python-net/aspose.slides.effects/presetshadow/preset/) cienia na wartość [PresetShadowType](https://reference.aspose.com/slides/python-net/aspose.slides/presetshadowtype/). Aby zmienić styl, zmień preset na tym samym kształcie. Wywołaj [disable_preset_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_preset_shadow_effect/) aby usunąć cień, zachowując wypełnienie i kontur.

Ten przykład pokazuje cztery etapy obok siebie na jednym slajdzie. Klonuje prostokąt przed każdą zmianą, abyś mógł porównać wyniki. Oba cienie są przesunięte o 10 punktów. Kierunek 225° umieszcza pierwszy cień powyżej i po lewej stronie prostokąta, a 45° umieszcza drugi poniżej i po prawej stronie.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    presentation.slide_size.set_size(800, 120, slides.SlideSizeScaleType.DO_NOT_SCALE)
    shapes = presentation.slides[0].shapes

    shape = shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 15, 30, 170, 60)
    shape.fill_format.fill_type = slides.FillType.SOLID
    shape.fill_format.solid_fill_color.color = slides.Color.steel_blue
    shape.line_format.fill_format.fill_type = slides.FillType.SOLID
    shape.line_format.fill_format.solid_fill_color.color = slides.Color.dark_blue
    shape.text_frame.text = "No shadow"
    shape.text_frame.paragraphs[0].paragraph_format.default_portion_format.font_height = 14
    shapes.add_clone(shape)

    shape.x += 200
    shape.effect_format.enable_preset_shadow_effect()
    shadow = shape.effect_format.preset_shadow_effect
    shadow.preset = slides.PresetShadowType.TOP_LEFT_DROP_SHADOW
    shadow.distance = 10
    shadow.direction = 225
    shape.text_frame.text = "TopLeftDropShadow"
    shapes.add_clone(shape)

    shape.x += 200
    shadow.preset = slides.PresetShadowType.BOTTOM_RIGHT_DROP_SHADOW
    shadow.direction = 45
    shape.text_frame.text = "BottomRightDropShadow"
    shapes.add_clone(shape)

    shape.x += 200
    shape.effect_format.disable_preset_shadow_effect()
    shape.text_frame.text = "No shadow"

    presentation.save("preset_shadows.pptx", slides.export.SaveFormat.PPTX)
```

| Oryginalny | Pierwszy preset | Drugi preset | Po usunięciu |
| :---: | :---: | :---: | :---: |
| ![No shadow](preset_shadow_original.png) | ![Top-left drop shadow](preset_shadow_top_left.png) | ![Bottom-right drop shadow](preset_shadow_bottom_right.png) | ![No shadow after removal](preset_shadow_removed.png) |

## **Zastosowanie efektu odbicia**

Aby zastosować efekt odbicia w Aspose.Slides for Python via .NET, możesz dodać lustrzane odbicie do kształtów, regulując parametry takie jak odległość, przejrzystość i rozmiar. Ten efekt podnosi estetykę Twoich prezentacji, nadając kształtom bardziej wyrafinowany i dopracowany wygląd. Jest łatwy do wdrożenia przy użyciu prostego kodu, umożliwiając szybkie zastosowanie na wielu elementach dla spójnego projektu.

Ten kod w Pythonie pokazuje, jak zastosować [efekt odbicia](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/reflection_effect/) do kształtu:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 100)
    shape.effect_format.enable_reflection_effect()
    shape.effect_format.reflection_effect.rectangle_align = slides.RectangleAlignment.BOTTOM
    shape.effect_format.reflection_effect.direction = 90
    shape.effect_format.reflection_effect.distance = 40
    shape.effect_format.reflection_effect.blur_radius = 2

    presentation.save("reflection_effect.pptx", slides.export.SaveFormat.PPTX)
```

![Efekt odbicia](reflection_effect.png)

### **Kontrola zaniku odbicia**

[start_pos_alpha](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/start_pos_alpha/) i [end_pos_alpha](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/end_pos_alpha/) określają **gdzie** zaczyna się i kończy zanikanie, jako procent odległości wzdłuż gradientu. [start_reflection_opacity](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/start_reflection_opacity/) i [end_reflection_opacity](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/end_reflection_opacity/) określają **jak nieprzezroczyste** jest odbicie w tych pozycjach. Na przykład, przy pozycjach 0% i 50% oraz nieprzezroczystościach 80% i 0%, odbicie zaczyna się z nieprzezroczystością 80% i staje się całkowicie przezroczyste w połowie gradientu.

[direction](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/direction/) ustawia kąt, pod jakim odbicie jest przesunięte od kształtu. [fade_direction](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/fade_direction/) ustawia kąt, wzdłuż którego zmienia się nieprzezroczystość. W przykładzie wszystkie pięć odbić znajduje się pod ich prostokątami i mają identyczną skalę, odległość i rozmycie.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    presentation.slide_size.set_size(720, 200, slides.SlideSizeScaleType.DO_NOT_SCALE)
    slide = presentation.slides[0]

    settings = [
        (0, 100, 80, 0, 90),
        (50, 100, 80, 0, 90),
        (0, 50, 80, 0, 90),
        (0, 100, 50, 25, 90),
        (0, 100, 80, 0, 0),
    ]

    for i, (start_pos, end_pos, start_opacity, end_opacity, fade_angle) in enumerate(settings):
        x = 16 + 144 * i
        shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, x, 48, 112, 62)
        shape.effect_format.enable_reflection_effect()
        reflection = shape.effect_format.reflection_effect
        reflection.rectangle_align = slides.RectangleAlignment.BOTTOM
        reflection.direction = 90
        reflection.distance = 6
        reflection.scale_horizontal = 100
        reflection.scale_vertical = -100
        reflection.blur_radius = 0
        reflection.start_pos_alpha = start_pos
        reflection.end_pos_alpha = end_pos
        reflection.start_reflection_opacity = start_opacity
        reflection.end_reflection_opacity = end_opacity
        reflection.fade_direction = fade_angle

    presentation.save("reflection_fade.pptx", slides.export.SaveFormat.PPTX)
```

![Pięć oznaczonych prostokątów w jednym rzędzie. Pierwsze cztery odbicia zanika w dół, a ostatnie w prawo.](reflection_fade.png)

- **Podstawowy.** Nieprzezroczystość zmniejsza się z 80% do 0% na pełnej wysokości odbicia.
- **Późniejszy początek.** Górna połowa utrzymuje 80% nieprzezroczystość. Zanikanie zaczyna się w połowie wysokości.
- **Wcześniejsze zakończenie.** Odbicie osiąga 0% nieprzezroczystość w połowie wysokości, pozostawiając dolną połowę przezroczystą.
- **Różne nieprzezroczystości.** Zanikanie rozciąga się na pełną wysokość, zaczynając od 50% nieprzezroczystości i kończąc na 25%, tak że dolna krawędź pozostaje widoczna.
- **Poziome zanikanie.** Porównaj ostatni prostokąt z podstawowym po lewej. Oba odbicia są przesunięte w dół pod kątem 90°. Zmiana kąta zaniku z 90° na 0° powoduje, że gradient skierowany jest w prawo.

## **Zastosowanie efektu poświaty**

Aby zastosować efekt poświaty do kształtu w Aspose.Slides for Python via .NET, możesz dodać miękką, świetlistą aurę wokół kształtów, regulując właściwości takie jak kolor i rozmiar. Ten efekt pomaga wyróżnić kształty i dodaje atrakcyjny, przyciągający uwagę element wizualny do Twojej prezentacji. Jest łatwy do wdrożenia przy minimalnym kodzie, podnosząc ogólny wygląd slajdów.

Ten kod w Pythonie pokazuje, jak zastosować [efekt poświaty](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/glow_effect/) do kształtu:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 100)
    shape.effect_format.enable_glow_effect()
    shape.effect_format.glow_effect.color.color = slides.Color.magenta
    shape.effect_format.glow_effect.radius = 15

    presentation.save("glow_effect.pptx", slides.export.SaveFormat.PPTX)
```

![Efekt poświaty](glow_effect.png)

## **Zastosowanie efektu miękkich krawędzi**

Aby zastosować efekt miękkich krawędzi w Aspose.Slides for Python via .NET, możesz stworzyć płynne, rozmyte przejście wokół krawędzi kształtu. Ten efekt dodaje subtelniejszy i bardziej wyrafinowany wygląd, idealny dla projektów wymagających delikatnego, łagodniejszego wykończenia. Możesz łatwo dostosować parametry takie jak promień, aby uzyskać pożądany efekt w różnych kształtach w prezentacji.

Ten kod w Pythonie pokazuje, jak zastosować [efekt miękkich krawędzi](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/soft_edge_effect/) do kształtu:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 150)
    shape.effect_format.enable_soft_edge_effect()
    shape.effect_format.soft_edge_effect.radius = 8

    presentation.save("soft_edges_effect.pptx", slides.export.SaveFormat.PPTX)
```

![Efekt miękkich krawędzi](soft_edges_effect.png)

## **Zastosowanie efektu rozmycia**

Użyj rozmycia kształtu, aby zmiękczyć wypełnienie i kontur kształtu, jednocześnie zachowując możliwość edycji. Wywołaj [set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/) na formacie efektów kształtu. Promień mierzy się w punktach (1/72 cala): użyj nieujemnej wartości, przy czym większe wartości dają silniejsze rozmycie. Promień równy zero nie zmienia wyglądu.

Ustawienie [grow](https://reference.aspose.com/slides/python-net/aspose.slides.effects/blur/grow/) kontroluje widoczne granice efektu. Przy `False` rozmycie jest przycinane do oryginalnych pomalowanych granic, włącznie z konturem. Przy `True` rozmycie może wykraczać poza te granice. Żadne z ustawień nie zmienia pozycji ani wymiarów kształtu.

Poniższe porównanie używa tego samego wypełnienia, konturu i wymiarów kształtu w całym przykładzie. Górny rząd używa `grow = False`; dolny rząd używa `grow = True`.

![Oryginalny prostokąt porównany z promieniami rozmycia 5 i 15 punktów, przy wyłączonym i włączonym grow](shape_blur_comparison.png)

Ten przykład w Pythonie tworzy pomarańczowy prostokąt z ciemnoniebieskim konturem, stosuje rozmycie o promieniu 5 punktów, a następnie aktualizuje je do 15 punktów, wywołując ponownie [set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/). Zapisuje oba stany rozmycia, potem wywołuje [disable_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_blur_effect/) i zapisuje kształt bez rozmycia.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 80, 160, 100)
    shape.fill_format.fill_type = slides.FillType.SOLID
    shape.fill_format.solid_fill_color.color = slides.Color.orange
    shape.line_format.fill_format.fill_type = slides.FillType.SOLID
    shape.line_format.fill_format.solid_fill_color.color = slides.Color.dark_blue
    shape.line_format.width = 8

    shape.effect_format.set_blur_effect(5, False)
    presentation.save("shape_blur_5.pptx", slides.export.SaveFormat.PPTX)

    shape.effect_format.set_blur_effect(15, True)
    presentation.save("shape_blur_15.pptx", slides.export.SaveFormat.PPTX)

    shape.effect_format.disable_blur_effect()
    presentation.save("shape_blur_removed.pptx", slides.export.SaveFormat.PPTX)
```

Rozmycie kształtu wpływa jednocześnie na wypełnienie i kontur. Efekt miękkich krawędzi przyciemnia krawędzie kształtu, podczas gdy rozmycie cienia zmiękcza tylko cień. Efekty przekształcenia obrazu działają na zawartość obrazu; ten przykład stosuje rozmycie bezpośrednio do formatu efektu kształtu, bez konwertowania go na obraz.

## **Zastosowanie nakładki wypełnienia**

Pole [fill_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/fill_format/) kształtu definiuje jego podstawowe wypełnienie. Wywołaj [enable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_fill_overlay_effect/), aby dodać drugie wypełnienie. Użyj [fill_format](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/fill_format/) z [fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/fill_overlay_effect/), aby ustawić kolor nakładki. Jego właściwość [blend](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/blend/) przyjmuje wartość [FillBlendMode](https://reference.aspose.com/slides/python-net/aspose.slides/fillblendmode/), która kontroluje sposób łączenia obu wypełnień.

Przykład zachowuje oryginalny niebieski prostokąt do porównania. Nakłada stałą koralową nakładkę na kopię, następnie zmienia tylko tryb mieszania na kolejnej kopii. W ostatniej kopii, [disable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_fill_overlay_effect/) usuwa nakładkę, odsłaniając podstawowe wypełnienie.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    shapes = presentation.slides[0].shapes

    original = shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 15, 140, 90)
    original.fill_format.fill_type = slides.FillType.SOLID
    original.fill_format.solid_fill_color.color = slides.Color.from_argb(80, 140, 200)
    original.line_format.fill_format.fill_type = slides.FillType.NO_FILL

    multiply = shapes.add_clone(original)
    multiply.x = 170
    multiply.effect_format.enable_fill_overlay_effect()
    overlay = multiply.effect_format.fill_overlay_effect
    overlay.fill_format.fill_type = slides.FillType.SOLID
    overlay.fill_format.solid_fill_color.color = slides.Color.from_argb(200, 100, 80)
    overlay.blend = slides.FillBlendMode.MULTIPLY

    screen = shapes.add_clone(multiply)
    screen.x = 330
    screen.effect_format.fill_overlay_effect.blend = slides.FillBlendMode.SCREEN

    removed = shapes.add_clone(multiply)
    removed.x = 490
    removed.effect_format.disable_fill_overlay_effect()

    presentation.save("fill_overlay.pptx", slides.export.SaveFormat.PPTX)
```

W programie PowerPoint, `MULTIPLY` przyciemnia niebieski prostokąt, a `SCREEN` rozjaśnia go. Po usunięciu nakładki ostatni prostokąt jest taki sam jak oryginalny.

![Cztery prostokąty w PowerPoint, od lewej do prawej: oryginalny niebieski, przyciemniony przy użyciu Multiply, rozjaśniony przy użyciu Screen oraz ponownie niebieski po usunięciu nakładki](fill_overlay_comparison.png)

## **FAQ**

**Czy mogę zastosować wiele efektów do tego samego kształtu?**

Tak, możesz łączyć różne efekty, takie jak cień, odbicie i poświata, na pojedynczym kształcie, aby uzyskać bardziej dynamiczny wygląd.

**Jakie kształty mogę poddać efektom?**

Możesz stosować efekty do różnych kształtów, w tym autokształtów, wykresów, tabel, obrazów, obiektów SmartArt, obiektów OLE i innych.

**Czy mogę zastosować efekty do grupowanych kształtów?**

Tak, możesz stosować efekty do grupowanych kształtów. Efekt zostanie zastosowany do całej grupy.