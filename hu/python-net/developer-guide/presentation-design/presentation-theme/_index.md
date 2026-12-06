---
title: PowerPoint prezentációs témák kezelése Pythonban
linktitle: Prezentációs téma
type: docs
weight: 10
url: /hu/python-net/presentation-theme/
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
- Aspose.Slides
description: "A fő prezentációs témákat az Aspose.Slides for Python .NET-en keresztül kezelheti, hogy PowerPoint fájlokat hozzon létre, testre szabjon és konvertáljon egységes márkaarculattal."
---
## **Bevezetés**

A prezentációs sablon koordinált szín-, betűtípus-, háttérstílus-, kitöltés-, vonal- és effektuskészletet határoz meg. A sablonra érzékeny objektumok ezekre a megosztott definíciókra hivatkoznak ahelyett, hogy minden vizuális tulajdonságot rögzített értékként tárolnának, így egy sablonváltás egyszerre sok objektumot frissíthet.

Az Aspose.Slides-ben a prezentáció‑szintű sablon a [Presentation.master_theme](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/master_theme/) tulajdonságon keresztül érhető el. A prezentáció alacsonyabb szinteken is tartalmazhat sablon‑felülírásokat. Egy master felülírhatja a prezentáció sablonját a [MasterThemeManager.override_theme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/masterthememanager/override_theme/) segítségével, egy elrendezés felülírhatja az örökölt sablont a [BaseOverrideThemeManager.override_theme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/baseoverridethememanager/override_theme/) segítségével, és egyetlen diára is alkalmazható ez a mechanizmus. Gyakorlatilag egy dia hatékony sablonja ezen öröklődési láncon keresztül kerül feloldásra: prezentációs sablon, master felülírás, elrendezés felülírás és dia felülírás.

![Theme components: colors, fonts, background styles, and effects](theme-constituents.png)

Az alábbi szakaszok a leggyakoribb sablon‑munkafolyamatokat mutatják be: sablon vizsgálata, színek és betűtípusok módosítása, sablon másolása vagy alkalmazása, háttér‑ és effektus‑stílusok frissítése, valamint a hatékony értékek kiolvasása az öröklődés és felülírások feloldása után.

## **Sablon vizsgálata**

A [MasterTheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/mastertheme/) objektum a sablon [color_scheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/mastertheme/color_scheme/), [font_scheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/mastertheme/font_scheme/) és [format_scheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/mastertheme/format_scheme/) tulajdonságait teszi közzé. Ezeknek a gyűjteményeknek a vizsgálata különösen hasznos, ha egy prezentáció külső forrásból származik, mivel a stílusbejegyzések száma és tartalma változhat.

Az alábbi példában beolvasuk a fő sablon‑tulajdonságokat, és jelentést készítünk arról, hány háttér‑, kitöltés‑, vonal‑ és effektus‑stílus van elmentve a sablonban:

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:
    theme = presentation.master_theme

    print(f"Theme name: {theme.name}")
    print(f"Accent 1: {theme.color_scheme.accent1.color}")
    print(f"Major Latin font: {theme.font_scheme.major.latin_font.font_name}")
    print(f"Minor Latin font: {theme.font_scheme.minor.latin_font.font_name}")
    print(f"Background fill styles: {len(theme.format_scheme.background_fill_styles)}")
    print(f"Fill styles: {len(theme.format_scheme.fill_styles)}")
    print(f"Line styles: {len(theme.format_scheme.line_styles)}")
    print(f"Effect styles: {len(theme.format_scheme.effect_styles)}")
```

Ha egy fájl több master‑t használ, ne feltételezzük, hogy minden dia ugyanazzal a hatékony sablonnal rendelkezik. Vizsgáljuk meg a diához tartozó master‑t, és a később bemutatott hatékony‑sablon‑munkafolyamatot használjuk, amikor elrendezés‑ vagy diaszintű felülírások lehetnek jelen.

### **Az adott színhez tartozó hatékony kitöltés‑ és vonal‑stílusok lekérése**

A sablon‑stílusok összehasonlításához anélkül, hogy alakzatra alkalmaznánk őket, hívjuk meg a [create_theme_effective](https://reference.aspose.com/slides/python-net/aspose.slides.theme/baseoverridethememanager/create_theme_effective/) metódust a dia sablonkezelőjén. A kapott sablon [format_scheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/ithemeeffectivedata/format_scheme/) segítségével hívjuk meg a [get_fill_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/iformatschemeeffectivedata/get_fill_styles/) és a [get_line_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/iformatschemeeffectivedata/get_line_styles/) metódusokat.

Mindkét metódus a `style_color`‑t használja a színek feloldásához, amelyek a megadott értéktől függenek. A sablon átalakításokat alkalmazhat, hogy világosabb vagy sötétebb árnyalatokat állítson elő. A rögzített színek változatlanul maradhatnak.

Az alábbi példa összehasonlítja egy új prezentáció alapértelmezett sablonjának kitöltés‑ és vonal‑stílusait pirossal és kékkel:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    theme = slide.theme_manager.create_theme_effective()
    scheme = theme.format_scheme

    color_type = type(presentation.master_theme.color_scheme.accent1.color)
    for style_color in (color_type.red, color_type.blue):
        print(f"Style color: {style_color.name}")

        for fill in scheme.get_fill_styles(style_color):
            print(f"Fill type: {fill.fill_type}")

            if fill.fill_type == slides.FillType.SOLID:
                print(f"  Color: {fill.solid_fill_color}")
            elif fill.fill_type == slides.FillType.GRADIENT:
                for stop in fill.gradient_format.gradient_stops:
                    print(f"  Gradient stop color: {stop.color}")

        for line in scheme.get_line_styles(style_color):
            fill = line.fill_format
            print(f"Line width: {line.width} pt, fill type: {fill.fill_type}")

            if fill.fill_type == slides.FillType.SOLID:
                print(f"  Color: {fill.solid_fill_color}")
            elif fill.fill_type == slides.FillType.GRADIENT:
                for stop in fill.gradient_format.gradient_stops:
                    print(f"  Gradient stop color: {stop.color}")
```

