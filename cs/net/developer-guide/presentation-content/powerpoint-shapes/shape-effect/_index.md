---
title: Použití efektů tvarů v prezentacích v .NET
linktitle: Efekt tvaru
type: docs
weight: 30
url: /cs/net/shape-effect/
keywords:
- efekt tvaru
- efekt stínu
- efekt odrazu
- efekt záře
- efekt měkkých okrajů
- formát efektu
- PowerPoint
- prezentace
- .NET
- C#
- Aspose.Slides
description: "Transformujte své soubory PPT a PPTX pomocí pokročilých efektů tvarů s Aspose.Slides pro .NET — vytvořte poutavé, profesionální snímky během několika vteřin."
---
## **Úvod**

Zatímco efekty v PowerPointu lze použít k zvýraznění objektu, liší se od [výplní](/slides/cs/net/shape-formatting/#gradient-fill) nebo obrysů. Pomocí efektů PowerPointu můžete vytvořit přesvědčivé odrazy na objektu, rozšířit záři objektu atd.

![Shape effect](shape-effect.png)

PowerPoint poskytuje šest efektů, které lze použít na objekty. Na objekt můžete použít jeden nebo více efektů.

Některé kombinace efektů vypadají lépe než jiné. Z tohoto důvodu má PowerPoint možnosti pod **Preset**. Možnosti Preset jsou v podstatě osvědčená kombinace dvou nebo více efektů. Tímto způsobem, výběrem předvolby, nebudete muset ztrácet čas testováním nebo kombinováním různých efektů, abyste našli vhodnou kombinaci.

Aspose.Slides poskytuje vlastnosti a metody ve třídě [EffectFormat](https://reference.aspose.com/slides/net/aspose.slides/effectformat/), které umožňují použít stejné efekty na objekty v PowerPoint prezentacích.

## **Použít efekt stínu**

Aspose.Slides for .NET podporuje vnější a vnitřní stíny pro objekty. Můžete přizpůsobit jejich barvu, směr, vzdálenost a poloměr rozostření tak, aby odpovídaly designu vaší prezentace.

### **Použít vnější stín**

Použijte vnější stín, aby karta nebo panel vynikl na pozadí snímku. Stín přesahuje okraje objektu a vytváří dojem, že je objekt vyvýšen nad snímek. Nastavte jeho barvu, směr, vzdálenost a poloměr rozostření tak, aby ladily s osvětlením a stylem vaší šablony.

Tento C# kód ukazuje, jak použít [outer shadow effect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/outershadoweffect/) na obdélník:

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

![Stínový efekt](shadow_effect.png)

#### **Řízení směru stínu při otáčení objektu**

Ve výchozím nastavení je [RotateShadowWithShape](https://reference.aspose.com/slides/net/aspose.slides.effects/ioutershadow/rotateshadowwithshape/) `true`, takže se stín otáčí spolu s objektem. Chcete‑li, aby objekty s různými otočeními vypadaly osvětlené ze stejného směru, nastavte tuto vlastnost na `false` a přiřaďte jejich stínům stejný [Direction](https://reference.aspose.com/slides/net/aspose.slides.effects/ioutershadow/direction/).

Příklad vytvoří dvě šipky se šedými stíny posunutými doprava (`Direction = 0`). Poté duplikuje snímek a otočí obě šipky o 90° po směru hodinových ručiček.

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

Na druhém snímku levá šipka vrhá svůj stín dolů, zatímco pravá šipka stále vrhá stín doprava. Nakonfigurovaný směr zůstává 0° pro oba stíny.

![PowerPoint rendering before and after a 90° rotation. Both shadows start on the right. After rotation, the shadow moves below the left arrow and stays to the right of the right arrow.](arrow-shadow-rotation.png)

### **Použít vnitřní stín**

Při reprodukci vizuálního stylu šablony použijte vnitřní stín, aby karta nebo panel získal zapuštěný vzhled. Vnější stín přesahuje mimo objekt a dává mu dojem vyvýšení, zatímco vnitřní stín stínuje vnitřek jeho okrajů.

Zavolejte [EnableInnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/enableinnershadoweffect/), poté nakonfigurujte [InnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/innershadoweffect/). Větší hodnoty vytvářejí měkčí hrany.

Tento C# příklad vytvoří světle modrou kartu s tmavě šedým vnitřním stínem a uloží ji jako soubor PPTX:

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

![Light blue rectangle with an inner shadow](inner_shadow_effect.png)

Chcete‑li odstranit vnitřní stín, zavolejte [DisableInnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/disableinnershadoweffect/) na formát efektu objektu.

### **Použít, změnit a odstranit předdefinovaný stín**

Zavolejte [EnablePresetShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/enablepresetshadoweffect/) a nastavte [Preset](https://reference.aspose.com/slides/net/aspose.slides.effects/ipresetshadow/preset/) na pojmenovaný [PresetShadowType](https://reference.aspose.com/slides/net/aspose.slides/presetshadowtype/). Chcete‑li změnit styl, změňte předvolbu na stejném objektu. Zavolejte [DisablePresetShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disablepresetshadoweffect/) pro odebrání stínu při zachování výplně a obrysu.

Tento příklad uchovává kopii obdélníku v každé fázi. Oba stíny jsou posunuty o 10 bodů. Směr 225° umisťuje první stín nad a vlevo od obdélníku, a 45° umisťuje druhý pod a vpravo.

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

| Original | First preset | Second preset | After removal |
| :---: | :---: | :---: | :---: |
| ![No shadow](preset_shadow_original.png) | ![TopLeftDropShadow](preset_shadow_top_left.png) | ![BottomRightDropShadow](preset_shadow_bottom_right.png) | ![No shadow after removal](preset_shadow_removed.png) |

## **Použít efekt odrazu**

Chcete‑li použít efekt odrazu v Aspose.Slides for .NET, můžete přidat zrcadlový odraz k objektům a upravit parametry jako vzdálenost, průhlednost a velikost. Tento efekt zvyšuje estetiku vašich prezentací tím, že objektům dodává uhlazený a sofistikovaný vzhled. Je snadno implementovatelný jednoduchým kódem, což umožňuje rychlé použití napříč více prvky pro konzistentní design.

Tento C# kód ukazuje, jak použít [reflection effect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/reflectioneffect/) na objekt:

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

![Reflection effect](reflection_effect.png)

### **Řízení zesvětlení odrazu**

[StartPosAlpha](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/startposalpha/) a [EndPosAlpha](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/endposalpha/) určují **kde** začne a skončí přechod, jako procenta vzdálenosti podél gradientu. [StartReflectionOpacity](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/startreflectionopacity/) a [EndReflectionOpacity](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/endreflectionopacity/) určují **jak neprůhledný** je odraz v daných pozicích. Například při pozicích 0 % a 50 % a neprůhlednostech 80 % a 0 % odraz začne s 80 % neprůhledností a v polovině gradientu se stane zcela průhledným.

[Direction](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/direction/) nastavuje úhel, pod kterým je odraz posunut od objektu. [FadeDirection](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/fadedirection/) určuje úhel, podél kterého se neprůhlednost mění. Příklad umístí všech pět odrazů pod jejich obdélníky a zachová stejnou měřítko, vzdálenost i rozostření.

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

![Five labeled rectangles in one row. The first four reflections fade downward and the last fades to the right.](reflection_fade.png)

Ilustrace ukazuje pět nastavení zleva doprava.

- **Základní.** Neprůhlednost klesá z 80 % na 0 % po celé výšce odrazu.
- **Pozdější začátek.** Horní polovina zůstává při 80 % neprůhlednosti. Přechod začíná v polovině výšky.
- **Dřívější konec.** Odraz dosáhne 0 % neprůhlednosti v polovině výšky, zbytek zůstane průhledný.
- **Různé neprůhlednosti.** Přechod probíhá po celé výšce, začíná při 50 % neprůhlednosti a končí při 25 %, takže spodní hrana zůstává viditelná.
- **Horizontální přechod.** Porovnejte poslední obdélník se základní na úplném levém konci. Oba odrazy jsou posunuty dolů o 90 °. Změna úhlu přechodu z 90 ° na 0 ° otáčí gradient doprava.

## **Použít efekt záře**

Chcete‑li použít efekt záře na objekt v Aspose.Slides for .NET, můžete přidat měkkou, zářivou auru kolem objektů a upravit vlastnosti jako barvu a velikost. Tento efekt pomáhá objektům vyniknout a přidává atraktivní vizuální prvek vaší prezentaci. Je snadno realizovatelný s minimálním kódem, což zlepšuje celkový vzhled vašich snímků.

Tento C# kód ukazuje, jak použít [glow effect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/gloweffect/) na objekt:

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

![Glow effect](glow_effect.png)

## **Použít efekt měkkých okrajů**

Chcete‑li použít efekt měkkých okrajů v Aspose.Slides for .NET, můžete vytvořit hladký, rozmazaný přechod kolem okrajů objektu. Tento efekt dodává jemnější a rafinovanější vzhled, ideální pro návrhy, které vyžadují jemný, měkčí vzhled. Parametry, jako je poloměr, lze snadno upravit, aby se dosáhlo požadovaného efektu na různých objektech ve vaší prezentaci.

Tento C# kód ukazuje, jak použít [soft edges](https://reference.aspose.com/slides/net/aspose.slides/effectformat/softedgeeffect/) na objekt:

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

![Soft edges effect](soft_edges_effect.png)

## **Použít efekt rozostření**

Použijte rozostření objektu ke změkčení výplně a obrysu objektu při zachování možnosti editace objektu. Zavolejte [SetBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/setblureffect/) na formát efektu objektu. Poloměr se měří v bodech (1/72 palce): použijte nezápornou hodnotu, přičemž větší hodnoty produkují silnější rozostření. Poloměr nula ponechá vzhled beze změny.

Nastavení [Grow](https://reference.aspose.com/slides/net/aspose.slides.effects/iblur/grow/) řídí viditelné ohraničení efektu. S `false` je rozostření oříznuto na původní vykreslené ohraničení, včetně obrysu. S `true` může rozostření přesahovat tato ohraničení. Žádné z nastavení nemění pozici ani rozměry objektu.

Níže uvedené srovnání používá stejnou výplň, obrys i rozměry objektu po celou dobu. Horní řada používá `grow = false`; dolní řada používá `grow = true`.

![Original rectangle compared with blur radii of 5 and 15 points, with grow disabled and enabled](shape_blur_comparison.png)

Tento C# příklad vytvoří oranžový obdélník s tmavě modrým obrysem, aplikuje 5‑bodové rozostření a poté jej aktualizuje na 15‑bodové rozostření opětovným voláním [SetBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/setblureffect/). Uloží oba rozostřené stavy, poté zavolá [DisableBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disableblureffect/) a uloží objekt bez rozostření.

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

Rozostření objektu ovlivňuje výplň i obrys společně. Efekt měkkých okrajů rozostřuje pouze okraje objektu, zatímco rozostření stínu změkčuje jen stín. Efekty transformace obrazu pracují s obsahem obrazu; tento příklad aplikuje rozostření přímo na formát efektu objektu, aniž by objekt převáděl na obrázek.

## **Použít překrytí výplní**

[FillFormat](https://reference.aspose.com/slides/net/aspose.slides/ishape/fillformat/) objektu definuje jeho základní výplň. Zavolejte [EnableFillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/enablefilloverlayeffect/) pro přidání druhé výplně. Použijte [FillFormat](https://reference.aspose.com/slides/net/aspose.slides.effects/ifilloverlay/fillformat/) efektu [FillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/filloverlayeffect/) k nastavení barvy překrytí. Jeho vlastnost [Blend](https://reference.aspose.com/slides/net/aspose.slides.effects/ifilloverlay/blend/) přijímá hodnotu [FillBlendMode](https://reference.aspose.com/slides/net/aspose.slides/fillblendmode/), která určuje, jak se dvě výplně kombinují.

Příklad zachovává originální modrý obdélník pro srovnání. Na kopii aplikuje pevné překrytí korálovým odstínem, poté na další kopii změní pouze režim prolnutí. Na poslední kopii [DisableFillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disablefilloverlayeffect/) odstraní překrytí a odhalí základní výplň.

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

V PowerPointu `Multiply` stmívá modrý obdélník a `Screen` jej zesvětluje. Po odebrání překrytí poslední obdélník odpovídá originálu.

![Four rectangles in PowerPoint, from left to right: original blue, darkened with Multiply, lightened with Screen, and blue again after removing the overlay](fill_overlay_comparison.png)

## **Často kladené otázky**

**Mohu na stejný objekt použít více efektů?**

Ano, můžete kombinovat různé efekty, jako je stín, odraz a záře, na jednom objektu a vytvořit tak dynamičtější vzhled.

**Na jaké objekty mohu aplikovat efekty?**

Efekty lze aplikovat na různé objekty, včetně automatických tvarů, grafů, tabulek, obrázků, objektů SmartArt, OLE objektů a dalších.

**Mohu aplikovat efekty na seskupené objekty?**

Ano, můžete aplikovat efekty na seskupené objekty. Efekt bude aplikován na celou skupinu.