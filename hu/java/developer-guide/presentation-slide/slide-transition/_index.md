---
title: Diaátmenetek kezelése előadásokban Java használatával
linktitle: Diaátmenet
type: docs
weight: 80
url: /hu/java/slide-transition/
keywords:
- diaátmenet
- diaátmenet hozzáadása
- diaátmenet alkalmazása
- haladó diaátmenet
- Morph átmenet
- átmenet típusa
- átmenet hatása
- PowerPoint
- OpenDocument
- prezentáció
- Java
- Aspose.Slides
description: "Alkalmazzon diaátmeneteket, konfigurálja az automatikus diaelőrelépést, és testreszabja a Morph és egyéb átmeneti hatásokat az Aspose.Slides for Java segítségével."
---
## **Áttekintés**

A diaátmenetek szabályozzák, hogyan jelennek meg a diák egy diavetítés során. Az Aspose.Slides for Java segítségével minden diához kiválaszthat egy átmeneti hatást, beállíthatja a továbbhaladást egérkattintással vagy időzítővel, és megadhatja egy adott hatáshoz specifikus beállításokat. Ez a cikk Java példákat használ az átmenetek alkalmazásához, a pontos átmeneti időtartamok beállításához, a diaidőzítés kezeléséhez, valamint két dia közötti Morph átmenet létrehozásához. A példák azt is bemutatják, hogyan lehet a beállításokat PPTX fájlba menteni.

## **Diaátmenet hozzáadása**

