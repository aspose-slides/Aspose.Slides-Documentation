---
title: Egyéni animációs viselkedések létrehozása és módosítása Pythonban
linktitle: Egyéni animáció
type: docs
weight: 151
url: /hu/python-net/custom-animation/
keywords:
- egyéni animáció
- animációs viselkedés
- mozgatási útvonal
- PowerPoint
- prezentáció
- Python
- Aspose.Slides
description: "Egyéni animációs viselkedések és szerkeszthető mozgási útvonalak létrehozása, megtekintése és módosítása PowerPoint prezentációkban az Aspose.Slides for Python segítségével .NET-en keresztül."
---
## **Áttekintés**

Az egyéni animációs viselkedések lehetővé teszik egy animációs hatás egyedi műveleteinek vezérlését, például egy szín módosítását, egy alakzat elforgatását vagy egy szerkeszthető mozgási útvonal követését. Ez az útmutató bemutatja, hogyan hozhatók létre és kombinálhatók a viselkedések, hogyan állítható be azok időzítése, hogyan vizsgálhatók és módosíthatók a meglévő animációk, valamint hogyan ellenőrizhető, hogy a tulajdonságaik megmaradnak-e a prezentáció mentése és újranyitása után.

Az előre definiált hatások és kattintási indítók leírását lásd a [Shape Animation](/slides/hu/python-net/shape-animation/) oldalon.

## **Értsd meg az animációs modellt**

Az animáció felépítése: **Timeline → Sequence → Effect → Behaviors**:

- A dia [timeline](https://reference.aspose.com/slides/python-net/aspose.slides/baseslide/timeline/) tartalmazza a fő sorozatot és az interaktív sorozatokat.
- Egy [Sequence](https://reference.aspose.com/slides/python-net/aspose.slides.animation/sequence/) hatásokat tartalmaz, amelyek különböző alakzatokra célozhatnak.
- Egy [Effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/) meghatározza a célt alakzatot, az előre beállított típust, az al-típust és a hatás időzítését.
- Az [Effect.behaviors](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/behaviors/) tartalmazza azokat a műveleteket, amelyek megvalósítják a hatást: színváltoztatás, mozgatás, forgatás, tulajdonság beállítása stb.

## **Egyedi viselkedések létrehozása**

Hívja meg a [Sequence.add_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/sequence/add_effect/) metódust egy hatás létrehozásához, és érje el annak [behaviors](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/behaviors/) gyűjteményét. Egy előre beállított hatás automatikusan feltöltheti ezt a gyűjteményt. Bővítésekor tartsuk meg a műveleteket, vagy használjuk a [clear](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/clear/) metódust, ha szándékosan felül akarjuk őket írni.

A [BehaviorFactory](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/) nyolc viselkedéstípusát hozza létre, amelyeket az alábbiakban illusztrálunk. A mozgás részletesen a [Build a Motion Path](#build-a-motion-path) szakaszban található. Minden létrehozási példa egy teljes program; a későbbi szerkesztési példák megadják, melyik kimeneti fájlt használják.

### **Forgatás**

Használja a [create_rotation_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_rotation_effect/) metódust forgatás létrehozásához. A [by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/by/) relatív szöget ad meg fokban; a [from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/from_/) és a [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/to/) a kezdő és végpontot jelölik.

A példa egy Spin hatással indul, lecseréli annak előre beállított műveleteit egy forgatási viselkedésre, és kétmásodperces időtartamot ad a műveletnek. A 90 fokos relatív szög egy negyedfordulatot jelent a alakzat kiinduló tájolásához képest, így nincs szükség kifejezett kezdőszögre.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 160, 80)

    effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.SPIN, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    rotation = factory.create_rotation_effect()
    rotation.by = 90
    rotation.timing.duration = 2

    effect.behaviors.add(rotation)

    presentation.save("rotation.pptx", slides.export.SaveFormat.PPTX)
```

`rotation.pptx` egy alakzatot és egy forgatási viselkedést tartalmaz. Az alább látható gyűjtemény‑, időzítés‑ és forgatási‑szerkesztési példák ezt a fájlt használják.

### **Méretezés**

Használja a [create_scale_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_scale_effect/) metódust X/Y százalékokkal: a [from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/scaleeffect/from_/) és a [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/scaleeffect/to/) a kezdeti és végső méretet írja le, míg a [by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/scaleeffect/by/) relatív változást ad meg. Itt a 100 az eredeti méretet jelenti.

A példa a két dimenziót 100 %‑ról 125 %‑ra növeli két másodperc alatt. Azonos vízszintes és függőleges százalékok megőrzik az alakzat arányait; eltérő százalékok az egyik dimenziót nagyobbra nyújtják, mint a másikat.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 160, 80)

    effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.GROW_SHRINK, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    scale = factory.create_scale_effect()
    scale.from_ = slides.PointF(100, 100)
    scale.to = slides.PointF(125, 125)
    scale.timing.duration = 2

    effect.behaviors.add(scale)

    presentation.save("scale.pptx", slides.export.SaveFormat.PPTX)
```

### **Szín**

Válassza ki, hogyan interpolál a PowerPoint a [from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/from_/) és a [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/to/) kitöltőszínek között a [ColorEffect.color_space](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/color_space/) beállítással. A [ColorSpace.RGB](https://reference.aspose.com/slides/python-net/aspose.slides.animation/colorspace/) interpolálja a piros, zöld és kék csatornákat. A HSL a színárnyalatot, a telítettséget és a fényességet használja. HSL‑nél a [ColorEffect.direction](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/direction/) a [óra járásával vagy az óramutató járásával ellentétesen](https://reference.aspose.com/slides/python-net/aspose.slides.animation/colordirection/) haladó útvonalat választja a színkeréken. Mindkét irány a kezdő színből a végső szín felé halad, miközben az alakzat helyben marad.

A példa a [create_color_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_color_effect/) metódussal animálja három téglalap kitöltését pirosról kékre. Mindhárom egyszerre indul, és hat másodpercig tart.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    factory = slides.animation.BehaviorFactory()

    settings = [
        ("RGB", slides.animation.ColorSpace.RGB, slides.animation.ColorDirection.CLOCKWISE),
        ("HSL clockwise", slides.animation.ColorSpace.HSL, slides.animation.ColorDirection.CLOCKWISE),
        ("HSL counterclockwise", slides.animation.ColorSpace.HSL, slides.animation.ColorDirection.COUNTER_CLOCKWISE),
    ]

    x = 30
    for label, space, direction in settings:
        shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, x, 190, 210, 120)
        shape.add_text_frame(label)
        shape.fill_format.fill_type = slides.FillType.SOLID
        shape.fill_format.solid_fill_color.color = slides.Color.red

        effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.CHANGE_FILL_COLOR, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.WITH_PREVIOUS)
        effect.behaviors.clear()

        color = factory.create_color_effect()
        color.properties.add(slides.animation.BehaviorProperty.fill_color.value)
        color.from_.color = slides.Color.red
        color.to.color = slides.Color.blue
        color.color_space = space
        color.direction = direction
        color.timing.duration = 6
        effect.behaviors.add(color)

        x += 225

    presentation.save("color-spaces.pptx", slides.export.SaveFormat.PPTX)
```

Nyissa meg a `color-spaces.pptx` fájlt a PowerPointban, és nyomja meg az **F5**‑öt a diavetítés indításához. Figyelje meg a kitöltéseket az átmenet közepén. Az RGB téglalap sötét lila, a óramutató járásával megegyező HSL téglalap zöld, a ellentétesen forgó HSL téglalap pedig élénk magenta színen megy keresztül.

![Három téglalap, amelyek pirosról kékre változnak a PowerPointban sötét lila, zöld és magenta színeken keresztül.](color-spaces.gif)

### **Szűrő**

Használja a [create_filter_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_filter_effect/) metódust egy törlés (wipe) kiválasztásához. A [type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/filtereffect/type/), a [subtype](https://reference.aspose.com/slides/python-net/aspose.slides.animation/filtereffect/subtype/) és a [reveal](https://reference.aspose.com/slides/python-net/aspose.slides.animation/filtereffect/reveal/) határozza meg a szűrőt, az irányt és hogy a forma megjelenjen vagy elrejtődjön.

Ez a példa egy kétmásodperces törlést konfigurál, amely a jobb irányú al-típussal jeleníti meg a formát. A szűrőbeállítások a viselkedés részei az effektuson belül, ezért a preset eredeti műveletei eltávolítása után állítjuk be őket.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 160, 80)

    effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.WIPE, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    filter_behavior = factory.create_filter_effect()
    filter_behavior.type = slides.animation.FilterEffectType.WIPE
    filter_behavior.subtype = slides.animation.FilterEffectSubtype.RIGHT
    filter_behavior.reveal = slides.animation.FilterEffectRevealType.IN
    filter_behavior.timing.duration = 2

    effect.behaviors.add(filter_behavior)

    presentation.save("filter.pptx", slides.export.SaveFormat.PPTX)
```

### **Tulajdonság**

Használja a [create_property_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_property_effect/) metódust az átlátszóság (opacity) animálásához. A [from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/from_/), a [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/to/) és a [by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/by/) karakterláncok a [value_type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/value_type/) és a [calc_mode](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/calc_mode/) alapján kerülnek értelmezésre. Válasszon végpontokat vagy egy relatív eltolást, a három paraméter egyszerre történő beállítása helytelen.

Itt a kiválasztott attribútum az átlátszóság, a numerikus karakterláncok pedig a 25 % átlátszóságról a teljes átlátszóságra történő változást jelentik. A lineáris interpoláció fokozatos változást ír le ezek között az értékek között. Ha ezt a példát egy másik attribútumra adaptálja, válasszon megfelelő értéktípust és végpontiértékeket az adott attribútumhoz.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 160, 80)

    effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.FADE, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    property_behavior = factory.create_property_effect()
    property_behavior.properties.add(slides.animation.BehaviorProperty.style_opacity.value)
    property_behavior.value_type = slides.animation.PropertyValueType.NUMBER
    property_behavior.calc_mode = slides.animation.PropertyCalcModeType.LINEAR
    property_behavior.from_ = "0.25"
    property_behavior.to = "1"
    property_behavior.timing.duration = 2

    effect.behaviors.add(property_behavior)

    presentation.save("property.pptx", slides.export.SaveFormat.PPTX)
