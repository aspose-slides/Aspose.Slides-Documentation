---
title: "PHP का उपयोग करके प्रस्तुतियों में आकार प्रभाव लागू करें"
linktitle: "आकार प्रभाव"
type: docs
weight: 30
url: /hi/php-java/shape-effect/
keywords:
- "आकार प्रभाव"
- "छाया प्रभाव"
- "प्रतिबिंब प्रभाव"
- "ग्लो प्रभाव"
- "नरम किनारा प्रभाव"
- "इफ़ेक्ट फ़ॉर्मेट"
- "PowerPoint"
- "प्रस्तुति"
- "PHP"
- "Aspose.Slides"
description: "Aspose.Slides for PHP via Java का उपयोग करके अपने PPT और PPTX फ़ाइलों को उन्नत आकार प्रभावों से बदलें—सेकंड में आकर्षक, पेशेवर स्लाइड बनाएं।"
---
## **परिचय**

जब PowerPoint में प्रभावों का उपयोग करके आप किसी आकार को प्रमुख बना सकते हैं, लेकिन ये [फ़िल्स](/slides/hi/php-java/shape-formatting/#gradient-fill) या outlines से अलग होते हैं। PowerPoint प्रभावों का उपयोग करके आप किसी आकार पर विश्वसनीय प्रतिबिंब, आकार की चमक फैलाना आदि बना सकते हैं।

![आकार प्रभाव](shape-effect.png)

PowerPoint छह प्रभाव प्रदान करता है जिन्हें आकारों पर लागू किया जा सकता है। आप एक आकार पर एक या अधिक प्रभाव लागू कर सकते हैं।

कुछ प्रभाव संयोजन दूसरों की तुलना में बेहतर दिखते हैं। इसलिए, PowerPoint **Preset** के तहत विकल्प प्रदान करता है। प्रीसेट विकल्प दो या अधिक प्रभावों का ऐसा संयोजन होते हैं जो अच्छी दिखते हैं। इस तरह, एक प्रीसेट का चयन करके आपको विभिन्न प्रभावों को परीक्षण या संयोजन करने में समय बर्बाद नहीं करना पड़ता।

Aspose.Slides [EffectFormat](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/) क्लास के तहत प्रॉपर्टीज़ और मेथड्स प्रदान करता है, जिससे आप PowerPoint प्रस्तुतियों में आकारों पर समान प्रभाव लागू कर सकते हैं।

## **छाया प्रभाव लागू करें**

Aspose.Slides for PHP via Java आकारों के लिए बाहरी और आंतरिक छायाओं का समर्थन करता है। आप उनके रंग, दिशा, दूरी, और ब्लर रेडियस को अपनी प्रस्तुतियों के डिज़ाइन के अनुसार अनुकूलित कर सकते हैं।

### **बाहरी छाया लागू करें**

स्लाइड पृष्ठभूमि के खिलाफ एक कार्ड या पैनल को प्रमुख बनाने के लिए बाहरी छाया का उपयोग करें। छाया आकार के किनारों से बाहर तक बढ़ती है, जिससे ऐसा प्रतीत होता है कि आकार स्लाइड से उठा हुआ है। अपने टेम्प्लेट की प्रकाश व्यवस्था और शैली के अनुसार रंग, दिशा, दूरी और ब्लर रेडियस को समायोजित करें।

यह PHP कोड दिखाता है कि कैसे आयत पर [outer shadow effect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getOuterShadowEffect) लागू किया जाए:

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

![छाया प्रभाव](shadow_effect.png)

#### **जब आकार घुमाया जाता है तो छाया दिशा को नियंत्रित करें**

डिफ़ॉल्ट रूप से, बाहरी छाया आकार के साथ घुमती है। विभिन्न घुमाव वाले आकारों को एक ही दिशा से प्रकाशित दिखाने के लिए, `false` के साथ [setRotateShadowWithShape](https://reference.aspose.com/slides/php-java/aspose.slides/outershadow/#setRotateShadowWithShape) को कॉल करें और उनकी छायाओं को समान दिशा देने के लिए [setDirection](https://reference.aspose.com/slides/php-java/aspose.slides/outershadow/#setDirection) का उपयोग करें।

उदाहरण दो नीले तीर बनाता है जिसमें ग्रे छायाएं 42 पॉइंट दाईं ओर (0°) ऑफसेट होती हैं। फिर स्लाइड को डुप्लिकेट करके दोनों तीरों को 90° clockwise घुमाया जाता है।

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

दूसरी स्लाइड पर, बायाँ तीर अपनी छाया नीचे की ओर डालता है, जबकि दायाँ तीर अभी भी अपनी छाया दाईं ओर डालता है। दोनों छायाओं की कॉन्फ़िगर की गई दिशा 0° बनी रहती है।

![PowerPoint rendering before and after a 90° rotation. Both shadows start on the right. After rotation, the shadow moves below the left arrow and stays to the right of the right arrow.](arrow-shadow-rotation.png)

### **आंतरिक छाया लागू करें**

किसी टेम्प्लेट की दृश्य शैली को दोहराते समय, कार्ड या पैनल को रिकॉज़्ड दिखाने के लिए आंतरिक छाया का उपयोग करें। बाहरी छाया आकार के बाहर विस्तारित होती है और उसे उठे हुए बनाती है, जबकि आंतरिक छाया किनारों के अंदर को छायांकित करती है।

[enableInnerShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#enableInnerShadowEffect) को कॉल करें, फिर [getInnerShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getInnerShadowEffect) द्वारा लौटाए गए छाया को कॉन्फ़िगर करें। बड़े ब्लर रेडियस मान नरम किनारे उत्पन्न करते हैं।

यह PHP उदाहरण हल्के नीले कार्ड पर गहरी ग्रे आंतरिक छाया बनाता है और इसे PPTX फ़ाइल के रूप में सेव करता है। छाया दिशा 225 डिग्री, दूरी 7 पॉइंट, और ब्लर रेडियस 6 पॉइंट है:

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

![हल्का नीला आयत आंतरिक छाया के साथ](inner_shadow_effect.png)

आंतरिक छाया हटाने के लिए, आकार के इफ़ेक्ट फ़ॉर्मेट पर [disableInnerShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disableInnerShadowEffect) को कॉल करें।

### **प्रीसेट छाया लागू करें, बदलें और हटाएं**

प्रीसेट छाया को सक्षम करने के लिए [enablePresetShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#enablePresetShadowEffect) को कॉल करें। किसी [PresetShadowType](https://reference.aspose.com/slides/php-java/aspose.slides/presetshadowtype/) को चुनने या उसी आकार पर अन्य शैली पर स्विच करने के लिए [setPreset](https://reference.aspose.com/slides/php-java/aspose.slides/presetshadow/#setPreset) का उपयोग करें। छाया को हटाने और फ़िल और आउटलाइन को बरकरार रखने के लिए [disablePresetShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disablePresetShadowEffect) को कॉल करें।

यह PHP उदाहरण पहले तीन चरणों के बाद आयत को क्लोन करता है ताकि आप एक ही स्लाइड पर चारों चरणों की तुलना कर सकें। दोनों छायाएं 10 पॉइंट ऑफसेट हैं। 225° दिशा पहली छाया को आयत के ऊपर और बाएँ रखती है, और 45° दिशा दूसरी छाया को नीचे और दाएँ रखती है।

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

| मूल | पहला प्रीसेट | दूसरा प्रीसेट | हटाने के बाद |
| :---: | :---: | :---: | :---: |
| ![कोई छाया नहीं](preset_shadow_original.png) | ![ऊपरी बायाँ ड्रॉप शैडो](preset_shadow_top_left.png) | ![निचला दायाँ ड्रॉप शैडो](preset_shadow_bottom_right.png) | ![हटाने के बाद कोई छाया नहीं](preset_shadow_removed.png) |

## **प्रतिबिंब प्रभाव लागू करें**

Aspose.Slides for PHP via Java में प्रतिबिंब प्रभाव लागू करने के लिए, आप आकारों पर दर्पण जैसी प्रतिबिंब जोड़ सकते हैं, दूरी, पारदर्शिता और आकार जैसे पैरामीटर समायोजित कर सकते हैं। यह प्रभाव आपकी प्रस्तुतियों की सौंदर्यता को बढ़ाता है, जिससे आकार अधिक परिष्कृत दिखते हैं। इसे सरल कोड के साथ जल्दी लागू किया जा सकता है, जिससे कई तत्वों में सुसंगत डिज़ाइन प्राप्त होता है।

यह PHP कोड दिखाता है कि कैसे आकार पर [reflection effect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getReflectionEffect) लागू किया जाए:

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

![प्रतिबिंब प्रभाव](reflection_effect.png)

### **प्रतिबिंब फेड को नियंत्रित करें**

[setStartPosAlpha](https://reference.aspose.com/slides/php-java/aspose.slides/reflection/#setStartPosAlpha) और [setEndPosAlpha](https://reference.aspose.com/slides/php-java/aspose.slides/reflection/#setEndPosAlpha) यह निर्धारित करते हैं कि फेड **कहाँ** शुरू और समाप्त होती है, ग्रेडिएंट के साथ दूरी के प्रतिशत के रूप में। [setStartReflectionOpacity](https://reference.aspose.com/slides/php-java/aspose.slides/reflection/#setStartReflectionOpacity) और [setEndReflectionOpacity](https://reference.aspose.com/slides/php-java/aspose.slides/reflection/#setEndReflectionOpacity) यह निर्धारित करते हैं कि उन स्थितियों पर प्रतिबिंब **कितना अपारदर्शी** है। उदाहरण के लिए, 0% और 50% स्थितियों तथा 80% और 0% अपारदर्शिता के साथ, प्रतिबिंब 80% अपारदर्शिता से शुरू होता है और ग्रेडिएंट के आधे रास्ते पर पूरी तरह पारदर्शी हो जाता है।

[setDirection](https://reference.aspose.com/slides/php-java/aspose.slides/reflection/#setDirection) वह कोण सेट करता है जिससे प्रतिबिंब आकार से ऑफसेट होता है। [setFadeDirection](https://reference.aspose.com/slides/php-java/aspose.slides/reflection/#setFadeDirection) वह कोण सेट करता है जिसके साथ अपारदर्शिता बदलती है। उदाहरण सभी पाँच प्रतिबिंबों को उनके आयतों के नीचे रखता है और उनका स्केल, दूरी, और ब्लर समान रखता है।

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

    // प्रारंभिक स्थिति (%), अंतिम स्थिति (%), प्रारंभिक अपारदर्शिता (%), अंतिम अपारदर्शिता (%), फेड कोण (डिग्री).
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

![पाँच लेबल किए गए आयत एक पंक्ति में। पहले चार प्रतिबिंब नीचे की ओर फेड होते हैं और अंतिम दाईं ओर फेड होता है।](reflection_fade.png)

चित्र बाएं से दाएं तक पाँच सेटिंग्स दिखाता है।

- **Baseline.** अपारदर्शिता 80% से 0% तक पूरे प्रतिबिंब की ऊँचाई पर घटती है।
- **Later start.** ऊपरी आधा 80% अपारदर्शिता पर रहता है। फेड आधे रास्ते से शुरू होती है।
- **Earlier end.** प्रतिबिंब आधे रास्ते पर 0% अपारदर्शिता तक पहुँचता है, जिससे निचला आधा पारदर्शी रह जाता है।
- **Different opacities.** फेड पूरे ऊँचाई पर फैला है, 50% अपारदर्शिता से शुरू होकर 25% पर समाप्त, इसलिए निचला किनारा दृश्यमान रहता है।
- **Horizontal fade.** दाएँmost आयत को बाएँmost बेसलाइन आयत से तुलना करें। दोनों प्रतिबिंब 90° नीचे ऑफसेट हैं। फेड कोण को 90° से 0° करने से ग्रेडिएंट दाईं ओर मुड़ जाता है।

## **ग्लो प्रभाव लागू करें**

Aspose.Slides for PHP via Java में आकार पर ग्लो प्रभाव लागू करने के लिए, आप आकारों के आसपास एक नरम, चमकदार आभा जोड़ सकते हैं, रंग और आकार जैसे गुणों को समायोजित कर सकते हैं। यह प्रभाव आकारों को प्रमुख बनाता है और आपके प्रस्तुतिकरण में आकर्षक दृश्य तत्व जोड़ता है। न्यूनतम कोड के साथ इसे लागू करना आसान है, जिससे आपकी स्लाइड्स का समग्र रूप सुधरता है।

यह PHP कोड दिखाता है कि कैसे आकार पर [glow effect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getGlowEffect) लागू किया जाए:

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

![ग्लो प्रभाव](glow_effect.png)

## **सॉफ्ट एजेस प्रभाव लागू करें**

Aspose.Slides for PHP via Java में सॉफ्ट एजेस प्रभाव लागू करने के लिए, आप आकार के किनारों के आसपास एक मुलायम, धुंधला संक्रमण बना सकते हैं। यह प्रभाव अधिक सूक्ष्म और परिष्कृत दिखावट जोड़ता है, जो डिज़ाइन के लिए उपयुक्त है जहाँ हल्की, नरम उपस्थिति चाहिए। आप आसानी से रेडियस जैसे पैरामीटर समायोजित करके विभिन्न आकारों में वांछित प्रभाव प्राप्त कर सकते हैं।

यह PHP कोड दिखाता है कि कैसे आकार पर [soft edges effect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getSoftEdgeEffect) लागू किया जाए:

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

![सॉफ्ट एजेस प्रभाव](soft_edges_effect.png)

## **ब्लर प्रभाव लागू करें**

आकार ब्लर का उपयोग करके आकार की फ़िल और आउटलाइन को नरम किया जा सकता है जबकि आकार को संपादन योग्य रखा जाता है। आकार के इफ़ेक्ट फ़ॉर्मेट पर [setBlurEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#setBlurEffect) को कॉल करें। रेडियस पॉइंट्स (1/72 इंच) में मापा जाता है: एक गैर-नकारात्मक मान उपयोग करें, जहाँ बड़े मान अधिक मजबूत ब्लर बनाते हैं। शून्य रेडियस वाला प्रभाव मूल रूप से अपरिवर्तित रहता है।

[getGrow](https://reference.aspose.com/slides/php-java/aspose.slides/blur/#getGrow) सेटिंग प्रभाव के दृश्यमान बॉउंड्स को नियंत्रित करती है। `false` के साथ, ब्लर मूल पेंट किए गए बॉउंड्स तक सीमित रहता है, जिसमें आउटलाइन भी शामिल है। `true` के साथ, ब्लर उन बॉउंड्स से बाहर भी विस्तारित हो सकता है। कोई भी सेटिंग आकार की स्थिति या आयाम को नहीं बदलती।

नीचे की तुलना में पूरी तरह समान फ़िल, आउटलाइन और आकार आयाम उपयोग किए गए हैं। शीर्ष पंक्ति में `grow = false` है; नीचे की पंक्ति में `grow = true` है।

![Original rectangle compared with blur radii of 5 and 15 points, with grow disabled and enabled](shape_blur_comparison.png)

यह PHP उदाहरण एक नारंगी आयत को डार्क ब्लू आउटलाइन के साथ बनाता है, 5 पॉइंट ब्लर लागू करता है, फिर फिर से [setBlurEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#setBlurEffect) को कॉल करके 15 पॉइंट ब्लर पर अपडेट करता है। दोनों ब्लर स्थितियों को सेव करता है, फिर [disableBlurEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disableBlurEffect) को कॉल करके ब्लर के बिना आकार को सेव करता है।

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

आकार ब्लर फ़िल और आउटलाइन दोनों को प्रभावित करता है। सॉफ्ट एजेस प्रभाव आकार के किनारों को फेड करता है, जबकि शैडो ब्लर केवल शैडो को नरम करता है। इमेज ट्रांसफ़ॉर्मेशन प्रभाव इमेज कंटेंट पर लागू होते हैं; यह उदाहरण आकार को इमेज में बदलें बिना सीधे आकार के इफ़ेक्ट फ़ॉर्मेट पर ब्लर लागू करता है।

## **फ़िल ओवरले लागू करें**

एक आकार की [getFillFormat](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getFillFormat) मेथड उसकी बेस फ़िल सेटिंग्स लौटाती है। द्वितीयक फ़िल जोड़ने के लिए [enableFillOverlayEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#enableFillOverlayEffect) को कॉल करें। ओवरले पर वापस लौटाए गए [getFillOverlayEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getFillOverlayEffect) के द्वारा प्राप्त ओवरले पर [getFillFormat](https://reference.aspose.com/slides/php-java/aspose.slides/filloverlay/#getFillFormat) को कॉल करके ओवरले रंग सेट करें। उसकी [setBlend](https://reference.aspose.com/slides/php-java/aspose.slides/filloverlay/#setBlend) मेथड एक [FillBlendMode](https://reference.aspose.com/slides/php-java/aspose.slides/fillblendmode/) मान लेती है जो दो फ़िलों के संयोजन को नियंत्रित करती है।

उदाहरण तुलना के लिए मूल नीला आयत रखता है। एक कॉपी पर ठोस कोरल ओवरले लागू करता है, फिर अगली कॉपी पर केवल ब्लेंड मोड बदलता है। अंतिम कॉपी पर [disableFillOverlayEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disableFillOverlayEffect) ओवरले को हटाता है जिससे बेस फ़िल फिर प्रदर्शित हो जाता है।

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

PowerPoint में, `Multiply` नीले आयत को गहरा करता है और `Screen` उसे हल्का करता है। ओवरले हटाने के बाद, अंतिम आयत मूल के समान दिखती है।

![Four rectangles in PowerPoint, from left to right: original blue, darkened with Multiply, lightened with Screen, and blue again after removing the overlay](fill_overlay_comparison.png)

## **FAQ**

**क्या मैं एक ही आकार पर कई प्रभाव लागू कर सकता हूं?**

हां, आप एक ही आकार पर विभिन्न प्रभाव जैसे छाया, प्रतिबिंब और ग्लो को संयोजित करके अधिक गतिशील रूप बना सकते हैं।

**मैं किन आकारों पर प्रभाव लागू कर सकता हूं?**

आप विभिन्न आकारों पर प्रभाव लागू कर सकते हैं, जिनमें ऑटोषेप्स, चार्ट, टेबल, चित्र, SmartArt ऑब्जेक्ट, OLE ऑब्जेक्ट आदि शामिल हैं।

**क्या मैं समूहित आकारों पर प्रभाव लागू कर सकता हूं?**

हां, आप समूहित आकारों पर प्रभाव लागू कर सकते हैं। प्रभाव पूरे समूह पर लागू होगा।