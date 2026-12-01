---
title: Alakzat hatások alkalmazása bemutatókban .NET-ben
linktitle: Alakzat hatás
type: docs
weight: 30
url: /hu/net/shape-effect/
keywords:
- alakzat hatás
- árnyék hatás
- tükröződés hatás
- ragyogás hatás
- lágy szegélyek hatás
- hatásformátum
- PowerPoint
- bemutató
- .NET
- C#
- Aspose.Slides
description: "Alakítsa át PPT és PPTX fájljait fejlett alakzati hatásokkal az Aspose.Slides for .NET segítségével—hozzon létre lenyűgöző, professzionális diákat másodpercek alatt."
---
## **Bevezetés**

Miközben a PowerPoint hatásai használhatók egy alakzat kiemelésére, különböznek a [kitöltésektől](/slides/hu/net/shape-formatting/#gradient-fill) vagy a körvonalaktól. A PowerPoint hatásokkal meggyőző tükröződéseket hozhat létre egy alakzaton, elterjesztheti az alakzat ragyogását stb.

![Alakzat hatás](shape-effect.png)

A PowerPoint hat hatást biztosít, amelyeket alakzatokra lehet alkalmazni. Egy vagy több hatást is alkalmazhat egy alakzatra.

Bizonyos hatáskombinációk jobban néznek ki, mint mások. Emiatt a PowerPoint a **Preset** alatt kínál lehetőségeket. A Preset opciók lényegében egy jól bevált, jó kinézetű két vagy több hatás kombinációja. Így egy előre beállítást kiválasztva nem kell időt vesztegetni a különböző hatások tesztelésével vagy kombinálásával, hogy jó kombinációt találjon.

Az Aspose.Slides a [EffectFormat](https://reference.aspose.com/slides/net/aspose.slides/effectformat/) osztály alatt biztosít tulajdonságokat és metódusokat, amelyek lehetővé teszik, hogy ugyanazokat a hatásokat alkalmazza PowerPoint előadások alakzataira.

## **Árnyékhatás alkalmazása**

Az Aspose.Slides for .NET támogatja a külső és belső árnyékokat alakzatoknál. Testreszabhatja a színüket, irányukat, távolságukat és az elmosódási sugarat, hogy illeszkedjenek a bemutató tervezéséhez.

### **Külső árnyék alkalmazása**

Használjon külső árnyékot, hogy egy kártya vagy panel kiemelkedjen a diák háttérrel szemben. Az árnyék túlnyúlik az alakzat szélein, így a benyomást kelti, hogy az alakzat a dia felett helyezkedik el. Állítsa be a színét, irányát, távolságát és elmosódási sugarát, hogy illeszkedjen a sablon világításához és stílusához.

Ez a C# kód bemutatja, hogyan alkalmazhatja a [külső árnyékhatást](https://reference.aspose.com/slides/net/aspose.slides/effectformat/outershadoweffect/) egy téglalapra:

```c#
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
shape.EffectFormat.EnableOuterShadowEffect();
shape.EffectFormat.OuterShadowEffect.ShadowColor.Color = Color.DarkGray;
shape.EffectFormat.OuterShadowEffect.Distance = 10;
shape.EffectFormat.OuterShadowEffect.Direction = 45;

presentation.Save("shadow_effect.pptx", SaveFormat.Pptx);
```

![Árnyék hatás](shadow_effect.png)

#### **Az árnyék irányának vezérlése alakzat forgatásakor**

Alapértelmezés szerint a [RotateShadowWithShape](https://reference.aspose.com/slides/net/aspose.slides.effects/ioutershadow/rotateshadowwithshape/) `true`, ezért az árnyék az alakzattal együtt fordul. Ahhoz, hogy a különböző forgatású alakzatok ugyanabból az irányból legyenek megvilágítva, állítsa ezt a tulajdonságot `false`-ra, és adja meg az árnyékoknak ugyanazt a [Direction](https://reference.aspose.com/slides/net/aspose.slides.effects/ioutershadow/direction/).

A példa két nyilat hoz létre szürke árnyékokkal, amelyek jobbra vannak eltolva (`Direction = 0`). Ezután megkettőzi a diát és mindkét nyilat 90°-kal órámérkő irányban elforgatja.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var before = presentation.Slides[0];

var left = before.Shapes.AddAutoShape(ShapeType.RightArrow, 55, 130, 110, 60);
left.FillFormat.FillType = FillType.Solid;
left.FillFormat.SolidFillColor.Color = Color.SteelBlue;
left.LineFormat.FillFormat.FillType = FillType.NoFill;

left.EffectFormat.EnableOuterShadowEffect();
var shadow = left.EffectFormat.OuterShadowEffect;
shadow.ShadowColor.Color = Color.Gray;
shadow.Direction = 0;
shadow.Distance = 42;
shadow.BlurRadius = 0;
shadow.RotateShadowWithShape = true;

var right = before.Shapes.AddClone(left);
right.X = 395;
right.EffectFormat.OuterShadowEffect.RotateShadowWithShape = false;

var after = presentation.Slides.AddClone(before);
foreach (var arrow in after.Shapes)
    arrow.Rotation = 90;

presentation.Save("arrow_shadows.pptx", SaveFormat.Pptx);
```

A második dián a bal nyíl lefelé vet árnyékot, míg a jobb nyíl továbbra is jobbra vet árnyékot. A beállított irány mindkét árnyék esetén 0° marad.

![PowerPoint megjelenítés 90°-os forgatás előtt és után. Mindkét árnyék a jobb oldalon kezd. A forgatás után az árnyék a bal nyíl alá kerül, a jobb nyíl esetén továbbra is jobbra marad.](arrow-shadow-rotation.png)

### **Belső árnyék alkalmazása**

Sablon vizuális stílusának reprodukálásakor használjon belső árnyékot, hogy a kártya vagy panel recesszív megjelenést kapjon. A külső árnyék kilóg az alakzatból és emelt hatást kölcsönöz, míg a belső árnyék az élek belsejét árnyékolja.

Hívja meg a [EnableInnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/enableinnershadoweffect/), majd konfigurálja a [InnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/innershadoweffect/). A nagyobb értékek lágyabb éleket eredményeznek.

Ez a C# példa egy világoskék kártyát hoz létre sötétszürke belső árnyékkal, és PPTX fájlként menti:

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 200, 100);
shape.FillFormat.FillType = FillType.Solid;
shape.FillFormat.SolidFillColor.Color = Color.LightBlue;
shape.LineFormat.FillFormat.FillType = FillType.NoFill;

shape.EffectFormat.EnableInnerShadowEffect();
var shadow = shape.EffectFormat.InnerShadowEffect;
shadow.ShadowColor.Color = Color.DimGray;
shadow.Direction = 225;
shadow.Distance = 7;
shadow.BlurRadius = 6;

presentation.Save("inner_shadow_effect.pptx", SaveFormat.Pptx);
```

![Világoskék téglalap belső árnyékkal](inner_shadow_effect.png)

A belső árnyék eltávolításához hívja meg a [DisableInnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/disableinnershadoweffect/) a alakzat effectformat objektumán.

### **Előre beállított árnyék alkalmazása, módosítása és eltávolítása**

Hívja meg a [EnablePresetShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/enablepresetshadoweffect/) és állítsa be a [Preset](https://reference.aspose.com/slides/net/aspose.slides.effects/ipresetshadow/preset/) tulajdonságot egy névvel ellátott [PresetShadowType](https://reference.aspose.com/slides/net/aspose.slides/presetshadowtype/). A stílusok váltásához módosítsa a presetet ugyanazon az alakzaton. A [DisablePresetShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disablepresetshadoweffect/) hívásával eltávolíthatja az árnyékot, miközben megőrzi a kitöltést és a körvonalat.

Ez a példa minden lépésnél megőriz egy másolatot a téglalapról. Mindkét árnyék 10 ponttal el van tolva. A 225° irány az első árnyékot a téglalap felett és balra helyezi, a 45° irány a másodikat alul és jobbra helyezi.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
presentation.SlideSize.SetSize(800, 120, SlideSizeScaleType.DoNotScale);
var shapes = presentation.Slides[0].Shapes;

var shape = shapes.AddAutoShape(ShapeType.Rectangle, 15, 30, 170, 60);
shape.FillFormat.FillType = FillType.Solid;
shape.FillFormat.SolidFillColor.Color = Color.SteelBlue;
shape.LineFormat.FillFormat.FillType = FillType.Solid;
shape.LineFormat.FillFormat.SolidFillColor.Color = Color.DarkBlue;
shape.TextFrame.Text = "No shadow";
shape.TextFrame.Paragraphs[0].ParagraphFormat.DefaultPortionFormat.FontHeight = 14;
shapes.AddClone(shape);

shape.X += 200;
shape.EffectFormat.EnablePresetShadowEffect();
var shadow = shape.EffectFormat.PresetShadowEffect;
shadow.Preset = PresetShadowType.TopLeftDropShadow;
shadow.Distance = 10;
shadow.Direction = 225;
shape.TextFrame.Text = shadow.Preset.ToString();
shapes.AddClone(shape);

shape.X += 200;
shadow.Preset = PresetShadowType.BottomRightDropShadow;
shadow.Direction = 45;
shape.TextFrame.Text = shadow.Preset.ToString();
shapes.AddClone(shape);

shape.X += 200;
shape.EffectFormat.DisablePresetShadowEffect();
shape.TextFrame.Text = "No shadow";

presentation.Save("preset_shadows.pptx", SaveFormat.Pptx);
```

| Eredeti | Első előre beállítás | Második előre beállítás | Eltávolítás után |
| :---: | :---: | :---: | :---: |
| ![No shadow](preset_shadow_original.png) | ![TopLeftDropShadow](preset_shadow_top_left.png) | ![BottomRightDropShadow](preset_shadow_bottom_right.png) | ![No shadow after removal](preset_shadow_removed.png) |

## **Tükröződés hatás alkalmazása**

Az Aspose.Slides for .NET-ben a tükröződés hatás alkalmazásához hozzáadhat tükörszerű tükröződést alakzatokhoz, beállítva olyan paramétereket, mint távolság, átlátszóság és méret. Ez a hatás javítja a bemutató esztétikáját, mivel kifinomultabb, letisztultabb megjelenést kölcsönöz az alakzatoknak. Egyszerű kóddal könnyen megvalósítható, lehetővé téve a gyors alkalmazást több elemre a konzisztens tervezés érdekében.

Ez a C# kód bemutatja, hogyan alkalmazhatja a [tükröződés hatást](https://reference.aspose.com/slides/net/aspose.slides/effectformat/reflectioneffect/) egy alakzatra:

```c#
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
shape.EffectFormat.EnableReflectionEffect();
shape.EffectFormat.ReflectionEffect.RectangleAlign = RectangleAlignment.Bottom;
shape.EffectFormat.ReflectionEffect.Direction = 90;
shape.EffectFormat.ReflectionEffect.Distance = 40;
shape.EffectFormat.ReflectionEffect.BlurRadius = 2;

presentation.Save("reflection_effect.pptx", SaveFormat.Pptx);
```

![Tükröződés hatás](reflection_effect.png)

### **A tükrözés halványulásának vezérlése**

[StartPosAlpha](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/startposalpha/) és [EndPosAlpha](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/endposalpha/) határozza meg, **hol** kezdődik és ér véget a halványulás, a távolság gradientjének százalékában. [StartReflectionOpacity](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/startreflectionopacity/) és [EndReflectionOpacity](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/endreflectionopacity/) határozza meg, **mennyire átlátszó** a tükröződés ezeknél a pozícióknál. Például 0% és 50% pozíciókkal, valamint 80% és 0% átlátszósággal a tükröződés 80% átlátszósággal kezd és a gradient felénél teljesen átlátszó lesz.

[Direction](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/direction/) állítja be azt a szöget, amelyen a tükröződés el van tolva az alakzattól. [FadeDirection](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/fadedirection/) állítja be azt a szöget, amely mentén az átlátszóság változik. A példa mind az öt tükrözést a téglalapjaik alá helyezi, és méretüket, távolságukat és elmosódásukat azonosra állítja.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
presentation.SlideSize.SetSize(720, 200, SlideSizeScaleType.DoNotScale);
var slide = presentation.Slides[0];

var settings = new (int StartPos, int EndPos, int StartOpacity, int EndOpacity, int FadeAngle)[]
{
    (0, 100, 80, 0, 90),
    (50, 100, 80, 0, 90),
    (0, 50, 80, 0, 90),
    (0, 100, 50, 25, 90),
    (0, 100, 80, 0, 0)
};

for (int i = 0; i < settings.Length; i++)
{
    var fade = settings[i];
    var x = 16 + 144 * i;
    
    var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, x, 48, 112, 62);
    shape.EffectFormat.EnableReflectionEffect();
    var reflection = shape.EffectFormat.ReflectionEffect;
    reflection.RectangleAlign = RectangleAlignment.Bottom;
    reflection.Direction = 90;
    reflection.Distance = 6;
    reflection.ScaleHorizontal = 100;
    reflection.ScaleVertical = -100;
    reflection.BlurRadius = 0;
    reflection.StartPosAlpha = fade.StartPos;
    reflection.EndPosAlpha = fade.EndPos;
    reflection.StartReflectionOpacity = fade.StartOpacity;
    reflection.EndReflectionOpacity = fade.EndOpacity;
    reflection.FadeDirection = fade.FadeAngle;
}

presentation.Save("reflection_fade.pptx", SaveFormat.Pptx);
```

![Öt felirattal ellátott téglalap egy sorban. Az első négy tükrözés lefelé halványul, az utolsó jobbra halványul.](reflection_fade.png)

A szemléltetés balról jobbra mutatja az öt beállítást.

- **Alapvonal.** Az átlátszóság 80%-ról 0%-ra csökken a tükrözés teljes magasságában.
- **Későbbi kezdés.** A felső felét 80% átlátszóságon tartja. A halványulás a középpontban kezdődik.
- **Korábbi befejezés.** A tükrözés a magasság felénél éri el a 0% átlátszóságot, így az alsó felét átlátszó.
- **Eltérő átlátszóságok.** A halványulás egész magasságra kiterjed, 50% átlátszósággal kezd és 25%-nál ér véget, így az alsó szegmenst láthatóvá teszi.
- **Vízszintes halványulás.** Hasonlítsa össze a legjobb bal oldali téglalapot az alapvonallal. Mindkét tükrözés 90°-kal lefelé van eltolva. A halványulási szöget 90°-ról 0°-ra változtatva a gradient jobbra fordul.

## **Ragyogás hatás alkalmazása**

Az Aspose.Slides for .NET-ben a ragyogás hatás alkalmazásához lágy, fénylő aurát adhat az alakzatok köré, beállítva olyan tulajdonságokat, mint a szín és a méret. Ez a hatás segít kiemelni az alakzatokat, és vonzó, figyelemfelkeltő vizuális elemet ad a bemutatónak. Könnyen implementálható minimális kóddal, javítva a diák teljes megjelenését.

Ez a C# kód bemutatja, hogyan alkalmazhatja a [ragyogás hatást](https://reference.aspose.com/slides/net/aspose.slides/effectformat/gloweffect/) egy alakzatra:

```c#
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
shape.EffectFormat.EnableGlowEffect();
shape.EffectFormat.GlowEffect.Color.Color = Color.Magenta;
shape.EffectFormat.GlowEffect.Radius = 15;

presentation.Save("glow_effect.pptx", SaveFormat.Pptx);
```

![Ragyogás hatás](glow_effect.png)

## **Lágy szegélyek hatás alkalmazása**

Az Aspose.Slides for .NET-ben a lágy szegélyek hatás alkalmazásával sima, elmosódott átmenetet hozhat létre az alakzat szegélye körül. Ez a hatás finomabb és kifinomultabb megjelenést ad, tökéletes azoknak a terveknek, amelyeknek enyhe, lágyabb megjelenésre van szükségük. Könnyen állíthatja a paramétereket, például a sugarat, hogy a kívánt hatást elérje különböző alakzatoknál a bemutatóban.

Ez a C# kód bemutatja, hogyan alkalmazhatja a [lágy szegélyeket](https://reference.aspose.com/slides/net/aspose.slides/effectformat/softedgeeffect/) egy alakzatra:

```c#
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 150);
shape.EffectFormat.EnableSoftEdgeEffect();
shape.EffectFormat.SoftEdgeEffect.Radius = 8;

presentation.Save("soft_edges_effect.pptx", SaveFormat.Pptx);
```

![Lágy szegélyek hatás](soft_edges_effect.png)

## **Elmosódás hatás alkalmazása**

Használja az alakzatelmosódást, hogy a kitöltés és a körvonal enyhén elmosódjon, miközben az alakzat szerkeszthető marad. Hívja meg a [SetBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/setblureffect/) az alakzat effectformat objektumán. A sugár pontban (1/72 hüvelyk) mérve: használjon nem negatív értéket, a nagyobb érték erősebb elmosódást eredményez. A nulla sugár változatlan megjelenést hagy.

A [Grow](https://reference.aspose.com/slides/net/aspose.slides.effects/iblur/grow/) beállítás vezérli a hatás látható határait. `false` esetén az elmosódás az eredeti festett határokra (beleértve a körvonalat) van vágva. `true` esetén az elmosódás túlnyúlhat ezeken a határokon. Egyik beállítás sem változtatja meg az alakzat pozícióját vagy méretét.

A lenti összehasonlításban ugyanazt a kitöltést, körvonalat és alakzateméretet használjuk. A felső sorban `grow = false`; az alsó sorban `grow = true`.

![Eredeti téglalap összehasonlítva 5 és 15 pontos elmosódási sugárral, a grow letiltva és engedélyezve](shape_blur_comparison.png)

Ez a C# példa egy narancssárga téglalapot hoz létre sötétkék körvonallal, 5 pontos elmosódást alkalmaz, majd a [SetBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/setblureffect/) újbóli hívásával 15 pontos elmosódásra frissíti. Mindkét elmosódott állapotot elmenti, majd a [DisableBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disableblureffect/) hívásával elmenti az alakzatot elmosódás nélkül.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 80, 160, 100);
shape.FillFormat.FillType = FillType.Solid;
shape.FillFormat.SolidFillColor.Color = Color.Orange;
shape.LineFormat.FillFormat.FillType = FillType.Solid;
shape.LineFormat.FillFormat.SolidFillColor.Color = Color.DarkBlue;
shape.LineFormat.Width = 8;

shape.EffectFormat.SetBlurEffect(5, false);
presentation.Save("shape_blur_5.pptx", SaveFormat.Pptx);

shape.EffectFormat.SetBlurEffect(15, true);
presentation.Save("shape_blur_15.pptx", SaveFormat.Pptx);

shape.EffectFormat.DisableBlurEffect();
presentation.Save("shape_blur_removed.pptx", SaveFormat.Pptx);
```

Az alakzatelmosódás egyszerre érinti a kitöltést és a körvonalat. A lágy szegélyek hatás elmosódja az alakzat szegélyeit, míg az árnyék elmosódás csak az árnyékot lágyítja. Képtranszformációs hatások a képtartalmon működnek; ez a példa közvetlenül az alakzat effectformat objektumára alkalmazza az elmosódást anélkül, hogy alakzatot képpé konvertálná.

## **Kitöltés átfedés alkalmazása**

Egy alakzat [FillFormat](https://reference.aspose.com/slides/net/aspose.slides/ishape/fillformat/) definiálja az alap kitöltést. Hívja meg a [EnableFillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/enablefilloverlayeffect/) második kitöltés hozzáadásához. Használja a [FillFormat](https://reference.aspose.com/slides/net/aspose.slides.effects/ifilloverlay/fillformat/) a [FillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/filloverlayeffect/) esetén az átfedés színének beállításához. A [Blend](https://reference.aspose.com/slides/net/aspose.slides.effects/ifilloverlay/blend/) tulajdonsága egy [FillBlendMode](https://reference.aspose.com/slides/net/aspose.slides/fillblendmode/) értéket vesz fel, amely szabályozza, hogyan kombinálódnak a két kitöltés.

A példa megtartja az eredeti kék téglalapot összehasonlításhoz. Egy másolatra szilárd korall átfedést alkalmaz, majd a következő másolaton csak a keverési módot módosítja. Az utolsó másolaton a [DisableFillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disablefilloverlayeffect/) eltávolítja az átfedést, hogy felfedje az alap kitöltést.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var shapes = presentation.Slides[0].Shapes;

var original = shapes.AddAutoShape(ShapeType.Rectangle, 10, 15, 140, 90);
original.FillFormat.FillType = FillType.Solid;
original.FillFormat.SolidFillColor.Color = Color.FromArgb(80, 140, 200);
original.LineFormat.FillFormat.FillType = FillType.NoFill;

var multiply = shapes.AddClone(original);
multiply.X = 170;
multiply.EffectFormat.EnableFillOverlayEffect();
var overlay = multiply.EffectFormat.FillOverlayEffect;
overlay.FillFormat.FillType = FillType.Solid;
overlay.FillFormat.SolidFillColor.Color = Color.FromArgb(200, 100, 80);
overlay.Blend = FillBlendMode.Multiply;

var screen = shapes.AddClone(multiply);
screen.X = 330;
screen.EffectFormat.FillOverlayEffect.Blend = FillBlendMode.Screen;

var removed = shapes.AddClone(multiply);
removed.X = 490;
removed.EffectFormat.DisableFillOverlayEffect();

presentation.Save("fill_overlay.pptx", SaveFormat.Pptx);
```

PowerPoint-ban a `Multiply` sötétíti a kék téglalapot, a `Screen` pedig világosítja. Az átfedés eltávolítása után az utolsó téglalap megegyezik az eredetivel.

![Négy téglalap PowerPointban, balról jobbra: eredeti kék, Multiply-szal sötétítve, Screen-nel világosítva, és a átfedés eltávolítása után újra kék](fill_overlay_comparison.png)

## **GYIK**

**Alkalmazhatok több hatást ugyanarra az alakzatra?**

Igen, különböző hatásokat, például árnyékot, tükröződést és ragyogást kombinálhat egyetlen alakzatra, hogy dinamikusabb megjelenést érjen el.

**Milyen alakzatokra alkalmazhatok hatásokat?**

Alkalmazhat hatásokat különféle alakzatokra, beleértve az automatikus alakzatokat, diagramokat, táblázatokat, képeket, SmartArt objektumokat, OLE objektumokat és egyebeket.

**Alkalmazhatok hatásokat csoportosított alakzatokra?**

Igen, hatásokat alkalmazhat csoportosított alakzatokra. A hatás az egész csoportra lesz alkalmazva.