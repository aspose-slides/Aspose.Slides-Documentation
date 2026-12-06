---
title: Egyéni animációs viselkedések létrehozása és módosítása Androidon
linktitle: Egyéni animáció
type: docs
weight: 151
url: /hu/androidjava/custom-animation/
keywords:
- egyéni animáció
- animációs viselkedés
- mozgási útvonal
- PowerPoint
- prezentáció
- Android
- Java
- Aspose.Slides
description: "Egyéni animációs viselkedések és szerkeszthető mozgási útvonalak létrehozása, ellenőrzése és módosítása PowerPoint prezentációkban az Aspose.Slides for Android Java használatával."
---
## **Áttekintés**

Az egyedi animációs viselkedések lehetővé teszik, hogy egy animációs hatáson belül egyedi műveleteket irányítsunk, például színváltást, alakzat forgatását, vagy egy szerkeszthető mozgásútvonal követését. Ez az útmutató bemutatja, hogyan hozhatunk létre és kombinálhatunk viselkedéseket, hogyan állíthatjuk be az időzítésüket, hogyan vizsgálhatjuk és módosíthatjuk a meglévő animációkat, valamint hogyan ellenőrizhetjük, hogy a tulajdonságaik megmaradnak a bemutató mentése és újranyitása után.

Előre definiált hatások és kattintási indítók tekintetében lásd a [Shape Animation](/slides/hu/androidjava/shape-animation/) oldalt.

## **Értsd meg az animációmodellt**

Egy animáció a **Timeline → Sequence → Effect → Behaviors** struktúrában szerveződik:

- A [getTimeline](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibaseslide/#getTimeline--) metódus visszaadja a dia idővonalát, amely tartalmazza a fő szekvenciát és az interaktív szekvenciákat.
- Egy [ISequence](https://reference.aspose.com/slides/androidjava/com.aspose.slides/isequence/) tartalmaz hatásokat, amelyek esetleg különböző alakzatokra céloznak.
- Egy [IEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffect/) meghatározza a célalakzatot, az előre beállított sablont, az altípust és a hatás időzítését.
- Az [IEffect.getBehaviors](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffect/#getBehaviors--) által visszaadott gyűjtemény tartalmazza azokat a műveleteket, amelyek megvalósítják a hatást: színváltás, mozgás, forgatás, tulajdonság beállítása stb.

## **Egyedi viselkedések létrehozása**

Hívja a [ISequence.addEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/isequence/#addEffect-com.aspose.slides.IShape-int-int-int-) metódust egy hatás létrehozásához, és érje el a [getBehaviors](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffect/#getBehaviors--) gyűjteményt. Egy előre beállított sablon automatikusan feltöltheti ezt a gyűjteményt. Tartsa meg a műveleteket a sablon kibővítésekor, vagy használja a [clear](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorcollection/#clear--) metódust, ha szándékosan felül szeretné írni őket.

[IBehaviorFactory](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorfactory/) nyolc viselkedéstípust hoz létre, az alább illusztráltak szerint. A mozgással kapcsolatos rész a [Build a Motion Path](#build-a-motion-path) cikkben található. Minden kódrészlet tartalmazza az importokat; a végrehajtható utasításokat helyezze egy metódusba. A későbbi szerkesztési példák megadják, melyik kimeneti fájlt használják. Androidon helyettesítse a mintafájlneveket a program által elérhető könyvtárban lévő teljes elérési úttal, például az alkalmazás fájlok könyvtárával.

### **Forgatás**

Használja a [createRotationEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorfactory/#createRotationEffect--) metódust forgatás létrehozásához. A [getBy](https://reference.aspose.com/slides/androidjava/com.aspose.slides/irotationeffect/#getBy--) relatív szöget ad meg fokban; a [getFrom](https://reference.aspose.com/slides/androidjava/com.aspose.slides/irotationeffect/#getFrom--) és a [getTo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/irotationeffect/#getTo--) a végpontokat határozza meg.

A példa egy Spin hatással kezd, felülírja annak előre beállított műveleteit egy forgatási viselkedéssel, és két másodperces időtartamot ad neki. A 90 fokos relatív szög egy negyedfordulatot jelent a kiinduló tájoláshoz képest, így nem szükséges a kezdőszöget külön megadni.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Spin, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    IRotationEffect rotation = factory.createRotationEffect();
    rotation.setBy(90f);
    rotation.getTiming().setDuration(2f);

    effect.getBehaviors().add(rotation);

    presentation.save("rotation.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`rotation.pptx` egy alakzatot és egy forgatási viselkedést tartalmaz. Az alább látható gyűjtemény, időzítés és forgatási szerkesztési példák ezt a fájlt használják.

### **Méretezés**

Használja a [createScaleEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorfactory/#createScaleEffect--) metódust X/Y százalékokkal: a [getFrom](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iscaleeffect/#getFrom--) és a [getTo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iscaleeffect/#getTo--) a kezdő és végső méretet írja le, míg a [getBy](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iscaleeffect/#getBy--) relatív változást ad meg. Itt a 100 a kiinduló méretet jelenti.

A példa két másodperc alatt 100 %‑ról 125 %-ra növeli mindkét dimenziót. Az azonos vízszintes és függőleges százalékok megtartják az alakzat arányait; különböző százalékok esetén az egyik dimenzió jobban nyúlik, mint a másik.

```java
import com.aspose.slides.*;
import android.graphics.PointF;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.GrowShrink, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    IScaleEffect scale = factory.createScaleEffect();
    scale.setFrom(new PointF(100, 100));
    scale.setTo(new PointF(125, 125));
    scale.getTiming().setDuration(2f);

    effect.getBehaviors().add(scale);

    presentation.save("scale.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Szín**

Válassza ki, hogyan interpolál a PowerPoint a [getFrom](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icoloreffect/#getFrom--) és a [getTo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icoloreffect/#getTo--) kitöltőszínek között a [IColorEffect.setColorSpace](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icoloreffect/#setColorSpace-int-) segítségével. A [ColorSpace.RGB](https://reference.aspose.com/slides/androidjava/com.aspose.slides/colorspace/#RGB) a vörös, zöld és kék csatornákat interpolálja. Az HSL a színárnyalatot, telítettséget és fényességet használja. HSL esetén a [IColorEffect.setDirection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icoloreffect/#setDirection-int-) a [clockwise or counterclockwise](https://reference.aspose.com/slides/androidjava/com.aspose.slides/colordirection/) útvonalat választja a színkerék körül. Mindkét irány a kiinduló színből a végső szín felé halad, miközben az alakzat helyben marad.

A példa a [createColorEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorfactory/#createColorEffect--) metódust használja három téglalap kitöltésének pirosról kékre animálásához. Mindhárom egyszerre indul, és hat másodpercig fut.

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IBehaviorFactory factory = new BehaviorFactory();

    String[] labels = { "RGB", "HSL clockwise", "HSL counterclockwise" };
    int[] spaces = { ColorSpace.RGB, ColorSpace.HSL, ColorSpace.HSL };
    int[] directions = { ColorDirection.Clockwise, ColorDirection.Clockwise, ColorDirection.CounterClockwise };

    int x = 30;
    for (int i = 0; i < labels.length; i++) {
        IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, x, 190, 210, 120);
        shape.addTextFrame(labels[i]);
        shape.getFillFormat().setFillType(FillType.Solid);
        shape.getFillFormat().getSolidFillColor().setColor(Color.RED);

        IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.ChangeFillColor, EffectSubtype.None, EffectTriggerType.WithPrevious);
        effect.getBehaviors().clear();

        IColorEffect color = factory.createColorEffect();
        color.getProperties().add(BehaviorProperty.getFillColor().getValue());
        color.getFrom().setColor(Color.RED);
        color.getTo().setColor(Color.BLUE);
        color.setColorSpace(spaces[i]);
        color.setDirection(directions[i]);
        color.getTiming().setDuration(6f);
        effect.getBehaviors().add(color);

        x += 225;
    }

    presentation.save("color-spaces.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Nyissa meg a `color-spaces.pptx` fájlt a PowerPointban, és nyomja meg az **F5**‑öt a diavetítés indításához. Figyelje a kitöltéseket a váltás közepén. Az RGB téglalap sötét lila árnyalaton megy keresztül, a óramutató járásával megegyező HSL téglalap zölden, a ellentétes irányú HSL téglalap pedig élénk magentán.

![Három téglalap változik pirosról kékre a PowerPointban, sötét lila, zöld és magenta színeken keresztül.](color-spaces.gif)

### **Szűrő**

Használja a [createFilterEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorfactory/#createFilterEffect--) metódust egy letapogatás kiválasztásához. A [getType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifiltereffect/#getType--), a [getSubtype](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifiltereffect/#getSubtype--) és a [getReveal](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifiltereffect/#getReveal--) a szűrőt, az irányt és azt határozza meg, hogy a forma megjelenjen vagy elrejtődjön.

Ez a példa egy két másodperces letapogatást konfigurál, amely a jobb irányú altípussal jeleníti meg a formát. A szűrőbeállítások a hatáson belüli viselkedéshez tartoznak, ezért az eredeti előre beállított műveletek eltávolítása után kerülnek beállításra.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Wipe, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    IFilterEffect filter = factory.createFilterEffect();
    filter.setType(FilterEffectType.Wipe);
    filter.setSubtype(FilterEffectSubtype.Right);
    filter.setReveal(FilterEffectRevealType.In);
    filter.getTiming().setDuration(2f);

    effect.getBehaviors().add(filter);

    presentation.save("filter.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Tulajdonság**

Használja a [createPropertyEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorfactory/#createPropertyEffect--) metódust az átlátszóság animálásához. A [getFrom](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ipropertyeffect/#getFrom--), a [getTo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ipropertyeffect/#getTo--) és a [getBy](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ipropertyeffect/#getBy--) karakterláncok, amelyeket a [getValueType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ipropertyeffect/#getValueType--) és a [getCalcMode](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ipropertyeffect/#getCalcMode--) értelmez. Válasszon végpontokat vagy relatív eltolást, ahelyett, hogy mindháromat egyszerre állítaná be.

Itt a kiválasztott attribútum az átlátszóság, a numerikus karakterláncok pedig a 25 % átlátszóságtól a teljes átlátszóságig terjedő változást jelentik. A lineáris interpoláció fokozatos változást ír le ezen értékek között. Ha a példát más attribútumra alkalmazza, válasszon megfelelő értéktípust és végponti értékeket az adott attribútumhoz.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Fade, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    IPropertyEffect property = factory.createPropertyEffect();
    property.getProperties().add(BehaviorProperty.getStyleOpacity().getValue());
    property.setValueType(PropertyValueType.Number);
    property.setCalcMode(PropertyCalcModeType.Linear);
    property.setFrom("0.25");
    property.setTo("1");
    property.getTiming().setDuration(2f);

    effect.getBehaviors().add(property);

    presentation.save("property.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Beállítás**

Használja a [createSetEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorfactory/#createSetEffect--) metódust a láthatóság hozzárendeléséhez a [getTo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iseteffect/#getTo--) segítségével. A set viselkedés nem interpolál a végpontok között.

A példa a láthatósági attribútumot választja, és a viselkedés futásakor a `visible` karakterláncot rendeli hozzá. A téglalap már eleve látható ebben a minimális bemutatóban, így a hozzárendelés önmagában nem biztos, hogy nyilvánvaló vizuális változást eredményez. Ilyen művelet hasznos lehet egy nagyobb hatás részeként, amely szabályozza, mikor legyen a forma rejtve vagy látható.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Appear, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    ISetEffect set = factory.createSetEffect();
    set.getProperties().add(BehaviorProperty.getStyleVisibility().getValue());
    set.setTo("visible");

    effect.getBehaviors().add(set);

    presentation.save("set.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Parancs**

Használja a [createCommandEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorfactory/#createCommandEffect--) metódust, és állítsa be a [getType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icommandeffect/#getType--), a [getCommandString](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icommandeffect/#getCommandString--) és a [getShapeTarget](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icommandeffect/#getShapeTarget--) értékeket. Helyezzen egy `sample.wav` nevű WAV felvételt a munkakönyvtárba. Ez a példa a [addAudioFrameEmbedded](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addAudioFrameEmbedded-float-float-float-float-java.io.InputStream-) segítségével ágyazza be, és egy lejátszási parancsot csatol a hangkerethez.

A hangkeret egyszerre a hatás és a parancs célja. Így a lejátszási kérés a beágyazott felvételhez kapcsolódik; egy önmagában álló parancskarakterlánc önmagában nem határozza meg, mely médiatárgyat kell vezérelni. A hatás úgy van beállítva, hogy a diavetítés során kattintásra induljon.

```java
import com.aspose.slides.*;
import java.io.FileInputStream;
import java.io.IOException;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    try (FileInputStream audioStream = new FileInputStream("sample.wav")) {
        IAudioFrame audioFrame = slide.getShapes().addAudioFrameEmbedded(100, 100, 40, 40, audioStream);

        IEffect effect = slide.getTimeline().getMainSequence().addEffect(audioFrame, EffectType.MediaPlay, EffectSubtype.None, EffectTriggerType.OnClick);
        effect.getBehaviors().clear();

        IBehaviorFactory factory = new BehaviorFactory();
        ICommandEffect command = factory.createCommandEffect();
        command.setType(CommandEffectType.Call);
        command.setCommandString("play");
        command.setShapeTarget(audioFrame);

        effect.getBehaviors().add(command);

        presentation.save("command.pptx", SaveFormat.Pptx);
    } catch (IOException exception) {
        System.out.println("Unable to read sample.wav: " + exception.getMessage());
    }
} finally {
    presentation.dispose();
}
```

A mentés a `command.pptx` fájlba tárolja a parancsot; a felvételt nem játssza le. A lejátszáshoz olyan diavetítőre van szükség, amely támogatja a parancsot és a média célját.

## **A viselkedésgyűjtemény kezelése**

[IBehaviorCollection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorcollection/) támogatja a [add](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorcollection/#add-com.aspose.slides.IBehavior-), [insert](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorcollection/#insert-int-com.aspose.slides.IBehavior-), [remove](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorcollection/#remove-com.aspose.slides.IBehavior-), és a [removeAt](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorcollection/#removeAt-int-) metódusokat. Ez a példa megnyitja a `rotation.pptx` fájlt, hozzáad egy méretezést, a forgatás előtt helyezi el, majd eltávolítja a forgatást. Ugyanazon objektum eltávolítása és újbóli beszúrása megváltoztatja a tárolt pozíciót anélkül, hogy másolatot készítene.

A szerkesztési sorozat a gyűjteményt a rotation–scale kombinációról scale–rotation-ra, majd csak scale-ra módosítja. Az indexek az aktuális gyűjteményhez viszonyulnak, így az eltávolítás a forgatás új indexét használja az átrendezés után. A végső felsorolás megerősíti, mely viselkedés lesz elmentve.

```java
import com.aspose.slides.*;
import android.graphics.PointF;

Presentation presentation = new Presentation("rotation.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    IBehaviorCollection behaviors = effect.getBehaviors();

    IBehaviorFactory factory = new BehaviorFactory();
    IScaleEffect scale = factory.createScaleEffect();
    scale.setTo(new PointF(125, 125));
    scale.getTiming().setDuration(2f);

    behaviors.add(scale);

    behaviors.remove(scale);
    behaviors.insert(0, scale);
    behaviors.removeAt(1);

    for (IBehavior behavior : behaviors)
        System.out.println(behavior.getClass().getSimpleName());

    presentation.save("collection-edited.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

A kimenet `ScaleEffect`: csak a méretezés maradt meg. Maga a gyűjtemény sorrendje önmagában nem ütemezi a viselkedéseket egymás után. A gyűjteményt csak akkor ürítse, ha az összes műveletet felcseréli.

## **Viselkedés időzítésének beállítása**

[IBehavior.getTiming](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehavior/#getTiming--) a [ITiming](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itiming/) objektumot teszi elérhetővé, függetlenül a [IEffect.getTiming](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffect/#getTiming--) beállításaitól. A hatás időzítése ütemezi a környező hatást; a viselkedés időzítése pedig a benne lévő műveletet.

### **Állítsa be az időtartamot, késleltetést, ismétlést és gyorsulást**

Nyissa meg a `rotation.pptx` fájlt, és állítsa be a [getDuration](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itiming/#getDuration--) által visszaadott időtartamot és a [getTriggerDelayTime](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itiming/#getTriggerDelayTime--) indítási késleltetést másodpercben, majd a [setRepeatCount](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itiming/#setRepeatCount-float-) segítségével adja meg az ismétlésszámot. A [getAccelerate](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itiming/#getAccelerate--) és a [getDecelerate](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itiming/#getDecelerate--) a teljes időtartam töredékei; összegüket legfeljebb 1‑re korlátozza.

A bemeneti fájl a forgatási példában létrehozott, ahol az első viselkedés ismert, hogy forgatás. Ez a példa csak ennek a viselkedésnek az időzítését módosítja; a 90  fokos szög változatlan marad. A szög és az időzítés szétválasztása egyszerűbbé teszi a tempó állítását anélkül, hogy újra kellene építeni az animációt.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("rotation.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    IRotationEffect rotation = (IRotationEffect)effect.getBehaviors().get_Item(0);
    rotation.getTiming().setDuration(2f);
    rotation.getTiming().setTriggerDelayTime(0.5f);
    rotation.getTiming().setRepeatCount(3f);
    rotation.getTiming().setAccelerate(0.2f);
    rotation.getTiming().setDecelerate(0.2f);

    presentation.save("timing.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

A viselkedés két másodperces időtartamot, fél másodperces késleltetést és 3‑as ismétlésszámot használ. Az időtartam első és utolsó 20 %-a gyorsulásra és lassulásra van fenntartva.

Egyéb ismétlési szabályok: [getRepeatDuration](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itiming/#getRepeatDuration--), [getRepeatUntilEndSlide](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itiming/#getRepeatUntilEndSlide--), és [getRepeatUntilNextClick](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itiming/#getRepeatUntilNextClick--); válasszon egy politkát, ahelyett, hogy mindet egyszerre engedélyezné. A [getAutoReverse](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itiming/#getAutoReverse--) a animációt visszafelé játssza le a előrehaladás után. A gyorsulás és lassulás folyamatos változásokra vonatkozik, nem pedig diszkrét értékadásra vagy parancsokra.

## **Mozgásútvonal építése**

Használja a [createMotionEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorfactory/#createMotionEffect--) metódust mozgás létrehozásához. A [getFrom](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioneffect/#getFrom--), a [getTo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioneffect/#getTo--), és a [getBy](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioneffect/#getBy--) százalékos koordinátákat vagy eltolásokat ír le. Szerkeszthető útvonalhoz hozza létre a [MotionPath](https://reference.aspose.com/slides/androidjava/com.aspose.slides/motionpath/) objektumot, és rendelje hozzá a [IMotionEffect.setPath](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioneffect/#setPath-com.aspose.slides.IMotionPath-) segítségével. A [IMotionPath](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotionpath/) tárolja az út parancsait.

[MotionCommandPathType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/motioncommandpathtype/) a műveletet választja:

| Command | Points | Meaning |
| --- | --- | --- |
| MoveTo | Egy | A kezdő pozíció beállítása. |
| LineTo | Egy | Mozgás egy egyenes szakaszon a végpontjáig. |
| CurveTo | Három | Két vezérlőponttal és egy végponttal definiált köbös görbe követése. |
| CloseLoop | Egyik sem | Visszatérés a kezdő pozícióba. |
| End | Egyik sem | Az útvonal befejezése. |

[MotionPathPointsType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/motionpathpointstype/) leírja a pontok szerkesztési jellemzőit, például sarkos vagy sima pontokat. Nem helyettesíti a parancstípust. Görbe ponttípust használjon az alábbi görbe példahoz, sarkos ponttípust a egyenes szakaszokhoz.

Az útvonal koordinátái a dia méreteihez vannak normalizálva: a 0.25‑es X‑eltolás a dia szélességének egy negyedét jelenti, nem 0.25 pontot. A pozitív Y lefelé fut. Az abszolút parancsok a koordináta‑rendszerben adják meg a pozíciókat; a relatív parancsok a jelenlegi pozícióhoz képest adnak eltolást. Ez különbözik a [getOrigin](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioneffect/#getOrigin--)‑tól, amely az útvonal referenciakeretét választja, és a [getPathEditMode](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioneffect/#getPathEditMode--)‑től, amely szabályozza, hogyan mozog az útvonal, ha az alakzatot mozgatják.

### **Egyenes útvonal létrehozása**

Hozzon létre egy mozgásviselkedést egy induló ponttal, egy egyenes szegmenssel és egy végparancsal. Az [IMotionPath.add](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotionpath/#add-int-android.graphics.PointF---int-boolean-) a parancstípust, annak pontjait, a ponttípust és egy relatív‑koordináta‑jelzőt veszi fel.

Az induló parancs (0, 0)-t állít be, a vonal (0.25, 0)-ra végződik, így a útvonal a dia szélességének egy negyedével vízszintesen eltolódik. A végparancsnak nincsenek koordinátapontjai. Miután a útvonalat hozzárendeltük, a mozgásviselkedés hozzáadása az effektushoz összekapcsolja ezt az útvonalat a téglalappal.

```java
import com.aspose.slides.*;
import android.graphics.PointF;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.PathRight, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    IMotionEffect motion = factory.createMotionEffect();
    motion.setOrigin(MotionOriginType.Layout);
    motion.getTiming().setDuration(2f);

    IMotionPath path = new MotionPath();
    path.add(MotionCommandPathType.MoveTo, new PointF[] { new PointF(0, 0) }, MotionPathPointsType.Auto, false);
    path.add(MotionCommandPathType.LineTo, new PointF[] { new PointF(0.25f, 0) }, MotionPathPointsType.Corner, false);
    path.add(MotionCommandPathType.End, new PointF[0], MotionPathPointsType.None, false);

    motion.setPath(path);
    effect.getBehaviors().add(motion);

    presentation.save("motion.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`motion.pptx` egy mozgásviselkedést és három útvonalkommandót tartalmaz. Az alábbi fájlszerkesztési példák ezt a szerkezetet használják.

### **Abszolút és relatív koordináták összehasonlítása**

Ez a két útvonalobjektum ugyanazt az útvonalat írja le. Az abszolút parancs (0.3, 0.1)-nél ér véget; a relatív parancs (0.1, 0.1)-et ad a jelenlegi pozícióhoz, így (0.2, 0)-ra jön.

Mindkét útvonal ugyanazzal a kiindulási pozícióval kezdődik. A relatív vonal esetén a X és Y eltolásokat hozzá kell adni a jelenlegi pozícióhoz a végpont meghatározásához; az abszolút vonal esetén a végpontot közvetlenül olvassuk. A jelző megváltoztatása anélkül, hogy a koordinátákat konvertáljuk, egy másik útvonalat eredményez.

```java
import com.aspose.slides.*;
import android.graphics.PointF;

MotionPath absolutePath = new MotionPath();
absolutePath.add(MotionCommandPathType.MoveTo, new PointF[] { new PointF(0.2f, 0) }, MotionPathPointsType.Auto, false);
absolutePath.add(MotionCommandPathType.LineTo, new PointF[] { new PointF(0.3f, 0.1f) }, MotionPathPointsType.Corner, false);

MotionPath relativePath = new MotionPath();
relativePath.add(MotionCommandPathType.MoveTo, new PointF[] { new PointF(0.2f, 0) }, MotionPathPointsType.Auto, false);
relativePath.add(MotionCommandPathType.LineTo, new PointF[] { new PointF(0.1f, 0.1f) }, MotionPathPointsType.Corner, true);
```

Rendelje hozzá az egyik útvonalat a mozgásviselkedéshez a prezentációban való használathoz. Az utolsó Boolean argumentum a relatív koordinátákat választja ki az adott parancshoz.

### **Vonal cseréje görbére**

Nyissa meg a `motion.pptx` fájlt, és cserélje le a vonalparancsot egy köbös görbére. Először adja meg a két vezérlőpontot, majd a végpontot.

A kezdő pozíciót az előző parancs adja. Az első két pont a görbe alakját határozza meg, a harmadik a célpont; ezek nem három egymást követő célpontok. A parancstípus, a pont‑szerkesztési típus és a ponttömb egyidejű frissítése biztosítja, hogy a szegmens összhangban legyen az új geometriával.

```java
import com.aspose.slides.*;
import android.graphics.PointF;

Presentation presentation = new Presentation("motion.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    IMotionEffect motion = (IMotionEffect)effect.getBehaviors().get_Item(0);

    IMotionPath path = motion.getPath();
    path.get_Item(1).setCommandType(MotionCommandPathType.CurveTo);
    path.get_Item(1).setPointsType(MotionPathPointsType.CurveSmooth);
    path.get_Item(1).setPoints(new PointF[] { new PointF(0.1f, 0), new PointF(0.2f, 0.1f), new PointF(0.3f, 0.1f) });

    presentation.save("curve.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

A `curve.pptx` útvonalban továbbra is három parancs van; a középső parancs most egy görbét definiál.

<!-- visual-explanation:custom-animation:start -->
[![Narancssárga egyenes szegmens végződik .25,0‑nál; kék köbös helyettesítője két jelölt vezérlőpontot használ és .3,.1‑nél ér véget.](visual-custom-animation-b1f00ab59d82.svg)](visual-custom-animation-b1f00ab59d82.svg)

*Az eredeti vonal .25, 0‑nél ér véget. A köbös helyettesítő vezérlőpontjai (0.1, 0) és (0.2, 0.1), majd .3, 0.1‑nél fejeződik be. Az előző parancs biztosítja a kiindulási pontot; a vezérlőpontok nem egymást követő célpontok.* 
<!-- visual-explanation:custom-animation:end -->

## **Mentett útvonal ellenőrzése és szerkesztése**

Minden [IMotionCmdPath](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioncmdpath/) a [getPoints](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioncmdpath/#getPoints--), [getCommandType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioncmdpath/#getCommandType--), [getPointsType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioncmdpath/#getPointsType--) és az [isRelative](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioncmdpath/#isRelative--) metódusokkal járul hozzá az információkhoz. Az alábbi példák a `motion.pptx` három‑parancsos útvonalát használják. Tetszőleges bemenet esetén először keresse meg a kívánt hatást, és ellenőrizze a parancstípusokat és a pontszámot, mielőtt index szerint szerkesztené.

### **Parancsok és koordináták olvasása**

Olvassa be az útvonalat változtatás nélkül. Az End és CloseLoop parancsoknak nincs szükségük pontokra, így engedélyezze a null ponttömböt.

A kimenet minden numerikus parancstípust párosít a relatív‑koordináta‑jelzővel, mielőtt megjelenítené a pontokat. Ez lehetővé teszi, hogy a végpontot az eltolástól megkülönböztesse a módosítás előtt. A görbe három pontot listáz, míg a jelen fájl egyenes vonala csak egyet.

```java
import com.aspose.slides.*;
import android.graphics.PointF;

Presentation presentation = new Presentation("motion.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    IMotionEffect motion = (IMotionEffect)effect.getBehaviors().get_Item(0);

    IMotionPath path = motion.getPath();
    for (IMotionCmdPath segment : path)
    {
        System.out.println(segment.getCommandType() + ", relative: " + segment.isRelative());
        if (segment.getPoints() != null)
            for (PointF point : segment.getPoints())
                System.out.println("X=" + point.x + ", Y=" + point.y);
    }
} finally {
    presentation.dispose();
}
```

A listázás egy kezdőpontot, egy abszolút vonalat (0.25, 0) és egy End parancsot tartalmaz.

### **Végpont módosítása**

Nyissa meg a `motion.pptx` fájlt, és cserélje le a vonal ponttömbjét a végpont eltolásához.

A bemeneti fájlban a 0‑s index a kezdő parancsot, az 1‑es index a vonalat jelöli. A vonal egyetlen pontjának cseréje a célpontot módosítja, anélkül, hogy a parancstípust, az időzítést vagy a gyűjteményben betöltött pozíciót megváltoztatná. Mivel a parancs abszolút koordinátákat használ, az új pár egy pozíciót jelöl, nem egy hozzáadott eltolást.

```java
import com.aspose.slides.*;
import android.graphics.PointF;

Presentation presentation = new Presentation("motion.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    IMotionEffect motion = (IMotionEffect)effect.getBehaviors().get_Item(0);
    motion.getPath().get_Item(1).setPoints(new PointF[] { new PointF(0.4f, 0.1f) });

    presentation.save("motion-endpoint.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

A `motion-endpoint.pptx` fájlban a vonal (0.4, 0.1)-nél ér véget; az eredeti fájl változatlan marad.

### **Szegmens cseréje**

Használja a [insert](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotionpath/#insert-int-int-android.graphics.PointF---int-boolean-) és a [removeAt](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotionpath/#removeAt-int-) metódusokat a `motion.pptx` vonalának cseréjéhez. Az beszúrás eltolja a régi vonalat a 2‑es indexre.

Ez a módszer egy parancsobjektus cseréjét mutatja be a meglévő koordináták szerkesztése helyett. Az beszúrás után a gyűjtemény ideiglenesen tartalmazza a kezdő parancsot, az új vonalat, a régi vonalat és az End parancsot. A 2‑es index eltávolítása eldobja a régi vonalat, és az új útvonal marad helyben.

```java
import com.aspose.slides.*;
import android.graphics.PointF;

Presentation presentation = new Presentation("motion.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    IMotionEffect motion = (IMotionEffect)effect.getBehaviors().get_Item(0);

    IMotionPath path = motion.getPath();
    path.insert(1, MotionCommandPathType.LineTo, new PointF[] { new PointF(0.2f, 0.1f) }, MotionPathPointsType.Corner, false);
    path.removeAt(2);

    presentation.save("motion-edited.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

A mentett útvonal továbbra is három parancsot tartalmaz, az új vonal (0.2, 0.1)-nél ér véget, az End parancs pedig az utolsó.

## **Meglévő viselkedés módosítása és ellenőrzése**

Amikor a viselkedés indexe ismeretlen, válassza ki típusa alapján. Ez a példa megnyitja a `rotation.pptx` fájlt, megtalálja az [IRotationEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/irotationeffect/) objektumot, megváltoztatja a szöget, majd a újranyitás után ellenőrzi a mentett értéket.

A típusellenőrzés lehetővé teszi, hogy a ciklus átugorja a nem forgatási viselkedéseket. A második betöltés egy külön prezentációobjektumba olvassa be a mentett fájlt, így az összehasonlítás a ténylegesen tárolt adatot vizsgálja, nem a memóriában lévő értéket. Ez a példa továbbra is azt feltételezi, hogy az ismert hatás az első a fő szekvenciában; típus szerinti kiválasztás nem feltétlenül találja meg a megfelelő hatást egy tetszőleges prezentációban.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("rotation.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    for (IBehavior behavior : effect.getBehaviors())
    {
        if (behavior instanceof IRotationEffect) {
            IRotationEffect rotation = (IRotationEffect) behavior;
            rotation.setBy(180f);
        }
    }

    presentation.save("rotation-edited.pptx", SaveFormat.Pptx);

    Presentation reopened = new Presentation("rotation-edited.pptx");
    try {
        IEffect savedEffect = reopened.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

        for (IBehavior behavior : savedEffect.getBehaviors())
        {
            if (behavior instanceof IRotationEffect) {
                IRotationEffect rotation = (IRotationEffect) behavior;
                System.out.println("Rotation preserved: " + (Math.abs(rotation.getBy() - 180f) < 0.001f));
            }
        }
    } finally {
        reopened.dispose();
    }
} finally {
    presentation.dispose();
}
```

A kimenet `Rotation preserved: true`. Alkalmazza ugyanazt a típusellenőrző mintát a többi viselkedésre is. Egy teljes megőrzési ellenőrzéshez hasonlítsa össze a célalakzatot, a hatást, a viselkedéstípusokat és sorrendet, az időzítést és az útparancsokat. Használjon numerikus tűrést a lebegőpontos értékekhez. Ismeretlen animációs felépítésű prezentáció esetén lásd a [Read Shape Animations](/slides/hu/androidjava/shape-animation/#read-shape-animations) cikket a fő és interaktív szekvenciák bejárásához.

## **Viselkedés sorrend, előbeállítások és lejátszás**

Az [IBehaviorCollection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorcollection/) sorrendje egy hatás műveleteinek tárolt sorrendje. Nem egy lejátszási lista, ahol minden viselkedés automatikusan vár a megelőzőre. Az időzítés és a környező hatás határozza meg az ütemezést. A viselkedések átfedhetnek, és ugyanazon tulajdonságon végzett műveletek kölcsönhatásba léphetnek a [getAdditive](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehavior/#getAdditive--) és a [getAccumulate](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehavior/#getAccumulate--) segítségével. Ne csak a gyűjtemény újrarendezését használja a “mozgatás, majd forgatás” ütemezéséhez; használja a kifejezett időzítést vagy külön hatásokat, ahogyan azt a [Shape Animation](/slides/hu/androidjava/shape-animation/) leírja.

A hatás [getType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffect/#getType--) és [getSubtype](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffect/#getSubtype--) leírja az előre beállított sablont. Ez nem egy teljes leírás a szerkesztett viselkedési fáról. Válassza ki a sablont és az altípust, mielőtt testre szabná a viselkedéseket: a sablon módosítása újraépítheti a gyűjteményt és eldobhatja az egyedi műveleteket. Például egy testreszabott Spin hatás Fade‑re változtatása felülírhatja a forgatási viselkedést set és filter viselkedésekkel. A gyűjteményt ellenőrizze újra a sablon vagy altípus módosítása után. A sablon viselkedéseinek törlése szintén eltávolíthatja a láthatóságot vagy inicializálást igénylő műveleteket. A példák szándékosan látható alakzatokat használnak és felcserélik a viselkedéseket; nem rekonstruálják minden sablon megvalósítását.

## **Formátum kompatibilitás**

Egy megőrzött viselkedési fa nem garantálja az azonos lejátszást minden megjelenítőben vagy exportálási renderelőben. Ellenőrizze a mentett adatokat és a renderelt kimenetet külön-külön.

| Formátum/kimenet | Mit kell ellenőrizni |
| --- | --- |
| PPTX | Elsődleges formátumként használja ezeket a példákat. Nyissa meg újra a fájlt a szerkeszthető viselkedési fa ellenőrzéséhez, majd ellenőrizze a lejátszást a célzott PowerPoint verzióban. |
| PPT | Az örökölt bináris reprezentáció eltérhet a PPTX‑től. Teszteljen egy külön mentés‑újranyitás ciklust és a lejátszást; ne vonjon le támogatási következtetést minden egyedi kombinációról a sikeres PPTX kimenet alapján. |
| PDF, PNG, JPEG és egyéb statikus dia képek | Statikus diaábrázolást tartalmaznak, nem lejátszható viselkedési idővonalat vagy garantált végső animációs képkockát. |
| [HTML5](/slides/hu/androidjava/export-to-html5/) | Le tud játszani támogatott animációkat, ha a kimeneti opciókban engedélyezett a Shape Animation. Tesztelje az egyedi kombinációkat a böngészőben. |
| [Animated GIF](/slides/hu/androidjava/convert-powerpoint-to-animated-gif/) | Renderelt képkockákat tárol, nem szerkeszthető viselkedéseket vagy kattintás‑indított interakciót. Ellenőrizze a ténylegesen renderelt mozgást. |
| [Video](/slides/hu/androidjava/convert-powerpoint-to-video/) | Animációs képkockákat renderel és videóként kódolja. A támogatás a renderelő [supported animations and effects](/slides/hu/androidjava/convert-powerpoint-to-video/#supported-animations-and-effects) listájára korlátozódik; a parancsok és interaktív események nem válnak szerkeszthető idővonallá. |

## **GYIK**

**Miért tartalmaz a hatásom viselkedéseket, mielőtt hozzáadnék bármilyet?**  
Egy előre definiált hatás létrehozhatja a háttérben lévő műveleteket. Ellenőrizze ezeket, mielőtt eldöntené, hogy a sablont kibővíti vagy a viselkedéseit lecseréli.

**A viselkedés elejére helyezése biztosan elsőként játszódik le?**  
Nem feltétlenül. A gyűjtemény sorrendje nem helyettesíti az időzítést. Ellenőrizze a késleltetéseket, az időtartamokat és a műveletek közti kölcsönhatást ugyanazon tulajdonságon.

**Miért nincs pontokkal a End parancs?**  
Az End jelöli az útvonal végét, és nem igényel koordinátákat. A fájlból beolvasott útvonal ellenőrzésekor számoljon egy null ponttömbbel.

**Elég egy sikeres körkörös mentés a lejátszás megerősítéséhez?**  
Nem. A újbóli megnyitás csak a ellenőrzött tulajdonságok megmaradását igazolja. A diavetítő vagy az animált export önálló tesztelése szükséges a vizuális viselkedés megerősítéséhez.