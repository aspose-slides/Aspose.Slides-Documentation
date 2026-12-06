---
title: Erstellen und Ändern benutzerdefinierter Animationsverhalten in PHP
linktitle: Benutzerdefinierte Animation
type: docs
weight: 151
url: /de/php-java/custom-animation/
keywords:
- benutzerdefinierte Animation
- Animationsverhalten
- Bewegungspfad
- PowerPoint
- Präsentation
- PHP
- Aspose.Slides
description: "Erstellen, inspizieren und ändern Sie benutzerdefinierte Animationsverhalten und editierbare Bewegungspfade in PowerPoint-Präsentationen mit Aspose.Slides für PHP via Java."
---
## **Übersicht**

Benutzerdefinierte Animationsverhalten ermöglichen es Ihnen, einzelne Vorgänge innerhalb eines Animationseffekts zu steuern, z. B. das Ändern einer Farbe, das Drehen einer Form oder das Folgen eines editierbaren Bewegungspfads. Dieses Handbuch zeigt, wie man Verhaltensweisen erstellt und kombiniert, ihr Timing konfiguriert, vorhandene Animationen inspiziert und ändert und prüft, dass ihre Eigenschaften das Speichern und erneute Öffnen einer Präsentation überstehen.

Für vordefinierte Effekte und Klickauslöser siehe [Shape Animation](/slides/de/php-java/shape-animation/).

## **Verstehen des Animationsmodells**

Eine Animation ist organisiert als **Timeline → Sequence → Effect → Behaviors**:

- Jede Folie hat eine Timeline, die ihre Hauptsequenz und interaktive Sequenzen enthält.
- Eine [Sequence](https://reference.aspose.com/slides/php-java/aspose.slides/sequence/) enthält Effekte, die möglicherweise unterschiedliche Formen ansprechen.
- Ein [Effect](https://reference.aspose.com/slides/php-java/aspose.slides/effect/) identifiziert eine Zielform, eine Voreinstellung, einen Subtyp und das Timing des Effekts.
- Die von [Effect::getBehaviors](https://reference.aspose.com/slides/php-java/aspose.slides/effect/#getBehaviors) zurückgegebene Sammlung enthält die Vorgänge, die den Effekt umsetzen: Farbwechsel, Bewegung, Drehung, Setzen einer Eigenschaft usw.

## **Einzelne Verhaltensweisen erstellen**

Rufen Sie [Sequence::addEffect](https://reference.aspose.com/slides/php-java/aspose.slides/sequence/#addEffect) auf, um einen Effekt zu erstellen und auf die [getBehaviors](https://reference.aspose.com/slides/php-java/aspose.slides/effect/#getBehaviors)‑Sammlung zuzugreifen. Eine Voreinstellung kann diese Sammlung automatisch füllen. Behalten Sie deren Vorgänge bei, wenn Sie die Voreinstellung erweitern, oder verwenden Sie [clear](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/#clear) beim bewussten Ersetzen.

[BehaviorFactory](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/) erstellt die acht Verhaltensarten, die unten illustriert sind. Bewegung wird in [Build a Motion Path](#build-a-motion-path) behandelt. Jeder Code‑Snippet enthält die notwendigen Imports und geht davon aus, dass die PHP/Java‑Bridge und die Aspose.Slides‑PHP‑Bibliothek geladen sind. Spätere Bearbeitungsbeispiele geben an, welche Ausgabedatei sie verwenden.

### **Drehung**

Verwenden Sie [createRotationEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createRotationEffect), um eine Drehung zu erzeugen. [getBy](https://reference.aspose.com/slides/php-java/aspose.slides/rotationeffect/#getBy) gibt einen relativen Winkel in Grad an; [getFrom](https://reference.aspose.com/slides/php-java/aspose.slides/rotationeffect/#getFrom) und [getTo](https://reference.aspose.com/slides/php-java/aspose.slides/rotationeffect/#getTo) geben die Endpunkte an.

Das Beispiel startet mit einem Spin‑Effekt, ersetzt dessen Voreinstellungs‑Vorgänge durch ein Dreh‑Verhalten und weist diesem Vorgang eine zweisekündige Dauer zu. Ein relativer Winkel von 90 Grad entspricht einer Vierteldrehung von der Ausgangsausrichtung der Form, sodass kein expliziter Startwinkel nötig ist.

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\EffectSubtype;
use aspose\slides\EffectTriggerType;
use aspose\slides\EffectType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$baseDirectory = getcwd();

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 100, 100, 160, 80);

    $effect = $slide->getTimeline()->getMainSequence()->addEffect($shape, EffectType::Spin, EffectSubtype::None, EffectTriggerType::OnClick);
    $effect->getBehaviors()->clear();

    $factory = new BehaviorFactory();
    $rotation = $factory->createRotationEffect();
    $rotation->setBy(90);
    $rotation->getTiming()->setDuration(2);

    $effect->getBehaviors()->add($rotation);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "rotation.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

`rotation.pptx` enthält eine Form und ein Dreh‑Verhalten. Die Sammlung, das Timing und die nachfolgenden Dreh‑Bearbeitungsbeispiele verwenden diese Datei.

### **Skalierung**

Verwenden Sie [createScaleEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createScaleEffect) mit X‑/Y‑Prozentwerten: [getFrom](https://reference.aspose.com/slides/php-java/aspose.slides/scaleeffect/#getFrom) und [getTo](https://reference.aspose.com/slides/php-java/aspose.slides/scaleeffect/#getTo) beschreiben Größe zu Beginn und am Ende, während [getBy](https://reference.aspose.com/slides/php-java/aspose.slides/scaleeffect/#getBy) eine relative Änderung angibt. Hier bedeutet 100 % die Originalgröße.

Das Beispiel vergrößert beide Dimensionen von 100 % auf 125 % über zwei Sekunden. Gleiche horizontale und vertikale Prozentsätze erhalten die Proportionen der Form; unterschiedliche Prozentsätze würden eine Dimension stärker strecken als die andere.

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\EffectSubtype;
use aspose\slides\EffectTriggerType;
use aspose\slides\EffectType;
use aspose\slides\Point2DFloat;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$baseDirectory = getcwd();

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 100, 100, 160, 80);

    $effect = $slide->getTimeline()->getMainSequence()->addEffect($shape, EffectType::GrowShrink, EffectSubtype::None, EffectTriggerType::OnClick);
    $effect->getBehaviors()->clear();

    $factory = new BehaviorFactory();
    $scale = $factory->createScaleEffect();
    $initialSize = new Point2DFloat(100, 100);
    $scale->setFrom($initialSize);
    $targetSize = new Point2DFloat(125, 125);
    $scale->setTo($targetSize);
    $scale->getTiming()->setDuration(2);

    $effect->getBehaviors()->add($scale);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "scale.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

### **Farbe**

Wählen Sie, wie PowerPoint zwischen den [getFrom](https://reference.aspose.com/slides/php-java/aspose.slides/coloreffect/#getFrom)- und [getTo](https://reference.aspose.com/slides/php-java/aspose.slides/coloreffect/#getTo)-Füllfarben interpoliert, mittels [ColorEffect::setColorSpace](https://reference.aspose.com/slides/php-java/aspose.slides/coloreffect/#setColorSpace). [ColorSpace::RGB](https://reference.aspose.com/slides/php-java/aspose.slides/colorspace/) interpoliert die Rot‑, Grün‑ und Blau‑Kanäle. HSL verwendet Farbton, Sättigung und Helligkeit. Für HSL wählt [ColorEffect::setDirection](https://reference.aspose.com/slides/php-java/aspose.slides/coloreffect/#setDirection) den [clockwise or counterclockwise](https://reference.aspose.com/slides/php-java/aspose.slides/colordirection/)-Pfad um das Farbkreisscheibenrad. Beide Richtungen bewegen sich vom Start‑ zur Endfarbe, während die Form an Ort und Stelle bleibt.

Das Beispiel nutzt [createColorEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createColorEffect), um die Füllung von drei Rechtecken von Rot nach Blau zu animieren. Alle drei starten gleichzeitig und laufen sechs Sekunden lang.

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\BehaviorProperty;
use aspose\slides\ColorDirection;
use aspose\slides\ColorSpace;
use aspose\slides\EffectSubtype;
use aspose\slides\EffectTriggerType;
use aspose\slides\EffectType;
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$baseDirectory = getcwd();

$red = new Java("java.awt.Color", 255, 0, 0);
$blue = new Java("java.awt.Color", 0, 0, 255);

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $factory = new BehaviorFactory();

    $labels = ["RGB", "HSL clockwise", "HSL counterclockwise"];
    $spaces = [ColorSpace::RGB, ColorSpace::HSL, ColorSpace::HSL];
    $directions = [ColorDirection::Clockwise, ColorDirection::Clockwise, ColorDirection::CounterClockwise];

    $x = 30;
    foreach ($labels as $i => $label) {
        $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, $x, 190, 210, 120);
        $shape->addTextFrame($label);
        $shape->getFillFormat()->setFillType(FillType::Solid);
        $shape->getFillFormat()->getSolidFillColor()->setColor($red);

        $effect = $slide->getTimeline()->getMainSequence()->addEffect($shape, EffectType::ChangeFillColor, EffectSubtype::None, EffectTriggerType::WithPrevious);
        $effect->getBehaviors()->clear();

        $color = $factory->createColorEffect();
        $color->getProperties()->add(BehaviorProperty::getFillColor()->getValue());
        $color->getFrom()->setColor($red);
        $color->getTo()->setColor($blue);
        $color->setColorSpace($spaces[$i]);
        $color->setDirection($directions[$i]);
        $color->getTiming()->setDuration(6);
        $effect->getBehaviors()->add($color);

        $x += 225;
    }

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "color-spaces.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

Öffnen Sie `color-spaces.pptx` in PowerPoint und drücken Sie **F5**, um die Bildschirmpräsentation zu starten. Beobachten Sie die Füllungen in der Mitte des Übergangs. Das RGB‑Rechteck durchläuft dunkles Lila, das im Uhrzeigersinn drehende HSL‑Rechteck Grün und das gegen den Uhrzeigersinn drehende HSL‑Rechteck ein helles Magenta.

![Drei Rechtecke, die in PowerPoint von Rot nach Blau wechseln, jeweils durch dunkles Lila, Grün bzw. Magenta.](color-spaces.gif)

### **Filter**

Verwenden Sie [createFilterEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createFilterEffect), um einen Wisch‑Effekt auszuwählen. [getType](https://reference.aspose.com/slides/php-java/aspose.slides/filtereffect/#getType), [getSubtype](https://reference.aspose.com/slides/php-java/aspose.slides/filtereffect/#getSubtype) und [getReveal](https://reference.aspose.com/slides/php-java/aspose.slides/filtereffect/#getReveal) geben den Filter, die Richtung und an, ob die Form gezeigt oder verborgen werden soll.

Dieses Beispiel konfiguriert einen zweisekündigen Wisch, der die Form mit dem Subtyp „right-direction“ sichtbar macht. Die Filtereinstellungen gehören zum Verhalten im Effekt, daher werden sie nach dem Entfernen der ursprünglichen Voreinstellungs‑Vorgänge konfiguriert.

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\EffectSubtype;
use aspose\slides\EffectTriggerType;
use aspose\slides\EffectType;
use aspose\slides\FilterEffectRevealType;
use aspose\slides\FilterEffectSubtype;
use aspose\slides\FilterEffectType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$baseDirectory = getcwd();

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 100, 100, 160, 80);

    $effect = $slide->getTimeline()->getMainSequence()->addEffect($shape, EffectType::Wipe, EffectSubtype::None, EffectTriggerType::OnClick);
    $effect->getBehaviors()->clear();

    $factory = new BehaviorFactory();
    $filter = $factory->createFilterEffect();
    $filter->setType(FilterEffectType::Wipe);
    $filter->setSubtype(FilterEffectSubtype::Right);
    $filter->setReveal(FilterEffectRevealType::In);
    $filter->getTiming()->setDuration(2);

    $effect->getBehaviors()->add($filter);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "filter.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

### **Eigenschaft**

Verwenden Sie [createPropertyEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createPropertyEffect), um die Deckkraft zu animieren. [getFrom](https://reference.aspose.com/slides/php-java/aspose.slides/propertyeffect/#getFrom), [getTo](https://reference.aspose.com/slides/php-java/aspose.slides/propertyeffect/#getTo) und [getBy](https://reference.aspose.com/slides/php-java/aspose.slides/propertyeffect/#getBy) sind Zeichenketten, die über [getValueType](https://reference.aspose.com/slides/php-java/aspose.slides/propertyeffect/#getValueType) und [getCalcMode](https://reference.aspose.com/slides/php-java/aspose.slides/propertyeffect/#getCalcMode) interpretiert werden. Wählen Sie Endpunkte oder einen relativen Versatz, anstatt alle drei ununterscheidend zu setzen.

Hier ist das ausgewählte Attribut Deckkraft, und die numerischen Zeichenketten stellen eine Änderung von 25 % Deckkraft zu voller Deckkraft dar. Lineare Interpolation beschreibt eine allmähliche Veränderung zwischen diesen Werten. Beim Anpassen dieses Beispiels an ein anderes Attribut wählen Sie einen Werttyp und Endwerte, die zu diesem Attribut passen.

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\BehaviorProperty;
use aspose\slides\EffectSubtype;
use aspose\slides\EffectTriggerType;
use aspose\slides\EffectType;
use aspose\slides\Presentation;
use aspose\slides\PropertyCalcModeType;
use aspose\slides\PropertyValueType;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$baseDirectory = getcwd();

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 100, 100, 160, 80);

    $effect = $slide->getTimeline()->getMainSequence()->addEffect($shape, EffectType::Fade, EffectSubtype::None, EffectTriggerType::OnClick);
    $effect->getBehaviors()->clear();

    $factory = new BehaviorFactory();
    $property = $factory->createPropertyEffect();
    $property->getProperties()->add(BehaviorProperty::getStyleOpacity()->getValue());
    $property->setValueType(PropertyValueType::Number);
    $property->setCalcMode(PropertyCalcModeType::Linear);
    $property->setFrom("0.25");
    $property->setTo("1");
    $property->getTiming()->setDuration(2);

    $effect->getBehaviors()->add($property);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "property.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

### **Setzen**

Verwenden Sie [createSetEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createSetEffect), um die Sichtbarkeit über [getTo](https://reference.aspose.com/slides/php-java/aspose.slides/seteffect/#getTo) zuzuweisen. Ein Set‑Verhalten interpoliert nicht zwischen Endpunkten.

Das Beispiel wählt das Sichtbarkeits‑Attribut und weist die Zeichenkette `visible` zu, wenn das Verhalten ausgeführt wird. Das Rechteck ist in dieser Minimalpräsentation bereits sichtbar, sodass die Zuweisung allein möglicherweise keine offensichtliche visuelle Änderung bewirkt. Eine solche Operation ist nützlich im Rahmen eines größeren Effekts, der ebenfalls steuert, wann die Form verborgen oder sichtbar wird.

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\BehaviorProperty;
use aspose\slides\EffectSubtype;
use aspose\slides\EffectTriggerType;
use aspose\slides\EffectType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$baseDirectory = getcwd();

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 100, 100, 160, 80);

    $effect = $slide->getTimeline()->getMainSequence()->addEffect($shape, EffectType::Appear, EffectSubtype::None, EffectTriggerType::OnClick);
    $effect->getBehaviors()->clear();

    $factory = new BehaviorFactory();
    $set = $factory->createSetEffect();
    $set->getProperties()->add(BehaviorProperty::getStyleVisibility()->getValue());
    $set->setTo("visible");

    $effect->getBehaviors()->add($set);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "set.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

### **Befehl**

Verwenden Sie [createCommandEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createCommandEffect) und konfigurieren Sie [getType](https://reference.aspose.com/slides/php-java/aspose.slides/commandeffect/#getType), [getCommandString](https://reference.aspose.com/slides/php-java/aspose.slides/commandeffect/#getCommandString) und [getShapeTarget](https://reference.aspose.com/slides/php-java/aspose.slides/commandeffect/#getShapeTarget). Legen Sie eine WAV‑Aufnahme namens `sample.wav` im Arbeitsverzeichnis ab. Dieses Beispiel bettet sie mit [addAudioFrameEmbedded](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addAudioFrameEmbedded) ein und fügt dem Audio‑Frame einen Abspiel‑Befehl hinzu.

Der Audio‑Frame ist sowohl Ziel des Effekts als auch Ziel des Befehls. Das verbindet die Abspielanforderung mit der eingebetteten Aufnahme; ein reiner Befehls‑String identifiziert nicht, welches Medienobjekt gesteuert werden soll. Der Effekt ist so konfiguriert, dass er beim Klicken während der Bildschirmpräsentation startet.

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\CommandEffectType;
use aspose\slides\EffectSubtype;
use aspose\slides\EffectTriggerType;
use aspose\slides\EffectType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$baseDirectory = getcwd();

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $audioPath = $baseDirectory . DIRECTORY_SEPARATOR . "sample.wav";
    $audioStream = new Java("java.io.FileInputStream", $audioPath);
    try {
        $audioFrame = $slide->getShapes()->addAudioFrameEmbedded(100, 100, 40, 40, $audioStream);

        $effect = $slide->getTimeline()->getMainSequence()->addEffect($audioFrame, EffectType::MediaPlay, EffectSubtype::None, EffectTriggerType::OnClick);
        $effect->getBehaviors()->clear();

        $factory = new BehaviorFactory();
        $command = $factory->createCommandEffect();
        $command->setType(CommandEffectType::Call);
        $command->setCommandString("play");
        $command->setShapeTarget($audioFrame);

        $effect->getBehaviors()->add($command);

        $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "command.pptx", SaveFormat::Pptx);
    } finally {
        $audioStream->close();
    }
} finally {
    $presentation->dispose();
}
```

Beim Speichern wird der Befehl in `command.pptx` abgelegt; er spielt die Aufnahme nicht ab. Die Wiedergabe erfordert einen Präsentations‑Player, der den Befehl und sein Medien‑Ziel unterstützt.

## **Verwalten der Verhaltenssammlung**

[BehaviorCollection](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/) unterstützt [add](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/#add), [insert](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/#insert), [remove](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/#remove) und [removeAt](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/#removeAt). Dieses Beispiel öffnet `rotation.pptx`, fügt Skalierung hinzu, verschiebt sie vor die Drehung und entfernt die Drehung. Das Entfernen und erneute Einfügen desselben Objekts ändert dessen gespeicherte Position, ohne eine Kopie zu erzeugen.

Die Reihenfolge der Bearbeitungen ändert die Sammlung von Dreh‑→‑Skalierung zu Skalierung‑→‑Drehung und schließlich zu nur Skalierung. Indizes beziehen sich auf die aktuelle Sammlung, sodass die Entfernung den neuen Index der Drehung nach der Neuordnung verwendet. Die abschließende Aufzählung bestätigt, welches Verhalten gespeichert wird.

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\Point2DFloat;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$baseDirectory = getcwd();

$presentation = new Presentation($baseDirectory . DIRECTORY_SEPARATOR . "rotation.pptx");
try {
    $effect = $presentation->getSlides()->get_Item(0)->getTimeline()->getMainSequence()->get_Item(0);
    $behaviors = $effect->getBehaviors();

    $factory = new BehaviorFactory();
    $scale = $factory->createScaleEffect();
    $targetSize = new Point2DFloat(125, 125);
    $scale->setTo($targetSize);
    $scale->getTiming()->setDuration(2);

    $behaviors->add($scale);

    $behaviors->remove($scale);
    $behaviors->insert(0, $scale);
    $behaviors->removeAt(1);

    $behaviorCount = java_values($behaviors->getCount());
    for ($i = 0; $i < $behaviorCount; $i++) {
        $behavior = $behaviors->get_Item($i);
        echo java_values($behavior->getClass()->getSimpleName()) . PHP_EOL;
    }

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "collection-edited.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

Die Ausgabe ist `ScaleEffect`: nur die Skalierung bleibt erhalten. Die Reihenfolge der Sammlung erzeugt nicht automatisch ein sequenzielles Abarbeiten. Leeren Sie die Sammlung nur, wenn Sie sämtliche Vorgänge ersetzen wollen.

## **Timing von Verhaltensweisen konfigurieren**

Ein Verhalten besitzt ein eigenes [Timing](https://reference.aspose.com/slides/php-java/aspose.slides/timing/), unabhängig vom Timing, das über [Effect::getTiming](https://reference.aspose.com/slides/php-java/aspose.slides/effect/#getTiming) zurückgegeben wird. Das Effekt‑Timing plant den umgebenden Effekt; das Verhaltens‑Timing beschreibt einen Vorgang innerhalb davon.

### **Dauer, Verzögerung, Wiederholung und Beschleunigung festlegen**

Öffnen Sie `rotation.pptx` und setzen Sie die Dauer ([getDuration](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getDuration)) sowie die Auslöser‑Verzögerungszeit ([getTriggerDelayTime](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getTriggerDelayTime)) in Sekunden, dann konfigurieren Sie die Wiederholungszahl über [setRepeatCount](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#setRepeatCount). [getAccelerate](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getAccelerate) und [getDecelerate](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getDecelerate) sind Bruchteile der Dauer; halten Sie deren Summe ≤ 1.

Die Eingabedatei ist die im Dreh‑Beispiel erstellte Datei, wobei das erste Verhalten als Drehung bekannt ist. Dieses Beispiel ändert nur das Timing dieses Verhaltens; sein 90‑Grad‑Winkel bleibt unverändert. Das getrennte Behandeln von Winkel und Timing erleichtert die Anpassung der Geschwindigkeit, ohne die Animation neu zu bauen.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$baseDirectory = getcwd();

$presentation = new Presentation($baseDirectory . DIRECTORY_SEPARATOR . "rotation.pptx");
try {
    $effect = $presentation->getSlides()->get_Item(0)->getTimeline()->getMainSequence()->get_Item(0);

    $rotation = $effect->getBehaviors()->get_Item(0);
    $rotation->getTiming()->setDuration(2);
    $rotation->getTiming()->setTriggerDelayTime(0.5);
    $rotation->getTiming()->setRepeatCount(3);
    $rotation->getTiming()->setAccelerate(0.2);
    $rotation->getTiming()->setDecelerate(0.2);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "timing.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

Das Verhalten verwendet eine zweisekündige Dauer, eine halbe Sekunde Verzögerung und eine Wiederholungszahl von 3. Die ersten und letzten 20 % seiner Dauer werden für Beschleunigung bzw. Verzögerung genutzt.

Weitere Wiederholungs‑Policies umfassen [getRepeatDuration](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getRepeatDuration), [getRepeatUntilEndSlide](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getRepeatUntilEndSlide) und [getRepeatUntilNextClick](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getRepeatUntilNextClick); wählen Sie eine Policy, anstatt alle gleichzeitig zu aktivieren. [getAutoReverse](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getAutoReverse) spielt die Animation nach dem Vorwärtspass rückwärts ab. Beschleunigung und Verzögerung gelten für kontinuierliche Änderungen, nicht für diskrete Zuweisungen oder Befehle.

## **Erstellen eines Bewegungspfads**

Verwenden Sie [createMotionEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createMotionEffect), um Bewegung zu erzeugen. Seine [getFrom](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#getFrom), [getTo](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#getTo) und [getBy](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#getBy) beschreiben prozentbasierte Koordinaten oder Versätze. Für eine editierbare Route erstellen Sie ein [MotionPath](https://reference.aspose.com/slides/php-java/aspose.slides/motionpath/) und weisen es mit [MotionEffect::setPath](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#setPath) zu. [MotionPath](https://reference.aspose.com/slides/php-java/aspose.slides/motionpath/) speichert die Pfadbefehle.

[MotionCommandPathType](https://reference.aspose.com/slides/php-java/aspose.slides/motioncommandpathtype/) wählt die Operation:

| Befehl | Punkte | Bedeutung |
| --- | --- | --- |
| MoveTo | Eins | Legt die Ausgangsposition fest. |
| LineTo | Eins | Bewegt sich entlang eines geraden Segments zu dessen Endpunkt. |
| CurveTo | Drei | Folgt einer kubischen Kurve, definiert durch zwei Steuerpunkte und einen Endpunkt. |
| CloseLoop | Keine | Kehrt zur Ausgangsposition zurück. |
| End | Keine | Beendet den Pfad. |

[MotionPathPointsType](https://reference.aspose.com/slides/php-java/aspose.slides/motionpathpointstype/) beschreibt Eigenschaften der Punktbearbeitung, etwa Eck‑ oder Glättungspunkte. Es ersetzt nicht den Befehlstyp. Verwenden Sie für das untenstehende Kurvenbeispiel einen Kurven‑Punktetyp und für die geraden Segmente einen Eck‑Punktetyp.

Pfadkoordinaten werden auf die Folienmaße normiert: Ein X‑Versatz von 0,25 entspricht einem Viertel der Folienbreite, nicht 0,25 Punkten. Positives Y verläuft nach unten. Absolute Befehle geben Positionen im Pfad‑Koordinatensystem an; relative Befehle geben Versätze zur aktuellen Position an. Das ist unabhängig von [getOrigin](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#getOrigin), das den Bezug des Pfades festlegt, und von [getPathEditMode](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#getPathEditMode), das steuert, wie sich der Pfad bewegt, wenn die Form verschoben wird.

### **Geraden Pfad erstellen**

Erstellen Sie ein Bewegungs‑Verhalten mit einem Startpunkt, einem geraden Segment und einem End‑Befehl. [MotionPath::add](https://reference.aspose.com/slides/php-java/aspose.slides/motionpath/#add) nimmt den Befehlstyp, dessen Punkte, den Punktetyp und ein Flag für relative Koordinaten.

Der Startbefehl legt (0, 0) fest, und die Linie endet bei (0, 0.25), wodurch die Route einen horizontalen Versatz von einem Viertel der Folienbreite erhält. Der Endbefehl hat keinerlei Koordinatenpunkte. Sobald der Pfad zugewiesen ist, verbindet das Hinzufügen des Bewegungs‑Verhaltens zum Effekt diese Route mit dem Rechteck.

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\EffectSubtype;
use aspose\slides\EffectTriggerType;
use aspose\slides\EffectType;
use aspose\slides\MotionCommandPathType;
use aspose\slides\MotionOriginType;
use aspose\slides\MotionPath;
use aspose\slides\MotionPathPointsType;
use aspose\slides\Point2DFloat;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$baseDirectory = getcwd();

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 100, 100, 160, 80);

    $effect = $slide->getTimeline()->getMainSequence()->addEffect($shape, EffectType::PathRight, EffectSubtype::None, EffectTriggerType::OnClick);
    $effect->getBehaviors()->clear();

    $factory = new BehaviorFactory();
    $motion = $factory->createMotionEffect();
    $motion->setOrigin(MotionOriginType::Layout);
    $motion->getTiming()->setDuration(2);

    $path = new MotionPath();
    $startPoints = [new Point2DFloat(0, 0)];
    $path->add(MotionCommandPathType::MoveTo, $startPoints, MotionPathPointsType::Auto, false);
    $endPoints = [new Point2DFloat(0.25, 0)];
    $path->add(MotionCommandPathType::LineTo, $endPoints, MotionPathPointsType::Corner, false);
    $path->add(MotionCommandPathType::End, [], MotionPathPointsType::None, false);

    $motion->setPath($path);
    $effect->getBehaviors()->add($motion);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "motion.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

`motion.pptx` enthält ein Bewegungs‑Verhalten mit drei Pfadbefehlen. Die nachfolgenden Datei‑Bearbeitungsbeispiele nutzen diese bekannte Struktur.

### **Absolute und relative Koordinaten vergleichen**

Diese beiden Pfadobjekte beschreiben dieselbe Route. Der absolute Befehl endet bei (0, 0.3, 0.1); der relative Befehladdiert (0.1, 0.1) zur aktuellen Position, (0.2, 0).

Beide Pfade starten an derselben Position. Für die relative Linie addieren Sie dessen X‑ und Y‑Versatz zur aktuellen Position, um den Endpunkt zu erhalten; für die absolute Linie lesen Sie den Endpunkt direkt ab. Das bloße Umschalten des Flags ohne Umrechnung der Koordinaten würde eine andere Route beschreiben.

```php
use aspose\slides\MotionCommandPathType;
use aspose\slides\MotionPath;
use aspose\slides\MotionPathPointsType;
use aspose\slides\Point2DFloat;

$absolutePath = new MotionPath();
$absoluteStart = [new Point2DFloat(0.2, 0)];
$absolutePath->add(MotionCommandPathType::MoveTo, $absoluteStart, MotionPathPointsType::Auto, false);
$absoluteEnd = [new Point2DFloat(0.3, 0.1)];
$absolutePath->add(MotionCommandPathType::LineTo, $absoluteEnd, MotionPathPointsType::Corner, false);

$relativePath = new MotionPath();
$relativeStart = [new Point2DFloat(0.2, 0)];
$relativePath->add(MotionCommandPathType::MoveTo, $relativeStart, MotionPathPointsType::Auto, false);
$relativeOffset = [new Point2DFloat(0.1, 0.1)];
$relativePath->add(MotionCommandPathType::LineTo, $relativeOffset, MotionPathPointsType::Corner, true);
```

<!-- visual-explanation:custom-animation:start -->
[![Äquivalente Routen beginnen bei .2,0 und enden bei .3,.1, wobei entweder ein absoluter Endpunkt oder ein relativer .1,.1‑Versatz verwendet wird.](visual-custom-animation-2b5c03cbaedf.svg)](visual-custom-animation-2b5c03cbaedf.svg)

*Beide Pfadbefehle enden bei (0.3, 0.1). Der absolute Befehl gibt diesen Endpunkt an; der relative Befehl addiert (0.1, 0.1) zur aktuellen Position (0.2, 0). Die Diagramme zeigen Pfad‑Koordinaten‑Arithmetik, nicht gemessene Folienpixel.*
<!-- visual-explanation:custom-animation:end -->

### **Eine Linie durch eine Kurve ersetzen**

Öffnen Sie `motion.pptx` und ersetzen Sie dessen Linien‑Befehl durch eine kubische Kurve. Geben Sie zuerst die beiden Steuerpunkte an, gefolgt vom Endpunkt.

Die Ausgangsposition stammt vom vorhergehenden Befehl. Die ersten beiden Punkte formen die Kurve, der dritte ist das Ziel; sie sind nicht drei aufeinanderfolgende Ziele. Das gleichzeitige Aktualisieren von Befehlstyp, Punkt‑Bearbeitungstyp und Punkt‑Array hält das Segment konsistent zur neuen Geometrie.

```php
use aspose\slides\MotionCommandPathType;
use aspose\slides\MotionPathPointsType;
use aspose\slides\Point2DFloat;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$baseDirectory = getcwd();

$presentation = new Presentation($baseDirectory . DIRECTORY_SEPARATOR . "motion.pptx");
try {
    $effect = $presentation->getSlides()->get_Item(0)->getTimeline()->getMainSequence()->get_Item(0);
    $motion = $effect->getBehaviors()->get_Item(0);

    $path = $motion->getPath();
    $path->get_Item(1)->setCommandType(MotionCommandPathType::CurveTo);
    $path->get_Item(1)->setPointsType(MotionPathPointsType::CurveSmooth);
    $curvePoints = [new Point2DFloat(0.1, 0), new Point2DFloat(0.2, 0.1), new Point2DFloat(0.3, 0.1)];
    $path->get_Item(1)->setPoints($curvePoints);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "curve.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

Der Pfad in `curve.pptx` hat weiterhin drei Befehle; sein mittlerer Befehl definiert nun eine Kurve.

## **Gespeicherten Pfad inspizieren und bearbeiten**

Jeder [MotionCmdPath](https://reference.aspose.com/slides/php-java/aspose.slides/motioncmdpath/) stellt [getPoints](https://reference.aspose.com/slides/php-java/aspose.slides/motioncmdpath/#getPoints), [getCommandType](https://reference.aspose.com/slides/php-java/aspose.slides/motioncmdpath/#getCommandType), [getPointsType](https://reference.aspose.com/slides/php-java/aspose.slides/motioncmdpath/#getPointsType) und [isRelative](https://reference.aspose.com/slides/php-java/aspose.slides/motioncmdpath/#isRelative) bereit. Die folgenden Beispiele nutzen den bekannten dreibefehligen Pfad in `motion.pptx`. Für beliebige Eingaben erst das gewünschte Effekt finden und vor dem Editieren per Index Befehlstypen und Punktzahlen prüfen.

### **Befehle und Koordinaten lesen**

Lesen Sie den Pfad, ohne ihn zu verändern. End‑ und CloseLoop‑Befehle benötigen keine Punkte, daher sollte ein Null‑Punkt‑Array zugelassen werden.

Die Ausgabe ordnet jedem numerischen Befehlstyp sein relativer‑Koordinaten‑Flag zu, bevor die Punkte gelistet werden. So können Sie vor einer Pfad‑Modifikation Endpunkt von Versatz unterscheiden. Eine Kurve würde drei Punkte auflisten, während die gerade Linie in dieser Datei nur einen Punkt listet.

```php
use aspose\slides\Presentation;

$baseDirectory = getcwd();

$presentation = new Presentation($baseDirectory . DIRECTORY_SEPARATOR . "motion.pptx");
try {
    $effect = $presentation->getSlides()->get_Item(0)->getTimeline()->getMainSequence()->get_Item(0);
    $motion = $effect->getBehaviors()->get_Item(0);

    $path = $motion->getPath();
    $commandCount = java_values($path->getCount());
    for ($i = 0; $i < $commandCount; $i++) {
        $segment = $path->get_Item($i);
        $commandType = java_values($segment->getCommandType());
        $relative = java_values($segment->isRelative()) ? "true" : "false";
        echo $commandType . ", relative: " . $relative . PHP_EOL;
        $points = $segment->getPoints();
        if (!java_is_null($points)) {
            foreach ($points as $point) {
                echo "X=" . java_values($point->getX()) . ", Y=" . java_values($point->getY()) . PHP_EOL;
            }
        }
    }
} finally {
    $presentation->dispose();
}
```

Die Auflistung enthält einen Startpunkt, eine absolute Linie, die bei (0.25, 0) endet, und einen End‑Befehl.

### **Endpunkt ändern**

Öffnen Sie `motion.pptx` und ersetzen Sie das Punkt‑Array der Linie, um deren Endpunkt zu verschieben.

In der Eingabedatei ist Index 0 der Startbefehl und Index 1 die Linie. Das Ersetzen des einzelnen Punktes der Linie ändert ihr Ziel, ohne Befehlstyp, Timing oder Position in der Sammlung zu verändern. Da der Befehl absolute Koordinaten verwendet, gibt das neue Paar eine Position anstatt eines zusätzlichen Versatzes an.

```php
use aspose\slides\Point2DFloat;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$baseDirectory = getcwd();

$presentation = new Presentation($baseDirectory . DIRECTORY_SEPARATOR . "motion.pptx");
try {
    $effect = $presentation->getSlides()->get_Item(0)->getTimeline()->getMainSequence()->get_Item(0);

    $motion = $effect->getBehaviors()->get_Item(0);
    $endPoints = [new Point2DFloat(0.4, 0.1)];
    $motion->getPath()->get_Item(1)->setPoints($endPoints);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "motion-endpoint.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

Die Linie in `motion-endpoint.pptx` endet bei (0.4, 0.1); die Originaldatei bleibt unverändert.

### **Segment ersetzen**

Verwenden Sie [insert](https://reference.aspose.com/slides/php-java/aspose.slides/motionpath/#insert) und [removeAt](https://reference.aspose.com/slides/php-java/aspose.slides/motionpath/#removeAt), um die Linie in `motion.pptx` zu ersetzen. Das Einfügen verschiebt die alte Linie zu Index 2.

Damit wird demonstriert, dass ein Befehl‑Objekt ersetzt wird, anstatt seine bestehenden Koordinaten zu editieren. Nach dem Einfügen enthält die Sammlung temporär den Startbefehl, die neue Linie, die alte Linie und den End‑Befehl. Das Entfernen von Index 2 verwirft die alte Linie und lässt die neue Route bestehen.

```php
use aspose\slides\MotionCommandPathType;
use aspose\slides\MotionPathPointsType;
use aspose\slides\Point2DFloat;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$baseDirectory = getcwd();

$presentation = new Presentation($baseDirectory . DIRECTORY_SEPARATOR . "motion.pptx");
try {
    $effect = $presentation->getSlides()->get_Item(0)->getTimeline()->getMainSequence()->get_Item(0);
    $motion = $effect->getBehaviors()->get_Item(0);

    $path = $motion->getPath();
    $replacementPoints = [new Point2DFloat(0.2, 0.1)];
    $path->insert(1, MotionCommandPathType::LineTo, $replacementPoints, MotionPathPointsType::Corner, false);
    $path->removeAt(2);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "motion-edited.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

Der gespeicherte Pfad hat weiterhin drei Befehle, wobei die neue Linie bei (0.2, 0.1) endet und der End‑Befehl zuletzt steht.

## **Vorhandenes Verhalten ändern und überprüfen**

Wenn der Index des Verhaltens unbekannt ist, selektieren Sie es nach Typ. Dieses Beispiel öffnet `rotation.pptx`, findet dessen [RotationEffect](https://reference.aspose.com/slides/php-java/aspose.slides/rotationeffect/), ändert den Winkel und prüft den gespeicherten Wert nach erneutem Öffnen.

Der Typ‑Check lässt die Schleife Verhaltensweisen überspringen, die keine Drehungen sind. Der zweite Ladevorgang liest die gespeicherte Datei in ein separates Präsentationsobjekt, sodass der Vergleich persistente Daten prüft und nicht den noch im Speicher befindlichen Wert. Dieses Beispiel geht weiterhin davon aus, dass der bekannte Effekt zuerst in der Hauptsequenz steht; die Auswahl nach Typ findet nicht in einer beliebigen Präsentation das richtige Effekt.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$baseDirectory = getcwd();

$rotationClass = new JavaClass("com.aspose.slides.IRotationEffect");

$presentation = new Presentation($baseDirectory . DIRECTORY_SEPARATOR . "rotation.pptx");
try {
    $effect = $presentation->getSlides()->get_Item(0)->getTimeline()->getMainSequence()->get_Item(0);

    $behaviors = $effect->getBehaviors();
    $behaviorCount = java_values($behaviors->getCount());
    for ($i = 0; $i < $behaviorCount; $i++) {
        $behavior = $behaviors->get_Item($i);
        if (java_instanceof($behavior, $rotationClass)) {
            $rotation = $behavior;
            $rotation->setBy(180);
        }
    }

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "rotation-edited.pptx", SaveFormat::Pptx);

    $reopened = new Presentation($baseDirectory . DIRECTORY_SEPARATOR . "rotation-edited.pptx");
    try {
        $savedEffect = $reopened->getSlides()->get_Item(0)->getTimeline()->getMainSequence()->get_Item(0);

        $savedBehaviors = $savedEffect->getBehaviors();
        $savedBehaviorCount = java_values($savedBehaviors->getCount());
        for ($i = 0; $i < $savedBehaviorCount; $i++) {
            $behavior = $savedBehaviors->get_Item($i);
            if (java_instanceof($behavior, $rotationClass)) {
                $rotation = $behavior;
                $preserved = abs(java_values($rotation->getBy()) - 180) < 0.001;
                echo "Rotation preserved: " . ($preserved ? "true" : "false") . PHP_EOL;
            }
        }
    } finally {
        $reopened->dispose();
    }
} finally {
    $presentation->dispose();
}
```

Die Ausgabe lautet `Rotation preserved: true`. Verwenden Sie dasselbe Typ‑Check‑Muster für andere Verhaltensweisen. Für einen vollständigen Erhaltungs‑Check vergleichen Sie Ziel‑Form, Effekt, Verhaltenstypen und Reihenfolge, Timing und Pfadbefehle. Nutzen Sie für Gleitkomma‑Werte eine numerische Toleranz. Für Präsentationen mit unbekanntem Animations‑Layout siehe [Read Shape Animations](/slides/de/php-java/shape-animation/#read-shape-animations) zur Durchquerung von Haupt‑ und interaktiven Sequenzen.

## **Verhaltensreihenfolge, Voreinstellungen und Wiedergabe**

Die Reihenfolge in [BehaviorCollection](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/) ist die gespeicherte Reihenfolge der Vorgänge eines Effekts. Sie stellt keine Playlist dar, in der jedes Verhalten automatisch auf das vorherige wartet. Timing und der umgebende Effekt bestimmen die Planung. Verhaltensweisen können sich überlappen, und Vorgänge auf derselben Eigenschaft können über [additive](https://reference.aspose.com/slides/php-java/aspose.slides/behavioradditivetype/)‑ und [accumulation](https://reference.aspose.com/slides/php-java/aspose.slides/behavioraccumulatetype/)‑Einstellungen interagieren. Verwenden Sie nicht allein die Neuordnung der Sammlung, um „Bewegen, dann Drehen“ zu planen; nutzen Sie dafür explizites Timing oder separate Effekte, wie in [Shape Animation](/slides/de/php-java/shape-animation/) beschrieben.

Der [getType](https://reference.aspose.com/slides/php-java/aspose.slides/effect/#getType) und [getSubtype](https://reference.aspose.com/slides/php-java/aspose.slides/effect/#getSubtype) eines Effekts beschreiben dessen Voreinstellung. Sie stellen keine vollständige Beschreibung eines bearbeiteten Verhaltensbaums dar. Wählen Sie Voreinstellung und Subtyp, bevor Sie Verhaltensweisen anpassen: Das Ändern der Voreinstellung kann die Sammlung neu erstellen und Ihre benutzerdefinierten Vorgänge verwerfen. Beispielsweise kann das Ändern eines angepassten Spin‑Effekts zu Fade die Dreh‑Operation durch Set‑ und Filter‑Operationen ersetzen. Prüfen Sie die Sammlung erneut, nachdem Sie Voreinstellung oder Subtyp geändert haben. Das Leeren von Voreinstellungs‑Verhalten kann ebenfalls Sichtbarkeits‑ oder Initialisierungs‑Operationen entfernen, die die Voreinstellung benötigt. Die Beispiele verwenden bewusst sichtbare Formen und ersetzen die Verhaltensweisen; sie rekonstruieren nicht die Implementierung jeder Voreinstellung.

## **Formatkompatibilität**

Ein erhaltenes Verhaltens‑Baumdiagramm garantiert keine identische Wiedergabe in jedem Viewer oder Export‑Renderer. Prüfen Sie die gespeicherten Daten und die gerenderte Ausgabe getrennt.

| Format oder Ausgabe | Was zu überprüfen ist |
| --- | --- |
| PPTX | Als primäres Format für diese Beispiele verwenden. Nach dem erneuten Öffnen das editierbare Verhaltensbaum prüfen, dann die Wiedergabe in der gewünschten PowerPoint‑Version testen. |
| PPT | Legacy‑Binärdarstellung kann von PPTX abweichen. Einen separaten Speicher‑und‑Lade‑Durchlauf und die Wiedergabe testen; nicht aus einem erfolgreichen PPTX‑Ergebnis auf allgemeine Unterstützung schließen. |
| PDF, PNG, JPEG und andere statische Folienbilder | Enthalten eine statische Foliendarstellung, keine abspielbare Verhaltenszeitlinie oder einen garantierten finalen Animationsrahmen. |
| [HTML5](/slides/de/php-java/export-to-html5/) | Kann unterstützte Animationen wiedergeben, wenn Formanimation in den Exportoptionen aktiviert ist. Benutzerdefinierte Kombinationen im Browser testen. |
| [Animated GIF](/slides/de/php-java/convert-powerpoint-to-animated-gif/) | Speichert gerenderte Einzelbilder, keine editierbaren Verhaltensweisen oder klickgesteuerte Interaktionen. Das tatsächliche gerenderte Bewegungsszenario prüfen. |
| [Video](/slides/de/php-java/convert-powerpoint-to-video/) | Rendern von Animationsframes und Kodierung als Video. Unterstützung ist auf die im Renderer [unterstützten Animationen und Effekte](/slides/de/php-java/convert-powerpoint-to-video/#supported-animations-and-effects) beschränkt; Befehle und interaktive Ereignisse werden nicht zu einer editierbaren Zeitleiste. |

## **FAQ**

**Warum enthält mein Effekt Verhaltensweisen, bevor ich welche hinzufüge?**

Das Erzeugen eines vordefinierten Effekts kann dessen zugrunde liegende Vorgänge erzeugen. Inspizieren Sie diese, bevor Sie entscheiden, ob Sie die Voreinstellung erweitern oder ihre Verhaltensweisen ersetzen wollen.

**Bewirkt das Verschieben eines Verhaltens an den Anfang, dass es zuerst abgespielt wird?**

Nicht unbedingt. Die Reihenfolge der Sammlung ersetzt nicht das Timing. Prüfen Sie Verzögerungen, Dauern und Wechselwirkungen zwischen Vorgängen, die dieselbe Eigenschaft betreffen.

**Warum hat ein End‑Befehl keine Punkte?**

Er markiert das Ende des Pfades und benötigt keine Koordinaten. Beim Inspizieren eines aus einer Datei gelesenen Pfades sollten Sie ein Null‑Punkt‑Array für einen End‑Befehl erwarten.

**Reicht ein erfolgreicher Rundlauf aus, um die Wiedergabe zu bestätigen?**

Nein. Das erneute Öffnen bestätigt das Vorhandensein der geprüften Eigenschaften. Testen Sie den Präsentations‑Player oder den animierten Export separat, um das visuelle Verhalten zu verifizieren.