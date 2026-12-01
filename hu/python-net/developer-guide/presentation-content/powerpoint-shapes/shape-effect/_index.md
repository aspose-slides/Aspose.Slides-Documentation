---
title: Alakzateffektusok alkalmazása prezentációkban Python segítségével
linktitle: Alakzateffektus
type: docs
weight: 30
url: /hu/python-net/shape-effect
keywords:
- alakzateffektus
- árnyékhatás
- visszaverődés hatás
- fénylő hatás
- lágy szélek hatás
- effektus formátum
- PowerPoint
- OpenDocument
- prezentáció
- Python
- Aspose.Slides
description: "Alakítsa át PPT, PPTX és ODP fájljait fejlett alakzateffektusokkal az Aspose.Slides for Python segítségével — hozzon létre lenyűgöző, professzionális diákot másodpercek alatt."
---
## **Bevezetés**

Miközben a PowerPoint effektusokat használhatjuk egy alakzat kiemelésére, eltérnek a [kitöltésektől](/slides/hu/python-net/shape-formatting/#gradient-fill) vagy a körvonalaktól. A PowerPoint effektusok segítségével hiteles visszaverődéseket hozhatunk létre egy alakzaton, szórhatjuk a fénylő hatást stb.

![Alakzat effektus](shape-effect.png)

A PowerPoint hat effektust biztosít, amelyeket alakzatokra lehet alkalmazni. Egy vagy több effektust is alkalmazhat egy alakzatra.

Néhány effektuskombináció jobban néz ki, mint mások. Emiatt a PowerPoint a **Preset** (előre beállított) lehetőségeket kínálja. Az előre beállított lehetőségek gyakorlatilag egy jól kinéző kombinációja két vagy több effektusnak. Így egy előre beállított kiválasztásával nem kell időt vesztegetni különböző effektusok tesztelésével vagy kombinálásával egy szép kombináció megtalálásához.

Az Aspose.Slides a [EffectFormat](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/) osztály alatt olyan tulajdonságokat és metódusokat biztosít, amelyek lehetővé teszik, hogy ugyanazokat az effektusokat alkalmazza PowerPoint‑prezentációk alakzataira.

## **Árnyék hatás alkalmazása**

Az Aspose.Slides for Python via .NET külső és belső árnyékot támogat alakzatokhoz. Színüket, irányukat, távolságukat és elmosódási sugarukat testre szabhatja a prezentáció tervezéséhez.

### **Külső árnyék alkalmazása**

Használjon külső árnyékot, hogy egy kártya vagy panel kiemelkedjen a dia háttérből. Az árnyék meghaladja az alakzat szélét, ami azt a benyomást kelti, mintha az alakzat a dia fölött lenne. Állítsa be a színét, irányát, távolságát és elmosódási sugarát, hogy illeszkedjen a sablon megvilágításához és stílusához.

Ez a Python kód bemutatja, hogyan alkalmazhatja a [külső árnyék hatást](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/outer_shadow_effect/) egy téglalapra:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 100)
    shape.effect_format.enable_outer_shadow_effect()
    shape.effect_format.outer_shadow_effect.shadow_color.color = slides.Color.dark_gray
    shape.effect_format.outer_shadow_effect.distance = 10
    shape.effect_format.outer_shadow_effect.direction = 45

    presentation.save("shadow_effect.pptx", slides.export.SaveFormat.PPTX)
```

![Árnyék hatás](shadow_effect.png)

#### **Az árnyék irányának szabályozása alakzat forgatásakor**

Alapértelmezés szerint a [OuterShadow.rotate_shadow_with_shape](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/rotate_shadow_with_shape/) `True`, így az árnyék az alakzattal együtt forog. Ahhoz, hogy a különböző forgatású alakzatok ugyanabból az irányból legyenek megvilágítva, állítsa ezt a tulajdonságot `False`‑ra, és adja meg az árnyékoknak ugyanazt a [irányt](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/direction/).

A példa két nyilat hoz létre szürke árnyékokkal, amelyek 42 ponttal jobbra vannak eltolva (`direction = 0`). Ezután megkettőzi a diát, és mindkét nyilat 90°‑kal óramutató járásával megegyező irányba forgatja.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    before = presentation.slides[0]

    left = before.shapes.add_auto_shape(slides.ShapeType.RIGHT_ARROW, 55, 130, 110, 60)
    left.fill_format.fill_type = slides.FillType.SOLID
    left.fill_format.solid_fill_color.color = slides.Color.steel_blue
    left.line_format.fill_format.fill_type = slides.FillType.NO_FILL

    left.effect_format.enable_outer_shadow_effect()
    shadow = left.effect_format.outer_shadow_effect
    shadow.shadow_color.color = slides.Color.gray
    shadow.direction = 0
    shadow.distance = 42
    shadow.blur_radius = 0
    shadow.rotate_shadow_with_shape = True

    right = before.shapes.add_clone(left)
    right.x = 395
    right.effect_format.outer_shadow_effect.rotate_shadow_with_shape = False

    after = presentation.slides.add_clone(before)
    for arrow in after.shapes:
        arrow.rotation = 90

    presentation.save("arrow_shadows.pptx", slides.export.SaveFormat.PPTX)
```

