---
title: Folienübergänge in Präsentationen mit Python verwalten
linktitle: Folienübergang
type: docs
weight: 90
url: /de/python-net/slide-transition/
keywords:
- Folienübergang
- Folienübergang hinzufügen
- Folienübergang anwenden
- Erweiterter Folienübergang
- Morph-Übergang
- Übergangstyp
- Übergangseffekt
- PowerPoint
- OpenDocument
- Präsentation
- Python
- Aspose.Slides
description: "Folienübergänge anwenden, automatische Folienfortschritte konfigurieren und Morph sowie andere Übergangseffekte mit Aspose.Slides für Python via .NET anpassen."
---
## **Übersicht**

Folienübergänge bestimmen, wie Folien während einer Bildschirmpräsentation angezeigt werden. Mit Aspose.Slides für Python via .NET können Sie für jede Folie einen Übergangseffekt auswählen, das Voranschreiten per Mausklick oder Timer konfigurieren und Optionen, die für einen Effekt spezifisch sind, anpassen. Dieser Artikel verwendet Python‑Beispiele, um Übergänge anzuwenden, genaue Übergangsdauern festzulegen, die Folienzeit zu verwalten und einen Morph‑Übergang zwischen zwei Folien zu erstellen. Die Beispiele zeigen zudem, wie die Einstellungen in einer PPTX‑Datei gespeichert werden.

## **Folienübergang hinzufügen**

Um einen Übergang anzuwenden, laden Sie eine Präsentation mit der [Presentation](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/)‑Klasse und greifen auf die Folie‑Eigenschaft [slide_show_transition](https://reference.aspose.com/slides/python-net/aspose.slides/slide/slide_show_transition/) zu. Setzen Sie deren [type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/type/) auf einen Wert aus der Aufzählung [TransitionType](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitiontype/) und speichern Sie die Präsentation.

Das folgende Beispiel wendet einen Circle‑Übergang auf die erste Folie und einen Comb‑Übergang auf die zweite Folie an. Verwenden Sie eine Datei `input.pptx` mit mindestens zwei Folien.

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:
    if len(presentation.slides) >= 2:
        presentation.slides[0].slide_show_transition.type = slides.slideshow.TransitionType.CIRCLE
        presentation.slides[1].slide_show_transition.type = slides.slideshow.TransitionType.COMB

        presentation.save("slide-transitions.pptx", slides.export.SaveFormat.PPTX)
    else:
        print("The input presentation must contain at least two slides.")
```

## **Radialer Übergang**

Die [spokes](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/wheeltransition/spokes/)‑Eigenschaft von [WheelTransition](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/wheeltransition/) steuert die Anzahl der radialen Sektoren, die die Ziel‑Folie enthüllen. Setzen Sie den Folien‑Übergang‑[type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/type/) auf WHEEL aus [TransitionType](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitiontype/), bevor Sie auf [value](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/value/) als [WheelTransition](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/wheeltransition/) zugreifen.

Dieses Beispiel erzeugt zwei identische Folienpaare: eine schwarze Folie, gefolgt von einer Folie mit einem goldenen Rechteck. Die Ziel‑Folien verwenden Radialzahlen von 1 bzw. 8, mit gleicher [speed](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/speed/) und einer expliziten [duration](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/duration/) von 8 000 Millisekunden, um den Unterschied leicht erkennbar zu machen.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide_width = presentation.slide_size.size.width
    slide_height = presentation.slide_size.size.height

    black_slide = presentation.slides[0]
    black_slide.shapes.clear()
    black_slide.background.type = slides.BackgroundType.OWN_BACKGROUND
    black_slide.background.fill_format.fill_type = slides.FillType.SOLID
    black_slide.background.fill_format.solid_fill_color.preset_color = slides.PresetColor.BLACK

    destination_slide = presentation.slides.add_clone(black_slide)
    rectangle = destination_slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 0, 0, slide_width, slide_height)
    rectangle.fill_format.fill_type = slides.FillType.SOLID
    rectangle.fill_format.solid_fill_color.preset_color = slides.PresetColor.GOLD
    rectangle.text_frame.text = "Wheel transition"

    presentation.slides.add_clone(black_slide)
    presentation.slides.add_clone(destination_slide)

    spoke_counts = [1, 8]
    for i, spoke_count in enumerate(spoke_counts):
        transition = presentation.slides[i * 2 + 1].slide_show_transition
        transition.type = slides.slideshow.TransitionType.WHEEL
        wheel_transition = transition.value
        wheel_transition.spokes = spoke_count
        transition.speed = slides.slideshow.TransitionSpeed.SLOW
        transition.duration = 8000

    presentation.save("wheel-transitions.pptx", slides.export.SaveFormat.PPTX)
```

Öffnen Sie die Ausgabepäsentation in PowerPoint und starten Sie die Bildschirmpräsentation. Wechseln Sie von Folie 1 zu Folie 2 und dann von Folie 3 zu Folie 4. In der PowerPoint‑Wiedergabe enthüllt die überprüfte Radialzahl 1 die Folie mit einem einzigen im Uhrzeigersinn verlaufenden Sweep; die überprüfte Zahl 8 enthüllt sie gleichzeitig durch acht radiale Sektoren. Der Inhalt und die Übergangszeit der Ziel‑Folien sind identisch, sodass sich nur die Anzahl der Enthüllungssektoren unterscheidet.

## **Flugdurchlauf‑Richtung und Sprung festlegen**

Auf der Ziel‑Folie setzen Sie den Übergang‑[type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/type/) auf [TransitionType.FLYTHROUGH](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitiontype/), bevor Sie dessen [value](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/value/) als [FlyThroughTransition](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/flythroughtransition/) abrufen. Der ausgewählte Typ bestimmt, welche Einstellungen verfügbar sind. Setzen Sie [direction](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/flythroughtransition/direction/) auf `IN` oder `OUT` aus [TransitionInOutDirectionType](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitioninoutdirectiontype/), um die Bewegungsrichtung zu wählen. Aktivieren Sie [has_bounce](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/flythroughtransition/has_bounce/), um dem Vorgang einen Sprung hinzuzufügen.

Das Beispiel erzeugt eine Folie mit einem Rechteck und eine Folie mit einem Kreis, dupliziert das Paar und wendet auf beiden Folien die innere Richtung an, wobei die Dauer zwei Sekunden beträgt. Nur die zweite Folie enthält einen Sprung.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    source = presentation.slides[0]
    destination = presentation.slides.add_empty_slide(source.layout_slide)
    source.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 50, 100, 240, 150)
    destination.shapes.add_auto_shape(slides.ShapeType.ELLIPSE, 380, 200, 200, 200)

    presentation.slides.add_clone(source)
    destination_with_bounce = presentation.slides.add_clone(destination)

    for slide, has_bounce in ((destination, False), (destination_with_bounce, True)):
        transition = slide.slide_show_transition
        transition.type = slides.slideshow.TransitionType.FLYTHROUGH
        transition.duration = 2000

        flythrough = transition.value
        flythrough.direction = slides.slideshow.TransitionInOutDirectionType.IN
        flythrough.has_bounce = has_bounce

    presentation.save("flythrough.pptx", slides.export.SaveFormat.PPTX)
