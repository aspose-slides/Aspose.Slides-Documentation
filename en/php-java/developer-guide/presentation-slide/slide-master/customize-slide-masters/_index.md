---
title: Customize PowerPoint Slide Masters in PHP
linktitle: Customize Slide Masters
type: docs
weight: 10
url: /php-java/customize-slide-masters/
keywords:
- slide master
- master slide
- master graphics
- slide master background
- placeholder
- slide layout
- slide master logo
- PowerPoint
- PHP
- Aspose.Slides
description: "Customize PowerPoint slide masters in PHP with Aspose.Slides for PHP via Java. Add logos, hide inherited graphics, format placeholders, and change backgrounds."
---

## **Overview**

A **slide master** defines the design shared by a group of slides. Add a logo or change the background on the master to update the slides that inherit that design. To copy a design between presentations or remove unused masters, see [Manage Slide Master Collections](/slides/php-java/manage-slide-master-collections/).

1. A **slide master** defines shared shapes, text styles, and background settings. Its [theme](/slides/php-java/presentation-theme/) supplies colors, fonts, and effects.
1. A **layout slide** belongs to one master and defines the arrangement of placeholders.
1. A **normal slide** uses one layout and supplies the content.

![The hierarchy of master slides, layout slides, and normal slides](slide-master_2.jpg)

