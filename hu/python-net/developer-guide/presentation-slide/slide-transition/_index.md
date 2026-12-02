---
title: Diaátmenetek kezelése prezentációkban Python használatával
linktitle: Diaátmenet
type: docs
weight: 90
url: /hu/python-net/slide-transition/
keywords:
- diaátmenet
- diaátmenet hozzáadása
- diaátmenet alkalmazása
- fejlett diaátmenet
- Morph átmenet
- átmenettípus
- átmeneti hatás
- PowerPoint
- OpenDocument
- prezentáció
- Python
- Aspose.Slides
description: "Alkalmazza a diaátmeneteket, állítsa be az automatikus diaelőrehaladást, és testre szabja a Morph és egyéb átmeneti hatásokat az Aspose.Slides for Python via .NET használatával."
---
## **Áttekintés**

A diaátmenetek szabályozzák, hogyan jelennek meg a diák egy diavetítés során. Az Aspose.Slides for Python via .NET segítségével minden diára kiválaszthat egy átmeneti hatást, beállíthatja a haladást egérkattintással vagy időzítővel, és módosíthatja az adott hatáshoz tartozó beállításokat. Ez a cikk Python példákat mutat be az átmenetek alkalmazására, pontos átmeneti időtartamok beállítására, diaidőzítés kezelésére, valamint két dia közötti Morph átmenet létrehozására. A példák azt is bemutatják, hogyan menthetők a beállítások PPTX fájlba.

## **Diaátmenet hozzáadása**

Egy átmenet alkalmazásához töltse be a prezentációt a [Presentation](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/) osztállyal, és érje el a dia [slide_show_transition](https://reference.aspose.com/slides/python-net/aspose.slides/slide/slide_show_transition/) tulajdonságát. Állítsa be a [type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/type/) értékét a [TransitionType](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitiontype/) felsorolás egyik elemére, majd mentse a prezentációt.

Az alábbi példa egy Circle átmenetet alkalmaz az első diára és egy Comb átmenetet a másodjára. Használjon egy `input.pptx` fájlt, amely legalább két diát tartalmaz.

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:
    if len(presentation.slides) >= 2:
        presentation.slides[0].slide_show_transition.type = slides.slideshow.TransitionType.CIRCLE
        presentation.slides[1].slide_show_transition.type = slides.slideshow.TransitionType.COMB

        presentation.save("slide-transitions.pptx", slides.export.SaveFormat.PPTX)
    else:
        print("The input presentation must contain at least two slides.")
```

## **Kerékátmenet**

A [spokes](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/wheeltransition/spokes/) tulajdonság a [WheelTransition](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/wheeltransition/) osztályban szabályozza, hány sugárirányú szektor fedje fel a céldiát. Állítsa a dia [type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/type/) értékét WHEEL-re a [TransitionType](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitiontype/)‑ből, mielőtt a [value](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/value/)‑t a [WheelTransition](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/wheeltransition/)‑ként elérné.

Ez a példa két azonos dia‑párt hoz létre: egy fekete diát, amelyet egy arany téglalapú dia követ. A céldiák 1 és 8 szegmensű kerékértéket használnak, ugyanazzal a [speed](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/speed/)‑vel és 8 000 milliszekundumos explicit [duration](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/duration/)‑val, a különbség könnyen megfigyelhető legyen.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide_width = presentation.slide_size.size.width
    slide_height = presentation.slide_size.size.height

    black_slide = presentation.slides[0]
    black_slide.shapes.clear()
    black_slide.background.type = slides.BackgroundType.OWN_BACKGROUND
    black_slide.background.fill_format.fill_type = slides.FillType.SOLID
    black_slide.background.fill_format.solid_fill_color.preset_color = slides.PresetColor.BLACK

    destination_slide = presentation.slides.add_clone(black_slide)
    rectangle = destination_slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 0, 0, slide_width, slide_height)
    rectangle.fill_format.fill_type = slides.FillType.SOLID
    rectangle.fill_format.solid_fill_color.preset_color = slides.PresetColor.GOLD
    rectangle.text_frame.text = "Wheel transition"

    presentation.slides.add_clone(black_slide)
    presentation.slides.add_clone(destination_slide)

    spoke_counts = [1, 8]
    for i, spoke_count in enumerate(spoke_counts):
        transition = presentation.slides[i * 2 + 1].slide_show_transition
        transition.type = slides.slideshow.TransitionType.WHEEL
        wheel_transition = transition.value
        wheel_transition.spokes = spoke_count
        transition.speed = slides.slideshow.TransitionSpeed.SLOW
        transition.duration = 8000

    presentation.save("wheel-transitions.pptx", slides.export.SaveFormat.PPTX)
```

Nyissa meg a kimeneti prezentációt a PowerPointban, és indítsa el a diavetítést. Haladjon az 1‑es diáról a 2‑esre, majd a 3‑asról a 4‑esre. A PowerPoint lejátszásában az 1‑es szegmens értéke egy óramutató járásával megegyező széllel fed fel; a 8‑as érték nyolc sugárirányú szektorral egyszerre. A tartalom és az időzítés azonos, a különbség csak a felfedési szektorok száma.

## **Átmenet irányának és visszapattanás beállítása**

A céldián állítsa a [type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/type/) értékét a [TransitionType.FLYTHROUGH](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitiontype/)‑re, mielőtt a [value](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/value/)‑t a [FlyThroughTransition](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/flythroughtransition/)‑ként elérné. A kiválasztott típus határozza meg, mely beállítások érhetők el. Állítsa a [direction](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/flythroughtransition/direction/)‑t `IN` vagy `OUT` értékre a [TransitionInOutDirectionType](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitioninoutdirectiontype/)‑ből, a mozgás irányának meghatározásához. Engedélyezze a [has_bounce](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/flythroughtransition/has_bounce/)‑t a visszapattanás hozzáadásához.

A példa egy téglalappal és egy körrel ellátott diát hoz létre, majd klónozza a párt. Mindkét átmenet befelé irányul, és két másodpercig tart. Csak a második rendelkezik visszapattanással.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    source = presentation.slides[0]
    destination = presentation.slides.add_empty_slide(source.layout_slide)
    source.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 50, 100, 240, 150)
    destination.shapes.add_auto_shape(slides.ShapeType.ELLIPSE, 380, 200, 200, 200)

    presentation.slides.add_clone(source)
    destination_with_bounce = presentation.slides.add_clone(destination)

    for slide, has_bounce in ((destination, False), (destination_with_bounce, True)):
        transition = slide.slide_show_transition
        transition.type = slides.slideshow.TransitionType.FLYTHROUGH
        transition.duration = 2000

        flythrough = transition.value
        flythrough.direction = slides.slideshow.TransitionInOutDirectionType.IN
        flythrough.has_bounce = has_bounce

    presentation.save("flythrough.pptx", slides.export.SaveFormat.PPTX)
