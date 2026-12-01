---
title: Toepassen van vormeffecten in presentaties met Java
linktitle: Vorm effect
type: docs
weight: 30
url: /nl/java/shape-effect/
keywords:
- vorm effect
- schaduw effect
- reflectie effect
- gloed effect
- zacht randen effect
- effectformaat
- PowerPoint
- presentatie
- Java
- Aspose.Slides
description: "Transformeer uw PPT- en PPTX-bestanden met geavanceerde vormeffecten met Aspose.Slides for Java—maak in enkele seconden opvallende, professionele dia's."
---
## **Inleiding**

Hoewel effecten in PowerPoint kunnen worden gebruikt om een vorm te laten opvallen, verschillen ze van [vullingen](/slides/nl/java/shape-formatting/#gradient-fill) of contouren. Met PowerPoint-effecten kunt u overtuigende reflecties op een vorm creëren, de gloed van een vorm verspreiden, enz.

![Vorm-effect](shape-effect.png)

PowerPoint biedt zes effecten die op vormen kunnen worden toegepast. U kunt één of meer effecten op een vorm toepassen.

Sommige combinaties van effecten zien er beter uit dan andere. Om die reden biedt PowerPoint opties onder **Voorinstelling**. De Voorinstelling‑opties zijn combinaties van twee of meer effecten die bekend staan om er goed uit te zien. Op deze manier hoeft u door het selecteren van een voorinstelling geen tijd te verspillen aan het testen of combineren van verschillende effecten om een mooie combinatie te vinden.

Aspose.Slides biedt eigenschappen en methoden onder de [EffectFormat](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/)‑klasse waarmee u dezelfde effecten op vormen in PowerPoint‑presentaties kunt toepassen.

## **Een schaduweffect toepassen**

Aspose.Slides for Java ondersteunt buiten- en binnenschaduwen voor vormen. U kunt hun kleur, richting, afstand en onscherpte‑straal aanpassen om overeen te komen met het ontwerp van uw presentatie.

### **Een buitenste schaduw toepassen**

Gebruik een buitenste schaduw om een kaart of paneel te laten opvallen tegen de dia‑achtergrond. De schaduw strekt zich uit voorbij de randen van de vorm, waardoor de indruk ontstaat dat de vorm boven de dia zweeft. Pas de kleur, richting, afstand en onscherpte‑straal aan om overeen te komen met de verlichting en stijl van uw sjabloon.

Deze Java‑code laat zien hoe u het [buitenste schaduweffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getOuterShadowEffect--) toepast op een rechthoek:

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

![Schaduweffect](shadow_effect.png)

#### **De schaduwrichting regelen wanneer een vorm roteert**

Standaard roteert de buitenste schaduw mee met de vorm. Om vormen met verschillende rotaties vanuit dezelfde richting verlicht te laten lijken, roep [setRotateShadowWithShape](https://reference.aspose.com/slides/java/com.aspose.slides/ioutershadow/#setRotateShadowWithShape-boolean-) aan met `false` en gebruik [setDirection](https://reference.aspose.com/slides/java/com.aspose.slides/ioutershadow/#setDirection-float-) om hun schaduwen dezelfde richting te geven.

Het voorbeeld maakt twee blauwe pijlen met grijze schaduwen die 42 punten naar rechts zijn verplaatst (0°). Vervolgens wordt de dia gekopieerd en worden beide pijlen 90° met de klok mee geroteerd.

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

Op de tweede dia werpt de linker pijl zijn schaduw naar beneden, terwijl de rechter pijl zijn schaduw nog steeds naar rechts werpt. De ingestelde richting blijft 0° voor beide schaduwen.

![PowerPoint-weergave vóór en na een rotatie van 90°. Beide schaduwen beginnen rechts. Na rotatie beweegt de schaduw onder de linkerpijl en blijft rechts van de rechtermijlpijl.](arrow-shadow-rotation.png)

### **Een binnenschaduw toepassen**

Wanneer u de visuele stijl van een sjabloon reproduceert, gebruikt u een binnenschaduw om een kaart of paneel een verzonken uiterlijk te geven. Een buitenste schaduw strekt zich buiten de vorm uit en laat deze verhoogd lijken, terwijl een binnenschaduw de binnenkant van de randen verduistert.

Roep [enableInnerShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#enableInnerShadowEffect--) aan, configureer vervolgens de schaduw die wordt geretourneerd door [getInnerShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getInnerShadowEffect--). Grotere waarden voor de onscherpte‑straal leveren zachtere randen op.

Dit Java‑voorbeeld maakt een lichtblauwe kaart met een donkergrijze binnenschaduw en slaat deze op als een PPTX‑bestand. De schaduwrichting is 225 graden, de afstand is 7 punten en de onscherpte‑straal is 6 punten:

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

![Lichtblauwe rechthoek met een binnenschaduw](inner_shadow_effect.png)

Om de binnenschaduw te verwijderen, roep [disableInnerShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#disableInnerShadowEffect--) aan op het effect‑formaat van de vorm.

### **Een voorinstellingsschaduw toepassen, wijzigen en verwijderen**

Roep [enablePresetShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#enablePresetShadowEffect--) aan en gebruik [setPreset](https://reference.aspose.com/slides/java/com.aspose.slides/ipresetshadow/#setPreset-int-) om een [PresetShadowType](https://reference.aspose.com/slides/java/com.aspose.slides/presetshadowtype/) te selecteren. Om de stijl te wisselen, wijzig de voorinstelling op dezelfde vorm. Roep [disablePresetShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#disablePresetShadowEffect--) aan om de schaduw te verwijderen, terwijl de vulling en contour behouden blijven.

Dit voorbeeld toont vier fasen naast elkaar op één dia. Beide schaduwen zijn 10 punten verplaatst. Een richting van 225° plaatst de eerste schaduw boven en links van de rechthoek, en 45° plaatst de tweede onder en rechts.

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

| Origineel | Eerste voorinstelling | Tweede voorinstelling | Na verwijdering |
| :---: | :---: | :---: | :---: |
| ![Geen schaduw](preset_shadow_original.png) | ![Bovenlinks vallende schaduw](preset_shadow_top_left.png) | ![Onderrechts vallende schaduw](preset_shadow_bottom_right.png) | ![Geen schaduw na verwijdering](preset_shadow_removed.png) |

## **Een reflectie‑effect toepassen**

Om een reflectie‑effect toe te passen in Aspose.Slides for Java, kunt u een spiegelachtige reflectie aan vormen toevoegen en parameters zoals afstand, transparantie en grootte aanpassen. Dit effect verbetert de esthetiek van uw presentaties door vormen een gepolijste en verfijnde uitstraling te geven. Het is eenvoudig te implementeren met eenvoudige code, waardoor snelle toepassing over meerdere elementen voor een consistent ontwerp mogelijk is.

Deze Java‑code laat zien hoe u het [reflectie‑effect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getReflectionEffect--) toepast op een vorm:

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

![Reflectie‑effect](reflection_effect.png)

### **De vervaging van de reflectie regelen**

[setStartPosAlpha](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setStartPosAlpha-float-) en [setEndPosAlpha](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setEndPosAlpha-float-) bepalen **waar** de vervaging begint en eindigt, als percentages van de afstand langs de gradiënt. [setStartReflectionOpacity](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setStartReflectionOpacity-float-) en [setEndReflectionOpacity](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setEndReflectionOpacity-float-) bepalen **hoe ondoorzichtig** de reflectie is op die posities. Bijvoorbeeld, met posities van 0 % en 50 % en opaciteiten van 80 % en 0 % start de reflectie met 80 % opaciteit en wordt halverwege volledig transparant.

[setDirection](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setDirection-float-) stelt de hoek in waarop de reflectie ten opzichte van de vorm wordt verplaatst. [setFadeDirection](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setFadeDirection-float-) bepaalt de hoek langs welke de opacity verandert. Het voorbeeld plaatst alle vijf reflecties onder hun rechthoeken en behoudt hun schaal, afstand en onscherpte identiek.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    presentation.getSlideSize().setSize(720, 200, SlideSizeScaleType.DoNotScale);
    ISlide slide = presentation.getSlides().get_Item(0);

    // Startpositie (%), eindpositie (%), startopaciteit (%), eindopaciteit (%), vervagingshoek (graden).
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

![Vijf gelabelde rechthoeken in één rij. De eerste vier reflecties vervagen naar beneden en de laatste naar rechts.](reflection_fade.png)

De illustratie toont de vijf instellingen van links naar rechts.

- **Baseline.** Opaciteit neemt af van 80 % naar 0 % over de volledige hoogte van de reflectie.
- **Later start.** De bovenste helft blijft op 80 % opaciteit. De vervaging begint halverwege.
- **Earlier end.** De reflectie bereikt 0 % opaciteit halverwege, waardoor de onderkant transparant wordt.
- **Different opacities.** De vervaging bestrijkt de volledige hoogte, start bij 50 % opaciteit en eindigt bij 25 %, zodat de onderrand zichtbaar blijft.
- **Horizontal fade.** Vergelijk de laatste rechthoek met de baseline helemaal links. Beide reflecties zijn 90 ° naar beneden verschoven. Het veranderen van de vervagingshoek van 90 ° naar 0 ° draait de gradiënt naar rechts.

## **Een gloed‑effect toepassen**

Om een gloed‑effect op een vorm toe te passen in Aspose.Slides for Java, kunt u een zacht, lichtgevend aura rondom vormen toevoegen en eigenschappen zoals kleur en grootte aanpassen. Dit effect helpt vormen te laten opvallen en voegt een aantrekkelijk, opvallend visueel element toe aan uw presentatie. Het is eenvoudig te implementeren met minimale code, waardoor het algehele uiterlijk van uw dia’s wordt verbeterd.

Deze Java‑code laat zien hoe u het [gloeieffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getGlowEffect--) toepast op een vorm:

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

![Gloeieffect](glow_effect.png)

## **Een zacht‑randen‑effect toepassen**

Om een zacht‑randen‑effect toe te passen in Aspose.Slides for Java, kunt u een vloeiende, onscherpe overgang rond de randen van een vorm creëren. Dit effect voegt een subtieler en verfijnder uiterlijk toe, perfect voor ontwerpen die een zachte, zachtere uitstraling nodig hebben. U kunt eenvoudig parameters zoals radius aanpassen om het gewenste effect te bereiken voor diverse vormen in uw presentatie.

Deze Java‑code laat zien hoe u het [zacht‑randen‑effect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getSoftEdgeEffect--) toepast op een vorm:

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

![Zacht‑randen‑effect](soft_edges_effect.png)

## **Een vervagings‑effect toepassen**

Gebruik vervaging van een vorm om de vulling en contour te verzachten terwijl de vorm bewerkbaar blijft. Roep [setBlurEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#setBlurEffect-double-boolean-) aan op het effect‑formaat van de vorm. De radius wordt gemeten in punten (1/72 inch): gebruik een niet‑negatieve waarde, waarbij grotere waarden een sterkere vervaging geven. Een radius van nul laat het uiterlijk ongewijzigd.

De instelling [getGrow](https://reference.aspose.com/slides/java/com.aspose.slides/iblur/#getGrow--) bepaalt de zichtbare grenzen van het effect. Met `false` wordt de vervaging begrensd tot de oorspronkelijk getekende grenzen, inclusief de contour. Met `true` kan de vervaging zich buiten die grenzen uitstrekken. Geen van beide instellingen verandert de positie of afmetingen van de vorm.

De vergelijking hieronder gebruikt dezelfde vulling, contour en vormafmetingen overal. De bovenste rij gebruikt `grow = false`; de onderste rij gebruikt `grow = true`.

![Originele rechthoek vergeleken met vervagingsstraal van 5 en 15 punten, met groei uitgeschakeld en ingeschakeld](shape_blur_comparison.png)

Dit Java‑voorbeeld maakt een oranje rechthoek met een donkerblauwe contour, past een vervaging van 5 punten toe, en werkt daarna bij naar een vervaging van 15 punten door opnieuw [setBlurEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#setBlurEffect-double-boolean-) aan te roepen. Het slaat beide vervaagde toestanden op, roep dan [disableBlurEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#disableBlurEffect--) aan en sla de vorm zonder vervaging op.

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

Vervaging van een vorm beïnvloedt zowel de vulling als de contour. Een zacht‑randen‑effect doet de randen van de vorm vervagen, terwijl schaduw‑vervaging alleen de schaduw verzacht. Beeldovergangseffecten werken op de inhoud van een afbeelding; dit voorbeeld past vervaging direct toe op het effect‑formaat van de vorm zonder de vorm naar een afbeelding te converteren.

## **Een vullings‑overlay toepassen**

De methode [getFillFormat](https://reference.aspose.com/slides/java/com.aspose.slides/ishape/#getFillFormat--) van een vorm retourneert de basisvullingsinstellingen. Roep [enableFillOverlayEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#enableFillOverlayEffect--) aan om een tweede vulling toe te voegen. Gebruik [getFillFormat](https://reference.aspose.com/slides/java/com.aspose.slides/ifilloverlay/#getFillFormat--) op de overlay die wordt geretourneerd door [getFillOverlayEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#getFillOverlayEffect--) om de overlay‑kleur in te stellen. De methode [setBlend](https://reference.aspose.com/slides/java/com.aspose.slides/ifilloverlay/#setBlend-int-) neemt een [FillBlendMode](https://reference.aspose.com/slides/java/com.aspose.slides/fillblendmode/)‑waarde die bepaalt hoe de twee vullingen gecombineerd worden.

Het voorbeeld behoudt de oorspronkelijke blauwe rechthoek voor vergelijking. Het past een solide koraal‑overlay toe op een kopie, wijzigt vervolgens alleen de blend‑modus op de volgende kopie. In de laatste kopie wordt [disableFillOverlayEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#disableFillOverlayEffect--) aangeroepen om de overlay te verwijderen en de basisvulling zichtbaar te maken.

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

In PowerPoint maakt `Multiply` de blauwe rechthoek donkerder en `Screen` maakt deze lichter. Nadat de overlay is verwijderd, komt de laatste rechthoek overeen met het origineel.

![Vier rechthoeken in PowerPoint, van links naar rechts: origineel blauw, verduisterd met Multiply, opgehelderd met Screen, en opnieuw blauw na het verwijderen van de overlay](fill_overlay_comparison.png)

## **Veelgestelde vragen**

**Kan ik meerdere effecten op dezelfde vorm toepassen?**

Ja, u kunt verschillende effecten, zoals schaduw, reflectie en gloed, combineren op één vorm om een dynamischer uiterlijk te creëren.

**Op welke vormen kan ik effecten toepassen?**

U kunt effecten toepassen op diverse vormen, waaronder autoshapes, diagrammen, tabellen, afbeeldingen, SmartArt‑objecten, OLE‑objecten en meer.

**Kan ik effecten toepassen op gegroepeerde vormen?**

Ja, u kunt effecten toepassen op gegroepeerde vormen. Het effect wordt dan op de volledige groep toegepast.