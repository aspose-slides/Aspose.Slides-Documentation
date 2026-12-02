---
title: Diaátmenetek kezelése prezentációkban Python via Java használatával
linktitle: Diaátmenet
type: docs
weight: 80
url: /hu/python-java/slide-transition/
keywords:
- diaátmenet
- diaátmenet hozzáadása
- diaátmenet alkalmazása
- speciális diaátmenet
- Morph átmenet
- átmenettípus
- átmenet hatás
- PowerPoint
- OpenDocument
- prezentáció
- Python
- Java
- Aspose.Slides
description: "Alkalmazza a diaátmeneteket, állítsa be az automatikus diaelőrehaladást, és testreszabja a Morph és egyéb átmeneti hatásokat az Aspose.Slides for Python via Java segítségével."
---
## **Áttekintés**

A diavetítés‑átmenetek szabályozzák, hogyan jelennek meg a diák a diavetítés során. Az Aspose.Slides for Python via Java segítségével minden diára kiválaszthat egy átmeneti hatást, beállíthatja a léptetést egérkattintással vagy időzítővel, és testreszabhatja egyes hatásokra jellemző opciókat. Ez a cikk Python‑példákat használ az átmenetek alkalmazására, pontos átmeneti időtartamok beállítására, a diák időzítésének kezelésére és egy Morph‑átmenet létrehozására két dia között. A példák bemutatják, hogyan mentse a beállításokat PPTX fájlba.

## **Diák‑átmenet hozzáadása**

