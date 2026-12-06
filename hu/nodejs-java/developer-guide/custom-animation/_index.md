---
title: "Egyéni animációs viselkedések létrehozása és módosítása JavaScriptben"
linktitle: "Egyéni animáció"
type: docs
weight: 151
url: /hu/nodejs-java/custom-animation/
keywords:
- "egyéni animáció"
- "animációs viselkedés"
- "mozgási útvonal"
- "PowerPoint"
- "prezentáció"
- "Node.js"
- "JavaScript"
- "Aspose.Slides"
description: "Az egyéni animációs viselkedések és szerkeszthető mozgási útvonalak létrehozása, ellenőrzése és módosítása PowerPoint prezentációkban az Aspose.Slides for Node.js Java segítségével."
---
## **Áttekintés**

Az egyéni animációs viselkedések lehetővé teszik az animációs hatás egyes műveleteinek vezérlését, például egy szín megváltoztatását, egy alakzat forgatását vagy egy szerkeszthető mozgási útvonal követését. Ez az útmutató bemutatja, hogyan hozhatunk létre és kombinálhatunk viselkedéseket, hogyan konfigurálhatjuk az időzítésüket, hogyan vizsgálhatjuk és módosíthatjuk a meglévő animációkat, valamint hogy hogyan ellenőrizhetjük, hogy a tulajdonságaik megmaradnak-e a prezentáció mentése és újbóli megnyitása után.

Az előre definiált hatások és kattintásindítók esetén lásd a [Shape Animation](/slides/hu/nodejs-java/shape-animation/) oldalát.

## **Az animációs modell megértése**

Az animáció **Idővonal → Sorozat → Hatás → Viselkedések** struktúrában van felépítve:

