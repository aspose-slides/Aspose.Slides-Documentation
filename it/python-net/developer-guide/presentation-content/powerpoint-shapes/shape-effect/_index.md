---
title: Applicare effetti forma nelle presentazioni con Python
linktitle: Effetto forma
type: docs
weight: 30
url: /it/python-net/shape-effect
keywords:
- effetto forma
- effetto ombra
- effetto riflessione
- effetto bagliore
- effetto bordi morbidi
- formato effetto
- PowerPoint
- OpenDocument
- presentazione
- Python
- Aspose.Slides
description: "Trasforma i tuoi file PPT, PPTX e ODP con effetti forma avanzati usando Aspose.Slides per Python — crea diapositive accattivanti e professionali in pochi secondi."
---
## **Introduzione**

Mentre gli effetti in PowerPoint possono essere usati per far risaltare una forma, differiscono dai [riempimenti](/slides/it/python-net/shape-formatting/#gradient-fill) o dai contorni. Utilizzando gli effetti di PowerPoint, è possibile creare riflessioni realistiche su una forma, diffondere il bagliore di una forma, ecc.

![Effetto forma](shape-effect.png)

PowerPoint fornisce sei effetti che possono essere applicati alle forme. È possibile applicare uno o più effetti a una forma.

Alcune combinazioni di effetti hanno un aspetto migliore di altre. Per questo motivo, PowerPoint offre opzioni sotto **Preset**. Le opzioni Preset sono essenzialmente una combinazione nota di due o più effetti dall’aspetto gradevole. In questo modo, selezionando un preset, non dovrai perdere tempo a testare o combinare effetti diversi per trovare una buona combinazione.

Aspose.Slides fornisce proprietà e metodi nella classe [EffectFormat](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/) che consentono di applicare gli stessi effetti alle forme nelle presentazioni PowerPoint.

## **Applicare un effetto ombra**

Aspose.Slides per Python tramite .NET supporta ombre esterne e interne per le forme. Puoi personalizzare colore, direzione, distanza e raggio di sfocatura per adattarli al design della tua presentazione.

### **Applicare un'ombra esterna**

Usa un’ombra esterna per far risaltare una scheda o un pannello rispetto allo sfondo della diapositiva. L’ombra si estende oltre i bordi della forma, creando l’impressione che la forma sia sollevata sopra la diapositiva. Regola colore, direzione, distanza e raggio di sfocatura per corrispondere all’illuminazione e allo stile del tuo modello.

Questo codice Python mostra come applicare l’[effetto ombra esterna](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/outer_shadow_effect/) a un rettangolo:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 100)
    shape.effect_format.enable_outer_shadow_effect()
    shape.effect_format.outer_shadow_effect.shadow_color.color = slides.Color.dark_gray
    shape.effect_format.outer_shadow_effect.distance = 10
    shape.effect_format.outer_shadow_effect.direction = 45

    presentation.save("shadow_effect.pptx", slides.export.SaveFormat.PPTX)
```

![Effetto ombra](shadow_effect.png)

#### **Controllare la direzione dell’ombra quando una forma ruota**

Per impostazione predefinita, [OuterShadow.rotate_shadow_with_shape](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/rotate_shadow_with_shape/) è `True`, quindi l’ombra ruota con la forma. Per far apparire forme con rotazioni diverse illuminate dalla stessa direzione, imposta questa proprietà su `False` e assegna alle loro ombre la stessa [direzione](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/direction/).

L’esempio crea due frecce con ombre grigie spostate di 42 punti verso destra (`direction = 0`). Poi duplica la diapositiva e ruota entrambe le frecce di 90° in senso orario.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    before = presentation.slides[0]

    left = before.shapes.add_auto_shape(slides.ShapeType.RIGHT_ARROW, 55, 130, 110, 60)
    left.fill_format.fill_type = slides.FillType.SOLID
    left.fill_format.solid_fill_color.color = slides.Color.steel_blue
    left.line_format.fill_format.fill_type = slides.FillType.NO_FILL

    left.effect_format.enable_outer_shadow_effect()
    shadow = left.effect_format.outer_shadow_effect
    shadow.shadow_color.color = slides.Color.gray
    shadow.direction = 0
    shadow.distance = 42
    shadow.blur_radius = 0
    shadow.rotate_shadow_with_shape = True

    right = before.shapes.add_clone(left)
    right.x = 395
    right.effect_format.outer_shadow_effect.rotate_shadow_with_shape = False

    after = presentation.slides.add_clone(before)
    for arrow in after.shapes:
        arrow.rotation = 90

    presentation.save("arrow_shadows.pptx", slides.export.SaveFormat.PPTX)
```

