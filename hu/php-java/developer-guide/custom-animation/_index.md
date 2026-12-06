---
title: Egyéni animációs viselkedések létrehozása és módosítása PHP-ben
linktitle: Egyéni animáció
type: docs
weight: 151
url: /hu/php-java/custom-animation/
keywords:
- egyéni animáció
- animációs viselkedés
- mozgásútvonal
- PowerPoint
- prezentáció
- PHP
- Aspose.Slides
description: "Egyéni animációs viselkedések és szerkeszthető mozgásútvonalak létrehozása, ellenőrzése és módosítása PowerPoint prezentációkban az Aspose.Slides for PHP via Java segítségével."
---
## **Áttekintés**

Az egyéni animációs viselkedések lehetővé teszik, hogy szabályozz egyedi műveleteket egy animációs effektuson belül, például szín módosítását, alakzat forgatását vagy szerkeszthető mozgáspálya követését. Ez az útmutató bemutatja, hogyan hozhatsz létre és kombinálhatsz viselkedéseket, hogyan konfigurálhatod azok időzítését, hogyan vizsgálhatod és módosíthatod a meglévő animációkat, és hogyan ellenőrizheted, hogy a tulajdonságaik megmaradnak-e a prezentáció mentése és újranyitása után.

Előre definiált effektusok és kattintási indítók esetén lásd a [Alakzat Animáció](/slides/hu/php-java/shape-animation/) oldalát.

## **Értsd meg az animációs modellt**

Az animáció a **Timeline → Sequence → Effect → Behaviors** struktúrában van szervezve:

- Minden diának van egy idővonala, amely tartalmazza a fő sorozatát és az interaktív sorozatokat.
- Egy [Sorozat](https://reference.aspose.com/slides/php-java/aspose.slides/sequence/) tartalmaz effektusokat, amelyek különböző alakzatokra célozhatnak.
- Egy [Effektus](https://reference.aspose.com/slides/php-java/aspose.slides/effect/) azonosítja a célalakzatot, az előre beállított sablont, az altípust és az effektus időzítését.
- Az [Effect::getBehaviors](https://reference.aspose.com/slides/php-java/aspose.slides/effect/#getBehaviors) által visszaadott kollekció tartalmazza azokat a műveleteket, amelyek megvalósítják az effektust: szín módosítása, mozgatás, forgatás, tulajdonság beállítása stb.

## **Egyedi viselkedések létrehozása**

Hívja a [Sequence::addEffect](https://reference.aspose.com/slides/php-java/aspose.slides/sequence/#addEffect) metódust egy effektus létrehozásához, és a [getBehaviors](https://reference.aspose.com/slides/php-java/aspose.slides/effect/#getBehaviors) kollekció eléréséhez. Egy előre beállított sablon automatikusan feltöltheti ezt a kollekciót. Tartsa meg a műveleteket a sablon bővítésekor, vagy használja a [clear](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/#clear) metódust, ha szándékosan helyettesíti őket.

A [BehaviorFactory](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/) nyolc viselkedéstípust hoz létre, amely az alább illusztrált. A mozgás a [Mozgásútvonal létrehozása](#build-a-motion-path) szakaszban van lefedve. Minden kódrészlet tartalmazza az importokat, és feltételezi, hogy a PHP/Java Bridge és az Aspose.Slides PHP könyvtár betöltve van. A későbbi szerkesztési példák megadják, melyik kimeneti fájlt használják.

### **Forgatás**

Használja a [createRotationEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createRotationEffect) metódust egy forgatás létrehozásához. A [getBy](https://reference.aspose.com/slides/php-java/aspose.slides/rotationeffect/#getBy) relatív szöget ad meg fokban; a [getFrom](https://reference.aspose.com/slides/php-java/aspose.slides/rotationeffect/#getFrom) és a [getTo](https://reference.aspose.com/slides/php-java/aspose.slides/rotationeffect/#getTo) a végpontokat határozzák meg.

A példa egy Spin effektussal kezd, lecseréli annak előre beállított műveleteit egy forgatási viselkedésre, és a műveletnek két másodperces időtartamot ad. A 90 fokos relatív szög a kiinduló orientáció negyed fordulatát jelenti, ezért nem szükséges explicit kiinduló szög.

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\EffectSubtype;
use aspose\slides\EffectTriggerType;
use aspose\slides\EffectType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$baseDirectory = getcwd();

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 100, 100, 160, 80);

    $effect = $slide->getTimeline()->getMainSequence()->addEffect($shape, EffectType::Spin, EffectSubtype::None, EffectTriggerType::OnClick);
    $effect->getBehaviors()->clear();

    $factory = new BehaviorFactory();
    $rotation = $factory->createRotationEffect();
    $rotation->setBy(90);
    $rotation->getTiming()->setDuration(2);

    $effect->getBehaviors()->add($rotation);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "rotation.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

`rotation.pptx` egy alakzatot és egy forgatási viselkedést tartalmaz. Az alábbi példák a kollekciót, időzítést és a forgatás szerkesztését is ezzel a fájllal mutatják.

### **Méretezés**

Használja a [createScaleEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createScaleEffect) metódust X/Y százalékokkal: a [getFrom](https://reference.aspose.com/slides/php-java/aspose.slides/scaleeffect/#getFrom) és a [getTo](https://reference.aspose.com/slides/php-java/aspose.slides/scaleeffect/#getTo) a kezdő és végső méretet írja le, míg a [getBy](https://reference.aspose.com/slides/php-java/aspose.slides/scaleeffect/#getBy) egy relatív változást ír le. Itt a 100 az eredeti méretet jelenti.

A példa mindkét dimenziót 100 %‑ról 125 %‑ra növeli két másodperc alatt. Azonos vízszintes és függőleges százalékok megtartják az alakzat arányait; eltérő százalékok egyik dimenziót jobban nyújtanak, mint a másikat.

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\EffectSubtype;
use aspose\slides\EffectTriggerType;
use aspose\slides\EffectType;
use aspose\slides\Point2DFloat;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$baseDirectory = getcwd();

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 100, 100, 160, 80);

    $effect = $slide->getTimeline()->getMainSequence()->addEffect($shape, EffectType::GrowShrink, EffectSubtype::None, EffectTriggerType::OnClick);
    $effect->getBehaviors()->clear();

    $factory = new BehaviorFactory();
    $scale = $factory->createScaleEffect();
    $initialSize = new Point2DFloat(100, 100);
    $scale->setFrom($initialSize);
    $targetSize = new Point2DFloat(125, 125);
    $scale->setTo($targetSize);
    $scale->getTiming()->setDuration(2);

    $effect->getBehaviors()->add($scale);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "scale.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

### **Szín**

Válassza ki, hogyan interpolál a PowerPoint a [getFrom](https://reference.aspose.com/slides/php-java/aspose.slides/coloreffect/#getFrom) és a [getTo](https://reference.aspose.com/slides/php-java/aspose.slides/coloreffect/#getTo) kitöltőszínek között a [ColorEffect::setColorSpace](https://reference.aspose.com/slides/php-java/aspose.slides/coloreffect/#setColorSpace) segítségével. A [ColorSpace::RGB](https://reference.aspose.com/slides/php-java/aspose.slides/colorspace/) interpolálja a vörös, zöld és kék csatornákat. A HSL a színárnyalatot, telítettséget és fényességet használja. HSL esetén a [ColorEffect::setDirection](https://reference.aspose.com/slides/php-java/aspose.slides/coloreffect/#setDirection) a [clockwise or counterclockwise](https://reference.aspose.com/slides/php-java/aspose.slides/colordirection/) irányt választja a színkerék körül. Mindkét irány a kezdő színről a végső színre játszik, miközben az alakzat helyben marad.

A példa a [createColorEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createColorEffect) segítségével animálja három téglalap kitöltését pirosról kékre. Mindhárom egyszerre indul és hat másodpercig fut.

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\BehaviorProperty;
use aspose\slides\ColorDirection;
use aspose\slides\ColorSpace;
use aspose\slides\EffectSubtype;
use aspose\slides\EffectTriggerType;
use aspose\slides\EffectType;
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$baseDirectory = getcwd();

$red = new Java("java.awt.Color", 255, 0, 0);
$blue = new Java("java.awt.Color", 0, 0, 255);

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $factory = new BehaviorFactory();

    $labels = ["RGB", "HSL clockwise", "HSL counterclockwise"];
    $spaces = [ColorSpace::RGB, ColorSpace::HSL, ColorSpace::HSL];
    $directions = [ColorDirection::Clockwise, ColorDirection::Clockwise, ColorDirection::CounterClockwise];

    $x = 30;
    foreach ($labels as $i => $label) {
        $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, $x, 190, 210, 120);
        $shape->addTextFrame($label);
        $shape->getFillFormat()->setFillType(FillType::Solid);
        $shape->getFillFormat()->getSolidFillColor()->setColor($red);

        $effect = $slide->getTimeline()->getMainSequence()->addEffect($shape, EffectType::ChangeFillColor, EffectSubtype::None, EffectTriggerType::WithPrevious);
        $effect->getBehaviors()->clear();

        $color = $factory->createColorEffect();
        $color->getProperties()->add(BehaviorProperty::getFillColor()->getValue());
        $color->getFrom()->setColor($red);
        $color->getTo()->setColor($blue);
        $color->setColorSpace($spaces[$i]);
        $color->setDirection($directions[$i]);
        $color->getTiming()->setDuration(6);
        $effect->getBehaviors()->add($color);

        $x += 225;
    }

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "color-spaces.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

Nyissa meg a `color-spaces.pptx` fájlt a PowerPointban, és nyomja meg a **F5**‑öt a diavetítés elindításához. Figyelje a kitöltéseket a átmenet közepén. Az RGB téglalap sötét lilán, az óramutató járásával megegyező HSL téglalap zöldön, a ellentétes irányú HSL téglalap élénk magentán halad keresztül.

![Három téglalap, amely pirosról kékre változik a PowerPointban, sötét lila, zöld és magenta színeken keresztül.](color-spaces.gif)

### **Szűrő**

Használja a [createFilterEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createFilterEffect) metódust egy törlés kiválasztásához. A [getType](https://reference.aspose.com/slides/php-java/aspose.slides/filtereffect/#getType), a [getSubtype](https://reference.aspose.com/slides/php-java/aspose.slides/filtereffect/#getSubtype) és a [getReveal](https://reference.aspose.com/slides/php-java/aspose.slides/filtereffect/#getReveal) meghatározza a szűrőt, irányt és azt, hogy a alakzatot felfedje vagy elrejtse.

Ez a példa egy két másodperces törlést konfigurál, amely a jobb irányú altípussal felfedi az alakzatot. A szűrő beállítások a viselkedés részei az effektuson belül, ezért a preset eredeti műveletei eltávolítása után kerülnek konfigurálásra.

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\EffectSubtype;
use aspose\slides\EffectTriggerType;
use aspose\slides\EffectType;
use aspose\slides\FilterEffectRevealType;
use aspose\slides\FilterEffectSubtype;
use aspose\slides\FilterEffectType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$baseDirectory = getcwd();

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 100, 100, 160, 80);

    $effect = $slide->getTimeline()->getMainSequence()->addEffect($shape, EffectType::Wipe, EffectSubtype::None, EffectTriggerType::OnClick);
    $effect->getBehaviors()->clear();

    $factory = new BehaviorFactory();
    $filter = $factory->createFilterEffect();
    $filter->setType(FilterEffectType::Wipe);
    $filter->setSubtype(FilterEffectSubtype::Right);
    $filter->setReveal(FilterEffectRevealType::In);
    $filter->getTiming()->setDuration(2);

    $effect->getBehaviors()->add($filter);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "filter.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

### **Tulajdonság**

Használja a [createPropertyEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createPropertyEffect) metódust az átlátszóság animálásához. A [getFrom](https://reference.aspose.com/slides/php-java/aspose.slides/propertyeffect/#getFrom), a [getTo](https://reference.aspose.com/slides/php-java/aspose.slides/propertyeffect/#getTo) és a [getBy](https://reference.aspose.com/slides/php-java/aspose.slides/propertyeffect/#getBy) karakterláncok a [getValueType](https://reference.aspose.com/slides/php-java/aspose.slides/propertyeffect/#getValueType) és a [getCalcMode](https://reference.aspose.com/slides/php-java/aspose.slides/propertyeffect/#getCalcMode) alapján kerülnek értelmezésre. Válasszon végpontokat vagy relatív eltolást, ahelyett, hogy mindhárom értéket egyszerre állítaná be.

Itt a kiválasztott attribútum az átlátszóság, és a numerikus karakterláncok a 25 % átlátszóságtól a teljes átlátszóságig terjedő változást jelentik. A lineáris interpoláció fokozatos változást ír le ezek között az értékek között. Ha ezt a példát más attribútumra alkalmazza, válasszon az attribútumhoz megfelelő értéktípust és végpont értékeket.

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\BehaviorProperty;
use aspose\slides\EffectSubtype;
use aspose\slides\EffectTriggerType;
use aspose\slides\EffectType;
use aspose\slides\Presentation;
use aspose\slides\PropertyCalcModeType;
use aspose\slides\PropertyValueType;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$baseDirectory = getcwd();

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 100, 100, 160, 80);

    $effect = $slide->getTimeline()->getMainSequence()->addEffect($shape, EffectType::Fade, EffectSubtype::None, EffectTriggerType::OnClick);
    $effect->getBehaviors()->clear();

    $factory = new BehaviorFactory();
    $property = $factory->createPropertyEffect();
    $property->getProperties()->add(BehaviorProperty::getStyleOpacity()->getValue());
    $property->setValueType(PropertyValueType::Number);
    $property->setCalcMode(PropertyCalcModeType::Linear);
    $property->setFrom("0.25");
    $property->setTo("1");
    $property->getTiming()->setDuration(2);

    $effect->getBehaviors()->add($property);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "property.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

### **Beállítás**

Használja a [createSetEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createSetEffect) metódust a láthatóság hozzárendeléséhez a [getTo](https://reference.aspose.com/slides/php-java/aspose.slides/seteffect/#getTo) segítségével. A set viselkedés nem interpolál a végpontok között.

A példa a láthatóság attribútumot választja, és a viselkedés futása során a `visible` karakterláncot rendeli hozzá. A téglalap már látható ebben a minimális prezentációban, így a hozzárendelés önmagában nem biztos, hogy nyilvánvaló vizuális változást eredményez. Ilyen művelet hasznos lehet egy nagyobb effektus részét képezve, amely egyben szabályozza, mikor válik az alakzat rejtetté vagy láthatóvá.

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\BehaviorProperty;
use aspose\slides\EffectSubtype;
use aspose\slides\EffectTriggerType;
use aspose\slides\EffectType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$baseDirectory = getcwd();

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 100, 100, 160, 80);

    $effect = $slide->getTimeline()->getMainSequence()->addEffect($shape, EffectType::Appear, EffectSubtype::None, EffectTriggerType::OnClick);
    $effect->getBehaviors()->clear();

    $factory = new BehaviorFactory();
    $set = $factory->createSetEffect();
    $set->getProperties()->add(BehaviorProperty::getStyleVisibility()->getValue());
    $set->setTo("visible");

    $effect->getBehaviors()->add($set);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "set.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

### **Parancs**

Használja a [createCommandEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createCommandEffect) metódust, és konfigurálja a [getType](https://reference.aspose.com/slides/php-java/aspose.slides/commandeffect/#getType), a [getCommandString](https://reference.aspose.com/slides/php-java/aspose.slides/commandeffect/#getCommandString) és a [getShapeTarget](https://reference.aspose.com/slides/php-java/aspose.slides/commandeffect/#getShapeTarget) értékeket. Helyezzen egy `sample.wav` nevű WAV felvételt a munkakönyvtárba. Ez a példa a [addAudioFrameEmbedded](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addAudioFrameEmbedded) segítségével beágyazza, és egy lejátszási parancsot csatol a hangkerethez.

A hangkeret egyszerre az effektus célja és a parancs célja. Ez összekapcsolja a lejátszási kérést a beágyazott felvétellel; egy parancs karakterlánc önmagában nem határozza meg, melyik médiaobjektumot kell vezérelni. Az effektust úgy konfigurálják, hogy a diavetítés során kattintásra induljon.

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\CommandEffectType;
use aspose\slides\EffectSubtype;
use aspose\slides\EffectTriggerType;
use aspose\slides\EffectType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$baseDirectory = getcwd();

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $audioPath = $baseDirectory . DIRECTORY_SEPARATOR . "sample.wav";
    $audioStream = new Java("java.io.FileInputStream", $audioPath);
    try {
        $audioFrame = $slide->getShapes()->addAudioFrameEmbedded(100, 100, 40, 40, $audioStream);

        $effect = $slide->getTimeline()->getMainSequence()->addEffect($audioFrame, EffectType::MediaPlay, EffectSubtype::None, EffectTriggerType::OnClick);
        $effect->getBehaviors()->clear();

        $factory = new BehaviorFactory();
        $command = $factory->createCommandEffect();
        $command->setType(CommandEffectType::Call);
        $command->setCommandString("play");
        $command->setShapeTarget($audioFrame);

        $effect->getBehaviors()->add($command);

        $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "command.pptx", SaveFormat::Pptx);
    } finally {
        $audioStream->close();
    }
} finally {
    $presentation->dispose();
}
```

A mentés a `command.pptx` fájlba tárolja a parancsot; a felvételt nem játssza le. A lejátszáshoz olyan diavetítési lejátszóra van szükség, amely támogatja a parancsot és annak médiacélját.

## **A viselkedésgyűjtemény kezelése**

A [BehaviorCollection](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/) támogatja a [add](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/#add), [insert](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/#insert), [remove](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/#remove) és a [removeAt](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/#removeAt) metódusokat. Ez a példa megnyitja a `rotation.pptx` fájlt, hozzáad egy méretezést, a forgatás elé helyezi, és eltávolítja a forgatást. Ugyanazon objektum eltávolítása és újbóli beszúrása megváltoztatja a tárolt pozíciót anélkül, hogy másolatot készítene.

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\Point2DFloat;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$baseDirectory = getcwd();

$presentation = new Presentation($baseDirectory . DIRECTORY_SEPARATOR . "rotation.pptx");
try {
    $effect = $presentation->getSlides()->get_Item(0)->getTimeline()->getMainSequence()->get_Item(0);
    $behaviors = $effect->getBehaviors();

    $factory = new BehaviorFactory();
    $scale = $factory->createScaleEffect();
    $targetSize = new Point2DFloat(125, 125);
    $scale->setTo($targetSize);
    $scale->getTiming()->setDuration(2);

    $behaviors->add($scale);

    $behaviors->remove($scale);
    $behaviors->insert(0, $scale);
    $behaviors->removeAt(1);

    $behaviorCount = java_values($behaviors->getCount());
    for ($i = 0; $i < $behaviorCount; $i++) {
        $behavior = $behaviors->get_Item($i);
        echo java_values($behavior->getClass()->getSimpleName()) . PHP_EOL;
    }

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "collection-edited.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

A kimenet `ScaleEffect`: csak a méretezés maradt meg. A kollekció sorrendje önmagában nem ütemezi a viselkedéseket egymás után. A kollekciót csak akkor törölje, ha az összes műveletet helyettesíti.

## **Viselkedés időzítésének konfigurálása**

Egy viselkedésnek saját [Timing](https://reference.aspose.com/slides/php-java/aspose.slides/timing/) objektuma van, amely független az [Effect::getTiming](https://reference.aspose.com/slides/php-java/aspose.slides/effect/#getTiming) által visszaadott időzítéstől. Az effektus időzítése ütemezi a körülvevő effektust; a viselkedés időzítése egy műveletet ír le benne.

### **Időtartam, késleltetés, ismétlés és gyorsítás beállítása**

Nyissa meg a `rotation.pptx` fájlt, és állítsa be a [getDuration](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getDuration) által visszaadott időtartamot, valamint a [getTriggerDelayTime](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getTriggerDelayTime) által visszaadott indító késleltetést másodpercben, majd konfigurálja az ismétlésszámot a [setRepeatCount](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#setRepeatCount) segítségével. A [getAccelerate](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getAccelerate) és a [getDecelerate](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getDecelerate) a időtartam hányadosai; összege legfeljebb 1 legyen.

A bemeneti fájl a forgatás példában létrehozott fájl, ahol az első viselkedés ismert, hogy forgatás. Ez a példa csak ennek a viselkedésnek az időzítését módosítja; a 90‑fokos szög változatlan marad. A szög és az időzítés szétválasztása megkönnyíti a tempó állítását az animáció újbóli felépítése nélkül.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$baseDirectory = getcwd();

$presentation = new Presentation($baseDirectory . DIRECTORY_SEPARATOR . "rotation.pptx");
try {
    $effect = $presentation->getSlides()->get_Item(0)->getTimeline()->getMainSequence()->get_Item(0);

    $rotation = $effect->getBehaviors()->get_Item(0);
    $rotation->getTiming()->setDuration(2);
    $rotation->getTiming()->setTriggerDelayTime(0.5);
    $rotation->getTiming()->setRepeatCount(3);
    $rotation->getTiming()->setAccelerate(0.2);
    $rotation->getTiming()->setDecelerate(0.2);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "timing.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

A viselkedés két másodperces időtartammal, félmásodperces késleltetéssel és 3‑as ismétlésszámmal rendelkezik. Időtartamának az első és utolsó 20 %-a gyorsításra és lassításra van fenntartva.

Egyéb ismétlési szabályok közé tartozik a [getRepeatDuration](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getRepeatDuration), a [getRepeatUntilEndSlide](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getRepeatUntilEndSlide) és a [getRepeatUntilNextClick](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getRepeatUntilNextClick); válasszon egy szabályt, ahelyett, hogy mindet egyszerre engedélyezné. A [getAutoReverse](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getAutoReverse) a forward áthaladás után visszafelé játssza le az animációt. A gyorsítás és lassítás folytonos változásokra vonatkozik, nem pedig diszkrét hozzárendelésekre vagy parancsokra.

## **Mozgásútvonal létrehozása**

Használja a [createMotionEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createMotionEffect) metódust a mozgás létrehozásához. A [getFrom](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#getFrom), a [getTo](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#getTo) és a [getBy](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#getBy) százalékos koordinátákat vagy eltolásokat ír le. Szerkeszthető útvonalhoz hozza létre a [MotionPath](https://reference.aspose.com/slides/php-java/aspose.slides/motionpath/) objektumot, és rendelje hozzá a [MotionEffect::setPath](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#setPath) segítségével. A [MotionPath](https://reference.aspose.com/slides/php-java/aspose.slides/motionpath/) tárolja az útparancsokat.

[MotionCommandPathType](https://reference.aspose.com/slides/php-java/aspose.slides/motioncommandpathtype/) választja ki a műveletet:

| Parancs | Pontok | Jelentés |
| --- | --- | --- |
| MoveTo | Egy | Kezdő pozíció beállítása. |
| LineTo | Egy | Egyenes szakaszon mozog a végpontjáig. |
| CurveTo | Három | Követ egy köbös görbét, amelyet két vezérlőpont és egy végpont definiál. |
| CloseLoop | Nincs | Visszatér a kezdő pozícióba. |
| End | Nincs | Befejezi az útvonalat. |

A [MotionPathPointsType](https://reference.aspose.com/slides/php-java/aspose.slides/motionpathpointstype/) leírja a pontszerkesztési jellemzőket, például sarok‑ vagy sima pontokat. Nem helyettesíti a parancstípust. Használjon görbepont típust a lentebb szereplő görbe példához, és sarokpont típust az egyenes szakaszokhoz.

Az útvonal koordinátái a dia méreteihez vannak normalizálva: a 0.25‑os X eltolás a dia szélességének egynegyedét jelenti, nem 0.25 pontot. A pozitív Y lefelé folyik. Az abszolút parancsok a koordinátarendszerben határozzák meg a pozíciókat; a relatív parancsok az aktuális pozícióhoz képest adnak eltolást. Ez különáll attól, hogy a [getOrigin](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#getOrigin) melyik referenciakeretet választja, és a [getPathEditMode](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#getPathEditMode) hogyan mozgatja az útvonalat az alakzat mozgatásakor.

### **Egyenes útvonal létrehozása**

Hozzon létre egy mozgásviselkedést egy kezdőponttal, egy egyenes szakaszsal és egy befejező paranccsal. A [MotionPath::add](https://reference.aspose.com/slides/php-java/aspose.slides/motionpath/#add) a parancstípust, a pontjait, a ponttípust és a relatív‑koordináta jelzőt veszi át.

A kezdőparancs (0, 0)-t állít be, a vonal (0.25, 0)-ra végződik, ez a útvonal egy negyed diákszélességű horizontális eltolást ad. A záróparancsnak nincsenek koordinátapontjai. Miután az útvonal hozzárendelésre került, a mozgásviselkedés hozzáadása az effektushoz összeköti ezt az útvonalat a téglalappal.

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\EffectSubtype;
use aspose\slides\EffectTriggerType;
use aspose\slides\EffectType;
use aspose\slides\MotionCommandPathType;
use aspose\slides\MotionOriginType;
use aspose\slides\MotionPath;
use aspose\slides\MotionPathPointsType;
use aspose\slides\Point2DFloat;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$baseDirectory = getcwd();

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 100, 100, 160, 80);

    $effect = $slide->getTimeline()->getMainSequence()->addEffect($shape, EffectType::PathRight, EffectSubtype::None, EffectTriggerType::OnClick);
    $effect->getBehaviors()->clear();

    $factory = new BehaviorFactory();
    $motion = $factory->createMotionEffect();
    $motion->setOrigin(MotionOriginType::Layout);
    $motion->getTiming()->setDuration(2);

    $path = new MotionPath();
    $startPoints = [new Point2DFloat(0, 0)];
    $path->add(MotionCommandPathType::MoveTo, $startPoints, MotionPathPointsType::Auto, false);
    $endPoints = [new Point2DFloat(0.25, 0)];
    $path->add(MotionCommandPathType::LineTo, $endPoints, MotionPathPointsType::Corner, false);
    $path->add(MotionCommandPathType::End, [], MotionPathPointsType::None, false);

    $motion->setPath($path);
    $effect->getBehaviors()->add($motion);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "motion.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

`motion.pptx` egy mozgásviselkedést tartalmaz három útparancssal. Az alábbi fájlszerkesztési példák ezt a struktúrát használják.

### **Abszolút és relatív koordináták összehasonlítása**

Ez a két útvonal-objektum ugyanazt az útvonalat írja le. Az abszolút parancs (0.3, 0.1)-re ér véget; a relatív parancs (0.1, 0.1)-et ad hozzá az aktuális pozícióhoz (0.2, 0).

Mindkét út ugyanonnan indul. A relatív vonal esetén az X és Y eltolásokat hozzá kell adni a jelenlegi pozícióhoz, hogy megkapjuk a végpontot; az abszolút vonal esetén a végpontot közvetlenül olvassuk. A jelző cseréje a koordináták átalakítása nélkül más útvonalat eredményezne.

```php
use aspose\slides\MotionCommandPathType;
use aspose\slides\MotionPath;
use aspose\slides\MotionPathPointsType;
use aspose\slides\Point2DFloat;

$absolutePath = new MotionPath();
$absoluteStart = [new Point2DFloat(0.2, 0)];
$absolutePath->add(MotionCommandPathType::MoveTo, $absoluteStart, MotionPathPointsType::Auto, false);
$absoluteEnd = [new Point2DFloat(0.3, 0.1)];
$absolutePath->add(MotionCommandPathType::LineTo, $absoluteEnd, MotionPathPointsType::Corner, false);

$relativePath = new MotionPath();
$relativeStart = [new Point2DFloat(0.2, 0)];
$relativePath->add(MotionCommandPathType::MoveTo, $relativeStart, MotionPathPointsType::Auto, false);
$relativeOffset = [new Point2DFloat(0.1, 0.1)];
$relativePath->add(MotionCommandPathType::LineTo, $relativeOffset, MotionPathPointsType::Corner, true);
```

Rendelje hozzá bármelyik útvonalat egy mozgásviselkedéshez a prezentációban. A végső logikai argumentum a relatív koordinátákat választja ki az adott parancshoz.

<!-- visual-explanation:custom-animation:start -->
[![Egyenlő útvonalak kezdődnek .2,0-nál és végződnek .3,.1-nél, akár abszolút végpontot, akár relatív .1,.1 eltolást használva.](visual-custom-animation-2b5c03cbaedf.svg)](visual-custom-animation-2b5c03cbaedf.svg)

*Mindkét útparancs (0.3, 0.1)-nél ér véget. A diagramok az útkoordináta‑aritmetikát mutatják, nem a diákszélességen mért pixeleket.*
<!-- visual-explanation:custom-animation:end -->

### **Vonal cseréje görbére**

Nyissa meg a `motion.pptx` fájlt, és cserélje le a vonalparancsot egy köbös görbére. Először adja meg a két vezérlőpontot, majd a végpontot.

A kezdőpozíciót az előző parancs biztosítja. Az első két pont formálja a görbét, a harmadik pedig a célpontját; ezek nem három egymást követő célpontok. A parancstípus, a pontszerkesztési típus és a ponttömb együttes frissítése biztosítja, hogy a szegmens megfelelően illeszkedjen az új geometriához.

```php
use aspose\slides\MotionCommandPathType;
use aspose\slides\MotionPathPointsType;
use aspose\slides\Point2DFloat;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$baseDirectory = getcwd();

$presentation = new Presentation($baseDirectory . DIRECTORY_SEPARATOR . "motion.pptx");
try {
    $effect = $presentation->getSlides()->get_Item(0)->getTimeline()->getMainSequence()->get_Item(0);
    $motion = $effect->getBehaviors()->get_Item(0);

    $path = $motion->getPath();
    $path->get_Item(1)->setCommandType(MotionCommandPathType::CurveTo);
    $path->get_Item(1)->setPointsType(MotionPathPointsType::CurveSmooth);
    $curvePoints = [new Point2DFloat(0.1, 0), new Point2DFloat(0.2, 0.1), new Point2DFloat(0.3, 0.1)];
    $path->get_Item(1)->setPoints($curvePoints);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "curve.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

A `curve.pptx` útvonalában továbbra is három parancs van; a középső parancs most egy görbét definiál.

## **Mentett útvonal ellenőrzése és szerkesztése**

Minden [MotionCmdPath](https://reference.aspose.com/slides/php-java/aspose.slides/motioncmdpath/) a [getPoints](https://reference.aspose.com/slides/php-java/aspose.slides/motioncmdpath/#getPoints), a [getCommandType](https://reference.aspose.com/slides/php-java/aspose.slides/motioncmdpath/#getCommandType), a [getPointsType](https://reference.aspose.com/slides/php-java/aspose.slides/motioncmdpath/#getPointsType) és az [isRelative](https://reference.aspose.com/slides/php-java/aspose.slides/motioncmdpath/#isRelative) metódusokkal rendelkezik. Az alábbi példák a `motion.pptx` ismert háromparancsos útvonalát használják. Tetszőleges bemenet esetén először keresse meg a kívánt effektust, és ellenőrizze a parancstípusokat és a pontszámot, mielőtt index alapján módosítaná.

### **Parancsok és koordináták olvasása**

Olvassa be az útvonalat módosítás nélkül. A vég- és a close‑loop parancsoknak nincs pontjuk, ezért egy null ponttömbet is engedélyezni kell.

A kimenet minden numerikus parancstípust párosít a relatív‑koordináta jelzőjével, mielőtt felsorolná a pontjait. Ez lehetővé teszi, hogy a végpontot az eltolástól megkülönböztesse, mielőtt módosítaná az útvonalat. A görbe három pontot listáz, míg ebben a fájlban a egyenes vonal csak egyet tartalmaz.

```php
use aspose\slides\Presentation;

$baseDirectory = getcwd();

$presentation = new Presentation($baseDirectory . DIRECTORY_SEPARATOR . "motion.pptx");
try {
    $effect = $presentation->getSlides()->get_Item(0)->getTimeline()->getMainSequence()->get_Item(0);
    $motion = $effect->getBehaviors()->get_Item(0);

    $path = $motion->getPath();
    $commandCount = java_values($path->getCount());
    for ($i = 0; $i < $commandCount; $i++) {
        $segment = $path->get_Item($i);
        $commandType = java_values($segment->getCommandType());
        $relative = java_values($segment->isRelative()) ? "true" : "false";
        echo $commandType . ", relative: " . $relative . PHP_EOL;
        $points = $segment->getPoints();
        if (!java_is_null($points)) {
            foreach ($points as $point) {
                echo "X=" . java_values($point->getX()) . ", Y=" . java_values($point->getY()) . PHP_EOL;
            }
        }
    }
} finally {
    $presentation->dispose();
}
```

A felsorolás egy kezdőpontot, egy abszolút vonalat (0.25, 0) és egy befejező parancsot tartalmaz.

### **Végpont módosítása**

Nyissa meg a `motion.pptx` fájlt, és cserélje le a vonal ponttömbjét, hogy megváltoztassa a végpontot.

A bemeneti fájlban a 0 index a kezdőparancs, az 1 index a vonal. A vonal egyetlen pontjának cseréje megváltoztatja a célpontját anélkül, hogy a parancstípust, az időzítést vagy a kollekcióban betöltött pozíciót módosítaná. Mivel a parancs abszolút koordinátákat használ, az új pár egy pozíciót ad meg, nem egy hozzáadott eltolást.

```php
use aspose\slides\Point2DFloat;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$baseDirectory = getcwd();

$presentation = new Presentation($baseDirectory . DIRECTORY_SEPARATOR . "motion.pptx");
try {
    $effect = $presentation->getSlides()->get_Item(0)->getTimeline()->getMainSequence()->get_Item(0);

    $motion = $effect->getBehaviors()->get_Item(0);
    $endPoints = [new Point2DFloat(0.4, 0.1)];
    $motion->getPath()->get_Item(1)->setPoints($endPoints);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "motion-endpoint.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

A `motion-endpoint.pptx` fájlban a vonal (0.4, 0.1)-re végződik; az eredeti fájl változatlan marad.

### **Szegmens cseréje**

Használja a [insert](https://reference.aspose.com/slides/php-java/aspose.slides/motionpath/#insert) és a [removeAt](https://reference.aspose.com/slides/php-java/aspose.slides/motionpath/#removeAt) metódusokat a `motion.pptx` vonalának cseréjéhez. Beszúráskor a régi vonal a 2‑es indexre tolódik.

Ez bemutatja, hogyan cseréljen ki egy parancsobjektumot a meglévő koordináták szerkesztése helyett. Beszúrás után a kollekció ideiglenesen a kezdőparancsot, az új vonalat, a régi vonalat és a befejező parancsot tartalmazza. Az 2‑es index eltávolítása megszünteti a régi vonalat, és az új útvonal marad helyben.

```php
use aspose\slides\MotionCommandPathType;
use aspose\slides\MotionPathPointsType;
use aspose\slides\Point2DFloat;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$baseDirectory = getcwd();

$presentation = new Presentation($baseDirectory . DIRECTORY_SEPARATOR . "motion.pptx");
try {
    $effect = $presentation->getSlides()->get_Item(0)->getTimeline()->getMainSequence()->get_Item(0);
    $motion = $effect->getBehaviors()->get_Item(0);

    $path = $motion->getPath();
    $replacementPoints = [new Point2DFloat(0.2, 0.1)];
    $path->insert(1, MotionCommandPathType::LineTo, $replacementPoints, MotionPathPointsType::Corner, false);
    $path->removeAt(2);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "motion-edited.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

A mentett útvonal továbbra is három parancsot tartalmaz, az új vonal pedig (0.2, 0.1)-re végződik, a befejező parancs pedig a végén marad.

## **Meglévő viselkedés módosítása és ellenőrzése**

Ha a viselkedés indexe ismeretlen, válassza ki típus szerint. Ez a példa megnyitja a `rotation.pptx` fájlt, megtalálja a [RotationEffect](https://reference.aspose.com/slides/php-java/aspose.slides/rotationeffect/)‑t, megváltoztatja a szöget, majd a újranyitás után ellenőrzi a mentett értéket.

A típusellenőrzés lehetővé teszi, hogy a ciklus átugorja a nem forgatás típusú viselkedéseket. A második betöltés egy külön prezentációobjektumba olvassa be a mentett fájlt, így az összehasonlítás a tartós adatokat ellenőrzi, nem a memóriában lévő értéket. Ez a példa továbbra is azt feltételezi, hogy a ismert effektus az első a fő sorozatban; típus szerinti kiválasztás nem biztosítja a helyes effektus megtalálását tetszőleges prezentációban.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$baseDirectory = getcwd();

$rotationClass = new JavaClass("com.aspose.slides.IRotationEffect");

$presentation = new Presentation($baseDirectory . DIRECTORY_SEPARATOR . "rotation.pptx");
try {
    $effect = $presentation->getSlides()->get_Item(0)->getTimeline()->getMainSequence()->get_Item(0);

    $behaviors = $effect->getBehaviors();
    $behaviorCount = java_values($behaviors->getCount());
    for ($i = 0; $i < $behaviorCount; $i++) {
        $behavior = $behaviors->get_Item($i);
        if (java_instanceof($behavior, $rotationClass)) {
            $rotation = $behavior;
            $rotation->setBy(180);
        }
    }

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "rotation-edited.pptx", SaveFormat::Pptx);

    $reopened = new Presentation($baseDirectory . DIRECTORY_SEPARATOR . "rotation-edited.pptx");
    try {
        $savedEffect = $reopened->getSlides()->get_Item(0)->getTimeline()->getMainSequence()->get_Item(0);

        $savedBehaviors = $savedEffect->getBehaviors();
        $savedBehaviorCount = java_values($savedBehaviors->getCount());
        for ($i = 0; $i < $savedBehaviorCount; $i++) {
            $behavior = $savedBehaviors->get_Item($i);
            if (java_instanceof($behavior, $rotationClass)) {
                $rotation = $behavior;
                $preserved = abs(java_values($rotation->getBy()) - 180) < 0.001;
                echo "Rotation preserved: " . ($preserved ? "true" : "false") . PHP_EOL;
            }
        }
    } finally {
        $reopened->dispose();
    }
} finally {
    $presentation->dispose();
}
```

A kimenet `Rotation preserved: true`. Alkalmazza ugyanazt a típusellenőrzési mintát más viselkedésekre is. A teljes megőrzés ellenőrzéséhez hasonlítsa össze a célalakzatot, az effektust, a viselkedéstípusokat és sorrendet, az időzítést, valamint az útparancsokat. Használjon numerikus toleranciát a lebegőpontos értékekhez. Ismeretlen animációs elrendezésű prezentáció esetén lásd a [Read Shape Animations](/slides/hu/php-java/shape-animation/#read-shape-animations) cikket a fő és interaktív sorozatok bejárásához.

## **Viselkedés sorrend, előbeállítások és lejátszás**

A [BehaviorCollection](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/) sorrendje az effektus műveleteinek tárolt sorrendje. Nem egy lejátszási lista, ahol minden viselkedés automatikusan vár a megelőzőre. Az időzítés és a körülvevő effektus határozza meg az ütemezést. A viselkedések átfedhetnek, és ugyanazon tulajdonságon végezett műveletek kölcsönhatásba léphetnek az [additive](https://reference.aspose.com/slides/php-java/aspose.slides/behavioradditivetype/) és az [accumulation](https://reference.aspose.com/slides/php-java/aspose.slides/behavioraccumulatetype/) beállítások miatt. Ne használja a kollekció újrarendezését egyedül a „mozgatás, majd forgatás” ütemezéséhez; használjon explicit időzítést vagy külön effektusokat, ahogyan azt a [Alakzat Animáció](/slides/hu/php-java/shape-animation/) leírja.

Az effektus [getType](https://reference.aspose.com/slides/php-java/aspose.slides/effect/#getType) és [getSubtype](https://reference.aspose.com/slides/php-java/aspose.slides/effect/#getSubtype) a preset-et írja le. Ezek nem adják meg a szerkesztett viselkedési fa teljes leírását. Válassza ki a preset-et és az altípust, mielőtt testre szabná a viselkedéseket: a preset módosítása újraépítheti a kollekciót és eldobhatja az egyéni műveleteket. Például egy testre szabott Spin effektus Fade‑re változtatása felcserélheti a forgatási viselkedést set és filter viselkedésekkel. A preset vagy altípus megváltoztatása után ellenőrizze újra a kollekciót. A preset viselkedéseinek törlése eltávolíthatja a láthatóvá tétel vagy inicializálás műveleteket, amelyek a preset számára szükségesek. A példák kifejezetten látható alakzatokat használnak, és a viselkedéseket cserélik; nem rekonstruálják minden preset implementációját.

## **Formátumilleszkedés**

| Formátum vagy kimenet | Mire kell ellenőrizni |
| --- | --- |
| PPTX | Alapértelmezett formátumként használja ezeket a példákat. Nyissa meg újra a szerkeszthető viselkedési fát, majd ellenőrizze a lejátszást a kívánt PowerPoint verzióban. |
| PPT | Az örökölt bináris reprezentáció eltérhet a PPTX‑től. Teszteljen külön mentés‑újranyitás és lejátszási ciklust; ne vonjon le támogatást minden egyéni kombinációra a sikeres PPTX kimenet alapján. |
| PDF, PNG, JPEG és egyéb statikus dia képek | Statikus diaábrázolást tartalmaznak, nem lejátszható viselkedési idővonalat vagy garantált végső animációs képkockát. |
| [HTML5](/slides/hu/php-java/export-to-html5/) | Támogatott animációkat tud lejátszani, ha a formaanimáció engedélyezve van az exportbeállításokban. Tesztelje az egyedi kombinációkat a böngészőben. |
| [Animated GIF](/slides/hu/php-java/convert-powerpoint-to-animated-gif/) | Renderelt képkockákat tárol, nem szerkeszthető viselkedéseket vagy kattintás‑indította interakciót. Ellenőrizze a tényleges renderelt mozgást. |
| [Video](/slides/hu/php-java/convert-powerpoint-to-video/) | Rendereli az animációs képkockákat, majd videóként kódolja. A támogatás korlátozott a renderelő [supported animations and effects](/slides/hu/php-java/convert-powerpoint-to-video/#supported-animations-and-effects) listájára; a parancsok és interaktív események nem válnak szerkeszthető idővonalá vál. |

## **GYIK**

**Miért tartalmaz az effektusom viselkedéseket, mielőtt bármilyet hozzáadnék?**

Előre definiált effektus létrehozása létrehozhatja a mögöttes műveleteket. Vizsgálja meg őket, mielőtt eldöntené, hogy a presetet bővíti vagy a viselkedéseket helyettesíti.

**Az, hogy egy viselkedést a lista elejére helyezünk, azt eredményezi, hogy először lejátszódik?**

Nem feltétlenül. A kollekció sorrendje nem helyettesíti az időzítést. Ellenőrizze a késleltetéseket, időtartamokat és a műveletek közötti kölcsönhatásokat ugyanazon tulajdonságon.

**Miért nem tartalmaz pontot a vég parancs?**

A végparancs az útvonal végét jelöli, és nem igényel koordinátákat. A fájlból beolvasott útvonal ellenőrzésekor számítson egy null ponttömbre.

**Elégséges-e egy sikeres körút a lejátszás megerősítésére?**

Nem. Az újranyitás csak a ellenőrzött tulajdonságok megőrzését igazolja. Tesztelje külön a diavetítő játékost vagy az animált exportot, hogy megerősítse a vizuális viselkedést.