```

Nyissa meg a `flythrough.pptx` fájlt a PowerPointban, és nyomja meg az **F5**‑öt a diavetítés indításához. Haladjon az 1‑es diáról a 2‑esre, hogy a visszapattanás nélküli mozgást lássa, majd a 3‑asról a 4‑esre a visszapattanással. A statikus diaképek csak a nyugalmi alakzatokat mutatják.

![Az inwards Flythrough átmenet bal oldalon visszapattanás nélkül, jobb oldalon visszapattanással.](flythrough-bounce.gif)

## **Fekete átfedés a Reveal átmenettel**

Állítsa a céldia [type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/type/) értékét Reveal‑re, majd a kapott [RevealTransition](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/revealtransition/) objektumon állítsa be a [through_black](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/revealtransition/through_black/)‑t. A példa egy türkiz forrándiát és egy korall céldiát hoz létre, majd klónozza a párt. Mindkét pár ugyanazt a kétszekundumos Reveal átmenetet használja. Csak a második pár halványít a fekete felé.

```python
import aspose.slides as slides


def style_slide(slide, background_color, label):
    slide.background.type = slides.BackgroundType.OWN_BACKGROUND
    slide.background.fill_format.fill_type = slides.FillType.SOLID
    slide.background.fill_format.solid_fill_color.preset_color = background_color

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 160, 180, 400, 130)
    shape.text_frame.text = label
    shape.text_frame.paragraphs[0].portions[0].portion_format.font_height = 44