Nella seconda diapositiva, la freccia sinistra proietta la sua ombra verso il basso, mentre la freccia destra continua a proiettare l’ombra verso destra. La direzione configurata rimane 0° per entrambe le ombre.

![Rendering di PowerPoint prima e dopo una rotazione di 90°. Entrambe le ombre iniziano a destra. Dopo la rotazione, l’ombra si sposta sotto la freccia sinistra e rimane a destra della freccia destra.](arrow-shadow-rotation.png)

### **Applicare un'ombra interna**

Quando riproduci lo stile visivo di un modello, usa un’ombra interna per dare a una scheda o a un pannello un aspetto incassato. Un’ombra esterna si estende fuori dalla forma e la fa apparire sollevata, mentre un’ombra interna ombreggia l’interno dei suoi bordi.

Chiama [enable_inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_inner_shadow_effect/), quindi configura [inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/inner_shadow_effect/). Valori più grandi per il raggio di sfocatura producono bordi più morbidi.

Questo esempio Python crea una scheda azzurro chiaro con un’ombra interna grigio scuro e la salva come file PPTX:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 200, 100)
    shape.fill_format.fill_type = slides.FillType.SOLID
    shape.fill_format.solid_fill_color.color = slides.Color.light_blue
    shape.line_format.fill_format.fill_type = slides.FillType.NO_FILL

    shape.effect_format.enable_inner_shadow_effect()
    shadow = shape.effect_format.inner_shadow_effect
    shadow.shadow_color.color = slides.Color.dim_gray
    shadow.direction = 225
    shadow.distance = 7
    shadow.blur_radius = 6

    presentation.save("inner_shadow_effect.pptx", slides.export.SaveFormat.PPTX)
```

![Rettangolo azzurro chiaro con un’ombra interna](inner_shadow_effect.png)

Per rimuovere l’ombra interna, chiama [disable_inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_inner_shadow_effect/) sul formato effetti della forma.

### **Applicare, modificare e rimuovere un’ombra predefinita**

Chiama [enable_preset_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_preset_shadow_effect/) e imposta la proprietà [preset](https://reference.aspose.com/slides/python-net/aspose.slides.effects/presetshadow/preset/) dell’ombra su un valore di [PresetShadowType](https://reference.aspose.com/slides/python-net/aspose.slides/presetshadowtype/). Per cambiare stile, modifica il preset sulla stessa forma. Chiama [disable_preset_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_preset_shadow_effect/) per rimuovere l’ombra mantenendo riempimento e contorno.

Questo esempio mostra quattro fasi affiancate su una diapositiva. Clona il rettangolo prima di ogni modifica così da poter confrontare i risultati. Entrambe le ombre sono spostate di 10 punti. Una direzione di 225° posiziona la prima ombra sopra e a sinistra del rettangolo, e 45° posiziona la seconda sotto e a destra.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    presentation.slide_size.set_size(800, 120, slides.SlideSizeScaleType.DO_NOT_SCALE)
    shapes = presentation.slides[0].shapes

    shape = shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 15, 30, 170, 60)
    shape.fill_format.fill_type = slides.FillType.SOLID
    shape.fill_format.solid_fill_color.color = slides.Color.steel_blue
    shape.line_format.fill_format.fill_type = slides.FillType.SOLID
    shape.line_format.fill_format.solid_fill_color.color = slides.Color.dark_blue
    shape.text_frame.text = "No shadow"
    shape.text_frame.paragraphs[0].paragraph_format.default_portion_format.font_height = 14
    shapes.add_clone(shape)

    shape.x += 200
    shape.effect_format.enable_preset_shadow_effect()
    shadow = shape.effect_format.preset_shadow_effect
    shadow.preset = slides.PresetShadowType.TOP_LEFT_DROP_SHADOW
    shadow.distance = 10
    shadow.direction = 225
    shape.text_frame.text = "TopLeftDropShadow"
    shapes.add_clone(shape)

    shape.x += 200
    shadow.preset = slides.PresetShadowType.BOTTOM_RIGHT_DROP_SHADOW
    shadow.direction = 45
    shape.text_frame.text = "BottomRightDropShadow"
    shapes.add_clone(shape)

    shape.x += 200
    shape.effect_format.disable_preset_shadow_effect()
    shape.text_frame.text = "No shadow"

    presentation.save("preset_shadows.pptx", slides.export.SaveFormat.PPTX)
```

