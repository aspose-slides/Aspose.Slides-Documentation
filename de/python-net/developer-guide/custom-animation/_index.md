---
title: Erstellen und Ändern benutzerdefinierter Animationsverhalten in Python
linktitle: Benutzerdefinierte Animation
type: docs
weight: 151
url: /de/python-net/custom-animation/
keywords:
- benutzerdefinierte animation
- animationsverhalten
- bewegungspfad
- PowerPoint
- präsentation
- Python
- Aspose.Slides
description: "Erstellen, inspizieren und ändern benutzerdefinierter Animationsverhalten und editierbarer Bewegungspfade in PowerPoint-Präsentationen mit Aspose.Slides für Python über .NET."
---
## **Übersicht**

Benutzerdefinierte Animations‑Verhaltensweisen ermöglichen die Steuerung einzelner Vorgänge innerhalb eines Animationseffekts, z. B. das Ändern einer Farbe, das Drehen einer Form oder das Folgen eines editierbaren Bewegungspfads. Dieser Leitfaden zeigt, wie Verhaltensweisen erstellt und kombiniert, deren Timing konfiguriert, vorhandene Animationen inspiziert und geändert sowie überprüft werden, dass deren Eigenschaften das Speichern und erneute Öffnen einer Präsentation überstehen.

Für vordefinierte Effekte und Klick‑Trigger siehe [Formanimation](/slides/de/python-net/shape-animation/).

## **Das Animationsmodell verstehen**

Eine Animation ist strukturiert als **Timeline → Sequence → Effect → Behaviors**:

- Die [timeline](https://reference.aspose.com/slides/python-net/aspose.slides/baseslide/timeline/) der Folie enthält ihre Hauptsequenz und interaktive Sequenzen.
- Eine [Sequence](https://reference.aspose.com/slides/python-net/aspose.slides.animation/sequence/) enthält Effekte, die ggf. unterschiedliche Formen ansprechen.
- Ein [Effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/) identifiziert Ziel‑Form, Vorgabe, Subtyp und Timing des Effekts.
- [Effect.behaviors](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/behaviors/) enthält die Vorgänge, die den Effekt implementieren: Farbe ändern, bewegen, drehen, eine Eigenschaft setzen usw.

## **Einzelne Verhaltensweisen erstellen**

Rufen Sie [Sequence.add_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/sequence/add_effect/) auf, um einen Effekt zu erzeugen und auf seine [behaviors](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/behaviors/)‑Sammlung zuzugreifen. Eine Vorgabe kann diese Sammlung automatisch füllen. Behalten Sie deren Vorgänge bei, wenn Sie die Vorgabe erweitern, oder verwenden Sie [clear](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/clear/), wenn Sie sie bewusst ersetzen wollen.

[BehaviorFactory](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/) erstellt die unten illustrierten acht Verhaltens‑Typen. Bewegung wird in [Build a Motion Path](#build-a-motion-path) behandelt. Jeder Erstellung‑Beispielcode ist ein vollständiges Programm; spätere Bearbeitungsbeispiele geben an, welche Ausgabedatei sie verwenden.

### **Drehung**

Verwenden Sie [create_rotation_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_rotation_effect/), um eine Drehung zu erzeugen. [by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/by/) gibt einen relativen Winkel in Grad an; [from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/from_/) und [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/to/) geben Endpunkte an.

Das Beispiel beginnt mit einem Spin‑Effekt, ersetzt dessen Vorgabevorgänge durch ein Dreh‑Verhalten und gibt diesem Vorgang eine Dauer von zwei Sekunden. Ein relativer Winkel von 90 Grad entspricht einer Vierteldrehung von der Ausgangsausrichtung der Form, sodass kein expliziter Startwinkel nötig ist.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 160, 80)

    effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.SPIN, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    rotation = factory.create_rotation_effect()
    rotation.by = 90
    rotation.timing.duration = 2

    effect.behaviors.add(rotation)

    presentation.save("rotation.pptx", slides.export.SaveFormat.PPTX)
```

`rotation.pptx` enthält eine Form und ein Dreh‑Verhalten. Die Sammlung, das Timing und die Dreh‑Bearbeitungsbeispiele unten verwenden diese Datei.

### **Skalierung**

Verwenden Sie [create_scale_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_scale_effect/) mit X‑/Y‑Prozentwerten: [from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/scaleeffect/from_/) und [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/scaleeffect/to/) beschreiben die Ausgangs‑ bzw. Endgröße, während [by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/scaleeffect/by/) eine relative Änderung angibt. Hier bedeutet 100 % die Originalgröße.

Das Beispiel vergrößert beide Dimensionen von 100 % auf 125 % über zwei Sekunden. Gleichmäßige horizontale und vertikale Prozentsätze erhalten die Proportionen der Form; unterschiedliche Werte würden eine Dimension stärker strecken als die andere.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 160, 80)

    effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.GROW_SHRINK, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    scale = factory.create_scale_effect()
    scale.from_ = slides.PointF(100, 100)
    scale.to = slides.PointF(125, 125)
    scale.timing.duration = 2

    effect.behaviors.add(scale)

    presentation.save("scale.pptx", slides.export.SaveFormat.PPTX)
```

### **Farbe**

Wählen Sie, wie PowerPoint zwischen den [from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/from_/) und [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/to/) Füllfarben interpoliert, über [ColorEffect.color_space](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/color_space/). [ColorSpace.RGB](https://reference.aspose.com/slides/python-net/aspose.slides.animation/colorspace/) interpoliert die Rot‑, Grün‑ und Blau‑Kanäle. HSL verwendet Farbton, Sättigung und Helligkeit. Für HSL wählt [ColorEffect.direction](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/direction/) den [clockwise or counterclockwise](https://reference.aspose.com/slides/python-net/aspose.slides.animation/colordirection/) Pfad um das Farbkreisscheibenrad. Beide Richtungen spielen vom Start‑ zur Endfarbe, während die Form an Ort und Stelle bleibt.

Das Beispiel nutzt [create_color_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_color_effect/), um die Füllung von drei Rechtecken von Rot nach Blau zu animieren. Alle drei starten gleichzeitig und laufen sechs Sekunden lang.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    factory = slides.animation.BehaviorFactory()

    settings = [
        ("RGB", slides.animation.ColorSpace.RGB, slides.animation.ColorDirection.CLOCKWISE),
        ("HSL clockwise", slides.animation.ColorSpace.HSL, slides.animation.ColorDirection.CLOCKWISE),
        ("HSL counterclockwise", slides.animation.ColorSpace.HSL, slides.animation.ColorDirection.COUNTER_CLOCKWISE),
    ]

    x = 30
    for label, space, direction in settings:
        shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, x, 190, 210, 120)
        shape.add_text_frame(label)
        shape.fill_format.fill_type = slides.FillType.SOLID
        shape.fill_format.solid_fill_color.color = slides.Color.red

        effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.CHANGE_FILL_COLOR, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.WITH_PREVIOUS)
        effect.behaviors.clear()

        color = factory.create_color_effect()
        color.properties.add(slides.animation.BehaviorProperty.fill_color.value)
        color.from_.color = slides.Color.red
        color.to.color = slides.Color.blue
        color.color_space = space
        color.direction = direction
        color.timing.duration = 6
        effect.behaviors.add(color)

        x += 225

    presentation.save("color-spaces.pptx", slides.export.SaveFormat.PPTX)
```

Öffnen Sie `color-spaces.pptx` in PowerPoint und drücken Sie **F5**, um die Bildschirmpräsentation zu starten. Beobachten Sie die Füllungen in der Mitte des Übergangs. Das RGB‑Rechteck läuft durch dunkles Violett, das im Uhrzeigersinn drehende HSL‑Rechteck durch Grün und das gegen den Uhrzeigersinn drehende HSL‑Rechteck durch helles Magenta.

![Drei Rechtecke wechseln von Rot nach Blau in PowerPoint durch dunkles Violett, Grün und Magenta.](color-spaces.gif)

### **Filter**

Verwenden Sie [create_filter_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_filter_effect/), um einen Wisch‑Effekt auszuwählen. [type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/filtereffect/type/), [subtype](https://reference.aspose.com/slides/python-net/aspose.slides.animation/filtereffect/subtype/) und [reveal](https://reference.aspose.com/slides/python-net/aspose.slides.animation/filtereffect/reveal/) geben Filter, Richtung und ob die Form gezeigt oder verborgen werden soll, an.

Dieses Beispiel konfiguriert einen zweisekündigen Wisch, der die Form mit dem Subtyp „right-direction“ enthüllt. Die Filtereinstellungen gehören zum Verhalten innerhalb des Effekts und werden nach dem Entfernen der Originalvorgänge der Vorgabe konfiguriert.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 160, 80)

    effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.WIPE, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    filter_behavior = factory.create_filter_effect()
    filter_behavior.type = slides.animation.FilterEffectType.WIPE
    filter_behavior.subtype = slides.animation.FilterEffectSubtype.RIGHT
    filter_behavior.reveal = slides.animation.FilterEffectRevealType.IN
    filter_behavior.timing.duration = 2

    effect.behaviors.add(filter_behavior)

    presentation.save("filter.pptx", slides.export.SaveFormat.PPTX)
```

### **Eigenschaft**

Verwenden Sie [create_property_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_property_effect/), um die Opazität zu animieren. [from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/from_/), [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/to/) und [by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/by/) sind Zeichenketten, die über [value_type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/value_type/) und [calc_mode](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/calc_mode/) interpretiert werden. Wählen Sie Endpunkte oder einen relativen Versatz, anstatt alle drei wahllos zu setzen.

Hier ist das ausgewählte Attribut „opacity“, und die numerischen Zeichenketten repräsentieren eine Änderung von 25 % Opazität zu voller Opazität. Lineare Interpolation beschreibt einen graduellen Übergang zwischen diesen Werten. Beim Anpassen des Beispiels an ein anderes Attribut wählen Sie einen passenden Werttyp und passende Endpunkte.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 160, 80)

    effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.FADE, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    property_behavior = factory.create_property_effect()
    property_behavior.properties.add(slides.animation.BehaviorProperty.style_opacity.value)
    property_behavior.value_type = slides.animation.PropertyValueType.NUMBER
    property_behavior.calc_mode = slides.animation.PropertyCalcModeType.LINEAR
    property_behavior.from_ = "0.25"
    property_behavior.to = "1"
    property_behavior.timing.duration = 2

    effect.behaviors.add(property_behavior)

    presentation.save("property.pptx", slides.export.SaveFormat.PPTX)
