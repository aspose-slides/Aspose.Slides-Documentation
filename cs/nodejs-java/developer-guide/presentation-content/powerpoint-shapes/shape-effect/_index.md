---
title: Použití efektů tvarů v prezentacích pomocí JavaScriptu
linktitle: Efekt tvaru
type: docs
weight: 30
url: /cs/nodejs-java/shape-effect/
keywords:
- efekt tvaru
- efekt stínu
- efekt odrazu
- efekt záře
- efekt měkkých okrajů
- formát efektu
- PowerPoint
- prezentace
- Node.js
- JavaScript
- Aspose.Slides
description: "Transformujte své soubory PPT a PPTX pomocí pokročilých efektů tvarů v JavaScriptu a Aspose.Slides pro Node.js—vytvořte působivé, profesionální snímky během několika vteřin."
---
## **Úvod**

Zatímco efekty v PowerPointu lze použít k zvýraznění objektu, liší se od [výplní](/slides/cs/nodejs-java/shape-formatting/#gradient-fill) nebo obrysů. Pomocí efektů v PowerPointu můžete vytvořit přesvědčivé odrazy na objektu, rozšířit jeho záři atd.

![Efekt objektu](shape-effect.png)

PowerPoint poskytuje šest efektů, které lze použít na objekty. Můžete aplikovat jeden nebo více efektů na objekt.

Některé kombinace efektů vypadají lépe než jiné. Z tohoto důvodu PowerPoint nabízí možnosti pod **Preset**. Předvolby jsou kombinace dvou nebo více efektů, o nichž je známo, že vypadají dobře. Tímto způsobem, výběrem předvolby, nebudete muset ztrácet čas testováním nebo kombinováním různých efektů, abyste našli vhodnou kombinaci.

Aspose.Slides poskytuje vlastnosti a metody ve třídě [EffectFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/), které umožňují použít stejné efekty na objekty v prezentacích PowerPoint.

## **Použití efektu stínu**

Aspose.Slides for Node.js via Java podporuje vnější a vnitřní stíny pro objekty. Můžete přizpůsobit jejich barvu, směr, vzdálenost a poloměr rozostření, aby odpovídaly designu vaší prezentace.

### **Použití vnějšího stínu**

Použijte vnější stín, aby karta nebo panel vynikly na pozadí snímku. Stín přesahuje okraje objektu a vytváří dojem, že je objekt zvednut nad snímek. Nastavte barvu, směr, vzdálenost a poloměr rozostření tak, aby odpovídaly osvětlení a stylu vaší šablony.

Tento JavaScriptový kód ukazuje, jak aplikovat [vnější efekt stínu](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#getOuterShadowEffect) na obdélník:

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableOuterShadowEffect();
    const color = java.newInstanceSync("java.awt.Color", 169, 169, 169);
    shape.getEffectFormat().getOuterShadowEffect().getShadowColor().setColor(color);
    shape.getEffectFormat().getOuterShadowEffect().setDistance(10);
    shape.getEffectFormat().getOuterShadowEffect().setDirection(45);

    presentation.save("shadow_effect.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![Efekt stínu](shadow_effect.png)

#### **Řízení směru stínu při otáčení objektu**

Ve výchozím nastavení se vnější stín otáčí spolu s objektem. Chcete‑li, aby objekty s různými natočeními osvětlené ze stejného směru, zavolejte [setRotateShadowWithShape](https://reference.aspose.com/slides/nodejs-java/aspose.slides/outershadow/#setRotateShadowWithShape) s `false` a použijte [setDirection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/outershadow/#setDirection) k nastavení stejného směru stínů.

Příklad vytvoří dvě modré šipky s šedými stíny posunutými o 42 bodů doprava (0°). Potom duplikuje snímek a otočí obě šipky o 90° po směru hodinových ručiček.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const before = presentation.getSlides().get_Item(0);
    
    const left = before.getShapes().addAutoShape(aspose.slides.ShapeType.RightArrow, 55, 130, 110, 60);
    left.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    const fillColor = java.newInstanceSync("java.awt.Color", 70, 130, 180);
    left.getFillFormat().getSolidFillColor().setColor(fillColor);
    left.getLineFormat().getFillFormat().setFillType(java.newByte(aspose.slides.FillType.NoFill));

    left.getEffectFormat().enableOuterShadowEffect();
    const shadow = left.getEffectFormat().getOuterShadowEffect();
    const shadowColor = java.getStaticFieldValue("java.awt.Color", "GRAY");
    shadow.getShadowColor().setColor(shadowColor);
    shadow.setDirection(0);
    shadow.setDistance(42);
    shadow.setBlurRadius(0);
    shadow.setRotateShadowWithShape(true);

    const right = before.getShapes().addClone(left);
    right.setX(395);
    right.getEffectFormat().getOuterShadowEffect().setRotateShadowWithShape(false);

    const after = presentation.getSlides().addClone(before);
    const arrows = after.getShapes();
    for (let i = 0; i < arrows.size(); i++) {
        arrows.get_Item(i).setRotation(90);
    }

    presentation.save("arrow_shadows.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Na druhém snímku vrhá levá šipka svůj stín dolů, zatímco pravá šipka stále vrhá stín doprava. Nastavený směr zůstává 0° pro oba stíny.

![Vykreslení PowerPointu před a po otočení o 90°. Oba stíny začínají vpravo. Po otočení se stín posune pod levou šipku a zůstane vpravo od pravé šipky.](arrow-shadow-rotation.png)

### **Použití vnitřního stínu**

Při reprodukci vizuálního stylu šablony použijte vnitřní stín, aby karta nebo panel měly zapuštěný vzhled. Vnější stín se rozprostírá mimo objekt a způsobuje, že vypadá povýšeně, zatímco vnitřní stín stínuje vnitřek jeho okrajů.

Zavolejte [enableInnerShadowEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#enableInnerShadowEffect), poté nakonfigurujte stín vrácený metodou [getInnerShadowEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#getInnerShadowEffect). Větší hodnoty poloměru rozostření produkují měkčí hrany.

Tento JavaScriptový příklad vytvoří světle modrou kartu s tmavě šedým vnitřním stínem a uloží ji jako soubor PPTX. Směr stínu je 225 stupňů, vzdálenost 7 bodů a poloměr rozostření 6 bodů:

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 20, 20, 200, 100);
    shape.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    const fillColor = java.newInstanceSync("java.awt.Color", 173, 216, 230);
    shape.getFillFormat().getSolidFillColor().setColor(fillColor);
    shape.getLineFormat().getFillFormat().setFillType(java.newByte(aspose.slides.FillType.NoFill));

    shape.getEffectFormat().enableInnerShadowEffect();
    const shadow = shape.getEffectFormat().getInnerShadowEffect();
    const color = java.newInstanceSync("java.awt.Color", 105, 105, 105);
    shadow.getShadowColor().setColor(color);
    shadow.setDirection(225);
    shadow.setDistance(7);
    shadow.setBlurRadius(6);

    presentation.save("inner_shadow_effect.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![Světle modrý obdélník s vnitřním stínem](inner_shadow_effect.png)

Pro odstranění vnitřního stínu zavolejte [disableInnerShadowEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#disableInnerShadowEffect) na formátu efektu objektu.

### **Použití, změna a odebrání přednastaveného stínu**

Zavolejte [enablePresetShadowEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#enablePresetShadowEffect) a použijte [setPreset](https://reference.aspose.com/slides/nodejs-java/aspose.slides/presetshadow/#setPreset) k výběru [PresetShadowType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/presetshadowtype/). Pro změnu stylu změňte předvolbu na stejném objektu. Zavolejte [disablePresetShadowEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#disablePresetShadowEffect) pro odebrání stínu při zachování výplně a obrysu.

Tento příklad ukazuje čtyři fáze vedle sebe na jednom snímku. Oba stíny jsou posunuty o 10 bodů. Směr 225° umisťuje první stín nad a vlevo od obdélníku, a 45° umisťuje druhý pod a vpravo.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    presentation.getSlideSize().setSize(800, 120, aspose.slides.SlideSizeScaleType.DoNotScale);
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const shape = shapes.addAutoShape(aspose.slides.ShapeType.Rectangle, 15, 30, 170, 60);
    shape.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    const fillColor = java.newInstanceSync("java.awt.Color", 70, 130, 180);
    shape.getFillFormat().getSolidFillColor().setColor(fillColor);
    shape.getLineFormat().getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    const lineColor = java.newInstanceSync("java.awt.Color", 0, 0, 139);
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(lineColor);
    shape.getTextFrame().setText("No shadow");
    shape.getTextFrame().getParagraphs().get_Item(0).getParagraphFormat().getDefaultPortionFormat().setFontHeight(14);
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shape.getEffectFormat().enablePresetShadowEffect();
    const shadow = shape.getEffectFormat().getPresetShadowEffect();
    shadow.setPreset(aspose.slides.PresetShadowType.TopLeftDropShadow);
    shadow.setDistance(10);
    shadow.setDirection(225);
    shape.getTextFrame().setText("TopLeftDropShadow");
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shadow.setPreset(aspose.slides.PresetShadowType.BottomRightDropShadow);
    shadow.setDirection(45);
    shape.getTextFrame().setText("BottomRightDropShadow");
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shape.getEffectFormat().disablePresetShadowEffect();
    shape.getTextFrame().setText("No shadow");

    presentation.save("preset_shadows.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

| Původní | První předvolba | Druhá předvolba | Po odstranění |
| :---: | :---: | :---: | :---: |
| ![Bez stínu](preset_shadow_original.png) | ![TopLeftDropShadow](preset_shadow_top_left.png) | ![BottomRightDropShadow](preset_shadow_bottom_right.png) | ![Bez stínu po odstranění](preset_shadow_removed.png) |

## **Použití efektu odrazu**

Chcete‑li aplikovat efekt odrazu v Aspose.Slides for Node.js via Java, můžete přidat zrcadlový odraz k objektům a upravit parametry jako vzdálenost, průhlednost a velikost. Tento efekt zvyšuje estetiku vašich prezentací tím, že objektům dodává uhlazený a sofistikovaný vzhled. Je snadno implementovatelný pomocí jednoduchého kódu, což umožňuje rychlé použití napříč více elementy pro jednotný design.

Tento JavaScriptový kód ukazuje, jak aplikovat [efekt odrazu](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#getReflectionEffect) na objekt:

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableReflectionEffect();
    shape.getEffectFormat().getReflectionEffect().setRectangleAlign(java.newByte(aspose.slides.RectangleAlignment.Bottom));
    shape.getEffectFormat().getReflectionEffect().setDirection(90);
    shape.getEffectFormat().getReflectionEffect().setDistance(40);
    shape.getEffectFormat().getReflectionEffect().setBlurRadius(2);

    presentation.save("reflection_effect.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![Efekt odrazu](reflection_effect.png)

### **Řízení útlumu odrazu**

[setStartPosAlpha](https://reference.aspose.com/slides/nodejs-java/aspose.slides/reflection/#setStartPosAlpha) a [setEndPosAlpha](https://reference.aspose.com/slides/nodejs-java/aspose.slides/reflection/#setEndPosAlpha) určují **kde** útlum začíná a končí, jako procenta vzdálenosti podél gradientu. [setStartReflectionOpacity](https://reference.aspose.com/slides/nodejs-java/aspose.slides/reflection/#setStartReflectionOpacity) a [setEndReflectionOpacity](https://reference.aspose.com/slides/nodejs-java/aspose.slides/reflection/#setEndReflectionOpacity) určují **jak neprůhledný** odraz je na těchto pozicích. Například při pozicích 0 % a 50 % a neprůhlednostech 80 % a 0 % odraz začne s 80 % neprůhledností a v polovině gradientu se stane plně průhledným.

[setDirection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/reflection/#setDirection) nastavuje úhel, pod kterým je odraz posunut od objektu. [setFadeDirection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/reflection/#setFadeDirection) nastavuje úhel, podél kterého se mění neprůhlednost. Příklad umísťuje všech pět odrazů pod jejich obdélníky a zachovává stejnou měřítko, vzdálenost a rozostření.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    presentation.getSlideSize().setSize(720, 200, aspose.slides.SlideSizeScaleType.DoNotScale);
    const slide = presentation.getSlides().get_Item(0);

    // Počáteční pozice (%), koncová pozice (%), počáteční neprůhlednost (%), koncová neprůhlednost (%), úhel útlumu (stupně).
    const settings = [
        [0, 100, 80, 0, 90],
        [50, 100, 80, 0, 90],
        [0, 50, 80, 0, 90],
        [0, 100, 50, 25, 90],
        [0, 100, 80, 0, 0]
    ];

    for (let i = 0; i < settings.length; i++) {
        const fade = settings[i];
        const x = 16 + 144 * i;

        const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, x, 48, 112, 62);
        shape.getEffectFormat().enableReflectionEffect();
        const reflection = shape.getEffectFormat().getReflectionEffect();
        reflection.setRectangleAlign(java.newByte(aspose.slides.RectangleAlignment.Bottom));
        reflection.setDirection(90);
        reflection.setDistance(6);
        reflection.setScaleHorizontal(100);
        reflection.setScaleVertical(-100);
        reflection.setBlurRadius(0);
        reflection.setStartPosAlpha(fade[0]);
        reflection.setEndPosAlpha(fade[1]);
        reflection.setStartReflectionOpacity(fade[2]);
        reflection.setEndReflectionOpacity(fade[3]);
        reflection.setFadeDirection(fade[4]);
    }

    presentation.save("reflection_fade.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![Pět označených obdélníků v řadě. První čtyři odrazy slábnou dolů a poslední slábne doprava.](reflection_fade.png)

Ilustrace ukazuje pět nastavení zleva doprava.

- **Základní.** Neprůhlednost klesá z 80 % na 0 % po celou výšku odrazu.
- **Pozdější začátek.** Horní polovina zůstává na 80 % neprůhlednosti. Útlum začíná v polovině.
- **Bržší konec.** Odraz dosáhne 0 % neprůhlednosti v polovině výšky, zbytek je průhledný.
- **Různé neprůhlednosti.** Útlum pokrývá plnou výšku, začíná na 50 % neprůhlednosti a končí na 25 %, takže spodní okraj zůstává viditelný.
- **Horizontální útlum.** Porovnejte poslední obdélník se základním vlevo. Oba odrazy jsou posunuty dolů pod úhlem 90 °. Změna úhlu útlumu z 90 ° na 0 ° otočí gradient doprava.

## **Použití efektu záře**

Chcete‑li aplikovat efekt záře na objekt v Aspose.Slides for Node.js via Java, můžete přidat měkkou, zářivou aureolu kolem objektů a upravit vlastnosti jako barvu a velikost. Tento efekt pomáhá objektům vyniknout a přidává atraktivní, poutavý vizuální prvek do vaší prezentace. Je snadno implementovatelný s minimálním kódem, což zlepšuje celkový vzhled vašich snímků.

Tento JavaScriptový kód ukazuje, jak aplikovat [efekt záře](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#getGlowEffect) na objekt:

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableGlowEffect();
    const color = java.getStaticFieldValue("java.awt.Color", "MAGENTA");
    shape.getEffectFormat().getGlowEffect().getColor().setColor(color);
    shape.getEffectFormat().getGlowEffect().setRadius(15);

    presentation.save("glow_effect.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![Efekt záře](glow_effect.png)

## **Použití efektu měkkých okrajů**

Chcete‑li aplikovat efekt měkkých okrajů v Aspose.Slides for Node.js via Java, můžete vytvořit hladký, rozostřený přechod kolem okrajů objektu. Tento efekt přidává jemnější a rafinovanější vzhled, ideální pro návrhy, které vyžadují jemný, měkčí vzhled. Parametry jako poloměr lze snadno upravit pro dosažení požadovaného efektu na různých objektech vaší prezentace.

Tento JavaScriptový kód ukazuje, jak aplikovat [efekt měkkých okrajů](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#getSoftEdgeEffect) na objekt:

```javascript
const aspose = { slides: require("aspose.slides.via.java") };

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.RoundCornerRectangle, 20, 20, 200, 150);
    shape.getEffectFormat().enableSoftEdgeEffect();
    shape.getEffectFormat().getSoftEdgeEffect().setRadius(8);

    presentation.save("soft_edges_effect.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![Efekt měkkých okrajů](soft_edges_effect.png)

## **Použití efektu rozostření**

Použijte rozostření objektu k změkčení výplně a obrysu objektu při zachování možnosti editace objektu. Zavolejte [setBlurEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#setBlurEffect) na formátu efektu objektu. Poloměr se měří v bodech (1/72 palce): použijte nezápornou hodnotu, přičemž vyšší hodnoty produkují silnější rozostření. Poloměr nula ponechává vzhled beze změny.

Nastavení [getGrow](https://reference.aspose.com/slides/nodejs-java/aspose.slides/blur/#getGrow) řídí viditelné hranice efektu. S `false` je rozostření oříznuto na původní namalované hranice, včetně obrysu. S `true` může rozostření přesáhnout tyto hranice. Žádné nastavení nemění pozici ani rozměry objektu.

Níže uvedené srovnání používá stejnou výplň, obrys a rozměry objektu ve všech příkladech. Horní řada používá `grow = false`; dolní řada používá `grow = true`.

![Původní obdélník porovnán s rozostřením 5 a 15 bodů, s vypnutým a zapnutým růstem](shape_blur_comparison.png)

Tento JavaScriptový příklad vytvoří oranžový obdélník s tmavě modrým obrysem, aplikuje rozostření 5 bodů a poté jej aktualizuje na rozostření 15 bodů voláním [setBlurEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#setBlurEffect) znovu. Uloží oba rozostřené stavy, poté zavolá [disableBlurEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#disableBlurEffect) a uloží objekt bez rozostření.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 80, 160, 100);
    shape.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    const fillColor = java.newInstanceSync("java.awt.Color", 255, 165, 0);
    shape.getFillFormat().getSolidFillColor().setColor(fillColor);
    shape.getLineFormat().getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    const lineColor = java.newInstanceSync("java.awt.Color", 0, 0, 139);
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(lineColor);
    shape.getLineFormat().setWidth(8);

    shape.getEffectFormat().setBlurEffect(5, false);
    presentation.save("shape_blur_5.pptx", aspose.slides.SaveFormat.Pptx);

    shape.getEffectFormat().setBlurEffect(15, true);
    presentation.save("shape_blur_15.pptx", aspose.slides.SaveFormat.Pptx);

    shape.getEffectFormat().disableBlurEffect();
    presentation.save("shape_blur_removed.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Rozostření objektu ovlivňuje výplň i obrys společně. Efekt měkkých okrajů mění hrany objektu, zatímco rozostření stínu mění pouze stín. Efekty transformace obrázku působí na obsah obrázku; tento příklad aplikuje rozostření přímo na formát efektu objektu bez převodu objektu na obrázek.

## **Použití překrytí výplní**

Metoda [getFillFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getFillFormat) objektu vrací jeho základní nastavení výplně. Zavolejte [enableFillOverlayEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#enableFillOverlayEffect) pro přidání druhé výplně. Použijte [getFillFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/filloverlay/#getFillFormat) na překrytí vrácené metodou [getFillOverlayEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#getFillOverlayEffect) pro nastavení barvy překrytí. Jeho metoda [setBlend](https://reference.aspose.com/slides/nodejs-java/aspose.slides/filloverlay/#setBlend) přijímá hodnotu [FillBlendMode](https://reference.aspose.com/slides/nodejs-java/aspose.slides/fillblendmode/), která určuje, jak se dvě výplně kombinují.

Příklad zachovává původní modrý obdélník pro srovnání. Na kopii aplikuje pevné překrytí korálovou barvou, poté na další kopii změní pouze režim prolnutí. Na poslední kopii [disableFillOverlayEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#disableFillOverlayEffect) odstraní překrytí a odhalí základní výplň.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const original = shapes.addAutoShape(aspose.slides.ShapeType.Rectangle, 10, 15, 140, 90);
    original.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    const baseColor = java.newInstanceSync("java.awt.Color", 80, 140, 200);
    original.getFillFormat().getSolidFillColor().setColor(baseColor);
    original.getLineFormat().getFillFormat().setFillType(java.newByte(aspose.slides.FillType.NoFill));

    const multiply = shapes.addClone(original);
    multiply.setX(170);
    multiply.getEffectFormat().enableFillOverlayEffect();
    const overlay = multiply.getEffectFormat().getFillOverlayEffect();
    overlay.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    const overlayColor = java.newInstanceSync("java.awt.Color", 200, 100, 80);
    overlay.getFillFormat().getSolidFillColor().setColor(overlayColor);
    overlay.setBlend(aspose.slides.FillBlendMode.Multiply);

    const screen = shapes.addClone(multiply);
    screen.setX(330);
    screen.getEffectFormat().getFillOverlayEffect().setBlend(aspose.slides.FillBlendMode.Screen);

    const removed = shapes.addClone(multiply);
    removed.setX(490);
    removed.getEffectFormat().disableFillOverlayEffect();

    presentation.save("fill_overlay.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

V PowerPointu `Multiply` ztmaví modrý obdélník a `Screen` jej zesvětluje. Po odstranění překrytí poslední obdélník odpovídá původnímu.

![Čtyři obdélníky v PowerPointu, zleva doprava: původní modrý, ztmavený pomocí Multiply, zesvětlený pomocí Screen a opět modrý po odstranění překrytí](fill_overlay_comparison.png)

## **Často kladené otázky**

**Mohu aplikovat více efektů na stejný objekt?**

Ano, můžete kombinovat různé efekty, jako jsou stín, odraz a záře, na jednom objektu a vytvořit tak dynamičtější vzhled.

**Na jaké objekty mohu aplikovat efekty?**

Efekty můžete použít na různé objekty, včetně automatických tvarů, grafů, tabulek, obrázků, objektů SmartArt, OLE objektů a dalších.

**Mohu aplikovat efekty na seskupené objekty?**

Ano, můžete aplikovat efekty na seskupené objekty. Efekt bude aplikován na celou skupinu.