A második dián a bal nyíl lefelé vet árnyékot, míg a jobb nyíl továbbra is jobbra vet árnyékot. A beállított irány 0° marad mindkét árnyék esetén.

![PowerPoint megjelenítés 90° forgatás előtt és után. Mindkét árnyék jobbra indul. A forgatás után az árnyék a bal nyíl alá kerül, a jobb nyílnál jobbra marad.](arrow-shadow-rotation.png)

### **Belső árnyék alkalmazása**

Sablon vizuális stílusának reprodukálásakor használjon belső árnyékot, hogy a kártya vagy panel mélyedő megjelenést kapjon. A külső árnyék az alakzat külsejéhez nyúlik, és azt kiemelkedőnek mutatja, míg a belső árnyék az élok belsejét árnyékolja.

Hívja meg a [enable_inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_inner_shadow_effect/), majd konfigurálja a [inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/inner_shadow_effect/). A nagyobb elmosódási sugárértékek lágyabb éleket eredményeznek.

Ez a Python példa egy világoskék kártyát hoz létre sötétszürke belső árnyékkal, és PPTX fájlként menti:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 200, 100)
    shape.fill_format.fill_type = slides.FillType.SOLID
    shape.fill_format.solid_fill_color.color = slides.Color.light_blue
    shape.line_format.fill_format.fill_type = slides.FillType.NO_FILL

    shape.effect_format.enable_inner_shadow_effect()
    shadow = shape.effect_format.inner_shadow_effect
    shadow.shadow_color.color = slides.Color.dim_gray
    shadow.direction = 225
    shadow.distance = 7
    shadow.blur_radius = 6

    presentation.save("inner_shadow_effect.pptx", slides.export.SaveFormat.PPTX)
```

![Világoskék téglalap belső árnyékkal](inner_shadow_effect.png)

A belső árnyék eltávolításához hívja meg a [disable_inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_inner_shadow_effect/) metódust az alakzat effektusformátumán.

### **Előre beállított árnyék alkalmazása, módosítása és eltávolítása**

Hívja meg a [enable_preset_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_preset_shadow_effect/) és állítsa be az árnyék [preset](https://reference.aspose.com/slides/python-net/aspose.slides.effects/presetshadow/preset/) tulajdonságát egy [PresetShadowType](https://reference.aspose.com/slides/python-net/aspose.slides/presetshadowtype/) értékre. A stílusok váltásához módosítsa az előre beállított értéket ugyanazon alakzaton. Hívja meg a [disable_preset_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_preset_shadow_effect/) metódust az árnyék eltávolításához, miközben megőrzi a kitöltést és a körvonalat.

Ez a példa négy állapotot mutat egymás mellett egy dián. Minden módosítás előtt klónozza a téglalapot, hogy összehasonlíthassa az eredményeket. Mindkét árnyék 10 ponttal van eltolva. A 225° irány az első árnyékot a téglalap fölé és balra helyezi, a 45° irány a másodikat alulra és jobbra.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    presentation.slide_size.set_size(800, 120, slides.SlideSizeScaleType.DO_NOT_SCALE)
    shapes = presentation.slides[0].shapes

    shape = shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 15, 30, 170, 60)
    shape.fill_format.fill_type = slides.FillType.SOLID
    shape.fill_format.solid_fill_color.color = slides.Color.steel_blue
    shape.line_format.fill_format.fill_type = slides.FillType.SOLID
    shape.line_format.fill_format.solid_fill_color.color = slides.Color.dark_blue
    shape.text_frame.text = "No shadow"
    shape.text_frame.paragraphs[0].paragraph_format.default_portion_format.font_height = 14
    shapes.add_clone(shape)

    shape.x += 200
    shape.effect_format.enable_preset_shadow_effect()
    shadow = shape.effect_format.preset_shadow_effect
    shadow.preset = slides.PresetShadowType.TOP_LEFT_DROP_SHADOW
    shadow.distance = 10
    shadow.direction = 225
    shape.text_frame.text = "TopLeftDropShadow"
    shapes.add_clone(shape)

    shape.x += 200
    shadow.preset = slides.PresetShadowType.BOTTOM_RIGHT_DROP_SHADOW
    shadow.direction = 45
    shape.text_frame.text = "BottomRightDropShadow"
    shapes.add_clone(shape)

    shape.x += 200
    shape.effect_format.disable_preset_shadow_effect()
    shape.text_frame.text = "No shadow"

    presentation.save("preset_shadows.pptx", slides.export.SaveFormat.PPTX)
```