```

Öffnen Sie `flythrough.pptx` in PowerPoint und drücken Sie **F5**, um die Bildschirmpräsentation zu starten. Wechseln Sie von Folie 1 zu Folie 2, um die Bewegung ohne Sprung zu sehen, dann von Folie 3 zu Folie 4, um sie mit Sprung zu sehen. Statische Folienbilder zeigen nur die Formen im Ruhezustand.

![Side-by-side PowerPoint playback of the inward Flythrough transition without a bounce on the left and with a bounce on the right.](flythrough-bounce.gif)

## **Überblendung über Schwarz mit dem Reveal‑Übergang**

Setzen Sie den Übergang‑[type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/type/) der Ziel‑Folie auf Reveal und dann [through_black](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/revealtransition/through_black/) am resultierenden [RevealTransition](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/revealtransition/)-Objekt. Das Beispiel erzeugt eine türkisfarbene Quell‑Folie und eine korallenfarbene Ziel‑Folie, dupliziert das Paar und wendet auf beiden Paaren denselben zweisekündigen Reveal‑Übergang an. Nur das zweite Paar blendet über Schwarz ein.

```python
import aspose.slides as slides


def style_slide(slide, background_color, label):
    slide.background.type = slides.BackgroundType.OWN_BACKGROUND
    slide.background.fill_format.fill_type = slides.FillType.SOLID
    slide.background.fill_format.solid_fill_color.preset_color = background_color

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 160, 180, 400, 130)
    shape.text_frame.text = label
    shape.text_frame.paragraphs[0].portions[0].portion_format.font_height = 44