Az alapértelmezett sablonban a pirosról kékre váltás megváltoztatja a szilárd kitöltés színeit, a színátmenet‑állomás színeit és a vonalszíneket. A vonalvastagságok változatlanul 0.75, 2 és 3 pont maradnak. Más sablonok más eredményt adhatnak.

Ezek a metódusok a hatékony sablon‑stílusokat vizsgálják anélkül, hogy módosítanák a sablont vagy stílusokat rendelnének alakzatokra. A helyi formázás felülírhatja ezeket a stílusokat. Egy alakzat végső megjelenésének vizsgálatához lásd a [Shape Effective Properties](/slides/hu/python-net/shape-effective-properties/) oldalt.

## **Sablon színeinek módosítása**

A sablon‑érzékeny kitöltések, vonalak és szövegek hivatkozhatnak egy logikai színre a [SchemeColor](https://reference.aspose.com/slides/python-net/aspose.slides/schemecolor/) enumerációból. Amikor a sablon [ColorScheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/colorscheme/) megfelelő bejegyzését módosítja, minden olyan objektum, amely még mindig erre a sablon‑színre hivatkozik, az új értékhez lesz feloldva. Azok az objektumok, amelyek közvetlen RGB‑színt használnak, nem változnak meg a sablon‑szín frissítésekor.

Az alábbi vég‑teljes példában egy olyan alakzatot hozunk létre, amely `ACCENT4`‑et használ, módosítjuk a sablon `accent4` színét pirosra, elmentjük a prezentációt, újra megnyitjuk, és kiírjuk a hatékony kitöltés‑színt:

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 10, 100, 100)
    shape.fill_format.fill_type = slides.FillType.SOLID
    shape.fill_format.solid_fill_color.scheme_color = slides.SchemeColor.ACCENT4

    presentation.master_theme.color_scheme.accent4.color = draw.Color.red

    presentation.save("theme-color.pptx", slides.export.SaveFormat.PPTX)

with slides.Presentation("theme-color.pptx") as saved_presentation:
    saved_slide = saved_presentation.slides[0]
    saved_shape = saved_slide.shapes[0]
    effective_fill = saved_shape.fill_format.get_effective()
    print(f"Effective fill color: {effective_fill.solid_fill_color}")
```

Mivel a téglalap továbbra is `ACCENT4`‑hez van kapcsolva, a látható színe a sablon módosítása után piros lesz. Ha a séma‑színt közvetlen színre cseréli az alakzaton, a későbbi `accent4` változások már nem befolyásolják azt a kitöltést.

### **A kiegészítő palettából színek használata**

A PowerPoint a sablon‑színből világosabb és sötétebb változatokat származtat a színátalakítások alkalmazásával. Az Aspose.Slides ezeket az átalakításokat a [ColorTransformOperation](https://reference.aspose.com/slides/python-net/aspose.slides/colortransformoperation/) enumeráción keresztül teszi elérhetővé.

![Main theme colors and lighter and darker colors generated from the additional palette](additional-palette-colors.png)

**1** – A fő sablon‑színek.

**2** – A fő sablon‑színekből előállított világosabb és sötétebb változatok.

Az alábbi példa hat téglalapot hoz létre `ACCENT4` alapján, ötötön luminancia‑átalakítást alkalmaz, majd elmenti az eredményt:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape1 = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 10, 50, 50)
    shape1.fill_format.fill_type = slides.FillType.SOLID
    shape1.fill_format.solid_fill_color.scheme_color = slides.SchemeColor.ACCENT4

    shape2 = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 70, 50, 50)
    shape2.fill_format.fill_type = slides.FillType.SOLID
    shape2.fill_format.solid_fill_color.scheme_color = slides.SchemeColor.ACCENT4
    shape2.fill_format.solid_fill_color.color_transform.add(slides.ColorTransformOperation.MULTIPLY_LUMINANCE, 0.2)
    shape2.fill_format.solid_fill_color.color_transform.add(slides.ColorTransformOperation.ADD_LUMINANCE, 0.8)

    shape3 = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 130, 50, 50)
    shape3.fill_format.fill_type = slides.FillType.SOLID
    shape3.fill_format.solid_fill_color.scheme_color = slides.SchemeColor.ACCENT4
    shape3.fill_format.solid_fill_color.color_transform.add(slides.ColorTransformOperation.MULTIPLY_LUMINANCE, 0.4)
    shape3.fill_format.solid_fill_color.color_transform.add(slides.ColorTransformOperation.ADD_LUMINANCE, 0.6)

    shape4 = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 190, 50, 50)
    shape4.fill_format.fill_type = slides.FillType.SOLID
    shape4.fill_format.solid_fill_color.scheme_color = slides.SchemeColor.ACCENT4
    shape4.fill_format.solid_fill_color.color_transform.add(slides.ColorTransformOperation.MULTIPLY_LUMINANCE, 0.6)
    shape4.fill_format.solid_fill_color.color_transform.add(slides.ColorTransformOperation.ADD_LUMINANCE, 0.4)

    shape5 = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 250, 50, 50)
    shape5.fill_format.fill_type = slides.FillType.SOLID
    shape5.fill_format.solid_fill_color.scheme_color = slides.SchemeColor.ACCENT4
    shape5.fill_format.solid_fill_color.color_transform.add(slides.ColorTransformOperation.MULTIPLY_LUMINANCE, 0.75)

    shape6 = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 310, 50, 50)
    shape6.fill_format.fill_type = slides.FillType.SOLID
    shape6.fill_format.solid_fill_color.scheme_color = slides.SchemeColor.ACCENT4
    shape6.fill_format.solid_fill_color.color_transform.add(slides.ColorTransformOperation.MULTIPLY_LUMINANCE, 0.5)

    presentation.save("theme-color-palette.pptx", slides.export.SaveFormat.PPTX)
```

