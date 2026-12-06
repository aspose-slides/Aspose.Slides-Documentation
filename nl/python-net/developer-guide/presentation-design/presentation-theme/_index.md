---
title: Beheer PowerPoint-presentatiethema's in Python
linktitle: Presentatiethema
type: docs
weight: 10
url: /nl/python-net/presentation-theme/
keywords:
- PowerPoint-thema
- presentatiethema
- dia-thema
- thema instellen
- thema wijzigen
- thema beheren
- extern thema
- THMX
- themakleur
- extra palet
- thema-lettertype
- themastijl
- thema-effect
- PowerPoint
- OpenDocument
- presentatie
- Python
- Aspose.Slides
description: "Beheer presentatiethema's in Aspose.Slides voor Python via .NET om PowerPoint-bestanden te maken, aanpassen en converteren met consistente branding."
---
## **Inleiding**

Een presentatiethema definieert een gecoördineerde verzameling kleuren, lettertypen, achtergrondstijlen, vullingen, lijnen en effecten. Thema‑bewuste objecten verwijzen naar deze gedeelde definities in plaats van elke visuele eigenschap als een vaste waarde op te slaan, zodat een themawijziging veel objecten tegelijk kan bijwerken.

In Aspose.Slides is het thema op presentatieniveau beschikbaar via de [Presentation.master_theme](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/master_theme/)‑eigenschap. Een presentatie kan ook thema‑overschrijvingen op lagere niveaus bevatten. Een master kan het presentatiethema overschrijven via [MasterThemeManager.override_theme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/masterthememanager/override_theme/), een lay‑out kan zijn geërfde thema overschrijven via [BaseOverrideThemeManager.override_theme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/baseoverridethememanager/override_theme/), en een individuele dia kan hetzelfde doen. In de praktijk wordt het daadwerkelijke thema voor een dia opgelost via deze overervingsketen: presentatiethema, master‑overschrijving, lay‑out‑overschrijving en dia‑overschrijving.

![Themagegevens: kleuren, lettertypen, achtergrondstijlen en effecten](theme-constituents.png)

De secties hieronder tonen de meest voorkomende thema‑werkstromen: een thema inspecteren, kleuren en lettertypen wijzigen, een thema kopiëren of toepassen, achtergrond‑ en effectstijlen bijwerken, en effectieve waarden lezen nadat overerving en overschrijvingen zijn opgelost.

## **Een Thema Inspecteren**

Het [MasterTheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/mastertheme/)‑object geeft toegang tot de eigenschappen [color_scheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/mastertheme/color_scheme/), [font_scheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/mastertheme/font_scheme/) en [format_scheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/mastertheme/format_scheme/) van het thema. Het inspecteren van deze collecties vóór wijziging is vooral nuttig wanneer een presentatie uit een externe bron komt, omdat het aantal en de inhoud van stijl‑items kunnen variëren.

Het volgende voorbeeld leest de belangrijkste themaeigenschappen en meldt hoeveel achtergrond‑, vullings‑, lijn‑ en effectstijlen er in het thema zijn opgeslagen:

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

Als een bestand meerdere masters gebruikt, ga er niet van uit dat elke dia hetzelfde effectieve thema heeft. Inspecteer de master die bij de dia hoort, en gebruik de effectieve‑thema‑werkstroom die later in dit artikel wordt getoond wanneer lay‑out‑ of dia‑overschrijvingen aanwezig kunnen zijn.

### **Effectieve Vulling‑ en Lijnstijlen Ophalen voor een Specifieke Kleur**

