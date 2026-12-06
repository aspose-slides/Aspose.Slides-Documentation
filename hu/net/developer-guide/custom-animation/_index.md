---
title: Egyéni animációs viselkedések létrehozása és módosítása .NET-ben
linktitle: Egyéni animáció
type: docs
weight: 151
url: /hu/net/custom-animation/
keywords:
- egyéni animáció
- animációs viselkedés
- mozgáspálya
- PowerPoint
- bemutató
- .NET
- C#
- Aspose.Slides
description: "Egyéni animációs viselkedések és szerkeszthető mozgáspályák létrehozása, ellenőrzése és módosítása PowerPoint bemutatókban az Aspose.Slides for .NET segítségével."
---
## **Áttekintés**

Az egyedi animációs viselkedések lehetővé teszik egy animációs hatás egyes műveleteinek szabályozását, például egy szín megváltoztatását, egy alakzat forgatását vagy egy szerkeszthető mozgáspálya követését. Ez az útmutató bemutatja, hogyan hozhatók létre és kombinálhatók a viselkedések, hogyan konfigurálható az időzítésük, hogyan vizsgálhatók és módosíthatók a meglévő animációk, valamint hogyan ellenőrizhető, hogy a tulajdonságok megmaradnak-e a bemutató mentése és újranyitása után.

Az előre definiált hatások és kattintási indítók tekintetében lásd a [Shape Animation](/slides/hu/net/shape-animation/) oldalt.

## **Ismerje meg az animációs modellt**

Az animáció a **Timeline → Sequence → Effect → Behaviors** struktúrában van szervezve:

- A dia [Timeline](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/timeline/) tartalmazza a fő sorozatát és az interaktív sorozatokat.
- Egy [ISequence](https://reference.aspose.com/slides/net/aspose.slides.animation/isequence/) tartalmaz hatásokat, amelyek különböző alakzatokra célozhatnak.
- Egy [IEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/) azonosítja a célt alakzatot, az előbeállítást, az alosztályt és a hatás időzítését.
- Az [IEffect.Behaviors](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/behaviors/) tartalmazza azokat a műveleteket, amelyek a hatást megvalósítják: színváltoztatás, mozgatás, forgatás, tulajdonság beállítása stb.

## **Egyedi viselkedések létrehozása**

Az [ISequence.AddEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/isequence/addeffect/) hívásával hozhat létre egy hatást, és hozzáférhet a [Behaviors](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/behaviors/) gyűjteményéhez. Egy előre beállított hatás automatikusan feltöltheti ezt a gyűjteményt. Tartsa meg a műveleteket, ha kiterjeszti az előbeállítást, vagy használja a [Clear](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/clear/) metódust, ha szándékosan felül szeretné írni őket.

Az [IBehaviorFactory](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/) a lent illusztrált nyolc viselkedéstípust hozza létre. A mozgás a [Build a Motion Path](#build-a-motion-path) részben szerepel. Minden létrehozási példa egy teljes program; a későbbi szerkesztési példák megadják, melyik kimeneti fájlt használják.

### **Rotation**

Használja a [CreateRotationEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createrotationeffect/) metódust a forgatás létrehozásához. A [By](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/by/) relatív szöget ad meg fokban; a [From](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/from/) és a [To](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/to/) a végpontokat határozza meg.

A példa egy Spin hatással indul, lecseréli annak előre beállított műveleteit egy forgatási viselkedésre, és két másodperces időtartamot ad ennek. A 90 fokos relatív szög egy negyedfordulatot jelent a alakzat kiinduló tájolásához képest, ezért nem szükséges kifejezett kiinduló szöget megadni.

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.Spin, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var rotation = factory.CreateRotationEffect();
rotation.By = 90f;
rotation.Timing.Duration = 2f;

effect.Behaviors.Add(rotation);

presentation.Save("rotation.pptx", SaveFormat.Pptx);
```

`rotation.pptx` egy alakzatot és egy forgatási viselkedést tartalmaz. Az alábbi gyűjtemény, időzítés és forgatás‑szerkesztési példák ezt a fájlt használják.

### **Scale**

Használja a [CreateScaleEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createscaleeffect/) metódust X/Y százalékokkal: a [From](https://reference.aspose.com/slides/net/aspose.slides.animation/iscaleeffect/from/) és a [To](https://reference.aspose.com/slides/net/aspose.slides.animation/iscaleeffect/to/) a kezdeti és végső méretet írja le, míg a [By](https://reference.aspose.com/slides/net/aspose.slides.animation/iscaleeffect/by/) egy relatív változást ad meg. Itt a 100 az eredeti méretet jelenti.

A példa mindkét dimenziót 100 %–ról 125 %-ra növeli két másodperc alatt. Azonos vízszintes és függőleges százalékok megőrzik az alakzat arányait; eltérő százalékok nyújtják a dimenziókat.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.GrowShrink, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var scale = factory.CreateScaleEffect();
scale.From = new PointF(100, 100);
scale.To = new PointF(125, 125);
scale.Timing.Duration = 2f;

effect.Behaviors.Add(scale);

presentation.Save("scale.pptx", SaveFormat.Pptx);
```

### **Color**

Válassza ki, hogyan interpolál a PowerPoint a [From](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/from/) és a [To](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/to/) kitöltőszínek között az [IColorEffect.ColorSpace](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/colorspace/) segítségével. A [ColorSpace.RGB](https://reference.aspose.com/slides/net/aspose.slides.animation/colorspace/) a vörös, zöld és kék csatornákat interpolálja. A HSL a színárnyalatot, telítettséget és fényességet használja. HSL‑nél a [IColorEffect.Direction](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/direction/) a [clockwise or counterclockwise](https://reference.aspose.com/slides/net/aspose.slides.animation/colordirection/) irányt választja a színkörön. Mindkét irány a kezdő színtől a végső színig animálja, miközben az alakzat helyben marad.

A példa a [CreateColorEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createcoloreffect/) metódust használja három téglalap kitöltésének animálásához vörösből kékre. Mindhárom egyszerre indul, és hat másodpercig tart.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

IBehaviorFactory factory = new BehaviorFactory();

var settings = new[]
{
    ("RGB", ColorSpace.RGB, ColorDirection.Clockwise),
    ("HSL clockwise", ColorSpace.HSL, ColorDirection.Clockwise),
    ("HSL counterclockwise", ColorSpace.HSL, ColorDirection.CounterClockwise)
};

int x = 30;
foreach (var (label, space, direction) in settings)
{
    var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, x, 190, 210, 120);
    shape.AddTextFrame(label);
    shape.FillFormat.FillType = FillType.Solid;
    shape.FillFormat.SolidFillColor.Color = Color.Red;

    var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.ChangeFillColor, EffectSubtype.None, EffectTriggerType.WithPrevious);
    effect.Behaviors.Clear();

    var color = factory.CreateColorEffect();
    color.Properties.Add(BehaviorProperty.FillColor);
    color.From.Color = Color.Red;
    color.To.Color = Color.Blue;
    color.ColorSpace = space;
    color.Direction = direction;
    color.Timing.Duration = 6f;
    effect.Behaviors.Add(color);
    
    x += 225;
}

presentation.Save("color-spaces.pptx", SaveFormat.Pptx);
```

Nyissa meg a `color-spaces.pptx` fájlt PowerPointban, és nyomja meg az **F5**‑öt a diavetítés indításához. Figyelje meg a kitöltéseket az átmenet közepén. Az RGB téglalap sötét lila, az óramutató járásával megegyező HSL téglalap zöld, a ellentétes irányú HSL téglalap pedig élénk magenta színt ér el.

![Three rectangles changing from red to blue in PowerPoint through dark purple, green, and magenta respectively.](color-spaces.gif)

### **Filter**

Használja a [CreateFilterEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createfiltereffect/) metódust egy törlés (wipe) kiválasztásához. A [Type](https://reference.aspose.com/slides/net/aspose.slides.animation/ifiltereffect/type/), a [Subtype](https://reference.aspose.com/slides/net/aspose.slides.animation/ifiltereffect/subtype/) és a [Reveal](https://reference.aspose.com/slides/net/aspose.slides.animation/ifiltereffect/reveal/) határozzák meg a szűrőt, az irányt és azt, hogy a alakzatot felfedje vagy elrejtse.

Ez a példa egy két másodperces törlést konfigurál, amely a jobb‑oldali irányú alosztály segítségével fedi fel az alakzatot. A szűrőbeállítások az effektuson belüli viselkedéshez tartoznak, ezért a preset eredeti műveleteinek eltávolítása után állítjuk be őket.

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.Wipe, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var filter = factory.CreateFilterEffect();
filter.Type = FilterEffectType.Wipe;
filter.Subtype = FilterEffectSubtype.Right;
filter.Reveal = FilterEffectRevealType.In;
filter.Timing.Duration = 2f;

effect.Behaviors.Add(filter);

presentation.Save("filter.pptx", SaveFormat.Pptx);
```

### **Property**

Használja a [CreatePropertyEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createpropertyeffect/) metódust az átlátszóság animálásához. A [From](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/from/), a [To](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/to/) és a [By](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/by/) karakterláncok, amelyeket a [ValueType](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/valuetype/) és a [CalcMode](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/calcmode/) értelmez. Válasszon végpontokat vagy relatív eltolást a három érték vakon történő megadása helyett.

Itt a kiválasztott attribútum az átlátszóság, és a numerikus karakterláncok a 25 % átlátszóságról a teljes átlátszóságra történő változást jelentik. A lineáris interpoláció fokozatos változást ír le ezek között az értékek között. Ha ezt a példát más attribútumra alkalmazza, válassza ki a megfelelő értéktípust és végponti értékeket.

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.Fade, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var property = factory.CreatePropertyEffect();
property.Properties.Add(BehaviorProperty.StyleOpacity);
property.ValueType = PropertyValueType.Number;
property.CalcMode = PropertyCalcModeType.Linear;
property.From = "0.25";
property.To = "1";
property.Timing.Duration = 2f;

effect.Behaviors.Add(property);

presentation.Save("property.pptx", SaveFormat.Pptx);
```

### **Set**

Használja a [CreateSetEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createseteffect/) metódust a láthatóság beállításához a [To](https://reference.aspose.com/slides/net/aspose.slides.animation/iseteffect/to/) segítségével. A set viselkedés nem interpolál a végpontok között.

A példa a láthatóság attribútumát választja, és a `visible` karakterláncot rendeli hozzá, amikor a viselkedés fut. A téglalap már látható ebben a minimális bemutatóban, így a beállítás önmagában nem feltétlenül eredményez nyilvánvaló vizuális változást. Ilyen művelet hasznos lehet egy nagyobb hatás részeként, amely egyúttal szabályozza, mikor válik az alakzat rejtetté vagy láthatóvá.

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.Appear, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var set = factory.CreateSetEffect();
set.Properties.Add(BehaviorProperty.StyleVisibility);
set.To = "visible";

effect.Behaviors.Add(set);

presentation.Save("set.pptx", SaveFormat.Pptx);
```

### **Command**

Használja a [CreateCommandEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createcommandeffect/) metódust, és konfigurálja a [Type](https://reference.aspose.com/slides/net/aspose.slides.animation/icommandeffect/type/), a [CommandString](https://reference.aspose.com/slides/net/aspose.slides.animation/icommandeffect/commandstring/) és a [ShapeTarget](https://reference.aspose.com/slides/net/aspose.slides.animation/icommandeffect/shapetarget/) értékeket. Helyezzen egy `sample.wav` nevű WAV felvételt a munkakönyvtárba. Ez a példa a [AddAudioFrameEmbedded](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addaudioframeembedded/) metódussal ágyazza be, és egy lejátszó parancsot csatol az audio kerethez.

Az audio keret egyben a hatás és a parancs célpontja. Ez összekapcsolja a lejátszási kérést a beágyazott felvétellel; egy parancssor önmagában nem határozza meg, mely médiaobjektumot kell vezérelni. A hatást úgy konfigurálják, hogy a diavetítés során kattintásra induljon.

```csharp
using System.IO;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

using var audioStream = File.OpenRead("sample.wav");
var audioFrame = slide.Shapes.AddAudioFrameEmbedded(100, 100, 40, 40, audioStream);

var effect = slide.Timeline.MainSequence.AddEffect(audioFrame, EffectType.MediaPlay, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var command = factory.CreateCommandEffect();
command.Type = CommandEffectType.Call;
command.CommandString = "play";
command.ShapeTarget = audioFrame;

effect.Behaviors.Add(command);

presentation.Save("command.pptx", SaveFormat.Pptx);
```

A mentés a `command.pptx` fájlban tárolja a parancsot; a felvételt nem játssza le. A lejátszáshoz olyan diavetítőre van szükség, amely támogatja a parancsot és annak médiacélját.

## **A viselkedésgyűjtemény kezelése**

Az [IBehaviorCollection](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/) támogatja a [Add](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/add/), [Insert](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/insert/), [Remove](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/remove/) és a [RemoveAt](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/removeat/) metódusokat. Ez a példa megnyitja a `rotation.pptx` fájlt, hozzáad egy méretezést, a forgatás elé helyezi, majd eltávolítja a forgatást. Az eltávolítás és újra beszúrás ugyanazon objektummal módosítja a tárolt pozíciót anélkül, hogy másolatot készítene.

A szerkesztések sorozata a gyűjteményt forgatás–méretezés → méretezés–forgatás → csak méretezés állapotba hozza. Az indexek az aktuális gyűjteményre vonatkoznak, így az eltávolítás a forgatás új indexét használja az átrendezés után. A végső felsorolás megerősíti, melyik viselkedés lesz mentve.

```csharp
using System;
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("rotation.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];
var behaviors = effect.Behaviors;

IBehaviorFactory factory = new BehaviorFactory();
var scale = factory.CreateScaleEffect();
scale.To = new PointF(125, 125);
scale.Timing.Duration = 2f;

behaviors.Add(scale);

behaviors.Remove(scale);
behaviors.Insert(0, scale);
behaviors.RemoveAt(1);

foreach (var behavior in behaviors)
    Console.WriteLine(behavior.GetType().Name);

presentation.Save("collection-edited.pptx", SaveFormat.Pptx);
```

A kimenet `ScaleEffect`: csak a méretezés marad meg. A gyűjtemény sorrendje önmagában nem ütemezi a viselkedéseket egymás után. A gyűjteményt csak akkor tisztítsa, ha az összes műveletet helyettesíti.

## **Viselkedés időzítésének beállítása**

Az [IBehavior.Timing](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehavior/timing/) [ITiming](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/) objektumot fed le, függetlenül a [IEffect.Timing](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/timing/)‑tól. A hatás időzítése a környező hatást ütemezi; a viselkedés időzítése egy műveletet ír le benne.

### **Időtartam, késleltetés, ismétlés és gyorsítás beállítása**

Nyissa meg a `rotation.pptx` fájlt, és állítsa be a [Duration](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/duration/) és a [TriggerDelayTime](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/triggerdelaytime/) értékeket másodpercben, majd konfigurálja a [RepeatCount](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatcount/)-ot. A [Accelerate](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/accelerate/) és a [Decelerate](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/decelerate/) a teljes időtartam tört részei; összegük legfeljebb 1 legyen.

A bemeneti fájl a forgatás‑példában létrehozott, ahol az első viselkedés ismert, hogy forgatás. Ez a példa csak ennek a viselkedésnek az időzítését módosítja; a 90‑fokos szög változatlan marad. Az, hogy a szöget és az időzítést külön kezeljük, egyszerűbbé teszi a sebesség finomhangolását anélkül, hogy újra kellene építeni az animációt.

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("rotation.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];

var rotation = (IRotationEffect)effect.Behaviors[0];
rotation.Timing.Duration = 2f;
rotation.Timing.TriggerDelayTime = 0.5f;
rotation.Timing.RepeatCount = 3f;
rotation.Timing.Accelerate = 0.2f;
rotation.Timing.Decelerate = 0.2f;

presentation.Save("timing.pptx", SaveFormat.Pptx);
```

A viselkedés két másodperces időtartamot, fél másodperces késleltetést és három ismétlést kap. Az időtartam első és utolsó 20 %-a gyorsításra és lassításra van fenntartva.

Egyéb ismétlési szabályok a [RepeatDuration](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatduration/), a [RepeatUntilEndSlide](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatuntilendslide/) és a [RepeatUntilNextClick](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatuntilnextclick/). Válasszon egy szabályt, ne engedélyezze mindegyiket egyszerre. Az [AutoReverse](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/autoreverse/) a diagramot visszafelé játssza le a forward átmenet után. A gyorsítás és lassítás folytonos változásokra vonatkozik, nem pedig diszkrét hozzárendelésekre vagy parancsokra.

## **Mozgáspálya létrehozása**

Használja a [CreateMotionEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createmotioneffect/) metódust a mozgás létrehozásához. A [From](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/from/), a [To](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/to/) és a [By](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/by/) százalékos koordinátákat vagy eltolásokat írnak le. Szerkeszthető útvonalhoz hozzon létre egy [MotionPath](https://reference.aspose.com/slides/net/aspose.slides.animation/motionpath/) objektumot, és rendelje hozzá az [IMotionEffect.Path](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/path/)-hez. Az [IMotionPath](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/) tárolja az útvonalparancsokat.

A [MotionCommandPathType](https://reference.aspose.com/slides/net/aspose.slides.animation/motioncommandpathtype/) a műveletet választja ki:

| Parancs | Pontok | Jelentés |
| --- | --- | --- |
| MoveTo | Egy | A kezdőpozíció beállítása. |
| LineTo | Egy | Egyenes szegmens mentén mozgás a végpontjáig. |
| CurveTo | Három | Követ egy köbös görbét, amelyet két vezérlőpont és egy végpont definiál. |
| CloseLoop | Nincs | Visszatérés a kezdőpozícióba. |
| End | Nincs | Az útvonal befejezése. |

A [MotionPathPointsType](https://reference.aspose.com/slides/net/aspose.slides.animation/motionpathpointstype/) a pontszerkesztési jellemzőket írja le, például sarkos vagy sima pontok. Nem helyettesíti a parancstípust. Használjon görbe ponttípust a lenti görbe‑példához, és sarokponttípust az egyenes szegmensekhez.

Az útvonal koordinátái a dia méreteihez vannak normalizálva: egy 0.25‑es X eltolás a dia szélességének egynegyedét jelenti, nem 0.25 pontot. A pozitív Y lefelé mutat. Az abszolút parancsok a koordinátarendszerben adnak meg pozíciókat; a relatív parancsok az aktuális pozícióhoz viszonyított eltolásokat. Ez különbözik az [Origin](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/origin/)-tól, amely az útvonal referenciakeretét választja, és a [PathEditMode](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/patheditmode/)-tól, amely szabályozza, hogyan mozdul el az útvonal, ha az alakzatot elmozdítják.

### **Egyenes útvonal létrehozása**

Hozzon létre egy mozgási viselkedést egy kezdőponttal, egy egyenes szegmenssel és egy végparanccsal. Az [IMotionPath.Add](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/add/) a parancstípus, a pontok, a ponttípus és a relatív‑koordináta jelző paramétereit veszi.

A kezdőparancs (0, 0)-t állít be, a vonal a (0.25, 0)-ra ér véget, így az útvonal a dia szélességének egynegyedét teszi ki vízszintesen. A végparancsnak nincs koordinátapontja. Az útvonal hozzárendelése után a mozgási viselkedés hozzáadása az effektushoz összekapcsolja az útvonalat a téglalappal.

```csharp
using System;
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.PathRight, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var motion = factory.CreateMotionEffect();
motion.Origin = MotionOriginType.Layout;
motion.Timing.Duration = 2f;

var path = new MotionPath();
path.Add(MotionCommandPathType.MoveTo, new[] { new PointF(0, 0) }, MotionPathPointsType.Auto, false);
path.Add(MotionCommandPathType.LineTo, new[] { new PointF(0.25f, 0) }, MotionPathPointsType.Corner, false);
path.Add(MotionCommandPathType.End, Array.Empty<PointF>(), MotionPathPointsType.None, false);

motion.Path = path;
effect.Behaviors.Add(motion);

presentation.Save("motion.pptx", SaveFormat.Pptx);
```

`motion.pptx` egy mozgási viselkedést három útvonalkommandossal tartalmaz. Az alábbi fájlszerkesztési példák ezt a felépítést használják.

### **Abszolút és relatív koordináták összehasonlítása**

Ez a két útvonaltárgy ugyanazt az útvonalat írja le. Az abszolút parancs (0.3, 0.1)-re ér véget; a relatív parancs (0.1, 0.1)-et ad az aktuális pozícióhoz (0.2, 0).

Mindkét útvonal ugyanannál a pontnál indul. A relatív vonal esetén az X és Y eltolást az aktuális pozícióhoz adva kapjuk a végpontot; az abszolút vonal esetén a végpontot közvetlenül olvassuk. A jelző átállítása koordináták átalakítása nélkül másik útvonalat eredményezne.

```csharp
using System.Drawing;
using Aspose.Slides.Animation;

var absolutePath = new MotionPath();
absolutePath.Add(MotionCommandPathType.MoveTo, new[] { new PointF(0.2f, 0) }, MotionPathPointsType.Auto, false);
absolutePath.Add(MotionCommandPathType.LineTo, new[] { new PointF(0.3f, 0.1f) }, MotionPathPointsType.Corner, false);

var relativePath = new MotionPath();
relativePath.Add(MotionCommandPathType.MoveTo, new[] { new PointF(0.2f, 0) }, MotionPathPointsType.Auto, false);
relativePath.Add(MotionCommandPathType.LineTo, new[] { new PointF(0.1f, 0.1f) }, MotionPathPointsType.Corner, true);
```

Rendelje hozzá az egyik útvonalat egy mozgási viselkedéshez a bemutatóban. Az utolsó logikai argumentum a relatív koordinátákat választja ki ehhez a parancshoz.

<!-- visual-explanation:custom-animation:start -->
[![Equivalent routes start at .2,0 and end at .3,.1, using either an absolute endpoint or a relative .1,.1 offset.](visual-custom-animation-2b5c03cbaedf.svg)](visual-custom-animation-2b5c03cbaedf.svg)

*Both path commands end at (0.3, 0.1). The absolute command specifies that endpoint; the relative command adds (0.1, 0.1) to the current position (0.2, 0). The diagrams show path-coordinate arithmetic, not measured slide pixels.*
<!-- visual-explanation:custom-animation:end -->

### **Vonal helyettesítése görbével**

Nyissa meg a `motion.pptx` fájlt, és cserélje le a vonalparancsot egy köbös görbére. Előbb adja meg a két vezérlőpontot, majd a végpontot.

A kezdőpozíciót az előző parancs biztosítja. Az első két pont a görbét alakítja, a harmadik a célpont; nem három egymást követő célpontról van szó. A parancstípus, a pontszerkesztés típusa és a ponttömb egyszerre történő frissítése biztosítja, hogy a szegmens összhangban legyen az új geometriával.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("motion.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];
var motion = (IMotionEffect)effect.Behaviors[0];

var path = motion.Path;
path[1].CommandType = MotionCommandPathType.CurveTo;
path[1].PointsType = MotionPathPointsType.CurveSmooth;
path[1].Points = new[] { new PointF(0.1f, 0), new PointF(0.2f, 0.1f), new PointF(0.3f, 0.1f) };

presentation.Save("curve.pptx", SaveFormat.Pptx);
```

A `curve.pptx` fájlban a három parancs továbbra is szerepel, a középső parancs most egy görbét definiál.

## **Mentett útvonal vizsgálata és szerkesztése**

Minden [IMotionCmdPath](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/) a [Points](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/points/), a [CommandType](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/commandtype/), a [PointsType](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/pointstype/) és az [IsRelative](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/isrelative/) tulajdonságokat exponálja. Az alábbi példák a `motion.pptx` háromparancsos útvonalát használják. Általános bemenet esetén keresse meg a célzott hatást, és ellenőrizze a parancstípusokat és a pontszámokat a szerkesztés előtt index szerint.

### **Parancsok és koordináták olvasása**

Olvassa be az útvonalat módosítás nélkül. Az End és CloseLoop parancsok nem igényelnek pontokat, ezért engedélyezze a null ponttömböt.

A kimenet minden parancshoz megjeleníti a relatív‑koordináta jelzőt, mielőtt felsorolja a pontjait. Ez segít megkülönböztetni a végpontot az eltolástól a módosítás előtt. Egy görbe három pontot listáz, míg a jelen fájlban egyenes vonal csak egyet.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Animation;

using var presentation = new Presentation("motion.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];
var motion = (IMotionEffect)effect.Behaviors[0];

var path = motion.Path;
foreach (var segment in path)
{
    Console.WriteLine($"{segment.CommandType}, relative: {segment.IsRelative}");
    if (segment.Points != null)
        foreach (var point in segment.Points)
            Console.WriteLine($"X={point.X}, Y={point.Y}");
}
```

A felsorolás egy kezdőpontot, egy abszolút vonalat (0.25, 0) végponttal és egy End parancsot tartalmaz.

### **Végpont módosítása**

Nyissa meg a `motion.pptx` fájlt, és cserélje le a vonal ponttömbjét a végpont áthelyezéséhez.

A bemeneti fájlban az index 0 a kezdőparancs, az index 1 a vonal. A vonal egyetlen pontjának cseréje a célpontot módosítja a parancstípus, az időzítés vagy a gyűjtemény pozíciója változtatása nélkül. Mivel a parancs abszolút koordinátákat használ, az új páros egy pozíciót határoz meg, nem egy hozzáadott eltolást.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("motion.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];

var motion = (IMotionEffect)effect.Behaviors[0];
motion.Path[1].Points = new[] { new PointF(0.4f, 0.1f) };

presentation.Save("motion-endpoint.pptx", SaveFormat.Pptx);
```

A `motion-endpoint.pptx` fájlban a vonal (0.4, 0.1)-re ér véget; az eredeti fájl változatlan marad.

### **Szegmens helyettesítése**

Használja az [Insert](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/insert/) és a [RemoveAt](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/removeat/) metódusokat a vonal helyettesítéséhez a `motion.pptx` fájlban. Az beszúrás a régi vonalat a 2‑es indexre tolja.

Ez bemutatja egy parancsobjektum helyettesítését a meglévő koordináták szerkesztése helyett. Beszúrás után a gyűjtemény ideiglenesen a kezdőparancsot, az új vonalat, a régi vonalat és az End parancsot tartalmazza. A 2‑es index eltávolítása a régi vonalat eldobja, az új útvonalat pedig megőrzi.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("motion.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];
var motion = (IMotionEffect)effect.Behaviors[0];

var path = motion.Path;
path.Insert(1, MotionCommandPathType.LineTo, new[] { new PointF(0.2f, 0.1f) }, MotionPathPointsType.Corner, false);
path.RemoveAt(2);

presentation.Save("motion-edited.pptx", SaveFormat.Pptx);
```

A mentett útvonal továbbra is három parancsot tartalmaz, az új vonal (0.2, 0.1)-re végződik, az End parancs a végén áll.

## **Meglévő viselkedés módosítása és ellenőrzése**

Ha a viselkedés indexe ismeretlen, válassza ki típusa alapján. Ez a példa megnyitja a `rotation.pptx` fájlt, megtalálja az [IRotationEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/)‑et, módosítja a szöget, majd a fájl újranyitása után ellenőrzi a mentett értéket.

A típusellenőrzés lehetővé teszi, hogy a ciklus átugorja a nem forgatásos viselkedéseket. A második betöltés egy külön bemutatóobjektumba olvassa a mentett fájlt, így az összehasonlítás a megmaradt adatot ellenőrzi, nem pedig a memóriában még létező értéket. Ez a példa továbbra is feltételezi, hogy a ismert hatás az első a fő sorozatban; a típus szerinti kiválasztás nem biztos, hogy egy tetszőleges prezentációban a helyes hatást találja meg.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("rotation.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];

foreach (var behavior in effect.Behaviors)
{
    if (behavior is IRotationEffect rotation)
        rotation.By = 180f;
}

presentation.Save("rotation-edited.pptx", SaveFormat.Pptx);

using var reopened = new Presentation("rotation-edited.pptx");
var savedEffect = reopened.Slides[0].Timeline.MainSequence[0];

foreach (var behavior in savedEffect.Behaviors)
{
    if (behavior is IRotationEffect rotation)
        Console.WriteLine($"Rotation preserved: {Math.Abs(rotation.By - 180f) < 0.001f}");
}
```

A kimenet `Rotation preserved: True`. Alkalmazza ugyanazt a típusellenőrzési mintát más viselkedéseknél is. Teljes megőrzési ellenőrzéshez hasonlítsa össze a célt alakzatot, a hatást, a viselkedéstípusokat és sorrendet, az időzítést és az útvonalparancsokat. A lebegőpontos értékekhez használjon numerikus toleranciát. Ismeretlen animációs felépítésű prezentációhoz tekintse meg a [Read Shape Animations](/slides/hu/net/shape-animation/#read-shape-animations) oldalt a fő és interaktív sorozatok bejárásához.

## **Viselkedési sorrend, előbeállítások és lejátszás**

Az [IBehaviorCollection](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/) sorrendje egy hatás műveleteinek tárolt sorrendje. Nem egy lejátszási lista, ahol minden viselkedés automatikusan vár a megelőzőre. Az időzítés és a környező hatás határozza meg a ütemezést. A viselkedések átfedhetnek, és ugyanazon tulajdonságon végzett műveletek egymással kölcsönhatásba léphetnek az [Additive](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehavior/additive/) és az [Accumulate](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehavior/accumulate/) segítségével. Ne csak a gyűjtemény átrendezésével ütemezze a „mozgatás, majd forgatás” szekvenciát; használjon explicít időzítést vagy külön hatásokat, ahogy a [Shape Animation](/slides/hu/net/shape-animation/) leírja.

A hatás [Type](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/type/) és [Subtype](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/subtype/) a presetet határozza meg. Ezek nem teljes leírása egy szerkesztett viselkedési fának. Válassza ki a presetet és az alosztályt, mielőtt a viselkedéseket testreszabná: a preset módosítása újraépítheti a gyűjteményt, és eldobhatja az egyéni műveleteket. Például egy egyedi Spin hatás Fade‑re cserélése felülírhatja a forgatási viselkedést set‑ és filter‑viselkedésekkel. A preset vagy alosztály módosítása után ellenőrizze újra a gyűjmentet. A preset viselkedéseinek törlése eltávolíthatja a láthatóságot vagy az inicializálást igénylő műveleteket is. A példák szándékosan látható alakzatokat használnak, és a viselkedéseket cserélik; nem építik újra minden preset megvalósítását.

## **Formátum kompatibilitás**

A megőrzött viselkedési fa nem garantálja az azonos lejátszást minden nézőben vagy exportálási renderben. Ellenőrizze a mentett adatokat és a renderelt kimenetet külön-külön.

| Formátum vagy kimenet | Mit kell ellenőrizni |
| --- | --- |
| PPTX | Elsődleges formátum a példákhoz. Nyissa meg újra a fájlt a szerkeszthető viselkedési fa ellenőrzéséhez, majd tesztelje a lejátszást a kívánt PowerPoint verzióban. |
| PPT | A régi bináris formátum eltérhet a PPTX‑től. Végezzen külön mentés‑újranyitás és lejátszási tesztet; ne feltételezze a támogatást minden egyedi kombinációra a sikeres PPTX‑kimenet alapján. |
| PDF, PNG, JPEG és egyéb statikus diaképek | Statikus diát tartalmaznak, nem lejátszható viselkedési idővonalat vagy garantált véganimációs keretet. |
| [HTML5](/slides/hu/net/export-to-html5/) | Lejátszhatja a támogatott animációkat, ha az exportálási beállításokban engedélyezve van a shape animation. Tesztelje az egyedi kombinációkat a böngészőben. |
| [Animated GIF](/slides/hu/net/convert-powerpoint-to-animated-gif/) | Renderelt kereteket tárol, nem szerkeszthető viselkedéseket vagy kattintás‑indított interakciót. Ellenőrizze a tényleges renderelt mozgást. |
| [Video](/slides/hu/net/convert-powerpoint-to-video/) | Rendereli az animációs kereteket, és videóként kódolja. A támogatás korlátozott a renderelő [supported animations and effects](/slides/hu/net/convert-powerpoint-to-video/#supported-animations-and-effects) alapján; a parancsok és interaktív események nem válnak szerkeszthető idővonalához. |

## **GYIK**

**Miért tartalmaz a hatás viselkedéseket, mielőtt bármit hozzáadnék?**

Az előre definiált hatás létrehozása generálhatja a mögöttes műveleteket. Ellenőrizze őket, mielőtt eldöntené, hogy kibővíti a presetet vagy helyettesíti a viselkedéseket.

**Ha a viselkedést a lista elejére helyezzük, először lejátszódik?**

Nem feltétlenül. A gyűjtemény sorrendje nem helyettesíti az időzítést. Ellenőrizze a késleltetéseket, időtartamokat és ugyanazon tulajdonságon végzett műveletek kölcsönhatását.

**Miért nincs pontja az End parancsnak?**

Az End jelöli az útvonal végét, ezért nincs szükség koordinátákra. Útvonal olvasásakor ellenőrizze a null ponttömböt.

**Elég egy sikeres körút a lejátszás megerősítéséhez?**

Nem. Az újbóli megnyitás csak a ellenőrzött tulajdonságok megmaradását igazolja. Tesztelje a diavetítő vagy az animált export külön-külön a vizuális viselkedés megerősítéséhez.