Ezek a változatok a sablon‑színen maradnak alapul. Ha később `accent4` megváltozik, az átalakított színek az új `accent4` értékből lesznek újraszámolva.

### **A `SchemeColor` értékek leképezése a `ColorScheme` helyekre**

A [SchemeColor](https://reference.aspose.com/slides/python-net/aspose.slides/schemecolor/) enumeráció a `TEXT1`, `BACKGROUND1`, `TEXT2` és `BACKGROUND2` értékeket használja, míg a [ColorScheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/colorscheme/) ugyanazokat a sablonhelyeket `dark1`, `light1`, `dark2` és `light2` néven teszi közzé. A leképezés rögzített:

* `TEXT1` = `dark1`
* `BACKGROUND1` = `light1`
* `TEXT2` = `dark2`
* `BACKGROUND2` = `light2`

Ezek ugyanazon sablonhelyek alternatív nevei; nem dinamikusan konvertált értékek.

## **Sablon betűtípusainak módosítása**

A sablon betűtípus‑sémája egy fő betűkészletet tartalmaz a címsorokhoz és egy kisebb betűkészletet a törzsszöveghez. A [FontScheme.major](https://reference.aspose.com/slides/python-net/aspose.slides.theme/fontscheme/major/) és a [FontScheme.minor](https://reference.aspose.com/slides/python-net/aspose.slides.theme/fontscheme/minor/) tulajdonságok teszik közzé ezeket a készleteket.

PowerPoint‑kompatibilis sablon‑betűtípus‑azonosítók használhatók a szövegformázásban:

* `+mn‑lt` – Body Font Latin (Minor Latin Font)
* `+mj‑lt` – Heading Font Latin (Major Latin Font)
* `+mn‑ea` – Body Font East Asian (Minor East Asian Font)
* `+mj‑ea` – Heading Font East Asian (Major East Asian Font)
* `+mn‑cs` – Body Font Complex Script (Minor Complex Script Font)
* `+mj‑cs` – Heading Font Complex Script (Major Complex Script Font)

Az alábbi példa egy címsort hoz létre, amely a fő Latin sablon‑betűtípust használ, és egy törzssort, amely a kisebb Latin sablon‑betűtípust használ. Ezután módosítja a sablon betűtípusait, és elmenti az eredményt:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    heading = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 40, 40, 500, 60)
    heading.text_frame.text = "Theme heading"
    heading.text_frame.paragraphs[0].portions[0].portion_format.latin_font = slides.FontData("+mj-lt")

    body = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 40, 120, 500, 60)
    body.text_frame.text = "Theme body text"
    body.text_frame.paragraphs[0].portions[0].portion_format.latin_font = slides.FontData("+mn-lt")

    presentation.master_theme.font_scheme.major.latin_font = slides.FontData("Aptos Display")
    presentation.master_theme.font_scheme.minor.latin_font = slides.FontData("Arial")

    presentation.save("theme-fonts.pptx", slides.export.SaveFormat.PPTX)
```

A cím a fő betűtípust, a törzsszöveg pedig a kisebb betűtípust követi. A kifejezetten megadott betűtípus‑névvel rendelkező szöveg nem vált automatikusan, amikor a sablon betűtípussémája változik.

A fő és a kisebb betűtípus‑gyűjtemények tartalmazhatnak betűtípus‑leképezéseket egyéni írásrendszerekhez, például cirill, arab, japán, grúz és thaana. A leképezések vizsgálatához, hozzáadásához, cseréjéhez vagy eltávolításához lásd a [Script‑Specific Theme Fonts](/slides/hu/python-net/script-specific-font-mappings/) oldalt.

{{% alert color="info" title="Tip" %}}
További információért a prezentáció‑betűtípusokról lásd a [PowerPoint Fonts](/slides/hu/python-net/powerpoint-fonts/) oldalt.
{{% /alert %}}

### **A sablon betűtípus‑referenciák feloldása**

Szöveg vizsgálatakor a [FontData.font_name](https://reference.aspose.com/slides/python-net/aspose.slides/fontdata/font_name/) tartalmazhat sablon‑referenciát, például `+mn‑lt`‑t a betűcsaládnév helyett. Hívja a [FontData.get_font_name](https://reference.aspose.com/slides/python-net/aspose.slides/fontdata/get_font_name/) metódust a megfelelő [IThemeEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides.theme/ithemeeffectivedata/) segítségével a referencia feloldásához. A `+mj` és `+mn` előtagok a fő és a kisebb betűkészletet választják; a `-lt`, `-ea` és `-cs` utótagok a Latin, East Asian és Complex Script betűtípusokat jelölik.

Szerezze be a hatékony sablont a [Slide.create_theme_effective](https://reference.aspose.com/slides/python-net/aspose.slides/slide/create_theme_effective/) metódus segítségével azon objektumra, amelynek a sablonja a vizsgált szövegre vonatkozik. Általános dia‑szöveg esetén használja a `slide.create_theme_effective`‑et, így a kontextus magában foglalja a dia örökölt sablonját és a helyi felülírásokat. Elrendezés vagy master vizsgálatakor használja a saját hatékony sablonját. Ne tételezze, hogy az első master sablonja minden diára érvényes.

Az alábbi példa egy szövegrészt hoz létre, amely kifejezetten a kisebb Latin betűtípust hivatkozza. Egy diára vonatkozó betűtípus‑sémát inicializál a [OverrideTheme.init_font_scheme_from_inherited](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/init_font_scheme_from_inherited/) segítségével, és a fő és kisebb Latin családokat `Arial`‑ra és `Calibri`‑ra állítja, így az eredmény reprodukálható bemeneti fájl nélkül:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    theme = slide.theme_manager.override_theme
    theme.init_font_scheme_from_inherited()
    theme.font_scheme.major.latin_font = slides.FontData("Arial")
    theme.font_scheme.minor.latin_font = slides.FontData("Calibri")

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 60)
    shape.text_frame.text = "Text using the minor theme font"

    portion = shape.text_frame.paragraphs[0].portions[0]
    portion.portion_format.latin_font = slides.FontData("+mn-lt")

    font = portion.portion_format.latin_font
    effective_theme = slide.create_theme_effective()
    print(f"{font.font_name} -> {font.get_font_name(effective_theme)}")

    explicit_font = slides.FontData("Verdana")
    print(f"{explicit_font.font_name} -> {explicit_font.get_font_name(effective_theme)}")
```

