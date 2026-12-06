---
title: Prezentációs témák kezelése Androidon
linktitle: Prezentációs téma
type: docs
weight: 10
url: /hu/androidjava/presentation-theme/
keywords:
- PowerPoint téma
- prezentációs téma
- dia téma
- téma beállítása
- téma módosítása
- téma kezelése
- külső téma
- THMX
- téma szín
- kiegészítő paletta
- téma betűtípus
- téma stílus
- téma effektus
- PowerPoint
- OpenDocument
- prezentáció
- Android
- Java
- Aspose.Slides
description: "A prezentáció fő témáit az Aspose.Slides for Android Java segítségével kezelhetjük, létrehozhatjuk, testre szabhatjuk és konvertálhatjuk a PowerPoint fájlokat következetes márkaarculattal."
---
## **Bevezetés**

A prezentációs téma egy koordinált szín-, betűtípus-, háttérstílus-, kitöltés-, vonal- és effektuskészletet definiál. A témát figyelembe vevő objektumok ezekre a megosztott definíciókra hivatkoznak, ahelyett, hogy minden vizuális tulajdonságot állandó értékként tárolnának, így egy téma változtatás egyszerre sok objektumot frissíthet.

Az Aspose.Slides-ban a prezentáció szintű téma a [Presentation.getMasterTheme](https://reference.aspose.com/slides/androidjava/com.aspose.slides/presentation/) segítségével érhető el. A prezentáció alacsonyabb szinteken is tartalmazhat téma‑felülírásokat. Egy master felülírhatja a prezentáció témáját a [MasterThemeManager.getOverrideTheme](https://reference.aspose.com/slides/androidjava/com.aspose.slides/masterthememanager/) segítségével, míg egy elrendezés vagy egy egyedi dia felülírhatja az örökölt témát a [BaseOverrideThemeManager.getOverrideTheme](https://reference.aspose.com/slides/androidjava/com.aspose.slides/baseoverridethememanager/) segítségével. Gyakorlatban egy dia hatékony témáját ez a öröklődési lánc oldja fel: prezentációs téma, master‑felülírás, elrendezés‑felülírás és dia‑felülírás.

![Témaelemek: színek, betűtípusok, háttérstílusok és effektusok](theme-constituents.png)

Az alábbi szakaszok a leggyakoribb téma‑munkafolyamatokat mutatják be: téma ellenőrzése, színek és betűtípusok módosítása, téma másolása vagy alkalmazása, háttér‑ és effektusstílusok frissítése, valamint a hatékony értékek kiolvasása az öröklődés és a felülírások feloldása után.

## **Téma ellenőrzése**

A [MasterTheme](https://reference.aspose.com/slides/androidjava/com.aspose.slides/mastertheme/) objektum a téma szín‑sémáját, betűtípus‑sémáját és formátumsémáját a [MasterTheme.getColorScheme](https://reference.aspose.com/slides/androidjava/com.aspose.slides/mastertheme/), a [MasterTheme.getFontScheme](https://reference.aspose.com/slides/androidjava/com.aspose.slides/mastertheme/) és a [MasterTheme.getFormatScheme](https://reference.aspose.com/slides/androidjava/com.aspose.slides/mastertheme/) segítségével teszi elérhetővé. Ezeknek a gyűjteményeknek az ellenőrzése a módosítások előtt különösen hasznos, ha a prezentáció külső forrásból származik, mivel a stílusbejegyzések száma és tartalma változhat.

Az alábbi példa beolvassa a fő téma tulajdonságait, és jelentést készít arról, hogy hány háttér‑, kitöltés‑, vonal‑ és effektusstílus van tárolva a témában:

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation("input.pptx");
try {
    IMasterTheme theme = presentation.getMasterTheme();
    int accent1 = theme.getColorScheme().getAccent1().getColor();
    
    System.out.println("Theme name: " + theme.getName());
    System.out.println(String.format("Accent 1: Color [A=%d, R=%d, G=%d, B=%d]", Color.alpha(accent1), Color.red(accent1), Color.green(accent1), Color.blue(accent1)));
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

Ha a fájl több master‑t használ, ne feltételezze, hogy minden dia ugyanazzal a hatékony témával rendelkezik. Ellenőrizze a diával kapcsolatos master‑t, és használja a később ebben a cikkben bemutatott hatékony‑téma munkafolyamatot, amikor elrendezés‑ vagy dia‑felülírások is jelen lehetnek.

### **Egy adott színhez tartozó hatékony kitöltés‑ és vonal‑stílusok lekérése**

A téma‑stílusok összehasonlításához anélkül, hogy azokat formákra alkalmazná, hívja meg a [createThemeEffective](https://reference.aspose.com/slides/androidjava/com.aspose.slides/baseoverridethememanager/#createThemeEffective--) metódust a dia témakezelőjén. Használja a kapott téma [getFormatScheme](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ithemeeffectivedata/#getFormatScheme--) metódusát, majd hívja meg a [getFillStyles](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iformatschemeeffectivedata/#getFillStyles-java.lang.Integer-) és a [getLineStyles](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iformatschemeeffectivedata/#getLineStyles-java.lang.Integer-) metódusokat.

Mindkét metódus a `styleColor` paraméterrel oldja fel a színeket, amelyek a megadott értéktől függenek. A téma fényesebb vagy sötétebb árnyalatok előállításához átalakításokat alkalmazhat. A fix színek változatlanul maradhatnak.

Az alábbi példa összehasonlítja egy új prezentáció alapértelmezett témájának kitöltés‑ és vonal‑stílusait piros és kék színnel:

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IThemeEffectiveData theme = slide.getThemeManager().createThemeEffective();
    IFormatSchemeEffectiveData scheme = theme.getFormatScheme();

    for (int styleColor : new int[] { Color.RED, Color.BLUE }) {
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

Az alapértelmezett témában a pirosról kékre váltás módosítja a szilárd kitöltés színeit, a színátmenet‑állomás színeit és a vonal színeit. A vonalvastagságok 0,75, 2 és 3 pont maradnak. Más témák más eredményeket hozhatnak.

Ezek a metódusok a hatékony téma‑stílusokat vizsgálják anélkül, hogy a témát módosítanák vagy a stílusokat formákra alkalmaznák. A helyi formázás felülírhatja ezeket a stílusokat. Egy forma végső megjelenésének ellenőrzéséhez lásd a [Shape Effective Properties](/slides/hu/androidjava/shape-effective-properties/) oldalt.

## **Téma színeinek módosítása**

A témára érzékeny kitöltések, vonalak és szövegek a [SchemeColor](https://reference.aspose.com/slides/androidjava/com.aspose.slides/schemecolor/) felsorolás logikai színére hivatkozhatnak. Amikor a [IColorScheme](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icolorscheme/) megfelelő bejegyzését módosítja, az összes objektum, amely még mindig a témaszínre hivatkozik, az új értékhez lesz rendelve. Az RGB‑színt közvetlenül megadott objektumok nem változnak a téma‑szín frissítésekor.

Az alábbi vég‑végi példa létrehoz egy alakzatot, amely az `Accent4` színt használja, megváltoztatja a téma `Accent4` színét pirosra, elmenti a prezentációt, újra megnyitja, és kiírja a hatékony kitöltési színt:

```java
import com.aspose.slides.*;
import android.graphics.Color;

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
    int effectiveColor = effectiveFill.getSolidFillColor();
    System.out.println(String.format("Effective fill color: Color [A=%d, R=%d, G=%d, B=%d]", Color.alpha(effectiveColor), Color.red(effectiveColor), Color.green(effectiveColor), Color.blue(effectiveColor)));
} finally {
    savedPresentation.dispose();
}
```

Mivel a téglalap továbbra is az `Accent4`‑hez van kapcsolva, látható színe pirosra vált a téma módosítása után. Ha a séma‑színt közvetlen színre cseréli az alakzaton, a későbbi `Accent4` változások már nem befolyásolják azt a kitöltést.

### **Színek használata a kiegészítő palettáról**

A PowerPoint a téma‑színből könnyebb és sötétebb változatokat hoz létre színátalakítások alkalmazásával. Az Aspose.Slides ezeket az átalakításokat a [ColorTransformOperation](https://reference.aspose.com/slides/androidjava/com.aspose.slides/colortransformoperation/) felsorolással teszi elérhetővé.

![Alap téma színek és a kiegészítő palettáról generált könnyebb és sötétebb színek](additional-palette-colors.png)

**1** – Alap téma színek.

**2** – A fő téma színeiből előállított könnyebb és sötétebb változatok.

Az alábbi példa hat téglalapot hoz létre az `Accent4` alapján, ötön átalakítja a fényességet, majd elmenti az eredményt:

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

Ezek a variánsok a téma‑színen alapulnak. Ha később az `Accent4` megváltozik, az átalakított színek az új `Accent4` értékből kerülnek újraszámításra.

### **A `SchemeColor` értékek leképezése az `IColorScheme` slotokra**

A [SchemeColor](https://reference.aspose.com/slides/androidjava/com.aspose.slides/schemecolor/) felsorolás a `Text1`, `Background1`, `Text2` és `Background2` értékeket használja, míg az [IColorScheme](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icolorscheme/) ugyanazokat a téma‑slotokat a `Dark1`, `Light1`, `Dark2` és `Light2` néven teszi elérhetővé. A leképezés rögzített:

* `Text1` = `Dark1`
* `Background1` = `Light1`
* `Text2` = `Dark2`
* `Background2` = `Light2`

Ezek ugyanazon téma‑slotok alternatív elnevezései; nem értékek, amelyeket dinamikusan konvertálnak egyik formából a másikba.

## **Téma betűtípusainak módosítása**

Egy téma‑betűtípus‑sémája egy fő betűkészletet tartalmaz a címsorokhoz és egy kisebb betűkészletet a törzsszöveghez. A [IFontScheme.getMajor](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifontscheme/) és a [IFontScheme.getMinor](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifontscheme/) metódusok ezeket a készleteket teszik elérhetővé.

A PowerPoint-kompatibilis téma‑betűtípus azonosítókat a szövegformázásban lehet használni:

* `+mn‑lt` – Body Font Latin (Minor Latin Font)
* `+mj‑lt` – Heading Font Latin (Major Latin Font)
* `+mn‑ea` – Body Font East Asian (Minor East Asian Font)
* `+mj‑ea` – Heading Font East Asian (Major East Asian Font)
* `+mn‑cs` – Body Font Complex Script (Minor Complex Script Font)
* `+mj‑cs` – Heading Font Complex Script (Major Complex Script Font)

Az alábbi példa egy címsort hoz létre, amely a fő latin téma‑betűtípust használja, valamint egy törzssorot, amely a kisebb latin téma‑betűtípust használja. Ezután módosítja a téma betűtípusait és elmenti az eredményt:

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

A címsor a fő betűtípust, a törzsszöveg pedig a kisebb betűtípust követi. Az explicit betűtípus‑névvel megadott szöveg nem vált automatikusan, ha a téma‑betűtípus‑sémája megváltozik.

A fő és a kisebb betűtípus‑gyűjtemény tartalmazhat betűtípus‑leképezéseket is egyedi írásrendszerekhez, például cirill, arab, japán, georgiai és thaana. Ezeknek a leképezéseknek az ellenőrzéséhez, hozzáadásához, cseréjéhez vagy eltávolításához lásd a [Script‑Specific Theme Fonts](/slides/hu/androidjava/script-specific-font-mappings/) oldalt.

{{% alert color="info" title="Tip" %}}

További információk a prezentáció‑betűtípusokról: [PowerPoint Fonts](/slides/hu/androidjava/powerpoint-fonts/).

{{% /alert %}}

### **Téma‑betűtípus hivatkozások feloldása**

Szöveg ellenőrzésekor a [IFontData.getFontName](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifontdata/#getFontName--) visszaadhat egy téma‑hivatkozást, például `+mn‑lt`, a betűcsaládnév helyett. Hívja meg a [IFontData.getFontName](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifontdata/#getFontName-com.aspose.slides.IThemeEffectiveData-) metódust a megfelelő [IThemeEffectiveData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ithemeeffectivedata/) objektummal a hivatkozás feloldásához. A `+mj` és `+mn` előtagok a fő és kisebb betűkészleteket jelölik; a `-lt`, `-ea` és `-cs` utótagok a latin, kelet‑ázsiai és komplex írásrendszerek betűtípusait választják.

Szerezze be a hatékony témát a [IThemeable.createThemeEffective](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ithemeable/#createThemeEffective--) metódussal azon objektumon, amelynek a témája a vizsgálandó szövegre vonatkozik. Egy diához tartozó szokásos szöveg esetén hívja meg ezt a metódust a dián, hogy a kontextus tartalmazza a dia örökölt témáját és a helyi felülírásokat. Elrendezés vagy master ellenőrzésekor használja saját hatékony témáját. Ne feltételezze, hogy az első master témája minden diára vonatkozik.

Az alábbi példa egy szövegrészt hoz létre, amely kifejezetten a kisebb latin betűtípust (`+mn‑lt`) hivatkozza. Inicializálja a dia betűtípus‑sémáját a [IOverrideTheme.initFontSchemeFromInherited](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioverridetheme/#initFontSchemeFromInherited--) segítségével, és beállítja a fő és kisebb latin családokat `Arial`‑ra és `Calibri`‑ra, így az eredmény reprodukálható bemeneti fájl nélkül.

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

A kimenet `+mn‑lt -> Calibri`, majd `Verdana -> Verdana`. A tárolt hivatkozás változatlan marad, míg az explicit családnév változatlanul visszatér. Ha a rész `+mj‑lt`‑t használna, akkor ebben a témában `Arial`‑ra oldódna fel.

A téma‑hivatkozás feloldása meghatározza a téma által megadott betűcsaládot. Nem ellenőrzi a betűkészlet elérhetőségét, és nem határozza meg a helyettesítési vagy glyf‑fallback során végül használt betűfájlt. Lásd a [Font Selection Sequence](/slides/hu/androidjava/font-selection-sequence/) és a [Font Substitution](/slides/hu/androidjava/font-substitution/) oldalakat az ezekhez a külön lépésekhez.

## **Téma másolása vagy alkalmazása**

Az alábbi munkafolyamatok különböző téma‑problémákat oldanak meg.

### **Külső téma alkalmazása a master függő diákra**

Használja a [IMasterSlide.applyExternalThemeToDependingSlides](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imasterslide/) metódust, ha rendelkezik egy PowerPoint témafájllal (`.thmx`), és minden olyan diát újra szeretne formázni, amely egy adott master‑re támaszkodik. Válassza ki a master‑t a [Presentation.getMasters](https://reference.aspose.com/slides/androidjava/com.aspose.slides/presentation/) gyűjteményből, amely a [IMasterSlideCollection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imasterslidecollection/) interfészt valósítja meg, és adja át a témafájl elérési útját a metódusnak.

A metódus a következő műveleteket hajtja végre:

1. Létrehoz egy új master‑diát a kiválasztott master alapján.
1. Alkalmazza a külső témát az új master‑re.
1. Hozzárendeli az új master‑t minden olyan diához, amely korábban a kiválasztott master‑re támaszkodott.
1. Visszaadja az újonnan létrehozott [IMasterSlide](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imasterslide/) objektumot.

Az alábbi példa külső témát alkalmaz az első master‑re függő diákra, majd elmenti a prezentációt:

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

Egy érvénytelen, sérült vagy nem támogatott téma [PptxReadException](https://reference.aspose.com/slides/androidjava/com.aspose.slides/pptxreadexception/)-t eredményezhet. Ellenőrizze a felhasználók által megadott útvonalakat, kezelje a fájlrendszer‑hozzáférési hibákat, és csak a téma sikeres alkalmazása után mentse a prezentációt.

Csak azok a diák kerülnek átállításra, amelyek a kiválasztott master‑re támaszkodtak. Más master‑hez kapcsolódó diák megtartják meglévő master‑eiket és témáikat. A téma‑érzékeny színek, betűtípusok, kitöltések, vonalak, háttér‑ és effektusok a külső témára lesznek feloldva. A közvetlenül hozzárendelt színek, betűtípusok, kitöltések és egyéb explicit formázás változatlan maradhat. Az elrendezés‑ és dia‑szintű felülírások szintén elsőbbséget élvezhetnek az új master‑ből örökölt értékekkel szemben.

A téma hivatkozhat olyan betűtípusokra, amelyek nem érhetők el a futtatási környezetben. A konzisztens megjelenítés és export érdekében telepítse a szükséges betűtípusokat, biztosítsa őket a [custom font sources](/slides/hu/androidjava/custom-font/) segítségével, vagy állítsa be a [font substitution](/slides/hu/androidjava/font-substitution/) opciót.

Ez egy közvetlen master‑szintű munkafolyamat: a metódus egy `.thmx` fájl elérési útját várja, és nem igényel manuális dia‑ vagy elrendezés‑szintű téma‑felülírások létrehozását.

### **Különböző külső témák alkalmazása több‑masteres prezentációban**

Ha a releváns master előre nem ismert, szerezze be egy reprezentatív dia segítségével a [ISlide.getLayoutSlide](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islide/) és a [ILayoutSlide.getMasterSlide](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilayoutslide/) metódusokkal. Tárolja el az eredeti master‑hivatkozásokat, mielőtt bármelyik témát alkalmazná, mert minden hívás egy új master‑t hoz létre a prezentációban.

Az alábbi példa két szekcióból származó diák segítségével megtalálja azok master‑eit, és különböző külső témákat alkalmaz minden csoporton:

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

Az első hívás csak a `firstGroupMaster`‑re támaszkodó diákra hat, a második csak a `secondGroupMaster`‑re támaszkodó diákra. A többi masterhez tartozó diákok nem kapnak új stílust.

### **Forrástéma megőrzése diák áthelyezésekor**

Ha egy diát egy másik prezentációba szeretne helyezni, miközben megőrzi az eredeti megjelenést, klónozza a forrás‑master‑t a célnak a [IMasterSlideCollection.addClone](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imasterslidecollection/) segítségével, majd a diát a [ISlideCollection.addClone](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islidecollection/) és a klónozott master segítségével klónozza. Így a master, az elrendezései és a kapcsolódó téma együtt kerül átvitelre.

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

Ez a preferált munkafolyamat, amikor a forrásdia megjelenését a célban pontosan meg kell őrizni. A tartalom egyszerű klónozása egy nem kapcsolódó cél‑masterre megváltoztathatja a téma‑vezérelt színeket, betűtípusokat, háttér‑ és effektus‑stílusokat.

### **Témaértékek alkalmazása létező diára**

Ha a cél‑dia a saját master‑én és elrendezésén marad, inicializáljon egy dia‑szintű felülírást a forrás‑témából. A [OverrideTheme.initColorSchemeFrom](https://reference.aspose.com/slides/androidjava/com.aspose.slides/overridetheme/), a [OverrideTheme.initFontSchemeFrom](https://reference.aspose.com/slides/androidjava/com.aspose.slides/overridetheme/) és a [OverrideTheme.initFormatSchemeFrom](https://reference.aspose.com/slides/androidjava/com.aspose.slides/overridetheme/) metódusok a három fő téma‑komponenst másolják a felülírásba.

```java
import com.aspose.slides.*;

Presentation source = new Presentation("source-theme.pptx");
try {
    Presentation target = new Presentation("target.pptx");
    try {
        ISlide targetSlide = target.getSlides().get_Item(0);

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

Ez megváltoztatja a diára alkalmazott témát, anélkül, hogy a többi diára örökölt témát módosítaná. A helyi felülírás eltávolításához és az örökölt értékek visszaállításához hívja meg a [OverrideTheme.clear](https://reference.aspose.com/slides/androidjava/com.aspose.slides/overridetheme/) metódust.

### **Téma‑felülírás alkalmazása egy elrendezésre**

Az elrendezés‑szintű felülírás az azon elrendezést használó diákra vonatkozik, hacsak egy adott dia nem rendelkezik saját felülírással. Ugyanezeket a inicializáló metódusokat a [LayoutSlideThemeManager](https://reference.aspose.com/slides/androidjava/com.aspose.slides/layoutslidethememanager/) segítségével is használhatja:

```java
import com.aspose.slides.*;

Presentation source = new Presentation("source-theme.pptx");
try {
    Presentation target = new Presentation("target.pptx");
    try {
        ISlide targetSlide = target.getSlides().get_Item(0);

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

Használjon master‑ vagy prezentáció‑szintű témát, ha sok elrendezésnek és diának egységes alaptervet kell követnie, egy elrendezés‑felülírást, ha egy elrendezés‑családnak különböző stílusra van szüksége, és egy dia‑felülírást csak valódi kivételek esetén. A túlzott dia‑szintű felülírások megnehezítik a későbbi globális téma‑változtatások előrejelzését.


<!-- visual-explanation:presentation-theme:start -->
[![Egy master‑téma két elrendezést lát, egy elrendezés‑felülírás a diákra hat, kivéve egy helyi felülírású diát.](visual-presentation-theme-20ad12f2193b.svg)](visual-presentation-theme-20ad12f2193b.svg)

*Egy elrendezés‑felülírás az azon elrendezést használó diákra vonatkozik, hacsak egy dia nem biztosít saját felülírást. A téma‑alapú értékek a feloldott sémát követik; az explicit formázású objektumok megtarthatják helyi megjelenésüket. Tartsa a felülírásokat olyan szűken, amilyen a tervezett kivétel.*
<!-- visual-explanation:presentation-theme:end -->

## **Téma háttér‑stílusainak frissítése**

A téma háttér‑kitöltései a [IFormatScheme.getBackgroundFillStyles](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iformatscheme/) segítségével érhetők el. A PowerPoint a felhasználói felületén több háttérválasztási lehetőséget jeleníthet meg, mint ahány kitöltés‑definíció fizikailag tárolva van ebben a gyűjteményben, mivel a felület kombinálhat téma‑kitöltéseket téma‑színekkel és egyéb stílushivatkozásokkal.

![PowerPoint háttér‑stílus galéria egy prezentációs témához](presentation-design_8.png)

Mielőtt háttér‑stílust használna, ellenőrizze a tárolt gyűjteményt és az aktuális [Background.getStyleIndex](https://reference.aspose.com/slides/androidjava/com.aspose.slides/background/) értéket. A `0` index azt jelenti, hogy nincs témához kapcsolódó kitöltés; a pozitív értékek téma‑háttér‑stílus‑referenciák. Ez eltér a Java‑gyűjtemény közvetlen indexelésétől, ahol a `get_Item(0)` az első tárolt elemet jelenti. Ne feltételezze, hogy minden prezentáció ugyanannyi háttér‑kitöltési stílussal rendelkezik.

Az alábbi példa jelentést készít a rendelkezésre álló háttér‑kitöltések számáról, egy témához kapcsolódó háttér‑referenciát rendel az első masterhez, majd elmenti a prezentációt:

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

A látható eredmény a master által hivatkozott téma‑bejegyzéstől és az elrendezés‑ vagy dia‑szintű háttér‑felülírásoktól függ. Ha egy dia saját hátteret használ, a csak a master háttérének módosítása nem változtatja meg azt a diát. Használja a [Background.getEffective](https://reference.aspose.com/slides/androidjava/com.aspose.slides/background/) metódust, ha a végső háttérre van szüksége az öröklődés után.

{{% alert color="warning" title="Warning" %}}

Ne kezelje a stílus‑indexet null‑alapú gyűjtemény‑indexként. Kerülje el a stílus‑számok „kemény” kódolását egy fájlból, és ne feltételezze, hogy ugyanaz a megjelenés másik fájlban is ugyanúgy jelenik meg; a téma‑stílusdefiníciók prezentációnként eltérőek.

{{% /alert %}}

{{% alert color="info" title="Tip" %}}

A közvetlen háttérformázáshoz és háttér‑öröklődéshez lásd a [Presentation Background](/slides/hu/androidjava/presentation-background/) oldalt.

{{% /alert %}}

## **Téma effektusainak frissítése**

A téma‑formátumséma külön‑külön kitöltés‑, vonal‑ és effektus‑stílus‑gyűjteményeket tartalmaz a [IFormatScheme.getFillStyles](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iformatscheme/), a [IFormatScheme.getLineStyles](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iformatscheme/) és a [IFormatScheme.getEffectStyles](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iformatscheme/) segítségével. A tipikus Office‑témák gyakran három fő stílus‑bejegyzést tartalmaznak, amelyek vizuálisan finom, mérsékelt és intenzív formázásnak felelnek meg, de a kódnak minden gyűjteményt ellenőriznie kell, ahelyett, hogy egy rögzített számra támaszkodna.

![Finom, mérsékelt és intenzív téma‑effektusok egyforma alakzaton](presentation-design_10.png)

Java‑ban ezeknek a gyűjteményeknek az indexelése null‑alapú: a `get_Item(0)` az első tárolt stílus, a `get_Item(2)` a harmadik. Egy alakzat stílushivatkozási indexe egy külön koncepció, amelyet a [IShapeStyle](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapestyle/) tesz elérhetővé. Egy téma‑stílus módosítása azokat az alakzatokat érinti, amelyek arra a téma‑stílusra hivatkoznak; a közvetlen formázással rendelkező alakzatok változatlanok maradhatnak.

Az alábbi példa ellenőrzi, hogy a szükséges stílus‑bejegyzések léteznek-e, megváltoztatja az első vonal‑stílust, a harmadik kitöltés‑stílust, engedélyezi egy külső árnyékot a harmadik effektus‑stílusban, és elmenti az eredményt:

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation("Subtle_Moderate_Intense.pptx");
try {
    IFormatScheme formatScheme = presentation.getMasterTheme().getFormatScheme();
    if (formatScheme.getLineStyles().size() < 1 || formatScheme.getFillStyles().size() < 3 || formatScheme.getEffectStyles().size() < 3) {
        throw new IllegalStateException("The theme does not contain the style entries required by this example.");
    }
    formatScheme.getLineStyles().get_Item(0).getFillFormat().setFillType(FillType.Solid);
    formatScheme.getLineStyles().get_Item(0).getFillFormat().getSolidFillColor().setColor(Color.RED);
    formatScheme.getFillStyles().get_Item(2).setFillType(FillType.Solid);
    formatScheme.getFillStyles().get_Item(2).getSolidFillColor().setColor(Color.rgb(34, 139, 34));
    IEffectFormat effectFormat = formatScheme.getEffectStyles().get_Item(2).getEffectFormat();
    effectFormat.enableOuterShadowEffect();
    effectFormat.getOuterShadowEffect().setDistance(10f);

    presentation.save("theme-effects.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Az ezekre a slotokra hivatkozó alakzatoknál az első téma‑vonal‑stílus piros lesz, a harmadik téma‑kitöltés‑stílus szilárd erdei zöld, a harmadik effektus‑stílus pedig egy 10 pont távolságú külső árnyékot kap. A pontos vizuális eredmény attól függ, hogy mely slotokra hivatkozik az egyes alakzat, illetve hogy a közvetlen formázás felülírja‑e a témát.

![Téma‑effektus‑stílusok változtatás után: vonal, kitöltés és árnyék beállítása](presentation-design_11.png)

## **Alakzat számára téma‑kitöltés és vonal‑stílus kiválasztása**

Egy alakzat önállóan választhat kitöltést és körvonalat a [IShapeStyle.setFillStyleIndex](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapestyle/#setFillStyleIndex-short-) és a [IShapeStyle.setLineStyleIndex](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapestyle/#setLineStyleIndex-int-) metódusokkal. Mindkét esetben az `1` index a megfelelő téma‑gyűjtemény első bejegyzését (`get_Item(0)`) választja, a `2` index a másodikat (`get_Item(1)`).

Az alábbi példa két kitöltési stílust (arany és égkék) és két vonal‑stílust (sötétkék 6 pt, sötétvörös 12 pt) állít be egy új prezentáció alapértelmezett témájában. Három szakaszban elmenti a diát, hogy össze tudja hasonlítani az eredményeket a PowerPointban.

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    IFormatScheme styles = presentation.getMasterTheme().getFormatScheme();

    IFillFormat goldFill = styles.getFillStyles().get_Item(0);
    goldFill.setFillType(FillType.Solid);
    goldFill.getSolidFillColor().setColor(Color.rgb(255, 215, 0));
    IFillFormat blueFill = styles.getFillStyles().get_Item(1);
    blueFill.setFillType(FillType.Solid);
    blueFill.getSolidFillColor().setColor(Color.rgb(135, 206, 235));

    ILineFormat thinLine = styles.getLineStyles().get_Item(0);
    thinLine.getFillFormat().setFillType(FillType.Solid);
    thinLine.getFillFormat().getSolidFillColor().setColor(Color.rgb(0, 0, 139));
    thinLine.setWidth(6);
    ILineFormat thickLine = styles.getLineStyles().get_Item(1);
    thickLine.getFillFormat().setFillType(FillType.Solid);
    thickLine.getFillFormat().getSolidFillColor().setColor(Color.rgb(139, 0, 0));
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

    goldFill.getSolidFillColor().setColor(Color.rgb(46, 139, 87));
    presentation.save("03-theme-changed.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

| Kezdeti stílusok | A jobb körvonal módosítása | Az első téma‑kitöltés szerkesztése |
|:---:|:---:|:---:|
| ![Arany és égkék téglalapok vékony sötétkék körvonallal](theme-style-initial.png) | ![Az égkék téglalap most vastag sötétvörös körvonallal rendelkezik](theme-style-line-changed.png) | ![A bal téglalap most zöld, a körvonalak változatlanok](theme-style-fill-changed.png) |

Más vonal‑stílus kiválasztása csak a jobb téglalap körvonalát változtatja. Az első téma‑kitöltés szerkesztése minden, azt használó alakzatot frissít. Itt csak a bal téglalap válik zölddé.

Egy meglévő alakzaton a helyi kitöltő‑szín, vonalszín vagy vonalvastagság felülírhatja a téma‑stílus ennek a részének hozzárendelését. Ha egy stílus‑index módosítása nem hoz látható változást, ellenőrizze az alakzat [direct formatting](/slides/hu/androidjava/shape-formatting/) beállításait.

## **Annak meghatározása, hogy egy hatékony szilárd kitöltés téma‑színt használ‑e**

A kitöltés tárolható közvetlenül egy objektumon vagy örökölhető egy bekezdésből, elrendezésből, master‑ből, téma‑stílusból vagy egy másik formázási szintből. Hívja a [IFillFormat.getEffective](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifillformat/) metódust, hogy ezt a hierarchiát egy immutábilis [IFillFormatEffectiveData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifillformateffectivedata/) objektumba oldja fel. Először ellenőrizze a [IFillFormatEffectiveData.getFillType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifillformateffectivedata/) értékét. Csak akkor, ha ez `FillType.Solid`, olvassa a szilárd‑kitöltés tulajdonságait.

Szilárd kitöltés esetén a [IFillFormatEffectiveData.getSolidFillColor](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifillformateffectivedata/) visszaadja a végső renderelt RGB‑értéket az öröklődés, a téma‑keresés és a színátalakítások után. A [IFillFormatEffectiveData.getSolidFillSchemeColor](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifillformateffectivedata/) visszaadja a megfelelő logikai [SchemeColor](https://reference.aspose.com/slides/androidjava/com.aspose.slides/schemecolor/) slotot, például `Text1` vagy `Accent6`. A `SchemeColor.NotDefined` érték azt jelenti, hogy a hatékony szilárd kitöltés nem egy séma‑színre épül. Egy olyan munkafolyamatban, ahol a kitöltések csak téma‑színek vagy közvetlen RGB‑színek lehetnek, ez az érték egy közvetlen RGB‑kitöltést azonosít.

Ne csak a helyi [IColorFormat.getSchemeColor](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icolorformat/) értéket használja a kitöltés osztályozásához. Például egy szövegrésznek lehet, hogy nincs helyi séma‑színe (`NotDefined`), miközben a hatékony kitöltése egy téma‑színre örököl, és `Text1` vagy `Accent6` értékre oldódik fel. Ezzel szemben a `getSolidFillSchemeColor` megmondja, mely logikai téma‑slot hozta létre a hatékony színt, de nem mutatja meg, hogy ez a slot az objektum, bekezdés, elrendezés, master vagy egy másik hierarchia‑szintből származik.

Az alábbi példa betölti egy prezentációt, auditálja az alakzat‑ és szövegrész‑kitöltéseket, kiírja minden végső RGB‑értéket és a hozzárendelt séma‑színt, valamint megjelöli a szilárd kitöltéseket, amelyek nem követik a téma‑szín változásait:

```java
import com.aspose.slides.*;
import android.graphics.Color;
import java.util.function.BiConsumer;

BiConsumer<String, IFillFormat> auditFill = (objectName, localFill) -> {
    IFillFormatEffectiveData effectiveFill = localFill.getEffective();

    if (effectiveFill.getFillType() != FillType.Solid) {
        System.out.println(objectName + ": fill type = " + effectiveFill.getFillType() + "; not a solid fill.");
        return;
    }

    int rgb = effectiveFill.getSolidFillColor();
    int effectiveSchemeColor = effectiveFill.getSolidFillSchemeColor();
    int localSchemeColor = localFill.getSolidFillColor().getSchemeColor();

    System.out.printf("%s: RGB = #%02X%02X%02X%n", objectName, Color.red(rgb), Color.green(rgb), Color.blue(rgb));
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

A `NotDefined` ág egy auditlista a szilárd kitöltésekről, amelyek nem reagálnak a téma‑szín‑slotok változására. Ezeket az objektumokat kell felülvizsgálni, amikor egy prezentációnak új márka‑palettát kell követnie. A jelentett RGB‑érték továbbra is a jelenlegi megjelenést mutatja, míg a séma‑érték elmagyarázza, hogy ez a megjelenés kapcsolódik‑e a témához.

A hatékony‑formátumú objektumok pillanatfelvételek. A prezentáció téma, egy téma‑felülírás vagy bármely örökölt formázás módosítása után hívja újra a `getEffective`‑et, és olvassa ki az új `IFillFormatEffectiveData` objektumot a színek összehasonlítása vagy jelentése előtt.

## **Hatékony témaértékek kiolvasása**

A nyers téma‑objektumok azt mutatják, mi van definiálva egy adott szinten. A hatékony értékek azt mutatják, mit használ egy dia vagy alakzat az öröklődés és a helyi felülírások feloldása után. Diára a [BaseOverrideThemeManager.createThemeEffective](https://reference.aspose.com/slides/androidjava/com.aspose.slides/baseoverridethememanager/) metódust kell hívni. Háttérre a [Background.getEffective](https://reference.aspose.com/slides/androidjava/com.aspose.slides/background/)‑t, kitöltésre pedig a [FillFormat.getEffective](https://reference.aspose.com/slides/androidjava/com.aspose.slides/fillformat/)‑t.

Az alábbi példa kiolvassa a hatékony témát, a hátteret és az első alakzat kitöltését egy diáról:

```java
import com.aspose.slides.*;
import android.graphics.Color;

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
            int effectiveColor = effectiveFill.getSolidFillColor();
            System.out.println(String.format("First shape effective fill color: Color [A=%d, R=%d, G=%d, B=%d]", Color.alpha(effectiveColor), Color.red(effectiveColor), Color.green(effectiveColor), Color.blue(effectiveColor)));
        }
    }
} finally {
    presentation.dispose();
}
```

Használja a hatékony adatokat renderelési diagnosztikához, validáláshoz és összehasonlításhoz. Ha csak a [Presentation.getMasterTheme](https://reference.aspose.com/slides/androidjava/com.aspose.slides/presentation/)‑t vizsgálja, előfordulhat, hogy egy master, elrendezés, dia vagy alakzat felülírását mellőzi, amely megváltoztatja a végső megjelenést.

## **GYIK**

**A külső téma alkalmazása minden diára kiterjed a prezentációban?**

Nem. Az [IMasterSlide.applyExternalThemeToDependingSlides](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imasterslide/) csak azoknak a diáknak a hozzárendelését változtatja, amelyek a kiválasztott master‑re függnek. A más master‑hez tartozó diák megtartják meglévő témáikat.

**Alkalmazhatok témát egyetlen diára anélkül, hogy a master‑t módosítanám?**

Igen. Használja a dia [SlideThemeManager](https://reference.aspose.com/slides/androidjava/com.aspose.slides/slidethememanager/)‑t, és inicializálja annak felülírás‑témáját. A módosítás csak arra a diára vonatkozik; a többi dia továbbra is a meglévő témáit örökli.

**Mi a legbiztonságosabb módja egy téma átvitelének egy prezentációból a másikba?**

Diák áthelyezésekor és a forrás‑megjelenés megőrzésekor klónozza a forrás‑master‑t a célba, majd a diát a klónozott master‑rel együtt a [IMasterSlideCollection.addClone](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imasterslidecollection/) és a [ISlideCollection.addClone](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islidecollection/) metódusokkal. Így a master, az elrendezések és a téma együtt marad.

**Hogyan láthatom a hatékony értékeket az öröklődés és a felülírások után?**

Használja a [BaseOverrideThemeManager.createThemeEffective](https://reference.aspose.com/slides/androidjava/com.aspose.slides/baseoverridethememanager/)‑t egy dia vagy elrendezés témához, valamint a megfelelő hatékony‑adat‑metódusokat a formátum‑objektumokhoz, például a [Background.getEffective](https://reference.aspose.com/slides/androidjava/com.aspose.slides/background/) és a [FillFormat.getEffective](https://reference.aspose.com/slides/androidjava/com.aspose.slides/fillformat/) metódusokhoz. Ezek az API‑k az öröklődés és a felülírások alkalmazása után feloldott értékeket adják vissza.