In Aspose.Slides, a slide master is represented by the [MasterSlide](https://reference.aspose.com/slides/php-java/aspose.slides/masterslide/) class. [Presentation::getMasters](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/#getMasters) returns all master slides in a presentation as a [MasterSlideCollection](https://reference.aspose.com/slides/php-java/aspose.slides/masterslidecollection/).

{{% alert color="info" title="Inheritance" %}}

When the same property is defined at more than one level, the more specific level wins. For example, if a master slide and a layout slide both define a background, slides based on that layout use the layout background. For more information about layout slides, see [Apply or Change Slide Layouts](/slides/php-java/slide-layout/).

{{% /alert %}}

## **Access Slide Masters**

In PowerPoint, you can open the Slide Master view from **View** > **Slide Master**.

![The Slide Master command on the PowerPoint View tab](slide-master_3.jpg)

To open a saved presentation in this view automatically, see [Save Presentations with a Predefined View Type](/slides/php-java/save-presentation/#save-presentations-with-a-predefined-view-type).

The examples that open `presentation.pptx` assume it contains at least one slide and one master. This example prints the number of masters and the number of layouts on the first master.

```php
use aspose\slides\Presentation;

$presentation = new Presentation("presentation.pptx");
try {
    $firstMasterSlide = $presentation->getMasters()->get_Item(0);
    $masterSlideCount = java_values($presentation->getMasters()->size());
    $firstMasterLayoutSlideCount = java_values($firstMasterSlide->getLayoutSlides()->size());

    echo "Master slides: " . $masterSlideCount . PHP_EOL;
    echo "Layouts in the first master: " . $firstMasterLayoutSlideCount . PHP_EOL;
} finally {
    $presentation->dispose();
}
```

In a presentation with several masters, the first slide may use a different master. Follow the first slide's layout to its master and print the master's name.

```php
use aspose\slides\Presentation;

$presentation = new Presentation("presentation.pptx");
try {
    $slide = $presentation->getSlides()->get_Item(0);
    $layoutSlide = $slide->getLayoutSlide();
    $masterSlide = $layoutSlide->getMasterSlide();
    $masterSlideName = $masterSlide->getName();

    echo $masterSlideName . PHP_EOL;
} finally {
    $presentation->dispose();
}
```

## **What a Slide Master Contains**

A master slide is a slide-like object. It extends [BaseSlide](https://reference.aspose.com/slides/php-java/aspose.slides/baseslide/), so it exposes many of the same slide properties used by normal and layout slides. Master-specific members are listed on the [MasterSlide](https://reference.aspose.com/slides/php-java/aspose.slides/masterslide/) API page.

Commonly used master slide members include:

| Member | Purpose |
| --- | --- |
| [getBackground](https://reference.aspose.com/slides/php-java/aspose.slides/baseslide/#getBackground) | Returns the master-level background settings. |
| [getShapes](https://reference.aspose.com/slides/php-java/aspose.slides/baseslide/#getShapes) | Stores shapes placed on the master, such as logos, picture frames, and shared text. |
| [getLayoutSlides](https://reference.aspose.com/slides/php-java/aspose.slides/masterslide/#getLayoutSlides) | Stores the layout slides that belong to the master. |
| [getThemeManager](https://reference.aspose.com/slides/php-java/aspose.slides/masterslide/#getThemeManager) | Provides access to the master theme APIs. |
| [getHeaderFooterManager](https://reference.aspose.com/slides/php-java/aspose.slides/masterslide/#getHeaderFooterManager) | Controls headers, footers, dates, and slide numbers for the master and its child layouts. |
| [getDependingSlides](https://reference.aspose.com/slides/php-java/aspose.slides/masterslide/#getDependingSlides) | Returns normal slides that depend on the master through their layouts. |

## **Add an Image to a Slide Master**

When you add an image to a master slide, it appears on slides that use layouts from that master. This is useful for logos, watermarks, decorative bands, and other repeated visual elements.

Place `logo.png` alongside `presentation.pptx` in the working directory. This example adds the logo to the first master in an 80-by-80-point frame, 20 points from the top and left edges.

```php
use aspose\slides\Images;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation("presentation.pptx");
try {
    $masterSlide = $presentation->getMasters()->get_Item(0);
    $logoImage = Images::fromFile("logo.png");
    try {
        $presentationImage = $presentation->getImages()->addImage($logoImage);
    } finally {
        $logoImage->dispose();
    }

    $masterSlide->getShapes()->addPictureFrame(ShapeType::Rectangle, 20, 20, 80, 80, $presentationImage);

    $presentation->save("presentation-with-logo.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

For more information about picture frames, see [Picture Frame](/slides/php-java/picture-frame/).

## **Control the Visibility of Master Graphics**

Use [BaseSlide::setShowMasterShapes](https://reference.aspose.com/slides/php-java/aspose.slides/baseslide/#setShowMasterShapes) to hide inherited master graphics, such as logos or decorative shapes, without deleting them from the master. Pass `false` to [Slide::setShowMasterShapes](https://reference.aspose.com/slides/php-java/aspose.slides/slide/#setShowMasterShapes) on the slide that should omit those graphics and keep it `true` on slides that should display them.

The following self-contained example creates a blue decorative band on a master and two slides that use the same blank layout. The band is visible on the first slide and hidden on the second. No input presentation or image is required.

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;
use aspose\slides\SlideLayoutType;

$presentation = new Presentation();
try {
    $masterSlide = $presentation->getMasters()->get_Item(0);
    $layoutSlide = $masterSlide->getLayoutSlides()->getByType(SlideLayoutType::Blank);
    $layoutSlide->setShowMasterShapes(true);

    $slideHeight = java_values($presentation->getSlideSize()->getSize()->getHeight());
    $band = $masterSlide->getShapes()->addAutoShape(ShapeType::Rectangle, 0, 0, 60, $slideHeight);
    $bandColor = new Java("java.awt.Color", 70, 130, 180);
    $band->getFillFormat()->setFillType(FillType::Solid);
    $band->getFillFormat()->getSolidFillColor()->setColor($bandColor);
    $band->getLineFormat()->getFillFormat()->setFillType(FillType::NoFill);

    $visibleSlide = $presentation->getSlides()->get_Item(0);
    $visibleSlide->setLayoutSlide($layoutSlide);
    $visibleSlide->getShapes()->clear();

    $hiddenSlide = $presentation->getSlides()->addEmptySlide($layoutSlide);

    $visibleSlide->setShowMasterShapes(true);
    $hiddenSlide->setShowMasterShapes(false);

    $presentation->save("master-graphics.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

The example uses the **Blank** layout supplied with a new presentation and removes the initial slide's own placeholders.

### **Choose the Scope of the Setting**

A normal slide uses its master through [Slide::getLayoutSlide](https://reference.aspose.com/slides/php-java/aspose.slides/slide/#getLayoutSlide) and [LayoutSlide::getMasterSlide](https://reference.aspose.com/slides/php-java/aspose.slides/layoutslide/#getMasterSlide). Setting the property on an individual slide affects only that slide. Passing `false` to [LayoutSlide::setShowMasterShapes](https://reference.aspose.com/slides/php-java/aspose.slides/layoutslide/#setShowMasterShapes) hides master graphics for slides that use that shared layout, even if their own setting is `true`. To hide graphics on just one slide, change the slide property and leave the shared layout unchanged.

The setting is not supported as a visibility control on the master slide itself. On a master, [getShowMasterShapes](https://reference.aspose.com/slides/php-java/aspose.slides/masterslide/#getShowMasterShapes) always returns `false`, and passing `true` to [setShowMasterShapes](https://reference.aspose.com/slides/php-java/aspose.slides/masterslide/#setShowMasterShapes) raises an exception. Apply it to a normal slide or a layout instead.

### **Distinguish Graphics from the Background**

| Operation | Effect |
| --- | --- |
| Hide master graphics | Controls the visibility of inherited master shapes without deleting them or changing the slide's own shapes. |
| Change the slide background fill | Changes the background color, gradient, or image. Master graphics are separate shapes and can remain visible over that background. See [Presentation Background](/slides/php-java/presentation-background/). |
| Delete a shape from the master | Removes the shared source shape, so it is no longer available to any slide using that master. |

## **Work with Placeholders**

Placeholders are normally defined on layout slides. The master slide provides the shared style and theme that those layouts inherit, while each layout decides which placeholders are available and where they are placed.

In PowerPoint, placeholder commands are available in Slide Master view.

![The Insert Placeholder command in PowerPoint Slide Master view](slide-master_5.png)

This example finds or creates a blank layout on the first master, adds a text placeholder to the layout, and appends a slide that uses it. Other slides using the same layout also share the layout change.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\SlideLayoutType;

$presentation = new Presentation("presentation.pptx");
try {
    $masterSlide = $presentation->getMasters()->get_Item(0);
    $blankLayoutSlide = $masterSlide->getLayoutSlides()->getByType(SlideLayoutType::Blank);

    if (java_is_null($blankLayoutSlide)) {
        $blankLayoutSlide = $masterSlide->getLayoutSlides()->add(SlideLayoutType::Blank, "Blank");
    }

    $blankLayoutSlide->getPlaceholderManager()->addTextPlaceholder(60, 120, 600, 80);

    $presentation->getSlides()->addEmptySlide($blankLayoutSlide);
    $presentation->save("presentation-with-placeholder.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

You can also format placeholder shapes that already exist on a master slide. The following example applies a red-to-purple gradient to the first master's title placeholder if one exists.

```php
use aspose\slides\FillType;
use aspose\slides\GradientShape;
use aspose\slides\PlaceholderType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("presentation.pptx");
try {
    $masterSlide = $presentation->getMasters()->get_Item(0);
    $titlePlaceholder = null;

    $shapeCount = java_values($masterSlide->getShapes()->size());
    for ($i = 0; $i < $shapeCount; $i++) {
        $shape = $masterSlide->getShapes()->get_Item($i);
        $placeholder = $shape->getPlaceholder();

        if (!java_is_null($placeholder) && java_values($placeholder->getType()) == PlaceholderType::Title) {
            $titlePlaceholder = $shape;
            break;
        }
    }

    if ($titlePlaceholder !== null) {
        $redGradientColor = new Java("java.awt.Color", 255, 0, 0);
        $purpleGradientColor = new Java("java.awt.Color", 128, 0, 128);

        $titlePlaceholder->getFillFormat()->setFillType(FillType::Gradient);
        $titlePlaceholder->getFillFormat()->getGradientFormat()->setGradientShape(GradientShape::Linear);
        $titlePlaceholder->getFillFormat()->getGradientFormat()->getGradientStops()->add(0.0, $redGradientColor);
        $titlePlaceholder->getFillFormat()->getGradientFormat()->getGradientStops()->add(1.0, $purpleGradientColor);
    } else {
        echo "The first master has no title placeholder." . PHP_EOL;
    }

    $presentation->save("presentation-title-style.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

![Formatted title placeholder inherited by normal slides](slide-master_8.png)

For more placeholder and text formatting options, see [Set Prompt Text in Placeholder](/slides/php-java/manage-placeholder/) and [Character Formatting](/slides/php-java/character-formatting/).

## **Change a Slide Master Background**

A master background is inherited by layouts and slides that do not override it. The following example sets a solid background color for the first master slide.

```php
use aspose\slides\BackgroundType;
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("presentation.pptx");
try {
    $masterSlide = $presentation->getMasters()->get_Item(0);
    $masterBackgroundColor = new Java("java.awt.Color", 34, 139, 34);

    $masterSlide->getBackground()->setType(BackgroundType::OwnBackground);
    $masterSlide->getBackground()->getFillFormat()->setFillType(FillType::Solid);
    $masterSlide->getBackground()->getFillFormat()->getSolidFillColor()->setColor($masterBackgroundColor);

    $presentation->save("presentation-master-background.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

For related topics, see [Presentation Background](/slides/php-java/presentation-background/) and [How Slides Inherit a Theme](/slides/php-java/inspect-presentation-themes/#how-slides-inherit-a-theme).

## **FAQ**

**What is the difference between a slide master and a layout slide?**

A slide master defines shared design settings such as theme, background, common shapes, and text styles. A layout slide belongs to a master slide and defines a specific arrangement of placeholders. A normal slide uses a layout slide, so it inherits from both the layout and the master.

**Should I add placeholders to a master slide or a layout slide?**

In most cases, add placeholders to layout slides. Put shared visual elements and shared formatting on the master slide, then put content placeholders on the layouts that normal slides will use.
