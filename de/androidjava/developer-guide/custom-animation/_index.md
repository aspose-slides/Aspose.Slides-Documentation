---
title: Erstellen und Modifizieren benutzerdefinierter Animationsverhalten auf Android
linktitle: Benutzerdefinierte Animation
type: docs
weight: 151
url: /de/androidjava/custom-animation/
keywords:
- benutzerdefinierte Animation
- Animationsverhalten
- Bewegungspfad
- PowerPoint
- Präsentation
- Android
- Java
- Aspose.Slides
description: "Erstellen, inspizieren und modifizieren benutzerdefinierte Animationsverhalten und editierbare Bewegungspfade in PowerPoint‑Präsentationen mit Aspose.Slides für Android via Java."
---
## **Übersicht**

Benutzerdefinierte Animationsverhalten ermöglichen die Steuerung einzelner Vorgänge innerhalb eines Animationseffekts, z. B. das Ändern einer Farbe, das Drehen einer Form oder das Folgen eines editierbaren Bewegungspfads. Dieser Leitfaden zeigt, wie Verhaltensweisen erstellt und kombiniert, ihre Zeiten konfiguriert, vorhandene Animationen inspiziert und geändert sowie überprüft werden, dass ihre Eigenschaften das Speichern und erneute Öffnen einer Präsentation überstehen.

Für vordefinierte Effekte und Klick‑Trigger siehe [Formanimation](/slides/de/androidjava/shape-animation/).

## **Das Animationsmodell verstehen**

Eine Animation ist strukturiert als **Timeline → Sequence → Effect → Behaviors**:

- Die Methode [getTimeline](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibaseslide/#getTimeline--) gibt die Folientimeline zurück, die ihre Hauptsequenz und interaktive Sequenzen enthält.
- Ein [ISequence](https://reference.aspose.com/slides/androidjava/com.aspose.slides/isequence/) enthält Effekte, die ggf. unterschiedliche Formen ansprechen.
- Ein [IEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffect/) identifiziert Ziel‑Form, Vorgabe, Untertyp und Effektzeitplan.
- Die von [IEffect.getBehaviors](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffect/#getBehaviors--) zurückgegebene Sammlung enthält die Vorgänge, die den Effekt umsetzen: Farbwechsel, Bewegung, Drehung, Setzen einer Eigenschaft usw.

## **Einzelne Verhaltensweisen erstellen**

Rufen Sie [ISequence.addEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/isequence/#addEffect-com.aspose.slides.IShape-int-int-int-) auf, um einen Effekt zu erzeugen und auf die Sammlung [getBehaviors](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffect/#getBehaviors--) zuzugreifen. Eine Vorgabe kann diese Sammlung automatisch füllen. Behalten Sie deren Vorgänge bei, wenn Sie die Vorgabe erweitern, oder verwenden Sie [clear](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorcollection/#clear--), wenn Sie sie bewusst ersetzen.

[IBehaviorFactory](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorfactory/) erstellt die unten abgebildeten acht Verhaltensarten. Motion wird in [Build a Motion Path](#build-a-motion-path) behandelt. Jeder Schnipsel enthält seine Imports; platzieren Sie die ausführbaren Anweisungen innerhalb einer Methode. Spätere Bearbeitungsbeispiele geben an, welche Ausgabedatei sie verwenden. Auf Android ersetzen Sie die Beispiel‑Dateinamen durch vollständige Pfade in einem für die App zugänglichen Verzeichnis, z. B. im Dateiverzeichnis Ihrer App.

### **Drehung**

Verwenden Sie [createRotationEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorfactory/#createRotationEffect--) zum Erzeugen einer Drehung. [getBy](https://reference.aspose.com/slides/androidjava/com.aspose.slides/irotationeffect/#getBy--) gibt einen relativen Winkel in Grad an; [getFrom](https://reference.aspose.com/slides/androidjava/com.aspose.slides/irotationeffect/#getFrom--) und [getTo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/irotationeffect/#getTo--) geben Endpunkte an.

Das Beispiel beginnt mit einem Spin‑Effekt, ersetzt dessen Vorgabevorgänge durch ein Dreh‑Verhalten und gibt diesem Vorgang eine Dauer von zwei Sekunden. Ein relativer Winkel von 90 Grad entspricht einem Vierteldrehung aus der Ausgangsausrichtung der Form, sodass kein expliziter Anfangswinkel nötig ist.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Spin, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    IRotationEffect rotation = factory.createRotationEffect();
    rotation.setBy(90f);
    rotation.getTiming().setDuration(2f);

    effect.getBehaviors().add(rotation);

    presentation.save("rotation.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`rotation.pptx` enthält eine Form und ein Dreh‑Verhalten. Die unten gezeigten Beispiele für Sammlung, Timing und Dreh‑Bearbeitung verwenden diese Datei.

### **Skalierung**

Verwenden Sie [createScaleEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorfactory/#createScaleEffect--) mit X/Y‑Prozentwerten: [getFrom](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iscaleeffect/#getFrom--) und [getTo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iscaleeffect/#getTo--) beschreiben die Start‑ bzw. Endgröße, während [getBy](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iscaleeffect/#getBy--) eine relative Änderung angibt. Hier bedeutet 100 % die Originalgröße.

Das Beispiel vergrößert beide Dimensionen von 100 % auf 125 % über zwei Sekunden. Gleichmäßige horizontale und vertikale Prozentsätze erhalten das Seitenverhältnis der Form; unterschiedliche Prozentsätze würden eine Dimension stärker strecken als die andere.

```java
import com.aspose.slides.*;
import android.graphics.PointF;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.GrowShrink, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    IScaleEffect scale = factory.createScaleEffect();
    scale.setFrom(new PointF(100, 100));
    scale.setTo(new PointF(125, 125));
    scale.getTiming().setDuration(2f);

    effect.getBehaviors().add(scale);

    presentation.save("scale.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Farbe**

Wählen Sie, wie PowerPoint zwischen den [getFrom](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icoloreffect/#getFrom--)‑ und [getTo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icoloreffect/#getTo--)‑Füllfarben interpoliert, mit [IColorEffect.setColorSpace](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icoloreffect/#setColorSpace-int-). [ColorSpace.RGB](https://reference.aspose.com/slides/androidjava/com.aspose.slides/colorspace/#RGB) interpoliert die Rot‑, Grün‑ und Blau‑Kanäle. HSL verwendet Farbton, Sättigung und Helligkeit. Für HSL wählt [IColorEffect.setDirection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icoloreffect/#setDirection-int-) den [clockwise or counterclockwise](https://reference.aspose.com/slides/androidjava/com.aspose.slides/colordirection/) Pfad um das Farbkreisspektrum. Beide Richtungen laufen vom Start‑ zur Endfarbe, während die Form an Ort und Stelle bleibt.

Das Beispiel nutzt [createColorEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorfactory/#createColorEffect--) um die Füllung von drei Rechtecken von Rot nach Blau zu animieren. Alle drei starten gemeinsam und laufen sechs Sekunden lang.

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IBehaviorFactory factory = new BehaviorFactory();

    String[] labels = { "RGB", "HSL clockwise", "HSL counterclockwise" };
    int[] spaces = { ColorSpace.RGB, ColorSpace.HSL, ColorSpace.HSL };
    int[] directions = { ColorDirection.Clockwise, ColorDirection.Clockwise, ColorDirection.CounterClockwise };

    int x = 30;
    for (int i = 0; i < labels.length; i++) {
        IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, x, 190, 210, 120);
        shape.addTextFrame(labels[i]);
        shape.getFillFormat().setFillType(FillType.Solid);
        shape.getFillFormat().getSolidFillColor().setColor(Color.RED);

        IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.ChangeFillColor, EffectSubtype.None, EffectTriggerType.WithPrevious);
        effect.getBehaviors().clear();

        IColorEffect color = factory.createColorEffect();
        color.getProperties().add(BehaviorProperty.getFillColor().getValue());
        color.getFrom().setColor(Color.RED);
        color.getTo().setColor(Color.BLUE);
        color.setColorSpace(spaces[i]);
        color.setDirection(directions[i]);
        color.getTiming().setDuration(6f);
        effect.getBehaviors().add(color);

        x += 225;
    }

    presentation.save("color-spaces.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Öffnen Sie `color-spaces.pptx` in PowerPoint und drücken Sie **F5**, um die Bildschirmpräsentation zu starten. Beobachten Sie die Füllungen in der Mitte des Übergangs. Das RGB‑Rechteck durchläuft dunkles Lila, das im Uhrzeigersinn drehende HSL‑Rechteck Grün und das gegen den Uhrzeigersinn drehende HSL‑Rechteck helles Magenta.

![Drei Rechtecke, die in PowerPoint von Rot nach Blau über dunkles Lila, Grün bzw. Magenta wechseln.](color-spaces.gif)

### **Filter**

Verwenden Sie [createFilterEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorfactory/#createFilterEffect--) um einen Wisch‑Effekt auszuwählen. [getType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifiltereffect/#getType--), [getSubtype](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifiltereffect/#getSubtype--), und [getReveal](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifiltereffect/#getReveal--) geben Filter, Richtung und ob die Form gezeigt oder verborgen werden soll, an.

Dieses Beispiel konfiguriert einen zweisekündigen Wisch, der die Form mit dem Rechts‑Richtung‑Untertyp offenbart. Die Filtereinstellungen gehören zum Verhalten innerhalb des Effekts, daher werden sie nach dem Entfernen der ursprünglichen Vorgabevorgänge konfiguriert.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Wipe, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    IFilterEffect filter = factory.createFilterEffect();
    filter.setType(FilterEffectType.Wipe);
    filter.setSubtype(FilterEffectSubtype.Right);
    filter.setReveal(FilterEffectRevealType.In);
    filter.getTiming().setDuration(2f);

    effect.getBehaviors().add(filter);

    presentation.save("filter.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Eigenschaft**

Verwenden Sie [createPropertyEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorfactory/#createPropertyEffect--) um die Undurchsichtigkeit zu animieren. [getFrom](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ipropertyeffect/#getFrom--), [getTo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ipropertyeffect/#getTo--), und [getBy](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ipropertyeffect/#getBy--) sind Zeichenketten, die mit [getValueType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ipropertyeffect/#getValueType--) und [getCalcMode](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ipropertyeffect/#getCalcMode--) interpretiert werden. Wählen Sie Endpunkte oder einen relativen Versatz, anstatt alle drei unkritisch zu setzen.

Hier ist das ausgewählte Attribut Undurchsichtigkeit, und die numerischen Zeichenketten stellen eine Änderung von 25 % Undurchsichtigkeit zu voller Undurchsichtigkeit dar. Lineare Interpolation beschreibt einen graduellen Übergang zwischen diesen Werten. Wenn Sie dieses Beispiel auf ein anderes Attribut anwenden, wählen Sie geeigneten Wertetyp und Endwerte für dieses Attribut.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Fade, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    IPropertyEffect property = factory.createPropertyEffect();
    property.getProperties().add(BehaviorProperty.getStyleOpacity().getValue());
    property.setValueType(PropertyValueType.Number);
    property.setCalcMode(PropertyCalcModeType.Linear);
    property.setFrom("0.25");
    property.setTo("1");
    property.getTiming().setDuration(2f);

    effect.getBehaviors().add(property);

    presentation.save("property.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Setzen**

Verwenden Sie [createSetEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorfactory/#createSetEffect--) um die Sichtbarkeit über [getTo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iseteffect/#getTo--) zuzuweisen. Ein Set‑Verhalten interpoliert nicht zwischen Endpunkten.

Das Beispiel wählt das Sichtbarkeits‑Attribut und weist die Zeichenkette `visible` zu, wenn das Verhalten ausgeführt wird. Das Rechteck ist in dieser Minimalpräsentation bereits sichtbar, sodass die Zuweisung allein möglicherweise keine offensichtliche visuelle Änderung bewirkt. Ein solches Vorgehen ist nützlich als Teil eines größeren Effekts, der auch steuert, wann die Form verborgen oder sichtbar wird.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Appear, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    ISetEffect set = factory.createSetEffect();
    set.getProperties().add(BehaviorProperty.getStyleVisibility().getValue());
    set.setTo("visible");

    effect.getBehaviors().add(set);

    presentation.save("set.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Befehl**

Verwenden Sie [createCommandEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorfactory/#createCommandEffect--) und konfigurieren Sie [getType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icommandeffect/#getType--), [getCommandString](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icommandeffect/#getCommandString--), und [getShapeTarget](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icommandeffect/#getShapeTarget--). Legen Sie eine WAV‑Aufnahme namens `sample.wav` im Arbeitsverzeichnis ab. Dieses Beispiel bettet sie mit [addAudioFrameEmbedded](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addAudioFrameEmbedded-float-float-float-float-java.io.InputStream-) ein und hängt einen Abspielbefehl an den Audio‑Frame an.

Der Audio‑Frame ist sowohl Ziel des Effekts als auch Ziel des Befehls. Dadurch wird das Abspiel‑Anliegen mit der eingebetteten Aufnahme verknüpft; eine reine Befehlszeichenkette identifiziert nicht, welches Medienelement zu steuern ist. Der Effekt ist so konfiguriert, dass er während der Bildschirmpräsentation bei einem Klick startet.

```java
import com.aspose.slides.*;
import java.io.FileInputStream;
import java.io.IOException;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    try (FileInputStream audioStream = new FileInputStream("sample.wav")) {
        IAudioFrame audioFrame = slide.getShapes().addAudioFrameEmbedded(100, 100, 40, 40, audioStream);

        IEffect effect = slide.getTimeline().getMainSequence().addEffect(audioFrame, EffectType.MediaPlay, EffectSubtype.None, EffectTriggerType.OnClick);
        effect.getBehaviors().clear();

        IBehaviorFactory factory = new BehaviorFactory();
        ICommandEffect command = factory.createCommandEffect();
        command.setType(CommandEffectType.Call);
        command.setCommandString("play");
        command.setShapeTarget(audioFrame);

        effect.getBehaviors().add(command);

        presentation.save("command.pptx", SaveFormat.Pptx);
    } catch (IOException exception) {
        System.out.println("Unable to read sample.wav: " + exception.getMessage());
    }
} finally {
    presentation.dispose();
}
```

Das Speichern legt den Befehl in `command.pptx` ab; die Aufnahme wird nicht abgespielt. Die Wiedergabe erfordert einen Präsentations‑Player, der den Befehl und sein Medienziel unterstützt.

## **Die Verhaltenssammlung verwalten**

[IBehaviorCollection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorcollection/) unterstützt [add](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorcollection/#add-com.aspose.slides.IBehavior-), [insert](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorcollection/#insert-int-com.aspose.slides.IBehavior-), [remove](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorcollection/#remove-com.aspose.slides.IBehavior-), und [removeAt](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorcollection/#removeAt-int-). Dieses Beispiel öffnet `rotation.pptx`, fügt Skalierung hinzu, verschiebt sie vor die Drehung und entfernt die Drehung. Das Entfernen und erneute Einfügen desselben Objekts ändert dessen gespeicherte Position, ohne eine Kopie zu erzeugen.

Die Reihe von Änderungen wandelt die Sammlung von Drehung‑Skalierung zu Skalierung‑Drehung und schließlich nur zu Skalierung um. Indizes beziehen sich auf die aktuelle Sammlung, sodass das Entfernen den neuen Index der Drehung nach der Neuordnung verwendet. Die abschließende Aufzählung bestätigt, welches Verhalten gespeichert wird.

```java
import com.aspose.slides.*;
import android.graphics.PointF;

Presentation presentation = new Presentation("rotation.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    IBehaviorCollection behaviors = effect.getBehaviors();

    IBehaviorFactory factory = new BehaviorFactory();
    IScaleEffect scale = factory.createScaleEffect();
    scale.setTo(new PointF(125, 125));
    scale.getTiming().setDuration(2f);

    behaviors.add(scale);

    behaviors.remove(scale);
    behaviors.insert(0, scale);
    behaviors.removeAt(1);

    for (IBehavior behavior : behaviors)
        System.out.println(behavior.getClass().getSimpleName());

    presentation.save("collection-edited.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Die Ausgabe ist `ScaleEffect`: Nur die Skalierung bleibt erhalten. Die Reihenfolge der Sammlung allein legt nicht fest, dass Verhaltensweisen nacheinander ausgeführt werden. Leeren Sie die Sammlung nur, wenn Sie alle Vorgänge ersetzen.

## **Verhaltens‑Timing konfigurieren**

[IBehavior.getTiming](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehavior/#getTiming--) gibt [ITiming](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itiming/) zurück, unabhängig von [IEffect.getTiming](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffect/#getTiming--). Der Effekt‑Timing plant den umgebenden Effekt; das Verhaltens‑Timing beschreibt einen Vorgang innerhalb dieses Effekts.

### **Dauer, Verzögerung, Wiederholung und Beschleunigung festlegen**

Öffnen Sie `rotation.pptx` und setzen Sie die Dauer ([getDuration](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itiming/#getDuration--)) sowie die Auslöser‑Verzögerungszeit ([getTriggerDelayTime](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itiming/#getTriggerDelayTime--)) in Sekunden, dann konfigurieren Sie die Wiederholungsanzahl über [setRepeatCount](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itiming/#setRepeatCount-float-). [getAccelerate](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itiming/#getAccelerate--) und [getDecelerate](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itiming/#getDecelerate--) sind Bruchteile der Dauer; halten Sie deren Summe höchstens bei 1.

Die Eingabedatei ist die im Drehungs‑Beispiel erstellte, wobei das erste Verhalten als Drehung bekannt ist. Dieses Beispiel ändert nur das Timing dieses Verhaltens; der 90‑Grad‑Winkel bleibt unverändert. Das getrennte Halten von Winkel und Timing erleichtert die Anpassung des Tempos, ohne die Animation neu zu bauen.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("rotation.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    IRotationEffect rotation = (IRotationEffect)effect.getBehaviors().get_Item(0);
    rotation.getTiming().setDuration(2f);
    rotation.getTiming().setTriggerDelayTime(0.5f);
    rotation.getTiming().setRepeatCount(3f);
    rotation.getTiming().setAccelerate(0.2f);
    rotation.getTiming().setDecelerate(0.2f);

    presentation.save("timing.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Das Verhalten nutzt eine zweisekündige Dauer, eine halbe Sekunde Verzögerung und eine Wiederholungsanzahl von 3. Die ersten und letzten 20 % seiner Dauer werden für Beschleunigung bzw. Verzögerung verwendet.

Weitere Wiederholungs‑Richtlinien umfassen [getRepeatDuration](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itiming/#getRepeatDuration--), [getRepeatUntilEndSlide](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itiming/#getRepeatUntilEndSlide--), und [getRepeatUntilNextClick](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itiming/#getRepeatUntilNextClick--); wählen Sie eine Richtlinie, anstatt alle zusammen zu aktivieren. [getAutoReverse](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itiming/#getAutoReverse--) spielt die Animation nach dem Vorwärtslauf rückwärts ab. Beschleunigung und Verzögerung gelten für kontinuierliche Änderungen, nicht für diskrete Zuweisungen oder Befehle.

## **Einen Bewegungspfad erstellen**

Verwenden Sie [createMotionEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorfactory/#createMotionEffect--) um Bewegung zu erzeugen. Seine [getFrom](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioneffect/#getFrom--), [getTo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioneffect/#getTo--), und [getBy](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioneffect/#getBy--) beschreiben prozentbasierte Koordinaten oder Offsets. Für einen editierbaren Weg erstellen Sie einen [MotionPath](https://reference.aspose.com/slides/androidjava/com.aspose.slides/motionpath/) und weisen ihn mit [IMotionEffect.setPath](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioneffect/#setPath-com.aspose.slides.IMotionPath-) zu. [IMotionPath](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotionpath/) speichert die Pfadbefehl‑Sequenz.

[MotionCommandPathType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/motioncommandpathtype/) wählt die Operation:

| Befehl | Punkte | Bedeutung |
| --- | --- | --- |
| MoveTo | One | Setzt die Ausgangsposition. |
| LineTo | One | Bewegt sich entlang eines geraden Segments zu dessen Endpunkt. |
| CurveTo | Three | Folgt einer kubischen Kurve, definiert durch zwei Kontrollpunkte und einen Endpunkt. |
| CloseLoop | None | Kehrt zur Ausgangsposition zurück. |
| End | None | Beendet den Pfad. |

[MotionPathPointsType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/motionpathpointstype/) beschreibt Eigenschaften der Punktbearbeitung, z. B. Eck‑ oder Glättungspunkte. Es ersetzt nicht den Befehlstyp. Verwenden Sie einen Kurven‑Punktetyp für das Kurven‑Beispiel unten und einen Eck‑Punktetyp für die geraden Segmente.

Pfadkoordinaten werden auf Folienmaße normalisiert: Eine X‑Verschiebung von 0.25 entspricht einem Viertel der Folienbreite, nicht 0.25 Punkten. Positives Y verläuft nach unten. Absolute Befehle geben Positionen im Pfad‑Koordinatensystem an; relative Befehle geben Offsets zur aktuellen Position an. Das ist getrennt von [getOrigin](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioneffect/#getOrigin--), das den Referenzrahmen des Pfades wählt, und [getPathEditMode](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioneffect/#getPathEditMode--), das steuert, wie sich der Pfad bewegt, wenn die Form bewegt wird.

### **Einen geraden Pfad erstellen**

Erzeugen Sie ein Bewegungs‑Verhalten mit einem Startpunkt, einem geraden Segment und einem End‑Befehl. [IMotionPath.add](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotionpath/#add-int-android.graphics.PointF---int-boolean-) nimmt den Befehlstyp, seine Punkte, den Punktetyp und ein Flag für relative Koordinaten.

Der Startbefehl legt (0, 0) fest, und die Linie endet bei (0.25, 0), wodurch die Route eine horizontale Verschiebung von einem Viertel der Folienbreite erhält. Der Endbefehl hat keine Koordinatenpunkte. Sobald der Pfad zugewiesen ist, verbindet das Hinzufügen des Bewegungs‑Verhaltens zum Effekt diese Route mit dem Rechteck.

```java
import com.aspose.slides.*;
import android.graphics.PointF;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.PathRight, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    IMotionEffect motion = factory.createMotionEffect();
    motion.setOrigin(MotionOriginType.Layout);
    motion.getTiming().setDuration(2f);

    IMotionPath path = new MotionPath();
    path.add(MotionCommandPathType.MoveTo, new PointF[] { new PointF(0, 0) }, MotionPathPointsType.Auto, false);
    path.add(MotionCommandPathType.LineTo, new PointF[] { new PointF(0.25f, 0) }, MotionPathPointsType.Corner, false);
    path.add(MotionCommandPathType.End, new PointF[0], MotionPathPointsType.None, false);

    motion.setPath(path);
    effect.getBehaviors().add(motion);

    presentation.save("motion.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`motion.pptx` enthält ein Bewegungs‑Verhalten mit drei Pfadbefehl‑Objekten. Die nachfolgenden Dateibearbeitungs‑Beispiele nutzen diese bekannte Struktur.

### **Absolute und relative Koordinaten vergleichen**

Diese beiden Pfadobjekte beschreiben dieselbe Route. Der absolute Befehl endet bei (0.3, 0.1); der relative Befehl addiert (0.1, 0.1) zur aktuellen Position, (0.2, 0).

Beide Pfade beginnen an derselben Position. Für die relative Linie addieren Sie deren X‑ und Y‑Offsets zur aktuellen Position, um den Endpunkt zu erhalten; bei der absoluten Linie lesen Sie den Endpunkt direkt. Das Wechseln des Flags ohne Konvertierung der Koordinaten würde eine andere Route beschreiben.

```java
import com.aspose.slides.*;
import android.graphics.PointF;

MotionPath absolutePath = new MotionPath();
absolutePath.add(MotionCommandPathType.MoveTo, new PointF[] { new PointF(0.2f, 0) }, MotionPathPointsType.Auto, false);
absolutePath.add(MotionCommandPathType.LineTo, new PointF[] { new PointF(0.3f, 0.1f) }, MotionPathPointsType.Corner, false);

MotionPath relativePath = new MotionPath();
relativePath.add(MotionCommandPathType.MoveTo, new PointF[] { new PointF(0.2f, 0) }, MotionPathPointsType.Auto, false);
relativePath.add(MotionCommandPathType.LineTo, new PointF[] { new PointF(0.1f, 0.1f) }, MotionPathPointsType.Corner, true);
```

Weisen Sie entweder Pfad einem Bewegungs‑Verhalten zu, um ihn in einer Präsentation zu verwenden. Das letzte boolesche Argument wählt relative Koordinaten für diesen Befehl.

### **Eine Linie durch eine Kurve ersetzen**

Öffnen Sie `motion.pptx` und ersetzen Sie dessen Linien‑Befehl durch eine kubische Kurve. Geben Sie zuerst die beiden Kontrollpunkte an, gefolgt vom Endpunkt.

Die Ausgangsposition wird durch den vorhergehenden Befehl bestimmt. Die ersten beiden Punkte formen die Kurve, während der dritte ihr Ziel ist; sie sind nicht drei aufeinanderfolgende Ziele. Das gleichzeitige Aktualisieren von Befehlstyp, Punkt‑Bearbeitungstyp und Punkt‑Array hält das Segment konsistent mit seiner neuen Geometrie.

```java
import com.aspose.slides.*;
import android.graphics.PointF;

Presentation presentation = new Presentation("motion.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    IMotionEffect motion = (IMotionEffect)effect.getBehaviors().get_Item(0);

    IMotionPath path = motion.getPath();
    path.get_Item(1).setCommandType(MotionCommandPathType.CurveTo);
    path.get_Item(1).setPointsType(MotionPathPointsType.CurveSmooth);
    path.get_Item(1).setPoints(new PointF[] { new PointF(0.1f, 0), new PointF(0.2f, 0.1f), new PointF(0.3f, 0.1f) });

    presentation.save("curve.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Der Pfad in `curve.pptx` hat weiterhin drei Befehle; sein mittlerer Befehl definiert nun eine Kurve.


<!-- visual-explanation:custom-animation:start -->
[![Oranger gerader Abschnitt endet bei .25,0; sein blauer kubischer Ersatz verwendet zwei beschriftete Kontrollpunkte und endet bei .3,.1.](visual-custom-animation-b1f00ab59d82.svg)](visual-custom-animation-b1f00ab59d82.svg)

*Die ursprüngliche Linie endet bei (0.25, 0). Ihr kubischer Ersatz nutzt Kontrollpunkte (0.1, 0) und (0.2, 0.1) und endet bei (0.3, 0.1). Der vorherige Befehl liefert den Start; Kontrollpunkte sind keine aufeinanderfolgenden Ziele.*
<!-- visual-explanation:custom-animation:end -->

## **Einen gespeicherten Pfad inspizieren und bearbeiten**

Jedes [IMotionCmdPath](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioncmdpath/) stellt [getPoints](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioncmdpath/#getPoints--), [getCommandType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioncmdpath/#getCommandType--), [getPointsType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioncmdpath/#getPointsType--), und [isRelative](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioncmdpath/#isRelative--) bereit. Die folgenden Beispiele nutzen den bekannten dreibefehligen Pfad in `motion.pptx`. Für beliebige Eingaben bestimmen Sie zunächst den gewünschten Effekt und prüfen Befehlstypen und Punkteanzahl, bevor Sie per Index bearbeiten.

### **Befehle und Koordinaten lesen**

Lesen Sie den Pfad, ohne ihn zu ändern. End‑ und Close‑Loop‑Befehle benötigen keine Punkte, daher sollte ein null‑Punkt‑Array zulässig sein.

Die Ausgabe paart jeden numerischen Befehlstyp mit seinem relativen‑Koordinaten‑Flag, bevor die Punkte aufgelistet werden. So können Sie vor dem Ändern des Pfads Endpunkte von Offsets unterscheiden. Eine Kurve würde drei Punkte listen, während die gerade Linie in dieser Datei nur einen Punkt enthält.

```java
import com.aspose.slides.*;
import android.graphics.PointF;

Presentation presentation = new Presentation("motion.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    IMotionEffect motion = (IMotionEffect)effect.getBehaviors().get_Item(0);

    IMotionPath path = motion.getPath();
    for (IMotionCmdPath segment : path)
    {
        System.out.println(segment.getCommandType() + ", relative: " + segment.isRelative());
        if (segment.getPoints() != null)
            for (PointF point : segment.getPoints())
                System.out.println("X=" + point.x + ", Y=" + point.y);
    }
} finally {
    presentation.dispose();
}
```

Die Auflistung enthält einen Startpunkt, eine absolute Linie, die bei (0.25, 0) endet, und einen End‑Befehl.

### **Einen Endpunkt ändern**

Öffnen Sie `motion.pptx` und ersetzen Sie das Punkt‑Array der Linie, um deren Endpunkt zu verschieben.

In der Eingabedatei ist Index 0 der Startbefehl und Index 1 die Linie. Das Ersetzen des einzelnen Punktes der Linie ändert ihr Ziel, ohne den Befehlstyp, das Timing oder die Position in der Sammlung zu verändern. Da der Befehl absolute Koordinaten verwendet, gibt das neue Paar eine Position an, nicht einen hinzugefügten Offset.

```java
import com.aspose.slides.*;
import android.graphics.PointF;

Presentation presentation = new Presentation("motion.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    IMotionEffect motion = (IMotionEffect)effect.getBehaviors().get_Item(0);
    motion.getPath().get_Item(1).setPoints(new PointF[] { new PointF(0.4f, 0.1f) });

    presentation.save("motion-endpoint.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Die Linie in `motion-endpoint.pptx` endet bei (0.4, 0.1); die Originaldatei bleibt unverändert.

### **Ein Segment ersetzen**

Verwenden Sie [insert](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotionpath/#insert-int-int-android.graphics.PointF---int-boolean-) und [removeAt](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotionpath/#removeAt-int-) zum Ersetzen der Linie in `motion.pptx`. Das Einfügen verschiebt die alte Linie zu Index 2.

Damit wird demonstriert, dass ein Befehlsobjekt ersetzt wird, anstatt seine bestehenden Koordinaten zu bearbeiten. Nach dem Einfügen enthält die Sammlung vorübergehend den Startbefehl, die neue Linie, die alte Linie und den End‑Befehl. Das Entfernen von Index 2 verwirft die alte Linie und lässt die neue Route bestehen.

```java
import com.aspose.slides.*;
import android.graphics.PointF;

Presentation presentation = new Presentation("motion.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    IMotionEffect motion = (IMotionEffect)effect.getBehaviors().get_Item(0);

    IMotionPath path = motion.getPath();
    path.insert(1, MotionCommandPathType.LineTo, new PointF[] { new PointF(0.2f, 0.1f) }, MotionPathPointsType.Corner, false);
    path.removeAt(2);

    presentation.save("motion-edited.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Der gespeicherte Pfad hat weiterhin drei Befehle, die neue Linie endet bei (0.2, 0.1) und der End‑Befehl bleibt zuletzt.

## **Ein vorhandenes Verhalten ändern und prüfen**

Wenn der Index des Verhaltens unbekannt ist, wählen Sie es nach Typ aus. Dieses Beispiel öffnet `rotation.pptx`, findet dessen [IRotationEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/irotationeffect/), ändert den Winkel und prüft den gespeicherten Wert nach erneutem Öffnen.

Die Typprüfung lässt die Schleife Verhaltensweisen überspringen, die keine Drehungen sind. Der zweite Ladevorgang liest die gespeicherte Datei in ein separates Präsentationsobjekt ein, sodass der Vergleich persistente Daten prüft und nicht den noch im Speicher gehaltenen Wert. Dieses Beispiel geht weiterhin davon aus, dass der bekannte Effekt an erster Stelle in der Hauptsequenz steht; die Auswahl nach Typ findet nicht zwangsläufig das korrekte Verhalten in einer beliebigen Präsentation.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("rotation.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    for (IBehavior behavior : effect.getBehaviors())
    {
        if (behavior instanceof IRotationEffect) {
            IRotationEffect rotation = (IRotationEffect) behavior;
            rotation.setBy(180f);
        }
    }

    presentation.save("rotation-edited.pptx", SaveFormat.Pptx);

    Presentation reopened = new Presentation("rotation-edited.pptx");
    try {
        IEffect savedEffect = reopened.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

        for (IBehavior behavior : savedEffect.getBehaviors())
        {
            if (behavior instanceof IRotationEffect) {
                IRotationEffect rotation = (IRotationEffect) behavior;
                System.out.println("Rotation preserved: " + (Math.abs(rotation.getBy() - 180f) < 0.001f));
            }
        }
    } finally {
        reopened.dispose();
    }
} finally {
    presentation.dispose();
}
```

Die Ausgabe lautet `Rotation preserved: true`. Wenden Sie das gleiche Typ‑Prüfmuster auf andere Verhaltensweisen an. Für eine vollständige Erhaltungsprüfung vergleichen Sie Ziel‑Form, Effekt, Verhaltenstypen und Reihenfolge, Timing und Pfadbefehle. Verwenden Sie für Gleitkomma‑Werte eine numerische Toleranz. Für eine Präsentation mit unbekannter Animations‑Struktur siehe [Shape‑Animation lesen](/slides/de/androidjava/shape-animation/#read-shape-animations) für die Traversierung von Haupt‑ und interaktiven Sequenzen.

## **Verhaltensreihenfolge, Vorgaben und Wiedergabe**

Die Reihenfolge in [IBehaviorCollection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorcollection/) ist die gespeicherte Reihenfolge der Vorgänge eines Effekts. Sie ist keine Playlist, in der jedes Verhalten automatisch auf das vorhergehende wartet. Timing und der umgebende Effekt bestimmen die Terminierung. Verhaltensweisen können sich überlappen, und Vorgänge an derselben Eigenschaft können über [getAdditive](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehavior/#getAdditive--) und [getAccumulate](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehavior/#getAccumulate--) interagieren. Verwenden Sie nicht nur das Umordnen der Sammlung, um „Bewegen, dann Drehen“ zu planen; nutzen Sie explizites Timing oder separate Effekte, wie in [Formanimation](/slides/de/androidjava/shape-animation/) beschrieben.

Der [getType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffect/#getType--) und [getSubtype](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffect/#getSubtype--) des Effekts beschreiben dessen Vorgabe. Sie stellen keine vollständige Beschreibung eines bearbeiteten Verhaltensbaums dar. Wählen Sie Vorgabe und Untertyp, bevor Sie Verhaltensweisen anpassen: Das Ändern der Vorgabe kann die Sammlung neu aufbauen und Ihre benutzerdefinierten Vorgänge verwerfen. Beispielweise kann das Ändern eines angepassten Spin‑Effekts zu Fade die Dreh‑Verhalten durch Set‑ und Filter‑Verhalten ersetzen. Prüfen Sie die Sammlung erneut, nachdem Sie Vorgabe oder Untertyp geändert haben. Das Leeren von Vorgabeverhalten kann ebenfalls Sichtbarkeits‑ oder Initialisierungs‑Vorgänge entfernen, die die Vorgabe benötigt. Die Beispiele verwenden bewusst sichtbare Formen und ersetzen die Verhaltensweisen; sie rekonstruieren nicht jede Implementierung einer Vorgabe.

## **Format‑Kompatibilität**

Ein erhaltenes Verhaltens‑Baum garantiert nicht identische Wiedergabe in jedem Viewer oder Export‑Renderer. Prüfen Sie die gespeicherten Daten und die gerenderte Ausgabe getrennt.

| Format oder Ausgabe | Was zu prüfen ist |
| --- | --- |
| PPTX | Verwenden Sie es als primäres Format für diese Beispiele. Öffnen Sie es erneut, um den editierbaren Verhaltens‑Baum zu prüfen, und testen Sie anschließend die Wiedergabe in der Ziel‑PowerPoint‑Version. |
| PPT | Das Legacy‑Binärformat kann vom PPTX abweichen. Testen Sie einen separaten Speicher‑ und Öffnungszyklus sowie die Wiedergabe; schließen Sie nicht daraus, dass jede benutzerdefinierte Kombination im PPTX funktioniert. |
| PDF, PNG, JPEG und andere statische Folienbilder | Enthalten eine statische Folien‑Darstellung, keinen abspielbaren Zeitstrahl oder ein garantiertes finales Animations‑Frame. |
| [HTML5](/slides/de/androidjava/export-to-html5/) | Kann unterstützte Animationen abspielen, wenn Formanimation in den Export‑Optionen aktiviert ist. Testen Sie benutzerdefinierte Kombinationen im Browser. |
| [Animated GIF](/slides/de/androidjava/convert-powerpoint-to-animated-gif/) | Speichert gerenderte Frames, nicht editierbare Verhaltensweisen oder klick‑gesteuerte Interaktionen. Prüfen Sie die tatsächlich gerenderte Bewegung. |
| [Video](/slides/de/androidjava/convert-powerpoint-to-video/) | Rendert Animations‑Frames und kodiert sie als Video. Die Unterstützung ist auf die im Renderer [unterstützten Animationen und Effekte](/slides/de/androidjava/convert-powerpoint-to-video/#supported-animations-and-effects) beschränkt; Befehle und interaktive Ereignisse werden nicht zu einem editierbaren Zeitstrahl. |

## **FAQ**

**Warum enthält mein Effekt Verhaltensweisen, bevor ich welche hinzugefügt habe?**

Das Erzeugen eines vordefinierten Effekts kann dessen zugrunde liegende Vorgänge erzeugen. Inspizieren Sie sie, bevor Sie entscheiden, ob Sie die Vorgabe erweitern oder deren Verhaltensweisen ersetzen.

**Wird ein Verhalten, das an den Anfang verschoben wird, zuerst abgespielt?**

Nicht unbedingt. Die Reihenfolge der Sammlung ersetzt nicht das Timing. Prüfen Sie Verzögerungen, Dauern und Interaktionen zwischen Vorgängen an derselben Eigenschaft.

**Warum hat ein End‑Befehl keine Punkte?**

Er markiert das Ende des Pfades und benötigt keine Koordinaten. Achten Sie beim Inspizieren eines aus einer Datei gelesenen Pfades auf ein null‑Punkt‑Array.

**Reicht ein erfolgreicher Round‑Trip aus, um die Wiedergabe zu bestätigen?**

Nein. Das erneute Öffnen bestätigt die Erhaltung der geprüften Eigenschaften. Testen Sie den Bildschirmpräsentations‑Player oder den animierten Export separat, um das visuelle Verhalten zu verifizieren.