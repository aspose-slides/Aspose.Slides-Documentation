---
title: Créer et modifier des comportements d'animation personnalisés en Python via Java
linktitle: Animation personnalisée
type: docs
weight: 151
url: /fr/python-java/custom-animation/
keywords:
- animation personnalisée
- comportement d'animation
- trajectoire de mouvement
- PowerPoint
- présentation
- Python
- Java
- Aspose.Slides
description: "Créer, inspecter et modifier des comportements d'animation personnalisés ainsi que des trajectoires de mouvement éditables dans les présentations PowerPoint avec Aspose.Slides pour Python via Java."
---
## **Vue d'ensemble**

Les comportements d'animation personnalisés vous permettent de contrôler des opérations individuelles au sein d'un effet d'animation, comme changer une couleur, faire pivoter une forme ou suivre un tracé de mouvement éditable. Ce guide montre comment créer et combiner des comportements, configurer leur minutage, inspecter et modifier les animations existantes, et vérifier que leurs propriétés survivent à l'enregistrement et à la réouverture d'une présentation.

Pour les effets prédéfinis et les déclencheurs de clic, voir [Animation de forme](/slides/fr/python-java/shape-animation/).

## **Comprendre le modèle d'animation**

Une animation est organisée comme **Timeline → Sequence → Effect → Behaviors** :