with slides.Presentation() as presentation:
    source = presentation.slides[0]
    destination = presentation.slides.add_clone(source)
    style_slide(source, slides.PresetColor.TEAL, "Source")
    style_slide(destination, slides.PresetColor.CORAL, "Destination")
    presentation.slides.add_clone(source)
    presentation.slides.add_clone(destination)

    for index in (1, 3):
        transition = presentation.slides[index].slide_show_transition
        transition.type = slides.slideshow.TransitionType.REVEAL
        transition.speed = slides.slideshow.TransitionSpeed.SLOW
        transition.duration = 2000
        
        reveal = transition.value
        reveal.direction = slides.slideshow.TransitionLeftRightDirectionType.LEFT
        reveal.through_black = index == 3

    presentation.save("reveal-transitions.pptx", slides.export.SaveFormat.PPTX)
```

Öffnen Sie `reveal-transitions.pptx` in PowerPoint und starten Sie die Bildschirmpräsentation. Wechseln Sie von Folie 1 zu Folie 2, um zu sehen, wie Türkis direkt in Koralle übergeht. Dann wechseln Sie von Folie 3 zu Folie 4. Der Bildschirm wird kurz fast schwarz, bevor die Korallen‑Folie erscheint. Beide Folien behalten ihre ursprünglichen Hintergrundfarben bei.

Die nachfolgenden Zeilen zeigen Frames aus PowerPoint im Abstand von einer halben Sekunde. Vergleichen Sie das mittlere Bild jeder Zeile, um die Wirkung der Einstellung zu sehen.

![PowerPoint playback with through_black disabled (top) and enabled (bottom). Only the bottom row passes through near black.](reveal-through-black.png)

## **Erweiterten Folienübergang hinzufügen**

Sie können konfigurieren, wie lange eine Folie auf dem Bildschirm verbleibt und ob ein Mausklick die Bildschirmpräsentation voranbringt. Die folgenden Eigenschaften steuern dieses Verhalten:

- [advance_on_click](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/advance_on_click/) ermöglicht dem Betrachter, per Mausklick weiterzublättern.
- [advance_after](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/advance_after/) aktiviert die automatische Vorwärts­bewegung.
- [advance_after_time](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/advance_after_time/) gibt die Verzögerung vor der automatischen Vorwärts­bewegung in Millisekunden an.

Aktivieren Sie sowohl Klick‑ als auch Zeit‑Vorwärts­bewegung, damit der Betrachter entweder per Klick weitergehen oder auf den Timer warten kann. Um ausschließlich den Timer zu verwenden, setzen Sie [advance_on_click](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/advance_on_click/) auf `False`. Die Verzögerung steuert, wann die Präsentation fortschreitet; sie legt nicht die Dauer des visuellen Übergangseffekts fest.

Dieses Beispiel weist den ersten drei Folien unterschiedliche Effekte zu und aktiviert die automatische Vorwärts­bewegung nach 3, 5 bzw. 7 Sekunden. Mausklicks können diese Folien ebenfalls voranbringen. Verwenden Sie eine Datei `input.pptx` mit mindestens drei Folien.

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:
    if len(presentation.slides) >= 3:
        first_transition = presentation.slides[0].slide_show_transition
        first_transition.type = slides.slideshow.TransitionType.CIRCLE
        first_transition.advance_on_click = True
        first_transition.advance_after = True
        first_transition.advance_after_time = 3000

        second_transition = presentation.slides[1].slide_show_transition
        second_transition.type = slides.slideshow.TransitionType.COMB
        second_transition.advance_on_click = True
        second_transition.advance_after = True
        second_transition.advance_after_time = 5000

        third_transition = presentation.slides[2].slide_show_transition
        third_transition.type = slides.slideshow.TransitionType.ZOOM
        third_transition.advance_on_click = True
        third_transition.advance_after = True
        third_transition.advance_after_time = 7000

        presentation.save("advanced-transitions.pptx", slides.export.SaveFormat.PPTX)
    else:
        print("The input presentation must contain at least three slides.")
```

Um zu prüfen, ob die zeitgesteuerte Vorwärts­bewegung aktiviert ist, lesen Sie [advance_after](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/advance_after/). Ein gespeicherter Verzögerungswert allein bedeutet nicht, dass der Timer aktiv ist.

Das nächste Beispiel öffnet die oben gespeicherte Datei, meldet jeden aktivierten Timer und deaktiviert die automatische Vorwärts­bewegung für Folien mit einer Verzögerung von mehr als zwei Sekunden. Für diese Folien werden Mausklicks aktiviert und die aktualisierten Einstellungen gespeichert.