| Originale | Primo preset | Secondo preset | Dopo rimozione |
| :---: | :---: | :---: | :---: |
| ![Nessuna ombra](preset_shadow_original.png) | ![Ombra caduta in alto a sinistra](preset_shadow_top_left.png) | ![Ombra caduta in basso a destra](preset_shadow_bottom_right.png) | ![Nessuna ombra dopo la rimozione](preset_shadow_removed.png) |

## **Applicare un effetto riflessione**

Per applicare un effetto di riflessione in Aspose.Slides per Python tramite .NET, puoi aggiungere una riflessione speculare alle forme, regolando parametri come distanza, trasparenza e dimensione. Questo effetto migliora l’estetica delle tue presentazioni conferendo alle forme un aspetto più raffinato e professionale. È facile da implementare con un semplice codice, permettendo un’applicazione rapida su più elementi per un design coerente.

Questo codice Python mostra come applicare l’[effetto riflessione](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/reflection_effect/) a una forma:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 100)
    shape.effect_format.enable_reflection_effect()
    shape.effect_format.reflection_effect.rectangle_align = slides.RectangleAlignment.BOTTOM
    shape.effect_format.reflection_effect.direction = 90
    shape.effect_format.reflection_effect.distance = 40
    shape.effect_format.reflection_effect.blur_radius = 2

    presentation.save("reflection_effect.pptx", slides.export.SaveFormat.PPTX)
```

![Effetto riflessione](reflection_effect.png)

### **Controllare l’effetto di dissolvenza della riflessione**

[start_pos_alpha](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/start_pos_alpha/) e [end_pos_alpha](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/end_pos_alpha/) specificano **dove** inizia e finisce la dissolvenza, come percentuale della distanza lungo il gradiente. [start_reflection_opacity](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/start_reflection_opacity/) e [end_reflection_opacity](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/end_reflection_opacity/) specificano **quanto opaca** è la riflessione in quelle posizioni. Per esempio, con posizioni al 0% e al 50% e opacità dell’80% e 0%, la riflessione inizia con opacità 80% e diventa totalmente trasparente a metà gradiente.

[direction](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/direction/) imposta l’angolo con cui la riflessione è spostata dalla forma. [fade_direction](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/fade_direction/) imposta l’angolo lungo il quale l’opacità varia. L’esempio posiziona tutte e cinque le riflessioni sotto i loro rettangoli mantenendo scala, distanza e sfocatura identiche.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    presentation.slide_size.set_size(720, 200, slides.SlideSizeScaleType.DO_NOT_SCALE)
    slide = presentation.slides[0]

    settings = [
        (0, 100, 80, 0, 90),
        (50, 100, 80, 0, 90),
        (0, 50, 80, 0, 90),
        (0, 100, 50, 25, 90),
        (0, 100, 80, 0, 0),
    ]

    for i, (start_pos, end_pos, start_opacity, end_opacity, fade_angle) in enumerate(settings):
        x = 16 + 144 * i
        shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, x, 48, 112, 62)
        shape.effect_format.enable_reflection_effect()
        reflection = shape.effect_format.reflection_effect
        reflection.rectangle_align = slides.RectangleAlignment.BOTTOM
        reflection.direction = 90
        reflection.distance = 6
        reflection.scale_horizontal = 100
        reflection.scale_vertical = -100
        reflection.blur_radius = 0
        reflection.start_pos_alpha = start_pos
        reflection.end_pos_alpha = end_pos
        reflection.start_reflection_opacity = start_opacity
        reflection.end_reflection_opacity = end_opacity
        reflection.fade_direction = fade_angle

    presentation.save("reflection_fade.pptx", slides.export.SaveFormat.PPTX)
```

