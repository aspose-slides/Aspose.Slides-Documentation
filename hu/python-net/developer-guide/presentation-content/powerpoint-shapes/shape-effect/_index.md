---
title: Alakzateffektusok alkalmazása prezentációkban Python segítségével
linktitle: Alakzat effektus
type: docs
weight: 30
url: /hu/python-net/shape-effect
keywords:
- alakzat effektus
- árnyék effektus
- tükröződés effektus
- ragyogás effektus
- lágy szélek effektus
- effektus formátum
- PowerPoint
- OpenDocument
- prezentáció
- Python
- Aspose.Slides
description: "Alakítsa át PPT, PPTX és ODP fájljait fejlett alakzateffektusokkal az Aspose.Slides for Python segítségével—hozzon létre lenyűgöző, professzionális diákat másodpercek alatt."
---
## **Bevezetés**

Miközben a PowerPointban az effektusok egy alakzat kiemelésére használhatók, különböznek a [kitöltésektől](/slides/hu/python-net/shape-formatting/#gradient-fill) vagy körvonalaiktól. A PowerPoint effektusainak használatával meggyőző tükröződéseket hozhat létre egy alakzaton, eloszthatja az alakzat ragyogását stb.

![Alakzat hatás](shape-effect.png)

A PowerPoint hat hatást kínál, amelyeket alakzatokra lehet alkalmazni. Egy vagy több hatást alkalmazhat egy alakzatra.

Néhány effektuskombináció jobban néz ki, mint mások. Emiatt a PowerPointnek vannak **Preset** (előre beállított) beállításai. A Preset opciók lényegében egy jól kinéző, két vagy több effektusból álló kombináció. Így egy előre beállítást kiválasztva nem kell időt pazarolni a különböző effektusok tesztelésére vagy kombinálására a megfelelő kombináció megtalálásához.

Az Aspose.Slides a [EffectFormat](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/) osztályban olyan tulajdonságokat és metódusokat biztosít, amelyek lehetővé teszik, hogy ugyanazokat az effektusokat alkalmazza a PowerPoint‑prezentációk alakzataira.

## **Árnyékhatás alkalmazása**

Az Aspose.Slides for Python via .NET támogatja a külső és belső árnyékokat alakzatoknál. Testreszabhatja azok színét, irányát, távolságát és elmosódási sugárát, hogy megfeleljen a bemutató tervezésének.

### **Külső árnyék alkalmazása**

Használjon külső árnyékot, hogy egy kártya vagy panel kiemelkedjen a diavetítés háttéréből. Az árnyék a alakzat szélén túl terjed, így a forma a dia fölött emelkedettnek tűnik. Állítsa be a színét, irányát, távolságát és elmosódási sugarát, hogy illeszkedjen a sablon megvilágításához és stílusához.

Ez a Python kód bemutatja, hogyan kell alkalmazni a [külső árnyék effektust](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/outer_shadow_effect/) egy téglalapra:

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

![Árnyékhatás](shadow_effect.png)

#### **Az árnyék irányának vezérlése alakzat forgatásakor**

Alapértelmezés szerint az [OuterShadow.rotate_shadow_with_shape](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/rotate_shadow_with_shape/) `True`, így az árnyék a alakzattal együtt fordul. Ahhoz, hogy a különböző forgatású alakzatok ugyanabból az irányból legyenek megvilágítva, állítsa ezt a tulajdonságot `False`‑ra, és adja meg az árnyékoknak ugyanazt a [irányt](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/direction/).

A példa két nyilat hoz létre szürke árnyékokkal, amelyek 42 ponttal jobbra vannak eltolva (`direction = 0`). Ezután megkettőzi a diát, és mindkét nyilat 90°‑kal óramutató járásával megegyező irányban elforgatja.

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

A második dián a bal nyíl lefelé vet árnyékot, míg a jobb nyíl továbbra is jobbra vet árnyékot. A beállított irány mindkét árnyéknál 0° marad.

![PowerPoint megjelenítés 90° forgatás előtt és után. Mindkét árnyék a jobb oldalról indul. Forgatás után az árnyék a bal nyíl alá kerül, a jobb nyíl mellett marad a jobb oldalon.](arrow-shadow-rotation.png)

### **Belső árnyék alkalmazása**

Sablon vizuális stílusának reprodukciójakor használjon belső árnyékot, hogy a kártya vagy panel süllyedett megjelenést kapjon. A külső árnyék az alakzat kívülére terjed és azt emelkedettnek mutatja, míg a belső árnyék az alakzat szélein belül árnyékol.

Hívja a [enable_inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_inner_shadow_effect/) függvényt, majd konfigurálja a [inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/inner_shadow_effect/) beállítást. Nagyobb elmosódási sugár értékek lágyabb széleket eredményeznek.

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

A belső árnyék eltávolításához hívja meg a [disable_inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_inner_shadow_effect/) függvényt az alakzat effektusformátumán.

### **Előre beállított árnyék alkalmazása, módosítása és eltávolítása**

Hívja a [enable_preset_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_preset_shadow_effect/) függvényt, és állítsa be az árnyék [preset](https://reference.aspose.com/slides/python-net/aspose.slides.effects/presetshadow/preset/) tulajdonságát egy [PresetShadowType](https://reference.aspose.com/slides/python-net/aspose.slides/presetshadowtype/) értékre. A stílusok váltásához módosítsa a presetet ugyanazon az alakzaton. Hívja a [disable_preset_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_preset_shadow_effect/) függvényt az árnyék eltávolításához, miközben a kitöltést és a körvonalat megőrzi.

Ez a példa négy állapotot mutat egymás mellett egy dián. Minden változtatás előtt klónozza a téglalapot, hogy összehasonlíthassa az eredményeket. Mindkét árnyék 10 ponttal van eltolva. A 225° irány az első árnyékot a téglalap fölé és balra helyezi, a 45° a másodikat alulra és jobbra.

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

## **Tükröződés effektus alkalmazása**

A tükröződés effektus alkalmazásához az Aspose.Slides for Python via .NET‑ben hozzáadhat tükörszerű tükröződést alakzatokhoz, beállítva például a távolságot, átlátszóságot és méretet. Ez az effektus fokozza a prezentációk esztétikáját, hiszen az alakzatok kifinomultabb és elegánsabb megjelenést kapnak. Egyszerű kóddal könnyen megvalósítható, így gyorsan alkalmazható több elemre a konzisztens dizájn érdekében.

Ez a Python kód bemutatja, hogyan kell alkalmazni a [tükröződés effektust](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/reflection_effect/) egy alakzatra:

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

![Tükröződés effektus](reflection_effect.png)

## **Ragyogás effektus alkalmazása**

Az Aspose.Slides for Python via .NET‑ben a ragyogás effektus alkalmazásához egy lágy, fénylő aurát adhat az alakzatok köré, beállítva például a színt és a méretet. Ez az effektus segít kiemelni az alakzatokat, és vonzó, szemfelébresztő vizuális elemet ad a prezentációhoz. Minimalista kóddal könnyen megvalósítható, javítva a diák összhatását.

Ez a Python kód bemutatja, hogyan kell alkalmazni a [ragyogás effektust](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/glow_effect/) egy alakzatra:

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

![Ragyogás effektus](glow_effect.png)

## **Lágy szélek effektus alkalmazása**

Az Aspose.Slides for Python via .NET‑ben a lágy szélek effektus alkalmazásához létrehozhat egy sima, elmosódott átmenetet az alakzat szélén. Ez az effektus finomabb és kifinomultabb megjelenést kölcsönöz, ami tökéletes a gyengéd, lágyabb kinézetet igénylő tervekhez. Könnyedén állíthatja a paramétereket, például a sugarat, hogy a kívánt hatást elérje a prezentáció különböző alakzatain.

Ez a Python kód bemutatja, hogyan kell alkalmazni a [lágy széleket](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/soft_edge_effect/) egy alakzatra:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 150)
    shape.effect_format.enable_soft_edge_effect()
    shape.effect_format.soft_edge_effect.radius = 8

    presentation.save("soft_edges_effect.pptx", slides.export.SaveFormat.PPTX)
```

![Lágy szélek effektus](soft_edges_effect.png)

## **Elmosódás effektus alkalmazása**

Használja az alakzat elmosódását a kitöltés és a körvonal lágyításához, miközben az alakzat szerkeszthető marad. Hívja a [set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/) függvényt az alakzat effektusformátumán. A sugár pontban mérhető (1/72 hüvelyk): használjon nemnegatív értéket, a nagyobb értékek erősebb elmosódást eredményeznek. A nulla sugár változatlan megjelenést hagy.

A [grow](https://reference.aspose.com/slides/python-net/aspose.slides.effects/blur/grow/) beállítás szabályozza a hatás látható határait. `False` esetén az elmosódás az eredeti festett határokra, beleértve a körvonalat, van vágva. `True` esetén az elmosódás túlnyúlhat ezeken a határokon. egyik beállítás sem változtatja meg az alakzat pozícióját vagy méreteit.

Az alábbi összehasonlítás ugyanazt a kitöltést, körvonalat és alakzatméreteket használja minden esetben. A felső sor `grow = False`, az alsó sor `grow = True`.

![Eredeti téglalap összehasonlítva 5 és 15 pontos elmosódási sugarakkal, a grow letiltott és engedélyezett állapottal](shape_blur_comparison.png)

Ez a Python példa egy narancssárga téglalapot hoz létre sötétkék körvonallal, alkalmaz egy 5 pontos elmosódást, majd egy újabb [set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/) hívással 15 pontos elmosódásra frissíti. Mindkét elmosódott állapotot menti, majd meghívja a [disable_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_blur_effect/) függvényt és menti az alakzatot elmosódás nélkül.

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

Az alakzat elmosódása egyszerre a kitöltést és a körvonalat érinti. A lágy szélek effektus elhalványítja az alakzat széleit, míg az árnyék elmosódása csak az árnyékot lágyítja. A képtranszformációs effektusok a kép tartalmán működnek; ez a példa közvetlenül az alakzat effektusformátumára alkalmaz elmosódást anélkül, hogy az alakzatot képpé konvertálná.

## **Kitöltés átfedés alkalmazása**

Egy alakzat [fill_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/fill_format/) határozza meg az alap kitöltést. Hívja a [enable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_fill_overlay_effect/) függvényt, hogy második kitöltést adjon hozzá. Használja a [fill_format](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/fill_format/) a [fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/fill_overlay_effect/) esetén, hogy beállítsa az átfedés színét. Az [blend](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/blend/) tulajdonsága egy [FillBlendMode](https://reference.aspose.com/slides/python-net/aspose.slides/fillblendmode/) értéket vesz fel, amely szabályozza, hogyan kombinálódnak a két kitöltés.

A példa az eredeti kék téglalapot megtartja összehasonlításként. Egy másolatra szilárd korall átfedést alkalmaz, majd a következő másolaton csak a blend módot változtatja. Az utolsó másolaton a [disable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_fill_overlay_effect/) eltávolítja az átfedést, hogy megmutassa az alap kitöltést.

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

PowerPointban a `MULTIPLY` sötétíti a kék téglalapot, a `SCREEN` pedig világosítja. Az átfedés eltávolítása után az utolsó téglalap egyezik az eredetivel.

![Négy téglalap a PowerPointban, balról jobbra: eredeti kék, Multiply‑szal sötétítve, Screen‑szel világosítva, és újra kék az átfedés eltávolítása után](fill_overlay_comparison.png)

## **GYIK**

**Alkalmazhatok több effektust ugyanarra az alakzatra?**

Igen, különböző effektusokat, például árnyékot, tükröződést és ragyogást kombinálhat egyetlen alakzaton, hogy dinamikusabb megjelenést érjen el.

**Milyen alakzatokra alkalmazhatok effektusokat?**

Az effektusokat különféle alakzatokra alkalmazhatja, többek között automatikus alakzatokra, diagramokra, táblázatokra, képekre, SmartArt objektumokra, OLE objektumokra és továbbiakra.

**Alkalmazhatok effektusokat csoportosított alakzatokra?**

Igen, csoportosított alakzatokra is alkalmazhat effektusokat. Az effektus az egész csoportra lesz hatással.