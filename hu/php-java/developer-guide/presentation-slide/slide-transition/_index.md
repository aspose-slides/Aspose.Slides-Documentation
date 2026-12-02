---
title: "Prezentációk diavetítési átmeneteinek kezelése PHP használatával"
linktitle: "Diaátmenet"
type: docs
weight: 80
url: /hu/php-java/slide-transition/
keywords:
- "diaátmenet"
- "diaátmenet hozzáadása"
- "diaátmenet alkalmazása"
- "haladó diaátmenet"
- "morph átmenet"
- "átmenet típusa"
- "átmeneti effektus"
- "PowerPoint"
- "OpenDocument"
- "prezentáció"
- "PHP"
- "Aspose.Slides"
description: "Alkalmazzon diaátmeneteket, konfiguráljon automatikus dia előrelépést, és testreszabja a Morph és egyéb átmeneti effektusokat az Aspose.Slides for PHP via Java segítségével."
---
## **Áttekintés**

A slide transition‑ek szabályozzák, hogyan jelennek meg a diák egy diavetítés során. Az Aspose.Slides for PHP via Java‑val kiválaszthat egy átmeneti hatást minden diára, beállíthatja a továbblépést egérkattintással vagy időzítővel, és testreszabhatja az effektushoz tartozó beállításokat. Ez a cikk PHP példákat használ az átmenetek alkalmazására, a pontos átmeneti időtartamok beállítására, a diák időzítésének kezelésére, valamint két dia közötti Morph átmenet létrehozására. A példák bemutatják, hogyan menthetőek el a beállítások PPTX fájlba.

## **Diavetítés‑átmenet hozzáadása**