![Cinque rettangoli etichettati in una fila. Le prime quattro riflessioni sfumano verso il basso e l’ultima verso destra.](reflection_fade.png)

L’illustrazione mostra le cinque impostazioni da sinistra a destra.

- **Base.** L’opacità diminuisce dall’80% allo 0% sull’intera altezza della riflessione.
- **Inizio più tardivo.** La metà superiore rimane all’80% di opacità. La dissolvenza inizia a metà.
- **Fine più precoce.** La riflessione raggiunge lo 0% di opacità a metà, lasciando la metà inferiore trasparente.
- **Opacità diverse.** La dissolvenza copre l’intera altezza, iniziando al 50% di opacità e terminando al 25%, così il bordo inferiore rimane visibile.
- **Dissolvenza orizzontale.** Confronta l’ultimo rettangolo con la base a sinistra. Entrambe le riflessioni sono spostate verso il basso a 90°. Cambiando l’angolo di dissolvenza da 90° a 0° il gradiente si orienta verso destra.

## **Applicare un effetto bagliore**

Per applicare un effetto bagliore a una forma in Aspose.Slides per Python tramite .NET, puoi aggiungere un’aura soffice e luminosa intorno alle forme, regolando proprietà come colore e dimensione. Questo effetto aiuta le forme a risaltare e aggiunge un elemento visivo attraente e accattivante alla tua presentazione. È facile da implementare con poco codice, migliorando l’aspetto complessivo delle tue diapositive.

Questo codice Python mostra come applicare l’[effetto bagliore](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/glow_effect/) a una forma:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 100)
    shape.effect_format.enable_glow_effect()
    shape.effect_format.glow_effect.color.color = slides.Color.magenta
    shape.effect_format.glow_effect.radius = 15

    presentation.save("glow_effect.pptx", slides.export.SaveFormat.PPTX)
```

![Effetto bagliore](glow_effect.png)

## **Applicare un effetto bordi morbidi**

Per applicare un effetto bordi morbidi in Aspose.Slides per Python tramite .NET, puoi creare una transizione liscia e sfocata attorno ai bordi di una forma. Questo effetto conferisce un aspetto più delicato e raffinato, perfetto per design che richiedono un’aspetto più morbido. Puoi facilmente regolare parametri come il raggio per ottenere l’effetto desiderato su varie forme nella tua presentazione.

Questo codice Python mostra come applicare le [bordi morbidi](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/soft_edge_effect/) a una forma:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 150)
    shape.effect_format.enable_soft_edge_effect()
    shape.effect_format.soft_edge_effect.radius = 8

    presentation.save("soft_edges_effect.pptx", slides.export.SaveFormat.PPTX)
```

![Effetto bordi morbidi](soft_edges_effect.png)

## **Applicare un effetto sfocatura**

Usa la sfocatura della forma per ammorbidire il riempimento e il contorno mantenendo la forma modificabile. Chiama [set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/) sul formato effetti della forma. Il raggio è misurato in punti (1/72 di pollice): usa un valore non negativo, con valori più alti che producono una sfocatura più forte. Un raggio pari a zero lascia l’aspetto invariato.

L’impostazione [grow](https://reference.aspose.com/slides/python-net/aspose.slides.effects/blur/grow/) controlla i limiti visibili dell’effetto. Con `False`, la sfocatura è limitata ai bordi originali dipinti, compreso il contorno. Con `True`, la sfocatura può estendersi oltre quei limiti. Nessuna delle due impostazioni altera la posizione o le dimensioni della forma.

Il confronto sotto utilizza gli stessi riempimento, contorno e dimensioni della forma in tutti i casi. La riga superiore usa `grow = False`; la riga inferiore usa `grow = True`.

![Rettangolo originale confrontato con raggi di sfocatura di 5 e 15 punti, con grow disabilitato e abilitato](shape_blur_comparison.png)

Questo esempio Python crea un rettangolo arancione con contorno blu scuro, applica una sfocatura di 5 punti, quindi lo aggiorna a una sfocatura di 15 punti chiamando nuovamente [set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/). Salva entrambi gli stati sfocati, poi chiama [disable_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_blur_effect/) e salva la forma senza sfocatura.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 80, 160, 100)
    shape.fill_format.fill_type = slides.FillType.SOLID
    shape.fill_format.solid_fill_color.color = slides.Color.orange
    shape.line_format.fill_format.fill_type = slides.FillType.SOLID
    shape.line_format.fill_format.solid_fill_color.color = slides.Color.dark_blue
    shape.line_format.width = 8

    shape.effect_format.set_blur_effect(5, False)
    presentation.save("shape_blur_5.pptx", slides.export.SaveFormat.PPTX)

    shape.effect_format.set_blur_effect(15, True)
    presentation.save("shape_blur_15.pptx", slides.export.SaveFormat.PPTX)

    shape.effect_format.disable_blur_effect()
    presentation.save("shape_blur_removed.pptx", slides.export.SaveFormat.PPTX)
