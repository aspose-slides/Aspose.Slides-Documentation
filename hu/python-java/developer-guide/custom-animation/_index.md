---
title: Egyéni animációs viselkedések létrehozása és módosítása Pythonban Java-n keresztül
linktitle: Egyéni animáció
type: docs
weight: 151
url: /hu/python-java/custom-animation/
keywords:
- egyéni animáció
- animációs viselkedés
- mozgásútvonal
- PowerPoint
- prezentáció
- Python
- Java
- Aspose.Slides
description: "Egyéni animációs viselkedések és szerkeszthető mozgásútvonalak létrehozása, ellenőrzése és módosítása PowerPoint prezentációkban az Aspose.Slides for Python via Java segítségével."
---
## **Áttekintés**

Az egyéni animációs viselkedések lehetővé teszik, hogy egy animációs effektus egyes műveleteit szabályozza, például egy szín módosítását, egy alakzat forgatását vagy egy szerkeszthető mozgásútvonal követését. Ez az útmutató bemutatja, hogyan hozhat létre és kombinálhat viselkedéseket, hogyan konfigurálhatja azok időzítését, hogyan vizsgálhatja és módosíthatja a meglévő animációkat, és hogyan ellenőrizheti, hogy a tulajdonságaik megmaradnak-e a prezentáció mentése és újranyitása után.

Az előre definiált effektekhez és kattintás aktiválókhoz lásd a [Alakzat animáció](/slides/hu/python-java/shape-animation/).

## **Az animáció modell megértése**

Egy animáció a **Timeline → Sequence → Effect → Behaviors** struktúrában szerveződik:

- A [getTimeline](https://reference.aspose.com/slides/python-java/aspose.slides/baseslide/#getTimeline) metódus visszaadja a dia idővonalát, amely tartalmazza a fő sorozatot és az interaktív sorozatokat.
- A [Sequence](https://reference.aspose.com/slides/python-java/aspose.slides/sequence/) tartalmaz effektusokat, amelyek különböző alakzatokra célozhatnak.
- Az [Effect](https://reference.aspose.com/slides/python-java/aspose.slides/effect/) azonosítja a célalakzatot, az előre beállított sablont, az alttípust és az effektus időzítését.
- A [Effect.getBehaviors](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getBehaviors) által visszaadott gyűjtemény tartalmazza azokat a műveleteket, amelyek megvalósítják az effektust: színváltoztatás, mozgatás, forgatás, tulajdonság beállítása stb.

## **Egyedi viselkedések létrehozása**

A [Sequence.addEffect](https://reference.aspose.com/slides/python-java/aspose.slides/sequence/#addEffect) hívásával hozhat létre egy effektust, és hozzáférhet a [getBehaviors](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getBehaviors) gyűjteményhez. Egy előre beállított sablon automatikusan feltöltheti ezt a gyűjteményt. Továbbfejlesztéskor tartsa meg a műveleteket, vagy használja a [clear](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#clear) metódust, ha szándékosan felül akarja írni őket.

A [BehaviorFactory](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/) nyolc viselkedéstípust hoz létre, amely az alább illusztrált. A mozgás a [Build a Motion Path](#build-a-motion-path) szakaszban van lefedve. Minden kódrészlet tartalmazza az importálásokat és szükség esetén elindítja a JVM-et. A Java pontobjektumok és tömbök a JPype-on keresztül jönnek létre, ahol az API ezt igényli. A későbbi szerkesztési példák jelzik, melyik kimeneti fájlt használják.

### **Forgatás**

Használja a [createRotationEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createRotationEffect) metódust forgatás létrehozásához. A [getBy](https://reference.aspose.com/slides/python-java/aspose.slides/rotationeffect/#getBy) relatív szöget fokban ad meg; a [getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/rotationeffect/#getFrom) és a [getTo](https://reference.aspose.com/slides/python-java/aspose.slides/rotationeffect/#getTo) a végpontokat határozza meg.

A példa egy Spin effektussal kezd, lecseréli annak előre beállított műveleteit egy forgatási viselkedésre, és két másodperces időtartamot ad ennek a műveletnek. A 90 fokos relatív szög egy negyedfordulatot jelent a forma kiinduló tájolásához képest, ezért nincs szükség kifejezett kiinduló szögre.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, EffectSubtype, EffectTriggerType, EffectType, Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80)

    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Spin, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    rotation = factory.createRotationEffect()
    rotation.setBy(90)
    rotation.getTiming().setDuration(2)

    effect.getBehaviors().add(rotation)

    presentation.save("rotation.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

`rotation.pptx` egy alakzatot és egy forgatási viselkedést tartalmaz. Az alábbiakban ez a fájl lesz használva a gyűjtemény, időzítés és forgatás-szerkesztési példákhoz.

### **Méretezés**

Használja a [createScaleEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createScaleEffect) metódust X/Y százalékokkal: a [getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/scaleeffect/#getFrom) és a [getTo](https://reference.aspose.com/slides/python-java/aspose.slides/scaleeffect/#getTo) a kezdő és befejező méretet írja le, míg a [getBy](https://reference.aspose.com/slides/python-java/aspose.slides/scaleeffect/#getBy) egy relatív változást határoz meg. Itt a 100 az eredeti méretet jelenti.

A példa mindkét dimenziót 100 %‑ról 125 %‑ra növeli két másodperc alatt. Az azonos vízszintes és függőleges százalékok megtartják az alakzat arányait; eltérő százalékok nyújtják az egyik dimenziót a másikhoz képest.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, EffectSubtype, EffectTriggerType, EffectType, Presentation, SaveFormat, ShapeType

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80)

    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.GrowShrink, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    scale = factory.createScaleEffect()
    scale.setFrom(Point2DFloat(100, 100))
    scale.setTo(Point2DFloat(125, 125))
    scale.getTiming().setDuration(2)

    effect.getBehaviors().add(scale)

    presentation.save("scale.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

### **Szín**

Válassza ki, hogy a PowerPoint hogyan interpolál a [getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/coloreffect/#getFrom) és a [getTo](https://reference.aspose.com/slides/python-java/aspose.slides/coloreffect/#getTo) kitöltőszínek között a [ColorEffect.setColorSpace](https://reference.aspose.com/slides/python-java/aspose.slides/coloreffect/#setColorSpace) segítségével. A [ColorSpace.RGB](https://reference.aspose.com/slides/python-java/aspose.slides/colorspace/#RGB) a piros, zöld és kék csatornákat interpolálja. A HSL a árnyalatot, telítettséget és fényességet használja. HSL esetén a [ColorEffect.setDirection](https://reference.aspose.com/slides/python-java/aspose.slides/coloreffect/#setDirection) a [clockwise or counterclockwise](https://reference.aspose.com/slides/python-java/aspose.slides/colordirection/) irányt választja az árnyalattérkörön körül. Mindkét irány a kiinduló színből a végső szín felé játszik, miközben az alakzat helyben marad.

A példa a [createColorEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createColorEffect) segítségével animálja három téglalap kitöltését vörösről kékre. Mindhárom egyszerre indul, és hat másodpercig fut.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, BehaviorProperty, ColorDirection, ColorSpace, EffectSubtype, EffectTriggerType, EffectType, FillType, Presentation, SaveFormat, ShapeType

Color = jpype.JClass("java.awt.Color")

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    factory = BehaviorFactory()

    labels = ("RGB", "HSL clockwise", "HSL counterclockwise")
    spaces = (ColorSpace.RGB, ColorSpace.HSL, ColorSpace.HSL)
    directions = (ColorDirection.Clockwise, ColorDirection.Clockwise, ColorDirection.CounterClockwise)

    x = 30
    for label, space, direction in zip(labels, spaces, directions):
        shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, x, 190, 210, 120)
        shape.addTextFrame(label)
        shape.getFillFormat().setFillType(FillType.Solid)
        shape.getFillFormat().getSolidFillColor().setColor(Color.RED)

        effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.ChangeFillColor, EffectSubtype.None_, EffectTriggerType.WithPrevious)
        effect.getBehaviors().clear()

        color = factory.createColorEffect()
        color.getProperties().add(BehaviorProperty.getFillColor().getValue())
        color.getFrom().setColor(Color.RED)
        color.getTo().setColor(Color.BLUE)
        color.setColorSpace(space)
        color.setDirection(direction)
        color.getTiming().setDuration(6)
        effect.getBehaviors().add(color)

        x += 225

    presentation.save("color-spaces.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

Nyissa meg a `color-spaces.pptx` fájlt a PowerPointban, és nyomja meg az **F5**‑öt a diavetítés indításához. Figyelje meg a kitöltéseket az átmenet felére. Az RGB téglalap sötét lila színen megy keresztül, az óramozgató HSL téglalap zölden, a ellentétes óramozgató HSL téglalap pedig élénk magentán.

![Három téglalap, amely pirosból kékre változik PowerPointban, sötét lila, zöld és magenta színeken keresztül.](color-spaces.gif)

### **Szűrő**

Használja a [createFilterEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createFilterEffect) metódust egy letörlés (wipe) kiválasztásához. A [getType](https://reference.aspose.com/slides/python-java/aspose.slides/filtereffect/#getType), a [getSubtype](https://reference.aspose.com/slides/python-java/aspose.slides/filtereffect/#getSubtype) és a [getReveal](https://reference.aspose.com/slides/python-java/aspose.slides/filtereffect/#getReveal) határozza meg a szűrőt, az irányt és azt, hogy a forma megjelenjen‑e vagy elrejtő‑e.

Ez a példa egy kétmásodperces letörlést konfigurál, amely a jobb‑oldali irányú alttípussal jeleníti meg a formát. A szűrőbeállítások a viselkedésen belül vannak, ezért az eredeti műveletek eltávolítása után kerülnek beállításra.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, EffectSubtype, EffectTriggerType, EffectType, FilterEffectRevealType, FilterEffectSubtype, FilterEffectType, Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80)

    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Wipe, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    filter = factory.createFilterEffect()
    filter.setType(FilterEffectType.Wipe)
    filter.setSubtype(FilterEffectSubtype.Right)
    filter.setReveal(FilterEffectRevealType.In)
    filter.getTiming().setDuration(2)

    effect.getBehaviors().add(filter)

    presentation.save("filter.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

### **Tulajdonság**

A [createPropertyEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createPropertyEffect) segítségével animálhatja az átlátszóságot. A [getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getFrom), a [getTo](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getTo) és a [getBy](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getBy) karakterláncok, amelyeket a [getValueType](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getValueType) és a [getCalcMode](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getCalcMode) értelmez. Válasszon végpontokat vagy relatív eltolást, ahelyett, hogy mind a hármat egyszerre állítaná be.

Itt a kiválasztott attribútum az átlátszóság, a numerikus karakterláncok pedig a 25 % átlátszóságról a teljes átlátszóságra változást jelentenek. A lineáris interpoláció fokozatos változást ír le a két érték között. Más attribútumra való átalakításkor válasszon a tulajdonsághoz megfelelő értéktípust és végpontértékeket.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, BehaviorProperty, EffectSubtype, EffectTriggerType, EffectType, Presentation, PropertyCalcModeType, PropertyValueType, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80)

    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Fade, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    property = factory.createPropertyEffect()
    property.getProperties().add(BehaviorProperty.getStyleOpacity().getValue())
    property.setValueType(PropertyValueType.Number)
    property.setCalcMode(PropertyCalcModeType.Linear)
    property.setFrom("0.25")
    property.setTo("1")
    property.getTiming().setDuration(2)

    effect.getBehaviors().add(property)

    presentation.save("property.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

### **Beállítás**

A [createSetEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createSetEffect) segítségével láthatóságot állíthat be a [getTo](https://reference.aspose.com/slides/python-java/aspose.slides/seteffect/#getTo) segítségével. A beállítási viselkedés nem interpolál a végpontok között.

A példa a láthatóság attribútumot választja, és a viselkedés futásakor a `visible` karakterláncot rendeli hozzá. A téglalap már látható ebben a minimális prezentációban, ezért a hozzárendelés önmagában nem feltétlenül eredményez nyilvánvaló vizuális változást. Ez a művelet nagyobb effektus részeként hasznos, amely a forma rejtő‑ vagy látható állapotát is vezérli.

```python
import jpase
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, BehaviorProperty, EffectSubtype, EffectTriggerType, EffectType, Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80)

    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Appear, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    set = factory.createSetEffect()
    set.getProperties().add(BehaviorProperty.getStyleVisibility().getValue())
    set.setTo("visible")

    effect.getBehaviors().add(set)

    presentation.save("set.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

### **Parancs**

Használja a [createCommandEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createCommandEffect) metódust, és konfigurálja a [getType](https://reference.aspose.com/slides/python-java/aspose.slides/commandeffect/#getType), a [getCommandString](https://reference.aspose.com/slides/python-java/aspose.slides/commandeffect/#getCommandString) és a [getShapeTarget](https://reference.aspose.com/slides/python-java/aspose.slides/commandeffect/#getShapeTarget) beállításait. Helyezzen egy `sample.wav` nevű WAV‑felvételt a munkakönyvtárba. Ez a példa beágyazza a [addAudioFrameEmbedded](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addAudioFrameEmbedded) segítségével, és lejátszási parancsot csatol az audio‑kerethez.

Az audio‑keret egyszerre az effektus célpontja és a parancs célpontja. Ez összekapcsolja a lejátszási kérést a beágyazott felvétellel; egy önmagában álló parancssor nem határozza meg, mely médiatárgyat kell vezérelni. Az effektus úgy van konfigurálva, hogy egy kattintáskor induljon a diavetítés során.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from pathlib import Path

from asposeslides.api import BehaviorFactory, CommandEffectType, EffectSubtype, EffectTriggerType, EffectType, Presentation, SaveFormat

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    audio_data = Path("sample.wav").read_bytes()
    audio_bytes = jpype.JArray(jpype.JByte)(audio_data)
    audio = presentation.getAudios().addAudio(audio_bytes)
    audio_frame = slide.getShapes().addAudioFrameEmbedded(100, 100, 40, 40, audio)

    effect = slide.getTimeline().getMainSequence().addEffect(audio_frame, EffectType.MediaPlay, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    command = factory.createCommandEffect()
    command.setType(CommandEffectType.Call)
    command.setCommandString("play")
    command.setShapeTarget(audio_frame)

    effect.getBehaviors().add(command)

    presentation.save("command.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

A mentés a `command.pptx`‑ben tárolja a parancsot; a felvételt nem játssza le. A lejátsáshoz olyan diavetítéssel rendelkező lejátszóra van szükség, amely támogatja a parancsot és a média‑célpontot.

## **A viselkedésgyűjtemény kezelése**

A [BehaviorCollection](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/) támogatja a [add](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#add), [insert](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#insert), [remove](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#remove) és a [removeAt](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#removeAt) metódusokat. Ez a példa megnyitja a `rotation.pptx`‑t, hozzáad egy méretezést, a forgatás előtt helyezi el, majd eltávolítja a forgatást. Azonos objektum eltávolítása és újra beszúrása megváltoztatja a tárolt pozíciót, anélkül, hogy másolatot hozna létre.

A szerkesztések sorozata a gyűjteményt forgatás–méretezés → méretezés–forgatás → csak méretezés formára változtatja. Az indexek a jelenlegi gyűjteményre vonatkoznak, így az eltávolítás a forgatás új indexét használja az újrarendezés után. A végső felsorolás megerősíti, hogy melyik viselkedés lesz mentve.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, Presentation, SaveFormat

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

presentation = Presentation("rotation.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)
    behaviors = effect.getBehaviors()

    factory = BehaviorFactory()
    scale = factory.createScaleEffect()
    scale.setTo(Point2DFloat(125, 125))
    scale.getTiming().setDuration(2)

    behaviors.add(scale)

    behaviors.remove(scale)
    behaviors.insert(0, scale)
    behaviors.removeAt(1)

    for behavior in behaviors:
        print(behavior.getClass().getSimpleName())

    presentation.save("collection-edited.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

A kimenet `ScaleEffect`: csak a méretezés maradt. A gyűjtemény sorrendje önmagában nem ütemezi a viselkedéseket egymás után. A gyűjteményt csak akkor tisztítsa, ha az összes műveletet cserélni akarja.

## **Viselkedés időzítésének beállítása**

A [Behavior.getTiming](https://reference.aspose.com/slides/python-java/aspose.slides/behavior/#getTiming) a [Timing](https://reference.aspose.com/slides/python-java/aspose.slides/timing/)‑t adja vissza, függetlenül az [Effect.getTiming](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getTiming)‑től. Az effektus időzítése ütemezi a körülötte lévő effektust; a viselkedés időzítése egy műveletet ír le benne.

### **Időtartam, késleltetés, ismétlés és gyorsulás beállítása**

Nyissa meg a `rotation.pptx`‑t, és állítsa be a [getDuration](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getDuration) által visszaadott időtartamot, valamint a [getTriggerDelayTime](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getTriggerDelayTime) által visszaadott aktiválási késleltetést másodpercben, majd a [setRepeatCount](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#setRepeatCount) segítségével szabja meg az ismétlésszámot. A [getAccelerate](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getAccelerate) és a [getDecelerate](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getDecelerate) az időtartam tört részei; a összegük legfeljebb 1 legyen.

A bemeneti fájl a forgatás‑példában létrehozott fájl, ahol az első viselkedés ismert forgatás. Ez a példa csak ennek a viselkedésnek az időzítését módosítja; a 90 fokos szög változatlan marad. A szög és az időzítés szétválasztása egyszerűbbé teszi a tempó módosítását anélkül, hogy újra felépítené az animációt.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, RotationEffect, SaveFormat

presentation = Presentation("rotation.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)

    rotation = effect.getBehaviors().get_Item(0)
    rotation.getTiming().setDuration(2)
    rotation.getTiming().setTriggerDelayTime(0.5)
    rotation.getTiming().setRepeatCount(3)
    rotation.getTiming().setAccelerate(0.2)
    rotation.getTiming().setDecelerate(0.2)

    presentation.save("timing.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

A viselkedés kétmásodperces időtartamot, fél másodperces késleltetést és 3‑as ismétlésszámot használ. Az időtartam első és utolsó 20 %-a gyorsulásra és lassulásra van fenntartva.

A többi ismétlési politika a [getRepeatDuration](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getRepeatDuration), a [getRepeatUntilEndSlide](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getRepeatUntilEndSlide) és a [getRepeatUntilNextClick](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getRepeatUntilNextClick); válasszon egyet, ahelyett, hogy mindet egyszerre engedélyezné. A [getAutoReverse](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getAutoReverse) az animációt visszafelé játssza le a előrehaladás után. A gyorsulás és lassulás folytonos változásokra vonatkozik, nem pedig diszkrét hozzárendelésekre vagy parancsokra.

## **Mozgásútvonal létrehozása**

A [createMotionEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createMotionEffect) segítségével hozhat létre mozgást. A [getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getFrom), a [getTo](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getTo) és a [getBy](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getBy) százalékos koordinátákat vagy eltolásokat ír le. Szerkeszthető útvonalhoz hozza létre a [MotionPath](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/)‑t, és rendelje hozzá a [MotionEffect.setPath](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#setPath) segítségével. A [MotionPath](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/) tárolja az útvonalparancsokat.

A [MotionCommandPathType](https://reference.aspose.com/slides/python-java/aspose.slides/motioncommandpathtype/) választja ki a műveletet:

| Parancs | Pontok | Jelentés |
| --- | --- | --- |
| MoveTo | One | Állítsa be a kezdőpozíciót. |
| LineTo | One | Mozogjon egy egyenes szakaszon a végpontjáig. |
| CurveTo | Three | Kövesse a két vezérlőponttal és egy végponttal definiált kúp görbét. |
| CloseLoop | None | Térjen vissza a kezdőpozícióba. |
| End | None | Fejezze be az útvonalat. |

A [MotionPathPointsType](https://reference.aspose.com/slides/python-java/aspose.slides/motionpathpointstype/) leírja a pontszerkesztési jellemzőket, például a sarok‑ vagy sima pontokat. Nem helyettesíti a parancstípust. Használjon görbepont‑típust a lentebb szereplő görbe példa esetén, és sarokpont‑típust a egyenes szegmensekhez.

Az útvonal koordinátái a dia méreteihez vannak normalizálva: a 0.25‑es X‑eltolás a dia szélességének egynegyedét jelenti, nem 0.25 pontot. A pozitív Y lefelé fut. Az abszolút parancsok a koordináta‑rendszerben határozzák meg a pozíciókat; a relatív parancsok az aktuális pozícióhoz képest adnak eltolást. Ez különbözik a [getOrigin](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getOrigin)‑tól, amely az útvonal referenciakeretét választja, és a [getPathEditMode](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getPathEditMode)‑től, amely azt irányítja, hogyan mozog az útvonal, amikor az alakzatot mozgatják.

### **Egyenes útvonal létrehozása**

Hozzon létre egy mozgás‑viselkedést egy kiinduló ponttal, egy egyenes szegmenssel és egy befejező paranccsal. A [MotionPath.add](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/#add) a parancstípust, annak pontjait, a ponttípust és a relatív‑koordináta‑jelzőt várja.

A kiinduló parancs (0, 0)-t állít be, és a vonal (0.25, 0)-ra végződik, így a útvonal a dia szélességének egynegyedével vízszintesen eltolódik. A befejező parancsnak nincsenek koordinátapontjai. Az útvonal hozzárendelése után a mozgás‑viselkedés hozzáadása az effektushoz összeköti a útvonalat a téglalappal.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, EffectSubtype, EffectTriggerType, EffectType, MotionCommandPathType, MotionOriginType, MotionPath, MotionPathPointsType, Presentation, SaveFormat, ShapeType

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80)

    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.PathRight, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    motion = factory.createMotionEffect()
    motion.setOrigin(MotionOriginType.Layout)
    motion.getTiming().setDuration(2)

    path = MotionPath()
    path_points = jpype.JArray(Point2DFloat)([Point2DFloat(0, 0)])
    path.add(MotionCommandPathType.MoveTo, path_points, MotionPathPointsType.Auto, False)
    path_points_2 = jpype.JArray(Point2DFloat)([Point2DFloat(0.25, 0)])
    path.add(MotionCommandPathType.LineTo, path_points_2, MotionPathPointsType.Corner, False)
    path_points_3 = jpype.JArray(Point2DFloat)(0)
    path.add(MotionCommandPathType.End, path_points_3, MotionPathPointsType.None_, False)

    motion.setPath(path)
    effect.getBehaviors().add(motion)

    presentation.save("motion.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

`motion.pptx` egy mozgás‑viselkedést három útvonal‑paranccsal tartalmaz. Az alábbi fájlszerkesztési példák ezt a struktúrát használják.

### **Abszolút és relatív koordináták összehasonlítása**

Ez a két útvonal‑objektum ugyanazt az útvonalat írja le. Az abszolút parancs (0.3, 0.1)-nél ér véget; a relatív parancs (0.1, 0.1)-et ad az aktuális pozícióhoz, ami (0.2, 0)-t eredményez.

Mindkét útvonal ugyanannál a pozíciónál indul. A relatív vonal esetén adja hozzá az X‑ és Y‑eltolást az aktuális pozícióhoz, hogy megkapja a végpontot; az abszolút vonal esetén közvetlenül olvassa a végpontot. A jelző megcserélése a koordináták átalakítása nélkül egy másik útvonalat eredményezne.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import MotionCommandPathType, MotionPath, MotionPathPointsType

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

absolute_path = MotionPath()
path_points = jpype.JArray(Point2DFloat)([Point2DFloat(0.2, 0)])
absolute_path.add(MotionCommandPathType.MoveTo, path_points, MotionPathPointsType.Auto, False)
path_points_2 = jpype.JArray(Point2DFloat)([Point2DFloat(0.3, 0.1)])
absolute_path.add(MotionCommandPathType.LineTo, path_points_2, MotionPathPointsType.Corner, False)

relative_path = MotionPath()
path_points_3 = jpype.JArray(Point2DFloat)([Point2DFloat(0.2, 0)])
relative_path.add(MotionCommandPathType.MoveTo, path_points_3, MotionPathPointsType.Auto, False)
path_points_4 = jpype.JArray(Point2DFloat)([Point2DFloat(0.1, 0.1)])
relative_path.add(MotionCommandPathType.LineTo, path_points_4, MotionPathPointsType.Corner, True)
```

Rendeljen bármelyik útvonalat egy mozgás‑viselkedéshez, hogy prezentációban használja. A végső logikai argumentum a relatív koordinátákat választja a parancshoz.

### **Vonal cseréje görbével**

Nyissa meg a `motion.pptx`‑t, és cserélje le a vonal‑parancsot egy kúp‑görbére. Előbb adja meg a két vezérlőpontot, majd a végpontot.

A kezdőpozíciót az előző parancs adja. Az első két pont formálja a görbét, a harmadik a célpont; ezek nem három egymást követő végpont. A parancstípus, a pontszerkesztési típus és a ponttömb együttes frissítése biztosítja, hogy a szegmens összhangban maradjon az új geometriával.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import MotionCommandPathType, MotionPathPointsType, Presentation, SaveFormat

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

presentation = Presentation("motion.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)
    motion = effect.getBehaviors().get_Item(0)

    path = motion.getPath()
    path.get_Item(1).setCommandType(MotionCommandPathType.CurveTo)
    path.get_Item(1).setPointsType(MotionPathPointsType.CurveSmooth)
    path_points = jpype.JArray(Point2DFloat)([Point2DFloat(0.1, 0), Point2DFloat(0.2, 0.1), Point2DFloat(0.3, 0.1)])
    path.get_Item(1).setPoints(path_points)

    presentation.save("curve.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

A `curve.pptx` útvonalában továbbra is három parancs van; a középső parancs most egy görbét definiál.


<!-- visual-explanation:custom-animation:start -->
[![Orange straight segment ends at .25,0; its blue cubic replacement uses two labelled control points and ends at .3,.1.](visual-custom-animation-b1f00ab59d82.svg)](visual-custom-animation-b1f00ab59d82.svg)

*Az eredeti vonal (0.25, 0)-nél ér véget. A kék kúp‑cseréje két jelölt vezérlőpontot (0.1, 0) és (0.2, 0.1) használ, majd (0.3, 0.1)-nél fejeződik be. Az előző parancs biztosítja a kezdést; a vezérlőpontok nem egymást követő célpontok.*
<!-- visual-explanation:custom-animation:end -->

## **Mentett útvonal vizsgálata és szerkesztése**

Minden [MotionCmdPath](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/) a [getPoints](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/#getPoints), a [getCommandType](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/#getCommandType), a [getPointsType](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/#getPointsType) és az [isRelative](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/#isRelative) metódusokat teszi elérhetővé. Az alábbi példák a `motion.pptx`‑ben lévő, három parancsból álló ismert útvonalat használják. Általános bemenet esetén először keresse meg a kívánt effektust, és ellenőrizze a parancstípusokat és pontszámokat a szerkesztés előtt.

### **Parancsok és koordináták olvasása**

Olvassa be az útvonalat módosítás nélkül. Az end és close‑loop parancsok nem igényelnek pontokat, ezért engedje meg a null‑ponttömböt.

A kimenet minden numerikus parancstípust párosít a relatív‑koordináta‑jelzővel, mielőtt felsorolja a pontokat. Ez lehetővé teszi, hogy a végpontot az eltolástól megkülönböztesse a módosítás előtt. Egy görbe három pontot listáz, míg ebben a fájlban a egyenes vonal csak egyet.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation

presentation = Presentation("motion.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)
    motion = effect.getBehaviors().get_Item(0)

    path = motion.getPath()
    for segment in path:
        print(f"{segment.getCommandType()}, relative: {segment.isRelative()}")
        if segment.getPoints() is not None:
            for point in segment.getPoints():
                print(f"X={point.x}, Y={point.y}")
finally:
    presentation.dispose()
```

A felsorolás egy kiinduló pontot, egy abszolút vonalat (0.25, 0) és egy befejező parancsot tartalmaz.

### **Végpont módosítása**

Nyissa meg a `motion.pptx`‑t, és cserélje le a vonal ponttömbjét, hogy elmozdítsa a végpontját.

A bemeneti fájlban a 0‑s index a kiinduló parancs, az 1‑es index a vonal. A vonal egyetlen pontjának cseréje megváltoztatja a célpontot anélkül, hogy a parancstípust, az időzítést vagy a gyűjteményben betöltött helyét módosítaná. Mivel a parancs abszolút koordinátákat használ, az új pár egy pozíciót határoz meg, nem egy hozzáadott eltolást.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

presentation = Presentation("motion.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)

    motion = effect.getBehaviors().get_Item(0)
    path_points = jpype.JArray(Point2DFloat)([Point2DFloat(0.4, 0.1)])
    motion.getPath().get_Item(1).setPoints(path_points)

    presentation.save("motion-endpoint.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

A `motion-endpoint.pptx`‑ben a vonal (0.4, 0.1)-nél ér véget; az eredeti fájl változatlan.

### **Szegmens cseréje**

Használja a [insert](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/#insert) és a [removeAt](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/#removeAt) metódusokat a `motion.pptx`‑ben lévő vonal cseréjéhez. Az insert eltolja a régi vonalat a 2‑es indexre.

Ez demonstrálja egy parancsobjektum cseréjét a meglévő koordináták szerkesztése helyett. Az insert után a gyűjtemény ideiglenesen tartalmazza a kiinduló parancsot, az új vonalat, a régi vonalat és a befejező parancsot. A 2‑es index eltávolítása eldobja a régi vonalat, és a új útvonal helyben marad.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import MotionCommandPathType, MotionPathPointsType, Presentation, SaveFormat

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

presentation = Presentation("motion.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)
    motion = effect.getBehaviors().get_Item(0)

    path = motion.getPath()
    path_points = jpype.JArray(Point2DFloat)([Point2DFloat(0.2, 0.1)])
    path.insert(1, MotionCommandPathType.LineTo, path_points, MotionPathPointsType.Corner, False)
    path.removeAt(2)

    presentation.save("motion-edited.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

A mentett útvonal továbbra is három parancsból áll, az új vonal (0.2, 0.1)-nél végződik, a befejező parancs pedig az utolsó.

## **Meglévő viselkedés módosítása és ellenőrzése**

Ha a viselkedés indexe nem ismert, válassza ki típus szerint. Ez a példa megnyitja a `rotation.pptx`‑t, megtalálja a [RotationEffect](https://reference.aspose.com/slides/python-java/aspose.slides/rotationeffect/)‑et, megváltoztatja a szöget, és a megnyitás után ellenőrzi a mentett értéket.

A típusellenőrzés lehetővé teszi, hogy a ciklus kihagyja a nem forgatási viselkedéseket. A második betöltés a mentett fájlt egy külön prezentációobjektumba olvassa be, így az összehasonlítás a megmaradt adatot ellenőrzi, nem a memóriában még lévő értéket. A példa továbbra is feltételezi, hogy a ismert effektus az első a fő sorozatban; típus szerinti kiválasztás nem lokálja a helyes effektust egy tetszőleges prezentációban.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, RotationEffect, SaveFormat

presentation = Presentation("rotation.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)

    for behavior in effect.getBehaviors():
        if isinstance(behavior, RotationEffect):
            rotation = behavior
            rotation.setBy(180)

    presentation.save("rotation-edited.pptx", SaveFormat.Pptx)

    reopened = Presentation("rotation-edited.pptx")
    try:
        saved_effect = reopened.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)

        for behavior in saved_effect.getBehaviors():
            if isinstance(behavior, RotationEffect):
                rotation = behavior
                print(f"Rotation preserved: {abs(rotation.getBy() - 180) < 0.001}")
    finally:
        reopened.dispose()
finally:
    presentation.dispose()
```

A kimenet `Rotation preserved: True`. Alkalmazza ugyanezt a típusellenőrzési mintát más viselkedésekre is. A teljes megőrzés ellenőrzéséhez hasonlítsa össze a célalakzatot, az effektust, a viselkedéstípusokat és sorrendet, az időzítést, valamint az útvonal‑parancsokat. Használjon numerikus toleranciát a lebegőpontos értékekhez. Ismeretlen animációs elrendezésű prezentációk esetén lásd a [Read Shape Animations](/slides/hu/python-java/shape-animation/#read-shape-animations) cikket a fő és interaktív sorozatok bejárásához.

## **Viselkedés sorrend, előre beállított sablonok és lejátszás**

A [BehaviorCollection](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/) sorrendje az effektus műveleteinek tárolt sorrendje. Nem egy lejátszási lista, ahol minden viselkedés automatikusan megvárja az előzőt. Az időzítés és a körülötte lévő effektus határozza meg az ütemezést. A viselkedések átfedhetnek, és a ugyanazon tulajdonságon végzett műveletek kölcsönhatásba léphetnek a [getAdditive](https://reference.aspose.com/slides/python-java/aspose.slides/behavior/#getAdditive) és a [getAccumulate](https://reference.aspose.com/slides/python-java/aspose.slides/behavior/#getAccumulate) segítségével. Ne használja csak a gyűjtemény átrendezését a „mozgatás, majd forgatás” ütemezésére; használjon explicit időzítést vagy külön effektusokat, ahogy a [Shape Animation](/slides/hu/python-java/shape-animation/) írja.

Az effektus [getType](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getType) és [getSubtype](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getSubtype) leírja az előre beállított sablont. Ezek nem adják meg egy szerkesztett viselkedésfa teljes leírását. Válassza ki a sablont és az alttípust, mielőtt testreszabná a viselkedéseket: a sablon módosítása újraépítheti a gyűjteményt és eldobhatja az egyéni műveleteket. Például egy testreszabott Spin‑effektust Fade‑re változtatni lecserélheti a forgatási viselkedést set‑ és filter‑viselkedésekkel. Ellenőrizze a gyűjteményt újra a sablon vagy alttípus módosítása után. A preset viselkedéseinek törlése eltávolíthat olyan láthatósági vagy inicializációs műveleteket, amelyek a sablonhoz szükségesek. A példák szándékosan látható alakzatokat használnak, és a viselkedéseket cserélik; nem rekonstruálják minden sablon teljes implementációját.

## **Formátum kompatibilitás**

Egy megőrzött viselkedésfa nem garantálja az azonos lejátszást minden megjelenítőben vagy export‑renderelőben. Ellenőrizze a mentett adatokat és a renderelt kimenetet külön‑külön.

| Formátum vagy kimenet | Mit kell ellenőrizni |
| --- | --- |
| PPTX | Használja elsődleges formátumként a példákhoz. Nyissa meg újra a szerkeszthető viselkedésfát ellenőrizve, majd tesztelje a lejátszást a kívánt PowerPoint‑verzióban. |
| PPT | Az örökölt bináris reprezentáció eltérhet a PPTX‑től. Tesztelje egy külön mentés‑újra‑megnyitás ciklust és a lejátszást; ne feltételezze, hogy minden egyéni kombináció támogatott a sikeres PPTX‑kimenet alapján. |
| PDF, PNG, JPEG és egyéb statikus diaképek | Statikus diakép, nem tartalmaz lejátszható viselkedés‑idővonalat vagy garantált végső animációs képkockát. |
| [HTML5](/slides/hu/python-java/export-to-html5/) | Támogatott animációkat tud lejátszani, ha az export beállításokban engedélyezve van a shape animation. Tesztelje az egyéni kombinációkat a böngészőben. |
| [Animated GIF](/slides/hu/python-java/convert-powerpoint-to-animated-gif/) | Renderelt képkockákat tárol, nem szerkeszthető viselkedéseket vagy kattintás‑aktivált interakciót. Ellenőrizze a tényleges renderelt mozgást. |
| [Video](/slides/hu/python-java/convert-powerpoint-to-video/) | Animációs képkockákat renderel és videóként kódol. A támogatás korlátozott a renderelő [supported animations and effects](/slides/hu/python-java/convert-powerpoint-to-video/#supported-animations-and-effects) listájára; a parancsok és interaktív események nem válnak szerkeszthető idővonallá. |

## **GYIK**

**Miért tartalmazza az effektus a viselkedéseket, mielőtt bármilyet hozzáadnék?**  
Egy előre definiált effektus létrehozhatja saját belső műveleteit. Vizsgálja meg őket, mielőtt eldöntené, hogy a presetet bővíti vagy a viselkedéseket lecseréli.

**A viselkedés elejére helyezése biztosan elsőként játssza le?**  
Nem feltétlenül. A gyűjtemény sorrendje nem helyettesíti az időzítést. Ellenőrizze a késleltetéseket, időtartamokat és a ugyanazon tulajdonságon végzett műveletek közti kölcsönhatásokat.

**Miért nincs pontokkal a befejező parancsnál?**  
Ez jelzi az útvonal végét, és nem igényel koordinátákat. Az útvonal fájlból való beolvasásakor ellenőrizze, hogy a ponttömb null‑e.

**Elégséges egy sikeres körforgás a lejátszás megerősítéséhez?**  
Nem. A megnyitás megerősíti a ellenőrzött tulajdonságok megmaradását. Tesztelje a diavetítő lejátszót vagy az animált exportot külön, hogy megerősítse a vizuális viselkedést.