```python
import aspose.slides as slides

with slides.Presentation("advanced-transitions.pptx") as presentation:
    for slide in presentation.slides:
        transition = slide.slide_show_transition

        if transition.advance_after:
            print(f"Slide {slide.slide_number}: advance after {transition.advance_after_time} ms.")

            if transition.advance_after_time > 2000:
                transition.advance_after = False
                transition.advance_on_click = True

    presentation.save("adjusted-transitions.pptx", slides.export.SaveFormat.PPTX)
```

## **Übergangszeit exakt steuern**

Verwenden Sie [duration](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/duration/), um die genaue Länge eines Übergangseffekts in Millisekunden anzugeben. Die Folien‑Eigenschaft [slide_show_transition](https://reference.aspose.com/slides/python-net/aspose.slides/slide/slide_show_transition/) stellt diese Einstellungen über [SlideShowTransition](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/) bereit:

| Property | Purpose |
| --- | --- |
| [duration](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/duration/) | Legt die Dauer des eigentlichen Übergangseffekts in Millisekunden fest. |
| [advance_after_time](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/advance_after_time/) | Definiert die Verzögerung, bevor die Folie automatisch weitergeht, in Millisekunden. Aktivieren Sie [advance_after](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/advance_after/), um diesen Timer zu nutzen. |
| [speed](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/speed/) | Wählt eine vordefinierte Geschwindigkeitskategorie aus [TransitionSpeed](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitionspeed/): SLOW, MEDIUM oder FAST. Sie wird verwendet, wenn keine exakte Dauer angegeben ist. |

[duration](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/duration/) beeinflusst nur den Übergangseffekt; sie bestimmt nicht, wie lange die Folie sichtbar bleibt. Konfigurieren Sie die automatische Vorwärts­bewegungsverzögerung separat. Ist keine explizite Dauer gesetzt, ermittelt Aspose.Slides die Effektdauer aus dem Übergangstyp und dem [speed](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/speed/)-Wert.

<!-- visual-explanation:slide-transition:start -->
[![Separate bars identify the 750‑ms transition duration and 5,000‑ms automatic advancement setting.](visual-slide-transition-1f705a740cf6.svg)](visual-slide-transition-1f705a740cf6.svg)

*Das gezeigte Beispiel gibt jeder Folie einen 750‑ms‑Fade‑Übergang und aktiviert separat die automatische Vorwärts­bewegung nach 5 000 ms. Die Übergangs‑dauer steuert den Effekt; die Vorwärts­bewegung bestimmt, wann die Folie verlassen wird. Diese Balken stellen schematische Einstellungen dar, keinen gemessenen kombinierten Zeitverlauf.*
<!-- visual-explanation:slide-transition:end -->

### **Gleiche Dauer auf jede Folie anwenden**

Für ein gleichmäßiges Tempo wenden Sie denselben Effekt und dieselbe exakte Dauer auf jede Folie an. Dieses Beispiel lädt `input.pptx`, wählt Fade aus [TransitionType](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitiontype/) und gibt jedem Übergang eine Dauer von 750 Millisekunden. Es aktiviert separat die automatische Vorwärts­bewegung nach 5 000 Millisekunden, deaktiviert den Vorwärts­schritt per Mausklick und speichert das Ergebnis als PPTX.

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:
    for slide in presentation.slides:
        transition = slide.slide_show_transition
        transition.type = slides.slideshow.TransitionType.FADE
        transition.duration = 750

        # Automatischen Fortschritt unabhängig von der Effektdauer konfigurieren.
        transition.advance_after = True
        transition.advance_after_time = 5000
        transition.advance_on_click = False

    presentation.save("precise-transitions.pptx", slides.export.SaveFormat.PPTX)
```

### **Unterschiedliche Dauern für einzelne Folien festlegen**

Verschiedene Folien können unterschiedliche Effektdauern verwenden. Zum Beispiel kann eine Titelfolie einen kurzen Übergang und eine Abschnitts‑Einführungsfolie einen längeren Übergang erhalten. Dieses Beispiel setzt 500 Millisekunden für die erste Folie und 1 200 Millisekunden für die zweite. Verwenden Sie eine Datei `input.pptx` mit mindestens zwei Folien.

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:
    if len(presentation.slides) >= 2:
        first_transition = presentation.slides[0].slide_show_transition
        first_transition.type = slides.slideshow.TransitionType.FADE
        first_transition.duration = 500

        second_transition = presentation.slides[1].slide_show_transition
        second_transition.type = slides.slideshow.TransitionType.PUSH
        second_transition.duration = 1200

        presentation.save("individual-transition-durations.pptx", slides.export.SaveFormat.PPTX)
    else:
        print("The input presentation must contain at least two slides.")
```

### **Übergänge mit animiertem Output koordinieren**

Beim Erstellen eines [animated GIF](/slides/de/python-net/convert-powerpoint-to-animated-gif/), einer [HTML5 presentation](/slides/de/python-net/export-to-html5/) oder eines [video](/slides/de/python-net/convert-powerpoint-to-video/) sollten Sie exakte Übergangsdauern vor dem Export festlegen, um das gewünschte Tempo zu treffen. Beispielsweise kann ein 600‑Millisekunden‑Fade zwischen Szenen verwendet werden, und die Vorwärts­bewegungs‑Verzögerung jeder Folie wird separat angepasst, um Zeit für Erzählungen oder Inhalte zu lassen.

Für GIF und Video muss die Ausgabebildrate mit der Effektdauer abgestimmt werden: 600 Millisekunden entsprechen 18 Frames bei 30 Frames pro Sekunde. In HTML5 aktivieren Sie animierte Übergänge in den Exporteinstellungen. Prüfen Sie die von dem gewählten Exportformat unterstützten Effekte und Zeitoptionen und sehen Sie sich eine Vorschau an, um die Synchronisation zu bestätigen.

### **Vorhandene Übergangsdauer auslesen**

Lesen Sie [duration](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/duration/) aus, bevor Sie den Übergang ändern, um festzustellen, ob ein expliziter Wert gespeichert ist. Ein Wert von `-1` bedeutet, dass keine explizite Dauer gesetzt ist; ein nicht‑negativer Wert gibt die gespeicherte Dauer in Millisekunden an. Der nicht gesetzte Wert ist nicht die berechnete Wiedergabedauer: Aspose.Slides ermittelt die Dauer anhand des Übergangstyps und des [speed](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/speed/). Das Setzen eines Übergangstyps kann eine Dauer initialisieren, daher sollten Sie zuerst die ursprünglichen Einstellungen prüfen.

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:
    for slide in presentation.slides:
        transition = slide.slide_show_transition
        duration = transition.duration

        if duration >= 0:
            print(f"Slide {slide.slide_number}: stored transition duration is {duration} ms.")
        else:
            print(f"Slide {slide.slide_number}: no explicit duration; timing depends on {transition.type} and {transition.speed}.")
```

## **Morph‑Übergang**

Der Morph‑Übergang animiert Änderungen zwischen Objekten auf aufeinanderfolgenden Folien. Um einen einfachen Morph‑Effekt zu erzeugen, duplizieren Sie eine Folie, verschieben oder skalieren Sie ein Objekt auf der Kopie und wenden den Morph‑Übergang auf die zweite Folie an. Dadurch erhalten die jeweiligen Objekte die Möglichkeit, zwischen ihrem ursprünglichen und dem modifizierten Zustand zu animieren.

Das folgende Beispiel erzeugt eine Folie mit einem Text‑Rechteck, dupliziert die Folie und ändert die Position sowie die Größe des Rechtecks auf der Kopie. Anschließend wählt es Morph aus der Aufzählung [TransitionType](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitiontype/) für die zweite Folie aus. Öffnen Sie die gespeicherte Datei in einem Präsentations‑Viewer, der Morph unterstützt, um den Effekt während einer Bildschirmpräsentation zu sehen.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    first_slide = presentation.slides[0]
    rectangle = first_slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 400, 100)
    rectangle.text_frame.text = "Morph transition"

    second_slide = presentation.slides.add_clone(first_slide)
    moved_rectangle = second_slide.shapes[0]
    moved_rectangle.x += 100
    moved_rectangle.y += 50
    moved_rectangle.width -= 200
    moved_rectangle.height -= 10

    second_slide.slide_show_transition.type = slides.slideshow.TransitionType.MORPH

    presentation.save("morph-transition.pptx", slides.export.SaveFormat.PPTX)
```

## **Morph‑Übergangsarten**

Die Aufzählung [TransitionMorphType](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitionmorphtype/) bestimmt, wie Morph Inhalte matched und animiert:

- [BY_OBJECT](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitionmorphtype/) behandelt jede Form als ein Ganzes.
- [BY_WORD](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitionmorphtype/) animiert Text, indem wo möglich Wörter gematcht werden.
- [BY_CHAR](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitionmorphtype/) animiert Text, indem wo möglich Zeichen gematcht werden.

Setzen Sie den Übergang‑[type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/type/) auf Morph, bevor Sie auf dessen [value](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/value/) zugreifen. Der zurückgegebene Wert liefert das [MorphTransition](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/morphtransition/)-Objekt, dessen [morph_type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/morphtransition/morph_type/)‑Eigenschaft den Matching‑Modus auswählt.

Dieses Beispiel öffnet die in dem vorherigen Abschnitt erstellte Präsentation und konfiguriert die zweite Folie für eine wortbasierte Morph‑Animation.

```python
import aspose.slides as slides

with slides.Presentation("morph-transition.pptx") as presentation:
    if len(presentation.slides) >= 2:
        transition = presentation.slides[1].slide_show_transition
        transition.type = slides.slideshow.TransitionType.MORPH
        morph_transition = transition.value

        if isinstance(morph_transition, slides.slideshow.MorphTransition):
            morph_transition.morph_type = slides.slideshow.TransitionMorphType.BY_WORD
            presentation.save("morph-by-word.pptx", slides.export.SaveFormat.PPTX)
        else:
            print("Morph transition options are unavailable.")
    else:
        print("The input presentation must contain at least two slides.")
```

## **Übergangseffekte festlegen**

Einige Übergänge stellen zusätzliche Optionen bereit, etwa Richtung oder ob der Effekt von einem schwarzen Bildschirm startet. Die verfügbaren Optionen hängen vom gewählten Übergang‑[type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/type/) ab. Setzen Sie zuerst den Typ und verwenden Sie dann das passende Übergangs‑Objekt aus dessen [value](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/value/).

Das nachfolgende Beispiel wendet einen Cut‑Übergang auf die erste Folie von `input.pptx` an. Es setzt [from_black](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/optionalblacktransition/from_black/) über [OptionalBlackTransition](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/optionalblacktransition/), sodass der Übergang von einem schwarzen Bildschirm startet.

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:
    transition = presentation.slides[0].slide_show_transition
    transition.type = slides.slideshow.TransitionType.CUT
    cut_transition = transition.value

    if isinstance(cut_transition, slides.slideshow.OptionalBlackTransition):
        cut_transition.from_black = True
        presentation.save("cut-from-black.pptx", slides.export.SaveFormat.PPTX)
    else:
        print("Cut transition options are unavailable.")
```

## **FAQ**

**Kann ich die Wiedergabegeschwindigkeit eines Folienübergangs steuern?**

Ja. Verwenden Sie [duration](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/duration/), wenn Sie eine exakte Effektdauer in Millisekunden benötigen. Nutzen Sie [speed](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/speed/), wenn eine vordefinierte Kategorie aus [TransitionSpeed](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitionspeed/) — SLOW, MEDIUM oder FAST — ausreichend ist und keine explizite Dauer gesetzt wird. Diese Einstellungen beeinflussen den Übergangseffekt unabhängig von der automatischen Vorwärts­bewegungsverzögerung.

**Kann ich einer Transition Audio zuordnen und es wiederholen lassen?**

Ja. Weisen Sie eingebettetes Audio dem [sound](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/sound/) zu, setzen Sie [sound_mode](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/sound_mode/) auf START_SOUND aus der Aufzählung [TransitionSoundMode](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitionsoundmode/) und aktivieren Sie [sound_loop](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/sound_loop/). Das Audio wird wiederholt, bis das nächste Sound‑Ereignis in der Präsentation eintritt.

**Was ist der schnellste Weg, denselben Übergang auf jede Folie anzuwenden?**

Durchlaufen Sie die [slides](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/slides/)‑Sammlung der Präsentation und setzen Sie für jede Folie den Übergang‑[type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/type/) auf denselben Wert. Legen Sie Timing‑ und Effektoptionen im selben Durchlauf fest, um das Verhalten über alle Folien hinweg konsistent zu halten.

**Wie kann ich prüfen, welcher Übergang derzeit auf einer Folie eingestellt ist?**

Lesen Sie die [type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/type/)‑Eigenschaft der [slide_show_transition](https://reference.aspose.com/slides/python-net/aspose.slides/slide/slide_show_transition/) der Folie aus. Sie liefert einen Wert aus der Aufzählung [TransitionType](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitiontype/); NONE bedeutet, dass kein Übergangseffekt angewendet wurde.