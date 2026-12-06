---
title: Prezentációs sablonok kezelése Java-ban
linktitle: Prezentációs sablon
type: docs
weight: 10
url: /hu/java/presentation-theme/
keywords:
- PowerPoint sablon
- prezentációs sablon
- dia sablon
- sablon beállítása
- sablon módosítása
- sablon kezelése
- külső sablon
- THMX
- sablon szín
- kiegészítő paletta
- sablon betűtípus
- sablon stílus
- sablon effektus
- PowerPoint
- OpenDocument
- prezentáció
- Java
- Aspose.Slides
description: "A prezentációs sablonok fő kezelése az Aspose.Slides for Java-ban, amelyekkel egyenletes márkázással hozhatod létre, testreszabhatod és konvertálhatod a PowerPoint fájlokat."
---
## **Bevezetés**

A prezentációs sablon koordinált szín, betűtípus, háttérstílus, kitöltés, vonal és effektus készletet definiál. A sablonra érzékeny objektumok ezekre a megosztott definíciókra hivatkoznak ahelyett, hogy minden vizuális tulajdonságot fix értékként tárolnának, így egy sablonváltoztatás egyszerre sok objektumot frissíthet.

Az Aspose.Slides-ben a prezentáció szintű sablon a [Presentation.getMasterTheme](https://reference.aspose.com/slides/java/com.aspose.slides/presentation/) segítségével érhető el. A prezentáció alacsonyabb szinteken is tartalmazhat sablon felülbírálásokat. Egy mester a [MasterThemeManager.getOverrideTheme](https://reference.aspose.com/slides/java/com.aspose.slides/masterthememanager/) segítségével felülbírálhatja a prezentáció sablonját, míg egy elrendezés vagy egy egyéni dia a [BaseOverrideThemeManager.getOverrideTheme](https://reference.aspose.com/slides/java/com.aspose.slides/baseoverridethememanager/) segítségével felülbírálhatja az örökölt sablont. Gyakorlatban egy dia hatékony sablonja ezen öröklődési lánc mentén kerül feloldásra: prezentációs sablon, mester felülbírálás, elrendezés felülbírálás és dia felülbírálás.

![Téma összetevők: színek, betűtípusok, háttérstílusok és effektusok](theme-constituents.png)

Az alábbi szakaszok a leggyakoribb sablon munkafolyamatokat mutatják be: sablon megtekintése, színek és betűtípusok módosítása, sablon másolása vagy alkalmazása, háttér- és effektusstílusok frissítése, valamint a hatékony értékek olvasása az öröklődés és a felülbírálások feloldása után.

## **Sablon megtekintése**

A [MasterTheme](https://reference.aspose.com/slides/java/com.aspose.slides/mastertheme/) objektum a sablon színskémáját, betűtípus-sémáját és formátum-sémáját a [MasterTheme.getColorScheme](https://reference.aspose.com/slides/java/com.aspose.slides/mastertheme/), a [MasterTheme.getFontScheme](https://reference.aspose.com/slides/java/com.aspose.slides/mastertheme/) és a [MasterTheme.getFormatScheme](https://reference.aspose.com/slides/java/com.aspose.slides/mastertheme/) segítségével teszi elérhetővé. Ezeknek a gyűjteményeknek a vizsgálata a módosításuk előtt különösen hasznos, ha egy prezentáció külső forrásból származik, mivel a stílusbejegyzések száma és tartalma változhat.

Az alábbi példa beolvassa a fő sablon tulajdonságait, és megjeleníti, hogy hány háttér-, kitöltés-, vonal- és effektusstílus van tárolva a sablonban:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("input.pptx");
try {
    IMasterTheme theme = presentation.getMasterTheme();
    System.out.println("Theme name: " + theme.getName());
    System.out.println("Accent 1: " + theme.getColorScheme().getAccent1().getColor());
    System.out.println("Major Latin font: " + theme.getFontScheme().getMajor().getLatinFont().getFontName());
    System.out.println("Minor Latin font: " + theme.getFontScheme().getMinor().getLatinFont().getFontName());
    System.out.println("Background fill styles: " + theme.getFormatScheme().getBackgroundFillStyles().size());
    System.out.println("Fill styles: " + theme.getFormatScheme().getFillStyles().size());
    System.out.println("Line styles: " + theme.getFormatScheme().getLineStyles().size());
    System.out.println("Effect styles: " + theme.getFormatScheme().getEffectStyles().size());
} finally {
    presentation.dispose();
}
```

Ha egy fájl több mestert használ, ne feltételezzük, hogy minden dia ugyanazzal a hatékony sablonnal rendelkezik. Vizsgálja meg a diára vonatkozó mestert, és használja a későbbi részben bemutatott hatékony sablon munkafolyamatot, ha elrendezési vagy dia felülbírálások lehetnek jelen.

### **Hatékony kitöltés‑ és vonalstílusok lekérése egy adott színhez**

A téma stílusainak összehasonlításához anélkül, hogy alakzatokra alkalmaznánk őket, hívja meg a [createThemeEffective](https://reference.aspose.com/slides/java/com.aspose.slides/baseoverridethememanager/#createThemeEffective--) metódust a dia témakezelőjén. A kapott téma [getFormatScheme](https://reference.aspose.com/slides/java/com.aspose.slides/ithemeeffectivedata/#getFormatScheme--) metódusával hívja meg a [getFillStyles](https://reference.aspose.com/slides/java/com.aspose.slides/iformatschemeeffectivedata/#getFillStyles-java.awt.Color-) és a [getLineStyles](https://reference.aspose.com/slides/java/com.aspose.slides/iformatschemeeffectivedata/#getLineStyles-java.awt.Color-) metódusokat.

Mindkét metódus a `styleColor` paramétert használja a színek feloldásához, amelyek a megadott értéktől függenek. A sablon átalakításokat alkalmazhat a világosabb vagy sötétebb árnyalatok előállításához. A fix színek változatlanul maradhatnak.

Az alábbi példa a piros és kék színekkel a új prezentáció alapértelmezett sablonjának kitöltés‑ és vonalstílusait hasonlítja össze:

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IThemeEffectiveData theme = slide.getThemeManager().createThemeEffective();
    IFormatSchemeEffectiveData scheme = theme.getFormatScheme();

    for (Color styleColor : new Color[] { Color.RED, Color.BLUE }) {
        System.out.println("Style color: " + styleColor);

        for (IFillFormatEffectiveData fill : scheme.getFillStyles(styleColor)) {
            System.out.println("Fill type: " + fill.getFillType());

            if (fill.getFillType() == FillType.Solid) {
                System.out.println("  Color: " + fill.getSolidFillColor());
            } else if (fill.getFillType() == FillType.Gradient) {
                for (IGradientStopEffectiveData stop : fill.getGradientFormat().getGradientStops()) {
                    System.out.println("  Gradient stop color: " + stop.getColor());
                }
            }
        }

        for (ILineFormatEffectiveData line : scheme.getLineStyles(styleColor)) {
            ILineFillFormatEffectiveData fill = line.getFillFormat();
            System.out.println("Line width: " + line.getWidth() + " pt, fill type: " + fill.getFillType());

            if (fill.getFillType() == FillType.Solid) {
                System.out.println("  Color: " + fill.getSolidFillColor());
            } else if (fill.getFillType() == FillType.Gradient) {
                for (IGradientStopEffectiveData stop : fill.getGradientFormat().getGradientStops()) {
                    System.out.println("  Gradient stop color: " + stop.getColor());
                }
            }
        }
    }
} finally {
    presentation.dispose();
}
```

Az alapértelmezett sablonban a pirosról kékre váltás megváltoztatja a szilárd kitöltés színeit, a színátmenet‑állomás színeit és a vonal színeit. A vonalvastagságok 0,75, 2 és 3 pont maradnak. Más sablonok más eredményeket produkálhatnak.

Ezek a metódusok a hatékony sablon stílusokat vizsgálják anélkül, hogy a sablont módosítanák vagy stílusokat alakzatokra alkalmaznák. A helyi formázás felülbírálhatja ezeket a stílusokat. Egy alakzat végső megjelenésének megtekintéséhez lásd a [Shape Effective Properties](/slides/hu/java/shape-effective-properties/) oldalt.

## **Sablon színeinek módosítása**

A sablonra érzékeny kitöltések, vonalak és szöveg hivatkozhat egy logikai színre a [SchemeColor](https://reference.aspose.com/slides/java/com.aspose.slides/schemecolor/) felsorolásból. Ha megváltoztatja a megfelelő bejegyzést az [IColorScheme](https://reference.aspose.com/slides/java/com.aspose.slides/icolorscheme/)‑ben, minden még mindig a sablon színére hivatkozó objektum az új értékhez lesz feloldva. Azok az objektumok, amelyek közvetlen RGB színt használnak, nem változnak meg a sablon‑szín frissítésekor.

Az alábbi vég‑től‑végig példa egy olyan alakzatot hoz létre, amely az `Accent4` színt használja, a sablon `Accent4` színét pirosra változtatja, elmenti a prezentációt, újra megnyitja, és kiírja a hatékony kitöltés színét:

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 10, 10, 100, 100);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setSchemeColor(SchemeColor.Accent4);

    presentation.getMasterTheme().getColorScheme().getAccent4().setColor(Color.RED);

    presentation.save("theme-color.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

Presentation savedPresentation = new Presentation("theme-color.pptx");
try {
    ISlide savedSlide = savedPresentation.getSlides().get_Item(0);

    IShape savedShape = savedSlide.getShapes().get_Item(0);
    IFillFormatEffectiveData effectiveFill = savedShape.getFillFormat().getEffective();
    System.out.println("Effective fill color: " + effectiveFill.getSolidFillColor());
} finally {
    savedPresentation.dispose();
}
```

Mivel a téglalap továbbra is az `Accent4`‑hez van kapcsolva, látható színe pirosra változik a sablon módosítása után. Ha a sablon színt közvetlen színre cseréli az alakzaton, a későbbi `Accent4` változások már nem befolyásolják azt a kitöltést.

### **A kiegészítő palettáról színek használata**

A PowerPoint a sablon színéből fényerő‑átalakítások alkalmazásával hoz létre világosabb és sötétebb változatokat. Az Aspose.Slides ezeket az átalakításokat a [ColorTransformOperation](https://reference.aspose.com/slides/java/com.aspose.slides/colortransformoperation/) felsorolásban teszi elérhetővé.

![Alap sablon színek és a kiegészítő palettából generált világosabb és sötétebb színek](additional-palette-colors.png)

**1** – Alap sablon színek.

**2** – Az alap sablon színekből előállított világosabb és sötétebb változatok.

Az alábbi példa hat téglalapot hoz létre az `Accent4` alapján, ötön alkalmaz fényerő‑átalakításokat, és elmenti az eredményt:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape1 = slide.getShapes().addAutoShape(ShapeType.Rectangle, 10, 10, 50, 50);
    shape1.getFillFormat().setFillType(FillType.Solid);
    shape1.getFillFormat().getSolidFillColor().setSchemeColor(SchemeColor.Accent4);

    IShape shape2 = slide.getShapes().addAutoShape(ShapeType.Rectangle, 10, 70, 50, 50);
    shape2.getFillFormat().setFillType(FillType.Solid);
    shape2.getFillFormat().getSolidFillColor().setSchemeColor(SchemeColor.Accent4);
    shape2.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.MultiplyLuminance, 0.2f);
    shape2.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.AddLuminance, 0.8f);

    IShape shape3 = slide.getShapes().addAutoShape(ShapeType.Rectangle, 10, 130, 50, 50);
    shape3.getFillFormat().setFillType(FillType.Solid);
    shape3.getFillFormat().getSolidFillColor().setSchemeColor(SchemeColor.Accent4);
    shape3.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.MultiplyLuminance, 0.4f);
    shape3.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.AddLuminance, 0.6f);

    IShape shape4 = slide.getShapes().addAutoShape(ShapeType.Rectangle, 10, 190, 50, 50);
    shape4.getFillFormat().setFillType(FillType.Solid);
    shape4.getFillFormat().getSolidFillColor().setSchemeColor(SchemeColor.Accent4);
    shape4.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.MultiplyLuminance, 0.6f);
    shape4.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.AddLuminance, 0.4f);

    IShape shape5 = slide.getShapes().addAutoShape(ShapeType.Rectangle, 10, 250, 50, 50);
    shape5.getFillFormat().setFillType(FillType.Solid);
    shape5.getFillFormat().getSolidFillColor().setSchemeColor(SchemeColor.Accent4);
    shape5.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.MultiplyLuminance, 0.75f);

    IShape shape6 = slide.getShapes().addAutoShape(ShapeType.Rectangle, 10, 310, 50, 50);
    shape6.getFillFormat().setFillType(FillType.Solid);
    shape6.getFillFormat().getSolidFillColor().setSchemeColor(SchemeColor.Accent4);
    shape6.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.MultiplyLuminance, 0.5f);

    presentation.save("theme-color-palette.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Ezek a változatok a sablon színén alapulnak. Ha az `Accent4` később megváltozik, a transzformált színek az új `Accent4` értékből újraszámításra kerülnek.

### **`SchemeColor` értékek leképezése az `IColorScheme` helyekre**

A [SchemeColor](https://reference.aspose.com/slides/java/com.aspose.slides/schemecolor/) felsorolás a `Text1`, `Background1`, `Text2` és `Background2` értékeket használja, míg az [IColorScheme](https://reference.aspose.com/slides/java/com.aspose.slides/icolorscheme/) ugyanazokat a sablonhelyeket `Dark1`, `Light1`, `Dark2` és `Light2` néven teszi közzé. A leképezés rögzített:

* `Text1` = `Dark1`
* `Background1` = `Light1`
* `Text2` = `Dark2`
* `Background2` = `Light2`

Ezek ugyanazon sablonhelyek alternatív nevei; nem dinamikusan konvertált értékek.

## **Sablon betűtípusainak módosítása**

A sablon betűtípus‑sémája egy fő betűkészletet tartalmaz a címsorokhoz és egy kisebb betűkészletet a törzsszöveghez. A [IFontScheme.getMajor](https://reference.aspose.com/slides/java/com.aspose.slides/ifontscheme/) és a [IFontScheme.getMinor](https://reference.aspose.com/slides/java/com.aspose.slides/ifontscheme/) metódusok ezeknek a készleteknek a lekérését teszik lehetővé.

PowerPoint‑kompatibilis sablon betűtípus‑azonosítók használhatók a szövegformázásban:

* `+mn-lt` – Törzsszöveg Latin (Minor Latin Font)
* `+mj-lt` – Címsor Latin (Major Latin Font)
* `+mn-ea` – Törzsszöveg Kelet‑Ázsiai (Minor East Asian Font)
* `+mj-ea` – Címsor Kelet‑Ázsiai (Major East Asian Font)
* `+mn-cs` – Törzsszöveg Összetett írásrendszer (Minor Complex Script Font)
* `+mj-cs` – Címsor Összetett írásrendszer (Major Complex Script Font)

Az alábbi példa egy címsort hoz létre, amely a fő Latin sablon betűtípust használja, és egy törzssorozatot, amely a kisebb Latin sablon betűtípust használja. Ezután megváltoztatja a sablon betűtípusait és elmenti az eredményt:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape heading = slide.getShapes().addAutoShape(ShapeType.Rectangle, 40, 40, 500, 60);
    heading.getTextFrame().setText("Theme heading");
    heading.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0).getPortionFormat().setLatinFont(new FontData("+mj-lt"));

    IAutoShape body = slide.getShapes().addAutoShape(ShapeType.Rectangle, 40, 120, 500, 60);
    body.getTextFrame().setText("Theme body text");
    body.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0).getPortionFormat().setLatinFont(new FontData("+mn-lt"));

    presentation.getMasterTheme().getFontScheme().getMajor().setLatinFont(new FontData("Aptos Display"));
    presentation.getMasterTheme().getFontScheme().getMinor().setLatinFont(new FontData("Arial"));

    presentation.save("theme-fonts.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

A címsor a fő betűtípust, a törzsszöveg a kisebb betűtípust követi. Azok a szövegek, amelyeknek kifejezett betűtípus‑neve van a sablon azonosítója helyett, nem váltanak automatikusan, ha a sablon betűtípus‑sémája megváltozik.

A fő és kisebb betűkészletek tartalmazhatnak betűtípus‑leképezéseket is egyedi írásrendszerekhez, például cirill, arab, japán, grúz és thaana. Ezeknek a leképezéseknek a megtekintéséhez, hozzáadásához, cseréjéhez vagy eltávolításához lásd a [Script‑Specific Theme Fonts](/slides/hu/java/script-specific-font-mappings/) oldalt.

{{% alert color="info" title="Tip" %}}

További információk a prezentáció betűtípusaival kapcsolatban: [PowerPoint Fonts](/slides/hu/java/powerpoint-fonts/).

{{% /alert %}}

### **Sablon betűtípus‑hivatkozások feloldása**

Szöveg vizsgálatakor az [IFontData.getFontName](https://reference.aspose.com/slides/java/com.aspose.slides/ifontdata/#getFontName--) visszaadhat egy sablon hivatkozást, például `+mn-lt`, a betűcsalád neve helyett. Hívja meg az [IFontData.getFontName](https://reference.aspose.com/slides/java/com.aspose.slides/ifontdata/#getFontName-com.aspose.slides.IThemeEffectiveData-) metódust a megfelelő [IThemeEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ithemeeffectivedata/) objektummal a hivatkozás feloldásához. A `+mj` és `+mn` előtagok a fő és kisebb betűkészleteket választják; a `-lt`, `-ea` és `-cs` utótagok a latin, kelet‑ázsiai és összetett írásrendszeri betűtípusokat jelölik.

Szerezze be a hatékony sablont az [IThemeable.createThemeEffective](https://reference.aspose.com/slides/java/com.aspose.slides/ithemeable/#createThemeEffective--) metódussal azon objektumnál, amelynek a sablonja a vizsgált szövegre vonatkozik. Általános szöveg esetén a dián hívja meg ezt a metódust, így a kontextus tartalmazza a dia örökölt sablonját és a helyi felülbírálásokat. Elrendezés vagy mester vizsgálatakor használja annak saját hatékony sablonját. Ne tételezze, hogy az első mester sablonja minden diára érvényes.

Az alábbi példa egy szövegrészt hoz létre, amely kifejezetten a kisebb Latin betűtípust hivatkozza. Egy diára inicializálja a betűtípus‑sémát az [IOverrideTheme.initFontSchemeFromInherited](https://reference.aspose.com/slides/java/com.aspose.slides/ioverridetheme/#initFontSchemeFromInherited--) metódussal, és a fő és kisebb Latin családokat `Arial`‑ra és `Calibri`‑ra állítja, így az eredmény bemeneti fájl nélkül reprodukálható.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IOverrideTheme theme = slide.getThemeManager().getOverrideTheme();
    theme.initFontSchemeFromInherited();
    theme.getFontScheme().getMajor().setLatinFont(new FontData("Arial"));
    theme.getFontScheme().getMinor().setLatinFont(new FontData("Calibri"));

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 60);
    shape.getTextFrame().setText("Text using the minor theme font");

    IPortion portion = shape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0);
    portion.getPortionFormat().setLatinFont(new FontData("+mn-lt"));

    IFontData font = portion.getPortionFormat().getLatinFont();
    IThemeEffectiveData effectiveTheme = slide.createThemeEffective();
    System.out.println(font.getFontName() + " -> " + font.getFontName(effectiveTheme));

    FontData explicitFont = new FontData("Verdana");
    System.out.println(explicitFont.getFontName() + " -> " + explicitFont.getFontName(effectiveTheme));
} finally {
    presentation.dispose();
}
```

A kimenet `+mn-lt -> Calibri`, ezt követi `Verdana -> Verdana`. A tárolt hivatkozás változatlan marad, míg a kifejezett családnevet változatlanul visszaadja. Ha a rész `+mj-lt`‑t használt volna, ebben a sablonban `Arial`‑ra oldódna fel.

A sablon hivatkozás feloldása megadja a sablon által meghatározott betűcsaládot. Nem ellenőrzi a betűtípus‑elérhetőséget, vagy azt, hogy a renderelés során mely betűfájl kerül végül felhasználásra. Lásd a [Font Selection Sequence](/slides/hu/java/font-selection-sequence/) és a [Font Substitution](/slides/hu/java/font-substitution/) oldalakat az ezekkel kapcsolatos lépésekhez.

## **Sablon másolása vagy alkalmazása**

Az alábbi munkafolyamatok különböző sablonnal kapcsolatos problémákat oldanak meg.

### **Külső sablon alkalmazása egy mesterhez tartozó diákra**

Használja az [IMasterSlide.applyExternalThemeToDependingSlides](https://reference.aspose.com/slides/java/com.aspose.slides/imasterslide/) metódust, ha egy PowerPoint sablonfájlt (`.thmx`) szeretne alkalmazni, és minden olyan diát újratervezni, amely egy adott mesterhez kapcsolódik. Válassza ki a mestert a [Presentation.getMasters](https://reference.aspose.com/slides/java/com.aspose.slides/presentation/) gyűjteményből, amely a [IMasterSlideCollection](https://reference.aspose.com/slides/java/com.aspose.slides/imasterslidecollection/) interfészt valósítja meg, és adja át a metódusnak a sablonfájl elérési útját.

A metódus a következő műveleteket hajtja végre:

1. Létrehoz egy új mesterdiát a kiválasztott mester alapján.
1. Alkalmazza a külső sablont az új mesterre.
1. Az új mestert hozzárendeli azokhoz a diákhoz, amelyek korábban a kiválasztott mesterhez tartoztak.
1. Visszaadja a frissen létrehozott [IMasterSlide](https://reference.aspose.com/slides/java/com.aspose.slides/imasterslide/) objektumot.

Az alábbi példa egy külső sablont alkalmaz a első mesterhez tartozó diákra, és elmenti a prezentációt:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("presentation.pptx");
try {
    IMasterSlide selectedMaster = presentation.getMasters().get_Item(0);

    IMasterSlide themedMaster = selectedMaster.applyExternalThemeToDependingSlides("corporate-theme.thmx");
    System.out.println("Created master: " + themedMaster.getName());

    presentation.save("presentation-with-external-theme.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Érvénytelen, sérült vagy nem támogatott sablon esetén [PptxReadException](https://reference.aspose.com/slides/java/com.aspose.slides/pptxreadexception/) keletkezhet. Ellenőrizze a felhasználók által megadott útvonalakat, kezelje a fájlrendszer‑hozzáférési hibákat, és csak akkor mentse a prezentációt, ha a sablon sikeresen alkalmazásra került.

Csak azok a diák kerülnek átállításra, amelyek a kiválasztott mesterhez tartoztak. A más mesterekhez tartozó diákok megtartják meglévő mestereiket és sablonjaikat. A sablonra érzékeny színek, betűtípusok, kitöltések, vonalak, háttér és effektusok a külső sablon szerint kerülnek feloldásra. A közvetlenül hozzárendelt színek, betűtípusok, kitöltések és egyéb explicit formázások változatlanok maradhatnak. Az elrendezés‑ és dia‑szintű felülbírálások is felülírhatják az új mesterből örökölt értékeket.

A sablon hivatkozhat olyan betűtípusokra, amelyek nincsenek jelen a futtatási környezetben. Az egységes megjelenítés és export érdekében telepítse a szükséges betűtípusokat, biztosítsa őket [egyedi betűtípus‑források](/slides/hu/java/custom-font/) révén, vagy konfigurálja a [betűtípus‑helyettesítést](/slides/hu/java/font-substitution/).

Ez egy közvetlen mester‑szintű munkafolyamat: a metódus egy `.thmx` fájl elérési útját várja, és nem igényel manuális dia‑ vagy elrendezés‑szintű sablon felülbírálások létrehozását.

### **Különböző külső sablonok alkalmazása több‑mesteres prezentációban**

Ha a megfelelő mester előre nem ismert, szerezze be egy reprezentatív dia segítségével a [ISlide.getLayoutSlide](https://reference.aspose.com/slides/java/com.aspose.slides/islide/) és a [ILayoutSlide.getMasterSlide](https://reference.aspose.com/slides/java/com.aspose.slides/ilayoutslide/) metódusokkal. A sablonok alkalmazása előtt tárolja el az eredeti mesterhivatkozásokat, mivel minden hívás egy új mestert hoz létre a prezentációban.

Az alábbi példa két szekció diáit használja a mesterek megtalálásához, és mindegyik csoportra külön külső sablont alkalmaz:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("multi-master-presentation.pptx");
try {
    if (presentation.getSlides().size() < 5) {
        System.out.println("The presentation does not contain the expected representative slides.");
    } else {
        IMasterSlide firstGroupMaster = presentation.getSlides().get_Item(0).getLayoutSlide().getMasterSlide();
        IMasterSlide secondGroupMaster = presentation.getSlides().get_Item(4).getLayoutSlide().getMasterSlide();

        if (firstGroupMaster.getSlideId() == secondGroupMaster.getSlideId()) {
            System.out.println("The representative slides use the same master.");
        } else {
            IMasterSlide firstThemedMaster = firstGroupMaster.applyExternalThemeToDependingSlides("blue-theme.thmx");
            IMasterSlide secondThemedMaster = secondGroupMaster.applyExternalThemeToDependingSlides("green-theme.thmx");

            System.out.println("First themed master: " + firstThemedMaster.getName());
            System.out.println("Second themed master: " + secondThemedMaster.getName());

            presentation.save("multi-master-with-external-themes.pptx", SaveFormat.Pptx);
        }
    }
} finally {
    presentation.dispose();
}
```

Az első hívás csak az `firstGroupMaster`‑hez tartozó diákokat érinti, a második csak a `secondGroupMaster`‑hez tartozókat. A többi mesterhez tartozó diákok nem kapnak új formázást.

### **Forrás sablon megőrzése diák áthelyezésekor**

Ha egy diát egy másik prezentációba szeretne áthelyezni, miközben megőrzi az eredeti megjelenést, klónozza a forrás mestert a célprezentációba az [IMasterSlideCollection.addClone](https://reference.aspose.com/slides/java/com.aspose.slides/imasterslidecollection/) segítségével, majd klónozza a diát az [ISlideCollection.addClone](https://reference.aspose.com/slides/java/com.aspose.slides/islidecollection/) és a klónozott mesterrel. Ez együtt viszi a mestert, az elrendezéseit és a kapcsolódó sablont.

```java
import com.aspose.slides.*;

Presentation source = new Presentation("source-theme.pptx");
try {
    Presentation target = new Presentation("target.pptx");
    try {
        ISlide sourceSlide = source.getSlides().get_Item(0);

        IMasterSlide sourceMaster = sourceSlide.getLayoutSlide().getMasterSlide();
        IMasterSlide clonedMaster = target.getMasters().addClone(sourceMaster);

        target.getSlides().addClone(sourceSlide, clonedMaster, true);

        target.save("theme-preserved.pptx", SaveFormat.Pptx);
    } finally {
        target.dispose();
    }
} finally {
    source.dispose();
}
```

Ez a preferált munkafolyamat, ha a forrásdia megjelenése a célhelyen is változatlanul kell, hogy maradjon. Az egyszerű tartalomklónozás egy nem kapcsolódó célmesterre megváltoztathatja a sablon‑alapú színeket, betűtípusokat, háttereket és effektusokat.

### **Sablon értékek alkalmazása meglévő diára**

Ha a cél dia a jelenlegi mesterén és elrendezésén marad, inicializáljon egy dia‑szintű felülbírálást a forrás sablonból. A [OverrideTheme.initColorSchemeFrom](https://reference.aspose.com/slides/java/com.aspose.slides/overridetheme/), a [OverrideTheme.initFontSchemeFrom](https://reference.aspose.com/slides/java/com.aspose.slides/overridetheme/) és a [OverrideTheme.initFormatSchemeFrom](https://reference.aspose.com/slides/java/com.aspose.slides/overridetheme/) metódusok a három fő sablon‑komponenst másolják a felülbírálásba.

```java
import com.aspose.slides.*;

Presentation source = new Presentation("source-theme.pptx");
try {
    Presentation target = new Presentation("target.pptx");
    try {
        ISlide targetSlide = presentation.getSlides().get_Item(0);

        IOverrideTheme overrideTheme = targetSlide.getThemeManager().getOverrideTheme();
        overrideTheme.initColorSchemeFrom(source.getMasterTheme().getColorScheme());
        overrideTheme.initFontSchemeFrom(source.getMasterTheme().getFontScheme());
        overrideTheme.initFormatSchemeFrom(source.getMasterTheme().getFormatScheme());

        target.save("theme-applied-to-slide.pptx", SaveFormat.Pptx);
    } finally {
        target.dispose();
    }
} finally {
    source.dispose();
}
```

Ez megváltoztatja a dia által használt sablont anélkül, hogy a többi dia örökölt sablonját módosítaná. A helyi felülbírálás eltávolításához és az örökölt értékek visszaállításához hívja meg az [OverrideTheme.clear](https://reference.aspose.com/slides/java/com.aspose.slides/overridetheme/) metódust.

### **Sablon felülbírálás alkalmazása egy elrendezésre**

Az elrendezés‑szintű felülbírálás az arra épülő diákra vonatkozik, kivéve ha egy adott dia saját felülbírálást tartalmaz. Ugyanezeket a inicializálási metódusokat a [LayoutSlideThemeManager](https://reference.aspose.com/slides/java/com.aspose.slides/layoutslidethememanager/) segítségével is használhatja:

```java
import com.aspose.slides.*;

Presentation source = new Presentation("source-theme.pptx");
try {
    Presentation target = new Presentation("target.pptx");
    try {
        ISlide targetSlide = presentation.getSlides().get_Item(0);

        ILayoutSlide targetLayout = targetSlide.getLayoutSlide();
        IOverrideTheme overrideTheme = targetLayout.getThemeManager().getOverrideTheme();
        overrideTheme.initColorSchemeFrom(source.getMasterTheme().getColorScheme());
        overrideTheme.initFontSchemeFrom(source.getMasterTheme().getFontScheme());
        overrideTheme.initFormatSchemeFrom(source.getMasterTheme().getFormatScheme());

        target.save("theme-applied-to-layout.pptx", SaveFormat.Pptx);
    } finally {
        target.dispose();
    }
} finally {
    source.dispose();
}
```

Használjon mester‑ vagy prezentáció‑szintű sablont, ha sok elrendezésnek és diáknak közös alapdesignra van szüksége, elrendezés‑felülbírálást, ha egy elrendezéscsaládnak eltérő stílusra van szüksége, és dia‑felülbírálást csak valódi kivételekhez. A túlzott dia‑szintű felülbírálások nehezebbé teszik a későbbi globális sablonváltozások előrejelzését.


<!-- visual-explanation:presentation-theme:start -->
[![Egy mester sablon két elrendezést táplál; egy elrendezés felülbírálás a diákra hat, kivéve egy helyi felülbírálással rendelkező diát.](visual-presentation-theme-20ad12f2193b.svg)](visual-presentation-theme-20ad12f2193b.svg)

*Egy elrendezés felülbírálása az arra épülő diákra vonatkozik, hacsak egy dia nem ad meg saját felülbírálást. A sablon‑alapú értékek a feloldott sémát követik; az explicit formázású objektumok megtarthatják helyi megjelenésüket. A felülbírálásokat a tervezett kivétel mértékéhez igazítsa.*
<!-- visual-explanation:presentation-theme:end -->

## **Téma háttérstílusainak frissítése**

A sablon háttér‑kitöltései a [IFormatScheme.getBackgroundFillStyles](https://reference.aspose.com/slides/java/com.aspose.slides/iformatscheme/)‑ben vannak tárolva. A PowerPoint a felhasználói felületén több háttér‑választást is megjeleníthet, mint a fizikailag ebben a gyűjteményben tárolt kitöltés‑definíciók száma, mert a felület a sablon‑kitöltéseket sablon‑színekkel és egyéb stílushivatkozásokkal kombinálhatja.

![PowerPoint háttérstílus galéria egy prezentációs sablonhoz](presentation-design_8.png)

Mielőtt háttérstílust használna, vizsgálja meg a tárolt gyűjteményt és a jelenlegi [Background.getStyleIndex](https://reference.aspose.com/slides/java/com.aspose.slides/background/) értéket. A `0`‑as stílusindex azt jelenti, hogy nincs sablon‑kitöltés; a pozitív értékek sablon háttér‑stílus‑hivatkozások. Ez eltér attól, ha közvetlenül a Java gyűjteményt indexeli, ahol a `get_Item(0)` az első tárolt elemet jelenti. Ne tételezze, hogy minden prezentáció ugyanannyi háttér‑kitöltés‑stílussal rendelkezik.

Az alábbi példa megjeleníti a rendelkezésre álló háttér‑kitöltések számát, sablon‑háttér‑hivatkozást ad az első mesterhez, és elmenti a prezentációt:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("input.pptx");
try {
    IFillFormatCollection backgroundStyles = presentation.getMasterTheme().getFormatScheme().getBackgroundFillStyles();
    System.out.println("Background fill styles: " + backgroundStyles.size());
    if (backgroundStyles.size() == 0) {
        throw new IllegalStateException("The presentation theme does not contain background fill styles.");
    }

    IMasterSlide masterSlide = presentation.getMasters().get_Item(0);
    masterSlide.getBackground().setType(BackgroundType.Themed);
    masterSlide.getBackground().setStyleIndex(1);

    presentation.save("theme-background.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

A látható eredmény a mester által hivatkozott sablonbejegyzéstől és az elrendezés‑ vagy dia‑szintű háttér‑felülbírálásoktól függ. Ha egy dia saját háttérrel rendelkezik, csak a mester háttér megváltoztatása nem biztos, hogy az adott diát is módosítja. Használja a [Background.getEffective](https://reference.aspose.com/slides/java/com.aspose.slides/background/) metódust, ha a teljes háttérre van szüksége az öröklődés alkalmazása után.

{{% alert color="warning" title="Warning" %}}

Ne kezelje a stílusindexet nullától kezdődő gyűjtemény‑indexként. Kerülje a stílusszámok kódba való rögzítését egy fájlból, és ne tételezze fel, hogy ugyanaz a megjelenés egy másik fájlban is létezik; a sablon‑stílusdefiníciók prezentációnként eltérőek.
{{% /alert %}}

{{% alert color="info" title="Tip" %}}

Közvetlen háttérformázáshoz és háttér‑öröklődéshez lásd a [Presentation Background](/slides/hu/java/presentation-background/) oldalt.
{{% /alert %}}

## **Téma effektusainak frissítése**

A sablon formátum‑sémája különálló kitöltés, vonal és effektus‑stílus‑gyűjteményeket tartalmaz, amelyeket a [IFormatScheme.getFillStyles](https://reference.aspose.com/slides/java/com.aspose.slides/iformatscheme/), a [IFormatScheme.getLineStyles](https://reference.aspose.com/slides/java/com.aspose.slides/iformatscheme/) és a [IFormatScheme.getEffectStyles](https://reference.aspose.com/slides/java/com.aspose.slides/iformatscheme/) metódusok tesznek közzé. A tipikus Office sablonok gyakran három fő stílusbejegyzést tartalmaznak, amelyek vizuálisan a finom, közepes és intenzív formázásnak felelnek meg, de a kódnak minden gyűjteményt ellenőriznie kell, ahelyett, hogy fix számra támaszkodna.

![Finom, közepes és intenzív sablon‑effektusok ugyanazon alakzaton alkalmazva](presentation-design_10.png)

Java‑ban ezeknek a gyűjteményeknek az indexelése nullától indul: a `get_Item(0)` az első tárolt stílust, a `get_Item(2)` pedig a harmadikat adja. Az alakzat‑stílushivatkozás‑indexek egy külön fogalom, amelyet az [IShapeStyle](https://reference.aspose.com/slides/java/com.aspose.slides/ishapestyle/) tesz közzé. Egy sablon‑stílus módosítása befolyásolja az arra hivatkozó alakzatokat; a közvetlen formázást használó alakzatok változatlanok maradhatnak.

Az alábbi példa ellenőrzi, hogy a szükséges stílusbejegyzések léteznek‑e, módosítja az első vonal‑stílust, a harmadik kitöltés‑stílust, engedélyezi a külső árnyékot a harmadik effektus‑stílusban, és elmenti az eredményt:

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation("Subtle_Moderate_Intense.pptx");
try {
    IFormatScheme formatScheme = presentation.getMasterTheme().getFormatScheme();
    if (formatScheme.getLineStyles().size() < 1 || formatScheme.getFillStyles().size() < 3 || formatScheme.getEffectStyles().size() < 3) {
        throw new IllegalStateException("The theme does not contain the style entries required by this example.");
    }
    formatScheme.getLineStyles().get_Item(0).getFillFormat().setFillType(FillType.Solid);
    formatScheme.getLineStyles().get_Item(0).getFillFormat().getSolidFillColor().setColor(Color.RED);
    formatScheme.getFillStyles().get_Item(2).setFillType(FillType.Solid);
    formatScheme.getFillStyles().get_Item(2).getSolidFillColor().setColor(new Color(34, 139, 34));
    IEffectFormat effectFormat = formatScheme.getEffectStyles().get_Item(2).getEffectFormat();
    effectFormat.enableOuterShadowEffect();
    effectFormat.getOuterShadowEffect().setDistance(10f);

    presentation.save("theme-effects.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Az ezekre a helyekre hivatkozó alakzatok esetén az első sablon‑vonal‑stílus piros lesz, a harmadik sablon‑kitöltés‑stílus szilárd erdőzöld, a harmadik effektus‑stílus pedig 10 pont távolságú külső árnyékot kap. A pontos vizuális eredmény továbbra is attól függ, hogy melyik stílushelyet hivatkozza az egyes alakzat, és hogy a közvetlen formázás felülbírálja‑e a sablont.

![Téma‑effektus‑stílusok a vonal, kitöltés és árnyék beállításainak módosítása után](presentation-design_11.png)

## **Alakzat számára sablon kitöltés‑ és vonalstílusok kiválasztása**

Egy alakzat a [IShapeStyle.setFillStyleIndex](https://reference.aspose.com/slides/java/com.aspose.slides/ishapestyle/#setFillStyleIndex-short-) és a [IShapeStyle.setLineStyleIndex](https://reference.aspose.com/slides/java/com.aspose.slides/ishapestyle/#setLineStyleIndex-int-) metódusok segítségével függetlenül választhatja ki a kitöltés és a körvonal stílusát. Mindkét metódusnál az `1` index a megfelelő sablon‑gyűjtemény első bejegyzését (`get_Item(0)`) jelenti, a `2` index a másodikat (`get_Item(1)`).

Az alábbi példa két kitöltés‑stílust hoz létre (arany és égszínkék) és két vonal‑stílust (sötétkék 6 pt‑es és sötétvörös 12 pt‑es) az új prezentáció alapértelmezett sablonjában. A diát három szakaszban menti, hogy össze tudja hasonlítani az eredményeket a PowerPoint‑ban.

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    IFormatScheme styles = presentation.getMasterTheme().getFormatScheme();

    IFillFormat goldFill = styles.getFillStyles().get_Item(0);
    goldFill.setFillType(FillType.Solid);
    goldFill.getSolidFillColor().setColor(new Color(255, 215, 0));
    IFillFormat blueFill = styles.getFillStyles().get_Item(1);
    blueFill.setFillType(FillType.Solid);
    blueFill.getSolidFillColor().setColor(new Color(135, 206, 235));

    ILineFormat thinLine = styles.getLineStyles().get_Item(0);
    thinLine.getFillFormat().setFillType(FillType.Solid);
    thinLine.getFillFormat().getSolidFillColor().setColor(new Color(0, 0, 139));
    thinLine.setWidth(6);
    ILineFormat thickLine = styles.getLineStyles().get_Item(1);
    thickLine.getFillFormat().setFillType(FillType.Solid);
    thickLine.getFillFormat().getSolidFillColor().setColor(new Color(139, 0, 0));
    thickLine.setWidth(12);

    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();
    IAutoShape left = shapes.addAutoShape(ShapeType.Rectangle, 100, 205, 200, 130);
    IAutoShape right = shapes.addAutoShape(ShapeType.Rectangle, 420, 205, 200, 130);
    left.getShapeStyle().setFillStyleIndex((short) 1);
    right.getShapeStyle().setFillStyleIndex((short) 2);
    left.getShapeStyle().setLineStyleIndex(1);
    right.getShapeStyle().setLineStyleIndex(1);
    presentation.save("01-initial.pptx", SaveFormat.Pptx);

    right.getShapeStyle().setLineStyleIndex(2);
    presentation.save("02-line-changed.pptx", SaveFormat.Pptx);

    goldFill.getSolidFillColor().setColor(new Color(46, 139, 87));
    presentation.save("03-theme-changed.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

| Kezdeti stílusok | A jobb körvonal módosítása | Az első sablon‑kitöltés szerkesztése |
|:---:|:---:|:---:|
| ![Arany és égszínkék téglalapok egyező vékony sötétkék körvonallal](theme-style-initial.png) | ![Az égszínkék téglalap most vastag, sötétvörös körvonallal](theme-style-line-changed.png) | ![A bal téglalap most zöld, a körvonalok változatlanok](theme-style-fill-changed.png) |

Egy másik vonal‑stílus kiválasztása csak a jobb téglalap körvonalát módosítja. Az első sablon‑kitöltés szerkesztése minden, azt használó alakzatra hat, így itt csak a bal téglalap válik zölddé.

Egy már meglévő alakzaton egy helyi kitöltő‑szín, vonal‑szín vagy vonalvastagság felülbírálhatja a sablon‑stílus ezen részét. Ha egy stílus‑index módosítása nem hoz látható változást, ellenőrizze az alakzat [közvetlen formázását](/slides/hu/java/shape-formatting/).

## **Annak meghatározása, hogy egy hatékony szilárd kitöltés sablon‑színt használ-e**

A kitöltés lehet közvetlenül egy objektumon tárolva vagy örökölve egy bekezdéstől, elrendezéstől, mestertől, sablon‑stílustól vagy egy másik formázási szinttől. Hívja meg az [IFillFormat.getEffective](https://reference.aspose.com/slides/java/com.aspose.slides/ifillformat/) metódust a hierarchia feloldásához, amely immutábilis [IFillFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ifillformateffectivedata/) objektumot ad vissza. Először ellenőrizze az [IFillFormatEffectiveData.getFillType](https://reference.aspose.com/slides/java/com.aspose.slides/ifillformateffectivedata/) értékét. Csak ha `FillType.Solid`, olvassa el a szilárd‑kitöltés tulajdonságait.

Szilárd kitöltés esetén az [IFillFormatEffectiveData.getSolidFillColor](https://reference.aspose.com/slides/java/com.aspose.slides/ifillformateffectivedata/) a végleges renderelt RGB értéket adja vissza az öröklődés, a sablon‑keresés és a szín‑átalakítások alkalmazása után. Az [IFillFormatEffectiveData.getSolidFillSchemeColor](https://reference.aspose.com/slides/java/com.aspose.slides/ifillformateffectivedata/) a megfelelő logikai [SchemeColor](https://reference.aspose.com/slides/java/com.aspose.slides/schemecolor/) helyet adja vissza, például `Text1` vagy `Accent6`. A `SchemeColor.NotDefined` érték azt jelenti, hogy a hatékony szilárd kitöltés nem egy séma‑színen alapul. Olyan munkafolyamatokban, ahol a kitöltések vagy sablon‑színek vagy közvetlen RGB színek, ez az érték a közvetlen RGB kitöltést jelöli.

Ne használja csak a helyi [IColorFormat.getSchemeColor](https://reference.aspose.com/slides/java/com.aspose.slides/icolorformat/) értéket a kitöltés osztályozásához. Például egy szövegrésznek lehet nincs helyi séma‑színe (`NotDefined`), míg a hatékony kitöltése örökölt sablon‑színt kap, amely `Text1` vagy `Accent6`‑ra feloldódik. Ezzel szemben a `getSolidFillSchemeColor` megmutatja, mely logikai sablon‑helyből származik a hatékony szín, de nem jelzi, hogy ez a hely az objektumtól, bekezdéstől, elrendezéstől, mestertől vagy más szinttől származik.

Az alábbi példa betölti egy prezentációt, auditálja mind az alakzat‑kitöltéseket, mind a szövegrész‑kitöltéseket, kiírja minden végső RGB értéket és a hozzá tartozó séma‑színt, valamint megjelöli azokat a szilárd kitöltéseket, amelyek nem követik a sablon‑szín változásait:

```java
import com.aspose.slides.*;
import java.awt.Color;
import java.util.function.BiConsumer;

BiConsumer<String, IFillFormat> auditFill = (objectName, localFill) -> {
    IFillFormatEffectiveData effectiveFill = localFill.getEffective();

    if (effectiveFill.getFillType() != FillType.Solid) {
        System.out.println(objectName + ": fill type = " + effectiveFill.getFillType() + "; not a solid fill.");
        return;
    }

    Color rgb = effectiveFill.getSolidFillColor();
    int effectiveSchemeColor = effectiveFill.getSolidFillSchemeColor();
    int localSchemeColor = localFill.getSolidFillColor().getSchemeColor();

    System.out.printf("%s: RGB = #%02X%02X%02X%n", objectName, rgb.getRed(), rgb.getGreen(), rgb.getBlue());
    System.out.println(objectName + ": local scheme = " + localSchemeColor + ", effective scheme = " + effectiveSchemeColor);

    if (effectiveSchemeColor == SchemeColor.NotDefined) {
        System.out.println(objectName + ": direct RGB or another non-scheme fill; audit as theme-independent.");
    } else {
        System.out.println(objectName + ": theme-dependent through " + effectiveSchemeColor + ".");
    }
};

Presentation presentation = new Presentation("input.pptx");
try {
    int slideCount = presentation.getSlides().size();
    for (int slideIndex = 0; slideIndex < slideCount; slideIndex++) {
        ISlide slide = presentation.getSlides().get_Item(slideIndex);

        int shapeCount = slide.getShapes().size();
        for (int shapeIndex = 0; shapeIndex < shapeCount; shapeIndex++) {
            IShape shape = slide.getShapes().get_Item(shapeIndex);
            String shapeName = "Slide " + (slideIndex + 1) + ", shape " + (shapeIndex + 1);
            auditFill.accept(shapeName, shape.getFillFormat());

            if (shape instanceof IAutoShape) {
                IAutoShape autoShape = (IAutoShape) shape;
                int paragraphCount = autoShape.getTextFrame().getParagraphs().getCount();
                for (int paragraphIndex = 0; paragraphIndex < paragraphCount; paragraphIndex++) {
                    IParagraph paragraph = autoShape.getTextFrame().getParagraphs().get_Item(paragraphIndex);

                    int portionCount = paragraph.getPortions().getCount();
                    for (int portionIndex = 0; portionIndex < portionCount; portionIndex++) {
                        IPortion portion = paragraph.getPortions().get_Item(portionIndex);
                        String portionName = shapeName + ", paragraph " + (paragraphIndex + 1) + ", portion " + (portionIndex + 1);
                        auditFill.accept(portionName, portion.getPortionFormat().getFillFormat());
                    }
                }
            }
        }
    }
} finally {
    presentation.dispose();
}
```

Az `NotDefined` ágazat egy auditlistát biztosít a szilárd kitöltésekről, amelyek nem reagálnak a sablon‑színhelyek változásaira. Tekintse át ezeket az objektumokat, amikor egy prezentációnak új márkaszínpalettát kell követnie. A jelentett RGB érték továbbra is a jelenlegi megjelenést mutatja, míg a séma‑érték magyarázza, hogy a megjelenés összekapcsolódik‑e a sablonnal.

A hatékony formátum‑objektumok pillanatfelvételek. A prezentáció sablonjának, egy sablon‑felülbírálásnak vagy bármely örökölt formázásnak a módosítása után hívja meg újra a `getEffective`‑et, és olvassa ki az új `IFillFormatEffectiveData` objektumot, mielőtt összehasonlítaná vagy jelentést készítene a színekről.

## **Hatékony sablon értékek beolvasása**

A nyers sablonobjektumok azt mutatják, hogy mi van definiálva egy adott szinten. A hatékony értékek azt mutatják, hogy egy dia vagy alakzat valójában mit használ az öröklődés és a helyi felülbírálások feloldása után. Diára a [BaseOverrideThemeManager.createThemeEffective](https://reference.aspose.com/slides/java/com.aspose.slides/baseoverridethememanager/) hívható. Háttérre a [Background.getEffective](https://reference.aspose.com/slides/java/com.aspose.slides/background/), kitöltésre pedig a [FillFormat.getEffective](https://reference.aspose.com/slides/java/com.aspose.slides/fillformat/) használható.

Az alábbi példa beolvassa egy dia hatékony sablonját, háttérét és az első alakzat kitöltését:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("input.pptx");
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IThemeEffectiveData effectiveTheme = slide.getThemeManager().createThemeEffective();
    IBackgroundEffectiveData effectiveBackground = slide.getBackground().getEffective();

    System.out.println("Effective major Latin font: " + effectiveTheme.getFontScheme().getMajor().getLatinFont().getFontName());
    System.out.println("Effective minor Latin font: " + effectiveTheme.getFontScheme().getMinor().getLatinFont().getFontName());
    System.out.println("Effective background fill type: " + effectiveBackground.getFillFormat().getFillType());

    if (slide.getShapes().size() > 0) {
        IFillFormatEffectiveData effectiveFill = slide.getShapes().get_Item(0).getFillFormat().getEffective();
        System.out.println("First shape effective fill type: " + effectiveFill.getFillType());
        if (effectiveFill.getFillType() == FillType.Solid) {
            System.out.println("First shape effective fill color: " + effectiveFill.getSolidFillColor());
        }
    }
} finally {
    presentation.dispose();
}
```

Használja a hatékony adatokat renderelési diagnosztikához, validáláshoz és összehasonlításokhoz. Ha csak a [Presentation.getMasterTheme](https://reference.aspose.com/slides/java/com.aspose.slides/presentation/)‑et vizsgálja, lemaradhat egy mester, elrendezés, dia vagy alakzat felülbírálásáról, amely megváltoztatja a végső megjelenést.

## **GYIK**

**Az külső sablon alkalmazása érinti-e a prezentáció minden diáját?**

Nem. Az [IMasterSlide.applyExternalThemeToDependingSlides](https://reference.aspose.com/slides/java/com.aspose.slides/imasterslide/) csak azoknak a diáknak az újra‑rendelését végzi, amelyek a kiválasztott mesterhez tartoztak. A más mestereket használó diák megtartják meglévő sablonjaikat.

**Alkalmahatsz‑e egy sablont egyetlen diára anélkül, hogy a mestert módosítanád?**

Igen. Használja a dia [SlideThemeManager](https://reference.aspose.com/slides/java/com.aspose.slides/slidethememanager/)‑ét, és inicializálja annak felülbíráló sablonját. A változtatás csak arra a diára vonatkozik; a többi dia továbbra is a meglévő sablonját örökli.

**Mi a legbiztonságosabb módja egy sablon átvitelének egyik prezentációból a másikba?**

Diák mozgatásakor és az eredeti megjelenés megőrzésekor klónozza a forrás mestert a célba, majd a diát is klónozza azzal a mesterrel a [IMasterSlideCollection.addClone](https://reference.aspose.com/slides/java/com.aspose.slides/imasterslidecollection/) és az [ISlideCollection.addClone](https://reference.aspose.com/slides/java/com.aspose.slides/islidecollection/) segítségével. Így a mester, az elrendezések és a sablon együtt maradnak.

**Hogyan tekintheted meg a hatékony értékeket az öröklődés és a felülbírálások után?**

Használja a [BaseOverrideThemeManager.createThemeEffective](https://reference.aspose.com/slides/java/com.aspose.slides/baseoverridethememanager/) metódust egy dia vagy elrendezés sablonjának, valamint a megfelelő hatékony‑adat metódusokat a formátumobjektumokhoz, mint a [Background.getEffective](https://reference.aspose.com/slides/java/com.aspose.slides/background/) és a [FillFormat.getEffective](https://reference.aspose.com/slides/java/com.aspose.slides/fillformat/). Ezek az API‑k a öröklődés és a felülbírálások után feloldott értékeket adják vissza.