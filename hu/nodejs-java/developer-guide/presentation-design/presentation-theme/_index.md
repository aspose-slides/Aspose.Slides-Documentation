---
title: JavaScriptben a prezentációs sablonok kezelése
linktitle: Prezentációs sablon
type: docs
weight: 10
url: /hu/nodejs-java/presentation-theme/
keywords:
- PowerPoint sablon
- prezentációs sablon
- dia sablon
- sablon beállítása
- sablon módosítása
- sablon kezelése
- külső sablon
- THMX
- sablonszín
- további paletta
- sablon betűtípus
- sablon stílus
- sablon effekt
- PowerPoint
- OpenDocument
- prezentáció
- Node.js
- JavaScript
- Aspose.Slides
description: "Mester prezentációs sablonok JavaScriptben az Aspose.Slides for Node.js segítségével, PowerPoint fájlok létrehozása, testreszabása és konvertálása következetes márkázással."
---
## **Bevezetés**

A prezentációs sablon meghatároz egy koordinált szín-, betűtípus-, háttérstílus-, kitöltés-, vonal- és effektuskészletet. A sablonra érzékeny objektumok ezekre a megosztott definíciókra hivatkoznak ahelyett, hogy minden vizuális tulajdonságot rögzített értékként tárolnának, így egy sablonmódosítás egyszerre sok objektumot frissíthet.