```

### **Beállítás**

Használja a [create_set_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_set_effect/) metódust a láthatóság [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/seteffect/to/) értékével történő hozzárendeléséhez. A set viselkedés nem interpolál a végpontok között.

A példa a láthatóság attribútumot választja, és a viselkedés futása során a `visible` karakterláncot rendeli hozzá. A téglalap már látható ebben a minimális prezentációban, így a hozzárendelés önmagában nem biztos, hogy nyilvánvaló vizuális változást eredményez. Ez a művelet hasznos lehet egy nagyobb hatás részeként, amely egyúttal szabályozza, mikor válik a forma rejtetté vagy láthatóvá.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 160, 80)

    effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.APPEAR, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    set_behavior = factory.create_set_effect()
    set_behavior.properties.add(slides.animation.BehaviorProperty.style_visibility.value)
    set_behavior.to = "visible"

    effect.behaviors.add(set_behavior)

    presentation.save("set.pptx", slides.export.SaveFormat.PPTX)
```

### **Parancs**

Használja a [create_command_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_command_effect/) metódust, és állítsa be a [type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/commandeffect/type/), a [command_string](https://reference.aspose.com/slides/python-net/aspose.slides.animation/commandeffect/command_string/) és a [shape_target](https://reference.aspose.com/slides/python-net/aspose.slides.animation/commandeffect/shape_target/) attribútumokat. Helyezzen egy `sample.wav` nevű WAV felvételt a munkakönyvtárba. A példa a [add_audio_frame_embedded](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_audio_frame_embedded/) metódussal ágyazza be, és egy lejátszási parancsot csatol az audio kerethez.

Az audio keret egyszerre a hatás és a parancs célja. Ez összekapcsolja a lejátszási kérelmet a beágyazott felvétellel; egy parancs karakterlánc önmagában nem határozza meg, melyik médiaobjektumot kell vezérelni. A hatást úgy konfiguráljuk, hogy kattintásra induljon a diavetítés során.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    with open("sample.wav", "rb") as audio_stream:
        audio_frame = slide.shapes.add_audio_frame_embedded(100, 100, 40, 40, audio_stream)

    effect = slide.timeline.main_sequence.add_effect(audio_frame, slides.animation.EffectType.MEDIA_PLAY, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    command = factory.create_command_effect()
    command.type = slides.animation.CommandEffectType.CALL
    command.command_string = "play"
    command.shape_target = audio_frame

    effect.behaviors.add(command)

    presentation.save("command.pptx", slides.export.SaveFormat.PPTX)
```

A mentés a `command.pptx` fájlban tárolja a parancsot; a felvételt nem játssza le. A lejátszáshoz olyan diavetítés‑lejátszóra van szükség, amely támogatja a parancsot és a hozzá tartozó média‑célpontot.

## **A viselkedésgyűjtemény kezelése**

A [BehaviorCollection](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/) támogatja az [add](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/add/), [insert](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/insert/), [remove](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/remove/) és a [remove_at](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/remove_at/) metódusokat. Ez a példa megnyitja a `rotation.pptx` fájlt, hozzáad egy méretezést, a forgatás előtt helyezi el, majd eltávolítja a forgatást. Egy objektum eltávolítása és újra‑beszúrása a tárolt pozíciót módosítja anélkül, hogy másolatot hozna létre.

A szerkesztési sorozat a gyűjteményt forgatás–méretezés → méretezés–forgatás → csak méretezés sorrendjévé változtatja. Az indexek az aktuális gyűjteményre vonatkoznak, ezért a törlés a forgatás új indexét használja az átrendezés után. A végső felsorolás megerősíti, hogy melyik viselkedés kerül mentésre.

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation("rotation.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]
    behaviors = effect.behaviors

    factory = slides.animation.BehaviorFactory()
    scale = factory.create_scale_effect()
    scale.to = draw.PointF(125, 125)
    scale.timing.duration = 2

    behaviors.add(scale)
    behaviors.remove(scale)
    behaviors.insert(0, scale)
    behaviors.remove_at(1)

    for behavior in behaviors:
        print(type(behavior).__name__)

    presentation.save("collection-edited.pptx", slides.export.SaveFormat.PPTX)
```

A kimenet `ScaleEffect`: csak a méretezés marad meg. A gyűjtemény sorrendje önmagában nem ütemezi a viselkedéseket egymás után. A gyűjteményt csak akkor törölje, ha az összes műveletet ki akarja cserélni.

## **Viselkedés időzítésének beállítása**

A [Behavior.timing](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behavior/timing/) a [Timing](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/) objektumot teszi elérhetővé, függetlenül a [Effect.timing](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/timing/)-től. Az effektus időzítése az egész hatást ütemezi; a viselkedés időzítése egy adott műveletet ír le benne.

### **Időtartam, késleltetés, ismétlés és gyorsítás beállítása**

Nyissa meg a `rotation.pptx` fájlt, és állítsa be a [duration](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/duration/) és a [trigger_delay_time](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/trigger_delay_time/) értékét másodpercben, majd konfigurálja a [repeat_count](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_count/)-ot. A [accelerate](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/accelerate/) és a [decelerate](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/decelerate/) a teljes időtartam hányadát adják meg; összege legfeljebb 1 legyen.

A bemeneti fájl a forgatási példában létrehozott fájl, ahol az első viselkedés ismert, hogy forgatás. Ez a példa csak ennek a viselkedésnek az időzítését változtatja; a 90 fokos szög érintetlen marad. A szög és az időzítés szétválasztása egyszerűbbé teszi a sebesség módosítását anélkül, hogy újra fel kellene építeni az animációt.

```python
import aspose.slides as slides

with slides.Presentation("rotation.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]

    rotation = effect.behaviors[0]
    rotation.timing.duration = 2
    rotation.timing.trigger_delay_time = 0.5
    rotation.timing.repeat_count = 3
    rotation.timing.accelerate = 0.2
    rotation.timing.decelerate = 0.2

    presentation.save("timing.pptx", slides.export.SaveFormat.PPTX)
```

A viselkedés két másodperces időtartamot, fél másodperces késleltetést és 3‑as ismétlésszámot használ. Az időtartam első és utolsó 20 %-a a gyorsításra és a lassításra van fenntartva.

Egyéb ismétlési szabályok: [repeat_duration](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_duration/), [repeat_until_end_slide](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_until_end_slide/) és [repeat_until_next_click](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_until_next_click/); válasszon egy szabályt, ahelyett, hogy mindet egyszerre engedélyezné. Az [auto_reverse](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/auto_reverse/) a forward áthaladás után visszafelé játssza le az animációt. A gyorsítás és lassítás folytonos változásokra vonatkozik, nem pedig diszkrét hozzárendelésekre vagy parancsokra.

## **Mozgási útvonal létrehozása**

Használja a [create_motion_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_motion_effect/) metódust mozgás létrehozásához. A [from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/from_/), a [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/to/) és a [by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/by/) százalékos koordinátákat vagy eltolásokat ír le. Szerkeszthető útvonalhoz hozzon létre egy [MotionPath](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/)-t, és rendelje hozzá a [MotionEffect.path](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/path/)-hez. A [MotionPath](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/) tárolja az útvonalkommandókat.

A [MotionCommandPathType](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncommandpathtype/) a műveletet választja ki:

| Parancs | Pontok | Jelentés |
| --- | --- | --- |
| MOVE_TO | Egy | A kezdőpozíció beállítása. |
| LINE_TO | Egy | Egy egyenes szegmens mentén mozog a végpontjáig. |
| CURVE_TO | Három | Egy köbös görbe követése két vezérlőponttal és egy végponttal. |
| CLOSE_LOOP | Nincs | Visszatérés a kezdőpozícióba. |
| END | Nincs | Az útvonal befejezése. |

A [MotionPathPointsType](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpathpointstype/) a pontszerkesztési jellemzőket írja le, például a sarok‑ vagy sima pontokat. Nem helyettesíti a parancstípust. Az alábbi görbe példához használjon görbepont‑típust, a egyenes szegmensekhez pedig sarok‑típust.

Az útvonal koordinátái a dia méreteihez vannak normalizálva: a 0.25‑os X‑eltolás a dia szélességének egynegyedét jelenti, nem 0.25 pontot. A pozitív Y lefelé fut. Az abszolút parancsok a koordinátarendszerben adják meg a pozíciókat, a relatív parancsok a jelenlegi pozíciótól számított eltolásokat. Ez különbözik a [origin](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/origin/)-tól, amely az útvonal referenciakeretét választja, és a [path_edit_mode](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/path_edit_mode/)-tól, amely szabályozza, hogyan mozog az útvonal, ha a forma elmozdul.

### **Egyenes útvonal létrehozása**

Hozzon létre egy mozgási viselkedést egy kezdőponttal, egy egyenes szegmenssel és egy befejező paranccsal. A [MotionPath.add](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/add/) a parancstípust, annak pontjait, a ponttípust és a relatív‑koordináta‑jelzőt veszi át.

A kezdőparancs (0, 0)-t állít be, a vonal pedig (0.25, 0)-ban végződik, így az útvonal vízszintes eltolása a dia szélességének egynegyedét teszi ki. A befejező parancsnak nincsenek koordináta‑pontjai. Miután az útvonal hozzá van rendelve, a mozgási viselkedés hozzáadása az effektushoz összekapcsolja ezt az útvonalat a téglalappal.

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 160, 80)

    effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.PATH_RIGHT, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    motion = factory.create_motion_effect()
    motion.origin = slides.animation.MotionOriginType.LAYOUT
    motion.timing.duration = 2

    path = slides.animation.MotionPath()
    path.add(slides.animation.MotionCommandPathType.MOVE_TO, [draw.PointF(0, 0)], slides.animation.MotionPathPointsType.AUTO, False)
    path.add(slides.animation.MotionCommandPathType.LINE_TO, [draw.PointF(0.25, 0)], slides.animation.MotionPathPointsType.CORNER, False)
    path.add(slides.animation.MotionCommandPathType.END, [], slides.animation.MotionPathPointsType.NONE, False)

    motion.path = path
    effect.behaviors.add(motion)

    presentation.save("motion.pptx", slides.export.SaveFormat.PPTX)
```

A `motion.pptx` egy mozgási viselkedést három útvonalkommandóval tartalmaz. Az alábbi fájlszerkesztési példák ezt a struktúrát használják.

### **Abszolút és relatív koordináták összehasonlítása**

Ezek a két útvonal‑objektum ugyanazt az útvonalat írja le. Az abszolút parancs (0.3, 0.1)-ben végződik; a relatív parancs (0.1, 0.1)-et ad a jelenlegi pozícióhoz, (0.2, 0)-hoz.

Mindkét útvonal ugyanazon a helyen kezdődik. Relatív vonal esetén a X és Y eltolásokat hozzáadja a jelenlegi pozícióhoz, hogy megkapja a végpontot; abszolút vonal esetén a végpontot közvetlenül olvassa. A jelző megváltoztatása a koordináták átalakítása nélkül másik útvonalat hozna létre.

```python
import aspose.pydrawing as draw
import aspose.slides as slides

absolute_path = slides.animation.MotionPath()
absolute_path.add(slides.animation.MotionCommandPathType.MOVE_TO, [draw.PointF(0.2, 0)], slides.animation.MotionPathPointsType.AUTO, False)
absolute_path.add(slides.animation.MotionCommandPathType.LINE_TO, [draw.PointF(0.3, 0.1)], slides.animation.MotionPathPointsType.CORNER, False)

relative_path = slides.animation.MotionPath()
relative_path.add(slides.animation.MotionCommandPathType.MOVE_TO, [draw.PointF(0.2, 0)], slides.animation.MotionPathPointsType.AUTO, False)
relative_path.add(slides.animation.MotionCommandPathType.LINE_TO, [draw.PointF(0.1, 0.1)], slides.animation.MotionPathPointsType.CORNER, True)
```

Rendeljen az egyik útvonalat egy mozgási viselkedéshez, hogy prezentációban használja. A végső logikai argumentum a relatív koordinátákat választja az adott parancshoz.


<!-- visual-explanation:custom-animation:start -->
[![Azonos útvonalak 0.2,0‑ból indulnak és 0.3,0.1‑nél érnek véget, akár abszolút végponttal, akár relatív 0.1,0.1 eltolással.](visual-custom-animation-2b5c03cbaedf.svg)](visual-custom-animation-2b5c03cbaedf.svg)

*Mindkét útvonalparancs a (0.3, 0.1)-nél ér véget. Az abszolút parancs ezt a végpontot adja meg; a relatív parancs a (0.1, 0.1) eltolást adja a jelenlegi (0.2, 0) pozícióhoz. A diagramok az útvonalkoordináta‑aritmetikát mutatják, nem a dia pixeljeinek mérését.*
<!-- visual-explanation:custom-animation:end -->

### **Vonal cseréje görbére**

Nyissa meg a `motion.pptx` fájlt, és cserélje le a vonalparancsot egy köbös görbére. Először adja meg a két vezérlőpontot, majd a végpontot.

A kezdőpozíciót a megelőző parancs adja. Az első két pont formálja a görbét, a harmadik pedig a célpont; nem három egymást követő célpontról van szó. A parancstípus, a pontszerkesztési típus és a ponttömb egyidejű frissítése biztosítja, hogy a szegmens összhangban legyen az új geometriával.

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation("motion.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]
    motion = effect.behaviors[0]

    path = motion.path
    path[1].command_type = slides.animation.MotionCommandPathType.CURVE_TO
    path[1].points_type = slides.animation.MotionPathPointsType.CURVE_SMOOTH
    path[1].points = [draw.PointF(0.1, 0), draw.PointF(0.2, 0.1), draw.PointF(0.3, 0.1)]

    presentation.save("curve.pptx", slides.export.SaveFormat.PPTX)
```

A `curve.pptx` útvonalban továbbra is három parancs van; a középső parancs most egy görbét definiál.

## **Mentett útvonal vizsgálata és szerkesztése**

Minden [MotionCmdPath](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/) a [points](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/points/), a [command_type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/command_type/), a [points_type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/points_type/) és az [is_relative](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/is_relative/) tulajdonságokat teszi elérhetővé. Az alábbi példák a `motion.pptx` ismert háromparancsos útvonalát használják. Általános bemenet esetén előbb keresse meg a kívánt hatást, és ellenőrizze a parancstípusokat és a pontszámokat, mielőtt index alapján szerkesztené.

### **Parancsok és koordináták olvasása**

Olvassa be az útvonalat anélkül, hogy módosítaná. Az end és a close-loop parancsok nem igényelnek pontokat, ezért engedélyezze a `None` ponttömböt.

A kimenet minden parancshoz kiírja a relatív‑koordináta‑jelzőt, majd felsorolja a pontjait. Ez lehetővé teszi, hogy a módosítás előtt megkülönböztesse a végpontot az eltolástól. A görbe három pontot listázna, míg a jelenlegi egyenes szegmens csak egy pontot.

```python
import aspose.slides as slides

with slides.Presentation("motion.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]
    motion = effect.behaviors[0]

    for segment in motion.path:
        print(f"{segment.command_type}, relative: {segment.is_relative}")
        if segment.points is not None:
            for point in segment.points:
                print(f"X={point.x}, Y={point.y}")
```

A felsorolás egy kezdőpontot, egy abszolút vonalat (0.25, 0) végponttal és egy end parancsot tartalmaz.

### **Végpont módosítása**

Nyissa meg a `motion.pptx` fájlt, és cserélje le a vonal ponttömbjét, hogy megváltoztassa a végpontját.

A bemeneti fájlban a 0‑s index a kezdőparancs, az 1‑es index a vonal. A vonal egyetlen pontjának cseréje a célpontot módosítja, anélkül, hogy a parancstípust, az időzítést vagy a gyűjteményben betöltött helyét változtatná. Mivel a parancs abszolút koordinátákat használ, az új pár egy pozíciót ad meg, nem egy hozzáadott eltolást.

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation("motion.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]

    motion = effect.behaviors[0]
    motion.path[1].points = [draw.PointF(0.4, 0.1)]

    presentation.save("motion-endpoint.pptx", slides.export.SaveFormat.PPTX)
```

A `motion-endpoint.pptx` fájlban a vonal (0.4, 0.1)-ben végződik; az eredeti fájl változatlan maradt.

### **Szegmens cseréje**

Használja a [insert](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/insert/) és a [remove_at](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/remove_at/) metódusokat a `motion.pptx` vonalának cseréjéhez. Az insert eltolja a régi vonalat a 2‑es indexre.

Ez azt mutatja be, hogy egy parancsobjektumot cserélünk, a meglévő koordináták szerkesztése helyett. Az insertion után a gyűjtemény ideiglenesen a kezdőparancsot, az új vonalat, a régi vonalat és az end parancsot tartalmazza. A 2‑es index eltávolítása a régi vonalat eldobja, és az új útvonal marad.

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation("motion.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]
    motion = effect.behaviors[0]

    path = motion.path
    path.insert(1, slides.animation.MotionCommandPathType.LINE_TO, [draw.PointF(0.2, 0.1)], slides.animation.MotionPathPointsType.CORNER, False)
    path.remove_at(2)

    presentation.save("motion-edited.pptx", slides.export.SaveFormat.PPTX)
```

A mentett útvonal továbbra is három parancsot tartalmaz, az új vonal (0.2, 0.1)-ben végződik, az end parancs marad utolsó.

## **Meglévő viselkedés módosítása és ellenőrzése**

Ha a viselkedés indexe ismeretlen, válassza ki típusa szerint. Ez a példa megnyitja a `rotation.pptx` fájlt, megtalálja a [RotationEffect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/)-et, módosítja a szöget, és a megnyitás után ellenőrzi a mentett értéket.

A típusellenőrzés lehetővé teszi, hogy a ciklus kihagyja a nem forgatás típusú viselkedéseket. A második betöltés a mentett fájlt egy külön prezentációobjektumba olvassa be, így a összehasonlítás a perzisztált adatot ellenőrzi, nem a már memóriában lévő értéket. Ez a példa továbbra is azt feltételezi, hogy a known hatás az első a fő sorozatban; típus szerinti kiválasztás nem biztos, hogy megtalálja a megfelelő hatást egy tetszőleges prezentációban.

```python
import aspose.slides as slides

with slides.Presentation("rotation.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]

    for behavior in effect.behaviors:
        if isinstance(behavior, slides.animation.RotationEffect):
            behavior.by = 180

    presentation.save("rotation-edited.pptx", slides.export.SaveFormat.PPTX)

with slides.Presentation("rotation-edited.pptx") as reopened:
    saved_effect = reopened.slides[0].timeline.main_sequence[0]

    for behavior in saved_effect.behaviors:
        if isinstance(behavior, slides.animation.RotationEffect):
            print(f"Rotation preserved: {abs(behavior.by - 180) < 0.001}")
```

A kimenet: `Rotation preserved: True`. Alkalmazza ugyanezt a típusellenőrző mintát más viselkedésekre is. Teljes megőrzés ellenőrzéséhez hasonlítsa össze a célalakzatot, az effektust, a viselkedéstípusokat és sorrendet, az időzítést, valamint az útvonalparancsokat. Lebegőpontos értékekhez használjon numerikus toleranciát. Ismeretlen animációs elrendezésű prezentáció esetén lásd a [Read Shape Animations](/slides/hu/python-net/shape-animation/#read-shape-animations) szakaszt a fő és interaktív sorozatok bejárásához.

## **Viselkedési sorrend, presetek és lejátszás**

A [BehaviorCollection](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/) sorrendje a hatás műveleteinek tárolt sorrendje. Nem egy lejátszási lista, amelyben minden viselkedés automatikusan megvárja az előzőt. Az időzítés és a körülvevő effektus határozza meg a ütemezést. A viselkedések átfedhetnek, és ugyanazon tulajdonságra vonatkozó műveletek kölcsönhatásba léphetnek az [additive](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behavior/additive/) és [accumulate](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behavior/accumulate/) módon. Ne használja a gyűjtemény újrarendezését kizárólag a „mozgas, majd forgatas” ütemezésére; használjon explicit időzítést vagy külön effektusokat, ahogy a [Shape Animation](/slides/hu/python-net/shape-animation/) leírásában szerepel.

Az effektus [type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/type/) és [subtype](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/subtype/) leírja a presetet. Ezek nem adják meg egy szerkesztett viselkedési fa teljes leírását. Válassza ki a presetet és al‑típust, mielőtt testreszabná a viselkedéseket: a preset módosítása újraépítheti a gyűjteményt, és eldobhatja az egyéni műveleteket. Például egy testreszabott Spin hatás Fade‑re változtatása helyettesítheti a forgatási viselkedést set‑ és filter‑viselkedésekkel. A preset vagy al‑típus módosítása után ellenőrizze újra a gyűjteményt. A preset viselkedéseinek törlése eltávolíthatja olyan láthatósági vagy inicializációs műveleteket, amelyekre a presetnek szüksége van. A példák szándékosan látható alakzatokat használnak, és a viselkedéseket lecserélik; nem építik újra minden preset implementációját.

## **Formátum kompatibilitás**

A megőrzött viselkedési fa önmagában nem garantálja a pontos lejátszást minden néző vagy exportálási renderelő esetén. Ellenőrizze a mentett adatokat és a renderelt kimenetet külön‑külön.

| Formátum vagy kimenet | Mit kell ellenőrizni |
| --- | --- |
| PPTX | Használja elsődleges formátumként a példákhoz. Nyissa meg újból, hogy ellenőrizze a szerkeszthető viselkedési fát, majd tesztelje a lejátszást a kívánt PowerPoint‑verzióban. |
| PPT | A régi bináris reprezentáció eltérhet a PPTX‑től. Végezzen külön mentés‑újra‑nyitás ciklust és lejátszási tesztet; ne következtessen minden egyéni kombináció támogatottságára a sikeres PPTX‑kimenet alapján. |
| PDF, PNG, JPEG és egyéb statikus dia‑képek | Statikus dia‑ábrázolást tartalmaznak, nem lejátszható viselkedési idővonalat vagy garantált végső animációs képkockát. |
| [HTML5](/slides/hu/python-net/export-to-html5/) | Képes lejátszani a támogatott animációkat, ha a forma‑animáció engedélyezve van az exportálási beállításokban. Tesztelje az egyéni kombinációkat a böngészőben. |
| [Animated GIF](/slides/hu/python-net/convert-powerpoint-to-animated-gif/) | Renderelt képkockákat tárol, nem szerkeszthető viselkedéseket vagy kattintás‑indította interakciókat. Ellenőrizze a ténylegesen renderelt mozgást. |
| [Video](/slides/hu/python-net/convert-powerpoint-to-video/) | Rendereli az animációs képkockákat és videóvá kódolja őket. A támogatás a renderelő [supported animations and effects](/slides/hu/python-net/convert-powerpoint-to-video/#supported-animations-and-effects) listájára korlátozódik; parancsok és interaktív események nem válnak szerkeszthető idővonallá. |

## **GYIK**

**Miért tartalmaz a hatás viselkedéseket, mielőtt hozzáadnék valamit?**

Előre definiált hatás létrehozása során létrejöhetnek a mögöttes műveletek. Vizsgálja meg őket, mielőtt eldöntené, hogy kiterjeszti‑e a presetet vagy lecseréli‑e a viselkedéseket.

**Ha egy viselkedést a lista elejére helyezek, először lejátszódik?**

Nem feltétlenül. A gyűjtemény sorrendje nem helyettesíti az időzítést. Ellenőrizze a késleltetéseket, időtartamokat és a ugyanazon tulajdonságon végzett műveletek kölcsönhatásait.

**Miért nincs pontok a end‑parancsnál?**

Ez az útvonal végét jelöli, és nem igényel koordinátákat. Ellenőrizze, hogy a fájlból beolvasott útvonal ponttömbje `None`‑e. 

**Elég egy sikeres körútfeldolgozás a lejátszás megerősítéséhez?**

Nem. A megnyitás csak a ellenőrzött tulajdonságok megmaradását igazolja. A diavetítő‑lejátszót vagy az animált exportot külön kell tesztelni, hogy megbizonyosodjon a vizuális viselkedésről.