```

La sfocatura della forma influisce contemporaneamente su riempimento e contorno. Un effetto bordi morbidi sfuma i bordi della forma, mentre la sfocatura dell’ombra attenua solo l’ombra. Gli effetti di trasformazione delle immagini operano sul contenuto dell’immagine; questo esempio applica la sfocatura direttamente al formato effetti della forma senza convertire la forma in immagine.

## **Applicare un overlay di riempimento**

Il [fill_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/fill_format/) di una forma definisce il riempimento di base. Chiama [enable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_fill_overlay_effect/) per aggiungere un secondo riempimento. Usa il [fill_format](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/fill_format/) dell’[fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/fill_overlay_effect/) per impostare il colore dell’overlay. La sua proprietà [blend](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/blend/) accetta un valore di [FillBlendMode](https://reference.aspose.com/slides/python-net/aspose.slides/fillblendmode/) che controlla come i due riempimenti si combinano.

L’esempio conserva il rettangolo blu originale per il confronto. Applica un overlay solido corallo a una copia, quindi modifica solo il blend mode sulla copia successiva. Nell’ultima copia, [disable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_fill_overlay_effect/) rimuove l’overlay per rivelare il riempimento di base.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    shapes = presentation.slides[0].shapes

    original = shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 15, 140, 90)
    original.fill_format.fill_type = slides.FillType.SOLID
    original.fill_format.solid_fill_color.color = slides.Color.from_argb(80, 140, 200)
    original.line_format.fill_format.fill_type = slides.FillType.NO_FILL

    multiply = shapes.add_clone(original)
    multiply.x = 170
    multiply.effect_format.enable_fill_overlay_effect()
    overlay = multiply.effect_format.fill_overlay_effect
    overlay.fill_format.fill_type = slides.FillType.SOLID
    overlay.fill_format.solid_fill_color.color = slides.Color.from_argb(200, 100, 80)
    overlay.blend = slides.FillBlendMode.MULTIPLY

    screen = shapes.add_clone(multiply)
    screen.x = 330
    screen.effect_format.fill_overlay_effect.blend = slides.FillBlendMode.SCREEN

    removed = shapes.add_clone(multiply)
    removed.x = 490
    removed.effect_format.disable_fill_overlay_effect()

    presentation.save("fill_overlay.pptx", slides.export.SaveFormat.PPTX)
```

In PowerPoint, `MULTIPLY` scurisce il rettangolo blu e `SCREEN` lo schiarisce. Dopo la rimozione dell’overlay, l’ultimo rettangolo corrisponde all’originale.

![Quattro rettangoli in PowerPoint, da sinistra a destra: originale blu, scurito con Multiply, schiarito con Screen e nuovamente blu dopo la rimozione dell’overlay](fill_overlay_comparison.png)

## **FAQ**

**Posso applicare più effetti alla stessa forma?**

Sì, è possibile combinare effetti diversi, come ombra, riflessione e bagliore, su una singola forma per creare un aspetto più dinamico.

**Su quali forme posso applicare gli effetti?**

Puoi applicare gli effetti a varie forme, inclusi autoshape, grafici, tabelle, immagini, oggetti SmartArt, oggetti OLE e altro.

**Posso applicare gli effetti a forme raggruppate?**

Sì, è possibile applicare gli effetti a forme raggruppate. L’effetto verrà applicato all’intero gruppo.