Az átmenet alkalmazásához töltsön be egy prezentációt a [Presentation](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/) osztállyal, és érje el a dia átmeneti beállításait a [getSlideShowTransition](https://reference.aspose.com/slides/php-java/aspose.slides/baseslide/#getSlideShowTransition) segítségével. Használja a [setType](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setType) metódust a [TransitionType](https://reference.aspose.com/slides/php-java/aspose.slides/transitiontype/) felsorolás egyik értékével, majd mentse a prezentációt.

Az alábbi példa egy Circle átmenetet alkalmaz az első diára és egy Comb átmenetet a másodikra. Használjon egy `input.pptx` fájlt, amely legalább két diát tartalmaz.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\TransitionType;

$presentation = new Presentation("input.pptx");
try {
    if (java_values($presentation->getSlides()->size()) >= 2) {
        $presentation->getSlides()->get_Item(0)->getSlideShowTransition()->setType(TransitionType::Circle);
        $presentation->getSlides()->get_Item(1)->getSlideShowTransition()->setType(TransitionType::Comb);

        $presentation->save("slide-transitions.pptx", SaveFormat::Pptx);
    } else {
        echo "The input presentation must contain at least two slides." . PHP_EOL;
    }
} finally {
    $presentation->dispose();
}
```

## **Wheel átmenet**

A [setSpokes](https://reference.aspose.com/slides/php-java/aspose.slides/wheeltransition/#setSpokes) metódus határozza meg, hány radiális szektor fedje le a céldiát. Válassza a Wheel-et a [setType](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setType) segítségével a [TransitionType](https://reference.aspose.com/slides/php-java/aspose.slides/transitiontype/)‑ból, majd a [getValue](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getValue) hívásával érje el a [WheelTransition](https://reference.aspose.com/slides/php-java/aspose.slides/wheeltransition/) beállításait.

A példa két azonos diápar sort hoz létre. Minden pár egy fekete diával kezdődik, majd egy arany téglalappal zárul. A 2. dia egy szegmenst használ, a 4. dia nyolcat. Mindkét átmenet ugyanazt a lassú sebességet használja, a [setSpeed](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setSpeed)‑el beállítva, valamint 8 000 ms explicit időtartamot a [setDuration](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setDuration)‑el.

```php
use aspose\slides\BackgroundType;
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;
use aspose\slides\TransitionSpeed;
use aspose\slides\TransitionType;
use java\awt\Color;

$presentation = new Presentation();
try {
    $slides = $presentation->getSlides();
    $width = java_values($presentation->getSlideSize()->getSize()->getWidth());
    $height = java_values($presentation->getSlideSize()->getSize()->getHeight());

    $blackSlide = $slides->get_Item(0);
    $blackSlide->getShapes()->clear();
    $background = $blackSlide->getBackground();
    $background->setType(BackgroundType::OwnBackground);
    $background->getFillFormat()->setFillType(FillType::Solid);
    $black = new Color(0, 0, 0);
    $background->getFillFormat()->getSolidFillColor()->setColor($black);

    $destinationSlide = $slides->addClone($blackSlide);
    $rectangle = $destinationSlide->getShapes()->addAutoShape(ShapeType::Rectangle, 0, 0, $width, $height);
    $rectangle->getFillFormat()->setFillType(FillType::Solid);
    $gold = new Color(255, 215, 0);
    $rectangle->getFillFormat()->getSolidFillColor()->setColor($gold);
    $rectangle->getTextFrame()->setText("Wheel transition");

    $slides->addClone($blackSlide);
    $slides->addClone($destinationSlide);

    foreach ([1 => 1, 3 => 8] as $slideIndex => $spokes) {
        $transition = $slides->get_Item($slideIndex)->getSlideShowTransition();
        $transition->setType(TransitionType::Wheel);
        $transition->getValue()->setSpokes($spokes);
        $transition->setSpeed(TransitionSpeed::Slow);
        $transition->setDuration(8000);
    }

    $presentation->save("wheel-transitions.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

Nyissa meg a mentett prezentációt a PowerPointban, és indítsa el a diavetítést. Lépjen az 1. diárról a 2.-re, hogy egyetlen óramutató járásával megegyező körívet lásson. Ezután lépjen a 3. diárról a 4.-re, hogy nyolc radiális szektor fedje le egyszerre a téglalapot.

## **Flythrough irány és ugrás beállítása**

A céldián hívja meg a [setType](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setType)‑et a `TransitionType::Flythrough` értékkel, mielőtt a [getValue](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getValue)‑et hívná a [FlyThroughTransition](https://reference.aspose.com/slides/php-java/aspose.slides/flythroughtransition/) beállításainak lekéréséhez. A kiválasztott típus határozza meg, mely beállítások elérhetők. Adja meg az `In` vagy `Out` értéket a [TransitionInOutDirectionType](https://reference.aspose.com/slides/php-java/aspose.slides/transitioninoutdirectiontype/)‑ból a [setDirection](https://reference.aspose.com/slides/php-java/aspose.slides/flythroughtransition/#setDirection)‑nek, hogy kiválassza az irányt. Állítsa `true`‑ra a [setBounce](https://reference.aspose.com/slides/php-java/aspose.slides/flythroughtransition/#setBounce)‑t, hogy ugrást adjon a mozgáshoz.

A példa egy téglalappal és egy körrel ellátott diát hoz létre, majd a párt klónozza. Mindkét átmenet a befelé irányt használja, és két másodpercig tart. Csak a második rendelkezik ugrással.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;
use aspose\slides\TransitionInOutDirectionType;
use aspose\slides\TransitionType;

$presentation = new Presentation();
try {
    $source = $presentation->getSlides()->get_Item(0);
    $destination = $presentation->getSlides()->addEmptySlide($source->getLayoutSlide());
    $source->getShapes()->addAutoShape(ShapeType::Rectangle, 50, 100, 240, 150);
    $destination->getShapes()->addAutoShape(ShapeType::Ellipse, 380, 200, 200, 200);

    $presentation->getSlides()->addClone($source);
    $destinationWithBounce = $presentation->getSlides()->addClone($destination);

    foreach ([$destination, $destinationWithBounce] as $slide) {
        $transition = $slide->getSlideShowTransition();
        $transition->setType(TransitionType::Flythrough);
        $transition->setDuration(2000);

        $flythrough = $transition->getValue();
        $flythrough->setDirection(TransitionInOutDirectionType::In);
        $flythrough->setBounce($slide === $destinationWithBounce);
    }

    $presentation->save("flythrough.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

Nyissa meg a `flythrough.pptx`‑et a PowerPointban, és nyomja meg az **F5**‑öt a diavetítés indításához. Lépjen az 1. diáról a 2.-re, hogy az ugrás nélküli mozgást lássa, majd a 3.-ról a 4.-re, hogy ugrással. A statikus dia képek csak a nyugalmi alakzatokat mutatják.

![Side-by-side PowerPoint playback of the inward Flythrough transition without a bounce on the left and with a bounce on the right.](flythrough-bounce.gif)

## **Fade Through Black a Reveal átmenettel**

Állítsa be a céldia átmeneti típusát Reveal‑re, majd hívja meg a [setThroughBlack](https://reference.aspose.com/slides/php-java/aspose.slides/revealtransition/#setThroughBlack)‑t a [RevealTransition](https://reference.aspose.com/slides/php-java/aspose.slides/revealtransition/) beállításain.

A példa egy türkiz forrásdiát és egy korall céldiát hoz létre, majd mindkettőt klónozza. Minden pár ugyanazt a két másodperces Reveal átmenetet használja. Csak a második pár fade‑el feketén keresztül.

```php
use aspose\slides\BackgroundType;
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;
use aspose\slides\TransitionLeftRightDirectionType;
use aspose\slides\TransitionSpeed;
use aspose\slides\TransitionType;
use java\awt\Color;

$presentation = new Presentation();
try {
    $source = $presentation->getSlides()->get_Item(0);
    $destination = $presentation->getSlides()->addClone($source);

    foreach ([
        [$source, new Color(0, 128, 128), "Source"],
        [$destination, new Color(255, 127, 80), "Destination"],
    ] as [$slide, $color, $label]) {
        $slide->getBackground()->setType(BackgroundType::OwnBackground);
        $slide->getBackground()->getFillFormat()->setFillType(FillType::Solid);
        $slide->getBackground()->getFillFormat()->getSolidFillColor()->setColor($color);

        $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 160, 180, 400, 130);
        $shape->getTextFrame()->setText($label);
        $shape->getTextFrame()->getParagraphs()->get_Item(0)->getPortions()->get_Item(0)->getPortionFormat()->setFontHeight(44);
    }

    $presentation->getSlides()->addClone($source);
    $clonedDestination = $presentation->getSlides()->addClone($destination);
    foreach ([[$destination, false], [$clonedDestination, true]] as [$slide, $throughBlack]) {
        $slide->getSlideShowTransition()->setType(TransitionType::Reveal);
        $slide->getSlideShowTransition()->setSpeed(TransitionSpeed::Slow);
        $slide->getSlideShowTransition()->setDuration(2000);
        $slide->getSlideShowTransition()->getValue()->setDirection(TransitionLeftRightDirectionType::Left);
        $slide->getSlideShowTransition()->getValue()->setThroughBlack($throughBlack);
    }

    $presentation->save("reveal-transitions.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

Nyissa meg a mentett prezentációt a PowerPointban, és indítsa el a diavetítést. Lépjen az 1. diáról a 2.-re, hogy a türkiz közvetlenül a korallba olvadjon. Ezután lépjen a 3. diáról a 4.-re. A képernyő röviden majdnem feketére sötétedik, mielőtt a korall dia megjelenik. Mindkét dia megtartja az eredeti háttérszínét.

Az alábbi sorok fél másodperces intervallumú PowerPoint‑képkereteket mutatnak. Hasonlítsa össze a sor középső képkockáját, hogy lássa a hatást.

![PowerPoint playback with fade through black disabled (top) and enabled (bottom). Only the bottom row passes through near black.](reveal-through-black.png)

## **Haladó diavetítés‑átmenet hozzáadása**

Beállíthatja, mennyi ideig marad egy dia a képernyőn, és hogy egy egérkattintás vagy egy időzítő léptesse-e a diavetítést. A következő metódusok szabályozzák ezt a viselkedést:

- [setAdvanceOnClick](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setAdvanceOnClick) lehetővé teszi, hogy a néző egérkattintással lépjen előre.
- [setAdvanceAfter](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setAdvanceAfter) engedélyezi az automatikus előrelépést.
- [setAdvanceAfterTime](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setAdvanceAfterTime) adja meg a késleltetést automatikus előrelépés előtt ezrekben másodpercben.

Engedélyezze mind a kattintást, mind az időzített előrelépést, hogy a néző kattintással vagy a timerrel folytathassa a bemutatót. Ha csak a timert szeretné használni, adjon `false`‑t a [setAdvanceOnClick](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setAdvanceOnClick)‑nek. A késleltetés azt szabályozza, mikor lép tovább a diavetítés; nem a vizuális átmenet hatás időtartamát állítja be.

Ez a példa különböző hatásokat rendel az első három diához, és automatikus előrelépést engedélyez 3, 5 és 7 másodperc után. Egérkattintással is előre lehet lépni ezeknél a diáknál. Használjon egy `input.pptx`‑et, amely legalább három diát tartalmaz.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\TransitionType;

$presentation = new Presentation("input.pptx");
try {
    if (java_values($presentation->getSlides()->size()) >= 3) {
        $firstTransition = $presentation->getSlides()->get_Item(0)->getSlideShowTransition();
        $firstTransition->setType(TransitionType::Circle);
        $firstTransition->setAdvanceOnClick(true);
        $firstTransition->setAdvanceAfter(true);
        $firstTransition->setAdvanceAfterTime(3000);

        $secondTransition = $presentation->getSlides()->get_Item(1)->getSlideShowTransition();
        $secondTransition->setType(TransitionType::Comb);
        $secondTransition->setAdvanceOnClick(true);
        $secondTransition->setAdvanceAfter(true);
        $secondTransition->setAdvanceAfterTime(5000);

        $thirdTransition = $presentation->getSlides()->get_Item(2)->getSlideShowTransition();
        $thirdTransition->setType(TransitionType::Zoom);
        $thirdTransition->setAdvanceOnClick(true);
        $thirdTransition->setAdvanceAfter(true);
        $thirdTransition->setAdvanceAfterTime(7000);

        $presentation->save("advanced-transitions.pptx", SaveFormat::Pptx);
    } else {
        echo "The input presentation must contain at least three slides." . PHP_EOL;
    }
} finally {
    $presentation->dispose();
}
```

Az időzített előrelépés engedélyezett‑e ellenőrzéséhez hívja meg a [getAdvanceAfter](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getAdvanceAfter)‑t. Egy tárolt késleltetés önmagában nem jelzi, hogy a timer aktív.

A következő példa megnyitja a fent mentett fájlt, jelentést ad minden engedélyezett timer‑ről, és letiltja az automatikus előrelépést azoknál a diáknál, amelyeknek a késleltetése több mint két másodperc. Ezeknél a diáknál engedélyezi az egérkattintást, majd elmenti a módosított beállításokat.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("advanced-transitions.pptx");
try {
    for ($slideIndex = 0; $slideIndex < java_values($presentation->getSlides()->size()); $slideIndex++) {
        $slide = $presentation->getSlides()->get_Item($slideIndex);
        $transition = $slide->getSlideShowTransition();

        if (java_values($transition->getAdvanceAfter())) {
            echo "Slide " . java_values($slide->getSlideNumber()) . ": advance after " . java_values($transition->getAdvanceAfterTime()) . " ms." . PHP_EOL;

            if (java_values($transition->getAdvanceAfterTime()) > 2000) {
                $transition->setAdvanceAfter(false);
                $transition->setAdvanceOnClick(true);
            }
        }
    }

    $presentation->save("adjusted-transitions.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Az átmeneti időzítés pontos szabályozása**

Használja a [setDuration](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setDuration)‑t a transition‑effekt pontos hosszának ezredmásodpercben való megadásához. A dia [getSlideShowTransition](https://reference.aspose.com/slides/php-java/aspose.slides/baseslide/#getSlideShowTransition) metódusa ezen beállításokat a [SlideShowTransition](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/) objektumon keresztül teszi elérhetővé:

| Metódus | Leírás |
| --- | --- |
| [setDuration](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setDuration) | Beállítja az átmeneti hatás időtartamát ezredmásodpercben. |
| [setAdvanceAfterTime](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setAdvanceAfterTime) | Beállítja a késleltetést, mielőtt a dia automatikusan előre lép, ezredmásodpercben. Adjon `true`‑t a [setAdvanceAfter](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setAdvanceAfter)‑nek a timer aktiválásához. |
| [setSpeed](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setSpeed) | Kiválaszt egy előre definiált sebességkategóriát a [TransitionSpeed](https://reference.aspose.com/slides/php-java/aspose.slides/transitionspeed/)‑ből: Slow, Medium vagy Fast. Akkor használatos, ha nincs megadva pontos időtartam. |

A [setDuration](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setDuration) csak az átmeneti hatást szabályozza; nem határozza meg, mennyi ideig marad a dia látható. A automatikus előrelépés késleltetését külön kell beállítani. Ha nincs explicit időtartam megadva, az Aspose.Slides a transition‑típust és a [getSpeed](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getSpeed) értékét használja az időtartam meghatározásához.

<!-- visual-explanation:slide-transition:start -->
[![Separate bars identify the 750-ms transition duration and 5,000-ms automatic advancement setting.](visual-slide-transition-1f705a740cf6.svg)](visual-slide-transition-1f705a740cf6.svg)

*The shared example gives each slide a 750-ms Fade transition and separately enables automatic advancement at 5,000 ms. Transition duration controls the effect; advancement controls when to leave the slide. These bars are schematic settings, not a measured combined timeline.*
<!-- visual-explanation:slide-transition:end -->

### **Ugyanazt az időtartamot alkalmazni minden diára**

A konzisztens tempó érdekében ugyanazt a hatást és pontos időtartamot alkalmazza minden dián. Ez a példa betölti az `input.pptx`‑et, a [TransitionType](https://reference.aspose.com/slides/php-java/aspose.slides/transitiontype/)‑ból a Fade‑et választja, és minden átmenetnek 750 ms időtartamot ad. Külön engedélyezi az automatikus előrelépést 5 000 ms után, és letiltja a kattintásos előrelépést, majd elmenti PPTX‑ként.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\TransitionType;

$presentation = new Presentation("input.pptx");
try {
    for ($slideIndex = 0; $slideIndex < java_values($presentation->getSlides()->size()); $slideIndex++) {
        $slide = $presentation->getSlides()->get_Item($slideIndex);
        $transition = $slide->getSlideShowTransition();
        $transition->setType(TransitionType::Fade);
        $transition->setDuration(750);

        // Állítsa be az automatikus előrelépést az effektus időtartamától függetlenül.
        $transition->setAdvanceAfter(true);
        $transition->setAdvanceAfterTime(5000);
        $transition->setAdvanceOnClick(false);
    }

    $presentation->save("precise-transitions.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

### **Különböző időtartamok beállítása egyes diákhoz**

Az egyes diák különböző átmeneti időtartamokat használhatnak. Például egy címdiához rövid, egy szekcióbevezetőhöz hosszabb átmenetet. Ez a példa 500 ms‑et ad az első diának, és 1 200 ms‑et a másodiknak. Használjon egy `input.pptx`‑et, amely legalább két diát tartalmaz.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\TransitionType;

$presentation = new Presentation("input.pptx");
try {
    if (java_values($presentation->getSlides()->size()) >= 2) {
        $firstTransition = $presentation->getSlides()->get_Item(0)->getSlideShowTransition();
        $firstTransition->setType(TransitionType::Fade);
        $firstTransition->setDuration(500);

        $secondTransition = $presentation->getSlides()->get_Item(1)->getSlideShowTransition();
        $secondTransition->setType(TransitionType::Push);
        $secondTransition->setDuration(1200);

        $presentation->save("individual-transition-durations.pptx", SaveFormat::Pptx);
    } else {
        echo "The input presentation must contain at least two slides." . PHP_EOL;
    }
} finally {
    $presentation->dispose();
}
```

### **Átmenetek összehangolása animált kimenettel**

Amikor [animated GIF](/slides/hu/php-java/convert-powerpoint-to-animated-gif/), [HTML5 presentation](/slides/hu/php-java/export-to-html5/) vagy [video](/slides/hu/php-java/convert-powerpoint-to-video/) készül, állítsa be a pontos átmeneti időtartamokat az export előtt, hogy a kívánt tempóval egyezzenek. Például 600 ms‑es fade‑et használjon a jelenetek között, és külön szabályozza minden dia előrelépési késleltetését, hogy elegendő idő legyen a narrációnak vagy a tartalomnak.

GIF és videó esetén az output képkockasebességét igazítsa a hatás időtartamához: 600 ms 30 fps‑nél 18 képkocka. HTML5‑ben engedélyezze az animált átmeneteket az exportbeállításokban. Ellenőrizze a kiválasztott export formátum támogatott effektjeit és időzítési lehetőségeit, és tekintse meg az előzetes megjelenítést a szinkronizáció ellenőrzéséhez.

### **Meglévő átmeneti időtartam beolvasása**

Módosítás előtt hívja meg a [getDuration](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getDuration) metódust, hogy megállapítsa, van‑e explicit érték tárolva. Az `-1` érték azt jelenti, hogy nincs explicit időtartam megadva; egy nem negatív érték a tárolt ezredmásodperc‑értéket adja vissza. A nem beállított érték nem a lejátszott időtartam: az Aspose.Slides a transition‑típust és a [getSpeed](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getSpeed) értékét használja a hossz meghatározásához. A transition‑típus beállítása inicializálhat egy időtartamot, ezért először ellenőrizze az eredeti beállításokat.

```php
use aspose\slides\Presentation;

$presentation = new Presentation("input.pptx");
try {
    for ($slideIndex = 0; $slideIndex < java_values($presentation->getSlides()->size()); $slideIndex++) {
        $slide = $presentation->getSlides()->get_Item($slideIndex);
        $transition = $slide->getSlideShowTransition();
        $duration = java_values($transition->getDuration());

        if ($duration >= 0) {
            echo "Slide " . java_values($slide->getSlideNumber()) . ": stored transition duration is " . $duration . " ms." . PHP_EOL;
        } else {
            echo "Slide " . java_values($slide->getSlideNumber()) . ": no explicit duration; timing depends on transition type " . java_values($transition->getType()) . " and speed " . java_values($transition->getSpeed()) . "." . PHP_EOL;
        }
    }
} finally {
    $presentation->dispose();
}
```

## **Morph átmenet**

A Morph átmenet animálja a változásokat a szomszédos diák objektumai között. Egyszerű Morph hatás létrehozásához klónozzon egy diát, mozgassa vagy méretezze át egy objektumot a klónon, majd alkalmazza a Morph átmenetet a második diára. Ez a két állapot között animálja a megfelelő objektumokat.

Az alábbi példa egy szöveges téglalappal ellátott diát hoz létre, klónozza azt, és megváltoztatja a téglalap helyzetét és méretét a másodikon. Ezután a [TransitionType](https://reference.aspose.com/slides/php-java/aspose.slides/transitiontype/) felsorolásból a Morph‑ot választja a második diához. Nyissa meg a mentett fájlt egy olyan prezentációs nézőben, amely támogatja a Morph‑ot, hogy lássa a hatást diavetítés közben.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;
use aspose\slides\TransitionType;

$presentation = new Presentation();
try {
    $firstSlide = $presentation->getSlides()->get_Item(0);
    $rectangle = $firstSlide->getShapes()->addAutoShape(ShapeType::Rectangle, 100, 100, 400, 100);
    $rectangle->getTextFrame()->setText("Morph transition");

    $secondSlide = $presentation->getSlides()->addClone($firstSlide);
    $movedRectangle = $secondSlide->getShapes()->get_Item(0);
    $movedRectangle->setX(java_values($movedRectangle->getX()) + 100);
    $movedRectangle->setY(java_values($movedRectangle->getY()) + 50);
    $movedRectangle->setWidth(java_values($movedRectangle->getWidth()) - 200);
    $movedRectangle->setHeight(java_values($movedRectangle->getHeight()) - 10);

    $secondSlide->getSlideShowTransition()->setType(TransitionType::Morph);

    $presentation->save("morph-transition.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Morph átmenet típusok**

A [TransitionMorphType](https://reference.aspose.com/slides/php-java/aspose.slides/transitionmorphtype/) felsorolás határozza meg, hogyan párosítja és animálja a Morph a tartalmat:

- [ByObject](https://reference.aspose.com/slides/php-java/aspose.slides/transitionmorphtype/#ByObject) az egyes alakzatokat egész objektumként kezeli.
- [ByWord](https://reference.aspose.com/slides/php-java/aspose.slides/transitionmorphtype/#ByWord) a szöveget szavak szerint párosítja, ahol lehetséges.
- [ByChar](https://reference.aspose.com/slides/php-java/aspose.slides/transitionmorphtype/#ByChar) a szöveget karakterek szerint párosítja, ahol lehetséges.

Használja a [setType](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setType)‑et a Morph kiválasztásához, mielőtt a [getValue](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getValue)‑t hívná. Az érték egy [MorphTransition](https://reference.aspose.com/slides/php-java/aspose.slides/morphtransition/) objektumot ad, amelynek a [setMorphType](https://reference.aspose.com/slides/php-java/aspose.slides/morphtransition/#setMorphType) metódusa választja ki a párosítási módot.

Ez a példa megnyitja az előző szakaszban létrehozott prezentációt, és a második diát szavas alapú Morph animációra állítja be.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\TransitionMorphType;
use aspose\slides\TransitionType;

$presentation = new Presentation("morph-transition.pptx");
try {
    if (java_values($presentation->getSlides()->size()) >= 2) {
        $transition = $presentation->getSlides()->get_Item(1)->getSlideShowTransition();
        $transition->setType(TransitionType::Morph);
        $morphTransition = $transition->getValue();

        if (!java_is_null($morphTransition)) {
            $morphTransition->setMorphType(TransitionMorphType::ByWord);
            $presentation->save("morph-by-word.pptx", SaveFormat::Pptx);
        } else {
            echo "Morph transition options are unavailable." . PHP_EOL;
        }
    } else {
        echo "The input presentation must contain at least two slides." . PHP_EOL;
    }
} finally {
    $presentation->dispose();
}
```

## **Átmeneti effektusok beállítása**

Néhány átmenet további opciókat kínál, például irányt vagy azt, hogy a hatás fekete képernyőn kezdődik‑e. Az elérhető opciók a [setType](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setType)‑vel kiválasztott átmenettől függenek. Előbb állítsa be a típust, majd a megfelelő átmenet‑objektumot használja a [getValue](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getValue)‑től.

Az alábbi példa egy Cut átmenetet alkalmaz az `input.pptx` első diájára. A [setFromBlack](https://reference.aspose.com/slides/php-java/aspose.slides/optionalblacktransition/#setFromBlack)‑et a [OptionalBlackTransition](https://reference.aspose.com/slides/php-java/aspose.slides/optionalblacktransition/)‑on keresztül hívja, hogy a átmenet fekete képernyőről induljon.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\TransitionType;

$presentation = new Presentation("input.pptx");
try {
    $transition = $presentation->getSlides()->get_Item(0)->getSlideShowTransition();
    $transition->setType(TransitionType::Cut);
    $cutTransition = $transition->getValue();

    if (!java_is_null($cutTransition)) {
        $cutTransition->setFromBlack(true);
        $presentation->save("cut-from-black.pptx", SaveFormat::Pptx);
    } else {
        echo "Cut transition options are unavailable." . PHP_EOL;
    }
} finally {
    $presentation->dispose();
}
```

## **GYIK**

**Szabályozhatom a slide transition lejátszási sebességét?**

Igen. Használja a [setDuration](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setDuration)‑t, ha pontos effektus‑időt szeretne megadni ezredmásodpercben. Használja a [setSpeed](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setSpeed)‑t, ha egy előre definiált [TransitionSpeed](https://reference.aspose.com/slides/php-java/aspose.slides/transitionspeed/) kategória – Slow, Medium vagy Fast – elegendő, és nincs explicit időtartam megadva. Ezek a beállítások a transition‑effektet szabályozzák az automatikus előrelépés késleltetésétől függetlenül.

**Csatolhatok hangot az átmenethez, és lehet-e azt loop‑olni?**

Igen. A beágyazott hangot a [setSound](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setSound)‑el adhatja meg, a [TransitionSoundMode](https://reference.aspose.com/slides/php-java/aspose.slides/transitionsoundmode/) felsorolásból a StartSound‑t adja át a [setSoundMode](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setSoundMode)‑nek, és a [setSoundLoop](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setSoundLoop)‑et `true`‑ra állítja. A hang a következő hangeseményig loop‑ol a diavetítésben.

**Mi a leggyorsabb módja annak, hogy ugyanazt az átmenetet minden diára alkalmazzam?**

Iteráljon a prezentáció [getSlides](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/#getSlides) gyűjteményén, és hívja meg a [setType](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setType)‑t ugyanazzal az értékkel minden dia átmenetéhez. Az időzítési és effektus‑opciókat ugyanabban a ciklusban állítsa be, hogy a viselkedés konzisztens legyen minden dián.

**Hogyan ellenőrizhetem, melyik átmenet van jelenleg beállítva egy dián?**

Hívja meg a [getType](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getType)‑t a dia [getSlideShowTransition](https://reference.aspose.com/slides/php-java/aspose.slides/baseslide/#getSlideShowTransition) eredményén. Ez egy értéket ad vissza a [TransitionType](https://reference.aspose.com/slides/php-java/aspose.slides/transitiontype/) felsorolásból; a None azt jelenti, hogy nincs alkalmazott átmeneti hatás.