Átmenet alkalmazásához töltse be a prezentációt a [Presentation](https://reference.aspose.com/slides/java/com.aspose.slides/presentation/) osztállyal, és a dia átmeneti beállításaihoz férjen hozzá a [getSlideShowTransition](https://reference.aspose.com/slides/java/com.aspose.slides/ibaseslide/#getSlideShowTransition--) metódussal. Használja a [setType](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setType-int-) metódust a [TransitionType](https://reference.aspose.com/slides/java/com.aspose.slides/transitiontype/) felsorolásból származó értékkel, majd mentse a prezentációt.

Az alábbi példa egy Circle átmenetet alkalmaz az első diához és egy Comb átmenetet a másodikhoz. Használjon egy `input.pptx` fájlt, amely legalább két diát tartalmaz.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("input.pptx");
try {
    if (presentation.getSlides().size() >= 2) {
        presentation.getSlides().get_Item(0).getSlideShowTransition().setType(TransitionType.Circle);
        presentation.getSlides().get_Item(1).getSlideShowTransition().setType(TransitionType.Comb);

        presentation.save("slide-transitions.pptx", SaveFormat.Pptx);
    } else {
        System.out.println("The input presentation must contain at least two slides.");
    }
} finally {
    presentation.dispose();
}
```

## **Wheel átmenet**

Az [IWheelTransition](https://reference.aspose.com/slides/java/com.aspose.slides/iwheeltransition/) [setSpokes](https://reference.aspose.com/slides/java/com.aspose.slides/iwheeltransition/#setSpokes-long-) metódusa szabályozza, hány radiális szektor fedje le a céldiát. Állítsa a dia átmeneti típusát Wheel-re a [TransitionType](https://reference.aspose.com/slides/java/com.aspose.slides/transitiontype/) segítségével a [setType](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setType-int-) hívásával, mielőtt a [getValue](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getValue--) metódust [IWheelTransition](https://reference.aspose.com/slides/java/com.aspose.slides/iwheeltransition/) típusra kérné le.

Ez a példa két azonos pár diát hoz létre: egy fekete diát, amelyet egy arany téglalappal rendelkező dia követ. A céldiák 1 és 8 szektoros spoke-értékkel rendelkeznek, ugyanazzal a sebességgel, amelyet a [setSpeed](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setSpeed-int-) metódussal állít be, valamint egy 8 000 ms explicit időtartammal a [setDuration](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setDuration-int-) segítségével, hogy a különbség könnyen megfigyelhető legyen.

```java
import java.awt.Color;
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    float slideWidth = (float) presentation.getSlideSize().getSize().getWidth();
    float slideHeight = (float) presentation.getSlideSize().getSize().getHeight();

    ISlide blackSlide = presentation.getSlides().get_Item(0);
    blackSlide.getShapes().clear();
    blackSlide.getBackground().setType(BackgroundType.OwnBackground);
    blackSlide.getBackground().getFillFormat().setFillType(FillType.Solid);
    blackSlide.getBackground().getFillFormat().getSolidFillColor().setColor(Color.BLACK);

    ISlide destinationSlide = presentation.getSlides().addClone(blackSlide);
    IAutoShape rectangle = destinationSlide.getShapes().addAutoShape(ShapeType.Rectangle, 0, 0, slideWidth, slideHeight);
    rectangle.getFillFormat().setFillType(FillType.Solid);
    Color gold = new Color(255, 215, 0);
    rectangle.getFillFormat().getSolidFillColor().setColor(gold);
    rectangle.getTextFrame().setText("Wheel transition");

    presentation.getSlides().addClone(blackSlide);
    presentation.getSlides().addClone(destinationSlide);

    long[] spokeCounts = { 1, 8 };
    for (int i = 0; i < spokeCounts.length; i++) {
        ISlideShowTransition transition = presentation.getSlides().get_Item(i * 2 + 1).getSlideShowTransition();
        transition.setType(TransitionType.Wheel);
        IWheelTransition wheelTransition = (IWheelTransition) transition.getValue();
        wheelTransition.setSpokes(spokeCounts[i]);
        transition.setSpeed(TransitionSpeed.Slow);
        transition.setDuration(8000);
    }

    presentation.save("wheel-transitions.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Nyissa meg a kimeneti prezentációt PowerPointban, és indítsa el a diavetítést. Haladjon a 1. diáról a 2.-re, majd a 3.-ról a 4.-re. PowerPoint lejátszás során az 1-es spoke-érték egy óramutató járásával megegyező mozdulattal fed le a diát; a 8-as érték nyolc radiális szektort fed le egyszerre. A cél tartalom és az átmeneti időzítés azonos, így a különbség a lefedési szektorok száma.

## **Flythrough irány és visszapattanás beállítása**

A céldián hívja meg a [setType](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setType-int-) metódust a `TransitionType.Flythrough` értékkel, mielőtt a [getValue](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getValue--) eredményét [IFlyThroughTransition](https://reference.aspose.com/slides/java/com.aspose.slides/iflythroughtransition/) típusra alakítaná. A kiválasztott típus határozza meg, mely beállítások érhetők el. A [TransitionInOutDirectionType](https://reference.aspose.com/slides/java/com.aspose.slides/transitioninoutdirectiontype/) `In` vagy `Out` értékét adja át a [setDirection](https://reference.aspose.com/slides/java/com.aspose.slides/iflythroughtransition/#setDirection-int-) metódusnak a mozgás irányának kiválasztásához. A [setBounce](https://reference.aspose.com/slides/java/com.aspose.slides/iflythroughtransition/#setBounce-boolean-) metódusnak `true` értéket adva adjon visszapattanást a mozgáshoz.

A példa egy téglalappal ellátott diát és egy körrel ellátott diát hoz létre, majd a párost klónozza. Mindkét átmenet a befelé irányt használja, és két másodpercig tart. Csak a második rendelkezik visszapattanással.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide source = presentation.getSlides().get_Item(0);
    ISlide destination = presentation.getSlides().addEmptySlide(source.getLayoutSlide());
    source.getShapes().addAutoShape(ShapeType.Rectangle, 50, 100, 240, 150);
    destination.getShapes().addAutoShape(ShapeType.Ellipse, 380, 200, 200, 200);

    presentation.getSlides().addClone(source);
    ISlide destinationWithBounce = presentation.getSlides().addClone(destination);

    for (ISlide slide : new ISlide[] { destination, destinationWithBounce }) {
        ISlideShowTransition transition = slide.getSlideShowTransition();
        transition.setType(TransitionType.Flythrough);
        transition.setDuration(2000);

        IFlyThroughTransition flythrough = (IFlyThroughTransition) transition.getValue();
        flythrough.setDirection(TransitionInOutDirectionType.In);
        flythrough.setBounce(slide == destinationWithBounce);
    }

    presentation.save("flythrough.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Nyissa meg a `flythrough.pptx` fájlt PowerPointban, és nyomja meg az **F5** billentyűt a diavetítés indításához. Haladjon a 1. diáról a 2.-re, hogy a mozgást visszapattanás nélkül lássa, majd a 3. diáról a 4.-re, hogy a visszapattanással lássa. A statikus dia képek csak a nyugalmi alakzatokat mutatják.

![Egymás mellé helyezett PowerPoint lejátszás a befelé Flythrough átmenetről bal oldalon visszapattanás nélkül és jobb oldalon visszapattanással.](flythrough-bounce.gif)

## **Fade Through Black a Reveal átmenettel**

Állítsa be a céldia átmeneti típusát Reveal-re, majd hívja meg a [setThroughBlack](https://reference.aspose.com/slides/java/com.aspose.slides/irevealtransition/#setThroughBlack-boolean-) metódust az [IRevealTransition](https://reference.aspose.com/slides/java/com.aspose.slides/irevealtransition/) beállításain. A példa egy türkiz forrásdiát és egy korall céldiát hoz létre, majd mindkettőt klónozza. Minden pár ugyanazt a kétmásodperces Reveal átmenetet használja. Csak a második pár halványít a fekete színön keresztül.

```java
import java.awt.Color;
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide source = presentation.getSlides().get_Item(0);
    ISlide destination = presentation.getSlides().addClone(source);
    ISlide[] slides = { source, destination };
    Color[] backgrounds = { new Color(0, 128, 128), new Color(255, 127, 80) };
    String[] labels = { "Source", "Destination" };

    for (int i = 0; i < slides.length; i++) {
        ISlide slide = slides[i];
        slide.getBackground().setType(BackgroundType.OwnBackground);
        slide.getBackground().getFillFormat().setFillType(FillType.Solid);
        slide.getBackground().getFillFormat().getSolidFillColor().setColor(backgrounds[i]);

        IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 160, 180, 400, 130);
        shape.getTextFrame().setText(labels[i]);
        shape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0).getPortionFormat().setFontHeight(44);
    }

    presentation.getSlides().addClone(source);
    ISlide clonedDestination = presentation.getSlides().addClone(destination);
    for (ISlide slide : new ISlide[] { destination, clonedDestination }) {
        ISlideShowTransition transition = slide.getSlideShowTransition();
        transition.setType(TransitionType.Reveal);
        transition.setSpeed(TransitionSpeed.Slow);
        transition.setDuration(2000);

        IRevealTransition reveal = (IRevealTransition) transition.getValue();
        reveal.setDirection(TransitionLeftRightDirectionType.Left);
        reveal.setThroughBlack(slide == clonedDestination);
    }

    presentation.save("reveal-transitions.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Nyissa meg a mentett prezentációt PowerPointban, és indítsa el a diavetítést. Haladjon a 1. diáról a 2.-re, hogy a türkiz közvetlenül a korall színre halványítson. Ezután haladjon a 3. diáról a 4.-re. A képernyő röviden majdnem feketévé sötétül, mielőtt a korall dia megjelenik. Mindkét dia megtartja eredeti háttérszínét.

Az alábbi sorok a PowerPointből származó képkockákat mutatják fél másodperces intervallumokban. Hasonlítsa össze minden sor középső képkockáját a hatás megfigyeléséhez.

![PowerPoint lejátszás a fekete áthaladás letiltásával (felül) és engedélyezésével (alul). Csak az alsó sor halad majdnem feketén keresztül.](reveal-through-black.png)

## **Haladó diaátmenet hozzáadása**

Konfigurálhatja, milyen hosszú ideig marad egy dia a képernyőn, és hogy egérkattintás vagy időzítő léptesse-e a diavetítést. A következő metódusok vezérlik ezt a viselkedést:

- [setAdvanceOnClick](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setAdvanceOnClick-boolean-) lehetővé teszi a nézőnek, hogy egérkattintással léptessen.
- [setAdvanceAfter](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setAdvanceAfter-boolean-) engedélyezi a automatikus továbbhaladást.
- [setAdvanceAfterTime](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setAdvanceAfterTime-long-) adja meg a késleltetést a automatikus továbbhaladás előtt, ezredmásodpercben.

Aktiválja mind a kattintásos, mind az időzített továbbhaladást, hogy a néző kattintással vagy a várakozással léphessen tovább. Ha csak az időzítőt szeretné használni, adja át a `false` értéket a [setAdvanceOnClick](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setAdvanceOnClick-boolean-) metódusnak. A késleltetés azt szabályozza, mikor léptet a diavetítés; nem határozza meg a vizuális átmenet időtartamát.

Ez a példa más hatásokat rendel az első három diához, és automatikus továbbhaladást engedélyez 3, 5 és 7 másodperc után, mindegyikhez. Egérkattintással is továbbléphet ezekre a diákra. Használjon egy `input.pptx` fájlt, amely legalább három diát tartalmaz.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("input.pptx");
try {
    if (presentation.getSlides().size() >= 3) {
        ISlideShowTransition firstTransition = presentation.getSlides().get_Item(0).getSlideShowTransition();
        firstTransition.setType(TransitionType.Circle);
        firstTransition.setAdvanceOnClick(true);
        firstTransition.setAdvanceAfter(true);
        firstTransition.setAdvanceAfterTime(3000);

        ISlideShowTransition secondTransition = presentation.getSlides().get_Item(1).getSlideShowTransition();
        secondTransition.setType(TransitionType.Comb);
        secondTransition.setAdvanceOnClick(true);
        secondTransition.setAdvanceAfter(true);
        secondTransition.setAdvanceAfterTime(5000);

        ISlideShowTransition thirdTransition = presentation.getSlides().get_Item(2).getSlideShowTransition();
        thirdTransition.setType(TransitionType.Zoom);
        thirdTransition.setAdvanceOnClick(true);
        thirdTransition.setAdvanceAfter(true);
        thirdTransition.setAdvanceAfterTime(7000);

        presentation.save("advanced-transitions.pptx", SaveFormat.Pptx);
    } else {
        System.out.println("The input presentation must contain at least three slides.");
    }
} finally {
    presentation.dispose();
}
```

Az időzített továbbhaladás állapotának ellenőrzéséhez hívja meg a [getAdvanceAfter](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getAdvanceAfter--) metódust. Egy tárolt késleltetés önmagában nem jelzi, hogy az időzítő aktív.

A következő példa megnyitja a fent mentett fájlt, jelentést készít minden engedélyezett időzítőről, és letiltja az automatikus továbbhaladást azoknál a diákoknál, amelyeknél a késleltetés két másodpercnél nagyobb. Ezeknél a diáknál engedélyezi a kattintást, majd elmenti a módosított beállításokat.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("advanced-transitions.pptx");
try {
    for (ISlide slide : presentation.getSlides()) {
        ISlideShowTransition transition = slide.getSlideShowTransition();

        if (transition.getAdvanceAfter()) {
            System.out.println("Slide " + slide.getSlideNumber() + ": advance after " + transition.getAdvanceAfterTime() + " ms.");

            if (transition.getAdvanceAfterTime() > 2000) {
                transition.setAdvanceAfter(false);
                transition.setAdvanceOnClick(true);
            }
        }
    }

    presentation.save("adjusted-transitions.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Az átmeneti időzítés pontos vezérlése**

Használja a [setDuration](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setDuration-int-) metódust a átmeneti hatás pontos hosszának ezredmásodpercben történő megadásához. A dia [getSlideShowTransition](https://reference.aspose.com/slides/java/com.aspose.slides/ibaseslide/#getSlideShowTransition--) metódusa exponálja ezeket a beállításokat az [ISlideShowTransition](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/) interfészen keresztül:

| Módszer | Cél |
| --- | --- |
| [setDuration](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setDuration-int-) | Beállítja magának az átmeneti hatásnak a időtartamát ezredmásodpercben. |
| [setAdvanceAfterTime](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setAdvanceAfterTime-long-) | Beállítja a késleltetést, mielőtt a dia automatikusan továbbhalad, ezredmásodpercben. Adja át a `true` értéket a [setAdvanceAfter](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setAdvanceAfter-boolean-) metódusnak az időzítő aktiválásához. |
| [setSpeed](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setSpeed-int-) | Kiválaszt egy előre definiált sebességkategóriát a [TransitionSpeed](https://reference.aspose.com/slides/java/com.aspose.slides/transitionspeed/) felsorolásból: Slow, Medium vagy Fast. Akkor használatos, ha nincs megadva pontos időtartam. |

A [setDuration](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setDuration-int-) csak az átmeneti hatást szabályozza; nem határozza meg, mennyi ideig marad a dia látható. Az automatikus továbbhaladási késleltetést külön kell beállítani. Ha nincs explicit időtartam megadva, az Aspose.Slides a hatás időtartamát a átmeneti típus és a [getSpeed](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getSpeed--) érték alapján számolja.

<!-- visual-explanation:slide-transition:start -->
[![Külön sávok jelzik a 750 ms átmeneti időtartamot és az 5 000 ms automatikus továbbhaladási beállítást.](visual-slide-transition-1f705a740cf6.svg)](visual-slide-transition-1f705a740cf6.svg)

*Az illusztráció minden diához 750 ms Fade átmenetet ad, és külön engedélyezi az automatikus továbbhaladást 5 000 ms után. Az átmeneti időtartam a hatást szabályozza; a továbbhaladás azt, hogy mikor hagyjuk el a diát. Ezek a sávok séma beállítások, nem egy mérő kombinált idővonal.*
<!-- visual-explanation:slide-transition:end -->

### **Ugyanazon időtartam alkalmazása minden diára**

Az egységes tempó érdekében alkalmazza ugyanazt a hatást és pontos időtartamot minden diára. Ez a példa betölti a `input.pptx` fájlt, a [TransitionType](https://reference.aspose.com/slides/java/com.aspose.slides/transitiontype/) enumerációból a Fade értéket választja, és minden átmenetnek 750 ms időtartamot ad. Külön engedélyezi az automatikus továbbhaladást 5 000 ms után, és letiltja a kattintással történő továbbhaladást, majd menti az eredményt PPTXként.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("input.pptx");
try {
    for (ISlide slide : presentation.getSlides()) {
        ISlideShowTransition transition = slide.getSlideShowTransition();
        transition.setType(TransitionType.Fade);
        transition.setDuration(750);

        // Állítsa be az automatikus előrelépést az effektus időtartamától függetlenül.
        transition.setAdvanceAfter(true);
        transition.setAdvanceAfterTime(5000);
        transition.setAdvanceOnClick(false);
    }

    presentation.save("precise-transitions.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Különböző időtartamok beállítása egyes diákhoz**

Különböző diák különböző hatásidőket használhatnak. Például egy címdia esetében rövid átmenetet, egy szakaszbevezetőnél hosszabbat alkalmazhat. Ez a példa 500 ms időtartamot ad az első diához és 1 200 ms-t a másodikhoz. Használjon egy `input.pptx` fájlt, amely legalább két diát tartalmaz.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("input.pptx");
try {
    if (presentation.getSlides().size() >= 2) {
        ISlideShowTransition firstTransition = presentation.getSlides().get_Item(0).getSlideShowTransition();
        firstTransition.setType(TransitionType.Fade);
        firstTransition.setDuration(500);

        ISlideShowTransition secondTransition = presentation.getSlides().get_Item(1).getSlideShowTransition();
        secondTransition.setType(TransitionType.Push);
        secondTransition.setDuration(1200);

        presentation.save("individual-transition-durations.pptx", SaveFormat.Pptx);
    } else {
        System.out.println("The input presentation must contain at least two slides.");
    }
} finally {
    presentation.dispose();
}
```

### **Átmenetek összehangolása animált kimenettel**

Amikor [animált GIF](/slides/hu/java/convert-powerpoint-to-animated-gif/), [HTML5 prezentáció](/slides/hu/java/export-to-html5/) vagy [videó](/slides/hu/java/convert-powerpoint-to-video/) készül, állítsa be a pontos átmeneti időtartamokat az exportálás előtt, hogy megfeleljenek a kívánt tempónak. Például használjon 600 ms fade-et a jelenetek között, és külön állítsa be minden dia továbbhaladási késleltetését, hogy legyen idő a narrációra vagy a tartalomra.

GIF és videó esetén hangolja össze a kimeneti képkockasebességet a hatás időtartamával: 600 ms 30 fps-nél 18 képkockának felel meg. HTML5-ben engedélyezze az animált átmeneteket az export beállításokban. Ellenőrizze a kiválasztott exportformátum támogatott hatásait és időzítési lehetőségeit, és tekintse meg a kimenetet a szinkronizáció megerősítéséhez.

### **Létező átmeneti időtartam kiolvasása**

Módosítás előtt hívja meg a [getDuration](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getDuration--) metódust, hogy megállapítsa, tárolt-e explicit érték. A `-1` érték azt jelenti, hogy nincs explicit időtartam megadva; egy nem negatív érték a tárolt időtartamot adja ezredmásodpercben. A nem beállított érték nem a számított lejátszási idő: az Aspose.Slides a átmeneti típus és a [getSpeed](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getSpeed--) érték alapján határozza meg azt. Egy átmeneti típus beállítása inicializálhat időtartamot, ezért először vizsgálja meg az eredeti beállításokat.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("input.pptx");
try {
    for (ISlide slide : presentation.getSlides()) {
        ISlideShowTransition transition = slide.getSlideShowTransition();
        int duration = transition.getDuration();

        if (duration >= 0) {
            System.out.println("Slide " + slide.getSlideNumber() + ": stored transition duration is " + duration + " ms.");
        } else {
            System.out.println("Slide " + slide.getSlideNumber() + ": no explicit duration; timing depends on transition type " + transition.getType() + " and speed " + transition.getSpeed() + ".");
        }
    }
} finally {
    presentation.dispose();
}
```

## **Morph átmenet**

A Morph átmenet animálja az objektumok változását egymást követő diákon. Egy egyszerű Morph hatás létrehozásához klónozza a diát, mozgassa vagy méretezze az objektumot a klónon, majd alkalmazza a Morph átmenetet a második diára. Így a transzformálandó objektumok között animáció jön létre az eredeti és a módosított állapot között.

Az alábbi példa egy szövegtéglalappal rendelkező diát hoz létre, klónozza, majd a klónon megváltoztatja a téglalap pozícióját és méretét. Ezután a [TransitionType](https://reference.aspose.com/slides/java/com.aspose.slides/transitiontype/) enumerációból a Morph-ot választja a második diára. Nyissa meg a mentett fájlt egy olyan prezentációs nézőben, amely támogatja a Morph-ot, hogy lássa a hatást diavetítés során.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide firstSlide = presentation.getSlides().get_Item(0);
    IAutoShape rectangle = firstSlide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 400, 100);
    rectangle.getTextFrame().setText("Morph transition");

    ISlide secondSlide = presentation.getSlides().addClone(firstSlide);
    IShape movedRectangle = secondSlide.getShapes().get_Item(0);
    movedRectangle.setX(movedRectangle.getX() + 100);
    movedRectangle.setY(movedRectangle.getY() + 50);
    movedRectangle.setWidth(movedRectangle.getWidth() - 200);
    movedRectangle.setHeight(movedRectangle.getHeight() - 10);

    secondSlide.getSlideShowTransition().setType(TransitionType.Morph);

    presentation.save("morph-transition.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Morph átmenet típusok**

A [TransitionMorphType](https://reference.aspose.com/slides/java/com.aspose.slides/transitionmorphtype/) enumeráció szabályozza, hogyan párosítja és animálja a Morph a tartalmat:

- [ByObject](https://reference.aspose.com/slides/java/com.aspose.slides/transitionmorphtype/#ByObject) minden alakzatot egészként kezel.
- [ByWord](https://reference.aspose.com/slides/java/com.aspose.slides/transitionmorphtype/#ByWord) a szöveget szavak szerint animálja, ahol lehetséges.
- [ByChar](https://reference.aspose.com/slides/java/com.aspose.slides/transitionmorphtype/#ByChar) a szöveget karakterek szerint animálja, ahol lehetséges.

Használja a [setType](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setType-int-) metódust a Morph kiválasztásához, mielőtt a [getValue](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getValue--) metódust meghívná. Az így kapott érték az [IMorphTransition](https://reference.aspose.com/slides/java/com.aspose.slides/imorphtransition/) interfészt adja, amelynek a [setMorphType](https://reference.aspose.com/slides/java/com.aspose.slides/imorphtransition/#setMorphType-int-) metódusa választja ki a párosítási módot.

Ez a példa megnyitja az előző szekcióban létrehozott prezentációt, és a második diát szó-alapú Morph animációra konfigurálja.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("morph-transition.pptx");
try {
    if (presentation.getSlides().size() >= 2) {
        ISlideShowTransition transition = presentation.getSlides().get_Item(1).getSlideShowTransition();
        transition.setType(TransitionType.Morph);
        ITransitionValueBase transitionValue = transition.getValue();

        if (transitionValue instanceof IMorphTransition) {
            IMorphTransition morphTransition = (IMorphTransition) transitionValue;
            morphTransition.setMorphType(TransitionMorphType.ByWord);
            presentation.save("morph-by-word.pptx", SaveFormat.Pptx);
        } else {
            System.out.println("Morph transition options are unavailable.");
        }
    } else {
        System.out.println("The input presentation must contain at least two slides.");
    }
} finally {
    presentation.dispose();
}
```

## **Átmeneti hatások beállítása**

Néhány átmenet további lehetőségeket is kínál, például irányt vagy azt, hogy a hatás fekete képernyőből induljon-e. Az elérhető lehetőségek a [setType](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setType-int-) által kiválasztott átmenettől függenek. Először állítsa be a típust, majd használja a megfelelő interfészt a [getValue](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getValue--) hívásával.

Az alábbi példa egy Cut átmenetet alkalmaz az `input.pptx` első diájára. A [IOptionalBlackTransition](https://reference.aspose.com/slides/java/com.aspose.slides/ioptionalblacktransition/) [setFromBlack](https://reference.aspose.com/slides/java/com.aspose.slides/ioptionalblacktransition/#setFromBlack-boolean-) metódusát hívja meg, hogy a átmenet fekete képernyőről induljon.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("input.pptx");
try {
    ISlideShowTransition transition = presentation.getSlides().get_Item(0).getSlideShowTransition();
    transition.setType(TransitionType.Cut);
    ITransitionValueBase transitionValue = transition.getValue();

    if (transitionValue instanceof IOptionalBlackTransition) {
        IOptionalBlackTransition cutTransition = (IOptionalBlackTransition) transitionValue;
        cutTransition.setFromBlack(true);
        presentation.save("cut-from-black.pptx", SaveFormat.Pptx);
    } else {
        System.out.println("Cut transition options are unavailable.");
    }
} finally {
    presentation.dispose();
}
```

## **GYIK**

**Képes vagyok szabályozni a diaátmenet lejátszási sebességét?**

Igen. Használja a [setDuration](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setDuration-int-) metódust, ha pontos hatásidőt szeretne megadni ezredmásodpercben. Ha egy előre definiált [TransitionSpeed](https://reference.aspose.com/slides/java/com.aspose.slides/transitionspeed/) kategória – Slow, Medium vagy Fast – elegendő, és nincs explicit időtartam megadva, akkor a [setSpeed](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setSpeed-int-) megfelelő.

**Csatolhatok hangot egy átmenethez, és hagyhatom, hogy ismétlődjön?**

Igen. Ágyazott hangot adjon a [setSound](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setSound-com.aspose.slides.IAudio-) metódussal, adja át a [TransitionSoundMode](https://reference.aspose.com/slides/java/com.aspose.slides/transitionsoundmode/) enumerációból a StartSound értéket a [setSoundMode](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setSoundMode-int-) metódusnak, és engedélyezze a [setSoundLoop](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setSoundLoop-boolean-) metódust `true` értékkel. A hang a következő hangeseményig ismétlődik a diavetítésben.

**Mi a leggyorsabb módja annak, hogy ugyanazt az átmenetet minden diára alkalmazzam?**

Iteráljon a prezentáció [getSlides](https://reference.aspose.com/slides/java/com.aspose.slides/presentation/#getSlides--) gyűjteményén, és minden dia átmenetéhez hívja meg a [setType](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setType-int-) metódust azonos értékkel. A timing és a hatás beállításait ugyanabban a ciklusban állítsa be, hogy a viselkedés konzisztens maradjon a diák között.

**Hogyan ellenőrizhetem, hogy melyik átmenet van jelenleg egy dián beállítva?**

Hívja meg a [getType](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getType--) metódust a dia [getSlideShowTransition](https://reference.aspose.com/slides/java/com.aspose.slides/ibaseslide/#getSlideShowTransition--) eredményén. Egy [TransitionType](https://reference.aspose.com/slides/java/com.aspose.slides/transitiontype/) értéket ad vissza; a None azt jelenti, hogy nincs átmeneti hatás alkalmazva.