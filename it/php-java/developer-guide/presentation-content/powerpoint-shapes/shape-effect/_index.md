---
title: Applicare effetti forma nelle presentazioni usando PHP
linktitle: Effetto Forma
type: docs
weight: 30
url: /it/php-java/shape-effect/
keywords:
- effetto forma
- effetto ombra
- effetto riflesso
- effetto bagliore
- effetto bordi morbidi
- formato effetto
- PowerPoint
- presentazione
- PHP
- Aspose.Slides
description: "Trasforma i tuoi file PPT e PPTX con effetti forma avanzati usando Aspose.Slides per PHP via Java—crea diapositive sorprendenti e professionali in pochi secondi."
---
## **Introduzione**

Mentre gli effetti in PowerPoint possono essere usati per far risaltare una forma, differiscono da [riempimenti](/slides/it/php-java/shape-formatting/#gradient-fill) o contorni. Usando gli effetti di PowerPoint, è possibile creare riflessi convincenti su una forma, diffondere un bagliore della forma, ecc.

![Effetto forma](shape-effect.png)

PowerPoint fornisce sei effetti che possono essere applicati alle forme. È possibile applicare uno o più effetti a una forma.

Alcune combinazioni di effetti hanno un aspetto migliore di altre. Per questo motivo, PowerPoint fornisce opzioni sotto **Preset**. Le opzioni Preset sono combinazioni di due o più effetti noti per avere un buon aspetto. In questo modo, selezionando un preset, non dovrai perdere tempo a testare o combinare effetti diversi per trovare una buona combinazione.

Aspose.Slides fornisce proprietà e metodi nella classe [EffectFormat](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/) che consentono di applicare gli stessi effetti alle forme nelle presentazioni PowerPoint.

## **Applicare un effetto Ombra**

Aspose.Slides per PHP via Java supporta ombre esterne e interne per le forme. È possibile personalizzare il loro colore, direzione, distanza e raggio di sfocatura per adattarli al design della presentazione.

### **Applicare un'Ombra Esterna**

Usa un'ombra esterna per far risaltare una scheda o un pannello sullo sfondo della diapositiva. L'ombra si estende oltre i bordi della forma, creando l'impressione che la forma sia sollevata sopra la diapositiva. Regola colore, direzione, distanza e raggio di sfocatura per corrispondere all'illuminazione e allo stile del modello.

Questo codice PHP mostra come applicare l'[effetto ombra esterna](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getOuterShadowEffect) a un rettangolo:

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::RoundCornerRectangle, 20, 20, 200, 100);
    $shape->getEffectFormat()->enableOuterShadowEffect();
    $shadowColor = new Java("java.awt.Color", 169, 169, 169);
    $shape->getEffectFormat()->getOuterShadowEffect()->getShadowColor()->setColor($shadowColor);
    $shape->getEffectFormat()->getOuterShadowEffect()->setDistance(10);
    $shape->getEffectFormat()->getOuterShadowEffect()->setDirection(45);

    $presentation->save("shadow_effect.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

![Effetto ombra](shadow_effect.png)

#### **Controllare la direzione dell'ombra quando una forma ruota**

Per impostazione predefinita, l'ombra esterna ruota con la forma. Per far sì che le forme con rotazioni diverse sembrino illuminate dalla stessa direzione, chiama [setRotateShadowWithShape](https://reference.aspose.com/slides/php-java/aspose.slides/outershadow/#setRotateShadowWithShape) con `false` e usa [setDirection](https://reference.aspose.com/slides/php-java/aspose.slides/outershadow/#setDirection) per dare alle loro ombre la stessa direzione.

L'esempio crea due frecce blu con ombre grigie spostate di 42 punti a destra (0°). Poi duplica la diapositiva e ruota entrambe le frecce di 90° in senso orario.

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $before = $presentation->getSlides()->get_Item(0);
    
    $left = $before->getShapes()->addAutoShape(ShapeType::RightArrow, 55, 130, 110, 60);
    $left->getFillFormat()->setFillType(FillType::Solid);
    $fillColor = new Java("java.awt.Color", 70, 130, 180);
    $left->getFillFormat()->getSolidFillColor()->setColor($fillColor);
    $left->getLineFormat()->getFillFormat()->setFillType(FillType::NoFill);

    $left->getEffectFormat()->enableOuterShadowEffect();
    $shadow = $left->getEffectFormat()->getOuterShadowEffect();
    $shadow->getShadowColor()->setColor(java("java.awt.Color")->GRAY);
    $shadow->setDirection(0);
    $shadow->setDistance(42);
    $shadow->setBlurRadius(0);
    $shadow->setRotateShadowWithShape(true);

    $right = $before->getShapes()->addClone($left);
    $right->setX(395);
    $right->getEffectFormat()->getOuterShadowEffect()->setRotateShadowWithShape(false);

    $after = $presentation->getSlides()->addClone($before);
    foreach ($after->getShapes()->toArray() as $arrow) {
        $arrow->setRotation(90);
    }

    $presentation->save("arrow_shadows.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

Nella seconda diapositiva, la freccia sinistra proietta la sua ombra verso il basso, mentre la freccia destra continua a proiettare l'ombra verso destra. La direzione configurata rimane 0° per entrambe le ombre.

![Rendering di PowerPoint prima e dopo una rotazione di 90°. Entrambe le ombre partono da destra. Dopo la rotazione, l'ombra si sposta sotto la freccia sinistra e rimane a destra della freccia destra.](arrow-shadow-rotation.png)

### **Applicare un'Ombra Interna**

Quando si riproduce lo stile visivo di un modello, usa un'ombra interna per far apparire una scheda o un pannello incassato. Un'ombra esterna si estende al di fuori della forma e la fa apparire sollevata, mentre un'ombra interna ombreggia l'interno dei suoi bordi.

Chiama [enableInnerShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#enableInnerShadowEffect), quindi configura l'ombra restituita da [getInnerShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getInnerShadowEffect). Valori più alti del raggio di sfocatura producono bordi più morbidi.

Questo esempio PHP crea una scheda azzurro chiaro con un'ombra interna grigio scuro e la salva come file PPTX. La direzione dell'ombra è di 225 gradi, la distanza è 7 punti e il raggio di sfocatura è 6 punti:

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 20, 20, 200, 100);
    $shape->getFillFormat()->setFillType(FillType::Solid);
    $fillColor = new Java("java.awt.Color", 173, 216, 230);
    $shape->getFillFormat()->getSolidFillColor()->setColor($fillColor);
    $shape->getLineFormat()->getFillFormat()->setFillType(FillType::NoFill);

    $shape->getEffectFormat()->enableInnerShadowEffect();
    $shadow = $shape->getEffectFormat()->getInnerShadowEffect();
    $shadowColor = new Java("java.awt.Color", 105, 105, 105);
    $shadow->getShadowColor()->setColor($shadowColor);
    $shadow->setDirection(225);
    $shadow->setDistance(7);
    $shadow->setBlurRadius(6);

    $presentation->save("inner_shadow_effect.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

![Rettangolo azzurro chiaro con ombra interna](inner_shadow_effect.png)

Per rimuovere l'ombra interna, chiama [disableInnerShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disableInnerShadowEffect) sul formato effetto della forma.

### **Applicare, modificare e rimuovere un'ombra Preset**

Chiama [enablePresetShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#enablePresetShadowEffect) per abilitare un'ombra preset. Usa [setPreset](https://reference.aspose.com/slides/php-java/aspose.slides/presetshadow/#setPreset) per selezionare un [PresetShadowType](https://reference.aspose.com/slides/php-java/aspose.slides/presetshadowtype/) o passare a un altro stile sulla stessa forma. Chiama [disablePresetShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disablePresetShadowEffect) per rimuovere l'ombra mantenendo il riempimento e il contorno.

Questo esempio PHP clona il rettangolo dopo ciascuna delle prime tre fasi così da poter confrontare tutte e quattro le fasi affiancate su una singola diapositiva. Entrambe le ombre sono spostate di 10 punti. Una direzione di 225° posiziona la prima ombra sopra e a sinistra del rettangolo, e 45° posiziona la seconda sotto e a destra.

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\PresetShadowType;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;
use aspose\slides\SlideSizeScaleType;

$presentation = new Presentation();
try {
    $presentation->getSlideSize()->setSize(800, 120, SlideSizeScaleType::DoNotScale);
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    $shape = $shapes->addAutoShape(ShapeType::Rectangle, 15, 30, 170, 60);
    $shape->getFillFormat()->setFillType(FillType::Solid);
    $fillColor = new Java("java.awt.Color", 70, 130, 180);
    $shape->getFillFormat()->getSolidFillColor()->setColor($fillColor);
    $lineFill = $shape->getLineFormat()->getFillFormat();
    $lineFill->setFillType(FillType::Solid);
    $lineColor = new Java("java.awt.Color", 0, 0, 139);
    $lineFill->getSolidFillColor()->setColor($lineColor);
    $shape->getTextFrame()->setText("No shadow");
    $paragraph = $shape->getTextFrame()->getParagraphs()->get_Item(0);
    $paragraph->getParagraphFormat()->getDefaultPortionFormat()->setFontHeight(14);
    $shapes->addClone($shape);

    $shape->setX(215);
    $effects = $shape->getEffectFormat();
    $effects->enablePresetShadowEffect();
    $shadow = $effects->getPresetShadowEffect();
    $shadow->setPreset(PresetShadowType::TopLeftDropShadow);
    $shadow->setDistance(10);
    $shadow->setDirection(225);
    $shape->getTextFrame()->setText("TopLeftDropShadow");
    $shapes->addClone($shape);

    $shape->setX(415);
    $shadow->setPreset(PresetShadowType::BottomRightDropShadow);
    $shadow->setDirection(45);
    $shape->getTextFrame()->setText("BottomRightDropShadow");
    $shapes->addClone($shape);

    $shape->setX(615);
    $effects->disablePresetShadowEffect();
    $shape->getTextFrame()->setText("No shadow");

    $presentation->save("preset_shadows.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

| Originale | Primo preset | Secondo preset | Dopo rimozione |
| :---: | :---: | :---: | :---: |
| ![Nessuna ombra](preset_shadow_original.png) | ![Ombra Caduta in Alto a Sinistra](preset_shadow_top_left.png) | ![Ombra Caduta in Basso a Destra](preset_shadow_bottom_right.png) | ![Nessuna ombra dopo rimozione](preset_shadow_removed.png) |

## **Applicare un effetto Riflesso**

Per applicare un effetto riflesso in Aspose.Slides per PHP via Java, è possibile aggiungere un riflesso simile a uno specchio alle forme, regolando parametri come distanza, trasparenza e dimensione. Questo effetto migliora l'estetica delle presentazioni conferendo alle forme un aspetto più rifinito e sofisticato. È facile da implementare con codice semplice, consentendo un'applicazione rapida su più elementi per un design coerente.

Questo codice PHP mostra come applicare l'[effetto riflesso](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getReflectionEffect) a una forma:

```php
use aspose\slides\Presentation;
use aspose\slides\RectangleAlignment;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::RoundCornerRectangle, 20, 20, 200, 100);
    $shape->getEffectFormat()->enableReflectionEffect();
    $shape->getEffectFormat()->getReflectionEffect()->setRectangleAlign(RectangleAlignment::Bottom);
    $shape->getEffectFormat()->getReflectionEffect()->setDirection(90);
    $shape->getEffectFormat()->getReflectionEffect()->setDistance(40);
    $shape->getEffectFormat()->getReflectionEffect()->setBlurRadius(2);

    $presentation->save("reflection_effect.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

![Effetto riflesso](reflection_effect.png)

### **Controllare la sbiaditura del riflesso**

[setStartPosAlpha](https://reference.aspose.com/slides/php-java/aspose.slides/reflection/#setStartPosAlpha) e [setEndPosAlpha](https://reference.aspose.com/slides/php-java/aspose.slides/reflection/#setEndPosAlpha) specificano **dove** inizia e finisce la sbiaditura, come percentuali della distanza lungo il gradiente. [setStartReflectionOpacity](https://reference.aspose.com/slides/php-java/aspose.slides/reflection/#setStartReflectionOpacity) e [setEndReflectionOpacity](https://reference.aspose.com/slides/php-java/aspose.slides/reflection/#setEndReflectionOpacity) specificano **quanto opaco** è il riflesso in quelle posizioni. Per esempio, con posizioni 0% e 50% e opacità 80% e 0%, il riflesso inizia all'80% di opacità e diventa completamente trasparente a metà gradiente.

[setDirection](https://reference.aspose.com/slides/php-java/aspose.slides/reflection/#setDirection) imposta l'angolo con cui il riflesso è spostato dalla forma. [setFadeDirection](https://reference.aspose.com/slides/php-java/aspose.slides/reflection/#setFadeDirection) imposta l'angolo lungo il quale l'opacità cambia. L'esempio pone tutti e cinque i riflessi sotto i loro rettangoli e mantiene identici scala, distanza e sfocatura.

```php
use aspose\slides\Presentation;
use aspose\slides\RectangleAlignment;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;
use aspose\slides\SlideSizeScaleType;

$presentation = new Presentation();
try {
    $presentation->getSlideSize()->setSize(720, 200, SlideSizeScaleType::DoNotScale);
    $slide = $presentation->getSlides()->get_Item(0);

    // Posizione iniziale (%), posizione finale (%), opacità iniziale (%), opacità finale (%), angolo di sfumatura (gradi).
    $settings = [
        [0, 100, 80, 0, 90],
        [50, 100, 80, 0, 90],
        [0, 50, 80, 0, 90],
        [0, 100, 50, 25, 90],
        [0, 100, 80, 0, 0]
    ];

    foreach ($settings as $i => $fade) {
        $x = 16 + 144 * $i;

        $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, $x, 48, 112, 62);
        $shape->getEffectFormat()->enableReflectionEffect();
        $reflection = $shape->getEffectFormat()->getReflectionEffect();
        $reflection->setRectangleAlign(RectangleAlignment::Bottom);
        $reflection->setDirection(90);
        $reflection->setDistance(6);
        $reflection->setScaleHorizontal(100);
        $reflection->setScaleVertical(-100);
        $reflection->setBlurRadius(0);
        $reflection->setStartPosAlpha($fade[0]);
        $reflection->setEndPosAlpha($fade[1]);
        $reflection->setStartReflectionOpacity($fade[2]);
        $reflection->setEndReflectionOpacity($fade[3]);
        $reflection->setFadeDirection($fade[4]);
    }

    $presentation->save("reflection_fade.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

![Cinque rettangoli etichettati in una fila. I primi quattro riflessi sfumano verso il basso e l'ultimo verso destra.](reflection_fade.png)

L'illustrazione mostra le cinque impostazioni da sinistra a destra.

- **Base.** L'opacità diminuisce dall'80% allo 0% su tutta l'altezza del riflesso.
- **Inizio più tardivo.** La metà superiore rimane all'80% di opacità. La sfumatura inizia a metà.
- **Fine più precoce.** Il riflesso raggiunge lo 0% di opacità a metà, lasciando la metà inferiore trasparente.
- **Opacità diverse.** La sfumatura copre tutta l'altezza, iniziando al 50% di opacità e terminando al 25%, così il bordo inferiore rimane visibile.
- **Sfumatura orizzontale.** Confronta l'ultimo rettangolo con la base a sinistra. Entrambi i riflessi sono spostati verso il basso di 90°. Cambiando l'angolo di sfumatura da 90° a 0° il gradiente ruota verso destra.

## **Applicare un effetto Bagliore**

Per applicare un effetto bagliore a una forma in Aspose.Slides per PHP via Java, è possibile aggiungere un'aura luminosa e soffusa intorno alle forme, regolando proprietà come colore e dimensione. Questo effetto aiuta a far risaltare le forme e aggiunge un elemento visivo attraente e accattivante alla presentazione. È facile da implementare con pochi codici, migliorando l'aspetto generale delle diapositive.

Questo codice PHP mostra come applicare l'[effetto bagliore](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getGlowEffect) a una forma:

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::RoundCornerRectangle, 20, 20, 200, 100);
    $shape->getEffectFormat()->enableGlowEffect();
    $shape->getEffectFormat()->getGlowEffect()->getColor()->setColor(java("java.awt.Color")->MAGENTA);
    $shape->getEffectFormat()->getGlowEffect()->setRadius(15);

    $presentation->save("glow_effect.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

![Effetto bagliore](glow_effect.png)

## **Applicare un effetto Bordi Morbidi**

Per applicare un effetto bordi morbidi in Aspose.Slides per PHP via Java, è possibile creare una transizione liscia e sfocata attorno ai bordi di una forma. Questo effetto aggiunge un aspetto più delicato e raffinato, perfetto per progetti che richiedono un'apparenza più leggera. È possibile regolare facilmente parametri come il raggio per ottenere l'effetto desiderato su varie forme nella presentazione.

Questo codice PHP mostra come applicare l'[effetto bordi morbidi](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getSoftEdgeEffect) a una forma:

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::RoundCornerRectangle, 20, 20, 200, 150);
    $shape->getEffectFormat()->enableSoftEdgeEffect();
    $shape->getEffectFormat()->getSoftEdgeEffect()->setRadius(8);

    $presentation->save("soft_edges_effect.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

![Effetto bordi morbidi](soft_edges_effect.png)

## **Applicare un effetto Sfocatura**

Usa la sfocatura della forma per ammorbidire il riempimento e il contorno della forma mantenendola modificabile. Chiama [setBlurEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#setBlurEffect) sul formato effetto della forma. Il raggio è misurato in punti (1/72 di pollice): usa un valore non negativo, valori più alti producono una sfocatura più forte. Un raggio di zero lascia l'aspetto invariato.

L'impostazione [getGrow](https://reference.aspose.com/slides/php-java/aspose.slides/blur/#getGrow) controlla i limiti visibili dell'effetto. Con `false`, la sfocatura è ritagliata ai limiti dipinti originali, inclusi i contorni. Con `true`, la sfocatura può estendersi oltre tali limiti. Nessuna impostazione altera la posizione o le dimensioni della forma.

Il confronto sotto usa lo stesso riempimento, contorno e dimensioni della forma in tutti i casi. La riga superiore usa `grow = false`; la riga inferiore usa `grow = true`.

![Rettangolo originale confrontato con raggi di sfocatura di 5 e 15 punti, con grow disabilitato e abilitato](shape_blur_comparison.png)

Questo esempio PHP crea un rettangolo arancione con contorno blu scuro, applica una sfocatura di 5 punti, poi lo aggiorna a una sfocatura di 15 punti chiamando nuovamente [setBlurEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#setBlurEffect). Salva entrambi gli stati sfocati, poi chiama [disableBlurEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disableBlurEffect) e salva la forma senza sfocatura.

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 100, 80, 160, 100);
    $shape->getFillFormat()->setFillType(FillType::Solid);
    $fillColor = new Java("java.awt.Color", 255, 165, 0);
    $shape->getFillFormat()->getSolidFillColor()->setColor($fillColor);
    $shape->getLineFormat()->getFillFormat()->setFillType(FillType::Solid);
    $lineColor = new Java("java.awt.Color", 0, 0, 139);
    $shape->getLineFormat()->getFillFormat()->getSolidFillColor()->setColor($lineColor);
    $shape->getLineFormat()->setWidth(8);

    $shape->getEffectFormat()->setBlurEffect(5, false);
    $presentation->save("shape_blur_5.pptx", SaveFormat::Pptx);

    $shape->getEffectFormat()->setBlurEffect(15, true);
    $presentation->save("shape_blur_15.pptx", SaveFormat::Pptx);

    $shape->getEffectFormat()->disableBlurEffect();
    $presentation->save("shape_blur_removed.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

La sfocatura della forma influisce su riempimento e contorno insieme. Un effetto bordi morbidi sfuma i bordi della forma, mentre la sfocatura dell'ombra ammorbidisce solo l'ombra. Gli effetti di trasformazione delle immagini operano sul contenuto dell'immagine; questo esempio applica la sfocatura direttamente al formato effetto della forma senza convertire la forma in immagine.

## **Applicare un riempimento sovrapposto**

Il metodo [getFillFormat](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getFillFormat) di una forma restituisce le impostazioni di riempimento di base. Chiama [enableFillOverlayEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#enableFillOverlayEffect) per aggiungere un secondo riempimento. Usa [getFillFormat](https://reference.aspose.com/slides/php-java/aspose.slides/filloverlay/#getFillFormat) sul sovrapposizione restituita da [getFillOverlayEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getFillOverlayEffect) per impostare il colore della sovrapposizione. Il suo metodo [setBlend](https://reference.aspose.com/slides/php-java/aspose.slides/filloverlay/#setBlend) accetta un valore [FillBlendMode](https://reference.aspose.com/slides/php-java/aspose.slides/fillblendmode/) che controlla come i due riempimenti si combinano.

L'esempio mantiene il rettangolo blu originale per confronto. Applica una sovrapposizione solida di colore corallo a una copia, poi cambia solo la modalità di fusione sulla copia successiva. Nell'ultima copia, [disableFillOverlayEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disableFillOverlayEffect) rimuove la sovrapposizione per rivelare il riempimento di base.

```php
use aspose\slides\FillBlendMode;
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    $original = $shapes->addAutoShape(ShapeType::Rectangle, 10, 15, 140, 90);
    $original->getFillFormat()->setFillType(FillType::Solid);
    $original->getFillFormat()->getSolidFillColor()->setColor(new Java("java.awt.Color", 80, 140, 200));
    $original->getLineFormat()->getFillFormat()->setFillType(FillType::NoFill);

    $multiply = $shapes->addClone($original);
    $multiply->setX(170);
    $multiply->getEffectFormat()->enableFillOverlayEffect();
    $overlay = $multiply->getEffectFormat()->getFillOverlayEffect();
    $overlay->getFillFormat()->setFillType(FillType::Solid);
    $overlay->getFillFormat()->getSolidFillColor()->setColor(new Java("java.awt.Color", 200, 100, 80));
    $overlay->setBlend(FillBlendMode::Multiply);

    $screen = $shapes->addClone($multiply);
    $screen->setX(330);
    $screen->getEffectFormat()->getFillOverlayEffect()->setBlend(FillBlendMode::Screen);

    $removed = $shapes->addClone($multiply);
    $removed->setX(490);
    $removed->getEffectFormat()->disableFillOverlayEffect();

    $presentation->save("fill_overlay.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

In PowerPoint, `Multiply` scurisce il rettangolo blu e `Screen` lo schiarisce. Dopo la rimozione della sovrapposizione, l'ultimo rettangolo corrisponde a quello originale.

![Quattro rettangoli in PowerPoint, da sinistra a destra: originale blu, scurito con Multiply, schiarito con Screen e blu di nuovo dopo la rimozione della sovrapposizione](fill_overlay_comparison.png)

## **FAQ**

**Posso applicare più effetti alla stessa forma?**

Sì, è possibile combinare diversi effetti, come ombra, riflesso e bagliore, su un'unica forma per creare un aspetto più dinamico.

**A quali forme posso applicare gli effetti?**

È possibile applicare gli effetti a varie forme, incluse forme automatiche, grafici, tabelle, immagini, oggetti SmartArt, oggetti OLE e altro.

**Posso applicare effetti a forme raggruppate?**

Sì, è possibile applicare gli effetti a forme raggruppate. L'effetto verrà applicato all'intero gruppo.