- A [getTimeline](https://reference.aspose.com/slides/nodejs-java/aspose.slides/baseslide/#getTimeline) metódus visszaadja a diavetítés idővonalát, amely tartalmazza a fő sorozatot és a interaktív sorozatokat.
- Egy [Sequence](https://reference.aspose.com/slides/nodejs-java/aspose.slides/sequence/) tartalmaz hatásokat, amelyek esetleg különböző alakzatokat céloznak.
- Egy [Effect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effect/) azonosítja a célalakzatot, az előre beállított típust, az al típust és a hatás időzítését.
- Az [Effect.getBehaviors](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effect/#getBehaviors) által visszaadott gyűjtemény tartalmazza azokat a műveleteket, amelyek megvalósítják a hatást: színváltoztatás, mozgás, forgatás, tulajdonság beállítása stb.

## **Egyedi viselkedések létrehozása**

A [Sequence.addEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/sequence/#addEffect) hívásával hozhatunk létre egy hatást, és elérhetjük a [getBehaviors](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effect/#getBehaviors) gyűjteményt. Egy előre beállított hatás automatikusan feltöltheti ezt a gyűjteményt. Tartsuk meg a műveleteket a sablon bővítésekor, vagy használjuk a [clear](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/#clear) metódust, ha szándékosan felül akarjuk írni őket.

A [BehaviorFactory](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/) nyolc viselkedéstípust hoz létre, amely az alább illusztrált. A mozgást a [Build a Motion Path](#build-a-motion-path) rész tárgyalja. Minden kódrészlet tartalmazza a modulimportokat, és Node.js scriptként futtatható az `aspose.slides.via.java` és `java` csomagok telepítése után. Futtassuk a fájl létrehozó példákat a kimenetet olvasó példák előtt. A későbbi szerkesztő példák megadják, melyik kimeneti fájlt használják.

### **Forgatás**

Használjuk a [createRotationEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createRotationEffect) metódust forgatás létrehozásához. A [getBy](https://reference.aspose.com/slides/nodejs-java/aspose.slides/rotationeffect/#getBy) relatív szöget ad meg fokban; a [getFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/rotationeffect/#getFrom) és a [getTo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/rotationeffect/#getTo) a végpontokat határozza meg.

A példa egy Spin hatással kezd, lecseréli a sablon műveleteit egy forgatási viselkedésre, és két másodperces időtartamot ad ennek a műveletnek. A 90 fokos relatív szög egy negyedfordulást jelent a alakzat kiinduló tájolásához képest, így nem szükséges explicit kiinduló szöget megadni.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 100, 160, 80);

    const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.Spin, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    const factory = new aspose.slides.BehaviorFactory();
    const rotation = factory.createRotationEffect();
    rotation.setBy(90);
    rotation.getTiming().setDuration(2);

    effect.getBehaviors().add(rotation);

    presentation.save("rotation.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`rotation.pptx` egy alakzatot és egy forgatási viselkedést tartalmaz. Az alább található gyűjtemény, időzítés és forgatás‑szerkesztő példák ezt a fájlt használják.

### **Méretezés**

Használjuk a [createScaleEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createScaleEffect) metódust X/Y százalékokkal: a [getFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/scaleeffect/#getFrom) és a [getTo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/scaleeffect/#getTo) a kezdő és végméretet írja le, míg a [getBy](https://reference.aspose.com/slides/nodejs-java/aspose.slides/scaleeffect/#getBy) egy relatív változást ad meg. Itt a 100 az eredeti méretet jelenti.

A példa mindkét dimenziót 100 %‑ról 125 %‑ra növeli két másodperc alatt. Azonos vízszintes és függőleges százalékok megőrzik az alakzat arányait; eltérő százalékok egyik dimenziót nagyobbra nyújtják, mint a másikat.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 100, 160, 80);

    const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.GrowShrink, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    const factory = new aspose.slides.BehaviorFactory();
    const scale = factory.createScaleEffect();
    scale.setFrom(java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(100), java.newFloat(100)));
    scale.setTo(java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(125), java.newFloat(125)));
    scale.getTiming().setDuration(2);

    effect.getBehaviors().add(scale);

    presentation.save("scale.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Szín**

Válasszuk ki, hogy a PowerPoint hogyan interpolál a [getFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/coloreffect/#getFrom) és a [getTo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/coloreffect/#getTo) kitöltőszínek között a [ColorEffect.setColorSpace](https://reference.aspose.com/slides/nodejs-java/aspose.slides/coloreffect/#setColorSpace) segítségével. A [ColorSpace.RGB](https://reference.aspose.com/slides/nodejs-java/aspose.slides/colorspace/#RGB) a vörös, zöld és kék csatornákat interpolálja. A HSL árnyalatot, telítettséget és fényességet használ. HSL esetén a [ColorEffect.setDirection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/coloreffect/#setDirection) a [óra járásával vagy azzal ellentétesen](https://reference.aspose.com/slides/nodejs-java/aspose.slides/colordirection/) haladást választja a színkerék körül. Mindkét irány a kiinduló színről a végső színre animál, miközben az alakzat a helyén marad.

A példa a [createColorEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createColorEffect) metódust használja három téglalap kitöltésének animálásához pirosról kékre. Mindhárom egyszerre indul, és hat másodpercig fut.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const factory = new aspose.slides.BehaviorFactory();

    const red = java.getStaticFieldValue("java.awt.Color", "RED");
    const blue = java.getStaticFieldValue("java.awt.Color", "BLUE");
    const labels = ["RGB", "HSL clockwise", "HSL counterclockwise"];
    const spaces = [aspose.slides.ColorSpace.RGB, aspose.slides.ColorSpace.HSL, aspose.slides.ColorSpace.HSL];
    const directions = [aspose.slides.ColorDirection.Clockwise, aspose.slides.ColorDirection.Clockwise, aspose.slides.ColorDirection.CounterClockwise];

    let x = 30;
    for (let i = 0; i < labels.length; i++) {
        const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, x, 190, 210, 120);
        shape.addTextFrame(labels[i]);
        shape.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
        shape.getFillFormat().getSolidFillColor().setColor(red);

        const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.ChangeFillColor, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.WithPrevious);
        effect.getBehaviors().clear();

        const color = factory.createColorEffect();
        color.getProperties().add(aspose.slides.BehaviorProperty.getFillColor().getValue());
        color.getFrom().setColor(red);
        color.getTo().setColor(blue);
        color.setColorSpace(spaces[i]);
        color.setDirection(directions[i]);
        color.getTiming().setDuration(6);
        effect.getBehaviors().add(color);

        x += 225;
    }

    presentation.save("color-spaces.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Nyissuk meg a `color-spaces.pptx` fájlt PowerPointben, majd nyomjuk meg az **F5**‑öt a diavetítés indításához. Figyeljük meg a kitöltéseket az átvitel közepén. Az RGB téglalap sötét lila, a óramenetes HSL kékes zöld, a ellentétes irányú HSL pedig élénk magenta színen halad át.

![Három téglalap pirosról kékre változik PowerPointben, sötét lila, zöld és magenta színeken keresztül.](color-spaces.gif)

### **Szűrő**

Használjuk a [createFilterEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createFilterEffect) metódust egy tisztításhoz. A [getType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/filtereffect/#getType), a [getSubtype](https://reference.aspose.com/slides/nodejs-java/aspose.slides/filtereffect/#getSubtype) és a [getReveal](https://reference.aspose.com/slides/nodejs-java/aspose.slides/filtereffect/#getReveal) a szűrőt, az irányt és azt határozzák meg, hogy a alakzatot felfedje vagy elrejtse.

Ez a példa egy két másodperces tisztítást konfigurál, amely a jobb‑irányú al típust használja a forma felfedéséhez. A szűrőbeállítások a hatáson belüli viselkedéshez tartoznak, ezért a sablon eredeti műveletei eltávolítása után kerülnek beállításra.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 100, 160, 80);

    const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.Wipe, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    const factory = new aspose.slides.BehaviorFactory();
    const filter = factory.createFilterEffect();
    filter.setType(aspose.slides.FilterEffectType.Wipe);
    filter.setSubtype(aspose.slides.FilterEffectSubtype.Right);
    filter.setReveal(aspose.slides.FilterEffectRevealType.In);
    filter.getTiming().setDuration(2);

    effect.getBehaviors().add(filter);

    presentation.save("filter.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Tulajdonság**

Használjuk a [createPropertyEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createPropertyEffect) metódust az átlátszóság animálásához. A [getFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/propertyeffect/#getFrom), a [getTo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/propertyeffect/#getTo) és a [getBy](https://reference.aspose.com/slides/nodejs-java/aspose.slides/propertyeffect/#getBy) karakterláncok a [getValueType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/propertyeffect/#getValueType) és a [getCalcMode](https://reference.aspose.com/slides/nodejs-java/aspose.slides/propertyeffect/#getCalcMode) alapján vannak értelmezve. Válasszunk végpontokat vagy egy relatív eltolást, ahelyett, hogy mindhárom értéket egyszerre állítanánk be.

Itt a kiválasztott attribútum az átlátszóság, és a numerikus karakterláncok a 25 % átlátszóságról a teljes átlátszóságra történő változást jelentik. A lineáris interpoláció fokozatos változást ír le ezek között az értékek között. Ha ezt a példát más attribútumra alkalmazzuk, válasszunk megfelelő értéktípust és végponti értékeket az adott attribútumhoz.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 100, 160, 80);

    const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.Fade, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    const factory = new aspose.slides.BehaviorFactory();
    const property = factory.createPropertyEffect();
    property.getProperties().add(aspose.slides.BehaviorProperty.getStyleOpacity().getValue());
    property.setValueType(aspose.slides.PropertyValueType.Number);
    property.setCalcMode(aspose.slides.PropertyCalcModeType.Linear);
    property.setFrom("0.25");
    property.setTo("1");
    property.getTiming().setDuration(2);

    effect.getBehaviors().add(property);

    presentation.save("property.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Beállítás**

Használjuk a [createSetEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createSetEffect) metódust láthatóság hozzárendeléséhez a [getTo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/seteffect/#getTo) segítségével. A set viselkedés nem interpolál a végpontok között.

A példa a láthatóság attribútumot választja ki, és a viselkedés futása során a `visible` karakterláncot rendeli hozzá. A téglalap már látható ebben a minimális prezentációban, ezért a hozzárendelés önmagában nem biztos, hogy nyilvánvaló vizuális változást eredményez. Egy ilyen művelet nagyobb hatás részeként hasznos, amely egyúttal szabályozza, hogy mikor legyen a forma elrejtve vagy látható.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 100, 160, 80);

    const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.Appear, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    const factory = new aspose.slides.BehaviorFactory();
    const set = factory.createSetEffect();
    set.getProperties().add(aspose.slides.BehaviorProperty.getStyleVisibility().getValue());
    set.setTo("visible");

    effect.getBehaviors().add(set);

    presentation.save("set.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Parancs**

Használjuk a [createCommandEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createCommandEffect) metódust, és konfiguráljuk a [getType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/commandeffect/#getType), a [getCommandString](https://reference.aspose.com/slides/nodejs-java/aspose.slides/commandeffect/#getCommandString) és a [getShapeTarget](https://reference.aspose.com/slides/nodejs-java/aspose.slides/commandeffect/#getShapeTarget) értékeket. Helyezzük a `sample.wav` nevű WAV felvételt a munkakönyvtárba. Ez a példa a [addAudioFrameEmbedded](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addAudioFrameEmbedded) használatával beágyazza, és egy lejátszási parancsot csatol a hangkerethez.

A hangkeret egyszerre a hatás célja és a parancs célja. Ez a lejátszási kérést a beágyazott felvételhez kapcsolja; egy önmagában lévő parancs karakterlánc nem határozza meg, hogy melyik médiatárgyat kell vezérelni. A hatás úgy van beállítva, hogy egy kattintásra induljon a diavetítési módban.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const audioStream = java.newInstanceSync("java.io.FileInputStream", "sample.wav");
    try {
        const audioFrame = slide.getShapes().addAudioFrameEmbedded(100, 100, 40, 40, audioStream);

        const effect = slide.getTimeline().getMainSequence().addEffect(audioFrame, aspose.slides.EffectType.MediaPlay, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
        effect.getBehaviors().clear();

        const factory = new aspose.slides.BehaviorFactory();
        const command = factory.createCommandEffect();
        command.setType(java.newByte(aspose.slides.CommandEffectType.Call));
        command.setCommandString("play");
        command.setShapeTarget(audioFrame);

        effect.getBehaviors().add(command);

        presentation.save("command.pptx", aspose.slides.SaveFormat.Pptx);
    } finally {
        audioStream.close();
    }
} finally {
    presentation.dispose();
}
```

A mentés a `command.pptx` fájlba tárolja a parancsot; ez nem játssza le a felvételt. A lejátszáshoz olyan diavetítést kell használnunk, amely támogatja a parancsot és a médiacélját.

## **A Viselkedés Gyűjtemény kezelése**

A [BehaviorCollection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/) támogatja az [add](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/#add), az [insert](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/#insert), a [remove](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/#remove) és a [removeAt](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/#removeAt) metódusokat. Ez a példa megnyitja a `rotation.pptx`‑t, hozzáad egy méretezést, a forgatás előtt helyezi el, majd eltávolítja a forgatást. Az ugyanazon objektum eltávolítása és újbóli beszúrása megváltoztatja a tárolt pozícióját anélkül, hogy másolatot készítene.

A szerkesztések sorozata a gyűjteményt a forgatás‑méretezés → méretezés‑forgatás, majd csak méretezés állapotra módosítja. Az indexek az aktuális gyűjteményre vonatkoznak, ezért az eltávolítás a forgatás új indexét használja az átrendezés után. A végső felsorolás megerősíti, melyik viselkedés lesz mentve.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("rotation.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    const behaviors = effect.getBehaviors();

    const factory = new aspose.slides.BehaviorFactory();
    const scale = factory.createScaleEffect();
    scale.setTo(java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(125), java.newFloat(125)));
    scale.getTiming().setDuration(2);

    behaviors.add(scale);

    behaviors.remove(scale);
    behaviors.insert(0, scale);
    behaviors.removeAt(1);

    for (let i = 0; i < behaviors.getCount(); i++) {
        const behavior = behaviors.get_Item(i);
        console.log(behavior.getClass().getSimpleName());
    }

    presentation.save("collection-edited.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

A kimenet `ScaleEffect`: csak a méretezés maradt. A gyűjtemény sorrendje önmagában nem ütemezi a viselkedéseket egymás után. A gyűjteményt csak akkor tisztítsuk, ha az összes műveletet cserélni akarjuk.

## **Viselkedés időzítésének konfigurálása**

A [Behavior.getTiming](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behavior/#getTiming) a [Timing](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/) objektumot adja vissza, függetlenül a [Effect.getTiming](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effect/#getTiming) időzítésétől. A hatás időzítése az egész hatást ütemezi; a viselkedés időzítése egy műveletet ír le benne.

### **Időtartam, késleltetés, ismétlés és gyorsulás beállítása**

Nyissuk meg a `rotation.pptx`‑t, és állítsuk be a [getDuration](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getDuration) által visszaadott időtartamot, valamint a [getTriggerDelayTime](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getTriggerDelayTime) késleltetést másodpercben, majd a [setRepeatCount](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#setRepeatCount) segítségével határozzuk meg az ismétlésszámot. A [getAccelerate](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getAccelerate) és a [getDecelerate](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getDecelerate) a időtartam hányadosai; a sumájuk legyen legfeljebb 1.

A bemeneti fájl a forgatás‑példában már létrehozott fájl, ahol az első viselkedés ismert, hogy forgatás. Ez a példa csak ennek a viselkedésnek az időzítését módosítja; a 90‑fokos szög érintetlen marad. A szög és az időzítés szétválasztása egyszerűbbé teszi a tempó módosítását anélkül, hogy újra kellene építeni az animációt.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("rotation.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    const rotation = effect.getBehaviors().get_Item(0);
    rotation.getTiming().setDuration(2);
    rotation.getTiming().setTriggerDelayTime(java.newFloat(0.5));
    rotation.getTiming().setRepeatCount(3);
    rotation.getTiming().setAccelerate(java.newFloat(0.2));
    rotation.getTiming().setDecelerate(java.newFloat(0.2));

    presentation.save("timing.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

A viselkedés két másodperces időtartamot, félmásodperces késleltetést és három ismétlést kap. Az időtartam első és utolsó 20 %-a gyorsulásra és lassulásra van fenntartva.

Egyéb ismétlési szabályok: [getRepeatDuration](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getRepeatDuration), [getRepeatUntilEndSlide](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getRepeatUntilEndSlide) és [getRepeatUntilNextClick](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getRepeatUntilNextClick); válasszunk egyet, ahelyett, hogy mindet egyszerre engedélyeznénk. A [getAutoReverse](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getAutoReverse) a forward futás után visszafelé játssza le az animációt. A gyorsulás és lassulás folytonos változásokra vonatkozik, nem pedig diszkrét hozzárendelésekre vagy parancsokra.

## **Mozgó útvonal létrehozása**

Használjuk a [createMotionEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createMotionEffect) metódust mozgás létrehozásához. A [getFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioneffect/#getFrom), a [getTo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioneffect/#getTo) és a [getBy](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioneffect/#getBy) százalékos koordinátákat vagy eltolásokat ír le. Szerkeszthető útvonalhoz hozhatunk létre egy [MotionPath](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motionpath/) objektumot, és a [MotionEffect.setPath](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioneffect/#setPath) segítségével rendeljük hozzá. A [MotionPath](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motionpath/) tárolja az útvonalparancsokat.

A [MotionCommandPathType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioncommandpathtype/) a műveletet választja ki:

| Parancs | Pontok | Jelentés |
| --- | --- | --- |
| MoveTo | Egy | A kezdőpozíció beállítása. |
| LineTo | Egy | Egy egyenes szegmens mentén mozog a végpont felé. |
| CurveTo | Három | Egy köbös görbét követ, amelyet két irányító pont és egy végpont határoz meg. |
| CloseLoop | Nincs | Visszatér a kiindulási pozícióba. |
| End | Nincs | Az útvonal befejezése. |

A [MotionPathPointsType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motionpathpointstype/) a pontszerkesztés jellemzőit írja le, például sarkos vagy sima pontok. Nem helyettesíti a parancstípust. Használjunk görbe ponttípust az alábbi görbe példához, és sarkos ponttípust az egyenes szegmensekhez.

Az útvonal koordinátái a diák méreteihez vannak normalizálva: a 0.25‑ös X eltolás a dia szélességének egynegyedét jelenti, nem 0.25 pontot. A pozitív Y lefelé fut. Az abszolút parancsok a koordináta‑rendszerben adják meg a pozíciókat; a relatív parancsok a jelenlegi pozícióhoz képest adnak eltolást. Ez különáll a [getOrigin](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioneffect/#getOrigin) metódustól, amely az útvonal referenciarendszerét választja, és a [getPathEditMode](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioneffect/#getPathEditMode) módjától, amely szabályozza, hogyan mozog az útvonal, ha az alakzatot mozgassuk.

### **Egyenes útvonal létrehozása**

Hozzunk létre egy mozgási viselkedést egy kezdőponttal, egy egyenes szegmenssel és egy végparanccsal. A [MotionPath.add](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motionpath/#add) a parancstípust, annak pontjait, a ponttípust és a relatív‑koordináta‑jelzőt veszi át.

A kezdőparancs (0, 0)-t állít be, a vonal (0.25, 0)-ra végződik, ez a szakasz egy negyed slide‑szélességet jelent vízszintesen. A végparancsnak nincs koordinátapontja. Miután az útvonalat hozzárendeltük, a mozgási viselkedés hozzáadása a hatáshoz összekapcsolja ezt az útvonalat a téglalappal.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 100, 160, 80);

    const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.PathRight, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    const factory = new aspose.slides.BehaviorFactory();
    const motion = factory.createMotionEffect();
    motion.setOrigin(aspose.slides.MotionOriginType.Layout);
    motion.getTiming().setDuration(2);

    const path = new aspose.slides.MotionPath();
    path.add(aspose.slides.MotionCommandPathType.MoveTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0), java.newFloat(0))]), aspose.slides.MotionPathPointsType.Auto, false);
    path.add(aspose.slides.MotionCommandPathType.LineTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.25), java.newFloat(0))]), aspose.slides.MotionPathPointsType.Corner, false);
    path.add(aspose.slides.MotionCommandPathType.End, java.newArray("java.awt.geom.Point2D$Float", []), aspose.slides.MotionPathPointsType.None, false);

    motion.setPath(path);
    effect.getBehaviors().add(motion);

    presentation.save("motion.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

A `motion.pptx` egy mozgási viselkedést tartalmaz három útvonalparancssal. Az alábbi fájlszerkesztő példák ezt a struktúrát használják.

### **Abszolút és relatív koordináták összehasonlítása**

Ez a két útvonalobjektum ugyanazt az útvonalat írja le. Az abszolút parancs (0.3, 0.1)-nél végződik; a relatív parancs a jelenlegi pozícióhoz (0.1, 0.1)-et ad, így (0.2, 0) lesz az új végpont.

Mindkét útvonal ugyanonnan indul. Relatív vonal esetén a X és Y eltolásokat a jelenlegi pozícióhoz hozzáadva kapjuk a végpontot; abszolút vonal esetén a végpontot közvetlenül olvassuk. A jelző megváltoztatása koordináták konvertálása nélkül más útvonalat eredményezne.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const absolutePath = new aspose.slides.MotionPath();
absolutePath.add(aspose.slides.MotionCommandPathType.MoveTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.2), java.newFloat(0))]), aspose.slides.MotionPathPointsType.Auto, false);
absolutePath.add(aspose.slides.MotionCommandPathType.LineTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.3), java.newFloat(0.1))]), aspose.slides.MotionPathPointsType.Corner, false);

const relativePath = new aspose.slides.MotionPath();
relativePath.add(aspose.slides.MotionCommandPathType.MoveTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.2), java.newFloat(0))]), aspose.slides.MotionPathPointsType.Auto, false);
relativePath.add(aspose.slides.MotionCommandPathType.LineTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.1), java.newFloat(0.1))]), aspose.slides.MotionPathPointsType.Corner, true);
```

Rendeljük hozzá a választott útvonalat egy mozgási viselkedéshez a prezentációban. Az utolsó Boolean argumentum a relatív koordinátákat választja ki az adott parancshoz.

### **Vonal cseréje görbével**

Nyissuk meg a `motion.pptx`‑t, és cseréljük le a vonalparancsot egy köbös görbére. Először adjuk meg a két irányító pontot, majd a végpontot.

A kezdőpozíciót az előző parancs biztosítja. Az első két pont formálja a görbét, a harmadik a végcél; nem három egymást követő célpontokról van szó. A parancstípus, a pontszerkesztési típus és a ponttömb együttes frissítése biztosítja, hogy a szegmens összhangban legyen az új geometriával.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("motion.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    const motion = effect.getBehaviors().get_Item(0);

    const path = motion.getPath();
    path.get_Item(1).setCommandType(aspose.slides.MotionCommandPathType.CurveTo);
    path.get_Item(1).setPointsType(aspose.slides.MotionPathPointsType.CurveSmooth);
    path.get_Item(1).setPoints(java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.1), java.newFloat(0)), java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.2), java.newFloat(0.1)), java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.3), java.newFloat(0.1))]));

    presentation.save("curve.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

A `curve.pptx` útvonalában továbbra is három parancs van; a középső parancs most egy görbét definiál.


<!-- visual-explanation:custom-animation:start -->
[![A narancssárga egyenes szegmens .25,0‑nál végződik; kék köbös helyettesítése két jelölt irányító pontot használ és .3,.1‑nél végződik.](visual-custom-animation-b1f00ab59d82.svg)](visual-custom-animation-b1f00ab59d82.svg)

*Az eredeti vonal (0.25, 0)-nél végződik. A köbös helyettesítő két irányító pontot (0.1, 0) és (0.2, 0.1) használ, majd (0.3, 0.1)-nél ér véget. Az előző parancs biztosítja a kezdést; az irányító pontok nem egymást követő célpontok.*
<!-- visual-explanation:custom-animation:end -->

## **Mentett útvonal vizsgálata és szerkesztése**

Minden [MotionCmdPath](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioncmdpath/) a [getPoints](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioncmdpath/#getPoints), a [getCommandType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioncmdpath/#getCommandType), a [getPointsType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioncmdpath/#getPointsType) és az [isRelative](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioncmdpath/#isRelative) metódusokat exponálja. A következő példák a `motion.pptx`‑ben található háromparancsos útvonalra épülnek. Általános bemenet esetén előbb keressük meg a kívánt hatást, és ellenőrizzük a parancstípusokat és a pontszámokat, mielőtt index alapján szerkesztenénk.

### **Parancsok és koordináták olvasása**

Olvassuk be az útvonalat változtatás nélkül. A vég‑ és záró‑ciklus parancsoknak nincs szükségük pontokra, ezért engedélyezzük a null ponttömböt.

A kimenet minden numerikus parancstípust a relatív‑koordináta‑jelzővel párosít, majd felsorolja a pontokat. Ez lehetővé teszi, hogy a módosítás előtt megkülönböztessük a végpontot az eltolástól. A görbe három pontot listáz, míg a jelenlegi fájlból származó egyenes vonal csak egyet.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("motion.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    const motion = effect.getBehaviors().get_Item(0);

    const path = motion.getPath();
    for (let i = 0; i < path.getCount(); i++) {
        const segment = path.get_Item(i);
        console.log(segment.getCommandType() + ", relative: " + segment.isRelative());
        const points = segment.getPoints();
        if (points != null) {
            for (const point of points) {
                console.log("X=" + point.getX() + ", Y=" + point.getY());
            }
        }
    }
} finally {
    presentation.dispose();
}
```

A felsorolás egy kezdőpontot, egy abszolút vonalat (0.25, 0)-nél végződve, és egy end‑parancsot tartalmaz.

### **Végpont módosítása**

Nyissuk meg a `motion.pptx`‑t, és cseréljük le a vonal ponttömbjét, hogy megváltoztassuk a végpontját.

A bemeneti fájlban a 0‑s index a kezdőparancsot, az 1‑es index a vonalat jelöli. A vonal egyetlen pontjának cseréje megváltoztatja a célpontot anélkül, hogy a parancstípust, az időzítést vagy a gyűjteményben betöltött helyét módosítaná. Mivel a parancs abszolút koordinátákat használ, az új pár egy pozíciót, nem eltolást határoz meg.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("motion.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    const motion = effect.getBehaviors().get_Item(0);
    motion.getPath().get_Item(1).setPoints(java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.4), java.newFloat(0.1))]));

    presentation.save("motion-endpoint.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

A `motion-endpoint.pptx` fájlban a vonal (0.4, 0.1)-nél végződik; az eredeti fájl változatlan marad.

### **Szegmens cseréje**

Használjuk az [insert](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motionpath/#insert) és a [removeAt](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motionpath/#removeAt) metódusokat a `motion.pptx`‑ben lévő vonal cseréjéhez. Az inserció az eredeti vonalat a 2‑es indexre toltja.

Ez bemutatja egy parancsobjektum cseréjét a meglévő koordináták szerkesztése helyett. Beszúrás után a gyűjtemény ideiglenesen a kezdőparancsot, az új vonalat, a régi vonalat és a végparancsot tartalmazza. A 2‑es index eltávolítása megszünteti a régi vonalat, és az új útvonal marad helyén.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("motion.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    const motion = effect.getBehaviors().get_Item(0);

    const path = motion.getPath();
    path.insert(1, aspose.slides.MotionCommandPathType.LineTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.2), java.newFloat(0.1))]), aspose.slides.MotionPathPointsType.Corner, false);
    path.removeAt(2);

    presentation.save("motion-edited.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

A mentett útvonal továbbra is három parancsot tartalmaz, az új vonal (0.2, 0.1)-nél végződik, a végparancs pedig az utolsó.

## **Meglévő viselkedés módosítása és ellenőrzése**

Amikor a viselkedés indexe ismeretlen, válasszuk ki típus szerint. Ez a példa megnyitja a `rotation.pptx`‑t, megtalálja a [RotationEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/rotationeffect/)‑et, módosítja a szöget, majd a újbóli megnyitás után ellenőrzi a mentett értéket.

A típuselemzés miatt a ciklus átugorja a nem forgatási viselkedéseket. A második betöltés egy külön prezentációobjektumba olvassa be a mentett fájlt, így a összehasonlítás a valóban perszisztensek adatokat ellenőrzi, nem pedig a memóriában lévő értéket. Ez a példa továbbra is feltételezi, hogy a known‑effect az első a fő sorozatban; típus szerinti választás nem biztos, hogy egy tetszőleges prezentációban a megfelelő hatást találja meg.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("rotation.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    for (let i = 0; i < effect.getBehaviors().getCount(); i++) {
        const behavior = effect.getBehaviors().get_Item(i);
        if (java.instanceOf(behavior, "com.aspose.slides.IRotationEffect")) {
            const rotation = behavior;
            rotation.setBy(180);
        }
    }

    presentation.save("rotation-edited.pptx", aspose.slides.SaveFormat.Pptx);

    const reopened = new aspose.slides.Presentation("rotation-edited.pptx");
    try {
        const savedEffect = reopened.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

        for (let i = 0; i < savedEffect.getBehaviors().getCount(); i++) {
            const behavior = savedEffect.getBehaviors().get_Item(i);
            if (java.instanceOf(behavior, "com.aspose.slides.IRotationEffect")) {
                const rotation = behavior;
                console.log("Rotation preserved: " + (Math.abs(rotation.getBy() - 180) < 0.001));
            }
        }
    } finally {
        reopened.dispose();
    }
} finally {
    presentation.dispose();
}
```

A kimenet: `Rotation preserved: true`. Alkalmazzuk ugyanazt a típus‑ellenőrző mintát más viselkedésekre is. Teljes megőrzés ellenőrzéséhez hasonlítsuk össze a célalakzatot, a hatást, a viselkedéstípusokat és sorrendet, az időzítést, valamint az útvonalparancsokat. A lebegőpontos értékekhez használjunk numerikus toleranciát. Ismeretlen animációs elrendezésű prezentáció esetén lásd a [Read Shape Animations](/slides/hu/nodejs-java/shape-animation/#read-shape-animations) oldalt a fő és interaktív sorozatok bejárásához.

## **Viselkedés sorrend, sablonok és lejátszás**

A [BehaviorCollection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/) sorrendje egy hatás műveleteinek tárolt sorrendje. Nem egy lejátszási lista, ahol minden viselkedés automatikusan vár a megelőzőre. Az időzítés és a környező hatás határozza meg a ütemezést. A viselkedések átfedhetnek, és ugyanazon tulajdonságra vonatkozó műveletek kölcsönhatásba léphetnek a [getAdditive](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behavior/#getAdditive) és a [getAccumulate](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behavior/#getAccumulate) segítségével. Ne használjuk a gyűjtemény újrarendezését kizárólag a „mozgatás, majd forgatás” ütemezésére; használjunk explicit időzítést vagy külön hatásokat, ahogy a [Shape Animation](/slides/hu/nodejs-java/shape-animation/) leírja.

A hatás [getType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effect/#getType) és [getSubtype](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effect/#getSubtype) a sablont írja le. Ezek nem adják meg az szerkesztett viselkedésfa teljes leírását. Válasszuk ki a sablont és al típust a viselkedések testreszabása előtt: a sablon módosítása újraépítheti a gyűjteményt, és eltávolíthatja a saját műveleteinket. Például egy testreszabott Spin hatás Fade‑re változtatása lecserélheti a forgatási viselkedést set és filter viselkedésekre. A sablon vagy al típus módosítása után ellenőrizzük újra a gyűjteményt. A sablon viselkedéseinek törlése szintén eltávolíthat láthatóság‑ vagy inicializációs műveleteket, amelyek a sablon számára szükségesek. A példák szándékosan látható alakzatokat használnak, és a viselkedéseket cserélik; nem rekonstruálják minden sablon megvalósítását.

## **Formátumkompatibilitás**

A megőrzött viselkedésfa nem garantálja az azonos lejátszást minden megjelenítőben vagy export‑renderelőben. Ellenőrizzük a mentett adatokat és a renderelt kimenetet különválasztva.

| Formátum vagy kimenet | Mit kell ellenőrizni |
| --- | --- |
| PPTX | Használjuk elsődleges formátumként ezeket a példákat. Nyissuk meg újra a fájlt a szerkeszthető viselkedésfa ellenőrzéséhez, majd ellenőrizzük a lejátszást a kívánt PowerPoint‑verzióban. |
| PPT | A régi bináris reprezentáció eltérhet a PPTX‑től. Teszteljünk külön mentés‑újra‑megnyitás ciklust és lejátszást; ne vonjunk le támogatást minden egyedi kombinációra sikeres PPTX‑kimenet alapján. |
| PDF, PNG, JPEG és egyéb statikus diakép | Statikus diakép, nem tartalmaz lejátszható viselkedési idővonalat vagy garantált végső animációs képkockát. |
| [HTML5](/slides/hu/nodejs-java/export-to-html5/) | Támogatott animációkat le tud játszani, ha a shape animation engedélyezve van az export beállításaiban. Teszteljük az egyedi kombinációkat a böngészőben. |
| [Animated GIF](/slides/hu/nodejs-java/convert-powerpoint-to-animated-gif/) | Renderelt képkockákat tárol, nem szerkeszthető viselkedéseket vagy kattintás‑indított interakciót. Ellenőrizzük a ténylegesen renderelt mozgást. |
| [Video](/slides/hu/nodejs-java/convert-powerpoint-to-video/) | Rendereli az animációs képkockákat, és videóként kódolja őket. A támogatás a renderelő [supported animations and effects](/slides/hu/nodejs-java/convert-powerpoint-to-video/#supported-animations-and-effects) listájára korlátozódik; a parancsok és interaktív események nem válnak szerkeszthető idővonalá.—

## **GYIK**

**Miért tartalmaz a hatás viselkedéseket már a hozzáadás előtt?**

Előre definiált hatás létrehozása előfordulhat, hogy létrehozza az alapvető műveleteket. Vizsgáljuk meg őket, mielőtt döntenénk, hogy a sablont bővítjük vagy a viselkedéseket lecseréljük.

**Az elejére helyezett viselkedés előbb játszódik le?**

Nem feltétlenül. A gyűjtemény sorrendje nem helyettesíti az időzítést. Ellenőrizzük a késleltetéseket, a időtartamokat és a ugyanazon tulajdonságon végzett műveletek közti kölcsönhatásokat.

**Miért nincs pontja egy end‑parancsnak?**

Ez jelzi az útvonal végét, és nem igényel koordinátákat. A fájlból beolvasott útvonal ellenőrzésekor figyeljünk a null ponttömbre.

**Elég-e egy sikeres körkörös mentés a lejátszás megerősítéséhez?**

Nem. Az újbóli megnyitás csak a ellenőrzött tulajdonságok megmaradását erősíti meg. A diavetítőt vagy az animált exportot külön kell tesztelni a vizuális viselkedés megerősítéséhez.