| Eredeti | Első előre beállított | Második előre beállított | Eltávolítás után |
| :---: | :---: | :---: | :---: |
| ![Nincs árnyék](preset_shadow_original.png) | ![Bal felső vetett árnyék](preset_shadow_top_left.png) | ![Jobb alsó vetett árnyék](preset_shadow_bottom_right.png) | ![Nincs árnyék eltávolítás után](preset_shadow_removed.png) |

## **Visszaverődés hatás alkalmazása**

A visszaverődés hatás alkalmazásához az Aspose.Slides for Python via .NET-ben hozzáadhat tükörszerű visszaverődést alakzatokhoz, beállítva a távolságot, átlátszóságot és méretet. Ez a hatás javítja a prezentációk esztétikáját, mivel az alakzatok simább és kifinomultabb megjelenést kapnak. Egyszerű kóddal könnyen megvalósítható, lehetővé téve a gyors alkalmazást több elemre a konzisztens tervezés érdekében.

Ez a Python kód bemutatja, hogyan alkalmazhatja a [visszaverődés hatást](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/reflection_effect/) egy alakzatra:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 100)
    shape.effect_format.enable_reflection_effect()
    shape.effect_format.reflection_effect.rectangle_align = slides.RectangleAlignment.BOTTOM
    shape.effect_format.reflection_effect.direction = 90
    shape.effect_format.reflection_effect.distance = 40
    shape.effect_format.reflection_effect.blur_radius = 2

    presentation.save("reflection_effect.pptx", slides.export.SaveFormat.PPTX)
```

![Visszaverődés hatás](reflection_effect.png)

### **A visszaverődés halványulásának szabályozása**

[start_pos_alpha](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/start_pos_alpha/) és [end_pos_alpha](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/end_pos_alpha/) határozzák meg, **hol** kezdődik és végződik a halványulás, a gradient mentén a távolság százalékaként. [start_reflection_opacity](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/start_reflection_opacity/) és [end_reflection_opacity](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/end_reflection_opacity/) határozzák meg, **milyen átlátszatlan** a visszaverődés ezekben a pozíciókban. Például 0% és 50% pozíciókkal, valamint 80% és 0% átlátszatlansággal a visszaverődés 80% átlátszatlansággal kezd és a gradient közepén teljesen átlátszóvá válik.

[direction](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/direction/) beállítja azt a szöget, amellyel a visszaverődés az alakzattól el van tolva. [fade_direction](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/fade_direction/) beállítja azt a szöget, amely mentén az átlátszatlanság változik. A példa öt visszaverődést helyez el a téglalapok alatt, és méretüket, távolságukat és elmosódásukat azonosnak hagyja.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    presentation.slide_size.set_size(720, 200, slides.SlideSizeScaleType.DO_NOT_SCALE)
    slide = presentation.slides[0]

    settings = [
        (0, 100, 80, 0, 90),
        (50, 100, 80, 0, 90),
        (0, 50, 80, 0, 90),
        (0, 100, 50, 25, 90),
        (0, 100, 80, 0, 0),
    ]

    for i, (start_pos, end_pos, start_opacity, end_opacity, fade_angle) in enumerate(settings):
        x = 16 + 144 * i
        shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, x, 48, 112, 62)
        shape.effect_format.enable_reflection_effect()
        reflection = shape.effect_format.reflection_effect
        reflection.rectangle_align = slides.RectangleAlignment.BOTTOM
        reflection.direction = 90
        reflection.distance = 6
        reflection.scale_horizontal = 100
        reflection.scale_vertical = -100
        reflection.blur_radius = 0
        reflection.start_pos_alpha = start_pos
        reflection.end_pos_alpha = end_pos
        reflection.start_reflection_opacity = start_opacity
        reflection.end_reflection_opacity = end_opacity
        reflection.fade_direction = fade_angle

    presentation.save("reflection_fade.pptx", slides.export.SaveFormat.PPTX)
```

