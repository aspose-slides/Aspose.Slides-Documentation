---
title: Shape-Effekte in Präsentationen mit Python anwenden
linktitle: Shape-Effekt
type: docs
weight: 30
url: /de/python-net/shape-effect
keywords:
- Formeffekt
- Schatteneffekt
- Reflexionseffekt
- Leuchteffekt
- Weiche-Kanten-Effekt
- Effektformat
- PowerPoint
- OpenDocument
- Präsentation
- Python
- Aspose.Slides
description: "Transformieren Sie Ihre PPT-, PPTX- und ODP-Dateien mit erweiterten Formeffekten mithilfe von Aspose.Slides für Python — erstellen Sie in Sekunden eindrucksvolle, professionelle Folien."
---
## **Einleitung**

Während Effekte in PowerPoint dazu verwendet werden können, eine Form hervorzuheben, unterscheiden sie sich von [Füllungen](/slides/de/python-net/shape-formatting/#gradient-fill) oder Konturen. Mit PowerPoint‑Effekten können Sie überzeugende Reflexionen auf einer Form erzeugen, den Schein einer Form verbreiten usw.

![Formeffekt](shape-effect.png)

PowerPoint bietet sechs Effekte, die auf Formen angewendet werden können. Sie können einen oder mehrere Effekte auf eine Form anwenden.

Einige Kombinationen von Effekten sehen besser aus als andere. Aus diesem Grund verfügt PowerPoint über Optionen unter **Preset**. Die Preset‑Optionen sind im Wesentlichen eine bewährte Kombination aus zwei oder mehr Effekten. So müssen Sie bei Auswahl eines Presets nicht mehr Zeit damit verbringen, verschiedene Effekte zu testen oder zu kombinieren, um eine gute Kombination zu finden.

Aspose.Slides stellt Eigenschaften und Methoden in der Klasse [EffectFormat](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/) bereit, mit denen Sie dieselben Effekte auf Formen in PowerPoint‑Präsentationen anwenden können.

## **Schatteneffekt anwenden**

Aspose.Slides für Python via .NET unterstützt äußere und innere Schatten für Formen. Sie können deren Farbe, Richtung, Abstand und Unschärferadius an das Design Ihrer Präsentation anpassen.

### **Äußeren Schatten anwenden**

Verwenden Sie einen äußeren Schatten, um eine Karte oder ein Panel gegenüber dem Folienhintergrund hervorzuheben. Der Schatten erstreckt sich über die Kanten der Form hinaus und erzeugt den Eindruck, dass die Form über der Folie schwebt. Passen Sie Farbe, Richtung, Abstand und Unschärferadius an die Beleuchtung und das Styling Ihrer Vorlage an.

Dieser Python‑Code zeigt, wie der [outer shadow effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/outer_shadow_effect/) auf ein Rechteck angewendet wird:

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

![Schatteneindruck](shadow_effect.png)

#### **Steuerung der Schattenrichtung bei Rotation einer Form**

Standardmäßig ist [OuterShadow.rotate_shadow_with_shape](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/rotate_shadow_with_shape/) `True`, sodass sich der Schatten mit der Form dreht. Damit Formen mit unterschiedlichen Rotationen aus derselben Richtung beleuchtet erscheinen, setzen Sie diese Eigenschaft auf `False` und geben ihren Schatten dieselbe [direction](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/direction/) vor.

Das Beispiel erzeugt zwei Pfeile mit grauen Schatten, die um 42 Punkte nach rechts versetzt sind (`direction = 0`). Anschließend wird die Folie dupliziert und beide Pfeile um 90° im Uhrzeigersinn gedreht.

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

Auf der zweiten Folie wirft der linke Pfeil seinen Schatten nach unten, während der rechte Pfeil seinen Schatten weiterhin nach rechts wirft. Die konfigurierte Richtung bleibt für beide Schatten bei 0°.

![PowerPoint‑Darstellung vor und nach einer 90°‑Drehung. Beide Schatten starten rechts. Nach der Drehung befindet sich der Schatten unter dem linken Pfeil und bleibt rechts vom rechten Pfeil.](arrow-shadow-rotation.png)

### **Inneren Schatten anwenden**

Wenn Sie das visuelle Styling einer Vorlage reproduzieren, verwenden Sie einen inneren Schatten, um einer Karte oder einem Panel ein vertieftes Aussehen zu verleihen. Ein äußerer Schatten erstreckt sich außerhalb der Form und lässt sie erhöht erscheinen, während ein innerer Schatten die Innenseite ihrer Kanten abdunkelt.

Rufen Sie [enable_inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_inner_shadow_effect/) auf und konfigurieren Sie anschließend [inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/inner_shadow_effect/). Größere Unschärferadius‑Werte erzeugen weichere Kanten.

Dieses Python‑Beispiel erzeugt eine hellblaue Karte mit einem dunkelgrauen inneren Schatten und speichert sie als PPTX‑Datei:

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

![Hellblaues Rechteck mit innerem Schatten](inner_shadow_effect.png)

Um den inneren Schatten zu entfernen, rufen Sie [disable_inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_inner_shadow_effect/) im EffectFormat der Form auf.

### **Voreingestellten Schatten anwenden, ändern und entfernen**

Rufen Sie [enable_preset_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_preset_shadow_effect/) auf und setzen Sie die [preset](https://reference.aspose.com/slides/python-net/aspose.slides.effects/presetshadow/preset/)‑Eigenschaft des Schattens auf einen Wert des [PresetShadowType](https://reference.aspose.com/slides/python-net/aspose.slides/presetshadowtype/). Um den Stil zu wechseln, ändern Sie das Preset derselben Form. Mit [disable_preset_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_preset_shadow_effect/) entfernen Sie den Schatten, während Füllung und Kontur erhalten bleiben.

Dieses Beispiel zeigt vier Stufen nebeneinander auf einer Folie. Vor jeder Änderung wird das Rechteck dupliziert, sodass Sie die Ergebnisse vergleichen können. Beide Schatten sind um 10 Punkte versetzt. Eine Richtung von 225° positioniert den ersten Schatten oben links vom Rechteck, und 45° positioniert den zweiten Schatten unten rechts.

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

| Original | Erster Preset | Zweiter Preset | Nach Entfernung |
| :---: | :---: | :---: | :---: |
| ![Kein Schatten](preset_shadow_original.png) | ![Oben‑links‑Schatten](preset_shadow_top_left.png) | ![Unten‑rechts‑Schatten](preset_shadow_bottom_right.png) | ![Kein Schatten nach Entfernung](preset_shadow_removed.png) |

## **Reflexionseffekt anwenden**

Um in Aspose.Slides für Python via .NET einen Reflexionseffekt hinzuzufügen, können Sie Formen einen spiegelartigen Reflexionseffekt verleihen und Parameter wie Abstand, Transparenz und Größe anpassen. Dieser Effekt verbessert das ästhetische Erscheinungsbild Ihrer Präsentationen, indem er Formen ein gehobenes und anspruchsvolles Aussehen verleiht. Die Implementierung erfolgt mit einfachem Code und ermöglicht eine schnelle Anwendung auf mehrere Elemente für ein konsistentes Design.

Dieser Python‑Code zeigt, wie der [reflection effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/reflection_effect/) auf eine Form angewendet wird:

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

![Reflexionseffekt](reflection_effect.png)

### **Steuerung des Reflexions‑Fades**

[start_pos_alpha](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/start_pos_alpha/) und [end_pos_alpha](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/end_pos_alpha/) geben an, **wo** der Fade beginnt und endet, als Prozentsatz des Abstandes entlang des Farbverlaufs. [start_reflection_opacity](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/start_reflection_opacity/) und [end_reflection_opacity](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/end_reflection_opacity/) geben an, **wie undurchsichtig** die Reflexion an diesen Positionen ist. Beispiel: Bei Positionen von 0 % und 50 % sowie Opazitäten von 80 % und 0 % startet die Reflexion bei 80 % Opazität und wird zur Hälfte des Verlaufs vollständig transparent.

[direction](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/direction/) legt den Winkel fest, in dem die Reflexion von der Form versetzt ist. [fade_direction](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/fade_direction/) legt den Winkel fest, entlang dessen sich die Opazität ändert. Das Beispiel positioniert alle fünf Reflexionen unter ihren Rechtecken und lässt Maßstab, Abstand und Unschärfe identisch.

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

![Fünf beschriftete Rechtecke in einer Reihe. Die ersten vier Reflexionen verblassen nach unten, die letzte verblasst nach rechts.](reflection_fade.png)

Die Abbildung zeigt die fünf Einstellungen von links nach rechts.

- **Baseline.** Die Opazität nimmt über die gesamte Höhe der Reflexion von 80 % auf 0 % ab.
- **Later start.** Die obere Hälfte bleibt bei 80 % Opazität. Der Fade beginnt zur Hälfte nach unten.
- **Earlier end.** Die Reflexion erreicht in der Mitte 0 % Opazität, sodass die untere Hälfte transparent bleibt.
- **Different opacities.** Der Fade erstreckt sich über die gesamte Höhe, beginnt bei 50 % Opazität und endet bei 25 %, sodass die untere Kante sichtbar bleibt.
- **Horizontal fade.** Vergleichen Sie das letzte Rechteck mit dem Basis‑Beispiel ganz links. Beide Reflexionen sind um 90 ° nach unten versetzt. Durch Ändern des Fade‑Winkels von 90 ° auf 0 ° wird der Verlauf nach rechts gedreht.

## **Leuchteffekt anwenden**

Um in Aspose.Slides für Python via .NET einen Leuchteffekt auf eine Form anzuwenden, können Sie eine weiche, leuchtende Aura um Formen hinzufügen und Eigenschaften wie Farbe und Größe anpassen. Dieser Effekt lässt Formen hervorstechen und verleiht Ihrer Präsentation ein attraktives, auffälliges visuelles Element. Die Implementierung ist mit minimalem Codeaufwand einfach und verbessert das Gesamtbild Ihrer Folien.

Dieser Python‑Code zeigt, wie der [glow effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/glow_effect/) auf eine Form angewendet wird:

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

![Leuchteffekt](glow_effect.png)

## **Weiche Kanten anwenden**

Um in Aspose.Slides für Python via .NET einen Weiche‑Kanten‑Effekt zu erzeugen, können Sie einen sanften, unscharfen Übergang um die Kanten einer Form erstellen. Dieser Effekt verleiht ein subtileres und feineres Aussehen, ideal für Designs, die ein sanfteres Erscheinungsbild benötigen. Sie können Parameter wie den Radius leicht anpassen, um den gewünschten Effekt auf verschiedene Formen in Ihrer Präsentation anzuwenden.

Dieser Python‑Code zeigt, wie die [soft edges](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/soft_edge_effect/) auf eine Form angewendet werden:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 150)
    shape.effect_format.enable_soft_edge_effect()
    shape.effect_format.soft_edge_effect.radius = 8

    presentation.save("soft_edges_effect.pptx", slides.export.SaveFormat.PPTX)
```

![Weiche Kanten Effekt](soft_edges_effect.png)

## **Unschärfeeffekt anwenden**

Verwenden Sie Form‑Unschärfe, um die Füllung und Kontur einer Form weichzuzeichnen, während die Form bearbeitbar bleibt. Rufen Sie [set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/) im EffectFormat der Form auf. Der Radius wird in Punkten (1/72 Zoll) gemessen: Verwenden Sie einen nicht‑negativen Wert, wobei größere Werte zu stärkerer Unschärfe führen. Ein Radius von Null lässt das Aussehen unverändert.

Die Einstellung [grow](https://reference.aspose.com/slides/python-net/aspose.slides.effects/blur/grow/) steuert die sichtbaren Begrenzungen des Effekts. Bei `False` wird die Unschärfe auf die ursprünglichen gemalten Begrenzungen, einschließlich der Kontur, zugeschnitten. Bei `True` kann die Unschärfe über diese Grenzen hinausgehen. Keine der beiden Einstellungen verändert die Position oder Größe der Form.

Der Vergleich unten verwendet durchgehend dieselbe Füllung, Kontur und Formgröße. Die obere Zeile nutzt `grow = False`; die untere Zeile nutzt `grow = True`.

![Originalrechteck im Vergleich zu Unschärferadien von 5 und 15 Punkten, mit deaktiviertem bzw. aktiviertem Grow](shape_blur_comparison.png)

Dieses Python‑Beispiel erstellt ein orangefarbenes Rechteck mit einer dunkelblauen Kontur, wendet eine Unschärfe von 5 Punkten an und erhöht sie anschließend auf 15 Punkte, indem [set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/) erneut aufgerufen wird. Beide verwischten Zustände werden gespeichert, danach wird [disable_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_blur_effect/) aufgerufen und die Form ohne Unschärfe gespeichert.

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

Form‑Unschärfe wirkt sich sowohl auf die Füllung als auch auf die Kontur aus. Ein Weiche‑Kanten‑Effekt verblasst die Kanten der Form, während Schatten‑Unschärfe nur den Schatten selbst weichzeichnet. Bild‑Transformations‑Effekte arbeiten am Bildinhalt; dieses Beispiel wendet Unschärfe direkt auf das EffectFormat der Form an, ohne die Form in ein Bild zu konvertieren.

## **Füllüberlagerung anwenden**

Das [fill_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/fill_format/) einer Form definiert deren Grundfüllung. Rufen Sie [enable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_fill_overlay_effect/) auf, um eine zweite Füllung hinzuzufügen. Verwenden Sie das [fill_format](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/fill_format/) des [fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/fill_overlay_effect/), um die Überlagerungsfarbe festzulegen. Seine [blend](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/blend/)‑Eigenschaft akzeptiert einen Wert des [FillBlendMode](https://reference.aspose.com/slides/python-net/aspose.slides/fillblendmode/), der steuert, wie die beiden Füllungen kombiniert werden.

Das Beispiel behält das originale blaue Rechteck zum Vergleich bei. Es wendet auf einer Kopie eine einfarbige Korallen‑Überlagerung an und ändert anschließend nur den Blend‑Modus bei der nächsten Kopie. In der letzten Kopie entfernt [disable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_fill_overlay_effect/) die Überlagerung, sodass die Grundfüllung wieder sichtbar wird.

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

In PowerPoint verdunkelt `MULTIPLY` das blaue Rechteck und `SCREEN` hellt es auf. Nachdem die Überlagerung entfernt wurde, entspricht das letzte Rechteck dem Original.

![Vier Rechtecke in PowerPoint, von links nach rechts: Originalblau, mit Multiply verdunkelt, mit Screen aufgehellt und nach Entfernen der Überlagerung wieder blau](fill_overlay_comparison.png)

## **FAQ**

**Kann ich mehrere Effekte auf dieselbe Form anwenden?**

Ja, Sie können verschiedene Effekte wie Schatten, Reflexion und Leuchteffekt auf einer einzelnen Form kombinieren, um ein dynamischeres Erscheinungsbild zu erzielen.

**Auf welche Formen kann ich Effekte anwenden?**

Sie können Effekte auf diverse Formen anwenden, einschließlich Autoformen, Diagrammen, Tabellen, Bildern, SmartArt‑Objekten, OLE‑Objekten und mehr.

**Kann ich Effekte auf gruppierte Formen anwenden?**

Ja, Sie können Effekte auf gruppierte Formen anwenden. Der Effekt wird dann auf die gesamte Gruppe angewendet.