with slides.Presentation() as presentation:
    source = presentation.slides[0]
    destination = presentation.slides.add_clone(source)
    style_slide(source, slides.PresetColor.TEAL, "Source")
    style_slide(destination, slides.PresetColor.CORAL, "Destination")
    presentation.slides.add_clone(source)
    presentation.slides.add_clone(destination)

    for index in (1, 3):
        transition = presentation.slides[index].slide_show_transition
        transition.type = slides.slideshow.TransitionType.REVEAL
        transition.speed = slides.slideshow.TransitionSpeed.SLOW
        transition.duration = 2000
        
        reveal = transition.value
        reveal.direction = slides.slideshow.TransitionLeftRightDirectionType.LEFT
        reveal.through_black = index == 3

    presentation.save("reveal-transitions.pptx", slides.export.SaveFormat.PPTX)
```

Nyissa meg a `reveal-transitions.pptx` fájlt a PowerPointban, és indítsa el a diavetítést. Haladjon az 1‑es diáról a 2‑esre, hogy a türkiz közvetlenül a korallba olvadjon. Ezután haladjon a 3‑asról a 4‑esre. A képernyő röviden majdnem fekete lesz, mielőtt a korall dia megjelenik. Mindkét dia megtartja eredeti háttérszínét.

Az alábbi sorok fél másodperces intervallumokban mutatják a PowerPoint képkockáit. Hasonlítsa össze minden sor középső képkockáját a beállítás hatásának megfigyeléséhez.

![PowerPoint lejátszás a through_black letiltásával (felül) és engedélyezésével (alul). Csak az alsó sor halad át a közelfeketébe.](reveal-through-black.png)

## **Speciális diaátmenet hozzáadása**

Beállíthatja, mennyi ideig marad egy dia a képernyőn, és hogy egérkattintás vagy időzítő lépjen-e tovább a diavetítést. Az alábbi tulajdonságok szabályozzák ezt a viselkedést:

- [advance_on_click](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/advance_on_click/) lehetővé teszi a néző számára, hogy egérkattintással lépjen tovább.
- [advance_after](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/advance_after/) engedélyezi az automatikus előrehaladást.
- [advance_after_time](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/advance_after_time/) adja meg az automatikus előrehaladás késleltetését milliszekundumban.

Engedélyezze mind a kattintásos, mind az időzített előrehaladást, hogy a néző vagy kattintással, vagy a timerrel léphessen tovább. Ha csak az időzítőt kívánja használni, állítsa az [advance_on_click](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/advance_on_click/)‑t `False`‑ra. A késleltetés azt szabályozza, mikor lép tovább a diavetítés; nem a vizuális átmenet időtartamát állítja be.

Ez a példa különböző hatásokat rendel az első három diához, és 3, 5 és 7 másodperc után engedélyezi az automatikus előrehaladást. Egérkattintással is elő lehet lépni. Használjon egy `input.pptx` fájlt, amely legalább három diát tartalmaz.

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:
    if len(presentation.slides) >= 3:
        first_transition = presentation.slides[0].slide_show_transition
        first_transition.type = slides.slideshow.TransitionType.CIRCLE
        first_transition.advance_on_click = True
        first_transition.advance_after = True
        first_transition.advance_after_time = 3000

        second_transition = presentation.slides[1].slide_show_transition
        second_transition.type = slides.slideshow.TransitionType.COMB
        second_transition.advance_on_click = True
        second_transition.advance_after = True
        second_transition.advance_after_time = 5000

        third_transition = presentation.slides[2].slide_show_transition
        third_transition.type = slides.slideshow.TransitionType.ZOOM
        third_transition.advance_on_click = True
        third_transition.advance_after = True
        third_transition.advance_after_time = 7000

        presentation.save("advanced-transitions.pptx", slides.export.SaveFormat.PPTX)
    else:
        print("The input presentation must contain at least three slides.")
```

Az időzített előrehaladás engedélyezésének ellenőrzéséhez olvassa a [advance_after](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/advance_after/) értékét. A tárolt késleltetés önmagában nem jelzi, hogy a timer aktív-e.

