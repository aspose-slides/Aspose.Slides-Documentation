---
title: Alakzateffektusok alkalmazása bemutatókban .NET-ben
linktitle: Alakzateffektus
type: docs
weight: 30
url: /hu/net/shape-effect/
keywords:
- alakzateffektus
- árnyék effektus
- tükröződés effektus
- fénylő effektus
- lágy szélek effektus
- effektus formátum
- PowerPoint
- bemutató
- .NET
- C#
- Aspose.Slides
description: "Alakítsa át PPT és PPTX fájljait fejlett alakzateffektusokkal az Aspose.Slides for .NET használatával—hozzon létre lenyűgöző, professzionális diákot néhány másodperc alatt."
---
## **Bevezetés**

Miközben a PowerPoint effektusokat arra lehet használni, hogy egy alakzat kitűnjön, különböznek a [kitöltésektől](/slides/hu/net/shape-formatting/#gradient-fill) vagy körvonalaktól. A PowerPoint effektusokkal meggyőző tükröződéseket hozhatunk létre egy alakzaton, szórhatjuk az alakzat fénylődését stb.

![Shape effect](shape-effect.png)

PowerPoint hat hat effektust biztosít, amelyeket alakzatokra lehet alkalmazni. Egy vagy több effektust alkalmazhat egy alakzatra.

Néhány effektuskombináció jobban néz ki, mint mások. Emiatt a PowerPoint rendelkezik **Preset** opciókkal. A Preset opciók alapvetően egy ismert, jól kinéző két vagy több effektusból álló kombinációt jelentenek. Így, egy előre beállítás kiválasztásával nem kell időt vesztegetni különböző effektusok tesztelésével vagy kombinálásával, hogy szép kombinációt találjon.

Az Aspose.Slides tulajdonságokat és metódusokat biztosít a [EffectFormat](https://reference.aspose.com/slides/net/aspose.slides/effectformat/) osztályban, amelyek lehetővé teszik, hogy ugyanazokat az effektusokat alkalmazza a PowerPoint előadásban lévő alakzatokra.

## **Árnyék effektus alkalmazása**

Az Aspose.Slides for .NET külső és belső árnyékot támogat alakzatokhoz. Testreszabhatja színüket, irányukat, távolságukat és elmosódási sugarukat, hogy megfeleljenek az előadás tervezésének.

### **Külső árnyék alkalmazása**

Használjon külső árnyékot, hogy egy kártya vagy panel kitűnjön a dia háttér előtt. Az árnyék túlmutat az alakzat szélén, így benyomást kelt, mintha az alakzat a dia felett emelkedne. Állítsa be a színét, irányát, távolságát és az elmosódási sugarat, hogy illeszkedjen a sablon megvilágításához és stílusához.

Ez a C# kód bemutatja, hogyan alkalmazza a [külső árnyék effektus](https://reference.aspose.com/slides/net/aspose.slides/effectformat/outershadoweffect/) egy téglalapra:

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

![Shadow effect](shadow_effect.png)

#### **Az árnyék irányának vezérlése alakzat forgatásakor**

Alapértelmezés szerint a [RotateShadowWithShape](https://reference.aspose.com/slides/net/aspose.slides.effects/ioutershadow/rotateshadowwithshape/) `true`, így az árnyék az alakzattal együtt fordul. Ahhoz, hogy a különböző forgatású alakzatok ugyanabból az irányból legyenek megvilágítva, állítsa ezt a tulajdonságot `false`-ra, és adja meg az árnyékaiknak ugyanazt a [Direction](https://reference.aspose.com/slides/net/aspose.slides.effects/ioutershadow/direction/).

A példa két nyilat hoz létre szürke árnyékokkal, amelyek jobbra vannak eltolva (`Direction = 0`). Ezután megkettőzi a diát, és mindkét nyilat 90°-kal óramutató járásával megegyező irányban elfordítja.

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

![PowerPoint megjelenítés 90°-os forgatás előtt és után. Mindkét árnyék jobb oldalon kezdődik. A forgatás után az árnyék a bal nyíl alá kerül, a jobb nyíl jobb oldalán marad.](arrow-shadow-rotation.png)

### **Belső árnyék alkalmazása**

Sablon vizuális stílusának reprodukálásakor használjon belső árnyékot, hogy a kártya vagy panel recesszív megjelenést kapjon. A külső árnyék az alakzat külső részére nyúlik, és emelvszerű hatást kelt, míg a belső árnyék az alakzat szélein belül árnyékol.

Hívja meg az [EnableInnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/enableinnershadoweffect/) metódust, majd konfigurálja az [InnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/innershadoweffect/)-t. A nagyobb értékek lágyabb széleket eredményeznek.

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

A belső árnyék eltávolításához hívja meg a [DisableInnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/disableinnershadoweffect/) metódust az alakzat effect formatján.

### **Előre beállított árnyék alkalmazása, módosítása és eltávolítása**

Hívja meg az [EnablePresetShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/enablepresetshadoweffect/) metódust, és állítsa a [Preset](https://reference.aspose.com/slides/net/aspose.slides.effects/ipresetshadow/preset/) értékét egy névvel ellátott [PresetShadowType](https://reference.aspose.com/slides/net/aspose.slides/presetshadowtype/)-ra. A stílusok váltásához módosítsa a presetet ugyanazon az alakzaton. A [DisablePresetShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disablepresetshadoweffect/) hívásával eltávolíthatja az árnyékot, miközben megőrzi a kitöltést és a körvonalat.

Ez a példa az egyes lépéseknél megtart egy másolatot a téglalapról. Mindkét árnyék 10 ponttal van eltolva. A 225°-os irány az első árnyékot a téglalap fölé és balra helyezi, a 45°-os irány a másodikat alulra és jobbra helyezi.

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

| Eredeti | Első előre beállított | Második előre beállított | Eltávolítás után |
| :---: | :---: | :---: | :---: |
| ![Nincs árnyék](preset_shadow_original.png) | ![Bal felső árnyék](preset_shadow_top_left.png) | ![Jobb alsó árnyék](preset_shadow_bottom_right.png) | ![Nincs árnyék eltávolítás után](preset_shadow_removed.png) |

## **Tükröződés effektus alkalmazása**

Az Aspose.Slides for .NET-ben a tükröződés effektus alkalmazásához hozzáadhat egy tükörszerű tükröződést az alakzatokhoz, beállítva olyan paramétereket, mint a távolság, átlátszóság és méret. Ez az effektus javítja az előadások esztétikáját, mivel az alakzatoknak kifinomultabb, csiszoltabb megjelenést ad. Egyszerű kóddal könnyen megvalósítható, lehetővé téve a gyors alkalmazást több elemre a konzisztens tervezés érdekében.

Ez a C# kód bemutatja, hogyan alkalmazza a [tükröződés effektus](https://reference.aspose.com/slides/net/aspose.slides/effectformat/reflectioneffect/) egy alakzatra:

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

![Tükröződés effektus](reflection_effect.png)

## **Fénylő effektus alkalmazása**

Az Aspose.Slides for .NET-ben egy alakzatra a fénylő effektus alkalmazásához puha, fényes aurát adhat az alakzatok köré, beállítva olyan tulajdonságokat, mint a szín és a méret. Ez az effektus segít kiemelni az alakzatokat, és vonzó, szemfelkeltő vizuális elemet ad az előadáshoz. Minimális kóddal könnyen megvalósítható, javítva a diák teljes megjelenését.

Ez a C# kód bemutatja, hogyan alkalmazza a [fénylő effektus](https://reference.aspose.com/slides/net/aspose.slides/effectformat/gloweffect/) egy alakzatra:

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

![Fénylő effektus](glow_effect.png)

## **Lágy szélek effektus alkalmazása**

Az Aspose.Slides for .NET-ben a lágy szélek effektus alkalmazásához létrehozhat egy sima, elmosódott átmenetet az alakzat szélei körül. Ez az effektus finomabb és kifinomultabb megjelenést kölcsönöz, tökéletes olyan tervekhez, amelyeknek enyhe, lágyabb kinézetre van szükségük. Könnyen beállíthatja a paramétereket, például a sugarat, hogy a kívánt hatást elérje a különböző alakzatoknál az előadásban.

Ez a C# kód bemutatja, hogyan alkalmazza a [lágy szélek](https://reference.aspose.com/slides/net/aspose.slides/effectformat/softedgeeffect/) egy alakzatra:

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

![Lágy szélek effektus](soft_edges_effect.png)

## **Elmosódás effektus alkalmazása**

Használja a forma elmosódás funkciót, hogy az alakzat kitöltését és körvonalát lágyítsa, miközben az alakzat szerkeszthető marad. Hívja meg a [SetBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/setblureffect/) metódust. A sugár pontban van mérve (1/72 hüvelyk): használjon nem negatív értéket, a nagyobb értékek erősebb elmosódást eredményeznek. A nulla sugár változatlan megjelenést hagy.

A [Grow](https://reference.aspose.com/slides/net/aspose.slides.effects/iblur/grow/) beállítás szabályozza az effektus látható határait. `false` esetén az elmosódás az eredeti festett határokra, beleértve a körvonalat, lesz vágva. `true` esetén az elmosódás túlnyúlhat ezekre a határokra. Egyik beállítás sem változtatja meg az alakzat helyzetét vagy méreteit.

Az alábbi összehasonlítás ugyanazt a kitöltést, körvonalat és alakzati méreteket használja minden esetben. A felső sor `grow = false`; az alsó sor `grow = true`.

![Eredeti téglalap összehasonlítva 5 és 15 pontos elmosódási sugarakkal, a grow letiltva és engedélyezve](shape_blur_comparison.png)

Ez a C# példa egy narancssárga téglalapot hoz létre sötétkék körvonallal, 5 pontos elmosódást alkalmaz, majd egy [SetBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/setblureffect/) újrahívással 15 pontos elmosódásra frissíti. Mindkét elmosódott állapotot elmenti, majd a [DisableBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disableblureffect/) hívásával elmenti az alakzatot elmosódás nélkül.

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

A forma elmosódás a kitöltést és a körvonalat együtt érinti. A lágy szélek effektus elhalványítja az alakzat széleit, míg az árnyék elmosódás csak az árnyékot lágyítja. A képek átalakítási effektusok a kép tartalmán működnek; ez a példa közvetlenül az alakzat effect formatjára alkalmaz elmosódást, alakzatot képévé alakítás nélkül.

## **Kitöltés átfedés alkalmazása**

Egy alakzat [FillFormat](https://reference.aspose.com/slides/net/aspose.slides/ishape/fillformat/) meghatározza az alap kitöltést. Hívja meg az [EnableFillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/enablefilloverlayeffect/) metódust egy második kitöltés hozzáadásához. Használja a [FillFormat](https://reference.aspose.com/slides/net/aspose.slides.effects/ifilloverlay/fillformat/)‑t a [FillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/filloverlayeffect/)‑ben, hogy beállítsa az átfedés színét. Ennek a [Blend](https://reference.aspose.com/slides/net/aspose.slides.effects/ifilloverlay/blend/) tulajdonsága egy [FillBlendMode](https://reference.aspose.com/slides/net/aspose.slides/fillblendmode/) értéket vesz fel, amely szabályozza a két kitöltés kombinációját.

A példa az eredeti kék téglalapot tartja összehasonlításként. Egy másolatra szilárd korall átfedést alkalmaz, majd a következő másolaton csak a blend módot változtatja. Az utolsó másolaton a [DisableFillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disablefilloverlayeffect/) eltávolítja az átfedést, hogy felfedje az alap kitöltést.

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

PowerPointban a `Multiply` sötétíti a kék téglalapot, a `Screen` pedig világosítja. Az átfedés eltávolítása után az utolsó téglalap megegyezik az eredetivel.

![Négy téglalap a PowerPointban, balról jobbra: eredeti kék, Multiply‑szal sötétített, Screen‑szel világosított, és a átfedés eltávolítása után ismét kék](fill_overlay_comparison.png)

## **FAQ**

**Alkalmazhatok több effektust ugyanarra az alakzatra?**

Igen, különböző effektusokat, például árnyékot, tükröződést és fénylést kombinálhat egyetlen alakzaton, hogy dinamikusabb megjelenést érjen el.

**Milyen alakzatokra alkalmazhatom az effektusokat?**

Mindenféle alakzatra alkalmazhat effektusokat, többek között autoshape‑ekre, diagramokra, táblázatokra, képekre, SmartArt objektumokra, OLE objektumokra és egyebekre.

**Alkalmazhatok effektusokat csoportos alakzatokra?**

Igen, a csoportos alakzatokra is alkalmazhat effektusokat. Az effektus az egész csoportra vonatkozik.