Az Aspose.Slides-ban a prezentációszintű sablon a [Presentation.getMasterTheme](https://reference.aspose.com/slides/nodejs-java/aspose.slides/presentation/#getMasterTheme) segítségével érhető el. A prezentáció alacsonyabb szinteken is tartalmazhat sablonfelülírásokat. Egy mester a [MasterThemeManager.getOverrideTheme](https://reference.aspose.com/slides/nodejs-java/aspose.slides/masterthememanager/) segítségével felülírhatja a prezentációs sablont, míg egy elrendezés vagy egyedi dia felülírhatja a örökölt sablont a [BaseOverrideThemeManager.getOverrideTheme](https://reference.aspose.com/slides/nodejs-java/aspose.slides/baseoverridethememanager/) segítségével. Gyakorlatban egy dia hatékony sablonja ezen öröklődési láncon keresztül kerül feloldásra: prezentációs sablon, mester felülírás, elrendezés felülírás és dia felülírás.

![A sablon összetevői: színek, betűtípusok, háttérstílusok és effektek](theme-constituents.png)

Az alábbi szakaszok a leggyakoribb sablon-munkafolyamatokat mutatják be: sablon megtekintése, színek és betűtípusok módosítása, sablon másolása vagy alkalmazása, háttér‑ és effektusstílusok frissítése, valamint a hatékony értékek olvasása az öröklődés és a felülírások feloldása után.

## **Sablon megtekintése**

A [MasterTheme](https://reference.aspose.com/slides/nodejs-java/aspose.slides/mastertheme/) objektum a [MasterTheme.getColorScheme](https://reference.aspose.com/slides/nodejs-java/aspose.slides/mastertheme/), a [MasterTheme.getFontScheme](https://reference.aspose.com/slides/nodejs-java/aspose.slides/mastertheme/) és a [MasterTheme.getFormatScheme](https://reference.aspose.com/slides/nodejs-java/aspose.slides/mastertheme/) segítségével teszi elérhetővé a sablon színsémáját, betűtípus‑sémáját és formátumsémáját. Ezeknek a gyűjteményeknek a megtekintése a módosításuk előtt különösen hasznos, ha a prezentáció külső forrásból származik, mivel a stílusbejegyzések száma és tartalma változhat.

Az alábbi példa beolvassa a fő sablon tulajdonságait, és jelentést készít arról, hogy hány háttér-, kitöltés-, vonal‑ és effektusstílus van tárolva a sablonban:

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");

const presentation = new aspose.slides.Presentation("input.pptx");
try {
    const theme = presentation.getMasterTheme();
    
    console.log("Theme name: " + theme.getName());
    console.log("Accent 1: " + theme.getColorScheme().getAccent1().getColor());
    console.log("Major Latin font: " + theme.getFontScheme().getMajor().getLatinFont().getFontName());
    console.log("Minor Latin font: " + theme.getFontScheme().getMinor().getLatinFont().getFontName());
    console.log("Background fill styles: " + theme.getFormatScheme().getBackgroundFillStyles().size());
    console.log("Fill styles: " + theme.getFormatScheme().getFillStyles().size());
    console.log("Line styles: " + theme.getFormatScheme().getLineStyles().size());
    console.log("Effect styles: " + theme.getFormatScheme().getEffectStyles().size());
} finally {
    presentation.dispose();
}
```

Ha egy fájl több mestert használ, ne feltételezzük, hogy minden dia ugyanazzal a hatékony sablonnal rendelkezik. Tekintse meg a diához tartozó mestert, és használja az ezt követő cikkben bemutatott hatékony‑sablon munkafolyamatot, ha elrendezési vagy diafelülírások lehetnek jelen.

### **Adott színhez tartozó hatékony kitöltési és vonalstílusok lekérése**

A sablonstílusok összehasonlításához a formákra való alkalmazás nélkül, hívja meg a [createThemeEffective](https://reference.aspose.com/slides/nodejs-java/aspose.slides/baseoverridethememanager/#createThemeEffective) metódust a dia sablonkezelőjén. A kapott sablon [getFormatScheme](https://reference.aspose.com/slides/java/com.aspose.slides/ithemeeffectivedata/#getFormatScheme--) metódusával hívja meg a [getFillStyles](https://reference.aspose.com/slides/java/com.aspose.slides/iformatschemeeffectivedata/#getFillStyles-java.awt.Color-) és a [getLineStyles](https://reference.aspose.com/slides/java/com.aspose.slides/iformatschemeeffectivedata/#getLineStyles-java.awt.Color-) metódusokat.

Mindkét metódus a `styleColor` értéket használja a színek feloldásához, amelyek a megadott értéktől függenek. A sablon transzformációkat alkalmazhat a világosabb vagy sötétebb árnyalatok előállításához. A rögzített színek érintetlenül maradhatnak.

Az alábbi példa összehasonlítja egy új prezentáció alapértelmezett sablonjának kitöltési és vonalstílusait piros és kék színekkel:

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const theme = slide.getThemeManager().createThemeEffective();
    const scheme = theme.getFormatScheme();

    const red = java.getStaticFieldValue("java.awt.Color", "RED");
    const blue = java.getStaticFieldValue("java.awt.Color", "BLUE");
    for (const styleColor of [red, blue]) {
        console.log("Style color: " + styleColor);

        const fills = scheme.getFillStyles(styleColor);
        for (let i = 0; i < fills.size(); i++) {
            const fill = fills.get_Item(i);
            console.log("Fill type: " + fill.getFillType());

            if (fill.getFillType() === aspose.slides.FillType.Solid) {
                console.log("  Color: " + fill.getSolidFillColor());
            } else if (fill.getFillType() === aspose.slides.FillType.Gradient) {
                const stops = fill.getGradientFormat().getGradientStops();
                for (let i = 0; i < stops.size(); i++) {
                    const stop = stops.get_Item(i);
                    console.log("  Gradient stop color: " + stop.getColor());
                }
            }
        }

        const lines = scheme.getLineStyles(styleColor);
        for (let i = 0; i < lines.size(); i++) {
            const line = lines.get_Item(i);
            const fill = line.getFillFormat();
            console.log("Line width: " + line.getWidth() + " pt, fill type: " + fill.getFillType());

            if (fill.getFillType() === aspose.slides.FillType.Solid) {
                console.log("  Color: " + fill.getSolidFillColor());
            } else if (fill.getFillType() === aspose.slides.FillType.Gradient) {
                const stops = fill.getGradientFormat().getGradientStops();
                for (let i = 0; i < stops.size(); i++) {
                    const stop = stops.get_Item(i);
                    console.log("  Gradient stop color: " + stop.getColor());
                }
            }
        }
    }
} finally {
    presentation.dispose();
}
```

Az alapértelmezett sablonban a pirosról kékre való váltás megváltoztatja a szilárd kitöltés színeit, a színátmenet‑állomás színeit és a vonal színeit. A vonalvastagságok 0,75, 2 és 3 pont maradnak. Más sablonok más eredményeket adhatnak.

Ezek a metódusok a hatékony sablonstílusokat vizsgálják anélkül, hogy a sablont vagy a formákhoz rendelt stílusokat módosítanák. A helyi formázás felülírhatja ezeket a stílusokat. Egy forma végső megjelenésének megtekintéséhez tekintse meg a [Shape Effective Properties](/slides/hu/nodejs-java/shape-effective-properties/) oldalt.

## **Sablonszínek módosítása**

A sablonra érzékeny kitöltések, vonalak és szöveg hivatkozhat a [SchemeColor](https://reference.aspose.com/slides/nodejs-java/aspose.slides/schemecolor/) felsorolás logikai színére. Amikor módosítja a megfelelő bejegyzést a [ColorScheme](https://reference.aspose.com/slides/nodejs-java/aspose.slides/colorscheme/)‑ben, minden olyan objektum, amely még mindig erre a sablonszínre hivatkozik, az új érték szerint kerül feloldásra. Az RGB‑szín közvetlen használata nem változik meg sablonszín‑frissítéskor.

Az alábbi vég‑vég példában egy olyan alakzatot hozunk létre, amely a `Accent4` színt használja, megváltoztatja a sablon `Accent4` színét pirosra, elmenti a prezentációt, újra megnyitja, majd kiírja a hatékony kitöltési színt:

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 10, 10, 100, 100);
    shape.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    shape.getFillFormat().getSolidFillColor().setSchemeColor(aspose.slides.SchemeColor.Accent4);

    presentation.getMasterTheme().getColorScheme().getAccent4().setColor(java.getStaticFieldValue("java.awt.Color", "RED"));

    presentation.save("theme-color.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

const savedPresentation = new aspose.slides.Presentation("theme-color.pptx");
try {
    const savedSlide = savedPresentation.getSlides().get_Item(0);

    const savedShape = savedSlide.getShapes().get_Item(0);
    const effectiveFill = savedShape.getFillFormat().getEffective();
    console.log("Effective fill color: " + effectiveFill.getSolidFillColor());
} finally {
    savedPresentation.dispose();
}
```

Mivel a téglalap továbbra is a `Accent4`-hez van kapcsolva, látható színe pirosra változik a sablon módosítása után. Ha a séma színt közvetlen színre cseréli az alakzaton, a későbbi `Accent4`‑változások már nem befolyásolják azt a kitöltést.

### **Az extra palettából származó színek használata**

A PowerPoint a sablonszínből világosabb és sötétebb változatokat színtranszformációk alkalmazásával állít elő. Az Aspose.Slides ezeket a transzformációkat a [ColorTransformOperation](https://reference.aspose.com/slides/nodejs-java/aspose.slides/colortransformoperation/) felsorolásban teszi elérhetővé.

![A fő sablon színei és az extra palettából generált világosabb és sötétebb színek](additional-palette-colors.png)

**1** – A fő sablon színei.

**2** – A fő sablon színeiből előállított világosabb és sötétebb változatok.

Az alábbi példa hat téglalapot hoz létre `Accent4` alapján, ötötön luminancia‑transzformációt alkalmaz, majd elmenti az eredményt:

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape1 = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 10, 10, 50, 50);
    shape1.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    shape1.getFillFormat().getSolidFillColor().setSchemeColor(aspose.slides.SchemeColor.Accent4);

    const shape2 = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 10, 70, 50, 50);
    shape2.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    shape2.getFillFormat().getSolidFillColor().setSchemeColor(aspose.slides.SchemeColor.Accent4);
    shape2.getFillFormat().getSolidFillColor().getColorTransform().add(aspose.slides.ColorTransformOperation.MultiplyLuminance, java.newFloat(0.2));
    shape2.getFillFormat().getSolidFillColor().getColorTransform().add(aspose.slides.ColorTransformOperation.AddLuminance, java.newFloat(0.8));

    const shape3 = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 10, 130, 50, 50);
    shape3.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    shape3.getFillFormat().getSolidFillColor().setSchemeColor(aspose.slides.SchemeColor.Accent4);
    shape3.getFillFormat().getSolidFillColor().getColorTransform().add(aspose.slides.ColorTransformOperation.MultiplyLuminance, java.newFloat(0.4));
    shape3.getFillFormat().getSolidFillColor().getColorTransform().add(aspose.slides.ColorTransformOperation.AddLuminance, java.newFloat(0.6));

    const shape4 = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 10, 190, 50, 50);
    shape4.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    shape4.getFillFormat().getSolidFillColor().setSchemeColor(aspose.slides.SchemeColor.Accent4);
    shape4.getFillFormat().getSolidFillColor().getColorTransform().add(aspose.slides.ColorTransformOperation.MultiplyLuminance, java.newFloat(0.6));
    shape4.getFillFormat().getSolidFillColor().getColorTransform().add(aspose.slides.ColorTransformOperation.AddLuminance, java.newFloat(0.4));

    const shape5 = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 10, 250, 50, 50);
    shape5.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    shape5.getFillFormat().getSolidFillColor().setSchemeColor(aspose.slides.SchemeColor.Accent4);
    shape5.getFillFormat().getSolidFillColor().getColorTransform().add(aspose.slides.ColorTransformOperation.MultiplyLuminance, java.newFloat(0.75));

    const shape6 = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 10, 310, 50, 50);
    shape6.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    shape6.getFillFormat().getSolidFillColor().setSchemeColor(aspose.slides.SchemeColor.Accent4);
    shape6.getFillFormat().getSolidFillColor().getColorTransform().add(aspose.slides.ColorTransformOperation.MultiplyLuminance, java.newFloat(0.5));

    presentation.save("theme-color-palette.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Ezek a variánsok a sablonszínre épülnek. Ha a `Accent4` később változik, a transzformált színek újraszámolódnak az új `Accent4` értékből.

### **`SchemeColor` értékek leképezése a `ColorScheme` slotokra**

A [SchemeColor](https://reference.aspose.com/slides/nodejs-java/aspose.slides/schemecolor/) felsorolás a `Text1`, `Background1`, `Text2` és `Background2` értékeket használja, míg a [ColorScheme](https://reference.aspose.com/slides/nodejs-java/aspose.slides/colorscheme/) ugyanazok a sablonhelyek `Dark1`, `Light1`, `Dark2` és `Light2` néven teszi elérhetővé. A leképezés rögzített:

* `Text1` = `Dark1`
* `Background1` = `Light1`
* `Text2` = `Dark2`
* `Background2` = `Light2`

Ezek ugyanazon sablonhelyek alternatív nevei; nem dinamikusan konvertált értékek.

## **Sablonbetűtípusok módosítása**

A sablon betűtípus‑sémája egy fő betűtípus‑készletet tartalmaz a címsorokhoz és egy mellék betűtípus‑készletet a törzsszöveghez. A [FontScheme.getMajor](https://reference.aspose.com/slides/nodejs-java/aspose.slides/fontscheme/) és a [FontScheme.getMinor](https://reference.aspose.com/slides/nodejs-java/aspose.slides/fontscheme/) metódusok exponálják ezeket a készleteket.

A PowerPoint‑kompatibilis sablonbetűtípus‑azonosítók a szövegformázásban használhatók:

* `+mn‑lt` – Body Font Latin (Minor Latin Font)
* `+mj‑lt` – Heading Font Latin (Major Latin Font)
* `+mn‑ea` – Body Font East Asian (Minor East Asian Font)
* `+mj‑ea` – Heading Font East Asian (Major East Asian Font)
* `+mn‑cs` – Body Font Complex Script (Minor Complex Script Font)
* `+mj‑cs` – Heading Font Complex Script (Major Complex Script Font)

Az alábbi példa létrehoz egy címet, amely a fő Latin sablonbetűtípust használ, és egy törzssort, amely a mellék Latin sablonbetűtípust használja. Ezután módosítja a sablon betűtípusait és elmenti az eredményt:

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const heading = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 40, 40, 500, 60);
    heading.getTextFrame().setText("Theme heading");
    heading.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0).getPortionFormat().setLatinFont(new aspose.slides.FontData("+mj-lt"));

    const body = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 40, 120, 500, 60);
    body.getTextFrame().setText("Theme body text");
    body.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0).getPortionFormat().setLatinFont(new aspose.slides.FontData("+mn-lt"));

    presentation.getMasterTheme().getFontScheme().getMajor().setLatinFont(new aspose.slides.FontData("Aptos Display"));
    presentation.getMasterTheme().getFontScheme().getMinor().setLatinFont(new aspose.slides.FontData("Arial"));

    presentation.save("theme-fonts.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

A cím a fő betűtípust, a törzsszöveg a mellék betűtípust követi. Az explicit betűtárgy‑névvel megadott szöveg nem vált automatikusan, ha a sablon betűtípus‑sémája változik.

A fő és mellék betűtípus‑gyűjtemények tartalmazhatnak betűtárgy‑leképezéseket egyedi írásrendszerekhez, például cirill, arab, japán, grúz és thaana. A leképezések megtekintéséhez, hozzáadásához, cseréjéhez vagy eltávolításához tekintse meg a [Script‑Specific Theme Fonts](/slides/hu/nodejs-java/script-specific-font-mappings/) oldalt.

{{% alert color="info" title="Tipp" %}}
További információkért a prezentációs betűtípusokkal kapcsolatban tekintse meg a [PowerPoint Fonts](/slides/hu/nodejs-java/powerpoint-fonts/) oldalt.
{{% /alert %}}

### **Sablonbetűtárgy‑referenciák feloldása**

Szöveg ellenőrzésekor a [FontData.getFontName](https://reference.aspose.com/slides/nodejs-java/aspose.slides/fontdata/) visszaadhat egy sablonreferenciát, például `+mn‑lt`, a betűcsaládnév helyett. Hívja meg a [FontData.getFontName](https://reference.aspose.com/slides/nodejs-java/aspose.slides/fontdata/)‑t a megfelelő hatékony sablonnal a referencia feloldásához. A `+mj` és `+mn` előtagok a fő és mellék betűtípus‑készleteket választják; a `-lt`, `-ea` és `-cs` utótagok a Latin, East Asian és Complex Script betűtípusokat választják.

Szerezze be a hatékony sablont a [Slide.createThemeEffective](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slide/) metódussal azon objektumra, amelynek a sablonja a vizsgálandó szövegre vonatkozik. Általános szöveg esetén hívja meg ezt a metódust a diára, hogy a kontextus tartalmazza a dia örökölt sablonját és helyi felülírásait. Elrendezés vagy mester megtekintésekor használja a saját hatékony sablonját. Ne feltételezze, hogy az első mester sablonja minden diára érvényes.

Az alábbi példa egy olyan szövegrésszt hoz létre, amely explicit módon a mellék Latin betűtípust hivatkozza. A diához a [OverrideTheme.initFontSchemeFromInherited](https://reference.aspose.com/slides/nodejs-java/aspose.slides/overridetheme/) segítségével inicializálja a betűtípus‑sémát, és a fő és mellék Latin családokat `Arial`‑ra és `Calibri`‑ra állítja, így a bemeneti fájl nélkül is reprodukálható eredményt kap.

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const theme = slide.getThemeManager().getOverrideTheme();
    theme.initFontSchemeFromInherited();
    theme.getFontScheme().getMajor().setLatinFont(new aspose.slides.FontData("Arial"));
    theme.getFontScheme().getMinor().setLatinFont(new aspose.slides.FontData("Calibri"));

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 20, 20, 400, 60);
    shape.getTextFrame().setText("Text using the minor theme font");

    const portion = shape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0);
    portion.getPortionFormat().setLatinFont(new aspose.slides.FontData("+mn-lt"));

    const font = portion.getPortionFormat().getLatinFont();
    const effectiveTheme = slide.createThemeEffective();
    console.log(font.getFontName() + " -> " + font.getFontName(effectiveTheme));

    const explicitFont = new aspose.slides.FontData("Verdana");
    console.log(explicitFont.getFontName() + " -> " + explicitFont.getFontName(effectiveTheme));
} finally {
    presentation.dispose();
}
```

A kimenet `+mn‑lt -> Calibri`, majd `Verdana -> Verdana`. A tárolt referencia változatlan marad, míg az explicit családnév változatlanul visszaadódik. Ha a rész `+mj‑lt`‑t használna, ebben a sablonban `Arial`‑ra oldódna fel.

A sablonreferencia feloldása azonosítja a sablon által meghatározott betűcsaládot. Nem ellenőrzi a betűtípus elérhetőségét vagy hogy a helyettesítés vagy glyp‑fallback után mely fájl kerül felhasználásra. Lásd a [Font Selection Sequence](/slides/hu/nodejs-java/font-selection-sequence/) és a [Font Substitution](/slides/hu/nodejs-java/font-substitution/) oldalakat a külön lépésekhez.

## **Sablon másolása vagy alkalmazása**

Az alábbi munkafolyamatok különböző sablonnal kapcsolatos problémákat oldanak meg.

### **Külső sablon alkalmazása egy mesterhez tartozó diákra**

Használja a [MasterSlide.applyExternalThemeToDependingSlides](https://reference.aspose.com/slides/nodejs-java/aspose.slides/masterslide/) metódust, ha PowerPoint sablonfájlt (`.thmx`) kíván alkalmazni, és minden olyan diát újraformázni szeretne, amely egy adott mesterhez tartozik. Válassza ki a mestert a [Presentation.getMasters](https://reference.aspose.com/slides/nodejs-java/aspose.slides/presentation/) gyűjteményből, amelyet a [MasterSlideCollection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/masterslidecollection/) képvisel, majd adja át a sablonfájl útvonalát a metódusnak.

A metódus a következő műveleteket hajtja végre:

1. Létrehoz egy új mester‑diát a kiválasztott mester alapján.
1. Alkalmazza a külső sablont az új mesterre.
1. Az új mestert hozzárendeli minden diához, amely korábban a kiválasztott mesterhez tartozott.
1. Visszaadja a frissen létrehozott [MasterSlide](https://reference.aspose.com/slides/nodejs-java/aspose.slides/masterslide/)‑t.

Az alábbi példa egy külső sablont alkalmaz az első mesterhez tartozó diákra, majd elmenti a prezentációt:

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");

const presentation = new aspose.slides.Presentation("presentation.pptx");
try {
    const selectedMaster = presentation.getMasters().get_Item(0);
    const themedMaster = selectedMaster.applyExternalThemeToDependingSlides("corporate-theme.thmx");

    console.log("Created master: " + themedMaster.getName());

    presentation.save("presentation-with-external-theme.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Érvénytelen, sérült vagy nem támogatott sablon [PptxReadException](https://reference.aspose.com/slides/nodejs-java/aspose.slides/pptxreadexception/)-t válthat ki. Validálja a felhasználók által megadott útvonalakat, kezelje a fájlrendszer‑hozzáférési hibákat, és csak a sablon sikeres alkalmazása után mentse a prezentációt.

Csak azok a diák lesznek újra hozzárendelve, amelyek a kiválasztott mesterhez tartoztak. Más mesterekhez tartozó diák megtartják meglévő mestereiket és sablonjaikat. A sablonra érzékeny színek, betűtípusok, kitöltések, vonalak, háttér‑ és effektusok a külső sablon alapján kerülnek feloldásra. A közvetlenül hozzárendelt színek, betűtípusok, kitöltések és egyéb explicit formázások változatlanok maradhatnak. Az elrendezés‑ és dia‑szintű felülírások szintén felülírhatják a új mesterből örökölt értékeket.

A sablon hivatkozhat olyan betűtípusokra, amelyek a futtatási környezetben nem érhetők el. A konzisztens megjelenítés és export érdekében telepítse a szükséges betűtípusokat, biztosítsa őket a [custom font sources](/slides/hu/nodejs-java/custom-font/) segítségével, vagy konfigurálja a [font substitution](/slides/hu/nodejs-java/font-substitution/) beállítást.

Ez egy közvetlen mester‑szintű munkafolyamat: a metódus egy `.thmx` fájl elérési útját fogadja, és nem igényel manuális dia‑ vagy elrendezés‑szintű sablonfelülírások létrehozását.

### **Különböző külső sablonok alkalmazása több‑mesteres prezentációban**

Ha a releváns mester előre nem ismert, szerezze be egy reprezentatív dia [Slide.getLayoutSlide](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slide/) és [LayoutSlide.getMasterSlide](https://reference.aspose.com/slides/nodejs-java/aspose.slides/layoutslide/) segítségével. Mentse el az eredeti mester hivatkozásait a sablonok alkalmazása előtt, mivel minden hívás egy új mestert hoz létre a prezentációban.

Az alábbi példa két szekció diáit használja a mesterek megtalálásához, és különböző külső sablonokat alkalmaz mindkét csoportra:

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");

const presentation = new aspose.slides.Presentation("multi-master-presentation.pptx");
try {
    if (presentation.getSlides().size() < 5) {
        console.log("The presentation does not contain the expected representative slides.");
    } else {
        const firstGroupMaster = presentation.getSlides().get_Item(0).getLayoutSlide().getMasterSlide();
        const secondGroupMaster = presentation.getSlides().get_Item(4).getLayoutSlide().getMasterSlide();

        if (firstGroupMaster.getSlideId() === secondGroupMaster.getSlideId()) {
            console.log("The representative slides use the same master.");
        } else {
            const firstThemedMaster = firstGroupMaster.applyExternalThemeToDependingSlides("blue-theme.thmx");
            const secondThemedMaster = secondGroupMaster.applyExternalThemeToDependingSlides("green-theme.thmx");

            console.log("First themed master: " + firstThemedMaster.getName());
            console.log("Second themed master: " + secondThemedMaster.getName());

            presentation.save("multi-master-with-external-themes.pptx", aspose.slides.SaveFormat.Pptx);
        }
    }
} finally {
    presentation.dispose();
}
```

Az első hívás csak az `firstGroupMaster`‑hez tartozó diákra hat, a második hívás csak a `secondGroupMaster`‑hez tartozó diákra. Más mesterekhez tartozó diákokat nem formázza át.

### **Forrás sablon megőrzése diák áthelyezésekor**

Ha egy diát egy másik prezentációba kíván áthelyezni, és meg akarja őrizni az eredeti megjelenését, klónozza a forrás‑mestert a cél‑prezentációba a [MasterSlideCollection.addClone](https://reference.aspose.com/slides/nodejs-java/aspose.slides/masterslidecollection/) segítségével, majd klónozza a diát a [SlideCollection.addClone](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slidecollection/) és a klónozott mesterrel. Ez a mester, annak elrendezései és a kapcsolódó sablon együtt kerül átvitelre.

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");

const source = new aspose.slides.Presentation("source-theme.pptx");
try {
    const target = new aspose.slides.Presentation("target.pptx");
    try {
        const sourceSlide = source.getSlides().get_Item(0);

        const clonedMaster = target.getMasters().addClone(sourceSlide.getLayoutSlide().getMasterSlide());

        target.getSlides().addClone(sourceSlide, clonedMaster, true);

        target.save("theme-preserved.pptx", aspose.slides.SaveFormat.Pptx);
    } finally {
        target.dispose();
    }
} finally {
    source.dispose();
}
```

Ez a preferált munkafolyamat, ha a forrás dia ugyanúgy kell, hogy kinézzen a célban. A tartalom egyszerű klónozása egy nem kapcsolódó cél‑mesterre megváltoztathatja a sablon‑vezérelt színeket, betűtípusokat, háttereket és effekteket.

### **Sablonértékek alkalmazása meglévő diára**

Ha a cél‑dia a saját mesterén és elrendezésén marad, inicializáljon egy dia‑szintű felülírást a forrás sablonból. A [OverrideTheme.initColorSchemeFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/overridetheme/), a [OverrideTheme.initFontSchemeFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/overridetheme/) és a [OverrideTheme.initFormatSchemeFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/overridetheme/) metódusok a három fő sablonkomponenst másolják a felülírásba.

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");

const source = new aspose.slides.Presentation("source-theme.pptx");
try {
    const target = new aspose.slides.Presentation("target.pptx");
    try {
        const sourceTheme = source.getMasterTheme();
        const targetSlide = target.getSlides().get_Item(0);

        const overrideTheme = targetSlide.getThemeManager().getOverrideTheme();
        overrideTheme.initColorSchemeFrom(sourceTheme.getColorScheme());
        overrideTheme.initFontSchemeFrom(sourceTheme.getFontScheme());
        overrideTheme.initFormatSchemeFrom(sourceTheme.getFormatScheme());

        target.save("theme-applied-to-slide.pptx", aspose.slides.SaveFormat.Pptx);
    } finally {
        target.dispose();
    }
} finally {
    source.dispose();
}
```

Ez megváltoztatja a diára alkalmazott sablont anélkül, hogy a többi dia örökölt sablonját módosítaná. A helyi felülírás eltávolításához és az örökölt értékek visszaállításához hívja meg a [OverrideTheme.clear](https://reference.aspose.com/slides/nodejs-java/aspose.slides/overridetheme/) metódust.

### **Sablon felülírás alkalmazása egy elrendezésre**

Az elrendezés‑szintű felülírás az azt használó diákra vonatkozik, hacsak egy adott dia nem rendelkezik saját felülírással. Ugyanazok a inicializáló metódusok használhatók a [LayoutSlideThemeManager](https://reference.aspose.com/slides/nodejs-java/aspose.slides/layoutslidethememanager/) segítségével:

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");

const source = new aspose.slides.Presentation("source-theme.pptx");
try {
    const target = new aspose.slides.Presentation("target.pptx");
    try {
        const sourceTheme = source.getMasterTheme();
        const targetSlide = target.getSlides().get_Item(0);

        const overrideTheme = targetSlide.getLayoutSlide().getThemeManager().getOverrideTheme();
        overrideTheme.initColorSchemeFrom(sourceTheme.getColorScheme());
        overrideTheme.initFontSchemeFrom(sourceTheme.getFontScheme());
        overrideTheme.initFormatSchemeFrom(sourceTheme.getFormatScheme());

        target.save("theme-applied-to-layout.pptx", aspose.slides.SaveFormat.Pptx);
    } finally {
        target.dispose();
    }
} finally {
    source.dispose();
}
```

Használjon mester‑ vagy prezentáció‑szintű sablont, ha sok elrendezésnek és diáknak közös alaptervet kell megosztania, egy elrendezés‑felülírást, ha egy elrendezéscsaládnak eltérő formázásra van szüksége, és csak diák‑felülírást a valódi kivételekhez. A túlzott dia‑szintű felülírások megnehezítik a későbbi globális sablonváltozások előrejelzését.


<!-- visual-explanation:presentation-theme:start -->
[![Egy mester sablon két elrendezést táplál; egy elrendezés felülírása az összes diára vonatkozik, kivéve egy helyi felülírással rendelkező diát.](visual-presentation-theme-20ad12f2193b.svg)](visual-presentation-theme-20ad12f2193b.svg)

*Egy elrendezés felülírása az azt használó diákra vonatkozik, hacsak egy dia nem biztosít saját felülírást. A sablon‑alapú értékek a feloldott sémát követik; az explicit módon formázott objektumok megtarthatják helyi megjelenésüket. Tartsa a felülírásokat olyan szűknek, amilyen a tervezett kivétel.* 
<!-- visual-explanation:presentation-theme:end -->

## **Sablon háttérstílusok frissítése**

A sablon háttérkitöltései a [FormatScheme.getBackgroundFillStyles](https://reference.aspose.com/slides/nodejs-java/aspose.slides/formatscheme/)‑ben tárolódnak. A PowerPoint a felhasználói felületen több háttérválasztást kínál, mint amennyi kitöltés‑definíció fizikailag tárolva van ebben a gyűjteményben, mivel a felület kombinálhat sablon‑kitöltéseket sablonszínekkel és egyéb stílus‑hivatkozásokkal.

![PowerPoint háttérstílus galéria egy prezentációs sablonhoz](presentation-design_8.png)

Mielőtt háttérstílust alkalmazna, ellenőrizze a tárolt gyűjteményt és a jelenlegi [Background.getStyleIndex](https://reference.aspose.com/slides/nodejs-java/aspose.slides/background/) értéket. A `0` index azt jelenti, hogy nincs sablon‑kitöltés; a pozitív értékek sablon‑háttérstílus‑hivatkozások. Ez eltér attól, amikor a JavaScript‑gyűjteményt közvetlenül indexeli, ahol a `0` az első tárolt elemet jelenti. Ne feltételezze, hogy minden prezentáció ugyanannyi háttér‑kitöltési stílussal rendelkezik.

Az alábbi példa jelentést készít a rendelkezésre álló háttér‑kitöltések számáról, egy sablon‑háttérhivatkozást rendel az első mesterhez, majd elmenti a prezentációt:

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new aspose.slides.Presentation("input.pptx");
try {
    const backgroundStyles = presentation.getMasterTheme().getFormatScheme().getBackgroundFillStyles();
    console.log("Background fill styles: " + backgroundStyles.size());
    if (backgroundStyles.size() === 0) {
        throw new Error("The presentation theme does not contain background fill styles.");
    }

    const masterSlide = presentation.getMasters().get_Item(0);
    masterSlide.getBackground().setType(java.newByte(aspose.slides.BackgroundType.Themed));
    masterSlide.getBackground().setStyleIndex(1);

    presentation.save("theme-background.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

A látható eredmény a mester által hivatkozott sablonbejegyzéstől és az elrendezés‑ vagy dia‑szintű háttér‑felülírásoktól függ. Ha egy dia saját háttérrel rendelkezik, csak a mester háttér módosítása nem változtatja meg azt a diát. Használja a [Background.getEffective](https://reference.aspose.com/slides/nodejs-java/aspose.slides/background/) metódust, ha a végső háttér megismerése szükséges az öröklődés után.

{{% alert color="warning" title="Figyelmeztetés" %}}
Ne tekintse a stílus‑indexet null‑alapú gyűjtemény‑indexnek. Kerülje a stílusszámok hard‑kódolását egy fájlból, és annak feltételezését, hogy egy másik fájlban ugyanazt a megjelenést nyújtja; a sablonstílus‑definíciók prezentáció‑specifikusak.
{{% /alert %}}

{{% alert color="info" title="Tipp" %}}
Közvetlen háttérformázáshoz és háttér‑öröklődéshez tekintse meg a [Presentation Background](/slides/hu/nodejs-java/presentation-background/) oldalt.
{{% /alert %}}

## **Sablon effektusok frissítése**

A sablon format‑sémája különálló kitöltés‑, vonal‑ és effektusstílus‑gyűjteményeket tartalmaz, amelyeket a [FormatScheme.getFillStyles](https://reference.aspose.com/slides/nodejs-java/aspose.slides/formatscheme/), a [FormatScheme.getLineStyles](https://reference.aspose.com/slides/nodejs-java/aspose.slides/formatscheme/) és a [FormatScheme.getEffectStyles](https://reference.aspose.com/slides/nodejs-java/aspose.slides/formatscheme/) metódusok exponálnak. A tipikus Office‑sablonok gyakran három fő stíluselemre épülnek, amelyek vizuálisan a finom, közepes és intenzív formázásnak felelnek meg, de a kódnak minden gyűjteményt ellenőriznie kell, ahelyett, hogy rögzített számot feltételezne.

![Finom, közepes és intenzív sablon‑effektek ugyanazon forma alkalmazásával](presentation-design_10.png)

JavaScript‑ben a gyűjtemény indexelése null‑alapú: a `0` az első tárolt stílus, a `2` a harmadik. Egy forma stílushivatkozási indexei egy külön fogalom, amelyet a [ShapeStyle](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapestyle/) exponál. Egy sablonstílus módosítása azokat a formákat érinti, amelyek arra a sablonstílusra hivatkoznak; a közvetlen formázású formák változatlanok maradhatnak.

Az alábbi példa ellenőrzi, hogy a szükséges stíluselemek léteznek-e, módosítja az első vonalstílust, a harmadik kitöltésstílust, engedélyezi a külső árnyékot a harmadik effektusstílusban, majd elmenti az eredményt:

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new aspose.slides.Presentation("Subtle_Moderate_Intense.pptx");
try {
    const formatScheme = presentation.getMasterTheme().getFormatScheme();
    if (formatScheme.getLineStyles().size() < 1 || formatScheme.getFillStyles().size() < 3 || formatScheme.getEffectStyles().size() < 3) {
        throw new Error("The theme does not contain the style entries required by this example.");
    }
    formatScheme.getLineStyles().get_Item(0).getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    formatScheme.getLineStyles().get_Item(0).getFillFormat().getSolidFillColor().setColor(java.getStaticFieldValue("java.awt.Color", "RED"));
    formatScheme.getFillStyles().get_Item(2).setFillType(java.newByte(aspose.slides.FillType.Solid));
    formatScheme.getFillStyles().get_Item(2).getSolidFillColor().setColor(java.newInstanceSync("java.awt.Color", 34, 139, 34));
    const effectFormat = formatScheme.getEffectStyles().get_Item(2).getEffectFormat();
    effectFormat.enableOuterShadowEffect();
    effectFormat.getOuterShadowEffect().setDistance(10);

    presentation.save("theme-effects.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

A referált slotokra hivatkozó formák esetén az első sablonvonal‑stílus pirosra, a harmadik sablonkitöltés‑stílus szilárd erdőzöldre, a harmadik effektus‑stílus pedig külső árnyékot 10 pont távolsággal kap. A pontos vizuális eredmény továbbra is attól függ, hogy mely slotokra hivatkoznak a formák, és hogy a közvetlen formázás felülírja‑e a sablont.

![Sablon‑effektus‑stílusok a vonal, kitöltés és árnyék beállításai módosítása után](presentation-design_11.png)

## **Kitöltési és vonalstílus‑választás egy forma számára**

Egy forma a [ShapeStyle.setFillStyleIndex](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapestyle/#setFillStyleIndex) és a [ShapeStyle.setLineStyleIndex](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapestyle/#setLineStyleIndex) segítségével függetlenül választhatja ki a kitöltést és a körvonalat. Mindkét metódus esetén az `1` index a megfelelő sablon‑gyűjtemény első bejegyzését (`get_Item(0)`) jelöli, a `2` index a másodikat (`get_Item(1)`).

Az alábbi példa két kitöltést (arany és égkék) és két vonalstílust (sötétkék 6 pt, sötétvörös 12 pt) állít be egy új prezentáció alapértelmezett sablonjában. A diát három állapotban menti, hogy összehasonlíthassa az eredményeket a PowerPoint‑ban.

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const styles = presentation.getMasterTheme().getFormatScheme();

    const goldFill = styles.getFillStyles().get_Item(0);
    goldFill.setFillType(java.newByte(aspose.slides.FillType.Solid));
    goldFill.getSolidFillColor().setColor(java.newInstanceSync("java.awt.Color", 255, 215, 0));
    const blueFill = styles.getFillStyles().get_Item(1);
    blueFill.setFillType(java.newByte(aspose.slides.FillType.Solid));
    blueFill.getSolidFillColor().setColor(java.newInstanceSync("java.awt.Color", 135, 206, 235));

    const thinLine = styles.getLineStyles().get_Item(0);
    thinLine.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    thinLine.getFillFormat().getSolidFillColor().setColor(java.newInstanceSync("java.awt.Color", 0, 0, 139));
    thinLine.setWidth(6);
    const thickLine = styles.getLineStyles().get_Item(1);
    thickLine.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    thickLine.getFillFormat().getSolidFillColor().setColor(java.newInstanceSync("java.awt.Color", 139, 0, 0));
    thickLine.setWidth(12);

    const shapes = presentation.getSlides().get_Item(0).getShapes();
    const left = shapes.addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 205, 200, 130);
    const right = shapes.addAutoShape(aspose.slides.ShapeType.Rectangle, 420, 205, 200, 130);
    left.getShapeStyle().setFillStyleIndex(java.newShort(1));
    right.getShapeStyle().setFillStyleIndex(java.newShort(2));
    left.getShapeStyle().setLineStyleIndex(1);
    right.getShapeStyle().setLineStyleIndex(1);
    presentation.save("01-initial.pptx", aspose.slides.SaveFormat.Pptx);

    right.getShapeStyle().setLineStyleIndex(2);
    presentation.save("02-line-changed.pptx", aspose.slides.SaveFormat.Pptx);

    goldFill.getSolidFillColor().setColor(java.newInstanceSync("java.awt.Color", 46, 139, 87));
    presentation.save("03-theme-changed.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

| Kezdeti stílusok | Jobb körvonal módosítása | Első sablon‑kitöltés szerkesztése |
|:---:|:---:|:---:|
| ![Arany és égkék téglalapok vékony sötétkék körvonallal](theme-style-initial.png) | ![Az égkék téglalap most vastag sötétvörös körvonallal rendelkezik](theme-style-line-changed.png) | ![A bal téglalap most zöld, a körvonalak változatlanok](theme-style-fill-changed.png) |

Eltérő vonalstílus kiválasztása csak a jobb téglalap körvonalát változtatja. Az első sablon‑kitöltés szerkesztése minden olyan formát frissít, amely azt használja. Itt csak a bal téglalap válik zöldre.

Egy meglévő formán egy helyi kitöltő‑szín, vonal‑szín vagy vonalvastagság felülírhatja a sablonstílus ezen részét. Ha egy stílusindex módosítása nem hoz vizuális változást, ellenőrizze a forma [direct formatting](/slides/hu/nodejs-java/shape-formatting/) beállításait.

## **Megállapítás, hogy a hatékony szilárd kitöltés sablonszínt használ‑e**

Egy kitöltés közvetlenül tárolható egy objektumban vagy örökölhető egy bekezdéstől, elrendezéstől, mestertől, sablonstílustól vagy más formázási szinttől. Hívja meg a [FillFormat.getEffective](https://reference.aspose.com/slides/nodejs-java/aspose.slides/fillformat/) metódust, hogy a hierarchiát egy módosíthatatlan hatékony‑kitöltés pillanatképpé alakítsa. Először ellenőrizze a `getFillType` értékét. Csak ha az `FillType.Solid`, olvassa el a szilárd‑kitöltés tulajdonságait.

Szilárd kitöltésnél a `getSolidFillColor` a végső RGB‑értéket adja vissza az öröklődés, a sablonkeresés és a színtranszformációk alkalmazása után. A `getSolidFillSchemeColor` metódus a megfelelő logikai [SchemeColor](https://reference.aspose.com/slides/nodejs-java/aspose.slides/schemecolor/) slotot adja vissza, például `Text1` vagy `Accent6`. A `SchemeColor.NotDefined` érték azt jelenti, hogy a hatékony szilárd kitöltés nem egy séma‑színen alapul. Egy olyan munkafolyamatban, ahol a kitöltések vagy sablonszínek, vagy közvetlen RGB‑színek, ez az érték a közvetlen RGB‑kitöltést azonosítja.

Ne csak a helyi [ColorFormat.getSchemeColor](https://reference.aspose.com/slides/nodejs-java/aspose.slides/colorformat/) értéket használja a kitöltés besorolásához. Például egy szövegrésznek lehet nincs helyi séma‑színe (`NotDefined`), míg hatékony kitöltése egy sablon‑színből származik, és `Text1` vagy `Accent6`‑ra oldódik. Ezzel szemben a `getSolidFillSchemeColor` megmondja, mely logikai sablon‑slot hozta létre a hatékony színt, de nem jelzi, hogy ez a slot az objektumból, bekezdésből, elrendezésből, mestertől vagy más szinttől származik.

Az alábbi példa betölt egy prezentációt, auditálja a forma‑ és szöveg‑rész kitöltéseit, kiírja minden végső RGB‑értéket és a hozzá tartozó séma‑színt, valamint jelöli a szilárd kitöltéseket, amelyek nem követik a sablon‑színváltozásokat:

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");
const java = require("java");

function toHexColor(color) {
    const red = color.getRed().toString(16).padStart(2, "0");
    const green = color.getGreen().toString(16).padStart(2, "0");
    const blue = color.getBlue().toString(16).padStart(2, "0");
    return `#${red}${green}${blue}`.toUpperCase();
}

function auditFill(objectName, localFill) {
    const effectiveFill = localFill.getEffective();

    if (effectiveFill.getFillType() !== aspose.slides.FillType.Solid) {
        console.log(objectName + ": fill type = " + effectiveFill.getFillType() + "; not a solid fill.");
        return;
    }

    const rgb = effectiveFill.getSolidFillColor();
    const effectiveSchemeColor = effectiveFill.getSolidFillSchemeColor();
    const localSchemeColor = localFill.getSolidFillColor().getSchemeColor();

    console.log(objectName + ": RGB = " + toHexColor(rgb));
    console.log(objectName + ": local scheme = " + localSchemeColor + ", effective scheme = " + effectiveSchemeColor);

    if (effectiveSchemeColor === aspose.slides.SchemeColor.NotDefined) {
        console.log(objectName + ": direct RGB or another non-scheme fill; audit as theme-independent.");
    } else {
        console.log(objectName + ": theme-dependent through " + effectiveSchemeColor + ".");
    }
}

const presentation = new aspose.slides.Presentation("input.pptx");
try {
    const slideCount = presentation.getSlides().size();
    for (let slideIndex = 0; slideIndex < slideCount; slideIndex++) {
        const slide = presentation.getSlides().get_Item(slideIndex);

        const shapeCount = slide.getShapes().size();
        for (let shapeIndex = 0; shapeIndex < shapeCount; shapeIndex++) {
            const shape = slide.getShapes().get_Item(shapeIndex);
            const shapeName = "Slide " + (slideIndex + 1) + ", shape " + (shapeIndex + 1);
            auditFill(shapeName, shape.getFillFormat());

            if (java.instanceOf(shape, "com.aspose.slides.IAutoShape")) {
                const paragraphCount = shape.getTextFrame().getParagraphs().getCount();
                for (let paragraphIndex = 0; paragraphIndex < paragraphCount; paragraphIndex++) {
                    const paragraph = shape.getTextFrame().getParagraphs().get_Item(paragraphIndex);

                    const portionCount = paragraph.getPortions().getCount();
                    for (let portionIndex = 0; portionIndex < portionCount; portionIndex++) {
                        const portion = paragraph.getPortions().get_Item(portionIndex);
                        const portionName = shapeName + ", paragraph " + (paragraphIndex + 1) + ", portion " + (portionIndex + 1);
                        auditFill(portionName, portion.getPortionFormat().getFillFormat());
                    }
                }
            }
        }
    }
} finally {
    presentation.dispose();
}
```

A `NotDefined` ágba a szilárd kitöltések auditlistája kerül, amelyek nem reagálnak a sablon‑szín‑slotok változásaira. Az ilyen objektumokat tekintse át, ha a prezentációnak egy új márkaszín‑palettát kell követnie. A jelentett RGB‑érték még mindig a jelenlegi megjelenést mutatja, míg a séma‑érték magyarázza, hogy a megjelenés kapcsolatban áll‑e a sablonnal.

A hatékony‑formátum objektumok pillanatképek. A prezentáció sablonjának, sablonfelülírásának vagy bármely örökölt formázás módosítása után hívja újra a `getEffective`‑et, és olvasson új hatékony‑kitöltés objektumot, mielőtt színeket hasonlítana vagy jelentene.

## **Hatékony sablonértékek olvasása**

A nyers sablonobjektumok azt mutatják, mi van meghatározva egy adott szinten. A hatékony értékek azt mutatják, mit használ egy dia vagy forma az öröklődés és a helyi felülírások feloldása után. Egy diára a [BaseOverrideThemeManager.createThemeEffective](https://reference.aspose.com/slides/nodejs-java/aspose.slides/baseoverridethememanager/) hívható. Háttérre a [Background.getEffective](https://reference.aspose.com/slides/nodejs-java/aspose.slides/background/), kitöltésre pedig a [FillFormat.getEffective](https://reference.aspose.com/slides/nodejs-java/aspose.slides/fillformat/) használható.

Az alábbi példa beolvassa a hatékony sablont, a háttér‑stílust és az első forma kitöltését egy diáról:

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");

const presentation = new aspose.slides.Presentation("input.pptx");
try {
    const slide = presentation.getSlides().get_Item(0);

    const effectiveTheme = slide.getThemeManager().createThemeEffective();
    const effectiveBackground = slide.getBackground().getEffective();

    console.log("Effective major Latin font: " + effectiveTheme.getFontScheme().getMajor().getLatinFont().getFontName());
    console.log("Effective minor Latin font: " + effectiveTheme.getFontScheme().getMinor().getLatinFont().getFontName());
    console.log("Effective background fill type: " + effectiveBackground.getFillFormat().getFillType());

    if (slide.getShapes().size() > 0) {
        const effectiveFill = slide.getShapes().get_Item(0).getFillFormat().getEffective();
        console.log("First shape effective fill type: " + effectiveFill.getFillType());
        if (effectiveFill.getFillType() === aspose.slides.FillType.Solid) {
            console.log("First shape effective fill color: " + effectiveFill.getSolidFillColor());
        }
    }
} finally {
    presentation.dispose();
}
```

Használja a hatékony adatokat renderelési diagnosztikához, validáláshoz és összehasonlításokhoz. Ha csak a [Presentation.getMasterTheme](https://reference.aspose.com/slides/nodejs-java/aspose.slides/presentation/#getMasterTheme)‑et nézi meg, lemaradhat egy mester‑, elrendezés‑, dia‑ vagy forma‑felülírásról, amely a végső megjelenést változtatja.

## **GYIK**

**A külső sablon alkalmazása minden diára hat a prezentációban?**

Nem. A [MasterSlide.applyExternalThemeToDependingSlides](https://reference.aspose.com/slides/nodejs-java/aspose.slides/masterslide/) csak azoknak a diáknak a mesterét cseréli, amelyek a kiválasztott mesterhez tartoznak. Az más mesterekhez tartozó diák megtartják meglévő sablonjaikat.

**Alkalmazhatok sablont egyetlen diára a mester módosítása nélkül?**

Igen. Használja a dia [SlideThemeManager](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slidethememanager/)‑jét, és inicializálja a felülírási sablont. A módosítás csak arra a diára vonatkozik; a többi dia a meglévő sablonját örökli.

**Mi a legbiztonságosabb módja egy sablon átvitelének egy prezentációból a másikba?**

Amikor diát mozgat és meg szeretné őrizni a forrás megjelenését, klónozza a forrás‑mestert a célba, majd klónozza a diát azzal a mesterrel a [MasterSlideCollection.addClone](https://reference.aspose.com/slides/nodejs-java/aspose.slides/masterslidecollection/) és a [SlideCollection.addClone](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slidecollection/) segítségével. Így a mester, az elrendezések és a sablon együtt maradnak.

**Hogyan tekinthetem meg a hatékony értékeket az öröklődés és a felülírások után?**

Használja a [BaseOverrideThemeManager.createThemeEffective](https://reference.aspose.com/slides/nodejs-java/aspose.slides/baseoverridethememanager/)‑t egy dia vagy elrendezés sablonjához, valamint a megfelelő hatékony‑adat metódusokat a formátum objektumokhoz, például a [Background.getEffective](https://reference.aspose.com/slides/nodejs-java/aspose.slides/background/) és a [FillFormat.getEffective](https://reference.aspose.com/slides/nodejs-java/aspose.slides/fillformat/) metódusokat. Ezek az API‑k az öröklődés és felülírások alkalmazása után feloldott értékeket adják vissza.