```

### **Setzen**

Verwenden Sie [create_set_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_set_effect/), um die Sichtbarkeit über [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/seteffect/to/) zuzuweisen. Ein Set‑Verhalten interpoliert nicht zwischen Endpunkten.

Das Beispiel wählt das Sichtbarkeits‑Attribut und weist den String `visible` zu, wenn das Verhalten ausgeführt wird. Das Rechteck ist in dieser Minimal‑Präsentation bereits sichtbar, sodass die Zuweisung allein keine offensichtliche visuelle Änderung bewirkt. Eine solche Operation ist nützlich als Teil eines größeren Effekts, der ebenfalls steuert, wann die Form verborgen oder sichtbar wird.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 160, 80)

    effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.APPEAR, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    set_behavior = factory.create_set_effect()
    set_behavior.properties.add(slides.animation.BehaviorProperty.style_visibility.value)
    set_behavior.to = "visible"

    effect.behaviors.add(set_behavior)

    presentation.save("set.pptx", slides.export.SaveFormat.PPTX)
```

### **Befehl**

Verwenden Sie [create_command_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_command_effect/) und konfigurieren Sie [type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/commandeffect/type/), [command_string](https://reference.aspose.com/slides/python-net/aspose.slides.animation/commandeffect/command_string/) und [shape_target](https://reference.aspose.com/slides/python-net/aspose.slides.animation/commandeffect/shape_target/). Legen Sie eine WAV‑Aufnahme namens `sample.wav` im Arbeitsverzeichnis ab. Dieses Beispiel bettet sie mit [add_audio_frame_embedded](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_audio_frame_embedded/) ein und hängt einen Play‑Befehl an den Audio‑Frame.

Der Audio‑Frame ist sowohl Ziel des Effekts als auch Ziel des Befehls. Dadurch wird die Abspiel‑Anforderung mit der eingebetteten Aufnahme verknüpft; ein reiner Befehls‑String identifiziert nicht, welches Medienobjekt zu steuern ist. Der Effekt ist so konfiguriert, dass er bei einem Klick während der Bildschirmpräsentation startet.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    with open("sample.wav", "rb") as audio_stream:
        audio_frame = slide.shapes.add_audio_frame_embedded(100, 100, 40, 40, audio_stream)

    effect = slide.timeline.main_sequence.add_effect(audio_frame, slides.animation.EffectType.MEDIA_PLAY, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    command = factory.create_command_effect()
    command.type = slides.animation.CommandEffectType.CALL
    command.command_string = "play"
    command.shape_target = audio_frame

    effect.behaviors.add(command)

    presentation.save("command.pptx", slides.export.SaveFormat.PPTX)
```

Speichern legt den Befehl in `command.pptx` ab; die Aufnahme wird nicht abgespielt. Für die Wiedergabe ist ein Präsentations‑Player nötig, der den Befehl und sein Medienziel unterstützt.

## **Die Verhaltens‑Sammlung verwalten**

[BehaviorCollection](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/) unterstützt [add](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/add/), [insert](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/insert/), [remove](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/remove/) und [remove_at](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/remove_at/). Dieses Beispiel öffnet `rotation.pptx`, fügt Skalierung hinzu, verschiebt sie vor die Drehung und entfernt die Drehung. Das Entfernen und erneute Einfügen desselben Objekts ändert dessen gespeicherte Position, ohne eine Kopie anzulegen.

Die Bearbeitungssequenz ändert die Sammlung von Drehung‑Skalierung zu Skalierung‑Drehung und schließlich nur noch Skalierung. Indizes beziehen sich auf die aktuelle Sammlung, sodass das Entfernen den neuen Index der Drehung nach der Neuordnung verwendet. Die abschließende Aufzählung bestätigt, welches Verhalten gespeichert wird.

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation("rotation.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]
    behaviors = effect.behaviors

    factory = slides.animation.BehaviorFactory()
    scale = factory.create_scale_effect()
    scale.to = draw.PointF(125, 125)
    scale.timing.duration = 2

    behaviors.add(scale)
    behaviors.remove(scale)
    behaviors.insert(0, scale)
    behaviors.remove_at(1)

    for behavior in behaviors:
        print(type(behavior).__name__)

    presentation.save("collection-edited.pptx", slides.export.SaveFormat.PPTX)
```

Die Ausgabe ist `ScaleEffect`: Nur die Skalierung bleibt erhalten. Die Reihenfolge der Sammlung bestimmt nicht automatisch das sequentielle Abspielen. Löschen Sie die Sammlung nur, wenn Sie alle Vorgänge ersetzen wollen.

## **Verhaltens‑Timing konfigurieren**

[Behavior.timing](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behavior/timing/) gibt [Timing](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/) frei, unabhängig von [Effect.timing](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/timing/). Das Effekt‑Timing plant den umgebenden Effekt; das Verhaltens‑Timing beschreibt einen Vorgang darin.

### **Dauer, Verzögerung, Wiederholung und Beschleunigung festlegen**

Öffnen Sie `rotation.pptx` und setzen Sie [duration](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/duration/) sowie [trigger_delay_time](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/trigger_delay_time/) in Sekunden, dann konfigurieren Sie [repeat_count](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_count/). [accelerate](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/accelerate/) und [decelerate](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/decelerate/) sind Bruchteile der Dauer; ihre Summe darf höchstens 1 betragen.

Die Eingabedatei ist jene, die im Drehungs‑Beispiel erstellt wurde, wobei das erste Verhalten eine Drehung ist. Dieses Beispiel ändert nur das Timing dieses Verhaltens; der 90‑Grad‑Winkel bleibt unverändert. Winkel und Timing getrennt zu halten erleichtert die Anpassung des Tempos, ohne die Animation neu zu bauen.

```python
import aspose.slides as slides

with slides.Presentation("rotation.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]

    rotation = effect.behaviors[0]
    rotation.timing.duration = 2
    rotation.timing.trigger_delay_time = 0.5
    rotation.timing.repeat_count = 3
    rotation.timing.accelerate = 0.2
    rotation.timing.decelerate = 0.2

    presentation.save("timing.pptx", slides.export.SaveFormat.PPTX)
```

Das Verhalten verwendet eine Dauer von zwei Sekunden, eine halbe Sekunde Verzögerung und eine Wiederholungszahl von 3. Die ersten und letzten 20 % der Dauer werden für Beschleunigung bzw. Verzögerung genutzt.

Weitere Wiederholungs‑Richtlinien umfassen [repeat_duration](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_duration/), [repeat_until_end_slide](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_until_end_slide/) und [repeat_until_next_click](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_until_next_click/); wählen Sie eine Richtlinie, anstatt alle gleichzeitig zu aktivieren. [auto_reverse](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/auto_reverse/) spielt die Animation nach dem Vorwärtslauf rückwärts. Beschleunigung und Verzögerung gelten für kontinuierliche Änderungen, nicht für diskrete Zuweisungen oder Befehle.

## **Einen Bewegungspfad erstellen**

Verwenden Sie [create_motion_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_motion_effect/), um Bewegung zu erzeugen. Ihre [from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/from_/), [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/to/) und [by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/by/) beschreiben prozentbasierte Koordinaten oder Offsets. Für eine editierbare Route erstellen Sie ein [MotionPath](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/) und weisen es [MotionEffect.path](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/path/) zu. [MotionPath](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/) speichert die Pfad‑Befehle.

[MotionCommandPathType](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncommandpathtype/) wählt die Operation:

| Command | Points | Meaning |
| --- | --- | --- |
| MOVE_TO | One | Startposition festlegen. |
| LINE_TO | One | Entlang einer geraden Strecke zum Endpunkt bewegen. |
| CURVE_TO | Three | Einer kubischen Kurve folgen, definiert durch zwei Kontrollpunkte und einen Endpunkt. |
| CLOSE_LOOP | None | Zum Startpunkt zurückkehren. |
| END | None | Pfad beenden. |

[MotionPathPointsType](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpathpointstype/) beschreibt Eigenschaften der Punktbearbeitung, wie Ecken‑ oder Glättungspunkte. Es ersetzt nicht den Befehlstyp. Verwenden Sie für das Kurven‑Beispiel einen Curve‑Punktetyp und für gerade Segmente einen Corner‑Punktetyp.

Pfad‑Koordinaten sind auf die Folienabmessungen normalisiert: Eine X‑Verschiebung von 0,25 entspricht einem Viertel der Folienbreite, nicht 0,25 Punkten. Positive Y‑Werte verlaufen nach unten. Absolute Befehle geben Positionen im Pfad‑Koordinatensystem an; relative Befehle geben Offsets zur aktuellen Position an. Dies ist getrennt von [origin](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/origin/), das den Referenzrahmen des Pfads wählt, und [path_edit_mode](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/path_edit_mode/), das steuert, wie sich der Pfad bewegt, wenn die Form verschoben wird.

### **Geraden Pfad erzeugen**

Erzeugen Sie ein Bewegungs‑Verhalten mit einem Startpunkt, einem geraden Segment und einem End‑Befehl. [MotionPath.add](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/add/) nimmt den Befehlstyp, seine Punkte, den Punktetyp und ein Flag für relative Koordinaten entgegen.

Der Start‑Befehl legt (0, 0) fest, und die Linie endet bei (0.25, 0), wodurch die Route eine horizontale Verschiebung von einem Viertel der Folienbreite erhält. Der End‑Befehl hat keine Koordinatenpunkte. Sobald der Pfad zugewiesen ist, verbindet das Hinzufügen des Bewegungs‑Verhaltens zum Effekt diese Route mit dem Rechteck.

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 160, 80)

    effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.PATH_RIGHT, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    motion = factory.create_motion_effect()
    motion.origin = slides.animation.MotionOriginType.LAYOUT
    motion.timing.duration = 2

    path = slides.animation.MotionPath()
    path.add(slides.animation.MotionCommandPathType.MOVE_TO, [draw.PointF(0, 0)], slides.animation.MotionPathPointsType.AUTO, False)
    path.add(slides.animation.MotionCommandPathType.LINE_TO, [draw.PointF(0.25, 0)], slides.animation.MotionPathPointsType.CORNER, False)
    path.add(slides.animation.MotionCommandPathType.END, [], slides.animation.MotionPathPointsType.NONE, False)

    motion.path = path
    effect.behaviors.add(motion)

    presentation.save("motion.pptx", slides.export.SaveFormat.PPTX)
```

`motion.pptx` enthält ein Bewegungs‑Verhalten mit drei Pfad‑Befehlen. Die folgenden Datei‑Bearbeitungs‑Beispiele gehen von dieser bekannten Struktur aus.

### **Absolute und relative Koordinaten vergleichen**

Diese beiden Pfad‑Objekte beschreiben dieselbe Route. Der absolute Befehl endet bei (0.3, 0.1); der relative Befehl addiert (0.1, 0.1) zur aktuellen Position (0.2, 0).

Beide Pfade starten an derselben Position. Für die relative Linie addieren Sie die X‑ und Y‑Offsets zur aktuellen Position, um den Endpunkt zu erhalten; für die absolute Linie lesen Sie den Endpunkt direkt. Das Umschalten des Flags ohne Umrechnung der Koordinaten würde eine andere Route ergeben.

```python
import aspose.pydrawing as draw
import aspose.slides as slides

absolute_path = slides.animation.MotionPath()
absolute_path.add(slides.animation.MotionCommandPathType.MOVE_TO, [draw.PointF(0.2, 0)], slides.animation.MotionPathPointsType.AUTO, False)
absolute_path.add(slides.animation.MotionCommandPathType.LINE_TO, [draw.PointF(0.3, 0.1)], slides.animation.MotionPathPointsType.CORNER, False)

relative_path = slides.animation.MotionPath()
relative_path.add(slides.animation.MotionCommandPathType.MOVE_TO, [draw.PointF(0.2, 0)], slides.animation.MotionPathPointsType.AUTO, False)
relative_path.add(slides.animation.MotionCommandPathType.LINE_TO, [draw.PointF(0.1, 0.1)], slides.animation.MotionPathPointsType.CORNER, True)
```

Weisen Sie entweder den absoluten oder den relativen Pfad einem Bewegungs‑Verhalten zu, um ihn in einer Präsentation zu verwenden. Das abschließende boolesche Argument wählt relative Koordinaten für diesen Befehl aus.

<!-- visual-explanation:custom-animation:start -->
[![Entsprechende Routen starten bei .2,0 und enden bei .3,.1, entweder mit absolutem Endpunkt oder relativem .1,.1 Offset.](visual-custom-animation-2b5c03cbaedf.svg)](visual-custom-animation-2b5c03cbaedf.svg)

*Beide Pfad‑Befehle enden bei (0.3, 0.1). Der absolute Befehl gibt diesen Endpunkt an; der relative Befehl addiert (0.1, 0.1) zur aktuellen Position (0.2, 0). Die Diagramme zeigen Pfad‑Koordinaten‑Arithmetik, nicht gemessene Folienpixel.*
<!-- visual-explanation:custom-animation:end -->

### **Eine Linie durch eine Kurve ersetzen**

Öffnen Sie `motion.pptx` und ersetzen Sie dessen Linien‑Befehl durch eine kubische Kurve. Geben Sie zuerst die beiden Kontrollpunkte an, gefolgt vom Endpunkt.

Die Startposition wird durch den vorhergehenden Befehl bereitgestellt. Die ersten beiden Punkte formen die Kurve, der dritte ist ihr Ziel; sie sind nicht drei aufeinanderfolgende Ziele. Das gleichzeitige Aktualisieren von Befehlstyp, Punkt‑Bearbeitungs‑Typ und Punkt‑Array hält das Segment konsistent zur neuen Geometrie.

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation("motion.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]
    motion = effect.behaviors[0]

    path = motion.path
    path[1].command_type = slides.animation.MotionCommandPathType.CURVE_TO
    path[1].points_type = slides.animation.MotionPathPointsType.CURVE_SMOOTH
    path[1].points = [draw.PointF(0.1, 0), draw.PointF(0.2, 0.1), draw.PointF(0.3, 0.1)]

    presentation.save("curve.pptx", slides.export.SaveFormat.PPTX)
```

Der Pfad in `curve.pptx` hat weiterhin drei Befehle; sein mittlerer Befehl definiert jetzt eine Kurve.

## **Einen gespeicherten Pfad inspizieren und bearbeiten**

Jeder [MotionCmdPath](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/) stellt [points](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/points/), [command_type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/command_type/), [points_type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/points_type/) und [is_relative](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/is_relative/) bereit. Die folgenden Beispiele verwenden den bekannten Drei‑Befehl‑Pfad in `motion.pptx`. Für beliebige Eingaben lokalisieren Sie zunächst den gewünschten Effekt und prüfen Sie Befehlstypen und Punktzahlen, bevor Sie per Index editieren.

### **Befehle und Koordinaten auslesen**

Lesen Sie den Pfad, ohne ihn zu ändern. End‑ und Close‑Loop‑Befehle benötigen keine Punkte, daher sollte ein `None`‑Punkt‑Array erlaubt sein.

Die Ausgabe paart jeden Befehl mit seinem relative‑Koordinate‑Flag, bevor die Punkte aufgelistet werden. So können Sie einen Endpunkt von einem Offset unterscheiden, bevor Sie den Pfad ändern. Eine Kurve würde drei Punkte listen, während die gerade Linie in dieser Datei nur einen Punkt auflistet.

```python
import aspose.slides as slides

with slides.Presentation("motion.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]
    motion = effect.behaviors[0]

    for segment in motion.path:
        print(f"{segment.command_type}, relative: {segment.is_relative}")
        if segment.points is not None:
            for point in segment.points:
                print(f"X={point.x}, Y={point.y}")
```

Das Listing enthält einen Startpunkt, eine absolute Linie, die bei (0.25, 0) endet, und einen End‑Befehl.

### **Einen Endpunkt ändern**

Öffnen Sie `motion.pptx` und ersetzen Sie das Punkt‑Array der Linie, um deren Endpunkt zu verschieben.

Im Eingabefile ist Index 0 der Start‑Befehl und Index 1 die Linie. Das Ersetzen des einzelnen Punktes der Linie ändert ihr Ziel, ohne Befehlstyp, Timing oder Position in der Sammlung zu ändern. Da der Befehl absolute Koordinaten verwendet, gibt das neue Paar eine Position statt eines Offsets an.

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation("motion.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]

    motion = effect.behaviors[0]
    motion.path[1].points = [draw.PointF(0.4, 0.1)]

    presentation.save("motion-endpoint.pptx", slides.export.SaveFormat.PPTX)
```

Die Linie in `motion-endpoint.pptx` endet bei (0.4, 0.1); die Originaldatei bleibt unverändert.

### **Ein Segment ersetzen**

Verwenden Sie [insert](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/insert/) und [remove_at](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/remove_at/), um die Linie in `motion.pptx` zu ersetzen. Das Einfügen verschiebt die alte Linie auf Index 2.

Damit wird demonstriert, dass ein Befehls‑Objekt ersetzt wird, anstatt seine vorhandenen Koordinaten zu editieren. Nach dem Einfügen enthält die Sammlung temporär den Start‑Befehl, die neue Linie, die alte Linie und den End‑Befehl. Das Entfernen von Index 2 verwirft die alte Linie und lässt die neue Route bestehen.

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation("motion.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]
    motion = effect.behaviors[0]

    path = motion.path
    path.insert(1, slides.animation.MotionCommandPathType.LINE_TO, [draw.PointF(0.2, 0.1)], slides.animation.MotionPathPointsType.CORNER, False)
    path.remove_at(2)

    presentation.save("motion-edited.pptx", slides.export.SaveFormat.PPTX)
```

Der gespeicherte Pfad hat weiterhin drei Befehle, wobei die neue Linie bei (0.2, 0.1) endet und der End‑Befehl zuletzt steht.

## **Ein bestehendes Verhalten ändern und überprüfen**

Wenn der Index eines Verhaltens unbekannt ist, wählen Sie es nach Typ aus. Dieses Beispiel öffnet `rotation.pptx`, findet den [RotationEffect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/), ändert den Winkel und prüft den gespeicherten Wert nach erneutem Öffnen.

Der Typ‑Check lässt die Schleife Verhaltensweisen überspringen, die keine Drehungen sind. Der zweite Ladevorgang liest die gespeicherte Datei in ein separates Präsentations‑Objekt ein, sodass der Vergleich persistente Daten prüft und nicht den noch im Speicher gehaltenen Wert. Dieses Beispiel geht weiterhin davon aus, dass der bekannte Effekt zuerst in der Hauptsequenz steht; das Auswählen eines Verhaltens nach Typ findet nicht zwingend den korrekten Effekt in einer beliebigen Präsentation.

```python
import aspose.slides as slides

with slides.Presentation("rotation.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]

    for behavior in effect.behaviors:
        if isinstance(behavior, slides.animation.RotationEffect):
            behavior.by = 180

    presentation.save("rotation-edited.pptx", slides.export.SaveFormat.PPTX)

with slides.Presentation("rotation-edited.pptx") as reopened:
    saved_effect = reopened.slides[0].timeline.main_sequence[0]

    for behavior in saved_effect.behaviors:
        if isinstance(behavior, slides.animation.RotationEffect):
            print(f"Rotation preserved: {abs(behavior.by - 180) < 0.001}")
```

Die Ausgabe lautet `Rotation preserved: True`. Nutzen Sie dasselbe Typ‑Prüfmuster für andere Verhaltensweisen. Für eine vollständige Erhaltungs‑Prüfung vergleichen Sie Ziel‑Form, Effekt, Verhaltenstypen und Reihenfolge, Timing und Pfad‑Befehle. Verwenden Sie eine numerische Toleranz für Gleitkomma‑Werte. Für eine Präsentation mit unbekannter Animations‑Struktur siehe [Read Shape Animations](/slides/de/python-net/shape-animation/#read-shape-animations) für die Traversierung von Haupt‑ und interaktiven Sequenzen.

## **Verhaltensreihenfolge, Vorgaben und Wiedergabe**

Die Reihenfolge in [BehaviorCollection](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/) ist die gespeicherte Reihenfolge der Vorgänge eines Effekts. Sie ist nicht eine Wiedergabeliste, in der jedes Verhalten automatisch auf das vorherige wartet. Timing und der umgebende Effekt bestimmen die Planung. Verhaltensweisen können sich überlappen, und Vorgänge am selben Property können über [additive](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behavior/additive/) und [accumulate](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behavior/accumulate/) interagieren. Verwenden Sie nicht allein das Neuordnen der Sammlung, um „verschieben, dann drehen“ zu planen; nutzen Sie explizites Timing oder separate Effekte, wie in [Formanimation](/slides/de/python-net/shape-animation/) beschrieben.

Der [type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/type/) und [subtype](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/subtype/) des Effekts beschreiben dessen Vorgabe. Sie stellen keine vollständige Beschreibung eines bearbeiteten Verhaltensbaums dar. Wählen Sie Vorgabe und Subtyp, bevor Sie Verhaltensweisen anpassen: Das Ändern der Vorgabe kann die Sammlung neu aufbauen und Ihre benutzerdefinierten Vorgänge verwerfen. Beispielsweise kann das Ändern eines angepassten Spin‑Effekts zu Fade dessen Dreh‑Verhalten durch Set‑ und Filter‑Verhalten ersetzen. Prüfen Sie die Sammlung erneut, nachdem Sie Vorgabe oder Subtyp geändert haben. Das Löschen von Vorgabe‑Verhalten kann auch Sichtbarkeits‑ oder Initialisierungs‑Vorgänge entfernen, die die Vorgabe benötigt. Die Beispiele verwenden bewusst sichtbare Formen und ersetzen die Verhaltensweisen; sie rekonstruieren nicht die Implementierung jeder Vorgabe.

## **Format‑Kompatibilität**

Ein erhaltenes Verhaltens‑Baum garantiert nicht identische Wiedergabe in jedem Viewer oder Export‑Renderer. Prüfen Sie die gespeicherten Daten und die gerenderte Ausgabe separat.

| Format oder Ausgabe | Was zu prüfen ist |
| --- | --- |
| PPTX | Verwenden Sie dies als primäres Format für die Beispiele. Öffnen Sie die Datei erneut, um den editierbaren Verhaltens‑Baum zu prüfen, und testen Sie anschließend die Wiedergabe in der gewünschten PowerPoint‑Version. |
| PPT | Das legacy‑binäre Format kann von PPTX abweichen. Testen Sie einen separaten Speicher‑ und Wieder‑Öffnungs‑Zyklus sowie die Wiedergabe; schließen Sie keine generelle Unterstützung für jede benutzerdefinierte Kombination aus einem erfolgreichen PPTX‑Ergebnis. |
| PDF, PNG, JPEG und andere statische Folien‑Bilder | Enthalten eine statische Folien‑Darstellung, keine abspielbare Verhaltens‑Zeitleiste oder garantierten finalen Animations‑Frame. |
| [HTML5](/slides/de/python-net/export-to-html5/) | Kann unterstützte Animationen abspielen, wenn Formanimation in den Export‑Optionen aktiviert ist. Testen Sie benutzerdefinierte Kombinationen im Browser. |
| [Animated GIF](/slides/de/python-net/convert-powerpoint-to-animated-gif/) | Speichert gerenderte Frames, nicht editierbare Verhaltensweisen oder klick‑gesteuerte Interaktionen. Prüfen Sie die tatsächlich gerenderte Bewegung. |
| [Video](/slides/de/python-net/convert-powerpoint-to-video/) | Rendert Animations‑Frames und kodiert sie als Video. Unterstützung ist auf die vom Renderer [unterstützten Animationen und Effekte](/slides/de/python-net/convert-powerpoint-to-video/#supported-animations-and-effects) beschränkt; Befehle und interaktive Ereignisse werden nicht zu einer editierbaren Zeitleiste. |

## **FAQ**

**Warum enthält mein Effekt Verhaltensweisen, bevor ich welche hinzugefügt habe?**

Das Erzeugen eines vordefinierten Effekts kann dessen zugrunde liegende Vorgänge erzeugen. Inspizieren Sie diese, bevor Sie entscheiden, die Vorgabe zu erweitern oder deren Verhaltensweisen zu ersetzen.

**Bewirkt das Verschieben eines Verhaltens an den Anfang, dass es zuerst abgespielt wird?**

Nicht zwingend. Die Reihenfolge der Sammlung ersetzt nicht das Timing. Prüfen Sie Verzögerungen, Dauern und Interaktionen zwischen Vorgängen am selben Property.

**Warum hat ein End‑Befehl keine Punkte?**

Er markiert das Ende des Pfads und benötigt keine Koordinaten. Achten Sie beim Inspizieren eines Pfads aus einer Datei auf ein `None`‑Punkt‑Array.

**Reicht ein erfolgreicher Rundlauf aus, um die Wiedergabe zu bestätigen?**

Nein. Das erneute Öffnen bestätigt das Erhalten der geprüften Eigenschaften. Testen Sie den Präsentations‑Player oder den animierten Export separat, um das visuelle Verhalten zu verifizieren.