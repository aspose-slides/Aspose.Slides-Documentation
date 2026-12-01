---
title: Appliquer des effets de forme aux présentations avec Python
linktitle: Effet de forme
type: docs
weight: 30
url: /fr/python-net/shape-effect
keywords:
- effet de forme
- effet d'ombre
- effet de réflexion
- effet de lueur
- effet de bords doux
- format d'effet
- PowerPoint
- OpenDocument
- présentation
- Python
- Aspose.Slides
description: "Transformez vos fichiers PPT, PPTX et ODP avec des effets de forme avancés grâce à Aspose.Slides pour Python — créez des diapositives percutantes et professionnelles en quelques secondes."
---
## **Introduction**

Alors que les effets dans PowerPoint peuvent être utilisés pour faire ressortir une forme, ils diffèrent des [remplissages](/slides/fr/python-net/shape-formatting/#gradient-fill) ou des contours. En utilisant les effets PowerPoint, vous pouvez créer des reflets convaincants sur une forme, diffuser la lueur d’une forme, etc.

![Shape effect](shape-effect.png)

PowerPoint propose six effets qui peuvent être appliqués aux formes. Vous pouvez appliquer un ou plusieurs effets à une forme.

Certaines combinaisons d’effets sont plus esthétiques que d’autres. Pour cette raison, PowerPoint propose des options sous **Preset**. Les options **Preset** sont essentiellement une combinaison reconnue de deux effets ou plus qui a un bon rendu. Ainsi, en sélectionnant un préréglage, vous n’aurez pas à perdre du temps à tester ou à combiner différents effets pour trouver une belle combinaison.

Aspose.Slides fournit des propriétés et des méthodes sous la classe [EffectFormat](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/) qui vous permettent d’appliquer les mêmes effets aux formes dans les présentations PowerPoint.

## **Appliquer un effet d'ombre**

Aspose.Slides for Python via .NET prend en charge les ombres externes et internes pour les formes. Vous pouvez personnaliser leur couleur, direction, distance et rayon de flou pour correspondre au design de votre présentation.

### **Appliquer une ombre extérieure**

Utilisez une ombre extérieure pour faire ressortir une carte ou un panneau par rapport à l’arrière‑plan de la diapositive. L’ombre dépasse les bords de la forme, créant l’impression que la forme est surélevée au-dessus de la diapositive. Ajustez sa couleur, direction, distance et rayon de flou pour correspondre à l’éclairage et au style de votre modèle.

Ce code Python montre comment appliquer l’[effet d'ombre extérieure](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/outer_shadow_effect/) à un rectangle:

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

![Shadow effect](shadow_effect.png)

#### **Contrôler la direction de l'ombre lorsqu'une forme pivote**

Par défaut, [OuterShadow.rotate_shadow_with_shape](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/rotate_shadow_with_shape/) vaut `True`, de sorte que l’ombre pivote avec la forme. Pour que des formes avec des rotations différentes semblent éclairées depuis la même direction, définissez cette propriété sur `False` et donnez à leurs ombres la même [direction](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/direction/).

L’exemple crée deux flèches avec des ombres grises décalées de 42 points vers la droite (`direction = 0`). Il duplique ensuite la diapositive et fait pivoter les deux flèches de 90° dans le sens des aiguilles d’une montre.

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

Sur la deuxième diapositive, la flèche gauche projette son ombre vers le bas, tandis que la flèche droite projette toujours son ombre vers la droite. La direction configurée reste à 0° pour les deux ombres.

![Rendu PowerPoint avant et après une rotation de 90°. Les deux ombres commencent à droite. Après rotation, l’ombre se déplace sous la flèche gauche et reste à droite de la flèche droite.](arrow-shadow-rotation.png)

### **Appliquer une ombre interne**

Lors de la reproduction du style visuel d’un modèle, utilisez une ombre interne pour donner à une carte ou un panneau un aspect en retrait. Une ombre extérieure s’étend à l’extérieur de la forme et la fait paraître surélevée, tandis qu’une ombre interne ombre l’intérieur de ses bords.

Appelez [enable_inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_inner_shadow_effect/), puis configurez [inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/inner_shadow_effect/). Des valeurs de rayon de flou plus grandes produisent des bords plus doux.

Cet exemple Python crée une carte bleu clair avec une ombre interne gris foncé et l’enregistre au format PPTX :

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

![Rectangle bleu clair avec une ombre interne](inner_shadow_effect.png)

Pour supprimer l’ombre interne, appelez [disable_inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_inner_shadow_effect/) sur le format d’effet de la forme.

### **Appliquer, modifier et supprimer une ombre préconfigurée**

Appelez [enable_preset_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_preset_shadow_effect/) et définissez la propriété [preset](https://reference.aspose.com/slides/python-net/aspose.slides.effects/presetshadow/preset/) de l’ombre sur une valeur [PresetShadowType](https://reference.aspose.com/slides/python-net/aspose.slides/presetshadowtype/). Pour changer de style, modifiez le préréglage sur la même forme. Appelez [disable_preset_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_preset_shadow_effect/) pour supprimer l’ombre tout en conservant le remplissage et le contour.

Cet exemple montre quatre étapes côte à côte sur une diapositive. Il clone le rectangle avant chaque modification afin que vous puissiez comparer les résultats. Les deux ombres sont décalées de 10 points. Une direction de 225° place la première ombre au-dessus et à gauche du rectangle, et 45° place la seconde en dessous et à droite.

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

| Original | Premier préréglage | Second préréglage | Après suppression |
| :---: | :---: | :---: | :---: |
| ![Pas d'ombre](preset_shadow_original.png) | ![Ombre portée en haut à gauche](preset_shadow_top_left.png) | ![Ombre portée en bas à droite](preset_shadow_bottom_right.png) | ![Pas d'ombre après suppression](preset_shadow_removed.png) |

## **Appliquer un effet de réflexion**

Pour appliquer un effet de réflexion dans Aspose.Slides for Python via .NET, vous pouvez ajouter une réflexion semblable à un miroir aux formes, en ajustant des paramètres tels que la distance, la transparence et la taille. Cet effet améliore l’esthétique de vos présentations en donnant aux formes un aspect plus soigné et sophistiqué. Il est facile à mettre en œuvre avec un code simple, permettant une application rapide sur plusieurs éléments pour un design cohérent.

Ce code Python montre comment appliquer l’[effet de réflexion](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/reflection_effect/) à une forme :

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

![Effet de réflexion](reflection_effect.png)

### **Contrôler la diffusion de la réflexion**

[start_pos_alpha](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/start_pos_alpha/) et [end_pos_alpha](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/end_pos_alpha/) spécifient **où** le fondu commence et se termine, en pourcentage de la distance le long du dégradé. [start_reflection_opacity](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/start_reflection_opacity/) et [end_reflection_opacity](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/end_reflection_opacity/) spécifient **à quel point** la réflexion est opaque à ces positions. Par exemple, avec des positions de 0 % et 50 % et des opacités de 80 % et 0 %, la réflexion commence à 80 % d’opacité et devient totalement transparente à mi‑parcours du dégradé.

[direction](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/direction/) définit l’angle auquel la réflexion est décalée par rapport à la forme. [fade_direction](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/fade_direction/) définit l’angle selon lequel l’opacité change. L’exemple place les cinq réflexions sous leurs rectangles et conserve leur échelle, distance et flou identiques.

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

![Cinqui rectangles étiquetés en une rangée. Les quatre premières réflexions s’estompent vers le bas et la dernière s’estompe vers la droite.](reflection_fade.png)

L’illustration montre les cinq réglages de gauche à droite.

- **Base.** L’opacité diminue de 80 % à 0 % sur toute la hauteur de la réflexion.
- **Démarrage tardif.** La moitié supérieure reste à 80 % d’opacité. Le fondu commence à mi‑hauteur.
- **Fin anticipée.** La réflexion atteint 0 % d’opacité à mi‑hauteur, laissant la moitié inférieure transparente.
- **Opacités différentes.** Le fondu couvre toute la hauteur, partant de 50 % d’opacité et finissant à 25 %, de sorte que le bord inférieur reste visible.
- **Fondu horizontal.** Comparez le dernier rectangle avec la base tout à gauche. Les deux réflexions sont décalées vers le bas à 90°. Modifier l’angle du fondu de 90° à 0° oriente le gradient vers la droite.

## **Appliquer un effet de lueur**

Pour appliquer un effet de lueur à une forme dans Aspose.Slides for Python via .NET, vous pouvez ajouter une aura douce et lumineuse autour des formes, en ajustant des propriétés comme la couleur et la taille. Cet effet aide les formes à se démarquer et ajoute un élément visuel attractif à votre présentation. Il est facile à mettre en œuvre avec peu de code, améliorant l’aspect général de vos diapositives.

Ce code Python montre comment appliquer l’[effet de lueur](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/glow_effect/) à une forme :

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

![Effet de lueur](glow_effect.png)

## **Appliquer un effet de bords doux**

Pour appliquer un effet de bords doux dans Aspose.Slides for Python via .NET, vous pouvez créer une transition lisse et floue autour des bords d’une forme. Cet effet ajoute un aspect plus subtil et raffiné, parfait pour les conceptions qui nécessitent une apparence douce. Vous pouvez facilement ajuster des paramètres comme le rayon pour obtenir l’effet souhaité sur diverses formes de votre présentation.

Ce code Python montre comment appliquer les [bords doux](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/soft_edge_effect/) à une forme :

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 150)
    shape.effect_format.enable_soft_edge_effect()
    shape.effect_format.soft_edge_effect.radius = 8

    presentation.save("soft_edges_effect.pptx", slides.export.SaveFormat.PPTX)
```

![Effet de bords doux](soft_edges_effect.png)

## **Appliquer un effet de flou**

Utilisez le flou de forme pour adoucir le remplissage et le contour d’une forme tout en gardant la forme éditable. Appelez [set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/) sur le format d’effet de la forme. Le rayon est mesuré en points (1/72 pouce) : utilisez une valeur non négative, les valeurs plus grandes produisant un flou plus prononcé. Un rayon de zéro laisse l’apparence inchangée.

Le paramètre [grow](https://reference.aspose.com/slides/python-net/aspose.slides.effects/blur/grow/) contrôle les limites visibles de l’effet. Avec `False`, le flou est limité aux limites peintes d’origine, y compris le contour. Avec `True`, le flou peut s’étendre au‑delà de ces limites. Aucun des deux réglages ne modifie la position ou les dimensions de la forme.

La comparaison ci‑dessous utilise le même remplissage, contour et dimensions de forme tout au long. La rangée supérieure utilise `grow = False` ; la rangée inférieure utilise `grow = True`.

![Rectangle original comparé avec des rayons de flou de 5 et 15 points, avec grow désactivé et activé](shape_blur_comparison.png)

Cet exemple Python crée un rectangle orange avec un contour bleu foncé, applique un flou de 5 points, puis le met à jour à un flou de 15 points en appelant à nouveau [set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/). Il enregistre les deux états floutés, puis appelle [disable_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_blur_effect/) et enregistre la forme sans flou.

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

Le flou de forme affecte le remplissage et le contour ensemble. Un effet de bords doux fait disparaître les bords de la forme, tandis que le flou d’ombre adoucit uniquement l’ombre. Les effets de transformation d’image opèrent sur le contenu de l’image ; cet exemple applique le flou directement au format d’effet de la forme sans convertir la forme en image.

## **Appliquer un remplissage superposé**

Le [fill_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/fill_format/) d’une forme définit son remplissage de base. Appelez [enable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_fill_overlay_effect/) pour ajouter un second remplissage. Utilisez le [fill_format](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/fill_format/) de [fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/fill_overlay_effect/) pour définir la couleur de superposition. Sa propriété [blend](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/blend/) accepte une valeur [FillBlendMode](https://reference.aspose.com/slides/python-net/aspose.slides/fillblendmode/) qui contrôle la façon dont les deux remplissages se combinent.

L’exemple conserve le rectangle bleu original pour comparaison. Il applique une superposition corail opaque à une copie, puis ne modifie que le mode de fusion sur la copie suivante. Sur la dernière copie, [disable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_fill_overlay_effect/) supprime la superposition pour révéler le remplissage de base.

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

Dans PowerPoint, `MULTIPLY` assombrit le rectangle bleu et `SCREEN` l’éclaircit. Après la suppression de la superposition, le dernier rectangle correspond à l’original.

![Quatre rectangles dans PowerPoint, de gauche à droite : bleu original, assombri avec Multiply, éclairci avec Screen, et bleu de nouveau après la suppression de la superposition](fill_overlay_comparison.png)

## **FAQ**

**Puis‑je appliquer plusieurs effets à la même forme ?**

Oui, vous pouvez combiner différents effets, tels que l’ombre, la réflexion et la lueur, sur une même forme pour obtenir un aspect plus dynamique.

**À quelles formes puis‑je appliquer des effets ?**

Vous pouvez appliquer des effets à diverses formes, y compris les formes automatiques, les graphiques, les tableaux, les images, les objets SmartArt, les objets OLE, etc.

**Puis‑je appliquer des effets aux formes groupées ?**

Oui, vous pouvez appliquer des effets aux formes groupées. L’effet sera appliqué à l’ensemble du groupe.