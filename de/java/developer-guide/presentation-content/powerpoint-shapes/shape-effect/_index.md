---
title: Formeffekte in Präsentationen mit Java anwenden
linktitle: Formeffekt
type: docs
weight: 30
url: /de/java/shape-effect/
keywords:
- Formeffekt
- Schatteneffekt
- Reflexionseffekt
- Leuchteffekt
- Weiche Kanten Effekt
- Effektformat
- PowerPoint
- Präsentation
- Java
- Aspose.Slides
description: "Transformieren Sie Ihre PPT- und PPTX-Dateien mit fortgeschrittenen Formeffekten mithilfe von Aspose.Slides für Java — erstellen Sie in Sekundenschnelle beeindruckende, professionelle Folien."
---
## **Einleitung**

Während Effekte in PowerPoint verwendet werden können, um eine Form hervorzuheben, unterscheiden sie sich von [Füllungen](/slides/de/java/shape-formatting/#gradient-fill) oder Konturen. Mit PowerPoint‑Effekten können Sie überzeugende Spiegelungen einer Form erzeugen, den Schein einer Form verbreiten usw.

![Shape effect](shape-effect.png)

PowerPoint stellt sechs Effekte bereit, die auf Formen angewendet werden können. Sie können ein oder mehrere Effekte auf eine Form anwenden.

Einige Kombinationen von Effekten sehen besser aus als andere. Aus diesem Grund bietet PowerPoint Optionen unter **Preset**. Die Preset‑Optionen sind Kombinationen aus zwei oder mehr Effekten, die bekanntermaßen gut aussehen. So müssen Sie beim Auswählen eines Presets keine Zeit damit verschwenden, verschiedene Effekte zu testen oder zu kombinieren, um eine geeignete Kombination zu finden.

Aspose.Slides stellt Eigenschaften und Methoden in der Klasse [EffectFormat](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/) bereit, mit denen Sie dieselben Effekte auf Formen in PowerPoint‑Präsentationen anwenden können.

## **Schatteneffekt anwenden**

Aspose.Slides for Java unterstützt äußere und innere Schatten für Formen. Sie können deren Farbe, Richtung, Abstand und Unschärferadius an das Design Ihrer Präsentation anpassen.

### **Äußeren Schatten anwenden**

Verwenden Sie einen äußeren Schatten, um eine Karte oder ein Panel gegenüber dem Folienhintergrund hervorzuheben. Der Schatten erstreckt sich über die Kanten der Form hinaus und erzeugt den Eindruck, dass die Form über die Folie hinaus erhöht ist. Passen Sie Farbe, Richtung, Abstand und Unschärferadius an die Beleuchtung und das Design Ihrer Vorlage an.

Dieser Java‑Code zeigt, wie man den [äußeren Schatteneffekt](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getOuterShadowEffect--) auf ein Rechteck anwendet:

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableOuterShadowEffect();
    shape.getEffectFormat().getOuterShadowEffect().getShadowColor().setColor(new Color(169, 169, 169));
    shape.getEffectFormat().getOuterShadowEffect().setDistance(10);
    shape.getEffectFormat().getOuterShadowEffect().setDirection(45);

    presentation.save("shadow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![Shadow effect](shadow_effect.png)

#### **Steuerung der Schattenrichtung bei Drehung einer Form**

Standardmäßig rotiert der äußere Schatten mit der Form. Um Formen mit unterschiedlichen Drehungen aus derselben Richtung beleuchtet erscheinen zu lassen, rufen Sie [setRotateShadowWithShape](https://reference.aspose.com/slides/java/com.aspose.slides/ioutershadow/#setRotateShadowWithShape-boolean-) mit `false` auf und verwenden Sie [setDirection](https://reference.aspose.com/slides/java/com.aspose.slides/ioutershadow/#setDirection-float-), um ihren Schatten dieselbe Richtung zu geben.

Das Beispiel erzeugt zwei blaue Pfeile mit grauen Schatten, die um 42 Punkte nach rechts (0°) verschoben sind. Es dupliziert dann die Folie und rotiert beide Pfeile um 90° im Uhrzeigersinn.

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide before = presentation.getSlides().get_Item(0);

    IAutoShape left = before.getShapes().addAutoShape(ShapeType.RightArrow, 55, 130, 110, 60);
    left.getFillFormat().setFillType(FillType.Solid);
    left.getFillFormat().getSolidFillColor().setColor(new Color(70, 130, 180));
    left.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    left.getEffectFormat().enableOuterShadowEffect();
    IOuterShadow shadow = left.getEffectFormat().getOuterShadowEffect();
    shadow.getShadowColor().setColor(Color.GRAY);
    shadow.setDirection(0);
    shadow.setDistance(42);
    shadow.setBlurRadius(0);
    shadow.setRotateShadowWithShape(true);

    IShape right = before.getShapes().addClone(left);
    right.setX(395);
    right.getEffectFormat().getOuterShadowEffect().setRotateShadowWithShape(false);

    ISlide after = presentation.getSlides().addClone(before);
    for (IShape arrow : after.getShapes()) {
        arrow.setRotation(90);
    }

    presentation.save("arrow_shadows.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Auf der zweiten Folie wirft der linke Pfeil seinen Schatten nach unten, während der rechte Pfeil seinen Schatten weiterhin nach rechts wirft. Die konfigurierte Richtung bleibt für beide Schatten bei 0°.

![PowerPoint‑Darstellung vor und nach einer 90°‑Drehung. Beide Schatten beginnen rechts. Nach der Drehung bewegt sich der Schatten unter den linken Pfeil und bleibt rechts vom rechten Pfeil.](arrow-shadow-rotation.png)

### **Inneren Schatten anwenden**

Beim Nachbilden des visuellen Stils einer Vorlage verwenden Sie einen inneren Schatten, um einer Karte oder einem Panel ein vertieftes Erscheinungsbild zu verleihen. Ein äußerer Schatten erstreckt sich außerhalb der Form und lässt sie erhöht wirken, während ein innerer Schatten die Innenseite ihrer Kanten schattiert.

Rufen Sie [enableInnerShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#enableInnerShadowEffect--) auf und konfigurieren Sie den Schatten, der von [getInnerShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getInnerShadowEffect--) zurückgegeben wird. Größere Unschärferadiuswerte erzeugen weichere Kanten.

Dieses Java‑Beispiel erstellt eine hellblaue Karte mit einem dunkelgrauen inneren Schatten und speichert sie als PPTX‑Datei. Die Schattenrichtung beträgt 225 Grad, der Abstand 7 Punkte und der Unschärferadius 6 Punkte:

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 200, 100);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(new Color(173, 216, 230));
    shape.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    shape.getEffectFormat().enableInnerShadowEffect();
    IInnerShadow shadow = shape.getEffectFormat().getInnerShadowEffect();
    shadow.getShadowColor().setColor(new Color(105, 105, 105));
    shadow.setDirection(225);
    shadow.setDistance(7);
    shadow.setBlurRadius(6);

    presentation.save("inner_shadow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![Hellblaues Rechteck mit einem inneren Schatten](inner_shadow_effect.png)

Um den inneren Schatten zu entfernen, rufen Sie [disableInnerShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#disableInnerShadowEffect--) im Effektformat der Form auf.

### **Ein voreingestelltes Schatten anwenden, ändern und entfernen**

Rufen Sie [enablePresetShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#enablePresetShadowEffect--) auf und verwenden Sie [setPreset](https://reference.aspose.com/slides/java/com.aspose.slides/ipresetshadow/#setPreset-int-), um einen [PresetShadowType](https://reference.aspose.com/slides/java/com.aspose.slides/presetshadowtype/) auszuwählen. Um den Stil zu wechseln, ändern Sie das Preset an derselben Form. Rufen Sie [disablePresetShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#disablePresetShadowEffect--) auf, um den Schatten zu entfernen und gleichzeitig Füllung und Kontur beizubehalten.

Dieses Beispiel zeigt vier Phasen nebeneinander auf einer Folie. Beide Schatten sind um 10 Punkte versetzt. Eine Richtung von 225° platziert den ersten Schatten oben links des Rechtecks, und 45° platziert den zweiten unten rechts.

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    presentation.getSlideSize().setSize(800, 120, SlideSizeScaleType.DoNotScale);
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    IAutoShape shape = shapes.addAutoShape(ShapeType.Rectangle, 15, 30, 170, 60);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(new Color(70, 130, 180));
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid);
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(new Color(0, 0, 139));
    shape.getTextFrame().setText("No shadow");
    shape.getTextFrame().getParagraphs().get_Item(0).getParagraphFormat().getDefaultPortionFormat().setFontHeight(14);
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shape.getEffectFormat().enablePresetShadowEffect();
    IPresetShadow shadow = shape.getEffectFormat().getPresetShadowEffect();
    shadow.setPreset(PresetShadowType.TopLeftDropShadow);
    shadow.setDistance(10);
    shadow.setDirection(225);
    shape.getTextFrame().setText("TopLeftDropShadow");
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shadow.setPreset(PresetShadowType.BottomRightDropShadow);
    shadow.setDirection(45);
    shape.getTextFrame().setText("BottomRightDropShadow");
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shape.getEffectFormat().disablePresetShadowEffect();
    shape.getTextFrame().setText("No shadow");

    presentation.save("preset_shadows.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

| Original | Erstes Preset | Zweites Preset | Nach Entfernung |
| :---: | :---: | :---: | :---: |
| ![Kein Schatten](preset_shadow_original.png) | ![Schatten oben links](preset_shadow_top_left.png) | ![Schatten unten rechts](preset_shadow_bottom_right.png) | ![Kein Schatten nach Entfernung](preset_shadow_removed.png) |

## **Reflexionseffekt anwenden**

Um einen Reflexionseffekt in Aspose.Slides for Java anzuwenden, können Sie Formen eine spiegelnde Reflexion hinzufügen und Parameter wie Abstand, Transparenz und Größe anpassen. Dieser Effekt verbessert die Ästhetik Ihrer Präsentationen, indem er Formen ein polierteres und anspruchsvolleres Aussehen verleiht. Er lässt sich mit einfachem Code leicht implementieren und ermöglicht eine schnelle Anwendung auf mehrere Elemente für ein konsistentes Design.

Dieser Java‑Code zeigt, wie man den [Reflexionseffekt](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getReflectionEffect--) auf eine Form anwendet:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableReflectionEffect();
    shape.getEffectFormat().getReflectionEffect().setRectangleAlign(RectangleAlignment.Bottom);
    shape.getEffectFormat().getReflectionEffect().setDirection(90);
    shape.getEffectFormat().getReflectionEffect().setDistance(40);
    shape.getEffectFormat().getReflectionEffect().setBlurRadius(2);

    presentation.save("reflection_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![Reflection effect](reflection_effect.png)

### **Steuerung der Reflexionsverblendung**

Mit [setStartPosAlpha](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setStartPosAlpha-float-) und [setEndPosAlpha](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setEndPosAlpha-float-) geben Sie an, **wo** die Verblendung beginnt bzw. endet, als Prozentsatz der Distanz entlang des Farbverlaufs. Mit [setStartReflectionOpacity](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setStartReflectionOpacity-float-) und [setEndReflectionOpacity](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setEndReflectionOpacity-float-) geben Sie an, **wie undurchsichtig** die Reflexion an diesen Positionen ist. Zum Beispiel startet bei Positionen von 0 % und 50 % und Opazitäten von 80 % und 0 % die Reflexion mit 80 % Opazität und wird zur Hälfte des Verlaufs vollständig transparent.

Mit [setDirection](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setDirection-float-) legen Sie den Winkel fest, in dem die Reflexion von der Form abgesetzt ist. Mit [setFadeDirection](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setFadeDirection-float-) legen Sie den Winkel fest, entlang dessen sich die Opazität ändert. Das Beispiel platziert alle fünf Reflexionen unter ihren Rechtecken und hält deren Maßstab, Abstand und Unschärfe identisch.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    presentation.getSlideSize().setSize(720, 200, SlideSizeScaleType.DoNotScale);
    ISlide slide = presentation.getSlides().get_Item(0);

    // Startposition (%), Endposition (%), Startopazität (%), Endopazität (%), Verblendungswinkel (Grad).
    int[][] settings = {
        {0, 100, 80, 0, 90},
        {50, 100, 80, 0, 90},
        {0, 50, 80, 0, 90},
        {0, 100, 50, 25, 90},
        {0, 100, 80, 0, 0}
    };

    for (int i = 0; i < settings.length; i++) {
        int[] fade = settings[i];
        int x = 16 + 144 * i;

        IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, x, 48, 112, 62);
        shape.getEffectFormat().enableReflectionEffect();
        IReflection reflection = shape.getEffectFormat().getReflectionEffect();
        reflection.setRectangleAlign(RectangleAlignment.Bottom);
        reflection.setDirection(90);
        reflection.setDistance(6);
        reflection.setScaleHorizontal(100);
        reflection.setScaleVertical(-100);
        reflection.setBlurRadius(0);
        reflection.setStartPosAlpha(fade[0]);
        reflection.setEndPosAlpha(fade[1]);
        reflection.setStartReflectionOpacity(fade[2]);
        reflection.setEndReflectionOpacity(fade[3]);
        reflection.setFadeDirection(fade[4]);
    }

    presentation.save("reflection_fade.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![Fünf beschriftete Rechtecke in einer Reihe. Die ersten vier Reflexionen verblenden nach unten und die letzte nach rechts.](reflection_fade.png)

Die Abbildung zeigt die fünf Einstellungen von links nach rechts.

- **Grundlinie.** Die Opazität verringert sich von 80 % auf 0 % über die gesamte Höhe der Reflexion.
- **Späterer Start.** Die obere Hälfte bleibt bei 80 % Opazität. Die Verblendung beginnt in der Mitte nach unten.
- **Früheres Ende.** Die Reflexion erreicht in der Mitte eine Opazität von 0 %, sodass die untere Hälfte transparent bleibt.
- **Unterschiedliche Opazitäten.** Die Verblendung erstreckt sich über die volle Höhe, beginnt bei 50 % Opazität und endet bei 25 %, sodass die untere Kante sichtbar bleibt.
- **Horizontale Verblendung.** Vergleichen Sie das letzte Rechteck mit der Grundlinie ganz links. Beide Reflexionen sind bei 90° nach unten versetzt. Durch Ändern des Verblendungswinkels von 90° auf 0° wird der Verlauf nach rechts gedreht.

## **Leuchteffekt anwenden**

Um einen Leuchteffekt auf eine Form in Aspose.Slides for Java anzuwenden, können Sie eine weiche, leuchtende Aura um Formen hinzufügen und Eigenschaften wie Farbe und Größe anpassen. Dieser Effekt hilft, Formen hervorzuheben und verleiht Ihrer Präsentation ein attraktives, auffälliges visuelles Element. Er lässt sich mit minimalem Code leicht umsetzen und verbessert das Gesamtbild Ihrer Folien.

Dieser Java‑Code zeigt, wie man den [Leuchteffekt](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getGlowEffect--) auf eine Form anwendet:

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableGlowEffect();
    shape.getEffectFormat().getGlowEffect().getColor().setColor(Color.MAGENTA);
    shape.getEffectFormat().getGlowEffect().setRadius(15);

    presentation.save("glow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![Glow effect](glow_effect.png)

## **Weiche Kanten anwenden**

Um einen Weiche‑Kanten‑Effekt in Aspose.Slides for Java anzuwenden, können Sie einen sanften, verwischten Übergang rund um die Kanten einer Form erzeugen. Dieser Effekt verleiht ein subtileres und feineres Aussehen, ideal für Designs, die eine sanfte, weichere Erscheinung benötigen. Sie können Parameter wie den Radius leicht anpassen, um den gewünschten Effekt über verschiedene Formen hinweg zu erzielen.

Dieser Java‑Code zeigt, wie man den [Weiche‑Kanten‑Effekt](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getSoftEdgeEffect--) auf eine Form anwendet:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 150);
    shape.getEffectFormat().enableSoftEdgeEffect();
    shape.getEffectFormat().getSoftEdgeEffect().setRadius(8);

    presentation.save("soft_edges_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![Soft edges effect](soft_edges_effect.png)

## **Weichzeichnereffekt anwenden**

Verwenden Sie Form‑Weichzeichnung, um Füllung und Kontur einer Form zu verwischen, während die Form bearbeitbar bleibt. Rufen Sie [setBlurEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#setBlurEffect-double-boolean-) im Effektformat der Form auf. Der Radius wird in Punkten (1/72 Zoll) gemessen: Verwenden Sie einen nichtnegativen Wert, wobei größere Werte stärkere Unschärfe erzeugen. Ein Radius von Null lässt das Aussehen unverändert.

Die Einstellung [getGrow](https://reference.aspose.com/slides/java/com.aspose.slides/iblur/#getGrow--) bestimmt die sichtbaren Grenzen des Effekts. Bei `false` wird die Unschärfe auf die ursprünglich gemalten Grenzen, einschließlich der Kontur, zugeschnitten. Bei `true` kann die Unschärfe über diese Grenzen hinausgehen. Keine der Einstellungen ändert die Position oder Größe der Form.

Der Vergleich unten verwendet durchgehend dieselbe Füllung, Kontur und Formabmessungen. Die obere Reihe nutzt `grow = false`; die untere Reihe nutzt `grow = true`.

![Originales Rechteck im Vergleich mit Unschärferadien von 5 und 15 Punkten, bei deaktiviertem und aktiviertem Wachstum](shape_blur_comparison.png)

Dieses Java‑Beispiel erstellt ein orangefarbenes Rechteck mit einer dunkelblauen Kontur, wendet eine Unschärfe von 5 Punkten an und aktualisiert es anschließend zu einer Unschärfe von 15 Punkten, indem es erneut [setBlurEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#setBlurEffect-double-boolean-) aufruft. Es speichert beide verschwommenen Zustände, ruft dann [disableBlurEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#disableBlurEffect--) auf und speichert die Form ohne Unschärfe.

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 80, 160, 100);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(new Color(255, 165, 0));
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid);
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(new Color(0, 0, 139));
    shape.getLineFormat().setWidth(8);

    shape.getEffectFormat().setBlurEffect(5, false);
    presentation.save("shape_blur_5.pptx", SaveFormat.Pptx);

    shape.getEffectFormat().setBlurEffect(15, true);
    presentation.save("shape_blur_15.pptx", SaveFormat.Pptx);

    shape.getEffectFormat().disableBlurEffect();
    presentation.save("shape_blur_removed.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Form‑Weichzeichnung wirkt sich gleichzeitig auf Füllung und Kontur aus. Ein Weiche‑Kanten‑Effekt verblasst die Kanten der Form, während Schatten‑Weichzeichnung nur den Schatten verwischt. Bild‑Transformations‑Effekte wirken auf Bildinhalte; dieses Beispiel wendet die Unschärfe direkt auf das Effektformat der Form an, ohne die Form in ein Bild zu konvertieren.

## **Füllüberlagerung anwenden**

Die Methode [getFillFormat](https://reference.aspose.com/slides/java/com.aspose.slides/ishape/#getFillFormat--) einer Form gibt deren Basis‑Füllungseinstellungen zurück. Rufen Sie [enableFillOverlayEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#enableFillOverlayEffect--) auf, um eine zweite Füllung hinzuzufügen. Verwenden Sie [getFillFormat](https://reference.aspose.com/slides/java/com.aspose.slides/ifilloverlay/#getFillFormat--) auf der Überlagerung, die von [getFillOverlayEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#getFillOverlayEffect--) zurückgegeben wird, um die Überlagerungsfarbe zu setzen. Seine Methode [setBlend](https://reference.aspose.com/slides/java/com.aspose.slides/ifilloverlay/#setBlend-int-) nimmt einen [FillBlendMode](https://reference.aspose.com/slides/java/com.aspose.slides/fillblendmode/)‑Wert, der bestimmt, wie die beiden Füllungen kombiniert werden.

Das Beispiel behält das ursprüngliche blaue Rechteck zum Vergleich bei. Es wendet eine feste Korallen‑Überlagerung auf eine Kopie an, ändert dann nur den Mischmodus bei der nächsten Kopie. In der letzten Kopie entfernt [disableFillOverlayEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#disableFillOverlayEffect--) die Überlagerung, um die Basis‑Füllung sichtbar zu machen.

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    IAutoShape original = shapes.addAutoShape(ShapeType.Rectangle, 10, 15, 140, 90);
    original.getFillFormat().setFillType(FillType.Solid);
    original.getFillFormat().getSolidFillColor().setColor(new Color(80, 140, 200));
    original.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    IShape multiply = shapes.addClone(original);
    multiply.setX(170);
    multiply.getEffectFormat().enableFillOverlayEffect();
    IFillOverlay overlay = multiply.getEffectFormat().getFillOverlayEffect();
    overlay.getFillFormat().setFillType(FillType.Solid);
    overlay.getFillFormat().getSolidFillColor().setColor(new Color(200, 100, 80));
    overlay.setBlend(FillBlendMode.Multiply);

    IShape screen = shapes.addClone(multiply);
    screen.setX(330);
    screen.getEffectFormat().getFillOverlayEffect().setBlend(FillBlendMode.Screen);

    IShape removed = shapes.addClone(multiply);
    removed.setX(490);
    removed.getEffectFormat().disableFillOverlayEffect();

    presentation.save("fill_overlay.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

In PowerPoint verdunkelt `Multiply` das blaue Rechteck und `Screen` hellt es auf. Nach dem Entfernen der Überlagerung entspricht das letzte Rechteck dem Original.

![Vier Rechtecke in PowerPoint, von links nach rechts: ursprüngliches Blau, mit Multiply verdunkelt, mit Screen aufgehellt und wieder Blau nach Entfernen der Überlagerung](fill_overlay_comparison.png)

## **FAQ**

**Kann ich mehrere Effekte auf dieselbe Form anwenden?**

Ja, Sie können verschiedene Effekte wie Schatten, Reflexion und Leuchten auf einer einzelnen Form kombinieren, um ein dynamischeres Aussehen zu erzielen.

**Auf welche Formen kann ich Effekte anwenden?**

Sie können Effekte auf verschiedene Formen anwenden, darunter Autoformen, Diagramme, Tabellen, Bilder, SmartArt‑Objekte, OLE‑Objekte und mehr.

**Kann ich Effekte auf gruppierte Formen anwenden?**

Ja, Sie können Effekte auf gruppierte Formen anwenden. Der Effekt wird dann auf die gesamte Gruppe angewendet.