A következő példa megnyitja az előbb mentett fájlt, jelent minden engedélyezett timert, és letiltja az automatikus előrehaladást azoknál a diákon, amelyek késleltetése több mint két másodperc. Ezeknél a diáknál engedélyezi a kattintást, és elmenti a módosított beállításokat.

```python
import aspose.slides as slides

with slides.Presentation("advanced-transitions.pptx") as presentation:
    for slide in presentation.slides:
        transition = slide.slide_show_transition

        if transition.advance_after:
            print(f"Slide {slide.slide_number}: advance after {transition.advance_after_time} ms.")

            if transition.advance_after_time > 2000:
                transition.advance_after = False
                transition.advance_on_click = True

    presentation.save("adjusted-transitions.pptx", slides.export.SaveFormat.PPTX)
```

## **Az átmenet időzítésének pontos szabályozása**

Használja a [duration](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/duration/)‑t egy átmeneti hatás pontos hosszának meghatározásához milliszekundumban. A dia [slide_show_transition](https://reference.aspose.com/slides/python-net/aspose.slides/slide/slide_show_transition/) tulajdonsága ezeket a beállításokat a [SlideShowTransition](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/) objektumon keresztül teszi elérhetővé:

| Tulajdonság | Leírás |
| --- | --- |
| [duration](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/duration/) | Az átmeneti hatás tényleges időtartama milliszekundumban. |
| [advance_after_time](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/advance_after_time/) | Az időzített előrehaladás késleltetése milliszekundumban. A [advance_after](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/advance_after/) aktiválásával működik a timer. |
| [speed](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/speed/) | Előre definiált sebességkategória kiválasztása a [TransitionSpeed](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitionspeed/)‑ből: SLOW, MEDIUM vagy FAST. Akkor használatos, ha nincs pontos időtartam megadva. |

A [duration](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/duration/) csak az átmeneti hatást szabályozza; nem határozza meg, mennyi ideig marad a dia látható. Az automatikus előrehaladás késleltetését külön kell beállítani. Ha nincs explicit időtartam megadva, az Aspose.Slides az átmenet típusát és a [speed](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/speed/) értékét használja a hatás időtartamának meghatározásához.

<!-- visual-explanation:slide-transition:start -->
[![Különálló sávok mutatják a 750 ms átmeneti időtartamot és az 5 000 ms automatikus előrehaladási beállítást.](visual-slide-transition-1f705a740cf6.svg)](visual-slide-transition-1f705a740cf6.svg)

*A megosztott példa minden diához 750 ms Fade átmenetet ad, és külön engedélyezi az automatikus előrehaladást 5 000 ms‑nél. Az átmeneti időtartam a hatást szabályozza; az előrehaladás azt, mikor hagyjuk el a diát. Ezek a sávok séma beállítások, nem egy mért, összesített idővonal.*
<!-- visual-explanation:slide-transition:end -->

### **Ugyanazon időtartam alkalmazása minden dia**

Az egységes tempó érdekében alkalmazza ugyanazt a hatást és pontos időtartamot minden diához. Ez a példa betölti a `input.pptx` fájlt, a [TransitionType](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitiontype/)‑ból a Fade‑t választja, és minden átmenetnek 750 milliszekundumos időtartamot ad. Külön engedélyezi az automatikus előrehaladást 5 000 milliszekundum után, és letiltja a kattintásos előrehaladást, majd a végeredményt PPTX‑ként menti.

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:
    for slide in presentation.slides:
        transition = slide.slide_show_transition
        transition.type = slides.slideshow.TransitionType.FADE
        transition.duration = 750

        # Állítsa be az automatikus előrehaladást a hatás időtartamától függetlenül.
        transition.advance_after = True
        transition.advance_after_time = 5000
        transition.advance_on_click = False

    presentation.save("precise-transitions.pptx", slides.export.SaveFormat.PPTX)
```

### **Különböző időtartamok beállítása egyedi diákhoz**

Különböző diák eltérő átmeneti időtartamokat használhatnak. Például egy címdiára rövid átmenetet, egy szekcióbevezetőre hosszabbat alkalmazhat. Ez a példa 500 ms‑t állít be az első diára, és 1 200 ms‑t a másodikra. Használjon egy `input.pptx` fájlt, amely legalább két diát tartalmaz.

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:
    if len(presentation.slides) >= 2:
        first_transition = presentation.slides[0].slide_show_transition
        first_transition.type = slides.slideshow.TransitionType.FADE
        first_transition.duration = 500

        second_transition = presentation.slides[1].slide_show_transition
        second_transition.type = slides.slideshow.TransitionType.PUSH
        second_transition.duration = 1200

        presentation.save("individual-transition-durations.pptx", slides.export.SaveFormat.PPTX)
    else:
        print("The input presentation must contain at least two slides.")
```

### **Az átmenetek összehangolása animált kimenettel**

Amikor [animált GIF](/slides/hu/python-net/convert-powerpoint-to-animated-gif/), [HTML5 prezentáció](/slides/hu/python-net/export-to-html5/) vagy [videó](/slides/hu/python-net/convert-powerpoint-to-video/) előállítására készül, állítsa be a pontos átmeneti időtartamokat exportálás előtt, hogy a kívánt tempóval egyezzenek. Például használjon 600 ms‑es halványítást a jelenetek között, és külön szabályozza minden dia előrehaladási késleltetését a narráció vagy a tartalom időtartamához.

GIF‑hez és videóhoz illessze a kimeneti képkocka‑ráta a hatás időtartamához: 600 ms 30 fps‑nél 18 képkockának felel meg. HTML5‑ben engedélyezze az animált átmeneteket az exportálási beállításokban. Ellenőrizze a kiválasztott exportformátum támogatott hatásait és időzítési beállításait, és tekintse meg az eredményt a szinkronizáció megerősítéséhez.

### **Meglévő átmenet időtartamának olvasása**

Olvassa el a [duration](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/duration/)‑t a módosítás előtt, hogy megállapítsa, van-e kifejezett érték tárolva. A `-1` érték azt jelenti, hogy nincs explicit időtartam megadva; egy nemnegatív érték a tárolt időtartamot adja milliszekundumban. A beállítatlan érték nem a lejátszott időtartam: az Aspose.Slides a transition‑type‑t és a [speed](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/speed/)‑t használja a számításhoz. Egy átmenet típusának beállítása inicializálhat egy időtartamot, ezért előbb ellenőrizze az eredeti beállításokat.

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:
    for slide in presentation.slides:
        transition = slide.slide_show_transition
        duration = transition.duration

        if duration >= 0:
            print(f"Slide {slide.slide_number}: stored transition duration is {duration} ms.")
        else:
            print(f"Slide {slide.slide_number}: no explicit duration; timing depends on {transition.type} and {transition.speed}.")
```

## **Morph átmenet**

A Morph átmenet animálja a tárgyak változását egymást követő diákon. Egyszerű Morph effektus létrehozásához klónozzon egy diát, mozdítsa el vagy méretezze át az objektumot a klónon, majd alkalmazza a Morph átmenetet a második diára. Így a megfelelő objektumok animálódnak az eredeti és a módosított állapot között.

Az alábbi példa egy szöveges téglalappal ellátott diát hoz létre, klónozza azt, és a klón téglalapjának helyét és méretét módosítja. Ezután a [TransitionType](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitiontype/)‑ból a Morph‑t választja a második diához. Nyissa meg a mentett fájlt egy Morph‑ot támogató prezentációs nézőben az effektus megtekintéséhez diavetítés közben.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    first_slide = presentation.slides[0]
    rectangle = first_slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 400, 100)
    rectangle.text_frame.text = "Morph transition"

    second_slide = presentation.slides.add_clone(first_slide)
    moved_rectangle = second_slide.shapes[0]
    moved_rectangle.x += 100
    moved_rectangle.y += 50
    moved_rectangle.width -= 200
    moved_rectangle.height -= 10

    second_slide.slide_show_transition.type = slides.slideshow.TransitionType.MORPH

    presentation.save("morph-transition.pptx", slides.export.SaveFormat.PPTX)
```

## **Morph átmenet típusok**

A [TransitionMorphType](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitionmorphtype/) felsorolás szabályozza, hogyan párosítja és animálja a Morph a tartalmat:

- [BY_OBJECT](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitionmorphtype/) minden alakzatot egy egészként kezel.
- [BY_WORD](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitionmorphtype/) a szöveget szavonként animálja, ahol lehetséges.
- [BY_CHAR](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitionmorphtype/) a szöveget karakterenként animálja, ahol lehetséges.

Állítsa a [type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/type/)‑t Morph‑ra, mielőtt a [value](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/value/)‑t elérné. A visszakapott érték a [MorphTransition](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/morphtransition/) objektumot adja, amelynek a [morph_type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/morphtransition/morph_type/) tulajdonsága választja ki a párosítási módot.

Ez a példa megnyitja az előző szekcióban létrehozott prezentációt, és a második diát szó‑alapú Morph animációra állítja be.

```python
import aspose.slides as slides

with slides.Presentation("morph-transition.pptx") as presentation:
    if len(presentation.slides) >= 2:
        transition = presentation.slides[1].slide_show_transition
        transition.type = slides.slideshow.TransitionType.MORPH
        morph_transition = transition.value

        if isinstance(morph_transition, slides.slideshow.MorphTransition):
            morph_transition.morph_type = slides.slideshow.TransitionMorphType.BY_WORD
            presentation.save("morph-by-word.pptx", slides.export.SaveFormat.PPTX)
        else:
            print("Morph transition options are unavailable.")
    else:
        print("The input presentation must contain at least two slides.")
```

## **Átmeneti hatások beállítása**

Néhány átmenet további opciókat tesz elérhetővé, például irányt vagy azt, hogy a hatás fekete képernyőről induljon-e. A rendelkezésre álló opciók a kiválasztott [type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/type/)‑tól függenek. Először állítsa be a típust, majd a megfelelő átmeneti objektumot használja a [value](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/value/)‑ből.

Az alábbi példa egy Cut átmenetet alkalmaz az `input.pptx` első diájára. A [OptionalBlackTransition](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/optionalblacktransition/) [from_black](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/optionalblacktransition/from_black/) tulajdonságának beállításával a transzíció fekete képernyőről indul.

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:
    transition = presentation.slides[0].slide_show_transition
    transition.type = slides.slideshow.TransitionType.CUT
    cut_transition = transition.value

    if isinstance(cut_transition, slides.slideshow.OptionalBlackTransition):
        cut_transition.from_black = True
        presentation.save("cut-from-black.pptx", slides.export.SaveFormat.PPTX)
    else:
        print("Cut transition options are unavailable.")
```

## **GYIK**

**Mikor tudom szabályozni a diaátmenet lejátszási sebességét?**

Igen. Használja a [duration](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/duration/)‑t, ha pontos hatásidőre van szükség milliszekundumban. Használja a [speed](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/speed/)‑t, ha egy előre definiált [TransitionSpeed](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitionspeed/) kategória – SLOW, MEDIUM vagy FAST – elegendő, és nincs explicit időtartam beállítva. Ezek a beállítások az átmeneti hatást szabályozzák az automatikus előrehaladási késleltetéstől függetlenül.

**Csatolhatok hangot egy átmenethez, és lehet-e az ismétlődő?**

Igen. Adjon beágyazott hangot a [sound](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/sound/)‑nek, állítsa a [sound_mode](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/sound_mode/)‑t START_SOUND‑ra a [TransitionSoundMode](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitionsoundmode/) felsorolásból, és engedélyezze a [sound_loop](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/sound_loop/)-t. A hang addig ismétlődik, amíg a következő hangesemény meg nem jelenik a diavetítésben.

**Mi a leggyorsabb módja annak, hogy ugyanazt az átmenetet minden diára alkalmazzam?**

Iteráljon végig a prezentáció [slides](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/slides/) gyűjteményén, és állítsa minden dia átmeneti [type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/type/) értékét ugyanarra az értékre. Az időzítési és hatásbeállításokat ugyanabban a ciklusban adja meg, hogy a viselkedés minden dián konzisztens legyen.

**Hogyan ellenőrizhetem, hogy melyik átmenet van jelenleg beállítva egy dián?**

Olvassa a [type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/type/) tulajdonságot a dia [slide_show_transition](https://reference.aspose.com/slides/python-net/aspose.slides/slide/slide_show_transition/)‑ből. Egy értéket ad vissza a [TransitionType](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitiontype/) felsorolásból; a NONE azt jelenti, hogy nincs átmeneti hatás alkalmazva.