- La méthode [getTimeline](https://reference.aspose.com/slides/python-java/aspose.slides/baseslide/#getTimeline) renvoie la chronologie de la diapositive, qui contient sa séquence principale et ses séquences interactives.
- Une [Sequence](https://reference.aspose.com/slides/python-java/aspose.slides/sequence/) contient des effets, potentiellement ciblant différentes formes.
- Un [Effect](https://reference.aspose.com/slides/python-java/aspose.slides/effect/) identifie une forme cible, un préréglage, un sous-type et le minutage de l'effet.
- La collection renvoyée par [Effect.getBehaviors](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getBehaviors) contient les opérations qui implémentent l'effet : changement de couleur, déplacement, rotation, définition d'une propriété, etc.

## **Créer des comportements individuels**

Appelez [Sequence.addEffect](https://reference.aspose.com/slides/python-java/aspose.slides/sequence/#addEffect) pour créer un effet et accéder à la collection [getBehaviors](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getBehaviors). Un préréglage peut peupler automatiquement cette collection. Conservez ses opérations lors de l'extension du préréglage, ou utilisez [clear](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#clear) lorsque vous les remplacez délibérément.

[BehaviorFactory](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/) crée les huit types de comportements illustrés ci‑dessous. Le mouvement est traité dans [Créer un chemin de mouvement](#build-a-motion-path). Chaque extrait comprend ses importations et démarre la JVM si nécessaire. Les objets points Java et les tableaux sont créés via JPype lorsque l'API les requiert. Les exemples d'édition ultérieurs indiquent le fichier de sortie utilisé.

### **Rotation**

Utilisez [createRotationEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createRotationEffect) pour créer une rotation. [getBy](https://reference.aspose.com/slides/python-java/aspose.slides/rotationeffect/#getBy) indique un angle relatif en degrés ; [getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/rotationeffect/#getFrom) et [getTo](https://reference.aspose.com/slides/python-java/aspose.slides/rotationeffect/#getTo) indiquent les points de départ et d'arrivée.

L'exemple commence avec un effet Spin, remplace ses opérations de préréglage par un comportement de rotation, et donne à cette opération une durée de deux secondes. Un angle relatif de 90° représente un quart de tour à partir de l'orientation initiale de la forme, donc aucun angle de départ explicite n'est nécessaire.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, EffectSubtype, EffectTriggerType, EffectType, Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80)

    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Spin, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    rotation = factory.createRotationEffect()
    rotation.setBy(90)
    rotation.getTiming().setDuration(2)

    effect.getBehaviors().add(rotation)

    presentation.save("rotation.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

`rotation.pptx` contient une forme et un comportement de rotation. La collection, le minutage et les exemples de modification de rotation ci‑dessous utilisent ce fichier.

### **Échelle**

Utilisez [createScaleEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createScaleEffect) avec des pourcentages X/Y : [getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/scaleeffect/#getFrom) et [getTo](https://reference.aspose.com/slides/python-java/aspose.slides/scaleeffect/#getTo) décrivent la taille de départ et d'arrivée, tandis que [getBy](https://reference.aspose.com/slides/python-java/aspose.slides/scaleeffect/#getBy) décrit une variation relative. Ici, 100 représente la taille originale.

L'exemple augmente les deux dimensions de 100 % à 125 % en deux secondes. Utiliser des pourcentages horizontaux et verticaux égaux conserve les proportions de la forme ; des pourcentages différents étireraient une dimension plus que l'autre.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, EffectSubtype, EffectTriggerType, EffectType, Presentation, SaveFormat, ShapeType

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80)

    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.GrowShrink, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    scale = factory.createScaleEffect()
    scale.setFrom(Point2DFloat(100, 100))
    scale.setTo(Point2DFloat(125, 125))
    scale.getTiming().setDuration(2)

    effect.getBehaviors().add(scale)

    presentation.save("scale.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

### **Couleur**

Choisissez comment PowerPoint interpole entre les couleurs de remplissage [getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/coloreffect/#getFrom) et [getTo](https://reference.aspose.com/slides/python-java/aspose.slides/coloreffect/#getTo) avec [ColorEffect.setColorSpace](https://reference.aspose.com/slides/python-java/aspose.slides/coloreffect/#setColorSpace). [ColorSpace.RGB](https://reference.aspose.com/slides/python-java/aspose.slides/colorspace/#RGB) interpole les canaux rouge, vert et bleu. HSL utilise teinte, saturation et clarté. Pour HSL, [ColorEffect.setDirection](https://reference.aspose.com/slides/python-java/aspose.slides/coloreffect/#setDirection) sélectionne le chemin [horaire ou antihoraire](https://reference.aspose.com/slides/python-java/aspose.slides/colordirection/) autour de la roue des teintes. Les deux directions passent de la couleur de départ à la couleur d'arrivée tandis que la forme reste en place.

L'exemple utilise [createColorEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createColorEffect) pour animer le remplissage de trois rectangles du rouge au bleu. Les trois démarrent ensemble et s'exécutent pendant six secondes.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, BehaviorProperty, ColorDirection, ColorSpace, EffectSubtype, EffectTriggerType, EffectType, FillType, Presentation, SaveFormat, ShapeType

Color = jpype.JClass("java.awt.Color")

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    factory = BehaviorFactory()

    labels = ("RGB", "HSL clockwise", "HSL counterclockwise")
    spaces = (ColorSpace.RGB, ColorSpace.HSL, ColorSpace.HSL)
    directions = (ColorDirection.Clockwise, ColorDirection.Clockwise, ColorDirection.CounterClockwise)

    x = 30
    for label, space, direction in zip(labels, spaces, directions):
        shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, x, 190, 210, 120)
        shape.addTextFrame(label)
        shape.getFillFormat().setFillType(FillType.Solid)
        shape.getFillFormat().getSolidFillColor().setColor(Color.RED)

        effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.ChangeFillColor, EffectSubtype.None_, EffectTriggerType.WithPrevious)
        effect.getBehaviors().clear()

        color = factory.createColorEffect()
        color.getProperties().add(BehaviorProperty.getFillColor().getValue())
        color.getFrom().setColor(Color.RED)
        color.getTo().setColor(Color.BLUE)
        color.setColorSpace(space)
        color.setDirection(direction)
        color.getTiming().setDuration(6)
        effect.getBehaviors().add(color)

        x += 225

    presentation.save("color-spaces.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

Ouvrez `color-spaces.pptx` dans PowerPoint et appuyez sur **F5** pour lancer le diaporama. Observez les remplissages à mi‑parcours de la transition. Le rectangle RGB passe par le violet foncé, le rectangle HSL horaire passe par le vert, et le rectangle HSL antihoraire passe par le magenta vif.

![Three rectangles changing from red to blue in PowerPoint through dark purple, green, and magenta respectively.](color-spaces.gif)

### **Filtre**

Utilisez [createFilterEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createFilterEffect) pour sélectionner un effet d'essuyage. [getType](https://reference.aspose.com/slides/python-java/aspose.slides/filtereffect/#getType), [getSubtype](https://reference.aspose.com/slides/python-java/aspose.slides/filtereffect/#getSubtype) et [getReveal](https://reference.aspose.com/slides/python-java/aspose.slides/filtereffect/#getReveal) spécifient le filtre, la direction et s'il faut révéler ou masquer la forme.

Cet exemple configure un essuyage de deux secondes qui révèle la forme en utilisant le sous‑type de direction droite. Les paramètres du filtre appartiennent au comportement à l'intérieur de l'effet, ils sont donc configurés après que les opérations originales du préréglage aient été supprimées.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, EffectSubtype, EffectTriggerType, EffectType, FilterEffectRevealType, FilterEffectSubtype, FilterEffectType, Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80)

    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Wipe, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    filter = factory.createFilterEffect()
    filter.setType(FilterEffectType.Wipe)
    filter.setSubtype(FilterEffectSubtype.Right)
    filter.setReveal(FilterEffectRevealType.In)
    filter.getTiming().setDuration(2)

    effect.getBehaviors().add(filter)

    presentation.save("filter.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

### **Propriété**

Utilisez [createPropertyEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createPropertyEffect) pour animer l'opacité. [getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getFrom), [getTo](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getTo) et [getBy](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getBy) sont des chaînes interprétées via [getValueType](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getValueType) et [getCalcMode](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getCalcMode). Choisissez des points de départ ou un décalage relatif plutôt que de définir les trois simultanément.

Ici, l'attribut sélectionné est l'opacité, et les chaînes numériques représentent un passage de 25 % d'opacité à une opacité pleine. L'interpolation linéaire décrit un changement progressif entre ces valeurs. Lors de l'adaptation de cet exemple à un autre attribut, choisissez un type de valeur et des valeurs de points d'arrivée appropriés à cet attribut.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, BehaviorProperty, EffectSubtype, EffectTriggerType, EffectType, Presentation, PropertyCalcModeType, PropertyValueType, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80)

    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Fade, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    property = factory.createPropertyEffect()
    property.getProperties().add(BehaviorProperty.getStyleOpacity().getValue())
    property.setValueType(PropertyValueType.Number)
    property.setCalcMode(PropertyCalcModeType.Linear)
    property.setFrom("0.25")
    property.setTo("1")
    property.getTiming().setDuration(2)

    effect.getBehaviors().add(property)

    presentation.save("property.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

### **Définir**

Utilisez [createSetEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createSetEffect) pour affecter la visibilité via [getTo](https://reference.aspose.com/slides/python-java/aspose.slides/seteffect/#getTo). Un comportement de type « set » n'interpole pas entre les points d'arrivée.

L'exemple sélectionne l'attribut de visibilité et affecte la chaîne `visible` lorsque le comportement s'exécute. Le rectangle est déjà visible dans cette présentation minimale, de sorte que l'affectation peut ne pas produire de changement visuel évident à elle seule. Une telle opération est utile dans le cadre d'un effet plus large qui contrôle également quand la forme devient masquée ou visible.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, BehaviorProperty, EffectSubtype, EffectTriggerType, EffectType, Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80)

    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Appear, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    set = factory.createSetEffect()
    set.getProperties().add(BehaviorProperty.getStyleVisibility().getValue())
    set.setTo("visible")

    effect.getBehaviors().add(set)

    presentation.save("set.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

### **Commande**

Utilisez [createCommandEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createCommandEffect) et configurez [getType](https://reference.aspose.com/slides/python-java/aspose.slides/commandeffect/#getType), [getCommandString](https://reference.aspose.com/slides/python-java/aspose.slides/commandeffect/#getCommandString) et [getShapeTarget](https://reference.aspose.com/slides/python-java/aspose.slides/commandeffect/#getShapeTarget). Placez un enregistrement WAV nommé `sample.wav` dans le répertoire de travail. Cet exemple l'intègre avec [addAudioFrameEmbedded](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addAudioFrameEmbedded) et associe une commande de lecture au cadre audio.

Le cadre audio est à la fois la cible de l'effet et la cible de la commande. Cela relie la requête de lecture à l'enregistrement intégré ; une chaîne de commande seule n'identifie pas quel objet multimédia contrôler. L'effet est configuré pour démarrer sur un clic pendant le diaporama.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from pathlib import Path

from asposeslides.api import BehaviorFactory, CommandEffectType, EffectSubtype, EffectTriggerType, EffectType, Presentation, SaveFormat

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    audio_data = Path("sample.wav").read_bytes()
    audio_bytes = jpype.JArray(jpype.JByte)(audio_data)
    audio = presentation.getAudios().addAudio(audio_bytes)
    audio_frame = slide.getShapes().addAudioFrameEmbedded(100, 100, 40, 40, audio)

    effect = slide.getTimeline().getMainSequence().addEffect(audio_frame, EffectType.MediaPlay, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    command = factory.createCommandEffect()
    command.setType(CommandEffectType.Call)
    command.setCommandString("play")
    command.setShapeTarget(audio_frame)

    effect.getBehaviors().add(command)

    presentation.save("command.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

L'enregistrement stocke la commande dans `command.pptx` ; il ne lit pas l'enregistrement. La lecture nécessite un lecteur de diaporama qui supporte la commande et sa cible multimédia.

## **Gérer la collection de comportements**

[BehaviorCollection](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/) prend en charge [add](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#add), [insert](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#insert), [remove](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#remove) et [removeAt](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#removeAt). Cet exemple ouvre `rotation.pptx`, ajoute un redimensionnement, le place avant la rotation et supprime la rotation. Supprimer et réinsérer le même objet change sa position stockée sans en créer une copie.

La séquence d'éditions transforme la collection de rotation‑scale à scale‑rotation, puis à scale uniquement. Les indices font référence à la collection courante, de sorte que la suppression utilise le nouvel indice de la rotation après le réordonnancement. L'énumération finale confirme quel comportement sera enregistré.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, Presentation, SaveFormat

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

presentation = Presentation("rotation.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)
    behaviors = effect.getBehaviors()

    factory = BehaviorFactory()
    scale = factory.createScaleEffect()
    scale.setTo(Point2DFloat(125, 125))
    scale.getTiming().setDuration(2)

    behaviors.add(scale)

    behaviors.remove(scale)
    behaviors.insert(0, scale)
    behaviors.removeAt(1)

    for behavior in behaviors:
        print(behavior.getClass().getSimpleName())

    presentation.save("collection-edited.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

Le résultat est `ScaleEffect` : seul le redimensionnement subsiste. L'ordre de la collection ne programme pas, à lui seul, les comportements les uns après les autres. Videz la collection uniquement lorsque vous remplacez toutes ses opérations.

## **Configurer le minutage des comportements**

[Behavior.getTiming](https://reference.aspose.com/slides/python-java/aspose.slides/behavior/#getTiming) expose [Timing](https://reference.aspose.com/slides/python-java/aspose.slides/timing/), indépendamment de [Effect.getTiming](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getTiming). Le minutage de l'effet programme l'effet englobant ; le minutage du comportement décrit une opération à l'intérieur.

### **Définir la durée, le délai, la répétition et l'accélération**

Ouvrez `rotation.pptx` et définissez la durée ([getDuration](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getDuration)) et le délai de déclenchement ([getTriggerDelayTime](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getTriggerDelayTime)) en secondes, puis configurez le nombre de répétitions via [setRepeatCount](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#setRepeatCount). [getAccelerate](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getAccelerate) et [getDecelerate](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getDecelerate) sont des fractions de la durée ; leur somme ne doit pas dépasser 1.

Le fichier d'entrée est celui créé dans l'exemple de rotation, où le premier comportement est connu pour être une rotation. Cet exemple ne modifie que le minutage de ce comportement ; son angle de 90° reste intact. Garder l'angle et le minutage séparés facilite l'ajustement du tempo sans reconstruire l'animation.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, RotationEffect, SaveFormat

presentation = Presentation("rotation.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)

    rotation = effect.getBehaviors().get_Item(0)
    rotation.getTiming().setDuration(2)
    rotation.getTiming().setTriggerDelayTime(0.5)
    rotation.getTiming().setRepeatCount(3)
    rotation.getTiming().setAccelerate(0.2)
    rotation.getTiming().setDecelerate(0.2)

    presentation.save("timing.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

Le comportement utilise une durée de deux secondes, un délai de demie‑seconde et un compte de répétition de 3. Les 20 % initiaux et finaux de sa durée sont utilisés pour l'accélération et la décélération.

D'autres politiques de répétition incluent [getRepeatDuration](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getRepeatDuration), [getRepeatUntilEndSlide](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getRepeatUntilEndSlide) et [getRepeatUntilNextClick](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getRepeatUntilNextClick) ; choisissez une politique plutôt que de les activer toutes simultanément. [getAutoReverse](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getAutoReverse) lit l'animation en sens inverse après le passage avant. L'accélération et la décélération s'appliquent aux changements continus, pas aux affectations discrètes ou aux commandes.

## **Créer un chemin de mouvement**

Utilisez [createMotionEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createMotionEffect) pour créer un mouvement. Ses [getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getFrom), [getTo](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getTo) et [getBy](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getBy) décrivent des coordonnées ou décalages exprimés en pourcentages. Pour une trajectoire éditable, créez un [MotionPath](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/) et assignez‑le avec [MotionEffect.setPath](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#setPath). [MotionPath](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/) stocke les commandes du tracé.

[MotionCommandPathType](https://reference.aspose.com/slides/python-java/aspose.slides/motioncommandpathtype/) sélectionne l'opération :

| Command | Points | Signification |
| --- | --- | --- |
| MoveTo | One | Définir la position de départ. |
| LineTo | One | Se déplacer le long d'un segment droit jusqu'à son point d'arrivée. |
| CurveTo | Three | Suivre une courbe cubique définie par deux points de contrôle et un point d'arrivée. |
| CloseLoop | None | Retourner à la position de départ. |
| End | None | Terminer le tracé. |

[MotionPathPointsType](https://reference.aspose.com/slides/python-java/aspose.slides/motionpathpointstype/) décrit les caractéristiques d'édition des points, comme les points d'angle ou lisses. Il ne remplace pas le type de commande. Utilisez un type de point de courbe pour l'exemple de courbe ci‑dessous, et un type de point d'angle pour les segments droits.

Les coordonnées du tracé sont normalisées aux dimensions de la diapositive : un déplacement X de 0,25 représente un quart de la largeur de la diapositive, pas 0,25 point. Un Y positif descend. Les commandes absolues spécifient des positions dans le système de coordonnées du tracé ; les commandes relatives spécifient des décalages par rapport à la position actuelle. Cela est distinct de [getOrigin](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getOrigin), qui sélectionne le cadre de référence du tracé, et de [getPathEditMode](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getPathEditMode), qui contrôle comment le tracé se déplace lorsque la forme est déplacée.

### **Créer un tracé droit**

Créez un comportement de mouvement avec un point de départ, un segment droit et une commande de fin. [MotionPath.add](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/#add) prend le type de commande, ses points, le type de point et un indicateur de coordonnées relatives.

La commande de départ établit (0, 0), et la ligne se termine à (0.25, 0), donnant au tracé un déplacement horizontal d'un quart de la largeur de la diapositive. La commande de fin ne possède aucun point de coordonnées. Une fois le tracé assigné, l'ajout du comportement de mouvement à l'effet relie cette trajectoire au rectangle.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, EffectSubtype, EffectTriggerType, EffectType, MotionCommandPathType, MotionOriginType, MotionPath, MotionPathPointsType, Presentation, SaveFormat, ShapeType

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80)

    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.PathRight, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    motion = factory.createMotionEffect()
    motion.setOrigin(MotionOriginType.Layout)
    motion.getTiming().setDuration(2)

    path = MotionPath()
    path_points = jpype.JArray(Point2DFloat)([Point2DFloat(0, 0)])
    path.add(MotionCommandPathType.MoveTo, path_points, MotionPathPointsType.Auto, False)
    path_points_2 = jpype.JArray(Point2DFloat)([Point2DFloat(0.25, 0)])
    path.add(MotionCommandPathType.LineTo, path_points_2, MotionPathPointsType.Corner, False)
    path_points_3 = jpype.JArray(Point2DFloat)(0)
    path.add(MotionCommandPathType.End, path_points_3, MotionPathPointsType.None_, False)

    motion.setPath(path)
    effect.getBehaviors().add(motion)

    presentation.save("motion.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

`motion.pptx` contient un comportement de mouvement avec trois commandes de tracé. Les exemples suivants d'édition de fichier utilisent cette structure connue.

### **Comparer les coordonnées absolues et relatives**

Ces deux objets de tracé décrivent la même trajectoire. La commande absolue se termine à (0.3, 0.1) ; la commande relative ajoute (0.1, 0.1) à la position actuelle, (0.2, 0).

Les deux tracés commencent à la même position. Pour la ligne relative, ajoutez ses décalages X et Y à la position actuelle pour obtenir le point final ; pour la ligne absolue, lisez directement le point final. Basculez l'indicateur sans convertir les coordonnées décrirait une trajectoire différente.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import MotionCommandPathType, MotionPath, MotionPathPointsType

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

absolute_path = MotionPath()
path_points = jpype.JArray(Point2DFloat)([Point2DFloat(0.2, 0)])
absolute_path.add(MotionCommandPathType.MoveTo, path_points, MotionPathPointsType.Auto, False)
path_points_2 = jpype.JArray(Point2DFloat)([Point2DFloat(0.3, 0.1)])
absolute_path.add(MotionCommandPathType.LineTo, path_points_2, MotionPathPointsType.Corner, False)

relative_path = MotionPath()
path_points_3 = jpype.JArray(Point2DFloat)([Point2DFloat(0.2, 0)])
relative_path.add(MotionCommandPathType.MoveTo, path_points_3, MotionPathPointsType.Auto, False)
path_points_4 = jpype.JArray(Point2DFloat)([Point2DFloat(0.1, 0.1)])
relative_path.add(MotionCommandPathType.LineTo, path_points_4, MotionPathPointsType.Corner, True)
```

Attribuez l'un ou l'autre tracé à un comportement de mouvement pour l'utiliser dans une présentation. Le dernier argument booléen sélectionne les coordonnées relatives pour cette commande.

### **Remplacer une ligne par une courbe**

Ouvrez `motion.pptx` et remplacez sa commande de ligne par une courbe cubique. Indiquez d'abord les deux points de contrôle, suivis du point d'arrivée.

La position de départ est fournie par la commande précédente. Les deux premiers points façonnent la courbe, tandis que le troisième en est la destination ; il ne s'agit pas de trois destinations successives. Mettre à jour simultanément le type de commande, le type d'édition des points et le tableau de points maintient le segment cohérent avec sa nouvelle géométrie.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import MotionCommandPathType, MotionPathPointsType, Presentation, SaveFormat

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

presentation = Presentation("motion.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)
    motion = effect.getBehaviors().get_Item(0)

    path = motion.getPath()
    path.get_Item(1).setCommandType(MotionCommandPathType.CurveTo)
    path.get_Item(1).setPointsType(MotionPathPointsType.CurveSmooth)
    path_points = jpype.JArray(Point2DFloat)([Point2DFloat(0.1, 0), Point2DFloat(0.2, 0.1), Point2DFloat(0.3, 0.1)])
    path.get_Item(1).setPoints(path_points)

    presentation.save("curve.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

Le tracé dans `curve.pptx` possède toujours trois commandes ; sa commande du milieu définit maintenant une courbe.


<!-- visual-explanation:custom-animation:start -->
[![Orange straight segment ends at .25,0; its blue cubic replacement uses two labelled control points and ends at .3,.1.](visual-custom-animation-b1f00ab59d82.svg)](visual-custom-animation-b1f00ab59d82.svg)

*The original line ends at (0.25, 0). Its cubic replacement uses control points (0.1, 0) and (0.2, 0.1), then ends at (0.3, 0.1). The preceding command supplies the start; control points are not successive destinations.*
<!-- visual-explanation:custom-animation:end -->

## **Inspecter et modifier un chemin enregistré**

Chaque [MotionCmdPath](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/) expose [getPoints](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/#getPoints), [getCommandType](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/#getCommandType), [getPointsType](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/#getPointsType) et [isRelative](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/#isRelative). Les exemples suivants utilisent le tracé à trois commandes connu dans `motion.pptx`. Pour une entrée arbitraire, localisez l'effet visé et vérifiez les types de commande et le nombre de points avant d'éditer par indice.

### **Lire les commandes et les coordonnées**

Lisez le tracé sans le modifier. Les commandes end et close‑loop n'ont pas besoin de points, donc prévoyez un tableau de points nul.

La sortie associe chaque type de commande numérique à son indicateur de coordonnées relatives avant d’énumérer ses points. Cela vous permet de distinguer un point final d’un décalage avant de modifier le tracé. Une courbe listerait trois points, alors que la ligne droite de ce fichier ne répertorie qu’un seul point.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation

presentation = Presentation("motion.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)
    motion = effect.getBehaviors().get_Item(0)

    path = motion.getPath()
    for segment in path:
        print(f"{segment.getCommandType()}, relative: {segment.isRelative()}")
        if segment.getPoints() is not None:
            for point in segment.getPoints():
                print(f"X={point.x}, Y={point.y}")
finally:
    presentation.dispose()
```

La liste contient un point de départ, une ligne absolue se terminant à (0.25, 0), et une commande end.

### **Modifier un point d'arrivée**

Ouvrez `motion.pptx` et remplacez le tableau de points de la ligne afin de déplacer son point d'arrivée.

Dans le fichier d’entrée, l'indice 0 correspond à la commande de départ et l'indice 1 à la ligne. Remplacer le seul point de la ligne change sa destination sans modifier son type de commande, son minutage ou sa position dans la collection. Parce que la commande utilise des coordonnées absolues, la nouvelle paire indique une position plutôt qu'un décalage ajouté.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

presentation = Presentation("motion.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)

    motion = effect.getBehaviors().get_Item(0)
    path_points = jpype.JArray(Point2DFloat)([Point2DFloat(0.4, 0.1)])
    motion.getPath().get_Item(1).setPoints(path_points)

    presentation.save("motion-endpoint.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

La ligne dans `motion-endpoint.pptx` se termine à (0.4, 0.1) ; le fichier original reste inchangé.

### **Remplacer un segment**

Utilisez [insert](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/#insert) et [removeAt](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/#removeAt) pour remplacer la ligne dans `motion.pptx`. L'insertion décale l'ancienne ligne à l'indice 2.

Cela montre le remplacement d’un objet de commande plutôt que la modification de ses coordonnées existantes. Après insertion, la collection contient temporairement la commande de départ, la nouvelle ligne, l'ancienne ligne et la commande end. Supprimer l’indice 2 élimine l’ancienne ligne et laisse la nouvelle trajectoire en place.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import MotionCommandPathType, MotionPathPointsType, Presentation, SaveFormat

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

presentation = Presentation("motion.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)
    motion = effect.getBehaviors().get_Item(0)

    path = motion.getPath()
    path_points = jpype.JArray(Point2DFloat)([Point2DFloat(0.2, 0.1)])
    path.insert(1, MotionCommandPathType.LineTo, path_points, MotionPathPointsType.Corner, False)
    path.removeAt(2)

    presentation.save("motion-edited.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

Le tracé sauvegardé possède toujours trois commandes, la nouvelle ligne se terminant à (0.2, 0.1) et la commande end en dernière position.

## **Modifier et vérifier un comportement existant**

Lorsque l’indice du comportement est inconnu, sélectionnez‑le par type. Cet exemple ouvre `rotation.pptx`, trouve son [RotationEffect](https://reference.aspose.com/slides/python-java/aspose.slides/rotationeffect/), modifie l’angle et vérifie la valeur enregistrée après réouverture.

La vérification du type permet à la boucle d’ignorer les comportements qui ne sont pas des rotations. Le second chargement lit le fichier enregistré dans un objet présentation distinct, de sorte que la comparaison porte sur les données persistées plutôt que sur la valeur encore en mémoire. Cet exemple suppose toujours que l’effet connu est le premier de la séquence principale ; la sélection par type ne localise pas forcément le bon effet dans une présentation arbitraire.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, RotationEffect, SaveFormat

presentation = Presentation("rotation.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)

    for behavior in effect.getBehaviors():
        if isinstance(behavior, RotationEffect):
            rotation = behavior
            rotation.setBy(180)

    presentation.save("rotation-edited.pptx", SaveFormat.Pptx)

    reopened = Presentation("rotation-edited.pptx")
    try:
        saved_effect = reopened.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)

        for behavior in saved_effect.getBehaviors():
            if isinstance(behavior, RotationEffect):
                rotation = behavior
                print(f"Rotation preserved: {abs(rotation.getBy() - 180) < 0.001}")
    finally:
        reopened.dispose()
finally:
    presentation.dispose()
```

La sortie est `Rotation preserved: True`. Appliquez le même modèle de vérification de type à d’autres comportements. Pour une vérification complète de la préservation, comparez la forme cible, l’effet, les types et l’ordre des comportements, le minutage et les commandes du tracé. Utilisez une tolérance numérique pour les valeurs à virgule flottante. Pour une présentation dont la disposition d’animation est inconnue, voir [Lire les animations de forme](/slides/fr/python-java/shape-animation/#read-shape-animations) pour parcourir les séquences principales et interactives.

## **Ordre des comportements, préréglages et lecture**

L’ordre dans [BehaviorCollection](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/) représente l’ordre stocké des opérations d’un effet. Ce n’est pas une playlist où chaque comportement attend automatiquement celui qui le précède. Le minutage et l’effet englobant déterminent la planification. Les comportements peuvent se chevaucher, et les opérations sur la même propriété peuvent interagir via [getAdditive](https://reference.aspose.com/slides/python-java/aspose.slides/behavior/#getAdditive) et [getAccumulate](https://reference.aspose.com/slides/python-java/aspose.slides/behavior/#getAccumulate). N’utilisez pas uniquement le réordonnancement de la collection pour programmer « déplacer, puis faire pivoter » ; utilisez le minutage explicite ou des effets séparés comme décrit dans [Animation de forme](/slides/fr/python-java/shape-animation/).

Les méthodes [getType](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getType) et [getSubtype](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getSubtype) de l’effet décrivent son préréglage. Elles ne constituent pas une description complète d’un arbre de comportements édité. Choisissez le préréglage et le sous‑type avant de personnaliser les comportements : changer le préréglage peut reconstruire la collection et supprimer vos opérations personnalisées. Par exemple, changer un effet Spin personnalisé en Fade peut remplacer son comportement de rotation par des comportements set et filter. Inspectez à nouveau la collection après avoir changé un préréglage ou un sous‑type. Vider les comportements du préréglage peut aussi supprimer les opérations de visibilité ou d’initialisation dont le préréglage a besoin. Les exemples utilisent délibérément des formes visibles et remplacent les comportements ; ils ne reconstruisent pas l’implémentation complète de chaque préréglage.

## **Compatibilité des formats**

Un arbre de comportements préservé ne garantit pas une lecture identique dans chaque visualiseur ou moteur d’exportation. Vérifiez séparément les données enregistrées et la sortie rendue.

| Format ou sortie | Ce qu'il faut vérifier |
| --- | --- |
| PPTX | Utilisez‑le comme format principal pour ces exemples. Réouvrez‑le pour vérifier l’arbre de comportements éditable, puis testez la lecture dans la version PowerPoint visée. |
| PPT | La représentation binaire hérité peut différer du PPTX. Effectuez un cycle séparé d’enregistrement‑réouverture et de lecture ; n’inférez pas le support de chaque combinaison personnalisée uniquement à partir d’une sortie PPTX réussie. |
| PDF, PNG, JPEG et autres images de diapositives statiques | Contiennent une représentation statique de la diapositive, pas de chronologie de comportements jouable ni d’image d’animation finale garantie. |
| [HTML5](/slides/fr/python-java/export-to-html5/) | Peut lire les animations prises en charge lorsque l’animation de forme est activée dans les options d’exportation. Testez les combinaisons personnalisées dans le navigateur. |
| [GIF animé](/slides/fr/python-java/convert-powerpoint-to-animated-gif/) | Stocke les images rendues, pas les comportements éditables ni les interactions déclenchées par clic. Vérifiez le mouvement réellement rendu. |
| [Vidéo](/slides/fr/python-java/convert-powerpoint-to-video/) | Rend les images d’animation et les encode en vidéo. Le support est limité aux [animations et effets pris en charge](/slides/fr/python-java/convert-powerpoint-to-video/#supported-animations-and-effects) du moteur de rendu ; les commandes et les événements interactifs ne deviennent pas une chronologie éditable. |

## **FAQ**

**Pourquoi mon effet contient‑il des comportements avant que j’en ajoute ?**

Créer un effet prédéfini peut générer ses opérations sous‑jacentes. Inspectez‑les avant de décider d’étendre le préréglage ou de remplacer ses comportements.

**Déplacer un comportement au début le fait‑il jouer en premier ?**

Pas nécessairement. L’ordre de la collection ne remplace pas le minutage. Vérifiez les délais, les durées et les interactions entre les opérations sur la même propriété.

**Pourquoi une commande end n’a‑t‑elle pas de points ?**

Elle marque la fin du tracé et n’a pas besoin de coordonnées. Vérifiez un tableau de points nul lors de l’inspection d’un tracé lu depuis un fichier.

**Un aller‑retour réussi suffit‑il à confirmer la lecture ?**

Non. La réouverture confirme la préservation des propriétés que vous avez vérifiées. Testez séparément le lecteur de diaporama ou l’export animé pour confirmer son comportement visuel.