![Öt feliratozott téglalap egy sorban. Az első négy visszaverődés lefelé halványul, az utolsó jobbra halványul.](reflection_fade.png)

- **Alapvonal.** Az átlátszatlanság 80%-ról 0%-ra csökken a visszaverődés teljes magassága alatt.
- **Későbbi kezdés.** A felső fél 80% átlátszatlanságú marad. A halványulás a közepen kezdődik.
- **Korábbi befejezés.** A visszaverődés a középben 0% átlátszatlanságot ér el, az alsó felét átlátszóvá téve.
- **Eltérő átlátszatlanságok.** A halványulás a teljes magasságot lefedi, 50% átlátszatlansággal kezd és 25%-on végződik, így az alsó él látható marad.
- **Vízszintes halványulás.** Hasonlítsa össze az utolsó téglalapot a bal szélen lévő alapvonallal. Mindkét visszaverődés 90°-kal lefelé van eltolva. A halványulási szög 90°‑ról 0°‑ra változtatása a gradientet jobbra fordítja.

## **Fénylő hatás alkalmazása**

A fénylő hatás egy alakzatra történő alkalmazásához az Aspose.Slides for Python via .NET-ben egy puha, ragyogó aurát adhat az alakzat köré, beállítva a színt és a méretet. Ez a hatás segít kiemelni az alakzatokat, és vonzó, szemfelébresztő vizuális elemet ad a prezentációhoz. Minimális kóddal könnyen megvalósítható, és javítja a diáknak az általános megjelenését.

Ez a Python kód bemutatja, hogyan alkalmazhatja a [fénylő hatást](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/glow_effect/) egy alakzatra:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 100)
    shape.effect_format.enable_glow_effect()
    shape.effect_format.glow_effect.color.color = slides.Color.magenta
    shape.effect_format.glow_effect.radius = 15

    presentation.save("glow_effect.pptx", slides.export.SaveFormat.PPTX)
```

![Fénylő hatás](glow_effect.png)

## **Lágy szélek hatás alkalmazása**

A lágy szélek hatás alkalmazásához az Aspose.Slides for Python via .NET-ben egy sima, elmosódott átmenetet hozhat létre az alakzat szélein. Ez a hatás finomabb és kifinomultabb megjelenést ad, ami tökéletes azokhoz a tervekhez, amelyeknek enyhe, lágyabb megjelenésre van szükségük. Könnyen beállíthatja a paramétereket, például a sugarat, hogy elérje a kívánt hatást a különböző alakzatokban.

Ez a Python kód bemutatja, hogyan alkalmazhatja a [lágy széleket](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/soft_edge_effect/) egy alakzatra:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 150)
    shape.effect_format.enable_soft_edge_effect()
    shape.effect_format.soft_edge_effect.radius = 8

    presentation.save("soft_edges_effect.pptx", slides.export.SaveFormat.PPTX)
```

![Lágy szélek hatás](soft_edges_effect.png)

## **Elmosódás hatás alkalmazása**

Használja az alakzat elmosódást a kitöltés és a körvonalak lágyításához, miközben az alakzat szerkeszthető marad. Hívja meg a [set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/) metódust az alakzat effektusformátumán. A sugár pontban (1/72 hüvelyk) mérve: használjon nem negatív értéket, a nagyobb értékek erősebb elmosódást eredményeznek. A nulla sugár változatlan megjelenést hagy.

