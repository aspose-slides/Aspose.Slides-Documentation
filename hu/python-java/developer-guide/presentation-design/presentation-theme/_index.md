---
title: Prezentációs témák kezelése Pythonban Java-n keresztül
linktitle: Prezentációs téma
type: docs
weight: 10
url: /hu/python-java/presentation-theme/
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
- Python
- Java
- Aspose.Slides
description: Mestertémákat kezel az Aspose.Slides Python‑Java környezetben a PowerPoint fájlok konzisztens márkázású létrehozásához, testreszabásához és konvertálásához.
---
## **Bevezetés**

Egy prezentációs téma egy koordinált szín-, betűtípus-, háttérstílus-, kitöltés-, vonal- és effektkészletet határoz meg. A témára érzékeny objektumok ezekre a megosztott definíciókra hivatkoznak ahelyett, hogy minden vizuális tulajdonságot rögzített értékként tárolnának, így egy téma módosítása egyszerre sok objektumot frissíthet.

Az Aspose.Slides esetén a prezentáció-szintű téma a [Presentation.getMasterTheme](https://reference.aspose.com/slides/python-java/aspose.slides/presentation/#getMasterTheme) segítségével érhető el. A prezentáció alacsonyabb szinteken is tartalmazhat téma‑felülírásokat. Egy mester felülírhatja a prezentáció témáját a [MasterThemeManager.getOverrideTheme](https://reference.aspose.com/slides/python-java/aspose.slides/masterthememanager/#getOverrideTheme) segítségével, míg egy elrendezés vagy egy adott dia felülírhatja a örökölt témát a [BaseOverrideThemeManager.getOverrideTheme](https://reference.aspose.com/slides/python-java/aspose.slides/baseoverridethememanager/#getOverrideTheme) segítségével. Gyakorlatban egy dia hatékony témája ezen öröklődési láncon keresztül kerül feloldásra: prezentációs téma, mester‑felülírás, elrendezés‑felülírás és dia‑felülírás.

![Témaelemek: színek, betűtípusok, háttérstílusok és effektusok](theme-constituents.png)

Az alábbi szakaszok a leggyakoribb téma‑munkafolyamatokat mutatják be: téma ellenőrzése, színek és betűtípusok módosítása, téma másolása vagy alkalmazása, háttér‑ és effektstílusok frissítése, valamint a hatékony értékek kiolvasása az öröklődés és a felülírások feloldása után.

## **Téma ellenőrzése**

A [MasterTheme](https://reference.aspose.com/slides/python-java/aspose.slides/mastertheme/) objektum a téma színsémáját, betűtípus‑sémáját és formátumsémáját a [MasterTheme.getColorScheme](https://reference.aspose.com/slides/python-java/aspose.slides/mastertheme/#getColorScheme), a [MasterTheme.getFontScheme](https://reference.aspose.com/slides/python-java/aspose.slides/mastertheme/#getFontScheme) és a [MasterTheme.getFormatScheme](https://reference.aspose.com/slides/python-java/aspose.slides/mastertheme/#getFormatScheme) metódusokon keresztül teszi elérhetővé. Ezeknek a gyűjteményeknek a vizsgálata a módosítások előtt különösen hasznos, ha a prezentáció egy külső forrásból származik, mivel a stílusbejegyzések száma és tartalma változhat.

Az alábbi példa beolvassa a fő téma tulajdonságait, és jelentést készít arról, hogy hány háttér‑, kitöltés‑, vonal‑ és effektstílus van a témában tárolva:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation

presentation = Presentation("input.pptx")
try:
    theme = presentation.getMasterTheme()

    print("Theme name:", theme.getName())
    print("Accent 1:", theme.getColorScheme().getAccent1().getColor())
    print("Major Latin font:", theme.getFontScheme().getMajor().getLatinFont().getFontName())
    print("Minor Latin font:", theme.getFontScheme().getMinor().getLatinFont().getFontName())
    print("Background fill styles:", theme.getFormatScheme().getBackgroundFillStyles().size())
    print("Fill styles:", theme.getFormatScheme().getFillStyles().size())
    print("Line styles:", theme.getFormatScheme().getLineStyles().size())
    print("Effect styles:", theme.getFormatScheme().getEffectStyles().size())
finally:
    presentation.dispose()
```

Ha egy fájl több mestert használ, ne feltételezzük, hogy minden dia ugyanazzal a hatékony témával rendelkezik. Ellenőrizzük a diához tartozó mestert, és használjuk a később ebben a cikkben bemutatott hatékony‑téma munkafolyamatot, amikor elrendezési vagy dia‑felülírások lehetnek jelen.

### **Hatékony kitöltés‑ és vonalstílusok lekérése egy adott színhez**

A téma‑stílusok összehasonlításához a diák téma‑kezelőjén a [createThemeEffective](https://reference.aspose.com/slides/python-java/aspose.slides/baseoverridethememanager/#createThemeEffective) hívható. A kapott téma `getFormatScheme`‑ével a `getFillStyles` és a `getLineStyles` hívható.

Mindkét metódus a `style_color` értéket használja a színek feloldásához, amelyek a megadott értéktől függenek. A téma átalakításokat alkalmazhat, hogy világosabb vagy sötétebb árnyalatokat hozzon létre. A fix színek változatlanok maradhatnak.

Az alábbi példa a új prezentáció alapértelmezett témájának kitöltés‑ és vonalstílusait hasonlítja össze pirossal és kékkel:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    theme = slide.getThemeManager().createThemeEffective()
    scheme = theme.getFormatScheme()

    for style_color in (Color.RED, Color.BLUE):
        print(f"Style color: {style_color}")

        for fill in scheme.getFillStyles(style_color):
            print(f"Fill type: {fill.getFillType()}")

            if fill.getFillType() == FillType.Solid:
                print(f"  Color: {fill.getSolidFillColor()}")
            elif fill.getFillType() == FillType.Gradient:
                for stop in fill.getGradientFormat().getGradientStops():
                    print(f"  Gradient stop color: {stop.getColor()}")

        for line in scheme.getLineStyles(style_color):
            fill = line.getFillFormat()
            print(f"Line width: {line.getWidth()} pt, fill type: {fill.getFillType()}")

            if fill.getFillType() == FillType.Solid:
                print(f"  Color: {fill.getSolidFillColor()}")
            elif fill.getFillType() == FillType.Gradient:
                for stop in fill.getGradientFormat().getGradientStops():
                    print(f"  Gradient stop color: {stop.getColor()}")
finally:
    presentation.dispose()
```

Az alapértelmezett témában a pirosról kékre váltás megváltoztatja a szilárd kitöltés színeit, a színátmenet‑állomás színeit és a vonalszíneket. A vonalvastagságok változatlanok maradnak (0,75, 2 és 3 pont). Más témák más eredményeket produkálhatnak.

Ezek a metódusok a hatékony téma‑stílusokat vizsgálják anélkül, hogy a témát módosítanák vagy a stílusokat alakzatokra alkalmaznák. A helyi formázás felülírhatja ezeket a stílusokat. Egy alakzat végső megjelenésének ellenőrzéséhez lásd a [Shape Effective Properties](/slides/hu/python-java/shape-effective-properties/) oldalt.

## **Téma színeinek módosítása**

A téma‑tudatos kitöltések, vonalak és szöveg hivatkozhat egy logikai színre a [SchemeColor](https://reference.aspose.com/slides/python-java/aspose.slides/schemecolor/) felsorolásból. Ha a [ColorScheme](https://reference.aspose.com/slides/python-java/aspose.slides/colorscheme/) megfelelő bejegyzését módosítjuk, minden olyan objektum, amely még mindig erre a téma‑színre hivatkozik, az új érték alapján kerül feloldásra. Az RGB‑színnel közvetlenül dolgozó objektumok nem változnak meg a téma‑szín frissítésekor.

Az alábbi vég‑től‑végig példában egy alakzatot hozunk létre, amely az `Accent4` színt használja, a téma `Accent4` színét pirosra változtatjuk, elmentjük a prezentációt, újra megnyitjuk, és kiírjuk a hatékony kitöltési színt:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, SaveFormat, SchemeColor, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 10, 10, 100, 100)
    shape.getFillFormat().setFillType(FillType.Solid)
    shape.getFillFormat().getSolidFillColor().setSchemeColor(SchemeColor.Accent4)

    presentation.getMasterTheme().getColorScheme().getAccent4().setColor(Color.RED)

    presentation.save("theme-color.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()

saved_presentation = Presentation("theme-color.pptx")
try:
    saved_slide = saved_presentation.getSlides().get_Item(0)
    saved_shape = saved_slide.getShapes().get_Item(0)
    effective_fill = saved_shape.getFillFormat().getEffective()
    print("Effective fill color:", effective_fill.getSolidFillColor())
finally:
    saved_presentation.dispose()
```

Mivel a téglalap továbbra is az `Accent4`-hez van kapcsolva, a látható színe a téma módosítása után piros lesz. Ha a séma‑színt közvetlen színre cseréljük az alakzaton, a későbbi `Accent4` változások már nem befolyásolják azt a kitöltést.

### **A kiegészítő palettáról színek használata**

A PowerPoint a téma‑színekből világosabb és sötétebb variánsokat állít elő színátalakítások alkalmazásával. Az Aspose.Slides ezeket az átalakításokat a [ColorTransformOperation](https://reference.aspose.com/slides/python-java/aspose.slides/colortransformoperation/) felsorolásban teszi elérhetővé.

![Fő téma színek és a kiegészítő palettából generált világosabb és sötétebb színek](additional-palette-colors.png)

**1** – Fő téma színek.

**2** – A fő téma színekből előállított világosabb és sötétebb variánsok.

Az alábbi példa hat téglalapot hoz létre az `Accent4` alapján, ötön átalakítja a fényességet, majd elmenti az eredményt:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import ColorTransformOperation, FillType, Presentation, SaveFormat, SchemeColor, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    base_shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 10, 10, 50, 50)
    base_shape.getFillFormat().setFillType(FillType.Solid)
    base_shape.getFillFormat().getSolidFillColor().setSchemeColor(SchemeColor.Accent4)

    lightest_shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 10, 70, 50, 50)
    lightest_shape.getFillFormat().setFillType(FillType.Solid)
    lightest_shape.getFillFormat().getSolidFillColor().setSchemeColor(SchemeColor.Accent4)
    lightest_shape.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.MultiplyLuminance, 0.2)
    lightest_shape.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.AddLuminance, 0.8)

    lighter_shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 10, 130, 50, 50)
    lighter_shape.getFillFormat().setFillType(FillType.Solid)
    lighter_shape.getFillFormat().getSolidFillColor().setSchemeColor(SchemeColor.Accent4)
    lighter_shape.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.MultiplyLuminance, 0.4)
    lighter_shape.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.AddLuminance, 0.6)

    light_shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 10, 190, 50, 50)
    light_shape.getFillFormat().setFillType(FillType.Solid)
    light_shape.getFillFormat().getSolidFillColor().setSchemeColor(SchemeColor.Accent4)
    light_shape.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.MultiplyLuminance, 0.6)
    light_shape.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.AddLuminance, 0.4)

    dark_shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 10, 250, 50, 50)
    dark_shape.getFillFormat().setFillType(FillType.Solid)
    dark_shape.getFillFormat().getSolidFillColor().setSchemeColor(SchemeColor.Accent4)
    dark_shape.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.MultiplyLuminance, 0.75)

    darker_shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 10, 310, 50, 50)
    darker_shape.getFillFormat().setFillType(FillType.Solid)
    darker_shape.getFillFormat().getSolidFillColor().setSchemeColor(SchemeColor.Accent4)
    darker_shape.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.MultiplyLuminance, 0.5)

    presentation.save("theme-color-palette.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

Ezek a variánsok a téma­színre épülnek. Ha később az `Accent4` megváltozik, az átalakított színek újra lesznek számítva az új `Accent4` értékből.

### **A `SchemeColor` értékek leképezése a `ColorScheme` helyeire**

A [SchemeColor](https://reference.aspose.com/slides/python-java/aspose.slides/schemecolor/) felsorolás a `Text1`, `Background1`, `Text2` és `Background2` elemeket használja, míg a [ColorScheme](https://reference.aspose.com/slides/python-java/aspose.slides/colorscheme/) ugyanazokat a témahelyeket a `Dark1`, `Light1`, `Dark2` és `Light2` néven mutatja. A leképezés rögzített:

* `Text1` = `Dark1`
* `Background1` = `Light1`
* `Text2` = `Dark2`
* `Background2` = `Light2`

Ezek ugyanazon témahelyek alternatív nevei; nem dinamikusan átalakítható értékek.

## **Téma betűtípusainak módosítása**

Egy téma betűtípus‑sémája egy fő betűkészletet tartalmaz a címekhez, valamint egy alárendelt betűkészletet a törzsszöveghez. A [FontScheme.getMajor](https://reference.aspose.com/slides/python-java/aspose.slides/fontscheme/#getMajor) és a [FontScheme.getMinor](https://reference.aspose.com/slides/python-java/aspose.slides/fontscheme/#getMinor) metódusok ezeket a készleteket teszik elérhetővé.

A PowerPoint‑kompatibilis téma‑betűtípus azonosítók használhatók a szövegformázásban:

* `+mn-lt` – Body Font Latin (Minor Latin Font)
* `+mj-lt` – Heading Font Latin (Major Latin Font)
* `+mn-ea` – Body Font East Asian (Minor East Asian Font)
* `+mj-ea` – Heading Font East Asian (Major East Asian Font)
* `+mn-cs` – Body Font Complex Script (Minor Complex Script Font)
* `+mj-cs` – Heading Font Complex Script (Major Complex Script Font)

Az alábbi példa egy címet hoz létre, amely a fő latin téma‑betűtípust használja, valamint egy törzssorát, amely az alárendelt latin téma‑betűtípust használja. Ezután módosítja a téma‑betűtípusokat, és elmenti az eredményt:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FontData, Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    heading = slide.getShapes().addAutoShape(ShapeType.Rectangle, 40, 40, 500, 60)
    heading.getTextFrame().setText("Theme heading")
    font_data = FontData("+mj-lt")
    heading.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0).getPortionFormat().setLatinFont(font_data)

    body = slide.getShapes().addAutoShape(ShapeType.Rectangle, 40, 120, 500, 60)
    body.getTextFrame().setText("Theme body text")
    font_data = FontData("+mn-lt")
    body.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0).getPortionFormat().setLatinFont(font_data)

    font_data = FontData("Aptos Display")
    presentation.getMasterTheme().getFontScheme().getMajor().setLatinFont(font_data)
    font_data = FontData("Arial")
    presentation.getMasterTheme().getFontScheme().getMinor().setLatinFont(font_data)
    presentation.save("theme-fonts.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

A cím a fő betűtípust, a törzsszöveg pedig az alárendelt betűtípust követi. Az explicit betűtípusnévvel rendelkező szöveg nem fog automatikusan váltani, ha a téma‑betűtípus‑séma megváltozik.

A fő és alárendelt betűkészletek tartalmazhatnak betűtérképeket egyedi írásrendszerekhez, például cirill, arab, japán, grúz és thaana. Ezek ellenőrzéséhez, hozzáadásához, helyettesítéséhez vagy eltávolításához lásd a [Script-Specific Theme Fonts](/slides/hu/python-java/script-specific-font-mappings/) oldalt.

{{% alert color="success" title="Tip" %}}
További információk a prezentáció‑betűtípusokról: lásd a [PowerPoint Fonts](/slides/hu/python-java/powerpoint-fonts/) oldalt.
{{% /alert %}}

### **Téma‑betűtípus hivatkozások feloldása**

Szöveg ellenőrzésekor a [FontData.getFontName](https://reference.aspose.com/slides/python-java/aspose.slides/fontdata/#getFontName) visszaadhat egy téma‑hivatkozást, például `+mn-lt`, a betűcsalád neve helyett. Hívjuk a [FontData.getFontName](https://reference.aspose.com/slides/python-java/aspose.slides/fontdata/#getFontName)‑t a megfelelő hatékony téma‑adatokkal a hivatkozás feloldásához. A `+mj` és `+mn` előtagok a fő és alárendelt betűkészleteket választják; a `-lt`, `-ea` és `-cs` utótagok a latin, kelet-ázsiai és komplex szkriptes betűtípusokat jelölik.

A hatékony témát a [BaseOverrideThemeManager.createThemeEffective](https://reference.aspose.com/slides/python-java/aspose.slides/baseoverridethememanager/#createThemeEffective) metódussal szerezhetjük meg azon objektum téma‑kezelőjének, amelynek a témája a vizsgált szövegre vonatkozik. Általános diára vonatkozó szöveg esetén használjuk a dia téma‑kezelőjét, hogy a kontextus tartalmazza a dia örökölt témáját és a helyi felülírásokat. Elrendezés vagy mester ellenőrzésekor használjuk annak a saját hatékony témáját. Ne feltételezzük, hogy az első mester témája minden diára vonatkozik.

Az alábbi példa egy szöveg‑részt hoz létre, amely kifejezetten az alárendelt latin betűtípust hivatkozza. A [OverrideTheme.initFontSchemeFromInherited](https://reference.aspose.com/slides/python-java/aspose.slides/overridetheme/#initFontSchemeFromInherited) segítségével inicializál egy dia betűtípus‑sémát, és a fő és alárendelt latin családokat `Arial`‑ra és `Calibri`‑ra állítja, így a bemeneti fájl nélkül reprodukálható az eredmény.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FontData, Presentation, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    theme = slide.getThemeManager().getOverrideTheme()
    theme.initFontSchemeFromInherited()
    major_font = FontData("Arial")
    theme.getFontScheme().getMajor().setLatinFont(major_font)
    minor_font = FontData("Calibri")
    theme.getFontScheme().getMinor().setLatinFont(minor_font)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 60)
    shape.getTextFrame().setText("Text using the minor theme font")

    portion = shape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0)
    theme_font = FontData("+mn-lt")
    portion.getPortionFormat().setLatinFont(theme_font)

    font = portion.getPortionFormat().getLatinFont()
    effective_theme = slide.getThemeManager().createThemeEffective()
    print(f"{font.getFontName()} -> {font.getFontName(effective_theme)}")

    explicit_font = FontData("Verdana")
    print(f"{explicit_font.getFontName()} -> {explicit_font.getFontName(effective_theme)}")
finally:
    presentation.dispose()
```

A kimenet `+mn-lt -> Calibri` majd `Verdana -> Verdana`. A tárolt hivatkozás változatlan marad, míg egy explicit családnév változatlanul visszatér. Ha a rész `+mj-lt`‑t használt volna, akkor a témában `Arial`‑ra oldódna fel.

A téma‑hivatkozás feloldása a téma által megadott betűcsaládot azonosítja. Nem ellenőrzi a betűtípus elérhetőségét, és nem határozza meg a helyettesítő vagy glyph fallback során végül használt betűtípus‑fájlt. Lásd a [Font Selection Sequence](/slides/hu/python-java/font-selection-sequence/) és a [Font Substitution](/slides/hu/python-java/font-substitution/) oldalakat ezekhez a külön lépésekhez.

## **Téma másolása vagy alkalmazása**

Az alábbi munkafolyamatok különböző téma‑kapcsolódó problémákat oldanak meg.

### **Külső téma alkalmazása egy mesterhez tartozó diákra**

Használd a [MasterSlide.applyExternalThemeToDependingSlides](https://reference.aspose.com/slides/python-java/aspose.slides/masterslide/#applyExternalThemeToDependingSlides) metódust, ha van egy PowerPoint téma‑fájlod (`.thmx`), és minden olyan diát újra szeretnél stílusozni, amely egy adott mesterhez tartozik. Válaszd ki a mestert a [Presentation.getMasters](https://reference.aspose.com/slides/python-java/aspose.slides/presentation/#getMasters) gyűjteményből, amelyet a [MasterSlideCollection](https://reference.aspose.com/slides/python-java/aspose.slides/masterslidecollection/) képvisel, és add át a téma‑fájl útvonalát a metódusnak.

A metódus a következő műveleteket végzi:

1. Létrehoz egy új mesterdia‑slidét a kiválasztott mester alapján.  
2. Alkalmazza a külső témát az új mestern.  
3. A kiválasztott mesterhez korábban kapcsolt összes diához hozzárendeli az új mestert.  
4. Visszaadja az újonnan létrehozott [MasterSlide](https://reference.aspose.com/slides/python-java/aspose.slides/masterslide/) objektumot.

Az alábbi példa külső témát alkalmaz az első mesterhez tartozó diákra, majd elmenti a prezentációt:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat

presentation = Presentation("presentation.pptx")
try:
    selected_master = presentation.getMasters().get_Item(0)
    themed_master = selected_master.applyExternalThemeToDependingSlides("corporate-theme.thmx")
    print("Created master:", themed_master.getName())

    presentation.save("presentation-with-external-theme.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

Egy érvénytelen, sérült vagy nem támogatott téma [PptxReadException](https://reference.aspose.com/slides/python-java/aspose.slides/pptxreadexception/)‑t eredményezhet. Ellenőrizd a felhasználók által megadott útvonalakat, kezeld a fájlrendszer‑hozzáférési hibákat, és csak a téma sikeres alkalmazása után mentsd a prezentációt.

Csak a kiválasztott mesterhez kapcsolt diák kerülnek újra hozzárendelésre. Más mesterekhez tartozó diák megtartják meglévő mestereiket és témáikat. A téma‑tudatos színek, betűtípusok, kitöltések, vonalak, háttér és effektusok a külső témához igazodnak. A közvetlenül hozzárendelt színek, betűtípusok, kitöltések és egyéb explicit formázások változatlanok maradhatnak. Az elrendezés‑szintű és dia‑szintű felülírások szintén felülbírálhatják az új mesterből örökölt értékeket.

A téma hivatkozhat olyan betűtípusokra, amelyek nincsenek jelen a futási környezetben. A konzisztens renderelés és export érdekében telepítsd a szükséges betűtípusokat, biztosítsd őket [custom font sources](/slides/hu/python-java/custom-font/) segítségével, vagy konfiguráld a [font substitution](/slides/hu/python-java/font-substitution/) beállítást.

Ez egy közvetlen mester‑szintű munkafolyamat: a metódus egy `.thmx` fájl útvonalát várja, és nem igényel manuális dia‑ vagy elrendezés‑szintű téma‑felülírások létrehozását.

### **Különböző külső témák alkalmazása több‑mesteres prezentációban**

Ha a releváns mester előre nem ismert, szerezd be egy reprezentatív dia segítségével a [Slide.getLayoutSlide](https://reference.aspose.com/slides/python-java/aspose.slides/slide/#getLayoutSlide) és a [LayoutSlide.getMasterSlide](https://reference.aspose.com/slides/python-java/aspose.slides/layoutslide/#getMasterSlide) metódusokkal. Tárold az eredeti mester‑referenciákat a témák alkalmazása előtt, mivel minden hívás egy új mestert hoz létre a prezentációban.

Az alábbi példa két szakaszból származó diák segítségével meghatározza a mestereket, és minden csoporthoz más‑más külső témát alkalmaz:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat

presentation = Presentation("multi-master-presentation.pptx")
try:
    if presentation.getSlides().size() < 5:
        print("The presentation does not contain the expected representative slides.")
    else:
        first_group_master = presentation.getSlides().get_Item(0).getLayoutSlide().getMasterSlide()
        second_group_master = presentation.getSlides().get_Item(4).getLayoutSlide().getMasterSlide()

        if first_group_master.getSlideId() == second_group_master.getSlideId():
            print("The representative slides use the same master.")
        else:
            first_themed_master = first_group_master.applyExternalThemeToDependingSlides("blue-theme.thmx")
            second_themed_master = second_group_master.applyExternalThemeToDependingSlides("green-theme.thmx")

            print("First themed master:", first_themed_master.getName())
            print("Second themed master:", second_themed_master.getName())

            presentation.save("multi-master-with-external-themes.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

Az első hívás csak azoknak a diáknak a kinézetét változtatja, amelyek a `first_group_master`‑hez tartoztak, a második hívás csak a `second_group_master`‑hez tartozó diákra hat. Más mesterekhez tartozó diákok nem kapnak új stílust.

### **Forrástéma megőrzése diák áthelyezésekor**

Ha egy diát egy másik prezentációba szeretnél áthelyezni, és meg akarod őrizni az eredeti megjelenést, klónozd a forrás‑mestert a cél‑prezentációba a [MasterSlideCollection.addClone](https://reference.aspose.com/slides/python-java/aspose.slides/masterslidecollection/#addClone) segítségével, majd a diát a [SlideCollection.addClone](https://reference.aspose.com/slides/python-java/aspose.slides/slidecollection/#addClone) és a klónozott mesterrel. Ezzel a mester, az elrendezések és a hozzájuk tartozó téma együtt kerülnek átvitelre.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat

source = Presentation("source-theme.pptx")
try:
    target = Presentation("target.pptx")
    try:
        source_slide = source.getSlides().get_Item(0)

        source_master = source_slide.getLayoutSlide().getMasterSlide()
        cloned_master = target.getMasters().addClone(source_master)
        target.getSlides().addClone(source_slide, cloned_master, True)

        target.save("theme-preserved.pptx", SaveFormat.Pptx)
    finally:
        target.dispose()
finally:
    source.dispose()
```

Ez a preferált munkafolyamat, ha a forrás‑dia megjelenésének változatlansága a célban is szükséges. A tartalom egyszerű klónozása egy nem kapcsolódó cél‑mesterre megváltoztathatja a téma‑vezérelt színeket, betűtípusokat, hátteret és effektusokat.

### **Témaértékek alkalmazása egy meglévő diára**

Ha a céldia a saját mesterén és elrendezésén marad, inicializálj egy dia‑szintű felülírást a forrástémából. A [OverrideTheme.initColorSchemeFrom](https://reference.aspose.com/slides/python-java/aspose.slides/overridetheme/#initColorSchemeFrom), a [OverrideTheme.initFontSchemeFrom](https://reference.aspose.com/slides/python-java/aspose.slides/overridetheme/#initFontSchemeFrom) és a [OverrideTheme.initFormatSchemeFrom](https://reference.aspose.com/slides/python-java/aspose.slides/overridetheme/#initFormatSchemeFrom) metódusok a három fő téma‑komponenst másolják a felülírásba.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat

source = Presentation("source-theme.pptx")
try:
    target = Presentation("target.pptx")
    try:
        target_slide = target.getSlides().get_Item(0)

        override_theme = target_slide.getThemeManager().getOverrideTheme()
        override_theme.initColorSchemeFrom(source.getMasterTheme().getColorScheme())
        override_theme.initFontSchemeFrom(source.getMasterTheme().getFontScheme())
        override_theme.initFormatSchemeFrom(source.getMasterTheme().getFormatScheme())

        target.save("theme-applied-to-slide.pptx", SaveFormat.Pptx)
    finally:
        target.dispose()
finally:
    source.dispose()
```

Ez megváltoztatja az adott dia által használt témát, anélkül hogy más diák örökölt témáját módosítaná. A helyi felülírás eltávolításához és az örökölt értékek visszaállításához hívd a [OverrideTheme.clear](https://reference.aspose.com/slides/python-java/aspose.slides/overridetheme/#clear) metódust.

### **Téma‑felülírás alkalmazása egy elrendezésre**

Az elrendezés‑szintű felülírás az arra épülő diákra hat, hacsak az adott dia nem rendelkezik saját felülírással. Ugyanazokat az inicializációs metódusokat használhatod a [LayoutSlideThemeManager](https://reference.aspose.com/slides/python-java/aspose.slides/layoutslidethememanager/) segítségével:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat

source = Presentation("source-theme.pptx")
try:
    target = Presentation("target.pptx")
    try:
        target_slide = target.getSlides().get_Item(0)

        target_layout = target_slide.getLayoutSlide()
        override_theme = target_layout.getThemeManager().getOverrideTheme()
        override_theme.initColorSchemeFrom(source.getMasterTheme().getColorScheme())
        override_theme.initFontSchemeFrom(source.getMasterTheme().getFontScheme())
        override_theme.initFormatSchemeFrom(source.getMasterTheme().getFormatScheme())

        target.save("theme-applied-to-layout.pptx", SaveFormat.Pptx)
    finally:
        target.dispose()
finally:
    source.dispose()
```

Használj mester‑ vagy prezentáció‑szintű témát, ha sok elrendezésnek és diáknak kell ugyanazt az alap‑tervet megosztania, elrendezés‑felülírást, ha egy elrendezés‑családnak más stílusra van szüksége, és dia‑felülírást csak valódi kivételek esetén. A túl sok dia‑szintű felülírás nehezíti a későbbi globális téma‑módosítások előrejelzését.


<!-- visual-explanation:presentation-theme:start -->
[![A master theme feeds two layouts; a layout override affects its slides except a slide with a more local override.](visual-presentation-theme-20ad12f2193b.svg)](visual-presentation-theme-20ad12f2193b.svg)

*A layout override applies to slides using that layout unless a slide supplies its own override. Theme-based values follow their resolved scheme; explicitly formatted objects can retain their local appearance. Keep overrides as narrow as the intended design exception.*
<!-- visual-explanation:presentation-theme:end -->

## **Téma háttérstílusainak frissítése**

A téma háttér‑kitöltései a [FormatScheme.getBackgroundFillStyles](https://reference.aspose.com/slides/python-java/aspose.slides/formatscheme/#getBackgroundFillStyles) metódusban tárolódnak. A PowerPoint a felhasználói felületen több háttér‑lehetőséget is kínálhat, mint a gyűjteményben ténylegesen tárolt kitöltés‑definíciók száma, mivel a UI a téma‑kitöltéseket téma‑színekkel és egyéb stílushivatkozásokkal kombinálhatja.

![PowerPoint háttérstílus‑galéria egy prezentáció‑témához](presentation-design_8.png)

Mielőtt háttérstílust alkalmaznál, ellenőrizd a tárolt gyűjteményt és a jelenlegi [Background.getStyleIndex](https://reference.aspose.com/slides/python-java/aspose.slides/background/#getStyleIndex) értéket. A `0`‑ás stílusindex azt jelenti, hogy nincs témához kötött kitöltés; a pozitív értékek téma‑háttér‑stílus‑referenciák. Ez eltér a gyűjtemény közvetlen indexelésétől, ahol a `get_Item(0)` az első tárolt elemet jelenti. Ne feltételezd, hogy minden prezentáció ugyanannyi háttér‑kitöltési stílussal rendelkezik.

Az alábbi példa jelentést készít a rendelkezésre álló háttér‑kitöltési számról, a témához kapcsolt témá‑háttér‑referenciát a első mesterhez rendeli, majd elmenti a prezentációt:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BackgroundType, Presentation, SaveFormat

presentation = Presentation("input.pptx")
try:
    background_styles = presentation.getMasterTheme().getFormatScheme().getBackgroundFillStyles()
    print("Background fill styles:", background_styles.size())
    if background_styles.size() == 0:
        print("The presentation theme does not contain background fill styles.")
    else:
        master_slide = presentation.getMasters().get_Item(0)
        master_slide.getBackground().setType(BackgroundType.Themed)
        master_slide.getBackground().setStyleIndex(1)

        presentation.save("theme-background.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

A látható eredmény a mester által hivatkozott téma‑bejegyzéstől és az elrendezés‑ vagy dia‑szintű háttér‑felülírásoktól függ. Ha egy dia saját háttérrel rendelkezik, a csak a mester hátterének módosítása nem feltétlenül változtatja meg azt a diát. Használd a [Background.getEffective](https://reference.aspose.com/slides/python-java/aspose.slides/background/#getEffective) metódust, amikor a végső háttérre van szükség az öröklődés alkalmazása után.

{{% alert color="warning" title="Warning" %}}
Ne kezeld a stílus‑indexet nullára indexelt gyűjteményindexként. Kerüld a stílus számának egy fájlból való kemény kódolását, és annak feltételezését, hogy egy másik fájlban ugyanazt a megjelenést adja; a téma‑stílusdefiníciók prezentációnként eltérnek.
{{% /alert %}}

{{% alert color="success" title="Tip" %}}
Közvetlen háttérformázáshoz és háttér‑öröklődéshez lásd a [Presentation Background](/slides/hu/python-java/presentation-background/) oldalt.
{{% /alert %}}

## **Téma effektusainak frissítése**

A téma formátumsémája különálló kitöltés-, vonal- és effektstílus‑gyűjteményeket tartalmaz, amelyeket a [FormatScheme.getFillStyles](https://reference.aspose.com/slides/python-java/aspose.slides/formatscheme/#getFillStyles), a [FormatScheme.getLineStyles](https://reference.aspose.com/slides/python-java/aspose.slides/formatscheme/#getLineStyles) és a [FormatScheme.getEffectStyles](https://reference.aspose.com/slides/python-java/aspose.slides/formatscheme/#getEffectStyles) metódusok nyíltak meg. A tipikus Office‑témák gyakran három fő stíluselemre korlátozódnak, amelyek vizuálisan a finom, mérsékelt és intenzív formázást képviselik, de a kódnak minden gyűjteményt ellenőriznie kell, ahelyett, hogy rögzített számra számítana.

![Finom, mérsékelt és intenzív téma‑effektusok egy alakzatra alkalmazva](presentation-design_10.png)

Python‑on keresztül Java‑val a gyűjtemény indexelése nullára kezdődik: a `get_Item(0)` az első tárolt stílust, a `get_Item(2)` a harmadikat adja vissza. Az alakzat‑stílus‑referencia indexek egy külön fogalom, a [ShapeStyle](https://reference.aspose.com/slides/python-java/aspose.slides/shapestyle/) biztosítja. Egy téma‑stílus módosítása azokra az alakzatokra hat, amelyek arra hivatkoznak; a közvetlen formázású alakzatok változatlanok maradhatnak.

Az alábbi példa ellenőrzi, hogy a szükséges stílusbejegyzések léteznek-e, megváltoztatja az első vonal‑stílust, a harmadik kitöltés‑stílust, engedélyezi a külső árnyékot a harmadik effektus‑stílusban, és elmenti az eredményt:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, SaveFormat
from java.awt import Color

presentation = Presentation("Subtle_Moderate_Intense.pptx")
try:
    format_scheme = presentation.getMasterTheme().getFormatScheme()
    if format_scheme.getLineStyles().size() < 1 or format_scheme.getFillStyles().size() < 3 or format_scheme.getEffectStyles().size() < 3:
        print("The theme does not contain the style entries required by this example.")
    else:
        format_scheme.getLineStyles().get_Item(0).getFillFormat().setFillType(FillType.Solid)
        format_scheme.getLineStyles().get_Item(0).getFillFormat().getSolidFillColor().setColor(Color.RED)
        format_scheme.getFillStyles().get_Item(2).setFillType(FillType.Solid)
        forest_green = Color(34, 139, 34)
        format_scheme.getFillStyles().get_Item(2).getSolidFillColor().setColor(forest_green)
        effect_format = format_scheme.getEffectStyles().get_Item(2).getEffectFormat()
        effect_format.enableOuterShadowEffect()
        effect_format.getOuterShadowEffect().setDistance(10)

        presentation.save("theme-effects.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

Az ezekre a helyekre hivatkozó alakzatok esetén az első téma‑vonalstílus pirosra, a harmadik téma‑kitöltés‑stílus szilárd erdei zöldre, a harmadik effektus‑stílus pedig külső árnyékra 10 pont távolsággal módosul. A pontos vizuális eredmény továbbra is attól függ, hogy melyik stílus‑helyet hivatkozza az egyes alakzat, és hogy a közvetlen formázás felülírja-e a témát.

![Téma‑effektus‑stílusok módosítás után: vonal, kitöltés és árnyék beállítások](presentation-design_11.png)

## **Alakzat számára téma‑kitöltés‑ és vonalstílusok kiválasztása**

Egy alakzat a [ShapeStyle.setFillStyleIndex](https://reference.aspose.com/slides/python-java/aspose.slides/shapestyle/#setFillStyleIndex) és a [ShapeStyle.setLineStyleIndex](https://reference.aspose.com/slides/python-java/aspose.slides/shapestyle/#setLineStyleIndex) metódusok segítségével függetlenül állíthatja be a kitöltést és a körvonalat. Mindkét metódusnál az `1`‑es index a megfelelő téma‑gyűjtemény első bejegyzését (`get_Item(0)`) választja, a `2`‑es index a másodikat (`get_Item(1)`).

Az alábbi példa két kitöltést (arany és égkék) és két vonalstílust (sötétkék 6 pt‑es és sötétvörös 12 pt‑es) állít be egy új prezentáció alapértelmezett témájában. A dia három állapotban kerül elmentésre, hogy össze lehessen hasonlítani az eredményeket PowerPoint‑ban.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    styles = presentation.getMasterTheme().getFormatScheme()

    gold_fill = styles.getFillStyles().get_Item(0)
    gold_fill.setFillType(FillType.Solid)
    gold_fill.getSolidFillColor().setColor(Color(255, 215, 0))
    blue_fill = styles.getFillStyles().get_Item(1)
    blue_fill.setFillType(FillType.Solid)
    blue_fill.getSolidFillColor().setColor(Color(135, 206, 235))

    thin_line = styles.getLineStyles().get_Item(0)
    thin_line.getFillFormat().setFillType(FillType.Solid)
    thin_line.getFillFormat().getSolidFillColor().setColor(Color(0, 0, 139))
    thin_line.setWidth(6)
    thick_line = styles.getLineStyles().get_Item(1)
    thick_line.getFillFormat().setFillType(FillType.Solid)
    thick_line.getFillFormat().getSolidFillColor().setColor(Color(139, 0, 0))
    thick_line.setWidth(12)

    shapes = presentation.getSlides().get_Item(0).getShapes()
    left = shapes.addAutoShape(ShapeType.Rectangle, 100, 205, 200, 130)
    right = shapes.addAutoShape(ShapeType.Rectangle, 420, 205, 200, 130)
    left.getShapeStyle().setFillStyleIndex(1)
    right.getShapeStyle().setFillStyleIndex(2)
    left.getShapeStyle().setLineStyleIndex(1)
    right.getShapeStyle().setLineStyleIndex(1)
    presentation.save("01-initial.pptx", SaveFormat.Pptx)

    right.getShapeStyle().setLineStyleIndex(2)
    presentation.save("02-line-changed.pptx", SaveFormat.Pptx)

    gold_fill.getSolidFillColor().setColor(Color(46, 139, 87))
    presentation.save("03-theme-changed.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

| Kezdeti stílusok | A jobb körvonal módosítása | Az első téma‑kitöltés szerkesztése |
|:---:|:---:|:---:|
| ![Arany és égkék téglalapok egyező vékony sötétkék körvonallal](theme-style-initial.png) | ![Az égkék téglalap most vastag sötétvörös körvonallal rendelkezik](theme-style-line-changed.png) | ![A bal téglalap most zöld, a körvonalak változatlanok](theme-style-fill-changed.png) |

Különböző vonalstílus kiválasztása csak a jobb téglalap körvonalát változtatja. Az első téma‑kitöltés szerkesztése minden, azt használó alakzatot frissít. Itt csak a bal téglalap válik zöldre.

Egy meglévő alakzatra a helyi kitöltő‑szín, vonalszín vagy vonalvastagság felülírhatja a téma‑stílus ezen részét. Ha egy stílusindex módosítása nem hoz látható változást, ellenőrizd az alakzat [direct formatting](/slides/hu/python-java/shape-formatting/) beállításait.

## **Megállapítás, hogy egy hatékony szilárd kitöltés téma‑színt használ-e**

A kitöltés lehet közvetlenül egy objektumon tárolt, vagy örökölt egy bekezdéstől, elrendezéstől, mestertől, téma‑stílustól vagy más formázási szinttől. A [FillFormat.getEffective](https://reference.aspose.com/slides/python-java/aspose.slides/fillformat/#getEffective) meghívásával a hierarchia egyetlen, változtathatatlan hatékony kitöltési adatobjektummá alakul. Először az `getFillType`‑ot ellenőrizd a hatékony adatobjektumban. Csak akkor olvasd a szilárd‑kitöltés tulajdonságait, ha az `FillType.Solid`.

Szilárd kitöltés esetén az `getSolidFillColor` visszaadja a végleges RGB‑értéket, miután az öröklődés, a téma‑keresés és a színátalakítások alkalmazásra kerültek. Az `getSolidFillSchemeColor` a megfelelő logikai [SchemeColor](https://reference.aspose.com/slides/python-java/aspose.slides/schemecolor/) helyet adja vissza, például `Text1` vagy `Accent6`. A `SchemeColor.NotDefined` érték azt jelenti, hogy a hatékony szilárd kitöltés nem logikai sémára épül. Egy olyan munkafolyamatban, ahol a kitöltések csak téma‑színek vagy közvetlen RGB‑színek, ez az érték közvetlen RGB‑kitöltést jelöl.

Ne csak a helyi [ColorFormat.getSchemeColor](https://reference.aspose.com/slides/python-java/aspose.slides/colorformat/#getSchemeColor) értéket használva kategorizáld a kitöltést. Például egy szövegrésznek lehet, hogy nincs helyi sémaszíne (`NotDefined`), miközben a hatékony kitöltés egy téma‑színből öröklődik, és `Text1` vagy `Accent6`‑ra oldódik. Ezzel szemben az `getSolidFillSchemeColor` megmutatja, mely logikai témahely adta a hatékony színt, de nem mondja meg, hogy ez a hely az objektumból, bekezdésből, elrendezésből, mesterből vagy más szintből származik.

Az alábbi példa betölti egy prezentációt, ellenőrzi az alakzat‑ és szövegrész‑kitöltéseket, kiírja minden végső RGB‑értéket és a kapcsolódó sémaszínt, illetve jelzi azokat a szilárd kitöltéseket, amelyek nem követik a téma‑szín változását:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import AutoShape, FillType, Presentation, SchemeColor

def audit_fill(object_name, local_fill):
    effective_fill = local_fill.getEffective()
    if effective_fill.getFillType() != FillType.Solid:
        print(f"{object_name}: fill type = {effective_fill.getFillType()}; not a solid fill.")
        return

    rgb = effective_fill.getSolidFillColor()
    effective_scheme_color = effective_fill.getSolidFillSchemeColor()
    local_scheme_color = local_fill.getSolidFillColor().getSchemeColor()
    print(f"{object_name}: RGB = #{rgb.getRed():02X}{rgb.getGreen():02X}{rgb.getBlue():02X}")
    print(f"{object_name}: local scheme = {local_scheme_color}, effective scheme = {effective_scheme_color}")
    if effective_scheme_color == SchemeColor.NotDefined:
        print(f"{object_name}: direct RGB or another non-scheme fill; audit as theme-independent.")
    else:
        print(f"{object_name}: theme-dependent through {effective_scheme_color}.")


presentation = Presentation("input.pptx")
try:
    for slide_index, slide in enumerate(presentation.getSlides()):
        for shape_index, shape in enumerate(slide.getShapes()):
            shape_name = f"Slide {slide_index + 1}, shape {shape_index + 1}"
            audit_fill(shape_name, shape.getFillFormat())
            if isinstance(shape, AutoShape):
                for paragraph_index, paragraph in enumerate(shape.getTextFrame().getParagraphs()):
                    for portion_index, portion in enumerate(paragraph.getPortions()):
                        portion_name = f"{shape_name}, paragraph {paragraph_index + 1}, portion {portion_index + 1}"
                        audit_fill(portion_name, portion.getPortionFormat().getFillFormat())
finally:
    presentation.dispose()
```

A `NotDefined` ág egy auditlistát biztosít a szilárd kitöltésekről, amelyek nem reagálnak a téma‑szín slotok változására. Ezeket az objektumokat akkor ellenőrizd, ha egy prezentációnak új márka‑palettát kell követnie. A jelentett RGB‑érték még mindig az aktuális megjelenést mutatja, a séma‑érték pedig elmagyarázza, hogy a megjelenés a témához kapcsolódik-e.

A hatékony‑formátumú objektumok pillanatfelvételek. A prezentáció témájának, egy téma‑felülírásnak vagy bármely örökölt formázásnak a módosítása után hívd meg újra a `getEffective`‑et, és olvasd le az új hatékony kitöltési adatobjektumot, mielőtt összehasonlítanád vagy jelentené a színeket.

## **Hatékony témaértékek kiolvasása**

A nyers témaobjektumok megmutatják, mi van egy adott szinten definiálva. A hatékony értékek azt mutatják, amit egy dia vagy alakzat ténylegesen használ az öröklődés és a helyi felülírások feloldása után. Diára a [BaseOverrideThemeManager.createThemeEffective](https://reference.aspose.com/slides/python-java/aspose.slides/baseoverridethememanager/#createThemeEffective) hívható. Háttérre a [Background.getEffective](https://reference.aspose.com/slides/python-java/aspose.slides/background/#getEffective), kitöltésre pedig a [FillFormat.getEffective](https://reference.aspose.com/slides/python-java/aspose.slides/fillformat/#getEffective) használható.

Az alábbi példa beolvassa a hatékony témát, a háttér‑stílust és az első alakzat kitöltését egy diáról:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation

presentation = Presentation("input.pptx")
try:
    slide = presentation.getSlides().get_Item(0)

    effective_theme = slide.getThemeManager().createThemeEffective()
    effective_background = slide.getBackground().getEffective()
    
    print("Effective major Latin font:", effective_theme.getFontScheme().getMajor().getLatinFont().getFontName())
    print("Effective minor Latin font:", effective_theme.getFontScheme().getMinor().getLatinFont().getFontName())
    print("Effective background fill type:", effective_background.getFillFormat().getFillType())
    if slide.getShapes().size() > 0:
        effective_fill = slide.getShapes().get_Item(0).getFillFormat().getEffective()
        print("First shape effective fill type:", effective_fill.getFillType())
        if effective_fill.getFillType() == FillType.Solid:
            print("First shape effective fill color:", effective_fill.getSolidFillColor())
finally:
    presentation.dispose()
```

Használd a hatékony adatokat a renderelés‑diagnosztikához, validációhoz és összehasonlításokhoz. Ha csak a [Presentation.getMasterTheme](https://reference.aspose.com/slides/python-java/aspose.slides/presentation/#getMasterTheme)‑et ellenőrzöd, kimaradhat egy mester, elrendezés, dia vagy alakzat felülírás, amely megváltoztatja a végső megjelenést.

## **GYIK**

**Érint-e egy külső téma alkalmazása minden diát a prezentációban?**

Nem. A [MasterSlide.applyExternalThemeToDependingSlides](https://reference.aspose.com/slides/python-java/aspose.slides/masterslide/#applyExternalThemeToDependingSlides) csak azoknak a diáknak a hozzárendelését változtatja meg, amelyek a kiválasztott mesterhez tartoznak. A más mesterrel rendelkező diák megtartják meglévő témáikat.

**Alkalmazhatok-e témát egyetlen diára anélkül, hogy a mestert módosítanám?**

Igen. Használd a dia [SlideThemeManager](https://reference.aspose.com/slides/python-java/aspose.slides/slidethememanager/)‑ét, és inicializáld a felülírási témát. A módosítás csak arra a diára korlátozódik; a többi dia továbbra is a meglévő témáit örökli.

**Mi a legbiztonságosabb módja egy téma átvitelének egyik prezentációból a másikba?**

Diák áthelyezésekor és forrás‑megjelenésének megőrzésekor klónozd a forrás‑mestert a cél‑prezentációba, majd a diát a [MasterSlideCollection.addClone](https://reference.aspose.com/slides/python-java/aspose.slides/masterslidecollection/#addClone) és a [SlideCollection.addClone](https://reference.aspose.com/slides/python-java/aspose.slides/slidecollection/#addClone) segítségével a klónozott mesterrel. Így a mester, az elrendezések és a téma együtt marad.

**Hogyan tekinthetem meg a hatékony értékeket az öröklődés és a felülírások után?**

Használd a [BaseOverrideThemeManager.createThemeEffective](https://reference.aspose.com/slides/python-java/aspose.slides/baseoverridethememanager/#createThemeEffective) metódust egy dia vagy elrendezés téma esetén, valamint a megfelelő hatékony‑adat metódusokat formátumobjektumoknál, például a [Background.getEffective](https://reference.aspose.com/slides/python-java/aspose.slides/background/#getEffective) és a [FillFormat.getEffective](https://reference.aspose.com/slides/python-java/aspose.slides/fillformat/#getEffective) esetén. Ezek az API‑k az öröklődés és a felülírások alkalmazása után feloldott értékeket adják vissza.