Az átmenet alkalmazásához töltse be a prezentációt a [Presentation](https://reference.aspose.com/slides/python-java/aspose.slides/presentation/) osztállyal, és érje el a dia átmeneti beállításait a [getSlideShowTransition](https://reference.aspose.com/slides/python-java/aspose.slides/baseslide/#getSlideShowTransition) segítségével. Használja a [setType](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setType)‑t a [TransitionType](https://reference.aspose.com/slides/python-java/aspose.slides/transitiontype/) felsorolásból származó értékkel, majd mentse a prezentációt.

Az alábbi példa körkörös (Circle) átmenetet alkalmaz az első diára és egy Comb átmenetet a másodikra. Használjon egy `input.pptx` fájlt, amely legalább két diát tartalmaz.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, TransitionType

presentation = Presentation("input.pptx")
try:
    if presentation.getSlides().size() >= 2:
        presentation.getSlides().get_Item(0).getSlideShowTransition().setType(TransitionType.Circle)
        presentation.getSlides().get_Item(1).getSlideShowTransition().setType(TransitionType.Comb)

        presentation.save("slide-transitions.pptx", SaveFormat.Pptx)
    else:
        print("The input presentation must contain at least two slides.")
finally:
    presentation.dispose()
```

## **Kerék‑átmenet**

A [setType](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setType)‑vel válassza a Wheel lehetőséget a [TransitionType](https://reference.aspose.com/slides/python-java/aspose.slides/transitiontype/)‑ból. Ezután hívja a [getValue](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getValue)‑t a [WheelTransition](https://reference.aspose.com/slides/python-java/aspose.slides/wheeltransition/) beállításainak eléréséhez. Ennek a [setSpokes](https://reference.aspose.com/slides/python-java/aspose.slides/wheeltransition/#setSpokes) metódusának segítségével adhatja meg, hány sugárirányú szektor fedje fel a céldiát.

A példa két azonos pár diát hoz létre. Minden pár egy fekete diával kezdődik, és egy teljes képernyős arany téglalappal végződik. Mindkét céldia ugyanazt a lassú sebességet használja, amelyet a [setSpeed](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setSpeed)‑sel állít be, és ugyanazzal a 8 000 ms explicit időtartammal, amelyet a [setDuration](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setDuration) határoz meg. Csak a szektorok száma változik.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BackgroundType, FillType, Presentation, SaveFormat, ShapeType, TransitionSpeed, TransitionType

Color = jpype.JClass("java.awt.Color")
presentation = Presentation()
try:
    width = jpype.JFloat(presentation.getSlideSize().getSize().getWidth())
    height = jpype.JFloat(presentation.getSlideSize().getSize().getHeight())

    slides = presentation.getSlides()
    black_slide = slides.get_Item(0)
    black_slide.getShapes().clear()
    background = black_slide.getBackground()
    background.setType(BackgroundType.OwnBackground)
    background.getFillFormat().setFillType(FillType.Solid)
    background.getFillFormat().getSolidFillColor().setColor(Color.BLACK)

    destination_slide = slides.addClone(black_slide)
    rectangle = destination_slide.getShapes().addAutoShape(ShapeType.Rectangle, 0, 0, width, height)
    rectangle.getFillFormat().setFillType(FillType.Solid)
    rectangle.getFillFormat().getSolidFillColor().setColor(Color(255, 215, 0))
    rectangle.getTextFrame().setText("Wheel transition")

    slides.addClone(black_slide)
    slides.addClone(destination_slide)
    for slide_index, spokes in ((1, 1), (3, 8)):
        transition = slides.get_Item(slide_index).getSlideShowTransition()
        transition.setType(TransitionType.Wheel)
        wheel_transition = transition.getValue()
        wheel_transition.setSpokes(spokes)
        transition.setSpeed(TransitionSpeed.Slow)
        transition.setDuration(8000)

    presentation.save("wheel-transitions.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

Nyissa meg a `wheel-transitions.pptx` fájlt a PowerPointban, és indítsa el a diavetítést. Léptessen az 1‑es diáról a 2‑esre, hogy egy óramutató járásával megegyező mozdulat fedje fel az arany téglalapot. Ezután léptessen a 3‑as diáról a 4‑esre, hogy nyolc sugárirányú szektor fedje fel egyszerre ugyanazt a téglalapot.

## **Flythrough irány és ugrás beállítása**

A céldián hívja meg a [setType](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setType)‑t a [TransitionType.Flythrough](https://reference.aspose.com/slides/python-java/aspose.slides/transitiontype/#Flythrough) értékkel, mielőtt a [getValue](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getValue)‑t meghívná a [FlyThroughTransition](https://reference.aspose.com/slides/python-java/aspose.slides/flythroughtransition/) beállításainak eléréséhez. A kiválasztott típus határozza meg, mely beállítások érhetők el. Adjon `In` vagy `Out` értéket a [TransitionInOutDirectionType](https://reference.aspose.com/slides/python-java/aspose.slides/transitioninoutdirectiontype/)‑ból a [setDirection](https://reference.aspose.com/slides/python-java/aspose.slides/flythroughtransition/#setDirection)‑nek, hogy megadja az úticél irányát. Adj `True`‑t a [setBounce](https://reference.aspose.com/slides/python-java/aspose.slides/flythroughtransition/#setBounce)‑hez, hogy a mozgáshoz ugrást (bounce) adjon.

A példa egy téglalappal és egy körrel ellátott diát hoz létre, majd a párt klónozza. Mindkét átmenet a befelé (Inward) irányt használja, és két másodpercig tart. Csak a második rendelkezik ugrással.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType, TransitionInOutDirectionType, TransitionType

presentation = Presentation()
try:
    slides = presentation.getSlides()
    source = slides.get_Item(0)
    destination = slides.addEmptySlide(source.getLayoutSlide())
    source.getShapes().addAutoShape(ShapeType.Rectangle, 50, 100, 240, 150)
    destination.getShapes().addAutoShape(ShapeType.Ellipse, 380, 200, 200, 200)

    slides.addClone(source)
    destination_with_bounce = slides.addClone(destination)

    for slide in (destination, destination_with_bounce):
        transition = slide.getSlideShowTransition()
        transition.setType(TransitionType.Flythrough)
        transition.setDuration(2000)

        flythrough = transition.getValue()
        flythrough.setDirection(TransitionInOutDirectionType.In)
        flythrough.setBounce(slide is destination_with_bounce)

    presentation.save("flythrough.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

Nyissa meg a `flythrough.pptx` fájlt a PowerPointban, és nyomja meg az **F5**‑öt a diavetítés indításához. Léptessen az 1‑es diáról a 2‑esre, hogy megértse a mozgást ugrás nélkül, majd a 3‑as diáról a 4‑esre, hogy meglássa az ugrással. A statikus diaképek csak a nyugalmi alakzatokat mutatják.

![A bal oldalon az ugrás nélküli, jobb oldalon az ugrással rendelkező, befelé irányuló Flythrough átmenet PowerPoint lejátszása.](flythrough-bounce.gif)

## **Fekete átlapolású Fade a Reveal átmenettel**

Állítsa a céldia átmeneti típusát Reveal‑re, majd hívja a [setThroughBlack](https://reference.aspose.com/slides/python-java/aspose.slides/revealtransition/#setThroughBlack)‑t a [RevealTransition](https://reference.aspose.com/slides/python-java/aspose.slides/revealtransition/) beállításain. A példa egy türkiz (teal) forrásdiát és egy korall (coral) céldiát hoz létre, majd mindkettőt klónozza. Minden pár ugyanazt a kétmásodperces Reveal átmenetet használja. Csak a második pár fekete átlapolással jelenik meg.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BackgroundType, FillType, PresetColor, Presentation, SaveFormat, ShapeType
from asposeslides.api import TransitionLeftRightDirectionType, TransitionSpeed, TransitionType


def style_slide(slide, background_color, label):
    slide.getBackground().setType(BackgroundType.OwnBackground)
    fill = slide.getBackground().getFillFormat()
    fill.setFillType(FillType.Solid)
    fill.getSolidFillColor().setPresetColor(background_color)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 160, 180, 400, 130)
    shape.getTextFrame().setText(label)
    portion = shape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0)
    portion.getPortionFormat().setFontHeight(44)


presentation = Presentation()
try:
    source = presentation.getSlides().get_Item(0)
    destination = presentation.getSlides().addClone(source)
    style_slide(source, PresetColor.Teal, "Source")
    style_slide(destination, PresetColor.Coral, "Destination")

    presentation.getSlides().addClone(source)
    cloned_destination = presentation.getSlides().addClone(destination)
    for slide in (destination, cloned_destination):
        transition = slide.getSlideShowTransition()
        transition.setType(TransitionType.Reveal)
        transition.setSpeed(TransitionSpeed.Slow)
        transition.setDuration(2000)

        reveal = transition.getValue()
        reveal.setDirection(TransitionLeftRightDirectionType.Left)
        reveal.setThroughBlack(slide is cloned_destination)

    presentation.save("reveal-transitions.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

Nyissa meg a `reveal-transitions.pptx` fájlt a PowerPointban, és indítsa el a diavetítést. Léptessen az 1‑es diáról a 2‑esre, hogy a türkiz közvetlenül a korallba olvadjon. Ezután léptessen a 3‑as diáról a 4‑esre. A képernyő röviden majdnem feketére sötétedik, mielőtt a korall dia megjelenik. Mindkét dia megtartja eredeti háttérszínét.

Az alábbi sorok félmásodperces időközönként mutatnak képkockákat a PowerPointból. Hasonlítsa össze az egyes sorok középső képkockáját, hogy lássa a hatást.

![PowerPoint lejátszás fekete átlapolás letiltásával (felül) és engedélyezésével (alul). Csak az alsó sor halad át majdnem feketén.](reveal-through-black.png)

## **Haladó diák‑átmenet hozzáadása**

Beállíthatja, mennyi ideig marad egy dia a képernyőn, és hogy egérkattintás vagy időzítő léptesse-e a diavetítést. Az alábbi módszerek szabályozzák ezt a viselkedést:

- [setAdvanceOnClick](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setAdvanceOnClick) lehetővé teszi a felhasználó számára, hogy kattintással lépjen előre.
- [setAdvanceAfter](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setAdvanceAfter) engedélyezi az automatikus léptetést.
- [setAdvanceAfterTime](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setAdvanceAfterTime) adja meg a késleltetést az automatikus léptetés előtt, ezredmásodpercben.

Engedélyezze mind a kattintást, mind az időzített léptetést, hogy a felhasználó kattintással vagy a várakozással léphessen tovább. Ha csak az időzítőt szeretné használni, adjon `False`‑t a [setAdvanceOnClick](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setAdvanceOnClick)‑nek. A késleltetés azt szabályozza, mikor léptet a diavetítés; nem az effektus vizuális időtartamát állítja be.

Ez a példa különböző effektusokat rendel az első három diához, és automatikus léptetést engedélyez 3, 5 és 7 másodperc után. Egérkattintással is léptethetők ezek a diák. Használjon egy `input.pptx` fájlt, amely legalább három diát tartalmaz.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, TransitionType

presentation = Presentation("input.pptx")
try:
    if presentation.getSlides().size() >= 3:
        first_transition = presentation.getSlides().get_Item(0).getSlideShowTransition()
        first_transition.setType(TransitionType.Circle)
        first_transition.setAdvanceOnClick(True)
        first_transition.setAdvanceAfter(True)
        first_transition.setAdvanceAfterTime(3000)

        second_transition = presentation.getSlides().get_Item(1).getSlideShowTransition()
        second_transition.setType(TransitionType.Comb)
        second_transition.setAdvanceOnClick(True)
        second_transition.setAdvanceAfter(True)
        second_transition.setAdvanceAfterTime(5000)

        third_transition = presentation.getSlides().get_Item(2).getSlideShowTransition()
        third_transition.setType(TransitionType.Zoom)
        third_transition.setAdvanceOnClick(True)
        third_transition.setAdvanceAfter(True)
        third_transition.setAdvanceAfterTime(7000)

        presentation.save("advanced-transitions.pptx", SaveFormat.Pptx)
    else:
        print("The input presentation must contain at least three slides.")
finally:
    presentation.dispose()
```

Az időzített léptetés engedélyezett‑e ellenőrzéséhez hívja a [getAdvanceAfter](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getAdvanceAfter)‑t. Egy tárolt késleltetés önmagában nem jelzi, hogy az időzítő aktív.

A következő példa megnyitja a fent mentett fájlt, jelentést készít minden engedélyezett időzítőről, és letiltja az automatikus léptetést azoknál a diákoknál, amelyeknél a késleltetés nagyobb, mint két másodperc. Ezeknek a diáknak engedélyezi az egérkattintást, majd elmenti a frissített beállításokat.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat

presentation = Presentation("advanced-transitions.pptx")
try:
    for slide in presentation.getSlides():
        transition = slide.getSlideShowTransition()

        if transition.getAdvanceAfter():
            print(f"Slide {slide.getSlideNumber()}: advance after {transition.getAdvanceAfterTime()} ms.")

            if transition.getAdvanceAfterTime() > 2000:
                transition.setAdvanceAfter(False)
                transition.setAdvanceOnClick(True)

    presentation.save("adjusted-transitions.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **Az átmeneti idő pontos szabályozása**

Használja a [setDuration](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setDuration)‑t, hogy pontosan megadja egy átmeneti hatás időtartamát ezredmásodpercben. A dia [getSlideShowTransition](https://reference.aspose.com/slides/python-java/aspose.slides/baseslide/#getSlideShowTransition) metódusa ezeket a beállításokat a [SlideShowTransition](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/) objektumon keresztül teszi elérhetővé:

| Módszer | Cél |
| --- | --- |
| [setDuration](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setDuration) | Beállítja maga az átmeneti hatás időtartamát ezredmásodpercben. |
| [setAdvanceAfterTime](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setAdvanceAfterTime) | Beállítja a késleltetést, mielőtt a dia automatikusan tovább lép, ezredmásodpercben. Adjon `True`‑t a [setAdvanceAfter](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setAdvanceAfter)‑nek az időzítő aktiválásához. |
| [setSpeed](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setSpeed) | Kiválaszt egy előre definiált sebességkategóriát a [TransitionSpeed](https://reference.aspose.com/slides/python-java/aspose.slides/transitionspeed/)‑ból: Slow, Medium vagy Fast. Akkor használatos, ha nincs megadva pontos időtartam. |

A [setDuration](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setDuration) csak az átmeneti hatást szabályozza; nem határozza meg, mennyi ideig marad a dia látható. A automatikus léptetés késleltetését külön kell beállítani. Ha nincs kifejezett időtartam megadva, az Aspose.Slides a átmeneti típus és a [getSpeed](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getSpeed) érték alapján számítja ki az effektus időtartamát.


<!-- visual-explanation:slide-transition:start -->
[![Különálló sávok jelzik a 750 ms átmeneti időtartamot és az 5 000 ms automatikus előrelépést.](visual-slide-transition-1f705a740cf6.svg)](visual-slide-transition-1f705a740cf6.svg)

*Az illusztráció minden diához 750 ms Fade átmenetet ad, és külön engedélyezi az 5 000 ms automatikus előrelépést. Az átmeneti idő a hatást szabályozza; az előrelépés azt, mikor kell elhagyni a diát. Ezek a sávok séma beállítások, nem mért egyesített idővonal.*
<!-- visual-explanation:slide-transition:end -->

### **Azonos időtartam alkalmazása minden diára**

Az egységes tempó érdekében alkalmazzon ugyanazt a hatást és pontos időtartamot minden diára. Ez a példa betölti a `input.pptx`‑et, a [TransitionType](https://reference.aspose.com/slides/python-java/aspose.slides/transitiontype/)‑ból a Fade‑t választja, és minden átmenethez 750 ms időtartamot ad. Külön beállítja az automatikus előrelépést 5 000 ms után, letiltja a kattintásos előrelépést, majd elmenti az eredményt PPTX‑ként.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, TransitionType

presentation = Presentation("input.pptx")
try:
    for slide in presentation.getSlides():
        transition = slide.getSlideShowTransition()
        transition.setType(TransitionType.Fade)
        transition.setDuration(750)

        # Állítsa be az automatikus előrehaladást a hatás időtartamától függetlenül.
        transition.setAdvanceAfter(True)
        transition.setAdvanceAfterTime(5000)
        transition.setAdvanceOnClick(False)

    presentation.save("precise-transitions.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

### **Különböző időtartamok beállítása egyedi diákhoz**

Eltérő diák különböző hatásidőket használhatnak. Például rövid átmenetet állíthat be egy címdiához, és hosszabb átmenetet egy szekcióbevezetőhöz. Ez a példa 500 ms‑t ad az első diának és 1 200 ms‑t a másodiknak. Használjon egy `input.pptx` fájlt, amely legalább két diát tartalmaz.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, TransitionType

presentation = Presentation("input.pptx")
try:
    if presentation.getSlides().size() >= 2:
        first_transition = presentation.getSlides().get_Item(0).getSlideShowTransition()
        first_transition.setType(TransitionType.Fade)
        first_transition.setDuration(500)

        second_transition = presentation.getSlides().get_Item(1).getSlideShowTransition()
        second_transition.setType(TransitionType.Push)
        second_transition.setDuration(1200)

        presentation.save("individual-transition-durations.pptx", SaveFormat.Pptx)
    else:
        print("The input presentation must contain at least two slides.")
finally:
    presentation.dispose()
```

### **Az átmenetek összehangolása animált kimenettel**

Amikor [animált GIF](/slides/hu/python-java/convert-powerpoint-to-animated-gif/), [HTML5 prezentáció](/slides/hu/python-java/export-to-html5/) vagy [videó](/slides/hu/python-java/convert-powerpoint-to-video/) készít, állítsa be a pontos átmeneti időtartamokat az exportálás előtt, hogy a kívánt tempóval egyezzenek. Például használjon 600 ms‑es fade‑et a jelenetek között, és külön szabályozza minden dia előrelépési késleltetését, hogy legyen elegendő idő a narrációra vagy a tartalomra.

GIF‑ és videó‑kimenetnél koordinálja a képkockasebességet az effektus időtartamával: 600 ms 30 fps‑nél 18 képkockának felel meg. HTML5‑ben engedélyezze az animált átmeneteket az export beállításaiban. Ellenőrizze az adott exportformátum támogatott effektusait és időzítési opcióit, és tekintse meg az eredményt a szinkronizáció megerősítéséhez.

### **Meglévő átmeneti idő olvasása**

Hívja a [getDuration](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getDuration)‑t az átmenet módosítása előtt, hogy megállapítsa, tárolt-e kifejezett érték. A `-1` érték azt jelenti, hogy nincs explicit időtartam beállítva; egy nem negatív érték a tárolt ezredmásodperces időtartamot adja vissza. A nem beállított érték nem a számított lejátszási idő: az Aspose.Slides a átmeneti típust és a [getSpeed](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getSpeed) értékét használja a hossz meghatározásához. Egy átmeneti típus beállítása inicializálhat egy időtartamot, ezért először vizsgálja meg az eredeti beállításokat.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation

presentation = Presentation("input.pptx")
try:
    for slide in presentation.getSlides():
        transition = slide.getSlideShowTransition()
        duration = transition.getDuration()

        if duration >= 0:
            print(f"Slide {slide.getSlideNumber()}: stored transition duration is {duration} ms.")
        else:
            print(f"Slide {slide.getSlideNumber()}: no explicit duration; timing depends on transition type {transition.getType()} and speed {transition.getSpeed()}.")
finally:
    presentation.dispose()
```

## **Morph átmenet**

A Morph átmenet animálja a tárgyak változását egymást követő diák között. Egy egyszerű Morph hatás létrehozásához klónozzon egy diát, mozgassa vagy átméretezze a tárgyat a klónon, és alkalmazza a Morph átmenetet a második diára. Így az átmenet az eredeti és a módosított állapotú tárgyak között animálja a megfelelő objektumokat.

Az alábbi példa egy szöveges téglalappal ellátott diát hoz létre, klónozza a diát, és a klónon módosítja a téglalap pozícióját és méretét. Ezután a [TransitionType](https://reference.aspose.com/slides/python-java/aspose.slides/transitiontype/) felsorolásból a Morph‑ot választja a második diára. Nyissa meg a mentett fájlt egy olyan prezentációs nézőben, amely támogatja a Morph‑ot, hogy lássa a hatást a diavetítés során.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, TransitionType, ShapeType

presentation = Presentation()
try:
    first_slide = presentation.getSlides().get_Item(0)
    rectangle = first_slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 400, 100)
    rectangle.getTextFrame().setText("Morph transition")

    second_slide = presentation.getSlides().addClone(first_slide)
    moved_rectangle = second_slide.getShapes().get_Item(0)
    moved_rectangle.setX(moved_rectangle.getX() + 100)
    moved_rectangle.setY(moved_rectangle.getY() + 50)
    moved_rectangle.setWidth(moved_rectangle.getWidth() - 200)
    moved_rectangle.setHeight(moved_rectangle.getHeight() - 10)

    second_slide.getSlideShowTransition().setType(TransitionType.Morph)

    presentation.save("morph-transition.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **Morph átmenet típusok**

A [TransitionMorphType](https://reference.aspose.com/slides/python-java/aspose.slides/transitionmorphtype/) felsorolás határozza meg, hogyan párosítja és animálja a Morph a tartalmat:

- [ByObject](https://reference.aspose.com/slides/python-java/aspose.slides/transitionmorphtype/#ByObject) az egyes alakzatot egész objektumként kezeli.
- [ByWord](https://reference.aspose.com/slides/python-java/aspose.slides/transitionmorphtype/#ByWord) a szöveget szavak szerint animálja, ahol lehetséges.
- [ByChar](https://reference.aspose.com/slides/python-java/aspose.slides/transitionmorphtype/#ByChar) a szöveget karakterek szerint animálja, ahol lehetséges.

Használja a [setType](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setType)‑t a Morph kiválasztásához, mielőtt a [getValue](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getValue)‑t meghívná. A visszakapott érték ekkor a [MorphTransition](https://reference.aspose.com/slides/python-java/aspose.slides/morphtransition/) osztály egy példánya, amelynek a [setMorphType](https://reference.aspose.com/slides/python-java/aspose.slides/morphtransition/#setMorphType) metódusa választja ki a párosítási módot.

Ez a példa megnyitja az előző szakaszban létrehozott prezentációt, és a második diát szóalapú Morph animációra konfigurálja.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, TransitionType, TransitionMorphType, MorphTransition

presentation = Presentation("morph-transition.pptx")
try:
    if presentation.getSlides().size() >= 2:
        transition = presentation.getSlides().get_Item(1).getSlideShowTransition()
        transition.setType(TransitionType.Morph)
        transition_value = transition.getValue()

        if isinstance(transition_value, MorphTransition):
            morph_transition = transition_value
            morph_transition.setMorphType(TransitionMorphType.ByWord)
            presentation.save("morph-by-word.pptx", SaveFormat.Pptx)
        else:
            print("Morph transition options are unavailable.")
    else:
        print("The input presentation must contain at least two slides.")
finally:
    presentation.dispose()
```

## **Átmeneti hatások beállítása**

Egyes átmenetek további opciókat tesznek elérhetővé, például irányt vagy azt, hogy a hatás fekete képernyőről indul-e. A rendelkezésre álló opciók az [setType](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setType)‑val kiválasztott átmenettől függnek. Először állítsa be a típust, majd használja a megfelelő osztályt a [getValue](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getValue)‑ból.

Az alábbi példa a `input.pptx` első diájára Cut átmenetet alkalmaz. A [OptionalBlackTransition](https://reference.aspose.com/slides/python-java/aspose.slides/optionalblacktransition/)‑on keresztül hívja a [setFromBlack](https://reference.aspose.com/slides/python-java/aspose.slides/optionalblacktransition/#setFromBlack)‑t, hogy az átmenet fekete képernyőről induljon.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, TransitionType, OptionalBlackTransition

presentation = Presentation("input.pptx")
try:
    transition = presentation.getSlides().get_Item(0).getSlideShowTransition()
    transition.setType(TransitionType.Cut)
    transition_value = transition.getValue()

    if isinstance(transition_value, OptionalBlackTransition):
        cut_transition = transition_value
        cut_transition.setFromBlack(True)
        presentation.save("cut-from-black.pptx", SaveFormat.Pptx)
    else:
        print("Cut transition options are unavailable.")
finally:
    presentation.dispose()
```

## **GYIK**

**Módosíthatom egy diavetítési átmenet lejátszási sebességét?**

Igen. Használja a [setDuration](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setDuration)‑t, ha pontos efektusidőre van szüksége ezredmásodpercben. Ha egy előre definiált [TransitionSpeed](https://reference.aspose.com/slides/python-java/aspose.slides/transitionspeed/) kategória – Slow, Medium vagy Fast – elegendő, és nincs explicit időtartam megadva, használja a [setSpeed](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setSpeed)‑t. Ezek a beállítások az átmeneti hatást irányítják, függetlenül az automatikus előrelépés késleltetésétől.

**Csatolhatok hangot egy átmenethez, és ismételhetem azt?**

Igen. Rendeljen beágyazott hangot a [setSound](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setSound)‑mal, adja meg a StartSound‑t a [TransitionSoundMode](https://reference.aspose.com/slides/python-java/aspose.slides/transitionsoundmode/) felsorolásból a [setSoundMode](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setSoundMode)‑nek, és engedélyezze a [setSoundLoop](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setSoundLoop)‑t `True`‑val. A hang a diavetítés következő hangeseményéig ismétlődik.

**Mi a leggyorsabb módja annak, hogy ugyanazt az átmenetet alkalmazzam minden diához?**

Iteráljon a prezentáció [getSlides](https://reference.aspose.com/slides/python-java/aspose.slides/presentation/#getSlides) gyűjteményén, és minden dia átmenetéhez hívja a [setType](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setType)‑t ugyanazzal az értékkel. Állítson be minden időzítési és effektusbeli opciót ugyanabban a ciklusban, hogy a viselkedés konzisztens legyen a diák között.

**Hogyan ellenőrizhetem, hogy melyik átmenet van jelenleg beállítva egy dián?**

Hívja a [getType](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getType)‑t a dia [getSlideShowTransition](https://reference.aspose.com/slides/python-java/aspose.slides/baseslide/#getSlideShowTransition) eredményén. Ez visszaad egy értéket a [TransitionType](https://reference.aspose.com/slides/python-java/aspose.slides/transitiontype/) felsorolásból; a None_ azt jelenti, hogy nincs átmeneti hatás alkalmazva.