Om themastijlen te vergelijken zonder ze op vormen toe te passen, roep je [create_theme_effective](https://reference.aspose.com/slides/python-net/aspose.slides.theme/baseoverridethememanager/create_theme_effective/) aan op de themamanager van de dia. Gebruik het resulterende thema‑[format_scheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/ithemeeffectivedata/format_scheme/) om [get_fill_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/iformatschemeeffectivedata/get_fill_styles/) en [get_line_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/iformatschemeeffectivedata/get_line_styles/) aan te roepen.

Beide methoden gebruiken `style_color` om kleuren op te lossen die afhangen van de opgegeven waarde. Het thema kan transformaties toepassen om lichtere of donkerdere tinten te produceren. Vaste kleuren blijven ongewijzigd.

Het volgende voorbeeld vergelijkt de vulling‑ en lijnstijlen van het standaardthema van een nieuwe presentatie met rood en blauw.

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

In het standaardthema veranderen de effen vullingskleuren, kleurovergangen en lijngkleuren wanneer van rood naar blauw wordt geschakeld. De lijndiktes blijven gelijk op 0,75, 2 en 3 punten. Andere thema’s kunnen andere resultaten opleveren.

Deze methoden inspecteren effectieve themastijlen zonder het thema te wijzigen of stijlen aan vormen toe te wijzen. Lokale opmaak kan die stijlen overschrijven. Om het uiteindelijke uiterlijk van een vorm te inspecteren, zie [Shape Effective Properties](/slides/nl/python-net/shape-effective-properties/).

## **Themakleuren Wijzigen**

Thema‑bewuste vullingen, lijnen en tekst kunnen verwijzen naar een logische kleur uit de [SchemeColor](https://reference.aspose.com/slides/python-net/aspose.slides/schemecolor/)‑enumeratie. Wanneer je de overeenkomstige invoer in het [ColorScheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/colorscheme/) van het thema wijzigt, worden alle objecten die nog naar die themakleur verwijzen, opnieuw berekend op basis van de nieuwe waarde. Objecten die een directe RGB‑kleur gebruiken, worden niet beïnvloed door een themakleur‑update.

Het volgende end‑to‑end voorbeeld maakt een vorm die `ACCENT4` gebruikt, wijzigt de themakleur `accent4` naar rood, slaat de presentatie op, opent deze opnieuw en drukt de effectieve vulkleur af:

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

Omdat het rechthoekje gekoppeld blijft aan `ACCENT4`, wordt de zichtbare kleur rood nadat het thema is gewijzigd. Als je de schema‑kleur vervangt door een directe kleur op de vorm, hebben latere wijzigingen aan `accent4` geen invloed meer op die vulling.

### **Kleuren uit het Extra Palet Gebruiken**

PowerPoint genereert lichtere en donkerdere varianten van een themakleur door kleurtransformaties toe te passen. Aspose.Slides stelt deze transformaties beschikbaar via de [ColorTransformOperation](https://reference.aspose.com/slides/python-net/aspose.slides/colortransformoperation/)‑enumeratie.

![Hoofdkleuren van het thema en lichtere en donkerdere kleuren gegenereerd uit het extra palet](additional-palette-colors.png)

**1** – Hoofdkleuren van het thema.  
**2** – Lichtere en donkerdere varianten gegenereerd uit de hoofdkleuren.

Het volgende voorbeeld maakt zes rechthoeken gebaseerd op `ACCENT4`, past luminantie‑transformaties toe op vijf ervan, en slaat het resultaat op:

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

Deze varianten blijven gebaseerd op de themakleur. Indien `accent4` later verandert, worden de getransformeerde kleuren opnieuw berekend op basis van de nieuwe `accent4`‑waarde.

### **`SchemeColor`‑Waarden Naar `ColorScheme`‑Slots Mappen**

De [SchemeColor](https://reference.aspose.com/slides/python-net/aspose.slides/schemecolor/)‑enumeratie gebruikt `TEXT1`, `BACKGROUND1`, `TEXT2` en `BACKGROUND2`, terwijl [ColorScheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/colorscheme/) dezelfde themaslots exposeert als `dark1`, `light1`, `dark2` en `light2`. De mapping is vast:

* `TEXT1` = `dark1`
* `BACKGROUND1` = `light1`
* `TEXT2` = `dark2`
* `BACKGROUND2` = `light2`

Dit zijn alternatieve namen voor dezelfde themaslots; het zijn geen waarden die dynamisch van de ene vorm naar de andere worden omgezet.

## **Themalettertypen Wijzigen**

Een themalettertype‑schema bevat een hoofdlettertype‑set voor koppen en een secundaire lettertype‑set voor body‑tekst. De eigenschappen [FontScheme.major](https://reference.aspose.com/slides/python-net/aspose.slides.theme/fontscheme/major/) en [FontScheme.minor](https://reference.aspose.com/slides/python-net/aspose.slides.theme/fontscheme/minor/) exposen deze sets.

PowerPoint‑compatibele thema‑lettertype‑identifiers kunnen in tekstopmaak worden gebruikt:

* `+mn-lt` – Body‑font Latin (Minor Latin Font)
* `+mj-lt` – Kop‑font Latin (Major Latin Font)
* `+mn-ea` – Body‑font East Asian (Minor East Asian Font)
* `+mj-ea` – Kop‑font East Asian (Major East Asian Font)
* `+mn-cs` – Body‑font Complex Script (Minor Complex Script Font)
* `+mj-cs` – Kop‑font Complex Script (Major Complex Script Font)

Het volgende voorbeeld maakt één kop die het hoofd‑Latin‑themale lettertype gebruikt en één body‑regel die het secundaire Latin‑themale lettertype gebruikt. Daarna worden de themalettertypen gewijzigd en wordt het resultaat opgeslagen:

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

De kop volgt het hoofdlettertype en de body‑tekst volgt het secundaire lettertype. Tekst die een expliciete lettertype‑naam bevat in plaats van een thema‑identifier zal niet automatisch wisselen wanneer het themalettertype‑schema verandert.

De hoofd‑ en secundaire lettertypecollecties kunnen ook lettertype‑mappings bevatten voor individuele schrijfsystemen, zoals Cyrillisch, Arabisch, Japans, Georgisch en Thaana. Voor inspectie, toevoegen, vervangen of verwijderen van deze mappings, zie [Script‑Specific Theme Fonts](/slides/nl/python-net/script-specific-font-mappings/).

{{% alert color="info" title="Tip" %}}
Voor meer informatie over presentatielettertypen, zie [PowerPoint Fonts](/slides/nl/python-net/powerpoint-fonts/).
{{% /alert %}}

### **Thema‑Lettertype‑Referenties Resolven**

Bij het inspecteren van tekst kan [FontData.font_name](https://reference.aspose.com/slides/python-net/aspose.slides/fontdata/font_name/) een thema‑referentie bevatten zoals `+mn-lt` in plaats van een lettertype‑familienaam. Roep [FontData.get_font_name](https://reference.aspose.com/slides/python-net/aspose.slides/fontdata/get_font_name/) aan met de juiste [IThemeEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides.theme/ithemeeffectivedata/) om die referentie op te lossen. De prefixen `+mj` en `+mn` selecteren respectievelijk de hoofd‑ en secundaire lettertype‑sets; de suffixen `-lt`, `-ea` en `-cs` selecteren hun Latin, East Asian en Complex Script lettertypen.

Verkrijg het effectieve thema via [Slide.create_theme_effective](https://reference.aspose.com/slides/python-net/aspose.slides/slide/create_theme_effective/) op het object waarvan het thema op de te inspecteren tekst van toepassing is. Voor gewone tekst op een dia, gebruik `slide.create_theme_effective` zodat de context de geërfde thema‑ en lokale overschrijvingen van die dia omvat. Bij het inspecteren van een lay‑out of master zelf, gebruik diens eigen effectieve thema. Ga niet uit van het thema van de eerste master voor elke dia.

Het volgende voorbeeld maakt een tekstdeel dat expliciet verwijst naar het secundaire Latin‑lettertype. Het initialiseert een dia‑lettertype‑schema via [OverrideTheme.init_font_scheme_from_inherited](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/init_font_scheme_from_inherited/) en stelt de hoofd‑ en secundaire Latin‑families in op `Arial` en `Calibri`, waardoor het resultaat reproduceerbaar is zonder invoerbestand.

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

De uitvoer is `+mn-lt -> Calibri` gevolgd door `Verdana -> Verdana`. De opgeslagen referentie blijft ongewijzigd, terwijl een expliciete familienaam onveranderd wordt geretourneerd. Als het deel `+mj-lt` had gebruikt, zou dat naar `Arial` in dit thema resolveren.

Het resolven van een themareferentie identificeert de door het thema opgegeven lettertypefamilie. Het controleert niet de beschikbaarheid van het lettertype of bepaalt welk lettertype‑bestand uiteindelijk wordt gebruikt na substitutie of glyph‑fallback tijdens rendering. Zie [Font Selection Sequence](/slides/nl/python-net/font-selection-sequence/) en [Font Substitution](/slides/nl/python-net/font-substitution/) voor die afzonderlijke stappen.

## **Een Thema Kopiëren of Toepassen**

De onderstaande werkstromen lossen verschillende thema‑gerelateerde problemen op.

### **Een Extern Thema Toepassen op Dia’s die Van Een Master Afhankelijk Zijn**

Gebruik [MasterSlide.apply_external_theme_to_depending_slides](https://reference.aspose.com/slides/python-net/aspose.slides/masterslide/apply_external_theme_to_depending_slides/) wanneer je een PowerPoint‑themabestand (`.thmx`) hebt en elke dia wilt restylen die afhankelijk is van een bepaalde master. Selecteer de master uit de [Presentation.masters](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/masters/)‑collectie ([MasterSlideCollection](https://reference.aspose.com/slides/python-net/aspose.slides/masterslidecollection/)), en geef het pad naar het themabestand door aan de methode.

De methode voert de volgende stappen uit:

1. Maakt een nieuwe master‑dia op basis van de geselecteerde master.  
1. Past het externe thema toe op de nieuwe master.  
1. Wijst de nieuwe master toe aan alle dia’s die eerder afhankelijk waren van de geselecteerde master.  
1. Retourneert de nieuw gecreëerde [MasterSlide](https://reference.aspose.com/slides/python-net/aspose.slides/masterslide/).

Het volgende voorbeeld past een extern thema toe op de dia’s die afhankelijk zijn van de eerste master en slaat de presentatie op:

```python
import aspose.slides as slides

with slides.Presentation("presentation.pptx") as presentation:
    selected_master = presentation.masters[0]

    themed_master = selected_master.apply_external_theme_to_depending_slides("corporate-theme.thmx")
    print(f"Created master: {themed_master.name}")

    presentation.save("presentation-with-external-theme.pptx", slides.export.SaveFormat.PPTX)
```

Een ongeldige, corrupte of niet‑ondersteunde themabestand kan een [PptxException](https://reference.aspose.com/slides/python-net/aspose.slides/pptxexception/) of een van de aanverwante subclasses veroorzaken. Valideer paden die door gebruikers worden opgegeven, handel fouten bij bestands‑systeemtoegang af, en sla de presentatie pas op nadat het thema succesvol is toegepast.

Alleen de dia’s die afhankelijk waren van de geselecteerde master worden opnieuw toegewezen. Dia’s die gekoppeld zijn aan andere masters behouden hun bestaande masters en thema’s. Thema‑bewuste kleuren, lettertypen, vullingen, lijnen, achtergronden en effecten worden opgelost ten opzichte van het externe thema. Direct toegewezen kleuren, lettertypen, vullingen en andere expliciete opmaak kunnen ongewijzigd blijven. Lay‑out‑ en dia‑overschrijvingen kunnen ook voorrang krijgen boven waarden die van de nieuwe master zijn geërfd.

Het thema kan lettertypen refereren die niet beschikbaar zijn in de runtime‑omgeving. Installeer de benodigde lettertypen, bied ze aan via [custom font sources](/slides/nl/python-net/custom-font/), of configureer [font substitution](/slides/nl/python-net/font-substitution/).

Dit is een directe master‑niveau werkstroom: de methode accepteert een pad naar een `.thmx`‑bestand en vereist geen handmatige creatie van dia‑ of lay‑out‑thema‑overschrijvingen.

### **Verschillende Externe Thema’s Toepassen in een Multi‑Master Presentatie**

Wanneer de relevante master niet vooraf bekend is, haal je deze op via een representatieve dia met [Slide.layout_slide](https://reference.aspose.com/slides/python-net/aspose.slides/slide/layout_slide/) en [LayoutSlide.master_slide](https://reference.aspose.com/slides/python-net/aspose.slides/layoutslide/master_slide/). Sla de oorspronkelijke master‑referenties op voordat je thema’s toepast, omdat elke aanroep een extra master in de presentatie creëert.

Het volgende voorbeeld gebruikt dia’s uit twee secties om hun masters te lokaliseren en past een verschillend extern thema toe op elke groep:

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

De eerste aanroep beïnvloedt alleen dia’s die afhankelijk waren van `first_group_master`, en de tweede aanroep beïnvloedt alleen dia’s die afhankelijk waren van `second_group_master`. Dia’s die bij een andere master horen, worden niet restyled.

### **Een Bron‑Thema Behouden bij Het Verplaatsen van Dia’s**

Wil je een dia naar een andere presentatie verplaatsen en het oorspronkelijke ontwerp behouden, kloon dan de bron‑master in de doeldocument met [MasterSlideCollection.add_clone](https://reference.aspose.com/slides/python-net/aspose.slides/masterslidecollection/add_clone/), en kloon daarna de dia met [SlideCollection.add_clone](https://reference.aspose.com/slides/python-net/aspose.slides/slidecollection/add_clone/) en de gekloonde master. Hierdoor worden de master, de lay‑outs en het bijbehorende thema samen verplaatst.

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

Dit is de aanbevolen werkstroom wanneer de bron‑dia er in de bestemming exact hetzelfde moet uitzien. Het simpelweg klonen van inhoud naar een niet‑gerelateerde doeldoc‑master kan thema‑gedreven kleuren, lettertypen, achtergronden en effecten wijzigen.

### **Thema‑Waarden Toepassen op een Bestaande Dia**

Moet de doel‑dia op zijn huidige master en lay‑out blijven, initialiseert dan een dia‑niveau overschrijving vanuit het bron‑thema. De methoden [OverrideTheme.init_color_scheme_from](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/init_color_scheme_from/), [OverrideTheme.init_font_scheme_from](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/init_font_scheme_from/) en [OverrideTheme.init_format_scheme_from](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/init_format_scheme_from/) kopiëren de drie hoofdthema‑componenten naar de overschrijving.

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

Dit wijzigt het thema dat door die dia wordt gebruikt zonder het thema dat door andere dia’s wordt geërfd te veranderen. Om de lokale overschrijving te verwijderen en terug te keren naar de geërfde waarden, roep je [OverrideTheme.clear](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/clear/) aan.

### **Een Thema‑Overschrijving Toepassen op een Lay‑out**

Een lay‑out‑niveau overschrijving heeft effect op dia’s die die lay‑out gebruiken, tenzij een specifieke dia zijn eigen overschrijving heeft. Dezelfde initialisatiemethodes kunnen worden gebruikt via de lay‑out‑[LayoutSlideThemeManager](https://reference.aspose.com/slides/python-net/aspose.slides.theme/layoutslidethememanager/):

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

Gebruik een master‑ of presentatieniveau thema wanneer veel lay‑outs en dia’s hetzelfde basisonderwerp moeten delen, een lay‑out‑overschrijving wanneer één lay‑outfamilie een andere styling nodig heeft, en een dia‑overschrijving alleen voor echte uitzonderingen. Overmatige dia‑niveau overschrijvingen maken latere globale thema‑wijzigingen moeilijker voorspelbaar.

## **Thema‑Achtergrondstijlen Bijwerken**

De achtergrond‑vullingen van het thema worden opgeslagen in [FormatScheme.background_fill_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/formatscheme/background_fill_styles/). PowerPoint kan in de UI meer achtergrondkeuzes tonen dan het aantal feitelijk opgeslagen vullingsdefinities in deze collectie, omdat de UI thema‑vullingen kan combineren met themakleuren en andere stijl‑referenties.

![PowerPoint‑achtergrondstijlgalerij voor een presentatiethema](presentation-design_8.png)

Bekijk vóór het gebruiken van een achtergrondstijl de opgeslagen collectie en de huidige [Background.style_index](https://reference.aspose.com/slides/python-net/aspose.slides/background/style_index/). `style_index` gebruikt `0` voor geen themavulling; positieve waarden zijn thematische achtergrond‑stijloverwijzingen. Dit verschilt van het indexeren van een Python‑collectie, waar `[0]` het eerste opgeslagen item betekent. Ga niet ervan uit dat elke presentatie evenveel achtergrond‑vullingsstijlen bevat.

Het volgende voorbeeld meldt het aantal beschikbare achtergrond‑vullingen, kent een thematische achtergrond‑referentie toe aan de eerste master, en slaat de presentatie op:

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

Het zichtbare resultaat hangt af van de themainvoer waar de master naar verwijst en van eventuele achtergrond‑overschrijvingen op lay‑out‑ of dia‑niveau. Als een dia zijn eigen achtergrond gebruikt, kan het wijzigen van alleen de master‑achtergrond die dia onveranderd laten. Gebruik [Background.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/background/get_effective/) wanneer je de definitieve achtergrond na overerving moet weten.

{{% alert color="warning" title="Warning" %}}
Beschouw `style_index` niet als een nul‑gebaseerde collectie‑index. Vermijd bovendien het hard‑coderen van een stijlnummer uit één bestand en veronderstel dat het dezelfde weergave heeft in een ander bestand; themastijl‑definities zijn presentatiespecifiek.
{{% /alert %}}

{{% alert color="info" title="Tip" %}}
Voor directe achtergrond‑formattering en achtergrond‑overerving, zie [Presentation Background](/slides/nl/python-net/presentation-background/).
{{% /alert %}}

## **Thema‑Effecten Bijwerken**

Een thema‑format‑schema bevat aparte collecties voor [FormatScheme.fill_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/formatscheme/fill_styles/), [FormatScheme.line_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/formatscheme/line_styles/) en [FormatScheme.effect_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/formatscheme/effect_styles/). Veel kantoor‑thema’s bevatten drie hoofdstijl‑items die visueel overeenkomen met subtiele, matige en intense opmaak, maar code moet elke collectie inspecteren in plaats van een vast aantal aan te nemen.

![Subtiele, matige en intense themaeffecten toegepast op dezelfde vorm](presentation-design_10.png)

Wanneer je in Python toegang krijgt tot deze collecties, is de collectie‑index nul‑gebaseerd: `[0]` is de eerste opgeslagen stijl en `[2]` de derde. Een vorm‑stijl‑referentie‑index is een apart concept, blootgelegd via [ShapeStyle](https://reference.aspose.com/slides/python-net/aspose.slides/shapestyle/). Het wijzigen van een themastijl beïnvloedt vormen die die thema‑stijl refereren; vormen met directe opmaak kunnen ongewijzigd blijven.

Het volgende voorbeeld controleert of de vereiste stijl‑items bestaan, wijzigt de eerste lijnstijl, wijzigt de derde vullingsstijl, activeert een buitenste schaduw in de derde effectstijl, en slaat het resultaat op:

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

Voor vormen die deze slots refereren, wordt de eerste themalijnstijl rood, de derde themavullingsstijl een effen bosgroen, en krijgt de derde effectstijl een buitenste schaduw met een afstand van 10 punten. Het exacte visuele resultaat blijft afhangen van welke stijl‑slots elke vorm referereert en of directe opmaak de themastijl overschrijft.

![Thema‑effectstijlen na het wijzigen van lijn‑, vullings‑ en schaduwinstellingen](presentation-design_11.png)

## **Vul- en Lijnstijlen van een Thema voor een Vorm Selecteren**

Een vorm kan zijn vulling en omtrek onafhankelijk selecteren via [ShapeStyle.fill_style_index](https://reference.aspose.com/slides/python-net/aspose.slides/shapestyle/fill_style_index/) en [ShapeStyle.line_style_index](https://reference.aspose.com/slides/python-net/aspose.slides/shapestyle/line_style_index/). Voor beide eigenschappen selecteert index `1` het eerste item in de bijbehorende themacollectie (`fill_styles[0]` of `line_styles[0]`), en index `2` selecteert het tweede item.

Het volgende voorbeeld definieert twee vullingen (goud en hemelsblauw) en twee omtrekken (donkerblauw van 6 pt en donkerrood van 12 pt) in het standaardthema van een nieuwe presentatie. Het slaat de dia op drie momenten op zodat je de resultaten in PowerPoint kunt vergelijken.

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

| Beginselen | Rechteromtrek wijzigen | Eerste themavulling bewerken |
|:---:|:---:|:---:|
| ![Gouden en hemelsblauwe rechthoeken met bijpassende dunne donkerblauwe omtrek](theme-style-initial.png) | ![De hemelsblauwe rechthoek heeft nu een dikke donkerrode omtrek](theme-style-line-changed.png) | ![De linker rechthoek is nu groen en beide omtrekken blijven ongewijzigd](theme-style-fill-changed.png) |

Het selecteren van een andere lijnstijl verandert alleen de omtrek van de rechthoek rechts. Het bewerken van de eerste themavulling werkt elke vorm bij die deze stijl gebruikt. Hier wordt alleen de linkersch uiving groen.

Op een bestaande vorm kan een lokale vullingskleur, lijnkleur of lijndikte dat deel van de themastijl overschrijven. Als het wijzigen van een stijl‑index geen zichtbaar effect heeft, controleer dan de [direct formatting](/slides/nl/python-net/shape-formatting/).

## **Bepalen of een Effectieve Effen Vulling een Themabasis Kleur Gebruikt**

Een vulling kan direct op een object worden opgeslagen of geërfd worden van een alinea, lay‑out, master, themastijl of een ander opmaak‑niveau. Roep [FillFormat.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/fillformat/get_effective/) aan om die hiërarchie om te zetten in een onveranderlijk [IFillFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ifillformateffectivedata/). Controleer eerst [IFillFormatEffectiveData.fill_type](https://reference.aspose.com/slides/python-net/aspose.slides/ifillformateffectivedata/fill_type/). Alleen wanneer dit `FillType.SOLID` is, moet je de effen‑vulling‑eigenschappen lezen.

Voor een effen vulling retourneert [IFillFormatEffectiveData.solid_fill_color](https://reference.aspose.com/slides/python-net/aspose.slides/ifillformateffectivedata/solid_fill_color/) de uiteindelijke RGB‑waarde na overerving, themazoek en kleurtransformaties. [IFillFormatEffectiveData.solid_fill_scheme_color](https://reference.aspose.com/slides/python-net/aspose.slides/ifillformateffectivedata/solid_fill_scheme_color/) geeft de corresponderende logische [SchemeColor](https://reference.aspose.com/slides/python-net/aspose.slides/schemecolor/)‑slot terug, zoals `TEXT1` of `ACCENT6`. Een waarde van `SchemeColor.NOT_DEFINED` betekent dat de effectieve effen vulling niet op een schemakleur is gebaseerd. In een werkstroom waarin vullingen ofwel themakleuren ofwel directe RGB‑kleuren zijn, identificeert deze waarde een directe RGB‑vulling.

Gebruik niet alleen de lokale [ColorFormat.scheme_color](https://reference.aspose.com/slides/python-net/aspose.slides/colorformat/scheme_color/)‑waarde om een vulling te classificeren. Een tekstgedeelte kan bijvoorbeeld geen lokaal gedefinieerde schemakleur hebben, waardoor de lokale waarde `NOT_DEFINED` is, terwijl de effectieve vulling een themakleur erft en oplost naar `TEXT1` of `ACCENT6`. Omgekeerd vertelt `solid_fill_scheme_color` je welke logische themaslot de effectieve kleur heeft voortgebracht, maar niet van welk niveau (object, alinea, lay‑out, master, …) deze is afkomstig.

Het volgende voorbeeld laadt een presentatie, controleert zowel vorm‑vullingen als tekstgedeelte‑vullingen, print elke uiteindelijke RGB‑waarde en de bijbehorende schemakleur, en markeert effen vullingen die geen themakleur‑wijzigingen volgen:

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

De tak `NOT_DEFINED` levert een audit‑lijst van effen vullingen die niet reageren op wijzigingen in themakleur‑slots. Beoordeel die objecten wanneer een presentatie een nieuw merkkleurenpalet moet volgen. De gerapporteerde RGB‑waarde toont nog steeds het huidige uiterlijk, terwijl de schemakeuze aangeeft of dat uiterlijk verbonden is met het thema.

Effectieve‑format‑objecten zijn momentopnames. Na het wijzigen van het presentatiethema, een thema‑overschrijving, of enige geërfde opmaak, roep je opnieuw `get_effective` aan en lees je een nieuw `IFillFormatEffectiveData`‑object voordat je kleuren vergelijkt of rapporteert.

## **Effectieve Thema‑Waarden Lezen**

Ruwe thema‑objecten vertellen je wat er op een bepaald niveau is gedefinieerd. Effectieve waarden laten zien wat een dia of vorm daadwerkelijk gebruikt na overerving en lokale overschrijvingen. Voor een dia roep je [BaseOverrideThemeManager.create_theme_effective](https://reference.aspose.com/slides/python-net/aspose.slides.theme/baseoverridethememanager/create_theme_effective/) aan. Voor een achtergrond gebruik je [Background.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/background/get_effective/), en voor een vulling [FillFormat.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/fillformat/get_effective/).

Het volgende voorbeeld leest het effectieve thema, de achtergrond en de eerste vorm‑vulling van een dia:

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

Gebruik effectieve data voor diagnostiek, validatie en vergelijkingen. Als je alleen [Presentation.master_theme](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/master_theme/) inspecteert, kun je een master‑, lay‑out‑, dia‑ of vorm‑overschrijving missen die het uiteindelijke uiterlijk wijzigt.

## **FAQ**

**Heeft het toepassen van een extern thema effect op elke dia in de presentatie?**

Nee. [MasterSlide.apply_external_theme_to_depending_slides](https://reference.aspose.com/slides/python-net/aspose.slides/masterslide/apply_external_theme_to_depending_slides/) wijzigt alleen de dia’s die afhankelijk zijn van de geselecteerde master. Dia’s die andere masters gebruiken behouden hun bestaande thema’s.

**Kan ik een thema op één enkele dia toepassen zonder de master te wijzigen?**

Ja. Gebruik de [SlideThemeManager](https://reference.aspose.com/slides/python-net/aspose.slides.theme/slidethememanager/) van de dia en initialise­er zijn overschrijvingsthema. De wijziging blijft lokaal voor die dia; andere dia’s blijven hun bestaande thema’s erven.

**Wat is de veiligste manier om een thema van de ene presentatie naar de andere over te dragen?**

Wanneer je een dia verplaatst en de oorspronkelijke weergave wilt behouden, kloon dan de bron‑master in de bestemming en kloon de dia met die master via [MasterSlideCollection.add_clone](https://reference.aspose.com/slides/python-net/aspose.slides/masterslidecollection/add_clone/) en [SlideCollection.add_clone](https://reference.aspose.com/slides/python-net/aspose.slides/slidecollection/add_clone/). Dit houdt de master, lay‑outs en thema samen.

**Hoe kan ik de effectieve waarden zien na overerving en overschrijvingen?**

Gebruik [BaseOverrideThemeManager.create_theme_effective](https://reference.aspose.com/slides/python-net/aspose.slides.theme/baseoverridethememanager/create_theme_effective/) voor een dia‑ of lay‑out‑thema en de overeenkomstige *effective‑data*‑methoden voor format‑objecten zoals [Background.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/background/get_effective/) en [FillFormat.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/fillformat/get_effective/). Deze API’s retourneren de opgeloste waarden na overerving en overschrijvingen.