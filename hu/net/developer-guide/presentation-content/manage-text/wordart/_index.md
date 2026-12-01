---
title: WordArt hatásokat létrehozása és alkalmazása .NET-ben
linktitle: WordArt
type: docs
weight: 110
url: /hu/net/wordart/
keywords:
- WordArt
- WordArt létrehozása
- WordArt sablon
- WordArt effektus
- árnyék effektus
- tükrözési effektus
- ragyogás effektus
- WordArt átalakítás
- 3D effektus
- külső árnyék effektus
- belső árnyék effektus
- .NET
- C#
- Aspose.Slides
description: "WordArt hatásokat hozhat létre és testreszabhat az Aspose.Slides for .NET-ben. Ez a lépésről-lépésre útmutató segít a fejlesztőknek a prezentációk professzionális szöveggel való gazdagításában C#-ban."
---
## **Áttekintés**

A WordArt hatások lehetővé teszik, hogy kitöltésekkel, körvonalakkal, árnyékokkal, tükrözésekkel, ragyogással, átalakításokkal és 3D formázással formázza a szöveget. Ez a cikk bemutatja, hogyan hozhatók létre és testreszabhatók ezek a hatások PowerPoint‑prezentációkban az Aspose.Slides for .NET használatával, a Microsoft Office telepítése nélkül.

## **Egyszerű WordArt sablon létrehozása és alkalmazása szövegre**

Az alábbi példák egyszerű WordArt stílust hoznak létre a szöveg, a betűtípus, a mintás kitöltés és a körvonal beállításával.

Minden példa új prezentációt hoz létre, és egy téglalapot ad az első diahoz; bemeneti fájl nem szükséges. Az első példa a szöveget "Aspose.Slides"-re állítja. Az alakzat pozíciója és méretei pontban vannak megadva:

```cs
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var autoShape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);
var textFrame = autoShape.TextFrame;

var portion = textFrame.Paragraphs[0].Portions[0];
portion.Text = "Aspose.Slides";
```

Állítsa a betűtípust Arial Black-ra 36 pont méretben, hogy a formázás jobban látható legyen:

```cs
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var autoShape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

var portion = autoShape.TextFrame.Paragraphs[0].Portions[0];
portion.Text = "Aspose.Slides";
portion.PortionFormat.LatinFont = new FontData("Arial Black");
portion.PortionFormat.FontHeight = 36;
```