A [grow](https://reference.aspose.com/slides/python-net/aspose.slides.effects/blur/grow/) beállítás szabályozza a hatás látható határait. `False` esetén az elmosódás az eredeti festett határokra, beleértve a körvonalat, van vágva. `True` esetén az elmosódás túlnyúlhat ezeken a határokon. Egyik beállítás sem változtatja meg az alakzat helyzetét vagy méreteit.

Az alábbi összehasonlításban minden esetben ugyanazt a kitöltést, körvonalat és alakzati méreteket használjuk. A felső sor `grow = False` értéket, az alsó sor `grow = True` értéket használ.

![Eredeti téglalap összehasonlítva 5‑ és 15‑pontos elmosódási sugárokkal, a grow kikapcsolt és bekapcsolt állapotával](shape_blur_comparison.png)

Ez a Python példa egy narancssárga téglalapot hoz létre sötétkék körvonaljal, alkalmaz egy 5‑pontos elmosódást, majd egy újabb [set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/) hívással 15‑pontos elmosódásra frissíti. Mindkét elmosódott állapotot menti, majd a [disable_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_blur_effect/) metódussal eltávolítja az elmosódást és menti az alakzatot elmosódás nélkül.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 80, 160, 100)
    shape.fill_format.fill_type = slides.FillType.SOLID
    shape.fill_format.solid_fill_color.color = slides.Color.orange
    shape.line_format.fill_format.fill_type = slides.FillType.SOLID
    shape.line_format.fill_format.solid_fill_color.color = slides.Color.dark_blue
    shape.line_format.width = 8

    shape.effect_format.set_blur_effect(5, False)
    presentation.save("shape_blur_5.pptx", slides.export.SaveFormat.PPTX)

    shape.effect_format.set_blur_effect(15, True)
    presentation.save("shape_blur_15.pptx", slides.export.SaveFormat.PPTX)

    shape.effect_format.disable_blur_effect()
    presentation.save("shape_blur_removed.pptx", slides.export.SaveFormat.PPTX)
```

Az alakzat elmosódás a kitöltést és a körvonalat együtt érinti. A lágy szélek hatás az alakzat éleit halványítja, míg az árnyék elmosódás csak az árnyékot lágyítja. A képtranszformációs hatások a kép tartalmán működnek; ez a példa közvetlenül az alakzat effektusformátumára alkalmaz elmosódást, anélkül, hogy átalakítaná az alakzatot képpé.

## **Kitöltés átfedés alkalmazása**

Az alakzat [fill_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/fill_format/) határozza meg az alap kitöltést. Hívja meg a [enable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_fill_overlay_effect/) metódust egy második kitöltés hozzáadásához. Használja a [fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/fill_overlay_effect/) [fill_format](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/fill_format/)‑ját az átfedés színének beállításához. A [blend](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/blend/) tulajdonság egy [FillBlendMode](https://reference.aspose.com/slides/python-net/aspose.slides/fillblendmode/) értéket vesz, amely szabályozza, hogyan kombinálódnak a két kitöltés.

A példa a eredeti kék téglalapot megtartja az összehasonlításhoz. Egy másolatra szilárd korall átfedést alkalmaz, majd a következő másolaton csak a keverési módot változtatja. Az utolsó másolaton a [disable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_fill_overlay_effect/) eltávolítja az átfedést, így láthatóvá válik az alap kitöltés.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    shapes = presentation.slides[0].shapes

    original = shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 15, 140, 90)
    original.fill_format.fill_type = slides.FillType.SOLID
    original.fill_format.solid_fill_color.color = slides.Color.from_argb(80, 140, 200)
    original.line_format.fill_format.fill_type = slides.FillType.NO_FILL

    multiply = shapes.add_clone(original)
    multiply.x = 170
    multiply.effect_format.enable_fill_overlay_effect()
    overlay = multiply.effect_format.fill_overlay_effect
    overlay.fill_format.fill_type = slides.FillType.SOLID
    overlay.fill_format.solid_fill_color.color = slides.Color.from_argb(200, 100, 80)
    overlay.blend = slides.FillBlendMode.MULTIPLY

    screen = shapes.add_clone(multiply)
    screen.x = 330
    screen.effect_format.fill_overlay_effect.blend = slides.FillBlendMode.SCREEN

    removed = shapes.add_clone(multiply)
    removed.x = 490
    removed.effect_format.disable_fill_overlay_effect()

    presentation.save("fill_overlay.pptx", slides.export.SaveFormat.PPTX)
```

![Négy téglalap PowerPointban, balról jobbra: eredeti kék, Multiply‑mal sötétített, Screen‑mel világosított, és az átfedés eltávolítása után újra kék](fill_overlay_comparison.png)

## **GYIK**

**Alkalmazhatok több effektust ugyanarra az alakzatra?**

Igen, kombinálhat különböző effektusokat, például árnyékot, visszaverődést és fénylő hatást egyetlen alakzaton, hogy dinamikusabb megjelenést érjen el.

**Milyen alakzatokra alkalmazhatok effektusokat?**

Különféle alakzatokra alkalmazhat effektusokat, többek között automata alakzatokra, diagramokra, táblázatokra, képekre, SmartArt objektumokra, OLE objektumokra és egyéb elemekre.

**Alkalmazhatok effektusokat csoportosított alakzatokra?**

Igen, alkalmazhat effektusokat csoportosított alakzatokra. A hatás az egész csoportra vonatkozik.