A kimenet `+mn‑lt -> Calibri`, majd `Verdana -> Verdana`. A tárolt referencia változatlan marad, míg a kifejezett családnév változatlanul visszaadódik. Ha a rész `+mj‑lt`‑t használt volna, akkor ebben a sablonban az `Arial` értékre lenne feloldva.

A sablon‑referencia feloldása meghatározza a sablon által meghatározott betűcsaládot. Nem ellenőrzi a betűtípus‑elérhetőséget, és nem határozza meg a végső betűtípus‑fájlt, amely a helyettesítés vagy a glif‑fallback után használatos a megjelenítés során. Lásd a [Font Selection Sequence](/slides/hu/python-net/font-selection-sequence/) és a [Font Substitution](/slides/hu/python-net/font-substitution/) oldalakat az ezekhez tartozó lépésekért.

## **Sablon másolása vagy alkalmazása**

Az alábbi munkafolyamatok különböző sablon‑kapcsolódó problémákat oldanak meg.

### **Külső sablon alkalmazása egy mesterhez tartozó diákra**

Használja a [MasterSlide.apply_external_theme_to_depending_slides](https://reference.aspose.com/slides/python-net/aspose.slides/masterslide/apply_external_theme_to_depending_slides/) metódust, ha rendelkezik egy PowerPoint sablonfájllal (`.thmx`), és minden olyan diát újraszeretne formázni, amely egy adott master‑hez tartozik. Válassza ki a master‑t a [Presentation.masters](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/masters/) gyűjteményből ([MasterSlideCollection](https://reference.aspose.com/slides/python-net/aspose.slides/masterslidecollection/)), és adja át a sablonfájl elérési útját a metódusnak.

A metódus a következő műveleteket hajtja végre:

1. Létrehoz egy új master‑diát a kiválasztott master alapján.
1. Alkalmazza a külső sablont az új masterre.
1. Hozzárendeli az új master‑t azokhoz a diákhoz, amelyek korábban a kiválasztott master‑hez tartoztak.
1. Visszaadja az újonnan létrehozott [MasterSlide](https://reference.aspose.com/slides/python-net/aspose.slides/masterslide/) objektumot.

Az alábbi példa külső sablont alkalmaz az első master‑hez tartozó diákra, majd elmenti a prezentációt:

```python
import aspose.slides as slides

with slides.Presentation("presentation.pptx") as presentation:
    selected_master = presentation.masters[0]

    themed_master = selected_master.apply_external_theme_to_depending_slides("corporate-theme.thmx")
    print(f"Created master: {themed_master.name}")

    presentation.save("presentation-with-external-theme.pptx", slides.export.SaveFormat.PPTX)
```

Érvénytelen, sérült vagy nem támogatott sablon [PptxException](https://reference.aspose.com/slides/python-net/aspose.slides/pptxexception/) vagy annak formátum‑specifikus alosztályát eredményezheti. Ellenőrizze a felhasználók által megadott útvonalakat, kezelje a fájlrendszer‑hozzáférési hibákat, és csak a sablon sikeres alkalmazása után mentse el a prezentációt.

Csak azok a diák kerülnek újbóli hozzárendelésre, amelyek a kiválasztott master‑hez tartoztak. Más master‑hez tartozó diákok megtartják meglévő master‑jeiket és sablonjaikat. A sablon‑érzékeny színek, betűtípusok, kitöltések, vonalak, háttér és effektusok a külső sablonhoz lesznek feloldva. A közvetlenül hozzárendelt színek, betűtípusok, kitöltések és egyéb explicit formázások változatlanok maradhatnak. Az elrendezés‑ és diaszintű felülírások is felülbírálhatják az új master‑től örökölt értékeket.

A sablon hivatkozhat olyan betűtípusokra, amelyek nincsenek jelen a futtatási környezetben. A következetes megjelenítéshez és exportáláshoz telepítse a szükséges betűtípusokat, biztosítsa őket a [custom font sources](/slides/hu/python-net/custom-font/) útján, vagy konfigurálja a [font substitution](/slides/hu/python-net/font-substitution/) beállításait.

Ez egy közvetlen master‑szintű munkafolyamat: a metódus egy `.thmx` fájl elérési útját várja, és nem igényel manuális diaszintű vagy elrendezés‑szintű sablon‑felülírások létrehozását.

### **Különböző külső sablonok alkalmazása egy több‑masteres prezentációban**

Ha a releváns master előre nem ismert, szerezze be azt egy reprezentatív diáról a [Slide.layout_slide](https://reference.aspose.com/slides/python-net/aspose.slides/slide/layout_slide/) és a [LayoutSlide.master_slide](https://reference.aspose.com/slides/python-net/aspose.slides/layoutslide/master_slide/) segítségével. A témák alkalmazása előtt tárolja el az eredeti master‑referenciákat, mivel minden hívás egy újabb master‑t hoz létre a prezentációban.

Az alábbi példa két szakaszból származó diákat használ a master‑ek megtalálásához, és különböző külső sablonokat alkalmaz az egyes csoportokra:

```python
import aspose.slides as slides

with slides.Presentation("multi-master-presentation.pptx") as presentation:
    if len(presentation.slides) < 5:
        print("The presentation does not contain the expected representative slides.")
    else:
        first_group_master = presentation.slides[0].layout_slide.master_slide
        second_group_master = presentation.slides[4].layout_slide.master_slide

        if first_group_master.slide_id == second_group_master.slide_id:
            print("The representative slides use the same master.")
        else:
            first_themed_master = first_group_master.apply_external_theme_to_depending_slides("blue-theme.thmx")
            second_themed_master = second_group_master.apply_external_theme_to_depending_slides("green-theme.thmx")

            print(f"First themed master: {first_themed_master.name}")
            print(f"Second themed master: {second_themed_master.name}")

            presentation.save("multi-master-with-external-themes.pptx", slides.export.SaveFormat.PPTX)
```

Az első hívás csak a `first_group_master`‑hez tartozó diákokra hat, a második hívás csak a `second_group_master`‑hez tartozó diákokra. A többi master‑hez tartozó diákok nincsenek újraszerkesztve.

### **Forrás‑sablon megőrzése diák áthelyezésekor**

Ha egy diát egy másik prezentációba szeretne áthelyezni, miközben megőrzi az eredeti kinézetét, klónozza a forrás‑master‑t a cél‑prezentációba a [MasterSlideCollection.add_clone](https://reference.aspose.com/slides/python-net/aspose.slides/masterslidecollection/add_clone/) segítségével, majd klónozza a diát a [SlideCollection.add_clone](https://reference.aspose.com/slides/python-net/aspose.slides/slidecollection/add_clone/) és a klónozott master segítségével. Ezzel együtt kerül át a master, az elrendezései és a hozzájuk tartozó sablon is.

```python
import aspose.slides as slides

with slides.Presentation("source-theme.pptx") as source:
    with slides.Presentation("target.pptx") as target:
        source_slide = source.slides[0]

        source_master = source_slide.layout_slide.master_slide
        cloned_master = target.masters.add_clone(source_master)
        target.slides.add_clone(source_slide, cloned_master, True)

        target.save("theme-preserved.pptx", slides.export.SaveFormat.PPTX)
```

Ez a preferált munkafolyamat, ha a forrás‑dia megjelenésének azonosnak kell lennie a cél‑dianál. A tartalom egyszerű klónozása egy nem kapcsolódó cél‑masterre megváltoztathatja a sablon‑alapú színeket, betűtípusokat, háttereket és effektusokat.

### **Témaértékek alkalmazása egy meglévő diára**

Ha a cél‑diának meg kell maradnia a jelenlegi master‑én és elrendezésén, inicializáljon egy diaszintű felülírást a forrás‑sablon alapján. A [OverrideTheme.init_color_scheme_from](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/init_color_scheme_from/), a [OverrideTheme.init_font_scheme_from](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/init_font_scheme_from/) és a [OverrideTheme.init_format_scheme_from](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/init_format_scheme_from/) metódusok a három fő sablon‑komponenst másolják a felülírásba.

```python
import aspose.slides as slides

with slides.Presentation("source-theme.pptx") as source:
    with slides.Presentation("target.pptx") as target:
        target_slide = target.slides[0]

        override_theme = target_slide.theme_manager.override_theme
        override_theme.init_color_scheme_from(source.master_theme.color_scheme)
        override_theme.init_font_scheme_from(source.master_theme.font_scheme)
        override_theme.init_format_scheme_from(source.master_theme.format_scheme)

        target.save("theme-applied-to-slide.pptx", slides.export.SaveFormat.PPTX)
```

Ez megváltoztatja az adott dia által használt sablont anélkül, hogy a többi dia örökölt sablonját módosítaná. A helyi felülírás eltávolításához és az örökölt értékek visszaállításához hívja a [OverrideTheme.clear](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/clear/) metódust.

### **Sablon felülírás alkalmazása egy elrendezésre**

Az elrendezés‑szintű felülírás az arra épülő diákra vonatkozik, hacsak egy adott dia nem rendelkezik saját felülírással. Ugyanezeket az inicializáló metódusokat használhatja az elrendezés [LayoutSlideThemeManager](https://reference.aspose.com/slides/python-net/aspose.slides.theme/layoutslidethememanager/) segítségével:

```python
import aspose.slides as slides

with slides.Presentation("source-theme.pptx") as source:
    with slides.Presentation("target.pptx") as target:
        target_slide = target.slides[0]
        
        override_theme = target_slide.layout_slide.theme_manager.override_theme
        override_theme.init_color_scheme_from(source.master_theme.color_scheme)
        override_theme.init_font_scheme_from(source.master_theme.font_scheme)
        override_theme.init_format_scheme_from(source.master_theme.format_scheme)

        target.save("theme-applied-to-layout.pptx", slides.export.SaveFormat.PPTX)
```

Használjon master‑ vagy prezentáció‑szintű sablont, ha sok elrendezés és dia ugyanazt az alapdizájnt kell, hogy használja; használjon elrendezés‑felülírást, ha egy elrendezéscsaládnak más stílusra van szüksége; és csak a diáknál alkalmazzon felülírást, ha valódi kivételről van szó. A túlzott diaszintű felülírások megnehezítik a későbbi globális sablon‑változások előrejelzését.

## **Sablon háttér‑stílusok frissítése**

A sablon háttér‑kitöltései a [FormatScheme.background_fill_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/formatscheme/background_fill_styles/) gyűjteményben vannak tárolva. A PowerPoint a felhasználói felületén több háttér‑választási lehetőséget jeleníthet meg, mint amennyi kitöltés‑definíció fizikailag tárolva van ebben a gyűjteményben, mivel a felület kombinálhatja a sablon‑kitöltéseket a sablon‑színekkel és egyéb stílus‑referenciákkal.

![PowerPoint background style gallery for a presentation theme](presentation-design_8.png)

Mielőtt háttér‑stílust alkalmazna, vizsgálja meg a tárolt gyűjteményt és az aktuális [Background.style_index](https://reference.aspose.com/slides/python-net/aspose.slides/background/style_index/) értéket. A `style_index` a `0`‑t használja a sablon‑kitöltés hiányára; a pozitív értékek a sablon háttér‑stílus‑referenciákat jelölik. Ez eltér a Python‑gyűjtemények közvetlen indexelésétől, ahol a `[0]` az első tárolt elemet jelenti. Ne feltételezze, hogy minden prezentáció ugyanannyi háttér‑kitöltés‑stílussal rendelkezik.

Az alábbi példa jelenti a rendelkezésre álló háttér‑kitöltések számát, egy sablon‑hivatkozást rendel az első master‑hez, majd elmenti a prezentációt:

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:

    background_styles = presentation.master_theme.format_scheme.background_fill_styles
    print(f"Background fill styles: {len(background_styles)}")

    if len(background_styles) == 0:
        raise RuntimeError("The presentation theme does not contain background fill styles.")

    master_slide = presentation.masters[0]
    master_slide.background.type = slides.BackgroundType.THEMED
    master_slide.background.style_index = 1

    presentation.save("theme-background.pptx", slides.export.SaveFormat.PPTX)
```

A látható eredmény a master‑ által hivatkozott sablon‑bejegyzéstől, valamint az elrendezés‑ vagy diaszintű háttér‑felülírásoktól függ. Ha egy dia saját háttérrel rendelkezik, a master‑ háttér módosítása nem feltétlenül változtatja meg azt a diát. Használja a [Background.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/background/get_effective/) metódust, ha a végső háttérre van szüksége az öröklődés után.

{{% alert color="warning" title="Warning" %}}
Ne kezelje a `style_index`‑et nullával kezdődő gyűjtemény‑indexként. Kerülje a stílus‑számok kemény kódolását egy fájlból, és azt feltételezve, hogy ugyanazt a megjelenést adja egy másik fájlban; a sablon‑stílus‑definíciók prezentációnként eltérőek.
{{% /alert %}}

{{% alert color="info" title="Tip" %}}
Közvetlen háttér‑formázáshoz és háttér‑öröklődéshez lásd a [Presentation Background](/slides/hu/python-net/presentation-background/) oldalt.
{{% /alert %}}

## **Sablon effektusok frissítése**

A sablon formátum‑sémája külön [FormatScheme.fill_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/formatscheme/fill_styles/), [FormatScheme.line_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/formatscheme/line_styles/) és [FormatScheme.effect_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/formatscheme/effect_styles/) gyűjteményeket tartalmaz. A tipikus Office‑sablonok gyakran három fő stílus‑bejegyzést tartalmaznak, amelyek vizuálisan a finom, közepes és intenzív formázásnak felelnek meg, de a kódnak minden gyűjteményt vizsgálnia kell, ahelyett, hogy fix számot feltételezne.

![Subtle, moderate, and intense theme effects applied to the same shape](presentation-design_10.png)

Python‑ban ezeknek a gyűjteményeknek az indexelése nullával indul: `[0]` az első tárolt stílus, `[2]` a harmadik. Egy alakzat stílus‑referencia‑indexei külön fogalom, amelyet a [ShapeStyle](https://reference.aspose.com/slides/python-net/aspose.slides/shapestyle/) tesz közzé. Egy sablon‑stílus módosítása a arra hivatkozó alakzatokat érinti; a közvetlen formázással rendelkező alakzatok változatlanok maradhatnak.

Az alábbi példa ellenőrzi, hogy a szükséges stílus‑bejegyzések léteznek-e, megváltoztatja az első vonal‑stílust, a harmadik kitöltés‑stílust, engedélyezi a külső árnyékot a harmadik effektus‑stílusban, és elmenti az eredményt:

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation("Subtle_Moderate_Intense.pptx") as presentation:
    format_scheme = presentation.master_theme.format_scheme
    if len(format_scheme.line_styles) < 1 or len(format_scheme.fill_styles) < 3 or len(format_scheme.effect_styles) < 3:
        raise RuntimeError("The theme does not contain the style entries required by this example.")

    format_scheme.line_styles[0].fill_format.fill_type = slides.FillType.SOLID
    format_scheme.line_styles[0].fill_format.solid_fill_color.color = draw.Color.red
    format_scheme.fill_styles[2].fill_type = slides.FillType.SOLID
    format_scheme.fill_styles[2].solid_fill_color.color = draw.Color.forest_green
    format_scheme.effect_styles[2].effect_format.enable_outer_shadow_effect()
    format_scheme.effect_styles[2].effect_format.outer_shadow_effect.distance = 10

    presentation.save("theme-effects.pptx", slides.export.SaveFormat.PPTX)
```

Az ezekre a helyekre hivatkozó alakzatok esetén az első sablon‑vonal‑stílus pirosra, a harmadik sablon‑kitöltés‑stílus szilárd erdei zöldre, a harmadik effektus‑stílus pedig egy 10 pont távolságú külső árnyékra vált. A pontos vizuális eredmény továbbra is attól függ, hogy mely stílus‑helyekre hivatkozik az egyes alakzat, és hogy a közvetlen formázás felülírja-e a sablont.

![Theme effect styles after changing line, fill, and shadow settings](presentation-design_11.png)

## **Alakzat számára a sablon kitöltés‑ és vonal‑stílusainak kiválasztása**

Egy alakzat önállóan választhatja ki a kitöltését és körvonalát a [ShapeStyle.fill_style_index](https://reference.aspose.com/slides/python-net/aspose.slides/shapestyle/fill_style_index/) és a [ShapeStyle.line_style_index](https://reference.aspose.com/slides/python-net/aspose.slides/shapestyle/line_style_index/) segítségével. Mindkét tulajdonságnál az `1` index az adott sablongyűjtemény első bejegyzését (`fill_styles[0]` vagy `line_styles[0]`) választja, a `2` index a második bejegyzést.

Az alábbi példa két kitöltést (arany és égkék) és két körvonalat (sötétkék 6 pt és sötétvörös 12 pt) definiál az új prezentáció alapértelmezett sablonjában. Három állapotban menti a diát, hogy összehasonlíthassa az eredményeket a PowerPointban:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    styles = presentation.master_theme.format_scheme

    gold_fill = styles.fill_styles[0]
    gold_fill.fill_type = slides.FillType.SOLID
    gold_fill.solid_fill_color.preset_color = slides.PresetColor.GOLD
    blue_fill = styles.fill_styles[1]
    blue_fill.fill_type = slides.FillType.SOLID
    blue_fill.solid_fill_color.preset_color = slides.PresetColor.SKY_BLUE

    thin_line = styles.line_styles[0]
    thin_line.fill_format.fill_type = slides.FillType.SOLID
    thin_line.fill_format.solid_fill_color.preset_color = slides.PresetColor.DARK_BLUE
    thin_line.width = 6
    thick_line = styles.line_styles[1]
    thick_line.fill_format.fill_type = slides.FillType.SOLID
    thick_line.fill_format.solid_fill_color.preset_color = slides.PresetColor.DARK_RED
    thick_line.width = 12

    shapes = presentation.slides[0].shapes
    left = shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 205, 200, 130)
    right = shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 420, 205, 200, 130)
    left.shape_style.fill_style_index = 1
    right.shape_style.fill_style_index = 2
    left.shape_style.line_style_index = 1
    right.shape_style.line_style_index = 1
    presentation.save("01-initial.pptx", slides.export.SaveFormat.PPTX)

    right.shape_style.line_style_index = 2
    presentation.save("02-line-changed.pptx", slides.export.SaveFormat.PPTX)

    gold_fill.solid_fill_color.preset_color = slides.PresetColor.SEA_GREEN
    presentation.save("03-theme-changed.pptx", slides.export.SaveFormat.PPTX)
```

| Kezdeti stílusok | Jobb körvonal módosítása | Első sablon‑kitöltés szerkesztése |
|:---:|:---:|:---:|
| ![Gold and sky‑blue rectangles with matching thin dark blue outlines](theme-style-initial.png) | ![The sky‑blue rectangle now has a thick dark red outline](theme-style-line-changed.png) | ![The left rectangle is now green and both outlines are unchanged](theme-style-fill-changed.png) |

Másik vonal‑stílus kiválasztása csak a jobb téglalap körvonalát változtatja meg. Az első sablon‑kitöltés szerkesztése minden, azt használó alakzatot frissít. Itt csak a bal téglalap lesz zöld.

Egy meglévő alakzaton egy helyi kitöltő‑szín, vonalszín vagy vonalvastagság felülírhatja a sablon‑stílusnak ezt a részét. Ha egy stílus‑index módosítása nincs hatással, ellenőrizze az alakzat [direct formatting](/slides/hu/python-net/shape-formatting/) beállításait.

## **Annak meghatározása, hogy egy hatékony szilárd kitöltés sablon‑színt használ‑e**

Egy kitöltés tárolható közvetlenül egy objektumon vagy öröklődhet bekezdésből, elrendezésből, master‑ból, sablon‑stílusból vagy egy másik formázási szintből. Hívja a [FillFormat.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/fillformat/get_effective/) metódust, hogy ezt a hierarchiát átalakítsa változtathatatlan [IFillFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ifillformateffectivedata/) objektummá. Először ellenőrizze a [IFillFormatEffectiveData.fill_type](https://reference.aspose.com/slides/python-net/aspose.slides/ifillformateffectivedata/fill_type/) értékét. Csak akkor olvassa a szilárd‑kitöltés tulajdonságait, ha az `FillType.SOLID`.

Szilárd kitöltés esetén a [IFillFormatEffectiveData.solid_fill_color](https://reference.aspose.com/slides/python-net/aspose.slides/ifillformateffectivedata/solid_fill_color/) adja vissza a végleges renderelt RGB‑értéket az öröklődés, a sablonkeresés és a színátalakítások alkalmazása után. A [IFillFormatEffectiveData.solid_fill_scheme_color](https://reference.aspose.com/slides/python-net/aspose.slides/ifillformateffectivedata/solid_fill_scheme_color/) a megfelelő logikai [SchemeColor](https://reference.aspose.com/slides/python-net/aspose.slides/schemecolor/) slotot adja vissza, például `TEXT1` vagy `ACCENT6`. A `SchemeColor.NOT_DEFINED` érték azt jelenti, hogy a hatékony szilárd kitöltés nem egy séma‑szín alapján jött létre. Olyan munkafolyamatban, ahol a kitöltések vagy sablon‑színek vagy közvetlen RGB‑színek, ez az érték azonosítja a közvetlen RGB‑kitöltést.

Ne csak a helyi [ColorFormat.scheme_color](https://reference.aspose.com/slides/python-net/aspose.slides/colorformat/scheme_color/) értéket használja a kitöltés osztályozásához. Például egy szövegrésznek lehet, hogy nincs helyi séma‑színe, így a helyi értéke `NOT_DEFINED`, míg a hatékony kitöltése egy sablon‑színt örököl és `TEXT1` vagy `ACCENT6`‑ra oldódik. Ezzel szemben a `solid_fill_scheme_color` megmondja, mely logikai sablon‑slot hozta létre a hatékony színt, de nem mondja meg, hogy ez a slot az objektum, bekezdés, elrendezés, master vagy egy másik szintből származik‑e.

Az alábbi példa betölti egy prezentációt, auditálja a forma‑ és szövegrész‑kitöltéseket, kiírja minden végleges RGB‑értéket és a hozzá tartozó séma‑színt, és megjelöli azokat a szilárd kitöltéseket, amelyek nem követik a sablon‑szín‑változásokat:

```python
import aspose.slides as slides


def audit_fill(object_name, local_fill):
    effective_fill = local_fill.get_effective()

    if effective_fill.fill_type != slides.FillType.SOLID:
        print(f"{object_name}: fill type = {effective_fill.fill_type}; not a solid fill.")
        return

    rgb = effective_fill.solid_fill_color
    effective_scheme_color = effective_fill.solid_fill_scheme_color
    local_scheme_color = local_fill.solid_fill_color.scheme_color

    print(f"{object_name}: RGB = #{rgb.r:02X}{rgb.g:02X}{rgb.b:02X}")
    print(f"{object_name}: local scheme = {local_scheme_color}, effective scheme = {effective_scheme_color}")

    if effective_scheme_color == slides.SchemeColor.NOT_DEFINED:
        print(f"{object_name}: direct RGB or another non-scheme fill; audit as theme-independent.")
    else:
        print(f"{object_name}: theme-dependent through {effective_scheme_color}.")


with slides.Presentation("input.pptx") as presentation:
    for slide_index, slide in enumerate(presentation.slides):
        for shape_index, shape in enumerate(slide.shapes):
            shape_name = f"Slide {slide_index + 1}, shape {shape_index + 1}"
            audit_fill(shape_name, shape.fill_format)

            if isinstance(shape, slides.AutoShape):
                for paragraph_index, paragraph in enumerate(shape.text_frame.paragraphs):
                    for portion_index, portion in enumerate(paragraph.portions):
                        portion_name = f"{shape_name}, paragraph {paragraph_index + 1}, portion {portion_index + 1}"
                        audit_fill(portion_name, portion.portion_format.fill_format)
```

A `NOT_DEFINED` ág egy auditlistát nyújt a szilárd kitöltésekről, amelyek nem reagálnak a sablon‑szín‑helyek változásaira. Ezeket az objektumokat vizsgálja meg, amikor egy prezentációnak új márkaarculat‑palettát kell követnie. A jelentett RGB‑érték még mindig a jelenlegi megjelenést mutatja, míg a séma‑érték magyarázza, hogy ez a megjelenés kapcsolódik‑e a sablonhoz.

A hatékony‑formátum objektumok pillanatfelvételek. A prezentációs sablon, egy sablon‑felülírás vagy bármely örökölt formázás módosítása után hívja újra a `get_effective`‑et, és olvassa ki az új `IFillFormatEffectiveData` objektumot, mielőtt összehasonlítaná vagy jelentést készítene a színekről.

## **Hatékony sablonértékek kiolvasása**

A nyers sablonobjektumok megmutatják, mi van definiálva egy adott szinten. A hatékony értékek megmutatják, hogy egy dia vagy alakzat valójában mit használ az öröklődés és a helyi felülírások feloldása után. Egy dia esetén hívja a [BaseOverrideThemeManager.create_theme_effective](https://reference.aspose.com/slides/python-net/aspose.slides.theme/baseoverridethememanager/create_theme_effective/) metódust. Háttér esetén használja a [Background.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/background/get_effective/)‑t, kitöltés esetén a [FillFormat.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/fillformat/get_effective/)‑t.

Az alábbi példa beolvassa a hatékony sablont, a háttért és egy dia első alakzatának kitöltését:

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:
    slide = presentation.slides[0]

    effective_theme = slide.theme_manager.create_theme_effective()
    effective_background = slide.background.get_effective()

    print(f"Effective major Latin font: {effective_theme.font_scheme.major.latin_font.font_name}")
    print(f"Effective minor Latin font: {effective_theme.font_scheme.minor.latin_font.font_name}")
    print(f"Effective background fill type: {effective_background.fill_format.fill_type}")

    if len(slide.shapes) > 0:
        effective_fill = slide.shapes[0].fill_format.get_effective()
        print(f"First shape effective fill type: {effective_fill.fill_type}")
        if effective_fill.fill_type == slides.FillType.SOLID:
            print(f"First shape effective fill color: {effective_fill.solid_fill_color}")
```

Használja a hatékony adatokat a megjelenítési diagnosztikához, érvényesítéshez és összehasonlításokhoz. Ha csak a [Presentation.master_theme](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/master_theme/)‑t vizsgálja, akkor kihagyhat egy master‑, elrendezés‑, dia‑ vagy alakzat‑felülírást, amely megváltoztatja a végső megjelenést.

## **GYIK**

**Érint-e egy külső sablon alkalmazása minden diát a prezentációban?**

Nem. A [MasterSlide.apply_external_theme_to_depending_slides](https://reference.aspose.com/slides/python-net/aspose.slides/masterslide/apply_external_theme_to_depending_slides/) csak azokat a diákat rendeli újra, amelyek a kiválasztott master‑hez tartoztak. A többi master‑t használó dia megtartja a meglévő sablonját.

**Alkalmazhatok egy sablont egyetlen diára anélkül, hogy a master‑t változtatnám?**

Igen. Használja a dia [SlideThemeManager](https://reference.aspose.com/slides/python-net/aspose.slides.theme/slidethememanager/)‑ját, és inicializálja annak felülírás‑sablonját. A módosítás csak arra a diara marad helyi; a többi dia továbbra is a meglévő sablonjait örökli.

**Mi a legbiztonságosabb módja a sablon egyik prezentációról a másikra való átvitelének?**

Amikor egy diát áthelyez és meg akarja őrizni a forrás‑megjelenését, klónozza a forrás‑master‑t a célba, majd klónozza a diát azzal a master‑rel a [MasterSlideCollection.add_clone](https://reference.aspose.com/slides/python-net/aspose.slides/masterslidecollection/add_clone/) és a [SlideCollection.add_clone](https://reference.aspose.com/slides/python-net/aspose.slides/slidecollection/add_clone/) segítségével. Ez a master‑t, az elrendezéseket és a sablont együtt tartja.

**Hogyan tekinthetem meg a hatékony értékeket az öröklődés és felülírások után?**

Használja a [BaseOverrideThemeManager.create_theme_effective](https://reference.aspose.com/slides/python-net/aspose.slides.theme/baseoverridethememanager/create_theme_effective/)‑t egy dia vagy elrendezés sablonjához, valamint a megfelelő hatékony‑adat metódusokat a formátumobjektumokhoz, például a [Background.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/background/get_effective/) és a [FillFormat.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/fillformat/get_effective/)‑t. Ezek az API‑k a hierarchia feloldása és a felülírások alkalmazása után visszaadják a feloldott értékeket.