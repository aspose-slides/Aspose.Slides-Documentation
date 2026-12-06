---
title: Erstellen und Ändern benutzerdefinierter Animationsverhalten in .NET
linktitle: Benutzerdefinierte Animation
type: docs
weight: 151
url: /de/net/custom-animation/
keywords:
- benutzerdefinierte Animation
- Animationsverhalten
- Bewegungspfad
- PowerPoint
- Präsentation
- .NET
- C#
- Aspose.Slides
description: "Erstellen, inspizieren und ändern Sie benutzerdefinierte Animationsverhalten und editierbare Bewegungspfade in PowerPoint-Präsentationen mit Aspose.Slides für .NET."
---
## **Übersicht**

Benutzerdefinierte Animationsverhalten ermöglichen die Kontrolle einzelner Vorgänge innerhalb eines Animationseffekts, z. B. das Ändern einer Farbe, das Drehen einer Form oder das Folgen eines editierbaren Bewegungswegs. Dieser Leitfaden zeigt, wie Verhaltensweisen erstellt und kombiniert, deren Timing konfiguriert, bestehende Animationen inspiziert und geändert sowie geprüft wird, dass ihre Eigenschaften das Speichern und erneute Öffnen einer Präsentation überstehen.

Für vordefinierte Effekte und Klick‑Auslöser siehe [Shape‑Animation](/slides/de/net/shape-animation/).

## **Verstehen des Animationsmodells**

Eine Animation ist organisiert als **Timeline → Sequence → Effect → Behaviors**:

- Die [Timeline](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/timeline/) der Folie enthält ihre Hauptsequenz und interaktive Sequenzen.
- Eine [ISequence](https://reference.aspose.com/slides/net/aspose.slides.animation/isequence/) enthält Effekte, die ggf. unterschiedliche Formen ansprechen.
- Ein [IEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/) identifiziert eine Ziel‑Form, Vorgabe, Subtyp und die Effekt‑Timing‑Informationen.
- [IEffect.Behaviors](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/behaviors/) enthält die Vorgänge, die den Effekt umsetzen: Farbwechsel, Verschieben, Drehen, Setzen einer Eigenschaft usw.

## **Einzelne Verhaltensweisen erstellen**

Verwende [ISequence.AddEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/isequence/addeffect/), um einen Effekt zu erzeugen und auf dessen [Behaviors](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/behaviors/)‑Sammlung zuzugreifen. Eine Vorgabe kann diese Sammlung automatisch füllen. Behalte ihre Vorgänge bei der Erweiterung der Vorgabe oder nutze [Clear](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/clear/), wenn du sie bewusst ersetzen willst.

[IBehaviorFactory](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/) erzeugt die acht unten dargestellten Verhaltenstypen. Bewegung wird in [Build a Motion Path](#build-a-motion-path) behandelt. Jedes Erzeugungsbeispiel ist ein vollständiges Programm; spätere Bearbeitungsbeispiele geben an, welche Ausgabedatei sie verwenden.

### **Drehung**

Verwende [CreateRotationEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createrotationeffect/), um eine Drehung zu erzeugen. [By](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/by/) gibt einen relativen Winkel in Grad an; [From](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/from/) und [To](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/to/) geben Endpunkte an.

Das Beispiel beginnt mit einem Spin‑Effekt, ersetzt dessen Vorgaben durch ein Dreh‑Verhalten und gibt diesem Vorgang eine Dauer von zwei Sekunden. Ein relativer Winkel von 90 Grad entspricht einer Vierteldrehung von der Ausgangsausrichtung der Form, sodass kein expliziter Startwinkel nötig ist.

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.Spin, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var rotation = factory.CreateRotationEffect();
rotation.By = 90f;
rotation.Timing.Duration = 2f;

effect.Behaviors.Add(rotation);

presentation.Save("rotation.pptx", SaveFormat.Pptx);
```

`rotation.pptx` enthält eine Form und ein Dreh‑Verhalten. Die Sammlung, das Timing und die nachfolgenden Dreh‑Bearbeitungsbeispiele verwenden diese Datei.

### **Skalierung**

Verwende [CreateScaleEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createscaleeffect/) mit X/Y‑Prozentwerten: [From](https://reference.aspose.com/slides/net/aspose.slides.animation/iscaleeffect/from/) und [To](https://reference.aspose.com/slides/net/aspose.slides.animation/iscaleeffect/to/) beschreiben die Anfangs‑ bzw. Endgröße, während [By](https://reference.aspose.com/slides/net/aspose.slides.animation/iscaleeffect/by/) eine relative Veränderung angibt. Hier bedeutet 100 die Originalgröße.

Das Beispiel vergrößert beide Dimensionen von 100 % auf 125 % über zwei Sekunden. Gleiche horizontale und vertikale Prozentsätze erhalten die Proportionen der Form; unterschiedliche Prozentsätze würden eine Dimension stärker strecken als die andere.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.GrowShrink, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var scale = factory.CreateScaleEffect();
scale.From = new PointF(100, 100);
scale.To = new PointF(125, 125);
scale.Timing.Duration = 2f;

effect.Behaviors.Add(scale);

presentation.Save("scale.pptx", SaveFormat.Pptx);
```

### **Farbe**

Wähle, wie PowerPoint zwischen den [From](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/from/)‑ und [To](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/to/)‑Füllfarben interpoliert, mit [IColorEffect.ColorSpace](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/colorspace/). [ColorSpace.RGB](https://reference.aspose.com/slides/net/aspose.slides.animation/colorspace/) interpoliert die Rot‑, Grün‑ und Blau‑Kanäle. HSL verwendet Farbton, Sättigung und Helligkeit. Für HSL wählt [IColorEffect.Direction](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/direction/) den [clockwise or counterclockwise](https://reference.aspose.com/slides/net/aspose.slides.animation/colordirection/) Pfad um das Farbkreisscheibe. Beide Richtungen laufen von der Start‑ zur Endfarbe, während die Form an Ort und Stelle bleibt.

Das Beispiel nutzt [CreateColorEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createcoloreffect/), um die Füllung von drei Rechtecken von Rot nach Blau zu animieren. Alle drei starten gemeinsam und laufen sechs Sekunden.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

IBehaviorFactory factory = new BehaviorFactory();

var settings = new[]
{
    ("RGB", ColorSpace.RGB, ColorDirection.Clockwise),
    ("HSL clockwise", ColorSpace.HSL, ColorDirection.Clockwise),
    ("HSL counterclockwise", ColorSpace.HSL, ColorDirection.CounterClockwise)
};

int x = 30;
foreach (var (label, space, direction) in settings)
{
    var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, x, 190, 210, 120);
    shape.AddTextFrame(label);
    shape.FillFormat.FillType = FillType.Solid;
    shape.FillFormat.SolidFillColor.Color = Color.Red;

    var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.ChangeFillColor, EffectSubtype.None, EffectTriggerType.WithPrevious);
    effect.Behaviors.Clear();

    var color = factory.CreateColorEffect();
    color.Properties.Add(BehaviorProperty.FillColor);
    color.From.Color = Color.Red;
    color.To.Color = Color.Blue;
    color.ColorSpace = space;
    color.Direction = direction;
    color.Timing.Duration = 6f;
    effect.Behaviors.Add(color);
    
    x += 225;
}

presentation.Save("color-spaces.pptx", SaveFormat.Pptx);
```

Öffne `color-spaces.pptx` in PowerPoint und drücke **F5**, um die Bildschirmpräsentation zu starten. Beobachte die Füllungen zur Hälfte der Transition. Das RGB‑Rechteck geht durch dunkles Violett, das im Uhrzeigersinn drehende HSL‑Rechteck durch Grün, und das gegen den Uhrzeigersinn drehende HSL‑Rechteck durch leuchtendes Magenta.

![Drei Rechtecke, die von Rot zu Blau wechseln, in PowerPoint durch Dunkelviolett, Grün und Magenta.](color-spaces.gif)

### **Filter**

Verwende [CreateFilterEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createfiltereffect/), um einen Wisch‑Effekt auszuwählen. [Type](https://reference.aspose.com/slides/net/aspose.slides.animation/ifiltereffect/type/), [Subtype](https://reference.aspose.com/slides/net/aspose.slides.animation/ifiltereffect/subtype/) und [Reveal](https://reference.aspose.com/slides/net/aspose.slides.animation/ifiltereffect/reveal/) geben den Filter, die Richtung und ob die Form gezeigt oder verborgen werden soll, an.

Dieses Beispiel konfiguriert einen zweisekündigen Wisch, der die Form mit dem Subtyp „right-direction“ enthüllt. Die Filter‑Einstellungen gehören zu dem Verhalten innerhalb des Effekts, daher werden sie nach dem Entfernen der Original‑Vorgänge der Vorgabe konfiguriert.

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.Wipe, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var filter = factory.CreateFilterEffect();
filter.Type = FilterEffectType.Wipe;
filter.Subtype = FilterEffectSubtype.Right;
filter.Reveal = FilterEffectRevealType.In;
filter.Timing.Duration = 2f;

effect.Behaviors.Add(filter);

presentation.Save("filter.pptx", SaveFormat.Pptx);
```

### **Eigenschaft**

Verwende [CreatePropertyEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createpropertyeffect/), um die Deckkraft zu animieren. [From](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/from/), [To](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/to/) und [By](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/by/) sind Zeichenketten, die über [ValueType](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/valuetype/) und [CalcMode](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/calcmode/) interpretiert werden. Wähle Endpunkte oder einen relativen Offset, anstatt alle drei ungeprüft zu setzen.

Hier ist das ausgewählte Attribut Deckkraft, und die numerischen Zeichenketten stellen eine Änderung von 25 % Deckkraft zu voller Deckkraft dar. Lineare Interpolation beschreibt einen allmählichen Wechsel zwischen diesen Werten. Wenn du dieses Beispiel auf ein anderes Attribut anwendest, wähle einen passenden Werttyp und passende Endwerte für dieses Attribut.

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.Fade, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var property = factory.CreatePropertyEffect();
property.Properties.Add(BehaviorProperty.StyleOpacity);
property.ValueType = PropertyValueType.Number;
property.CalcMode = PropertyCalcModeType.Linear;
property.From = "0.25";
property.To = "1";
property.Timing.Duration = 2f;

effect.Behaviors.Add(property);

presentation.Save("property.pptx", SaveFormat.Pptx);
```

### **Setzen**

Verwende [CreateSetEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createseteffect/), um die Sichtbarkeit über [To](https://reference.aspose.com/slides/net/aspose.slides.animation/iseteffect/to/) zuzuweisen. Ein Set‑Verhalten interpoliert nicht zwischen Endpunkten.

Das Beispiel wählt das Sichtbarkeits‑Attribut und weist den String `visible` zu, wenn das Verhalten ausgeführt wird. Das Rechteck ist in dieser minimalen Präsentation bereits sichtbar, sodass die Zuweisung allein keine offensichtliche visuelle Änderung bewirkt. Eine solche Operation ist nützlich im Rahmen eines größeren Effekts, der ebenfalls steuert, wann die Form verborgen oder sichtbar wird.

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.Appear, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var set = factory.CreateSetEffect();
set.Properties.Add(BehaviorProperty.StyleVisibility);
set.To = "visible";

effect.Behaviors.Add(set);

presentation.Save("set.pptx", SaveFormat.Pptx);
```

### **Befehl**

Verwende [CreateCommandEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createcommandeffect/), und konfiguriere [Type](https://reference.aspose.com/slides/net/aspose.slides.animation/icommandeffect/type/), [CommandString](https://reference.aspose.com/slides/net/aspose.slides.animation/icommandeffect/commandstring/) und [ShapeTarget](https://reference.aspose.com/slides/net/aspose.slides.animation/icommandeffect/shapetarget/). Lege eine WAV‑Aufnahme namens `sample.wav` im Arbeitsverzeichnis ab. Dieses Beispiel bettet sie mit [AddAudioFrameEmbedded](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addaudioframeembedded/) ein und fügt einen Abspiel‑Befehl zum Audio‑Frame hinzu.

Der Audio‑Frame ist sowohl Ziel des Effekts als auch Ziel des Befehls. Das verbindet die Abspiel‑Anfrage mit der eingebetteten Aufnahme; ein reiner Befehls‑String identifiziert nicht, welches Medienobjekt gesteuert werden soll. Der Effekt ist so konfiguriert, dass er bei einem Klick während der Bildschirmpräsentation startet.

```csharp
using System.IO;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

using var audioStream = File.OpenRead("sample.wav");
var audioFrame = slide.Shapes.AddAudioFrameEmbedded(100, 100, 40, 40, audioStream);

var effect = slide.Timeline.MainSequence.AddEffect(audioFrame, EffectType.MediaPlay, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var command = factory.CreateCommandEffect();
command.Type = CommandEffectType.Call;
command.CommandString = "play";
command.ShapeTarget = audioFrame;

effect.Behaviors.Add(command);

presentation.Save("command.pptx", SaveFormat.Pptx);
```

Das Speichern legt den Befehl in `command.pptx` ab; die Aufnahme wird nicht abgespielt. Die Wiedergabe erfordert einen Präsentations‑Player, der den Befehl und sein Medien‑Ziel unterstützt.

## **Verwalten der Verhaltenssammlung**

[IBehaviorCollection](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/) unterstützt [Add](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/add/), [Insert](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/insert/), [Remove](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/remove/), und [RemoveAt](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/removeat/). Dieses Beispiel öffnet `rotation.pptx`, fügt Skalierung hinzu, schiebt sie vor die Drehung und entfernt die Drehung. Das Entfernen und erneute Einfügen desselben Objekts ändert dessen gespeicherte Position, ohne eine Kopie zu erzeugen.

Die Reihe von Änderungen wandelt die Sammlung von Drehung‑Skalierung zu Skalierung‑Drehung und schließlich nur zu Skalierung um. Indizes beziehen sich auf die aktuelle Sammlung, sodass das Entfernen den neuen Index der Drehung nach der Neuordnung verwendet. Die abschließende Auflistung bestätigt, welches Verhalten gespeichert wird.

```csharp
using System;
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("rotation.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];
var behaviors = effect.Behaviors;

IBehaviorFactory factory = new BehaviorFactory();
var scale = factory.CreateScaleEffect();
scale.To = new PointF(125, 125);
scale.Timing.Duration = 2f;

behaviors.Add(scale);

behaviors.Remove(scale);
behaviors.Insert(0, scale);
behaviors.RemoveAt(1);

foreach (var behavior in behaviors)
    Console.WriteLine(behavior.GetType().Name);

presentation.Save("collection-edited.pptx", SaveFormat.Pptx);
```

Die Ausgabe ist `ScaleEffect`: nur die Skalierung bleibt erhalten. Die Reihenfolge der Sammlung legt allein nicht fest, dass Verhaltensweisen nacheinander abgespielt werden. Leere die Sammlung nur, wenn du alle Vorgänge ersetzen willst.

## **Verhaltenstiming konfigurieren**

[IBehavior.Timing](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehavior/timing/) stellt [ITiming](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/) bereit, unabhängig von [IEffect.Timing](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/timing/). Effekt‑Timing plant den umschließenden Effekt; Verhalten‑Timing beschreibt einen Vorgang innerhalb dessen.

### **Dauer, Verzögerung, Wiederholung und Beschleunigung festlegen**

Öffne `rotation.pptx` und setze [Duration](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/duration/) sowie [TriggerDelayTime](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/triggerdelaytime/) in Sekunden, dann konfiguriere [RepeatCount](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatcount/). [Accelerate](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/accelerate/) und [Decelerate](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/decelerate/) sind Bruchteile der Dauer; halte deren Summe ≤ 1.

Die Eingabedatei ist die im Drehungs‑Beispiel erstellte, wobei das erste Verhalten als Drehung bekannt ist. Dieses Beispiel ändert nur das Timing dieses Verhaltens; der 90‑Grad‑Winkel bleibt unverändert. Das getrennte Halten von Winkel und Timing erleichtert das Anpassen des Tempos, ohne die Animation neu zu bauen.

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("rotation.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];

var rotation = (IRotationEffect)effect.Behaviors[0];
rotation.Timing.Duration = 2f;
rotation.Timing.TriggerDelayTime = 0.5f;
rotation.Timing.RepeatCount = 3f;
rotation.Timing.Accelerate = 0.2f;
rotation.Timing.Decelerate = 0.2f;

presentation.Save("timing.pptx", SaveFormat.Pptx);
```

Das Verhalten verwendet eine Dauer von zwei Sekunden, eine halbe Sekunde Verzögerung und eine Wiederholungszahl von 3. Die ersten und letzten 20 % seiner Dauer werden für Beschleunigung bzw. Verzögerung verwendet.

Weitere Wiederholungs‑Richtlinien umfassen [RepeatDuration](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatduration/), [RepeatUntilEndSlide](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatuntilendslide/), und [RepeatUntilNextClick](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatuntilnextclick/); wähle eine Richtlinie, anstatt alle gleichzeitig zu aktivieren. [AutoReverse](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/autoreverse/) spielt die Animation nach dem Vorlauf rückwärts ab. Beschleunigung und Verzögerung gelten für kontinuierliche Änderungen, nicht für diskrete Zuweisungen oder Befehle.

## **Bewegungspfad erstellen**

Verwende [CreateMotionEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createmotioneffect/), um Bewegung zu erzeugen. Seine [From](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/from/), [To](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/to/) und [By](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/by/) beschreiben prozentbasierte Koordinaten oder Offsets. Für eine editierbare Route erstelle einen [MotionPath](https://reference.aspose.com/slides/net/aspose.slides.animation/motionpath/) und weise ihn [IMotionEffect.Path](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/path/) zu. [IMotionPath](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/) speichert die Pfad‑Befehle.

[MotionCommandPathType](https://reference.aspose.com/slides/net/aspose.slides.animation/motioncommandpathtype/) wählt die Operation:

| Befehl | Punkte | Bedeutung |
| --- | --- | --- |
| MoveTo | Eins | Setzt die Startposition. |
| LineTo | Eins | Bewegt sich entlang eines geraden Segments zu seinem Endpunkt. |
| CurveTo | Drei | Folgt einer kubischen Kurve, definiert durch zwei Steuerpunkte und einen Endpunkt. |
| CloseLoop | Keine | Kehrt zur Startposition zurück. |
| End | Keine | Beendet den Pfad. |

[MotionPathPointsType](https://reference.aspose.com/slides/net/aspose.slides.animation/motionpathpointstype/) beschreibt Eigenschaften der Punktbearbeitung, etwa Eck‑ oder glatte Punkte. Es ersetzt nicht den Befehlstyp. Verwende für das Kurvenbeispiel unten einen Kurven‑Punktetyp und für die geraden Segmente einen Eck‑Punktetyp.

Pfadkoordinaten werden auf die Folienabmessungen normiert: eine X‑Verschiebung von 0,25 entspricht einem Viertel der Folienbreite, nicht 0,25 Punkten. Positives Y verläuft nach unten. Absolute Befehle geben Positionen im Pfad‑Koordinatensystem an; relative Befehle geben Offsets zur aktuellen Position an. Das ist getrennt von [Origin](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/origin/), das den Referenzrahmen des Pfads wählt, und [PathEditMode](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/patheditmode/), das steuert, wie sich der Pfad bewegt, wenn die Form verschoben wird.

### **Einen geraden Pfad erstellen**

Erstelle ein Bewegungs‑Verhalten mit einem Startpunkt, einem geraden Segment und einem End‑Befehl. [IMotionPath.Add](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/add/) nimmt den Befehlstyp, seine Punkte, den Punktetyp und ein Flag für relative Koordinaten.

Der Startbefehl legt (0, 0) fest, und die Linie endet bei (0,25, 0), wodurch die Route einen horizontalen Versatz von einem Viertel der Folienbreite erhält. Der End‑Befehl hat keine Koordinatenpunkte. Sobald der Pfad zugewiesen ist, verbindet das Hinzufügen des Bewegungs‑Verhaltens zum Effekt diese Route mit dem Rechteck.

```csharp
using System;
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.PathRight, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var motion = factory.CreateMotionEffect();
motion.Origin = MotionOriginType.Layout;
motion.Timing.Duration = 2f;

var path = new MotionPath();
path.Add(MotionCommandPathType.MoveTo, new[] { new PointF(0, 0) }, MotionPathPointsType.Auto, false);
path.Add(MotionCommandPathType.LineTo, new[] { new PointF(0.25f, 0) }, MotionPathPointsType.Corner, false);
path.Add(MotionCommandPathType.End, Array.Empty<PointF>(), MotionPathPointsType.None, false);

motion.Path = path;
effect.Behaviors.Add(motion);

presentation.Save("motion.pptx", SaveFormat.Pptx);
```

`motion.pptx` enthält ein Bewegungs‑Verhalten mit drei Pfad‑Befehlen. Die nachfolgenden Datei‑Bearbeitungs‑Beispiele nutzen diese bekannte Struktur.

### **Absolute und relative Koordinaten vergleichen**

Diese beiden Pfad‑Objekte beschreiben dieselbe Route. Der absolute Befehl endet bei (0, 3, 0, 1); der relative Befehl addiert (0, 1, 0, 1) zur aktuellen Position (0, 2, 0).

Beide Pfade starten an derselben Position. Für die relative Linie addiere ihre X‑ und Y‑Offsets zur aktuellen Position, um den Endpunkt zu erhalten; für die absolute Linie lese den Endpunkt direkt. Das Umschalten des Flags ohne Umrechnung der Koordinaten würde eine andere Route beschreiben.

```csharp
using System.Drawing;
using Aspose.Slides.Animation;

var absolutePath = new MotionPath();
absolutePath.Add(MotionCommandPathType.MoveTo, new[] { new PointF(0.2f, 0) }, MotionPathPointsType.Auto, false);
absolutePath.Add(MotionCommandPathType.LineTo, new[] { new PointF(0.3f, 0.1f) }, MotionPathPointsType.Corner, false);

var relativePath = new MotionPath();
relativePath.Add(MotionCommandPathType.MoveTo, new[] { new PointF(0.2f, 0) }, MotionPathPointsType.Auto, false);
relativePath.Add(MotionCommandPathType.LineTo, new[] { new PointF(0.1f, 0.1f) }, MotionPathPointsType.Corner, true);
```

Weise entweder den Pfad einem Bewegungs‑Verhalten zu, um ihn in einer Präsentation zu verwenden. Das abschließende boolesche Argument wählt relative Koordinaten für diesen Befehl aus.


<!-- visual-explanation:custom-animation:start -->
[![Equivalent routes start at .2,0 and end at .3,.1, using either an absolute endpoint or a relative .1,.1 offset.](visual-custom-animation-2b5c03cbaedf.svg)](visual-custom-animation-2b5c03cbaedf.svg)

*Both path commands end at (0.3, 0.1). The absolute command specifies that endpoint; the relative command adds (0.1, 0.1) to the current position (0.2, 0). The diagrams show path-coordinate arithmetic, not measured slide pixels.*
<!-- visual-explanation:custom-animation:end -->

### **Eine Linie durch eine Kurve ersetzen**

Öffne `motion.pptx` und ersetze dessen Linien‑Befehl durch eine kubische Kurve. Gib zuerst die beiden Steuerpunkte an, gefolgt vom Endpunkt.

Die Startposition wird vom vorherigen Befehl geliefert. Die ersten beiden Punkte formen die Kurve, der dritte ist ihr Ziel; sie sind nicht drei aufeinanderfolgende Ziele. Das gleichzeitige Aktualisieren von Befehlstyp, Punkt‑Editier‑Typ und Punkt‑Array hält das Segment konsistent zur neuen Geometrie.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("motion.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];
var motion = (IMotionEffect)effect.Behaviors[0];

var path = motion.Path;
path[1].CommandType = MotionCommandPathType.CurveTo;
path[1].PointsType = MotionPathPointsType.CurveSmooth;
path[1].Points = new[] { new PointF(0.1f, 0), new PointF(0.2f, 0.1f), new PointF(0.3f, 0.1f) };

presentation.Save("curve.pptx", SaveFormat.Pptx);
```

Der Pfad in `curve.pptx` hat weiterhin drei Befehle; sein mittlerer Befehl definiert jetzt eine Kurve.

## **Gespeicherten Pfad inspizieren und bearbeiten**

Jeder [IMotionCmdPath](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/) gibt [Points](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/points/), [CommandType](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/commandtype/), [PointsType](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/pointstype/) und [IsRelative](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/isrelative/) frei. Die nachfolgenden Beispiele verwenden den bekannten drei‑Befehl‑Pfad in `motion.pptx`. Für beliebige Eingaben finde den gewünschten Effekt und prüfe Befehlstypen sowie Punktanzahlen, bevor du per Index bearbeitest.

### **Befehle und Koordinaten lesen**

Lese den Pfad, ohne ihn zu ändern. End‑ und CloseLoop‑Befehle benötigen keine Punkte, also erlaube ein null‑Punkt‑Array.

Die Ausgabe paart jeden Befehl mit seinem Flag für relative Koordinaten, bevor die Punkte aufgelistet werden. Das ermöglicht, zwischen einem Endpunkt und einem Offset zu unterscheiden, bevor der Pfad geändert wird. Eine Kurve würde drei Punkte auflisten, während die gerade Linie in dieser Datei nur einen Punkt listet.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Animation;

using var presentation = new Presentation("motion.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];
var motion = (IMotionEffect)effect.Behaviors[0];

var path = motion.Path;
foreach (var segment in path)
{
    Console.WriteLine($"{segment.CommandType}, relative: {segment.IsRelative}");
    if (segment.Points != null)
        foreach (var point in segment.Points)
            Console.WriteLine($"X={point.X}, Y={point.Y}");
}
```

Die Auflistung enthält einen Startpunkt, eine absolute Linie, die bei (0,25, 0) endet, und einen End‑Befehl.

### **Endpunkt ändern**

Öffne `motion.pptx` und ersetze das Punkt‑Array der Linie, um ihren Endpunkt zu verschieben.

In der Eingabedatei ist Index 0 der Startbefehl und Index 1 die Linie. Das Ersetzen des einzelnen Punkts der Linie ändert ihr Ziel, ohne Befehlstyp, Timing oder Position in der Sammlung zu verändern. Da der Befehl absolute Koordinaten verwendet, gibt das neue Paar eine Position anstelle eines zusätzlichen Offsets an.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("motion.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];

var motion = (IMotionEffect)effect.Behaviors[0];
motion.Path[1].Points = new[] { new PointF(0.4f, 0.1f) };

presentation.Save("motion-endpoint.pptx", SaveFormat.Pptx);
```

Die Linie in `motion-endpoint.pptx` endet bei (0, 4, 0, 1); die Originaldatei bleibt unverändert.

### **Ein Segment ersetzen**

Verwende [Insert](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/insert/) und [RemoveAt](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/removeat/), um die Linie in `motion.pptx` zu ersetzen. Das Einfügen verschiebt die alte Linie zu Index 2.

Dies demonstriert das Ersetzen eines Befehls‑Objekts statt das Bearbeiten seiner bestehenden Koordinaten. Nach dem Einfügen enthält die Sammlung temporär den Startbefehl, die neue Linie, die alte Linie und den End‑Befehl. Das Entfernen von Index 2 verwirft die alte Linie und lässt die neue Route bestehen.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("motion.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];
var motion = (IMotionEffect)effect.Behaviors[0];

var path = motion.Path;
path.Insert(1, MotionCommandPathType.LineTo, new[] { new PointF(0.2f, 0.1f) }, MotionPathPointsType.Corner, false);
path.RemoveAt(2);

presentation.Save("motion-edited.pptx", SaveFormat.Pptx);
```

Der gespeicherte Pfad hat weiterhin drei Befehle, wobei die neue Linie bei (0, 2, 0, 1) endet und der End‑Befehl zuletzt steht.

## **Ein vorhandenes Verhalten ändern und überprüfen**

Wenn der Index des Verhaltens unbekannt ist, wähle es nach Typ aus. Dieses Beispiel öffnet `rotation.pptx`, findet dessen [IRotationEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/), ändert den Winkel und prüft den gespeicherten Wert nach erneutem Öffnen.

Der Typ‑Check lässt die Schleife Verhaltensweisen überspringen, die keine Drehungen sind. Der zweite Ladevorgang liest die gespeicherte Datei in ein separates Präsentations‑Objekt, sodass der Vergleich persistente Daten prüft und nicht den noch im Speicher gehaltenen Wert. Dieses Beispiel geht weiterhin davon aus, dass der bekannte Effekt an erster Stelle in der Hauptsequenz steht; die Auswahl nach Typ findet nicht zwangsläufig den richtigen Effekt in einer beliebigen Präsentation.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("rotation.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];

foreach (var behavior in effect.Behaviors)
{
    if (behavior is IRotationEffect rotation)
        rotation.By = 180f;
}

presentation.Save("rotation-edited.pptx", SaveFormat.Pptx);

using var reopened = new Presentation("rotation-edited.pptx");
var savedEffect = reopened.Slides[0].Timeline.MainSequence[0];

foreach (var behavior in savedEffect.Behaviors)
{
    if (behavior is IRotationEffect rotation)
        Console.WriteLine($"Rotation preserved: {Math.Abs(rotation.By - 180f) < 0.001f}");
}
```

Die Ausgabe ist `Rotation preserved: True`. Übertrage das gleiche Typ‑Prüfmuster auf andere Verhaltensweisen. Für einen vollständigen Erhaltungs‑Check vergleiche Ziel‑Form, Effekt, Verhaltenstypen und Reihenfolge, Timing sowie Pfad‑Befehle. Verwende eine numerische Toleranz für Gleitkommawerte. Für Präsentationen mit unbekanntem Animations‑Layout siehe [Read Shape Animations](/slides/de/net/shape-animation/#read-shape-animations) für die Durchquerung von Haupt‑ und Interaktionssequenzen.

## **Reihenfolge von Verhaltensweisen, Vorgaben und Wiedergabe**

Die Reihenfolge in [IBehaviorCollection](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/) ist die gespeicherte Reihenfolge der Vorgänge eines Effekts. Sie ist kein Play‑List‑Mechanismus, bei dem jedes Verhalten automatisch auf das vorherige wartet. Timing und der umschließende Effekt bestimmen die Planung. Verhaltensweisen können überlappen, und Vorgänge am gleichen Attribut können über [Additive](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehavior/additive/) und [Accumulate](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehavior/accumulate/) interagieren. Verwende nicht allein das Neuordnen der Sammlung, um „Bewegen, dann Drehen“ zu planen; nutze explizites Timing oder separate Effekte, wie in [Shape‑Animation](/slides/de/net/shape-animation/) beschrieben.

Der [Type](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/type/) und [Subtype](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/subtype/) des Effekts beschreiben seine Vorgabe. Sie stellen keine vollständige Beschreibung eines bearbeiteten Verhalten‑Baums dar. Wähle Vorgabe und Subtyp, bevor du Verhaltensweisen anpasst: Das Ändern der Vorgabe kann die Sammlung neu aufbauen und deine benutzerdefinierten Vorgänge verwerfen. Beispielsweise kann das Ändern eines angepassten Spin‑Effekts zu Fade dessen Dreh‑Verhalten durch Set‑ und Filter‑Verhalten ersetzen. Inspiziere die Sammlung erneut nach dem Ändern einer Vorgabe oder eines Subtyps. Das Leeren von Vorgabe‑Verhalten kann auch Sichtbarkeits‑ oder Initialisierungs‑Vorgänge entfernen, die die Vorgabe benötigt. Die Beispiele verwenden bewusst sichtbare Formen und ersetzen die Verhaltensweisen; sie rekonstruieren nicht jede Vorgabe‑Implementierung.

## **Formatkompatibilität**

Ein erhaltenes Verhalten‑Baum garantiert nicht identische Wiedergabe in jedem Viewer oder Export‑Renderer. Prüfe die gespeicherten Daten und das gerenderte Ergebnis separat.

| Format oder Ausgabe | Was zu überprüfen ist |
| --- | --- |
| PPTX | Verwende dies als primäres Format für die Beispiele. Öffne die Datei erneut, um den editierbaren Verhalten‑Baum zu prüfen, und überprüfe dann die Wiedergabe in der gewünschten PowerPoint‑Version. |
| PPT | Das alte binäre Format kann vom PPTX‑Format abweichen. Teste einen separaten Save‑and‑Reopen‑Zyklus und die Wiedergabe; schließe nicht automatisch Unterstützung für jede benutzerdefinierte Kombination aus erfolgreichem PPTX‑Ausgang. |
| PDF, PNG, JPEG und andere statische Folien‑Bilder | Enthalten eine statische Folien‑Darstellung, keinen abspielbaren Verhalten‑Zeitstrahl oder ein garantiertes End‑Animations‑Frame. |
| [HTML5](/slides/de/net/export-to-html5/) | Kann unterstützte Animationen abspielen, wenn Shape‑Animation in den Export‑Optionen aktiviert ist. Teste benutzerdefinierte Kombinationen im Browser. |
| [Animated GIF](/slides/de/net/convert-powerpoint-to-animated-gif/) | Speichert gerenderte Frames, nicht editierbare Verhaltensweisen oder klick‑gesteuerte Interaktion. Prüfe die tatsächlich gerenderte Bewegung. |
| [Video](/slides/de/net/convert-powerpoint-to-video/) | Rendert Animations‑Frames und codiert sie zu Video. Unterstützung ist auf die im Renderer [supported animations and effects](/slides/de/net/convert-powerpoint-to-video/#supported-animations-and-effects) beschränkt; Befehle und interaktive Ereignisse werden nicht zu einem editierbaren Zeitstrahl. |

## **FAQ**

**Warum enthält mein Effekt bereits Verhaltensweisen, bevor ich welche hinzufüge?**

Das Erzeugen eines vordefinierten Effekts kann dessen zugrundeliegende Vorgänge erzeugen. Inspiziere sie, bevor du entscheidest, die Vorgabe zu erweitern oder ihre Verhaltensweisen zu ersetzen.

**Führt das Verschieben eines Verhaltens an den Anfang dazu, dass es zuerst abgespielt wird?**

Nicht zwingend. Die Reihenfolge der Sammlung ersetzt nicht das Timing. Prüfe Verzögerungen, Dauer und Interaktionen zwischen Vorgängen am selben Attribut.

**Warum hat ein End‑Befehl keine Punkte?**

Er markiert das Ende des Pfads und benötigt keine Koordinaten. Beim Inspektieren eines Pfads aus einer Datei sollte ein null‑Punkt‑Array berücksichtigt werden.

**Ist ein erfolgreicher Round‑Trip ausreichend, um die Wiedergabe zu bestätigen?**

Nein. Das erneute Öffnen bestätigt das Beibehalten der geprüften Eigenschaften. Teste den Präsentations‑Player oder das animierte Exportformat separat, um das visuelle Verhalten zu bestätigen.