Alkalmazzon egy [SmallGrid](https://reference.aspose.com/slides/net/aspose.slides/patternstyle/) mintát sötét narancssárga előtérrel és fehér háttérrel, majd adjon hozzá egy fekete szövegkörvonalat, 1 pont szélességgel:

```cs
using System.Drawing;
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var autoShape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

var portion = autoShape.TextFrame.Paragraphs[0].Portions[0];
portion.Text = "Aspose.Slides";
portion.PortionFormat.LatinFont = new FontData("Arial Black");
portion.PortionFormat.FontHeight = 36;

portion.PortionFormat.FillFormat.FillType = FillType.Pattern;
portion.PortionFormat.FillFormat.PatternFormat.ForeColor.Color = Color.DarkOrange;
portion.PortionFormat.FillFormat.PatternFormat.BackColor.Color = Color.White;
portion.PortionFormat.FillFormat.PatternFormat.PatternStyle = PatternStyle.SmallGrid;

portion.PortionFormat.LineFormat.Width = 1;
portion.PortionFormat.LineFormat.FillFormat.FillType = FillType.Solid;
portion.PortionFormat.LineFormat.FillFormat.SolidFillColor.Color = Color.Black;
```

Az eredményül kapott szöveg:

![Az egyszerű WordArt sablon](WordArt_template.png)

## **Más WordArt hatások alkalmazása**

Az alábbi példák bemutatják, hogyan alkalmazhatók árnyékok, tükrözések, ragyogás, átalakítások és 3D hatások a szövegre.

### **Külső árnyék hatások alkalmazása**

Egy külső árnyék mélységet ad azáltal, hogy a szöveg mögé helyez egy árnyékot. Színét, irányát, távolságát, homályos sugárát, méretezését és ferdítését testreszabhatja.

Ez a példa meghívja a [EnableOuterShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/enableoutershadoweffect/) metódust, és egy fekete árnyékot állít be 4 pont homályos sugárral, 230 fokos iránnyal és 30 pont távolsággal. A 100‑as méretezés megőrzi az árnyék méretét, míg a vízszintes ferdítés 20 fokkal dönt. Az alfa transzformáció 32 % átlátszatlanságot állít be:

```cs
using System.Drawing;
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var autoShape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

var portion = autoShape.TextFrame.Paragraphs[0].Portions[0];
portion.Text = "Aspose.Slides";
portion.PortionFormat.LatinFont = new FontData("Arial Black");
portion.PortionFormat.FontHeight = 36;

portion.PortionFormat.EffectFormat.EnableOuterShadowEffect();
portion.PortionFormat.EffectFormat.OuterShadowEffect.ShadowColor.Color = Color.Black;
portion.PortionFormat.EffectFormat.OuterShadowEffect.ScaleHorizontal = 100;
portion.PortionFormat.EffectFormat.OuterShadowEffect.ScaleVertical = 100;
portion.PortionFormat.EffectFormat.OuterShadowEffect.BlurRadius = 4;
portion.PortionFormat.EffectFormat.OuterShadowEffect.Direction = 230;
portion.PortionFormat.EffectFormat.OuterShadowEffect.Distance = 30;
portion.PortionFormat.EffectFormat.OuterShadowEffect.SkewHorizontal = 20;
portion.PortionFormat.EffectFormat.OuterShadowEffect.SkewVertical = 0;
portion.PortionFormat.EffectFormat.OuterShadowEffect.ShadowColor.ColorTransform.Add(ColorTransformOperation.SetAlpha, 0.32f);
```

Az eredményül kapott szöveg:

![A külső árnyék hatás](outer_shadow_effect.png)

{{% alert color="info" title="Note" %}}
- Ha a külső és az előre beállított árnyékot egyszerre használják, csak a külső árnyék érvényesül.
- Ha a külső és a belső árnyékot egyszerre használják, az eredmény a PowerPoint verziójától függ. Például PowerPoint 2013‑ban a hatás duplázódik, míg PowerPoint 2007‑ben csak a külső árnyék jelenik meg.
{{% /alert %}}

### **Tükrözési hatások alkalmazása**

A tükrözés egy tükörképet hoz létre a szövegről. Pozíciójának, méretezésének, homályosításának és átlátszatlanságának módosításával szabályozhatja a megjelenést.

Ez a példa meghívja a [EnableReflectionEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/enablereflectioneffect/) metódust, és függőlegesen tükrözi a tükrözést –100 % méretezéssel. 0,5 pont homályos sugárral és 4,72 pont távolsággal dolgozik. Az átlátszatlanság 60 %-ról 0,9 %-ra csökken a 0 % és 60 % közötti pozíciók között:

```cs
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var autoShape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

var portion = autoShape.TextFrame.Paragraphs[0].Portions[0];
portion.Text = "Aspose.Slides";
portion.PortionFormat.LatinFont = new FontData("Arial Black");
portion.PortionFormat.FontHeight = 36;

portion.PortionFormat.EffectFormat.EnableReflectionEffect();
portion.PortionFormat.EffectFormat.ReflectionEffect.BlurRadius = 0.5;
portion.PortionFormat.EffectFormat.ReflectionEffect.Distance = 4.72;
portion.PortionFormat.EffectFormat.ReflectionEffect.StartPosAlpha = 0f;
portion.PortionFormat.EffectFormat.ReflectionEffect.EndPosAlpha = 60f;
portion.PortionFormat.EffectFormat.ReflectionEffect.Direction = 90;
portion.PortionFormat.EffectFormat.ReflectionEffect.ScaleHorizontal = 100;
portion.PortionFormat.EffectFormat.ReflectionEffect.ScaleVertical = -100;
portion.PortionFormat.EffectFormat.ReflectionEffect.StartReflectionOpacity = 60f;
portion.PortionFormat.EffectFormat.ReflectionEffect.EndReflectionOpacity = 0.9f;
portion.PortionFormat.EffectFormat.ReflectionEffect.RectangleAlign = RectangleAlignment.BottomLeft;
```

Az eredményül kapott szöveg:

![A tükrözési hatás](reflection_effect.png)

A gradient pozíciók, átlátszatlansági értékek és elhalványulási szögek vizuális összehasonlításához lásd a [Control the Reflection Fade](/slides/hu/net/shape-effect/#control-the-reflection-fade) oldalt.

### **Ragyogási hatások alkalmazása**

A ragyogás egy lágy színes keretet ad a szöveg köré. Színét, átlátszatlanságát és sugárát módosíthatja a hatás szabályozásához.

Ez a példa meghívja a [EnableGlowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/enablegloweffect/) metódust, és egy piros ragyogást alkalmaz 54 % átlátszatlansággal és 7 pont sugárral:

```cs
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var autoShape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

var portion = autoShape.TextFrame.Paragraphs[0].Portions[0];
portion.Text = "Aspose.Slides";
portion.PortionFormat.LatinFont = new FontData("Arial Black");
portion.PortionFormat.FontHeight = 36;

portion.PortionFormat.EffectFormat.EnableGlowEffect();
portion.PortionFormat.EffectFormat.GlowEffect.Color.Color = System.Drawing.Color.Red;
portion.PortionFormat.EffectFormat.GlowEffect.Color.ColorTransform.Add(ColorTransformOperation.SetAlpha, 0.54f);
portion.PortionFormat.EffectFormat.GlowEffect.Radius = 7;
```

Az eredményül kapott szöveg:

![A ragyogási hatás](glow_effect.png)

### **WordArt átalakítások alkalmazása**

A WordArt átalakítások hajlítják, nyújtják vagy torzítják a szövegtömböt.

Állítsa a [Transform](https://reference.aspose.com/slides/net/aspose.slides/textframeformat/transform/) elemet [ArchUpPour](https://reference.aspose.com/slides/net/aspose.slides/textshapetype/) értékre, hogy a teljes szövegkeretet felfelé ívben jelenítse meg:

```cs
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var autoShape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

var textFrame = autoShape.TextFrame;
textFrame.Text = "Aspose.Slides";
textFrame.TextFrameFormat.Transform = TextShapeType.ArchUpPour;
```

Az eredményül kapott szöveg:

![A WordArt átalakítás](transform_effect.png)

{{% alert color="info" title="Note" %}}
Az Aspose.Slides for .NET előre definiált [transformation types](https://reference.aspose.com/slides/net/aspose.slides/textshapetype/) készletet biztosít.
{{% /alert %}}

### **3D hatások alkalmazása alakzatokra és szövegre**

3D hatásokat alkalmazhat egy alakzatra vagy annak szövegére. A horonyok, extrudálás, megvilágítás és a kamera beállításai szabályozzák a végső megjelenést.

Az alábbi példa a [ThreeDFormat](https://reference.aspose.com/slides/net/aspose.slides/threedformat/) segítségével körkörös horonyokat, narancssárga extrudálást és sötétvörös körvonalat ad a téglalaphoz. A horonyok méretei, az extrudálás magassága, a körvonal szélessége és a mélység pontban van megadva. Egy műanyag anyag, 40 fokkal Z‑tengely körül elforgatott kiegyensúlyozott megvilágítás és perspektíva kamera határozza meg a megjelenést:

```cs
using System.Drawing;
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var autoShape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);
autoShape.TextFrame.Text = "Aspose.Slides";

autoShape.ThreeDFormat.BevelBottom.BevelType = BevelPresetType.Circle;
autoShape.ThreeDFormat.BevelBottom.Height = 10.5;
autoShape.ThreeDFormat.BevelBottom.Width = 10.5;

autoShape.ThreeDFormat.BevelTop.BevelType = BevelPresetType.Circle;
autoShape.ThreeDFormat.BevelTop.Height = 12.5;
autoShape.ThreeDFormat.BevelTop.Width = 11;

autoShape.ThreeDFormat.ExtrusionColor.Color = Color.Orange;
autoShape.ThreeDFormat.ExtrusionHeight = 6;

autoShape.ThreeDFormat.ContourColor.Color = Color.DarkRed;
autoShape.ThreeDFormat.ContourWidth = 1.5;

autoShape.ThreeDFormat.Depth = 3;

autoShape.ThreeDFormat.Material = MaterialPresetType.Plastic;

autoShape.ThreeDFormat.LightRig.Direction = LightingDirection.Top;
autoShape.ThreeDFormat.LightRig.LightType = LightRigPresetType.Balanced;
autoShape.ThreeDFormat.LightRig.SetRotation(0, 0, 40);

autoShape.ThreeDFormat.Camera.CameraType = CameraPresetType.PerspectiveContrastingRightFacing;
```

Az eredményül kapott alakzat:

![A forma 3D hatása](shape_3D_effect.png)

Ez a példa hasonló 3D formázást alkalmaz a szövegre a [TextFrameFormat.ThreeDFormat](https://reference.aspose.com/slides/net/aspose.slides/textframeformat/threedformat/) segítségével. A kisebb horonyok a betűk széleit formázzák, míg az extrudálás és a megvilágítás mélységet ad a szövegnek:

```cs
using System.Drawing;
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var autoShape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);
var textFrame = autoShape.TextFrame;
textFrame.Text = "Aspose.Slides";

textFrame.TextFrameFormat.ThreeDFormat.BevelBottom.BevelType = BevelPresetType.Circle;
textFrame.TextFrameFormat.ThreeDFormat.BevelBottom.Height = 3.5;
textFrame.TextFrameFormat.ThreeDFormat.BevelBottom.Width = 3.5;

textFrame.TextFrameFormat.ThreeDFormat.BevelTop.BevelType = BevelPresetType.Circle;
textFrame.TextFrameFormat.ThreeDFormat.BevelTop.Height = 4;
textFrame.TextFrameFormat.ThreeDFormat.BevelTop.Width = 4;

textFrame.TextFrameFormat.ThreeDFormat.ExtrusionColor.Color = Color.Orange;
textFrame.TextFrameFormat.ThreeDFormat.ExtrusionHeight = 6;

textFrame.TextFrameFormat.ThreeDFormat.ContourColor.Color = Color.DarkRed;
textFrame.TextFrameFormat.ThreeDFormat.ContourWidth = 1.5;

textFrame.TextFrameFormat.ThreeDFormat.Depth = 3;

textFrame.TextFrameFormat.ThreeDFormat.Material = MaterialPresetType.Plastic;

textFrame.TextFrameFormat.ThreeDFormat.LightRig.Direction = LightingDirection.Top;
textFrame.TextFrameFormat.ThreeDFormat.LightRig.LightType = LightRigPresetType.Balanced;
textFrame.TextFrameFormat.ThreeDFormat.LightRig.SetRotation(0, 0, 40);

textFrame.TextFrameFormat.ThreeDFormat.Camera.CameraType = CameraPresetType.PerspectiveContrastingRightFacing;
```

Az eredményül kapott szöveg:

![A szöveg 3D hatása](text_3D_effect.png)

{{% alert color="info" title="Note" %}}
A 3D hatások szövegre vagy alakzatra való alkalmazásának és ezek kölcsönhatásának szabályait meghatározott szabályok irányítják. Tekintsen egy olyan jelenetre, amely magában foglalja a szöveget és a szöveget tartalmazó alakzatot. A 3D hatás tartalmazza az objektum 3D reprezentációját és a benne elhelyezett jelenetet.

- Ha a jelenet mind az alakzatra, mind a szövegre be van állítva, az alakzat jelenete előnyben részesül, a szöveg jelenetét pedig figyelmen kívül hagyják.
- Ha az alakzatnak nincs saját jelenete, de van 3D reprezentációja, a szöveg jelenete kerül felhasználásra.
- Ha az alakzat egyáltalán nincs 3D hatással, laposnak tekinthető, és a 3D hatás csak a szövegre kerül alkalmazásra.

Ezek a viselkedések a [ThreeDFormat.LightRig](https://reference.aspose.com/slides/net/aspose.slides/threedformat/lightrig/) és a [ThreeDFormat.Camera](https://reference.aspose.com/slides/net/aspose.slides/threedformat/camera/) tulajdonságokra vonatkoznak.
{{% /alert %}}

A szöveg lapos és olvasható maradása, miközben az alakzat 3D formázása megmarad, megtalálható a [Keep Text Flat on a 3D Shape](/slides/hu/net/3d-presentation/) oldalon, ahol összehasonlítja a beállításokat és egy teljes C# példát is láthat.

## **GYIK**

**Használhatok WordArt hatásokat különböző betűtípusokkal vagy írásrendszerekkel (például arab, kínai)?**

Igen, az Aspose.Slides for .NET támogatja az Unicode‑ot, és minden főbb betűtípussal és írásrendszerrel működik. A WordArt hatások, például az árnyék, a kitöltés és a körvonal, nyelvtől függetlenül alkalmazhatók, bár a betűtípus elérhetősége és a renderelés a rendszer betűkészletétől függhet.

**Alkalmazhatok WordArt hatásokat a dia mester elemeire?**

Igen, a WordArt hatásokat alkalmazhatja a mester diák alakzataira, beleértve a címsor‑helyőrzőket, lábléceket vagy háttér‑szöveget. A mester elrendezésében végzett módosítások minden kapcsolódó diára kihatnak.

**A WordArt hatások befolyásolják a prezentáció fájlméretét?**

Enyhén. Az árnyékok, ragyogások és színátmenetes kitöltések kissé növelhetik a fájlméretet a hozzáadott formázási metaadatok miatt, de a különbség általában elhanyagolható.

**Előnézhetem a WordArt hatások eredményét anélkül, hogy elmenteném a prezentációt?**

Igen, a WordArt‑ot tartalmazó diák renderelhetők képeként (például PNG vagy JPEG) a [ISlide.GetImage](https://reference.aspose.com/slides/net/aspose.slides/islide/getimage/) vagy az egyes alakzatok a [IShape.GetImage](https://reference.aspose.com/slides/net/aspose.slides/ishape/getimage/) segítségével. Ez lehetővé teszi az eredmény előnézetét memóriában vagy képernyőn a teljes prezentáció mentése vagy exportálása előtt.