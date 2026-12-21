---
title: Manage Presentation Backgrounds in PHP
linktitle: Slide Background
type: docs
weight: 20
url: /php-java/presentation-background/
keywords:
- presentation background
- slide background
- solid color
- gradient color
- image background
- background transparency
- background properties
- PowerPoint
- OpenDocument
- presentation
- PHP
- Aspose.Slides
description: "Learn how to set dynamic backgrounds in PowerPoint and OpenDocument files using Aspose.Slides for PHP via Java, with code tips to boost your presentations."
---

## **Introduction**

Solid colors, gradients, and images are commonly used for slide backgrounds. You can set the background for a **normal slide** (a single slide) or a **master slide** (applies to multiple slides at once).

![PowerPoint background](powerpoint-background.png)

## **Set a Solid Color Background for a Normal Slide**

Aspose.Slides allows you to set a solid color as the background for a specific slide in a presentation—even if the presentation uses a master slide. The change applies only to the selected slide.

1. Create an instance of the [Presentation](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/) class.
2. Set the slide’s [BackgroundType](https://reference.aspose.com/slides/php-java/aspose.slides/backgroundtype/) to `OwnBackground`.
3. Set the slide background [FillType](https://reference.aspose.com/slides/php-java/aspose.slides/filltype/) to `Solid`.
4. Use the [getSolidFillColor](https://reference.aspose.com/slides/php-java/aspose.slides/fillformat/#getSolidFillColor) method on [FillFormat](https://reference.aspose.com/slides/php-java/aspose.slides/fillformat/) to specify the solid background color.
5. Save the modified presentation.

The following PHP example shows how to set a blue solid color as the background for a normal slide:

```php
// Create an instance of the Presentation class.
$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    // Set the background color of the slide to blue.
    $slide->getBackground()->setType(BackgroundType::OwnBackground);
    $slide->getBackground()->getFillFormat()->setFillType(FillType::Solid);
    $slide->getBackground()->getFillFormat()->getSolidFillColor()->setColor(java("java.awt.Color")->BLUE);
    
    // Save the presentation to disk.
    $presentation->save("SolidColorBackground.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Set a Solid Color Background for a Master Slide**

Aspose.Slides allows you to set a solid color as the background for the master slide in a presentation. The master slide acts as a template that controls formatting for all slides, so when you choose a solid color for the master slide’s background, it applies to every slide.

1. Create an instance of the [Presentation](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/) class.
2. Set the master slide’s [BackgroundType](https://reference.aspose.com/slides/php-java/aspose.slides/backgroundtype/) (via `getMasters`) to `OwnBackground`.
3. Set the master slide background [FillType](https://reference.aspose.com/slides/php-java/aspose.slides/filltype/) to `Solid`.
4. Use the [getSolidFillColor](https://reference.aspose.com/slides/php-java/aspose.slides/fillformat/#getSolidFillColor) method to specify the solid background color.
5. Save the modified presentation.

The following PHP example shows how to set a solid color (green) as the background for a master slide:

```php
// Create an instance of the Presentation class.
$presentation = new Presentation();
try {
    $masterSlide = $presentation->getMasters()->get_Item(0);

    // Set the background color for the Master slide to Forest Green.
    $masterSlide->getBackground()->setType(BackgroundType::OwnBackground);
    $masterSlide->getBackground()->getFillFormat()->setFillType(FillType::Solid);
    $masterSlide->getBackground()->getFillFormat()->getSolidFillColor()->setColor(java("java.awt.Color")->GREEN);

    // Save the presentation to disk.
    $presentation->save("MasterSlideBackground.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Set a Gradient Background for a Slide**

A gradient is a graphical effect created by a gradual change in color. When used as a slide background, gradients can make presentations look more artistic and professional. Aspose.Slides allows you to set a gradient color as the background for slides.

1. Create an instance of the [Presentation](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/) class.
2. Set the slide’s [BackgroundType](https://reference.aspose.com/slides/php-java/aspose.slides/backgroundtype/) to `OwnBackground`.
3. Set the slide background [FillType](https://reference.aspose.com/slides/php-java/aspose.slides/filltype/) to `Gradient`.
4. Use the [getGradientFormat](https://reference.aspose.com/slides/php-java/aspose.slides/fillformat/#getGradientFormat) method on [FillFormat](https://reference.aspose.com/slides/php-java/aspose.slides/fillformat/) to configure your preferred gradient settings.
5. Save the modified presentation.

The following PHP example shows how to set a gradient color as the background for a slide:

```php
// Create an instance of the Presentation class.
$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    // Apply a gradient effect to the background.
    $slide->getBackground()->setType(BackgroundType::OwnBackground);
    $slide->getBackground()->getFillFormat()->setFillType(FillType::Gradient);
    $slide->getBackground()->getFillFormat()->getGradientFormat()->setTileFlip(TileFlip::FlipBoth);

    // Save the presentation to disk.
    $presentation->save("GradientBackground.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Set an Image as a Slide Background**

In addition to solid and gradient fills, Aspose.Slides allows you to use images as slide backgrounds.

1. Create an instance of the [Presentation](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/) class.
2. Set the slide’s [BackgroundType](https://reference.aspose.com/slides/php-java/aspose.slides/backgroundtype/) to `OwnBackground`.
3. Set the slide background [FillType](https://reference.aspose.com/slides/php-java/aspose.slides/filltype/) to `Picture`.
4. Load the image you want to use as the slide background.
5. Add the image to the presentation’s image collection.
6. Use the [getPictureFillFormat](https://reference.aspose.com/slides/php-java/aspose.slides/fillformat/#getPictureFillFormat) method on [FillFormat](https://reference.aspose.com/slides/php-java/aspose.slides/fillformat/) to assign the image as the background.
7. Save the modified presentation.

The following PHP example shows how to set an image as the background for a slide:

```php
// Create an instance of the Presentation class.
$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    // Set background image properties.
    $slide->getBackground()->setType(BackgroundType::OwnBackground);
    $slide->getBackground()->getFillFormat()->setFillType(FillType::Picture);
    $slide->getBackground()->getFillFormat()->getPictureFillFormat()->setPictureFillMode(PictureFillMode::Stretch);

    // Load the image.
    $image = Images::fromFile("Tulips.jpg");
    // Add the image to the presentation's image collection.
    $ppImage = $presentation->getImages()->addImage($image);
    $image->dispose();

    $slide->getBackground()->getFillFormat()->getPictureFillFormat()->getPicture()->setImage($ppImage);

    // Save the presentation to disk.
    $presentation->save("ImageAsBackground.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

The following code sample shows how to set the background fill type to a tiled picture and modify the tiling properties:

```php
$presentation = new Presentation();
try {
    $firstSlide = $presentation->getSlides()->get_Item(0);

    $background = $firstSlide->getBackground();

    $background->setType(BackgroundType::OwnBackground);
    $background->getFillFormat()->setFillType(FillType::Picture);

    $newImage = Images::fromFile("image.png");
    $ppImage = $presentation->getImages()->addImage($newImage);
    $newImage->dispose();

    // Set the image used for the background fill.
    $backPictureFillFormat = $background->getFillFormat()->getPictureFillFormat();
    $backPictureFillFormat->getPicture()->setImage($ppImage);

    // Set the picture fill mode to Tile and adjust the tile properties.
    $backPictureFillFormat->setPictureFillMode(PictureFillMode::Tile);
    $backPictureFillFormat->setTileOffsetX(15);
    $backPictureFillFormat->setTileOffsetY(15);
    $backPictureFillFormat->setTileScaleX(46);
    $backPictureFillFormat->setTileScaleY(87);
    $backPictureFillFormat->setTileAlignment(RectangleAlignment::Center);
    $backPictureFillFormat->setTileFlip(TileFlip::FlipY);

    $presentation->save("TileBackground.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

{{% alert color="info" %}}

Read more: [**Tile Picture as Texture**](/slides/php-java/shape-fills-and-transparency/#tile-picture-as-texture).

{{% /alert %}}

### **Change the Background Image Transparency**

You may want to adjust the transparency of a slide's background image to make the contents of the slide stand out. The following PHP code shows you how to change the transparency for a slide background image:

```php
$presentation = new Presentation("ImageAsBackground.pptx");
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $transparencyValue = 30; // For example.

    // Get the collection of picture transform operations.
    $imageTransform = $slide->getBackground()->getFillFormat()->getPictureFillFormat()->getPicture()->getImageTransform();

    // Find an existing fixed-percentage transparency effect.
    $transparencyOperation = null;
    foreach($imageTransform as $operation) {
        if (java_instanceof($operation, new JavaClass("com.aspose.slides.AlphaModulateFixed"))) {
            $transparencyOperation = $operation;
            break;
        }
    }

    // Set the new transparency value.
    if (java_is_null($transparencyOperation)) {
        $imageTransform->addAlphaModulateFixedEffect(100 - $transparencyValue);
    } else {
        $transparencyOperation->setAmount(100 - $transparencyValue);
    }

    $presentation->save("TransparentBackground.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Get the Slide Background Value**

Aspose.Slides provides the `BackgroundEffectiveData`class for retrieving a slide’s effective background values. This class exposes the effective [FillFormat](https://reference.aspose.com/slides/php-java/aspose.slides/fillformat/) and [EffectFormat](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/).

Using the [BaseSlide](https://reference.aspose.com/slides/php-java/aspose.slides/baseslide/) class’s `getBackground` method, you can obtain the effective background for a slide.

The following PHP example shows how to get a slide’s effective background value:

```php
// Create an instance of the Presentation class.
$presentation = new Presentation("Sample.pptx");
try {
    $slide = $presentation->getSlides()->get_Item(0);

    // Retrieve the effective background, taking into account master, layout, and theme.
    $effBackground = $slide->getBackground()->getEffective();

    if ($effBackground->getFillFormat()->getFillType() == FillType::Solid)
        echo "Fill color: " . $effBackground->getFillFormat()->getSolidFillColor() . "\n";
    else
        echo "Fill type: " . $effBackground->getFillFormat()->getFillType() . "\n";
} finally {
    $presentation->dispose();
}
```

## **FAQ**

### Can I reset a custom background and restore the theme/layout background?

Yes. Remove the slide’s custom fill, and the background will be inherited again from the corresponding [layout](/slides/php-java/slide-layout/)/[master](/slides/php-java/customize-slide-masters/#change-a-slide-master-background) slide (i.e., the [theme background](/slides/php-java/customize-and-apply-presentation-themes/#update-theme-background-styles)).

### What happens to the background if I change the presentation’s theme later?

If a slide has its own fill, it will remain unchanged. If the background is inherited from the [layout](/slides/php-java/slide-layout/)/[master](/slides/php-java/customize-slide-masters/#change-a-slide-master-background), it will update to match the [new theme](/slides/php-java/customize-and-apply-presentation-themes/#update-theme-background-styles).
