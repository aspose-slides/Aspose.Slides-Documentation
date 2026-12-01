---
title: Appliquer des effets de forme aux présentations sur Android
linktitle: Effet de forme
type: docs
weight: 30
url: /fr/androidjava/shape-effect/
keywords:
- effet de forme
- effet d'ombre
- effet de réflexion
- effet de lueur
- effet de bords doux
- format d'effet
- PowerPoint
- présentation
- Android
- Java
- Aspose.Slides
description: "Transformez vos fichiers PPT et PPTX avec des effets de forme avancés grâce à Aspose.Slides pour Android via Java — créez des diapositives percutantes et professionnelles en quelques secondes."
---
## **Introduction**

Alors que les effets dans PowerPoint peuvent être utilisés pour faire ressortir une forme, ils diffèrent des [remplissages](/slides/fr/androidjava/shape-formatting/#gradient-fill) ou des contours. En utilisant les effets PowerPoint, vous pouvez créer des reflets convaincants sur une forme, diffuser la lueur d'une forme, etc.

![Effet de forme](shape-effect.png)

PowerPoint propose six effets qui peuvent être appliqués aux formes. Vous pouvez appliquer un ou plusieurs effets à une forme.

Certaines combinaisons d'effets sont plus esthétiques que d'autres. Pour cette raison, PowerPoint propose des options sous **Préétabli**. Les options Préétabli sont des combinaisons de deux effets ou plus qui sont connues pour être réussies. Ainsi, en sélectionnant un préétabli, vous n'aurez pas a perdre du temps a tester ou a combiner différents effets pour trouver une bonne combinaison.

Aspose.Slides fournit des propriétés et des méthodes dans la classe [EffectFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/) qui vous permettent d'appliquer les mêmes effets aux formes dans les présentations PowerPoint.

## **Appliquer un effet d'ombre**

Aspose.Slides pour Android via Java prend en charge les ombres externes et internes pour les formes. Vous pouvez personnaliser leur couleur, direction, distance et rayon de flou pour correspondre au design de votre présentation.

### **Appliquer une ombre externe**

Utilisez une ombre externe pour faire ressortir une carte ou un panneau par rapport a l'arrière-plan de la diapositive. L'ombre s'etend au-dela des bords de la forme, cree l'impression que la forme est surélevée au dessus de la diapositive. Ajustez sa couleur, direction, distance et rayon de flou pour correspondre a l'eclairage et au style de votre modele.

Ce code Java montre comment appliquer l'[effet d'ombre externe](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getOuterShadowEffect--) a un rectangle:
```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableOuterShadowEffect();
    shape.getEffectFormat().getOuterShadowEffect().getShadowColor().setColor(Color.rgb(169, 169, 169));
    shape.getEffectFormat().getOuterShadowEffect().setDistance(10);
    shape.getEffectFormat().getOuterShadowEffect().setDirection(45);

    presentation.save("shadow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![Effet d'ombre](shadow_effect.png)

#### **Controler la direction de l'ombre lorsqu'une forme tourne**

Par défaut, l'ombre externe tourne avec la forme. Pour que des formes avec des rotations différentes semblent eclairees depuis la meme direction, appelez [setRotateShadowWithShape](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioutershadow/#setRotateShadowWithShape-boolean-) avec `false` et utilisez [setDirection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioutershadow/#setDirection-float-) pour donner a leurs ombres la meme direction.

L'exemple cree deux fleches bleues avec des ombres grises decalées de 42 points vers la droite (0°). Il duplique ensuite la diapositive et fait pivoter les deux fleches de 90° dans le sens des aiguilles d'une montre.
```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide before = presentation.getSlides().get_Item(0);

    IAutoShape left = before.getShapes().addAutoShape(ShapeType.RightArrow, 55, 130, 110, 60);
    left.getFillFormat().setFillType(FillType.Solid);
    left.getFillFormat().getSolidFillColor().setColor(Color.rgb(70, 130, 180));
    left.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    left.getEffectFormat().enableOuterShadowEffect();
    IOuterShadow shadow = left.getEffectFormat().getOuterShadowEffect();
    shadow.getShadowColor().setColor(Color.rgb(128, 128, 128));
    shadow.setDirection(0);
    shadow.setDistance(42);
    shadow.setBlurRadius(0);
    shadow.setRotateShadowWithShape(true);

    IShape right = before.getShapes().addClone(left);
    right.setX(395);
    right.getEffectFormat().getOuterShadowEffect().setRotateShadowWithShape(false);

    ISlide after = presentation.getSlides().addClone(before);
    for (IShape arrow : after.getShapes()) {
        arrow.setRotation(90);
    }

    presentation.save("arrow_shadows.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Sur la deuxieme diapositive, la fleche de gauche projette son ombre vers le bas, tandis que la fleche de droite projette toujours son ombre vers la droite. La direction configuree reste a 0° pour les deux ombres.

![Rendu PowerPoint avant et apres une rotation de 90°. Les deux ombres commencent a droite. Apres rotation, l'ombre se deplace sous la fleche gauche et reste a droite de la fleche droite.](arrow-shadow-rotation.png)

### **Appliquer une ombre interne**

Lors de la reproduction du style visuel d'un modele, utilisez une ombre interne pour donner a une carte ou un panneau un aspect en retrait. Une ombre externe s'etend a l'exterieur de la forme et la fait paraitre surélevée, tandis qu'une ombre interne ombre l'interieur de ses bords.

Appelez [enableInnerShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#enableInnerShadowEffect--) puis configurez l'ombre retournee par [getInnerShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getInnerShadowEffect--). Des valeurs de rayon de flou plus grandes produisent des bords plus doux.

Cet exemple Java cree une carte bleu clair avec une ombre interne gris fonce et l'enregistre sous forme de fichier PPTX. La direction de l'ombre est de 225 degres, sa distance est de 7 points, et son rayon de flou est de 6 points:
```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 200, 100);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(Color.rgb(173, 216, 230));
    shape.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    shape.getEffectFormat().enableInnerShadowEffect();
    IInnerShadow shadow = shape.getEffectFormat().getInnerShadowEffect();
    shadow.getShadowColor().setColor(Color.rgb(105, 105, 105));
    shadow.setDirection(225);
    shadow.setDistance(7);
    shadow.setBlurRadius(6);

    presentation.save("inner_shadow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![Rectangle bleu clair avec une ombre interne](inner_shadow_effect.png)

Pour supprimer l'ombre interne, appelez [disableInnerShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#disableInnerShadowEffect--) sur le format d'effet de la forme.

### **Appliquer, modifier et supprimer une ombre preetablie**

Appelez [enablePresetShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#enablePresetShadowEffect--) et utilisez [setPreset](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ipresetshadow/#setPreset-int-) pour selectionner un [PresetShadowType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/presetshadowtype/). Pour changer de style, modifiez le preetabli sur la meme forme. Appelez [disablePresetShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#disablePresetShadowEffect--) pour supprimer l'ombre tout en conservant le remplissage et le contour.

Cet exemple montre quatre etapes cote a cote sur une diapositive. Les deux ombres sont decalées de 10 points. Une direction de 225° place la première ombre au dessus et a gauche du rectangle, et 45° place la seconde en dessous et a droite.
```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    presentation.getSlideSize().setSize(800, 120, SlideSizeScaleType.DoNotScale);
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    IAutoShape shape = shapes.addAutoShape(ShapeType.Rectangle, 15, 30, 170, 60);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(Color.rgb(70, 130, 180));
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid);
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(Color.rgb(0, 0, 139));
    shape.getTextFrame().setText("No shadow");
    shape.getTextFrame().getParagraphs().get_Item(0).getParagraphFormat().getDefaultPortionFormat().setFontHeight(14);
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shape.getEffectFormat().enablePresetShadowEffect();
    IPresetShadow shadow = shape.getEffectFormat().getPresetShadowEffect();
    shadow.setPreset(PresetShadowType.TopLeftDropShadow);
    shadow.setDistance(10);
    shadow.setDirection(225);
    shape.getTextFrame().setText("TopLeftDropShadow");
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shadow.setPreset(PresetShadowType.BottomRightDropShadow);
    shadow.setDirection(45);
    shape.getTextFrame().setText("BottomRightDropShadow");
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shape.getEffectFormat().disablePresetShadowEffect();
    shape.getTextFrame().setText("No shadow");

    presentation.save("preset_shadows.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

| Original | Premier preetabli | Second preetabli | Apres suppression |
| :---: | :---: | :---: | :---: |
| ![Pas d'ombre](preset_shadow_original.png) | ![OmbreDebutHautGauche](preset_shadow_top_left.png) | ![OmbreBasDroite](preset_shadow_bottom_right.png) | ![Pas d'ombre apres suppression](preset_shadow_removed.png) |

## **Appliquer un effet de reflexion**

Pour appliquer un effet de reflexion dans Aspose.Slides pour Android via Java, vous pouvez ajouter une reflexion semblable a un miroir aux formes, en ajustant des parametres tels que la distance, la transparence et la taille. Cet effet ameliorera l'esthetique de vos presentations en donnant aux formes un aspect plus poli et sophistiqué. Il est facile a mettre en oeuvre avec un code simple, permettant une application rapide sur plusieurs elements pour un design coherent.

Ce code Java montre comment appliquer l'[effet de reflexion](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getReflectionEffect--) a une forme:
```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableReflectionEffect();
    shape.getEffectFormat().getReflectionEffect().setRectangleAlign(RectangleAlignment.Bottom);
    shape.getEffectFormat().getReflectionEffect().setDirection(90);
    shape.getEffectFormat().getReflectionEffect().setDistance(40);
    shape.getEffectFormat().getReflectionEffect().setBlurRadius(2);

    presentation.save("reflection_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![Effet de reflexion](reflection_effect.png)

### **Controler le fondu de la reflexion**

[setStartPosAlpha](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ireflection/#setStartPosAlpha-float-) et [setEndPosAlpha](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ireflection/#setEndPosAlpha-float-) specifierent **ou** le fondu commence et se termine, en pourcentage de la distance le long du degrade. [setStartReflectionOpacity](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ireflection/#setStartReflectionOpacity-float-) et [setEndReflectionOpacity](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ireflection/#setEndReflectionOpacity-float-) specifierent **a quel point** la reflexion est opaque a ces positions. Par exemple, avec des positions de 0% et 50% et des opacites de 80% et 0%, la reflexion commence a 80% d'opacite et devient totalement transparente a mi-gradient.

[setDirection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ireflection/#setDirection-float-) definit l'angle auquel la reflexion est decalée de la forme. [setFadeDirection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ireflection/#setFadeDirection-float-) definit l'angle le long duquel l'opacite varie. L'exemple place les cinq reflexions sous leurs rectangles et conserve identiques leur echelle, distance et flou.
```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    presentation.getSlideSize().setSize(720, 200, SlideSizeScaleType.DoNotScale);
    ISlide slide = presentation.getSlides().get_Item(0);

    // Position de début (%), position de fin (%), opacité de début (%), opacité de fin (%), angle de fondu (degrés).
    int[][] settings = {
        {0, 100, 80, 0, 90},
        {50, 100, 80, 0, 90},
        {0, 50, 80, 0, 90},
        {0, 100, 50, 25, 90},
        {0, 100, 80, 0, 0}
    };

    for (int i = 0; i < settings.length; i++) {
        int[] fade = settings[i];
        int x = 16 + 144 * i;

        IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, x, 48, 112, 62);
        shape.getEffectFormat().enableReflectionEffect();
        IReflection reflection = shape.getEffectFormat().getReflectionEffect();
        reflection.setRectangleAlign(RectangleAlignment.Bottom);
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

    presentation.save("reflection_fade.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![Cinq rectangles etiquetes sur une rangee. Les quatre premieres reflexions s'estompent vers le bas et la derniere s'estompe vers la droite.](reflection_fade.png)

- **Reference.** L'opacite diminue de 80% a 0% sur toute la hauteur de la reflexion.
- **Debut tardif.** La moitie superieure reste a 80% d'opacite. Le fondu commence a mi-hauteur.
- **Fin precoce.** La reflexion atteint 0% d'opacite a mi-hauteur, laissant la moitie inferieure transparente.
- **Opacites differentes.** Le fondu couvre toute la hauteur, commençant a 50% d'opacite et se terminant a 25%, de sorte que le bord inferieur reste visible.
- **Fondu horizontal.** Comparez le dernier rectangle avec la reference a gauche. Les deux reflexions sont decalées vers le bas a 90°. Changer l'angle de fondu de 90% a 0% oriente le degrade vers la droite.

## **Appliquer un effet de lueur**

Pour appliquer un effet de lueur a une forme dans Aspose.Slides pour Android via Java, vous pouvez ajouter une aura douce et luminueuse autour des formes, en ajustant des proprietes telles que la couleur et la taille. Cet effet aide les formes a se demarquer et ajoute un element visuel attractif et accrocheur a votre presentation. Il est facile a mettre en oeuvre avec peu de code, ameliorant l'aspect general de vos diapositives.

Ce code Java montre comment appliquer l'[effet de lueur](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getGlowEffect--) a une forme:
```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableGlowEffect();
    shape.getEffectFormat().getGlowEffect().getColor().setColor(Color.MAGENTA);
    shape.getEffectFormat().getGlowEffect().setRadius(15);

    presentation.save("glow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![Effet de lueur](glow_effect.png)

## **Appliquer un effet de bords doux**

Pour appliquer un effet de bords doux dans Aspose.Slides pour Android via Java, vous pouvez creer une transition lisse et floue autour des bords d'une forme. Cet effet ajoute un aspect plus subtil et raffine, parfait pour les conceptions nécessitant une apparence douce et delicat. Vous pouvez facilement ajuster des parametres tels que le rayon pour obtenir l'effet souhaite sur diverses formes de votre presentation.

Ce code Java montre comment appliquer l'[effet de bords doux](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getSoftEdgeEffect--) a une forme:
```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 150);
    shape.getEffectFormat().enableSoftEdgeEffect();
    shape.getEffectFormat().getSoftEdgeEffect().setRadius(8);

    presentation.save("soft_edges_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![Effet de bords doux](soft_edges_effect.png)

## **Appliquer un effet de flou**

Utilisez le flou de forme pour adoucir le remplissage et le contour d'une forme tout en la maintenant editable. Appelez [setBlurEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#setBlurEffect-double-boolean-) sur le format d'effet de la forme. Le rayon se mesure en points (1/72 pouce): utilisez une valeur non negative, des valeurs plus grandes produisant un flou plus fort. Un rayon de zero laisse l'apparence inchangée.

Le parametre [getGrow](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iblur/#getGrow--) controle les limites visibles de l'effet. Avec `false`, le flou est limite aux limites peinte d'origine, y compris le contour. Avec `true`, le flou peut s'etendre au-dela de ces limites. Aucun des reglage ne modifie la position ou les dimensions de la forme.

La comparaison ci-dessous utilise le meme remplissage, le meme contour et les memes dimensions de forme partout. La ligne superieure utilise `grow = false`; la ligne inferieure utilise `grow = true`.

![Rectangle original compare avec des rayons de flou de 5 et 15 points, avec grow desactive et active](shape_blur_comparison.png)

Cet exemple Java cree un rectangle orange avec un contour bleu fonce, applique un flou de 5 points, puis le met a jour a un flou de 15 points en rappelant [setBlurEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#setBlurEffect-double-boolean-) de nouveau. Il enregistre les deux etats flous, puis appelle [disableBlurEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#disableBlurEffect--) et enregistre la forme sans flou.
```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 80, 160, 100);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(Color.rgb(255, 165, 0));
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid);
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(Color.rgb(0, 0, 139));
    shape.getLineFormat().setWidth(8);

    shape.getEffectFormat().setBlurEffect(5, false);
    presentation.save("shape_blur_5.pptx", SaveFormat.Pptx);

    shape.getEffectFormat().setBlurEffect(15, true);
    presentation.save("shape_blur_15.pptx", SaveFormat.Pptx);

    shape.getEffectFormat().disableBlurEffect();
    presentation.save("shape_blur_removed.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Le flou de forme affecte le remplissage et le contour ensemble. Un effet de bords doux estompe les bords de la forme, tandis que le flou d'ombre adoucit uniquement l'ombre. Les effets de transformation d'image agissent sur le contenu de l'image; cet exemple applique le flou directement au format d'effet de la forme sans convertir la forme en image.

## **Appliquer une superposition de remplissage**

La methode [getFillFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishape/#getFillFormat--) d'une forme renvoie ses parametres de remplissage de base. Appelez [enableFillOverlayEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#enableFillOverlayEffect--) pour ajouter un deuxieme remplissage. Utilisez [getFillFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifilloverlay/#getFillFormat--) sur la superposition retourne par [getFillOverlayEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#getFillOverlayEffect--) pour definir la couleur de la superposition. Sa methode [setBlend](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifilloverlay/#setBlend-int-) prend une valeur [FillBlendMode](https://reference.aspose.com/slides/androidjava/com.aspose.slides/fillblendmode/) qui controle la facon dont les deux remplissages se combinent.

L'exemple conserve le rectangle bleu original pour la comparaison. Il applique une superposition corail solide a une copie, puis change uniquement le mode de fusion sur la copie suivante. Sur la derniere copie, [disableFillOverlayEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#disableFillOverlayEffect--) supprime la superposition pour reveler le remplissage de base.
```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    IAutoShape original = shapes.addAutoShape(ShapeType.Rectangle, 10, 15, 140, 90);
    original.getFillFormat().setFillType(FillType.Solid);
    original.getFillFormat().getSolidFillColor().setColor(Color.rgb(80, 140, 200));
    original.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    IShape multiply = shapes.addClone(original);
    multiply.setX(170);
    multiply.getEffectFormat().enableFillOverlayEffect();
    IFillOverlay overlay = multiply.getEffectFormat().getFillOverlayEffect();
    overlay.getFillFormat().setFillType(FillType.Solid);
    overlay.getFillFormat().getSolidFillColor().setColor(Color.rgb(200, 100, 80));
    overlay.setBlend(FillBlendMode.Multiply);

    IShape screen = shapes.addClone(multiply);
    screen.setX(330);
    screen.getEffectFormat().getFillOverlayEffect().setBlend(FillBlendMode.Screen);

    IShape removed = shapes.addClone(multiply);
    removed.setX(490);
    removed.getEffectFormat().disableFillOverlayEffect();

    presentation.save("fill_overlay.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Dans PowerPoint, `Multiply` assombrit le rectangle bleu et `Screen` l'eclaircit. Apres la suppression de la superposition, le dernier rectangle correspond a l'original.

![Quatre rectangles dans PowerPoint, de gauche a droite: bleu original, assombri avec Multiply, eclairci avec Screen, et bleu de nouveau apres la suppression de la superposition](fill_overlay_comparison.png)

## **FAQ**

**Puis-je appliquer plusieurs effets a la meme forme?**

Oui, vous pouvez combiner differents effets, tels que l'ombre, la reflexion et la lueur, sur une seule forme pour creer un aspect plus dynamique.

**A quelles formes puis-je appliquer des effets?**

Vous pouvez appliquer des effets a diverses formes, notamment les formes automatic, les graphiques, les tableaux, les images, les objets SmartArt, les objets OLE, etc.

**Puis-je appliquer des effets aux formes groupees?**

Oui, vous pouvez appliquer des effets aux formes groupees. L'effet s'appliquera a l'ensemble du groupe.