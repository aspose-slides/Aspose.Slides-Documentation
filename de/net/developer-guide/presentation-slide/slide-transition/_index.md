---
title: Verwalten von Folienübergängen in Präsentationen in .NET
linktitle: Folienübergang
type: docs
weight: 90
url: /de/net/slide-transition/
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
- .NET
- C#
- Aspose.Slides
description: "Folienübergänge anwenden, automatisches Vorankommen von Folien konfigurieren und Morph sowie andere Übergangseffekte mit Aspose.Slides für .NET anpassen."
---
## **Übersicht**

Folienübergänge steuern, wie Folien während einer Bildschirmschau angezeigt werden. Mit Aspose.Slides für .NET können Sie für jede Folie einen Übergangseffekt auswählen, den Fortschritt per Mausklick oder Timer konfigurieren und optionale Einstellungen für einen Effekt anpassen. Dieser Artikel verwendet C#‑Beispiele, um Übergänge anzuwenden, genaue Übergangsdauern festzulegen, Folienzeiten zu verwalten und einen Morph‑Übergang zwischen zwei Folien zu erstellen. Die Beispiele zeigen zudem, wie die Einstellungen in einer PPTX‑Datei gespeichert werden.

## **Folienübergang hinzufügen**

Um einen Übergang anzuwenden, laden Sie eine Präsentation mit der [Präsentation](https://reference.aspose.com/slides/net/aspose.slides/presentation/)‑Klasse und greifen Sie auf die [SlideShowTransition](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/slideshowtransition/)-Eigenschaft der Folie zu. Setzen Sie deren [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) auf einen Wert aus der Aufzählung [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/), und speichern Sie dann die Präsentation.

Im folgenden Beispiel wird der erste Folie ein Circle‑Übergang und der zweiten Folie ein Comb‑Übergang zugewiesen. Verwenden Sie eine Datei `input.pptx` mit mindestens zwei Folien.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation("input.pptx");

if (presentation.Slides.Count >= 2)
{
    presentation.Slides[0].SlideShowTransition.Type = TransitionType.Circle;
    presentation.Slides[1].SlideShowTransition.Type = TransitionType.Comb;

    presentation.Save("slide-transitions.pptx", SaveFormat.Pptx);
}
else
{
    Console.WriteLine("The input presentation must contain at least two slides.");
}
```

## **Wheel‑Übergang**

Die [Spokes](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iwheeltransition/spokes/)-Eigenschaft von [IWheelTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iwheeltransition/) steuert die Anzahl der radialen Sektoren, die die Ziel‑Folien enthüllen. Setzen Sie die [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) der Folie auf Wheel aus [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/), bevor Sie den [Value](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/value/) als [IWheelTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iwheeltransition/) abrufen.

Dieses Beispiel erstellt zwei identische Folienpaare: eine schwarze Folie, gefolgt von einer Folie mit einem goldenen Rechteck. Die Ziel‑Folien verwenden Radialzahlen von 1 bzw. 8, die gleiche [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/) und eine explizite [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) von 8 000 Millisekunden, um den Unterschied leicht erkennbar zu machen.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation();
var slideWidth = presentation.SlideSize.Size.Width;
var slideHeight = presentation.SlideSize.Size.Height;

var blackSlide = presentation.Slides[0];
blackSlide.Shapes.Clear();
blackSlide.Background.Type = BackgroundType.OwnBackground;
blackSlide.Background.FillFormat.FillType = FillType.Solid;
blackSlide.Background.FillFormat.SolidFillColor.Color = Color.Black;

var destinationSlide = presentation.Slides.AddClone(blackSlide);
var rectangle = destinationSlide.Shapes.AddAutoShape(ShapeType.Rectangle, 0, 0, slideWidth, slideHeight);
rectangle.FillFormat.FillType = FillType.Solid;
rectangle.FillFormat.SolidFillColor.Color = Color.Gold;
rectangle.TextFrame.Text = "Wheel transition";

presentation.Slides.AddClone(blackSlide);
presentation.Slides.AddClone(destinationSlide);

var spokeCounts = new uint[] { 1, 8 };
for (var i = 0; i < spokeCounts.Length; i++)
{
    var transition = presentation.Slides[i * 2 + 1].SlideShowTransition;
    transition.Type = TransitionType.Wheel;
    var wheelTransition = (IWheelTransition)transition.Value;
    wheelTransition.Spokes = spokeCounts[i];
    transition.Speed = TransitionSpeed.Slow;
    transition.Duration = 8000;
}

presentation.Save("wheel-transitions.pptx", SaveFormat.Pptx);
```

Öffnen Sie die Ausgabedatei in PowerPoint und starten Sie die Bildschirmschau. Gehen Sie von Folie 1 zu Folie 2 und anschließend von Folie 3 zu Folie 4. In der PowerPoint‑Wiedergabe enthüllt die bestätigte Sektorzahl 1 die Folie mit einer einzigen, im Uhrzeigersinn verlaufenden Drehung; die bestätigte Zahl 8 enthüllt sie gleichzeitig über acht radiale Sektoren. Der Zielinhalt und die Übergangszeit sind identisch, sodass sich nur die Anzahl der Enthüllungssektoren unterscheidet.

## **Flythrough‑Richtung und Bounce festlegen**

Setzen Sie auf der Ziel‑Folien den [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) auf `TransitionType.Flythrough`, bevor Sie den [Value](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/value/) als [IFlyThroughTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iflythroughtransition/) abrufen. Der ausgewählte Typ bestimmt, welche Einstellungen verfügbar sind. Setzen Sie [Direction](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iflythroughtransition/direction/) auf `In` oder `Out` aus [TransitionInOutDirectionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitioninoutdirectiontype/), um die Bewegungsrichtung zu wählen. Aktivieren Sie [HasBounce](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iflythroughtransition/hasbounce/), um dem Übergang ein Aufprallen hinzuzufügen.

Das Beispiel erstellt eine Folie mit einem Rechteck und eine Folie mit einem Kreis und klont dann das Paar. Beide Übergänge nutzen die Richtung „In“ und dauern zwei Sekunden. Nur der zweite enthält ein Aufprallen.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation();

var source = presentation.Slides[0];
var destination = presentation.Slides.AddEmptySlide(source.LayoutSlide);
source.Shapes.AddAutoShape(ShapeType.Rectangle, 50, 100, 240, 150);
destination.Shapes.AddAutoShape(ShapeType.Ellipse, 380, 200, 200, 200);

presentation.Slides.AddClone(source);
var destinationWithBounce = presentation.Slides.AddClone(destination);

foreach (var slide in new[] { destination, destinationWithBounce })
{
    var transition = slide.SlideShowTransition;
    transition.Type = TransitionType.Flythrough;
    transition.Duration = 2000;
    
    var flythrough = (IFlyThroughTransition)transition.Value;
    flythrough.Direction = TransitionInOutDirectionType.In;
    flythrough.HasBounce = slide == destinationWithBounce;
}

presentation.Save("flythrough.pptx", SaveFormat.Pptx);
```

Öffnen Sie `flythrough.pptx` in PowerPoint und drücken Sie **F5**, um die Bildschirmschau zu starten. Wechseln Sie von Folie 1 zu Folie 2, um die Bewegung ohne Aufprallen zu sehen, und dann von Folie 3 zu Folie 4, um sie mit Aufprallen zu sehen. Statische Folienbilder zeigen nur die Formen in Ruhe.

![Gleichzeitige PowerPoint‑Wiedergabe des Flythrough‑Übergangs ohne Aufprallen links und mit Aufprallen rechts.](flythrough-bounce.gif)

## **Fade Through Black mit dem Reveal‑Übergang**

Setzen Sie den Übergangstyp der Ziel‑Folien auf Reveal und verwenden Sie dann [IRevealTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/irevealtransition/), um [ThroughBlack](https://reference.aspose.com/slides/net/aspose.slides.slideshow/irevealtransition/throughblack/) zu aktivieren. Das Beispiel erstellt eine teal‑Quellfolie und eine coral‑Zielfolie und klont beide, sodass Sie denselben zweisekündigen Übergang mit deaktiviertem bzw. aktiviertem Durchblenden vergleichen können.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation();

var source = presentation.Slides[0];
var destination = presentation.Slides.AddClone(source);
StyleSlide(source, Color.Teal, "Source");
StyleSlide(destination, Color.Coral, "Destination");
presentation.Slides.AddClone(source);
presentation.Slides.AddClone(destination);

foreach (var index in new[] { 1, 3 })
{
    var transition = presentation.Slides[index].SlideShowTransition;
    transition.Type = TransitionType.Reveal;
    transition.Speed = TransitionSpeed.Slow;
    transition.Duration = 2000;

    var reveal = (IRevealTransition)transition.Value;
    reveal.Direction = TransitionLeftRightDirectionType.Left;
    reveal.ThroughBlack = index == 3;
}

presentation.Save("reveal-transitions.pptx", SaveFormat.Pptx);

void StyleSlide(ISlide slide, Color background, string label)
{
    slide.Background.Type = BackgroundType.OwnBackground;
    slide.Background.FillFormat.FillType = FillType.Solid;
    slide.Background.FillFormat.SolidFillColor.Color = background;

    var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 160, 180, 400, 130);
    shape.TextFrame.Text = label;
    shape.TextFrame.Paragraphs[0].Portions[0].PortionFormat.FontHeight = 44;
}
```

In einer PowerPoint‑Bildschirmschau gehen Sie von Folie 1 zu Folie 2. Teal blendet direkt in Coral über. Dann von Folie 3 zu Folie 4. Der Bildschirm wird kurz fast schwarz, bevor die Coral‑Folien erscheint. Beide Folien behalten ihre ursprünglichen Hintergrundfarben.

Die nachfolgenden Zeilen zeigen Frames aus PowerPoint in halben Sekundenabständen. Vergleichen Sie das mittlere Bild jeder Zeile, um den Effekt der Einstellung zu sehen.

![PowerPoint‑Wiedergabe mit deaktiviertem (oben) und aktiviertem (unten) ThroughBlack. Nur die untere Zeile geht fast schwarz darüber.](reveal-through-black.png)

## **Erweiterten Folienübergang hinzufügen**

Sie können konfigurieren, wie lange eine Folie sichtbar bleibt und ob ein Mausklick die Bildschirmschau voranbringt. Die folgenden Eigenschaften steuern dieses Verhalten:

- [AdvanceOnClick](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceonclick/) ermöglicht dem Betrachter, durch Mausklick weiterzuschalten.
- [AdvanceAfter](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceafter/) aktiviert das automatische Voranschreiten.
- [AdvanceAfterTime](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceaftertime/) gibt die Verzögerung vor dem automatischen Voranschreiten in Millisekunden an.

Aktivieren Sie sowohl Klick‑ als auch Timer‑Fortschritt, damit der Betrachter entweder per Klick weiterkommt oder auf den Timer wartet. Um nur den Timer zu nutzen, setzen Sie [AdvanceOnClick](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceonclick/) auf `false`. Die Verzögerung bestimmt, wann die Bildschirmschau fortschreitet; sie legt nicht die Dauer des visuellen Übergangseffekts fest.

Dieses Beispiel weist den ersten drei Folien unterschiedliche Effekte zu und aktiviert das automatische Voranschreiten nach 3 , 5  und 7 Sekunden. Mausklicks können diese Folien ebenfalls vorwärts bringen. Verwenden Sie eine Datei `input.pptx` mit mindestens drei Folien.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation("input.pptx");

if (presentation.Slides.Count >= 3)
{
    var firstTransition = presentation.Slides[0].SlideShowTransition;
    firstTransition.Type = TransitionType.Circle;
    firstTransition.AdvanceOnClick = true;
    firstTransition.AdvanceAfter = true;
    firstTransition.AdvanceAfterTime = 3000;

    var secondTransition = presentation.Slides[1].SlideShowTransition;
    secondTransition.Type = TransitionType.Comb;
    secondTransition.AdvanceOnClick = true;
    secondTransition.AdvanceAfter = true;
    secondTransition.AdvanceAfterTime = 5000;

    var thirdTransition = presentation.Slides[2].SlideShowTransition;
    thirdTransition.Type = TransitionType.Zoom;
    thirdTransition.AdvanceOnClick = true;
    thirdTransition.AdvanceAfter = true;
    thirdTransition.AdvanceAfterTime = 7000;

    presentation.Save("advanced-transitions.pptx", SaveFormat.Pptx);
}
else
{
    Console.WriteLine("The input presentation must contain at least three slides.");
}
```

Um zu prüfen, ob das timer‑basierte Voranschreiten aktiviert ist, lesen Sie [AdvanceAfter](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceafter/). Eine gespeicherte Verzögerung allein zeigt nicht an, dass der Timer aktiv ist.

Das nächste Beispiel öffnet die oben gespeicherte Datei, meldet jeden aktivierten Timer und deaktiviert das automatische Voranschreiten für Folien mit einer Verzögerung von mehr als zwei Sekunden. Für diese Folien wird der Mausklick aktiviert und die geänderten Einstellungen werden gespeichert.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("advanced-transitions.pptx");

foreach (var slide in presentation.Slides)
{
    var transition = slide.SlideShowTransition;

    if (transition.AdvanceAfter)
    {
        Console.WriteLine($"Slide {slide.SlideNumber}: advance after {transition.AdvanceAfterTime} ms.");

        if (transition.AdvanceAfterTime > 2000)
        {
            transition.AdvanceAfter = false;
            transition.AdvanceOnClick = true;
        }
    }
}

presentation.Save("adjusted-transitions.pptx", SaveFormat.Pptx);
```

## **Übergangszeit exakt steuern**

Verwenden Sie [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/), um die genaue Länge eines Übergangseffekts in Millisekunden anzugeben. Die [SlideShowTransition](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/slideshowtransition/)-Eigenschaft der Folie stellt diese Einstellungen über [ISlideShowTransition](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/) bereit:

| Eigenschaft | Zweck |
| --- | --- |
| [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) | Legt die Dauer des Übergangseffekts selbst in Millisekunden fest. |
| [AdvanceAfterTime](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/advanceaftertime/) | Gibt die Verzögerung vor dem automatischen Weiterblättern in Millisekunden an. Aktivieren Sie [AdvanceAfter](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceafter/), um den Timer zu nutzen. |
| [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/) | Wählt eine vordefinierte Geschwindigkeitskategorie aus [TransitionSpeed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionspeed/): Slow, Medium oder Fast. Sie wird verwendet, wenn keine exakte Dauer angegeben ist. |

[Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) steuert nur den Übergangseffekt; sie bestimmt nicht, wie lange die Folie sichtbar bleibt. Konfigurieren Sie die Verzögerung für das automatische Voranschreiten separat. Wenn keine explizite Dauer gesetzt ist, ermittelt Aspose.Slides die Effektdauer aus dem Übergangstyp und dem [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/)-Wert.

### **Dieselbe Dauer auf alle Folien anwenden**

Für ein gleichmäßiges Tempo wenden Sie denselben Effekt und dieselbe exakte Dauer auf jede Folie an. Dieses Beispiel lädt `input.pptx`, wählt Fade aus [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/) und gibt jedem Übergang eine Dauer von 750 Millisekunden. Es aktiviert zudem das automatische Voranschreiten nach 5 000 Millisekunden und deaktiviert das Voranschreiten per Mausklick, bevor das Ergebnis als PPTX gespeichert wird.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation("input.pptx");

foreach (var slide in presentation.Slides)
{
    var transition = slide.SlideShowTransition;
    transition.Type = TransitionType.Fade;
    transition.Duration = 750;

    // Konfigurieren Sie das automatische Voranschreiten unabhängig von der Effektdauer.
    transition.AdvanceAfter = true;
    transition.AdvanceAfterTime = 5000;
    transition.AdvanceOnClick = false;
}

presentation.Save("precise-transitions.pptx", SaveFormat.Pptx);
```

### **Unterschiedliche Dauern für einzelne Folien festlegen**

Verschiedene Folien können unterschiedliche Effektdauern haben. Zum Beispiel kann eine Titelfolie einen kurzen Übergang erhalten, während eine Abschnittseinleitung einen längeren Übergang nutzt. Dieses Beispiel setzt 500 Millisekunden für die erste Folie und 1 200 Millisekunden für die zweite Folie. Verwenden Sie eine Datei `input.pptx` mit mindestens zwei Folien.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation("input.pptx");

if (presentation.Slides.Count >= 2)
{
    var firstTransition = presentation.Slides[0].SlideShowTransition;
    firstTransition.Type = TransitionType.Fade;
    firstTransition.Duration = 500;

    var secondTransition = presentation.Slides[1].SlideShowTransition;
    secondTransition.Type = TransitionType.Push;
    secondTransition.Duration = 1200;

    presentation.Save("individual-transition-durations.pptx", SaveFormat.Pptx);
}
else
{
    Console.WriteLine("The input presentation must contain at least two slides.");
}
```

### **Übergänge mit animierten Ausgaben koordinieren**

Wenn Sie ein [animated GIF](/slides/de/net/convert-powerpoint-to-animated-gif/), eine [HTML5‑Präsentation](/slides/de/net/export-to-html5/) oder ein [Video](/slides/de/net/convert-powerpoint-to-video/) erstellen, setzen Sie exakte Übergangsdauern vor dem Export, um das gewünschte Tempo zu erreichen. Verwenden Sie zum Beispiel einen 600‑Millisekunden‑Fade zwischen Szenen und passen Sie die jeweiligen Voranschritt‑Verzögerungen separat an, damit genug Zeit für Erzählen oder Inhalt bleibt.

Für GIF und Video koordinieren Sie die Ausgabebildrate mit der Effektdauer: 600 Millisekunden entsprechen 18 Frames bei 30 Frames pro Sekunde. In HTML5 aktivieren Sie animierte Übergänge in den Exporteinstellungen. Prüfen Sie die unterstützten Effekte und Zeiteinstellungen des gewählten Exportformats und schauen Sie sich die Ausgabe an, um die Synchronisation zu bestätigen.

### **Eine vorhandene Übergangsdauer auslesen**

Lesen Sie [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) aus, bevor Sie den Übergang ändern, um festzustellen, ob ein expliziter Wert gespeichert ist. Ein Wert von `-1` bedeutet, dass keine explizite Dauer gesetzt ist; ein nicht‑negativer Wert gibt die gespeicherte Dauer in Millisekunden an. Der nicht gesetzte Wert ist nicht die berechnete Wiedergabedauer: Aspose.Slides verwendet den Übergangstyp und den [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/), um diese Dauer zu bestimmen. Das Setzen eines Übergangstyps kann eine Dauer initialisieren, daher sollten Sie zuerst die Originaleinstellungen prüfen.

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation("input.pptx");

foreach (var slide in presentation.Slides)
{
    var transition = slide.SlideShowTransition;
    var duration = transition.Duration;

    if (duration >= 0)
    {
        Console.WriteLine($"Slide {slide.SlideNumber}: stored transition duration is {duration} ms.");
    }
    else
    {
        Console.WriteLine($"Slide {slide.SlideNumber}: no explicit duration; timing depends on {transition.Type} and {transition.Speed}.");
    }
}
```

## **Morph‑Übergang**

Der Morph‑Übergang animiert Änderungen zwischen Objekten auf aufeinanderfolgenden Folien. Um einen einfachen Morph‑Effekt zu erzeugen, klonen Sie eine Folie, verschieben oder skalieren ein Objekt auf dem Klon und wenden den Morph‑Übergang auf die zweite Folie an. Dadurch erhalten die entsprechenden Objekte eine Animation von ihrem ursprünglichen in den geänderten Zustand.

Das folgende Beispiel erstellt eine Folie mit einem Textrechteck, klont die Folie und ändert die Position und Größe des Rechtecks auf dem Klon. Anschließend wird für die zweite Folie Morph aus der Aufzählung [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/) ausgewählt. Öffnen Sie die gespeicherte Datei in einem Präsentationsviewer, der Morph unterstützt, um den Effekt während einer Bildschirmschau zu sehen.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation();

var firstSlide = presentation.Slides[0];
var rectangle = firstSlide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 400, 100);
rectangle.TextFrame.Text = "Morph transition";

var secondSlide = presentation.Slides.AddClone(firstSlide);
var movedRectangle = secondSlide.Shapes[0];
movedRectangle.X += 100;
movedRectangle.Y += 50;
movedRectangle.Width -= 200;
movedRectangle.Height -= 10;

secondSlide.SlideShowTransition.Type = TransitionType.Morph;

presentation.Save("morph-transition.pptx", SaveFormat.Pptx);
```

## **Morph‑Übergangstypen**

Die Aufzählung [TransitionMorphType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionmorphtype/) bestimmt, wie Morph Inhalte abgleicht und animiert:

- [ByObject](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionmorphtype/) behandelt jede Form als ganzes Objekt.
- [ByWord](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionmorphtype/) animiert Text, indem nach Möglichkeit Wörter abgeglichen werden.
- [ByChar](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionmorphtype/) animiert Text, indem nach Möglichkeit Zeichen abgeglichen werden.

Setzen Sie den Übergang [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) auf Morph, bevor Sie dessen [Value](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/value/) abrufen. Der zurückgegebene Wert liefert die [IMorphTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/imorphtransition/)-Schnittstelle, deren [MorphType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/imorphtransition/morphtype/)‑Eigenschaft den Abgleichmodus auswählt.

Dieses Beispiel öffnet die im vorherigen Abschnitt erstellte Präsentation und konfiguriert die zweite Folie für wortbasiertes Morph‑Animation.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation("morph-transition.pptx");

if (presentation.Slides.Count >= 2)
{
    var transition = presentation.Slides[1].SlideShowTransition;
    transition.Type = TransitionType.Morph;

    if (transition.Value is IMorphTransition morphTransition)
    {
        morphTransition.MorphType = TransitionMorphType.ByWord;
        presentation.Save("morph-by-word.pptx", SaveFormat.Pptx);
    }
    else
    {
        Console.WriteLine("Morph transition options are unavailable.");
    }
}
else
{
    Console.WriteLine("The input presentation must contain at least two slides.");
}
```

<!-- visual-explanation:slide-transition:start -->
[![Morph‑Abgleichseinheiten gezeigt als ganze Form, einzelne Wörter und einzelne Zeichen.](visual-slide-transition-76bdbee41cb7.svg)](visual-slide-transition-76bdbee41cb7.svg)

*Morph kann ganze Formen, Wörter oder Zeichen abgleichen, wo dies möglich ist. Diese Kästchen kennzeichnen die Abgleichseinheiten statt die beobachtete Bewegung. Das Beispiel wählt ByWord auf der zweiten Folie aus.*
<!-- visual-explanation:slide-transition:end -->

## **Übergangseffekte festlegen**

Einige Übergänge bieten zusätzliche Optionen, etwa Richtung oder ob der Effekt von einem schwarzen Bildschirm startet. Die verfügbaren Optionen hängen vom gewählten Übergang [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) ab. Setzen Sie zuerst den Typ und verwenden Sie dann die passende Schnittstelle über dessen [Value](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/value/).

Das folgende Beispiel wendet einen Cut‑Übergang auf die erste Folie von `input.pptx` an. Es setzt [FromBlack](https://reference.aspose.com/slides/net/aspose.slides.slideshow/ioptionalblacktransition/fromblack/) über [IOptionalBlackTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/ioptionalblacktransition/), sodass der Übergang von einem schwarzen Bildschirm startet.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation("input.pptx");
var transition = presentation.Slides[0].SlideShowTransition;
transition.Type = TransitionType.Cut;

if (transition.Value is IOptionalBlackTransition cutTransition)
{
    cutTransition.FromBlack = true;
    presentation.Save("cut-from-black.pptx", SaveFormat.Pptx);
}
else
{
    Console.WriteLine("Cut transition options are unavailable.");
}
```

## **FAQ**

**Kann ich die Wiedergabegeschwindigkeit eines Folienübergangs steuern?**

Ja. Verwenden Sie [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/), wenn Sie eine exakte Effektdauer in Millisekunden benötigen. Nutzen Sie [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/), wenn eine vordefinierte [TransitionSpeed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionspeed/)-Kategorie – Slow, Medium oder Fast – ausreicht und keine explizite Dauer festgelegt ist. Diese Einstellungen steuern den Übergangseffekt unabhängig von der automatischen Voranschritt‑Verzögerung.

**Kann ich einer Transition Audio anhängen und es wiederholen lassen?**

Ja. Weisen Sie eingebettetes Audio [Sound](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/sound/) zu, setzen Sie [SoundMode](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/soundmode/) auf StartSound aus der Aufzählung [TransitionSoundMode](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionsoundmode/), und aktivieren Sie [SoundLoop](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/soundloop/). Das Audio wird wiederholt, bis das nächste Sound‑Ereignis in der Bildschirmschau eintritt.

**Was ist der schnellste Weg, denselben Übergang auf alle Folien anzuwenden?**

Durchlaufen Sie die [Slides](https://reference.aspose.com/slides/net/aspose.slides/presentation/slides/)-Sammlung der Präsentation und setzen Sie für jede Folie den Übergang [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) auf denselben Wert. Setzen Sie Timing‑ und Effektoptionen im selben Durchlauf, um das Verhalten über alle Folien hinweg konsistent zu halten.

**Wie kann ich prüfen, welcher Übergang aktuell einer Folie zugewiesen ist?**

Lesen Sie die [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/)‑Eigenschaft der [SlideShowTransition](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/slideshowtransition/) der Folie aus. Sie liefert einen Wert aus der Aufzählung [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/); None bedeutet, dass kein Übergangseffekt angewendet ist.