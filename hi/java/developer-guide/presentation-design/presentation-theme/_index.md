---
title: जावा में प्रेज़ेंटेशन थीम प्रबंधित करें
linktitle: प्रेज़ेंटेशन थीम
type: docs
weight: 10
url: /hi/java/presentation-theme/
keywords:
- PowerPoint थीम
- प्रेज़ेंटेशन थीम
- स्लाइड थीम
- थीम सेट करें
- थीम बदलें
- थीम प्रबंधित करें
- बाहरी थीम
- THMX
- थीम रंग
- अतिरिक्त पैलेट
- थीम फ़ॉन्ट
- थीम शैली
- थीम प्रभाव
- PowerPoint
- OpenDocument
- प्रेज़ेंटेशन
- Java
- Aspose.Slides
description: "Aspose.Slides for Java में मास्टर प्रेज़ेंटेशन थीम्स ताकि आप निरंतर ब्रांडिंग के साथ PowerPoint फ़ाइलें बना, अनुकूलित और परिवर्तित कर सकें।"
---
## **परिचय**

एक प्रेज़ेंटेशन थीम रंगों, फ़ॉन्ट्स, बैकग्राउंड शैलियों, भरावों, रेखाओं और प्रभावों का समन्वित सेट निर्धारित करती है। थीम-सेवन वस्तुएँ इन साझा परिभाषाओं को संदर्भित करती हैं न कि प्रत्येक दृश्य गुण को स्थिर मान के रूप में संग्रहीत करती हैं, इसलिए थीम परिवर्तन कई वस्तुओं को एक साथ अपडेट कर सकता है।

Aspose.Slides में, प्रेज़ेंटेशन‑स्तर की थीम उपलब्ध है [Presentation.getMasterTheme](https://reference.aspose.com/slides/java/com.aspose.slides/presentation/) के माध्यम से। एक प्रेज़ेंटेशन में नीचे स्तरों पर भी थीम ओवरराइड हो सकता है। एक मास्टर [MasterThemeManager.getOverrideTheme](https://reference.aspose.com/slides/java/com.aspose.slides/masterthememanager/) के द्वारा प्रेज़ेंटेशन थीम को ओवरराइड कर सकता है, जबकि लेआउट या व्यक्तिगत स्लाइड अपने विरासत में मिली थीम को [BaseOverrideThemeManager.getOverrideTheme](https://reference.aspose.com/slides/java/com.aspose.slides/baseoverridethememanager/) द्वारा ओवरराइड कर सकते हैं। व्यवहार में, किसी स्लाइड के लिए प्रभावी थीम इस विरासत श्रृंखला के माध्यम से निर्धारित की जाती है: प्रेज़ेंटेशन थीम, मास्टर ओवरराइड, लेआउट ओवरराइड, और स्लाइड ओवरराइड।

![थीम घटक: रंग, फ़ॉन्ट, बैकग्राउंड शैलियाँ और प्रभाव](theme-constituents.png)

नीचे दिए गये भाग सबसे सामान्य थीम कार्यप्रवाह दिखाते हैं: थीम का निरीक्षण, रंग और फ़ॉन्ट बदलना, थीम कॉपी या लागू करना, बैकग्राउंड और इफ़ेक्ट शैलियों को अपडेट करना, और विरासत व ओवरराइड के समाधान के बाद प्रभावी मूल्यों को पढ़ना।

## **एक थीम का निरीक्षण करें**

[MasterTheme](https://reference.aspose.com/slides/java/com.aspose.slides/mastertheme/) ऑब्जेक्ट थीम की रंग योजना, फ़ॉन्ट योजना, और फ़ॉर्मेट योजना को क्रमशः [MasterTheme.getColorScheme](https://reference.aspose.com/slides/java/com.aspose.slides/mastertheme/), [MasterTheme.getFontScheme](https://reference.aspose.com/slides/java/com.aspose.slides/mastertheme/), और [MasterTheme.getFormatScheme](https://reference.aspose.com/slides/java/com.aspose.slides/mastertheme/) द्वारा उजागर करता है। इन्हें बदलने से पहले इन संग्रहों का निरीक्षण करना विशेष रूप से उपयोगी होता है जब प्रेज़ेंटेशन बाहरी स्रोत से आता है क्योंकि शैली प्रविष्टियों की संख्या और सामग्री भिन्न हो सकती है।

निम्न उदाहरण मुख्य थीम गुण पढ़ता है और बताता है कि थीम में कितनी बैकग्राउंड, भराव, रेखा और प्रभाव शैलियां संग्रहीत हैं:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("input.pptx");
try {
    IMasterTheme theme = presentation.getMasterTheme();
    System.out.println("Theme name: " + theme.getName());
    System.out.println("Accent 1: " + theme.getColorScheme().getAccent1().getColor());
    System.out.println("Major Latin font: " + theme.getFontScheme().getMajor().getLatinFont().getFontName());
    System.out.println("Minor Latin font: " + theme.getFontScheme().getMinor().getLatinFont().getFontName());
    System.out.println("Background fill styles: " + theme.getFormatScheme().getBackgroundFillStyles().size());
    System.out.println("Fill styles: " + theme.getFormatScheme().getFillStyles().size());
    System.out.println("Line styles: " + theme.getFormatScheme().getLineStyles().size());
    System.out.println("Effect styles: " + theme.getFormatScheme().getEffectStyles().size());
} finally {
    presentation.dispose();
}
```

यदि कोई फ़ाइल कई मास्टर उपयोग करती है, तो यह न मानें कि हर स्लाइड की वही प्रभावी थीम है। स्लाइड से जुड़े मास्टर का निरीक्षण करें, और जब लेआउट या स्लाइड ओवरराइड मौजूद हों तो इस लेख में बाद में दिखाए गए प्रभावी‑थीम कार्यप्रवाह का प्रयोग करें।

### **किसी विशिष्ट रंग के लिए प्रभावी भराव और रेखा शैलियों को प्राप्त करें**

थीम शैलियों की तुलना बिना उन्हें आकारों पर लागू किए करने के लिए, स्लाइड के थीम मैनेजर पर [createThemeEffective](https://reference.aspose.com/slides/java/com.aspose.slides/baseoverridethememanager/#createThemeEffective--) को कॉल करें। परिणामस्वरूप थीम की [getFormatScheme](https://reference.aspose.com/slides/java/com.aspose.slides/ithemeeffectivedata/#getFormatScheme--) का उपयोग करके [getFillStyles](https://reference.aspose.com/slides/java/com.aspose.slides/iformatschemeeffectivedata/#getFillStyles-java.awt.Color-) और [getLineStyles](https://reference.aspose.com/slides/java/com.aspose.slides/iformatschemeeffectivedata/#getLineStyles-java.awt.Color-) को कॉल करें।

दोनों विधियाँ `styleColor` का उपयोग करके आपूर्ति किए गए मान पर निर्भर रंगों को हल करती हैं। थीम हल्के या गहरे शेड उत्पन्न करने के लिए परिवर्तन लागू कर सकता है। स्थिर रंग अपरिवर्तित रह सकते हैं।

निम्न उदाहरण नई प्रेज़ेंटेशन की डिफ़ॉल्ट थीम में लाल और नीले का उपयोग करके भराव और रेखा शैलियों की तुलना करता है।

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IThemeEffectiveData theme = slide.getThemeManager().createThemeEffective();
    IFormatSchemeEffectiveData scheme = theme.getFormatScheme();

    for (Color styleColor : new Color[] { Color.RED, Color.BLUE }) {
        System.out.println("Style color: " + styleColor);

        for (IFillFormatEffectiveData fill : scheme.getFillStyles(styleColor)) {
            System.out.println("Fill type: " + fill.getFillType());

            if (fill.getFillType() == FillType.Solid) {
                System.out.println("  Color: " + fill.getSolidFillColor());
            } else if (fill.getFillType() == FillType.Gradient) {
                for (IGradientStopEffectiveData stop : fill.getGradientFormat().getGradientStops()) {
                    System.out.println("  Gradient stop color: " + stop.getColor());
                }
            }
        }

        for (ILineFormatEffectiveData line : scheme.getLineStyles(styleColor)) {
            ILineFillFormatEffectiveData fill = line.getFillFormat();
            System.out.println("Line width: " + line.getWidth() + " pt, fill type: " + fill.getFillType());

            if (fill.getFillType() == FillType.Solid) {
                System.out.println("  Color: " + fill.getSolidFillColor());
            } else if (fill.getFillType() == FillType.Gradient) {
                for (IGradientStopEffectiveData stop : fill.getGradientFormat().getGradientStops()) {
                    System.out.println("  Gradient stop color: " + stop.getColor());
                }
            }
        }
    }
} finally {
    presentation.dispose();
}
```

डिफ़ॉल्ट थीम में, लाल से नीला बदलने से ठोस भराव रंग, ग्रेडिएंट स्टॉप रंग, और रेखा रंग बदलते हैं। रेखा की चौड़ाइयाँ 0.75, 2, और 3 पॉइंट पर समान रहती हैं। अन्य थीम अलग परिणाम दे सकती हैं।

ये विधियाँ थीम शैलियों को प्रभावी रूप से निरीक्षण करती हैं बिना थीम बदले या आकारों पर शैलियों को सौंपे। स्थानीय फ़ॉर्मेटिंग इन शैलियों को ओवरराइड कर सकती है। किसी आकार की अंतिम उपस्थिति का निरीक्षण करने के लिए देखें [Shape Effective Properties](/slides/hi/java/shape-effective-properties/)।

## **थीम रंग बदलें**

थीम‑सेवन भराव, रेखाएँ, और टेक्स्ट [SchemeColor](https://reference.aspose.com/slides/java/com.aspose.slides/schemecolor/) enumeration से एक तार्किक रंग संदर्भित कर सकते हैं। जब आप [IColorScheme](https://reference.aspose.com/slides/java/com.aspose.slides/icolorscheme/) में संबंधित प्रविष्टि बदलते हैं, तो सभी वस्तुएँ जो अभी भी उस थीम रंग को संदर्भित कर रही हैं, नई मान के विरुद्ध हल हो जाती हैं। सीधे RGB रंग प्रयोग करने वाली वस्तुएँ थीम‑रंग अपडेट से नहीं बदलतीं।

निम्न एंड‑टू‑एंड उदाहरण एक आकार बनाता है जो `Accent4` का उपयोग करता है, थीम के `Accent4` रंग को लाल में बदलता है, प्रेज़ेंटेशन सहेजता है, पुनः खोलता है, और प्रभावी भराव रंग को प्रिंट करता है:

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 10, 10, 100, 100);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setSchemeColor(SchemeColor.Accent4);

    presentation.getMasterTheme().getColorScheme().getAccent4().setColor(Color.RED);

    presentation.save("theme-color.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

Presentation savedPresentation = new Presentation("theme-color.pptx");
try {
    ISlide savedSlide = savedPresentation.getSlides().get_Item(0);

    IShape savedShape = savedSlide.getShapes().get_Item(0);
    IFillFormatEffectiveData effectiveFill = savedShape.getFillFormat().getEffective();
    System.out.println("Effective fill color: " + effectiveFill.getSolidFillColor());
} finally {
    savedPresentation.dispose();
}
```

चूँकि आयत `Accent4` से लिंक्ड रहती है, थीम बदलने के बाद उसका दृश्य रंग लाल हो जाता है। यदि आप आकार पर सीधे रंग सेट कर देते हैं, तो बाद में `Accent4` में परिवर्तन उस भराव को नहीं प्रभावित करेंगे।

### **अतिरिक्त पैलेट से रंग उपयोग करें**

PowerPoint थीम रंग से हल्के और गहरे रूपांतरों को उत्पन्न करता है। Aspose.Slides इन रूपांतरणों को [ColorTransformOperation](https://reference.aspose.com/slides/java/com.aspose.slides/colortransformoperation/) enumeration के माध्यम से उजागर करता है।

![मुख्य थीम रंग और अतिरिक्त पैलेट से उत्पन्न हल्के‑गहरे रंग](additional-palette-colors.png)

**1** - मुख्य थीम रंग।

**2** - मुख्य थीम रंगों से उत्पन्न हल्के व गहरे रूपांतर।

निम्न उदाहरण `Accent4` पर आधारित छह आयत बनाता है, उनमें से पाँच पर ल्यूमिनेंस रूपांतरण लागू करता है, और परिणाम सहेजता है:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape1 = slide.getShapes().addAutoShape(ShapeType.Rectangle, 10, 10, 50, 50);
    shape1.getFillFormat().setFillType(FillType.Solid);
    shape1.getFillFormat().getSolidFillColor().setSchemeColor(SchemeColor.Accent4);

    IShape shape2 = slide.getShapes().addAutoShape(ShapeType.Rectangle, 10, 70, 50, 50);
    shape2.getFillFormat().setFillType(FillType.Solid);
    shape2.getFillFormat().getSolidFillColor().setSchemeColor(SchemeColor.Accent4);
    shape2.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.MultiplyLuminance, 0.2f);
    shape2.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.AddLuminance, 0.8f);

    IShape shape3 = slide.getShapes().addAutoShape(ShapeType.Rectangle, 10, 130, 50, 50);
    shape3.getFillFormat().setFillType(FillType.Solid);
    shape3.getFillFormat().getSolidFillColor().setSchemeColor(SchemeColor.Accent4);
    shape3.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.MultiplyLuminance, 0.4f);
    shape3.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.AddLuminance, 0.6f);

    IShape shape4 = slide.getShapes().addAutoShape(ShapeType.Rectangle, 10, 190, 50, 50);
    shape4.getFillFormat().setFillType(FillType.Solid);
    shape4.getFillFormat().getSolidFillColor().setSchemeColor(SchemeColor.Accent4);
    shape4.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.MultiplyLuminance, 0.6f);
    shape4.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.AddLuminance, 0.4f);

    IShape shape5 = slide.getShapes().addAutoShape(ShapeType.Rectangle, 10, 250, 50, 50);
    shape5.getFillFormat().setFillType(FillType.Solid);
    shape5.getFillFormat().getSolidFillColor().setSchemeColor(SchemeColor.Accent4);
    shape5.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.MultiplyLuminance, 0.75f);

    IShape shape6 = slide.getShapes().addAutoShape(ShapeType.Rectangle, 10, 310, 50, 50);
    shape6.getFillFormat().setFillType(FillType.Solid);
    shape6.getFillFormat().getSolidFillColor().setSchemeColor(SchemeColor.Accent4);
    shape6.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.MultiplyLuminance, 0.5f);

    presentation.save("theme-color-palette.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

ये रूपांतरण थीम रंग पर आधारित रहते हैं। यदि बाद में `Accent4` बदलता है, तो परिवर्तित रंग नए `Accent4` मान से पुनः गणना किए जायेंगे।

### **`SchemeColor` मानों को `IColorScheme` स्लॉट्स से मैप करें**

[SchemeColor](https://reference.aspose.com/slides/java/com.aspose.slides/schemecolor/) enumeration `Text1`, `Background1`, `Text2`, और `Background2` का उपयोग करता है, जबकि [IColorScheme](https://reference.aspose.com/slides/java/com.aspose.slides/icolorscheme/) समान थीम स्लॉट्स को `Dark1`, `Light1`, `Dark2`, और `Light2` के रूप में उजागर करता है। मैपिंग स्थिर है:

* `Text1` = `Dark1`
* `Background1` = `Light1`
* `Text2` = `Dark2`
* `Background2` = `Light2`

ये समान थीम स्लॉट के वैकल्पिक नाम हैं; इन्हें किसी रूपांतरणीय मान के रूप में नहीं माना जाता।

## **थीम फ़ॉन्ट बदलें**

एक थीम फ़ॉन्ट योजना में हेडिंग्स के लिए प्रमुख फ़ॉन्ट सेट और बॉडी टेक्स्ट के लिए लघु फ़ॉन्ट सेट होता है। [IFontScheme.getMajor](https://reference.aspose.com/slides/java/com.aspose.slides/ifontscheme/) और [IFontScheme.getMinor](https://reference.aspose.com/slides/java/com.aspose.slides/ifontscheme/) विधियाँ इन सेटों को उजागर करती हैं।

PowerPoint‑संगत थीम फ़ॉन्ट पहचानकर्ता टेक्स्ट फ़ॉर्मेटिंग में उपयोग किए जा सकते हैं:

* `+mn‑lt` - बॉडी फ़ॉन्ट लैटिन (Minor Latin Font)
* `+mj‑lt` - हेडिंग फ़ॉन्ट लैटिन (Major Latin Font)
* `+mn‑ea` - बॉडी फ़ॉन्ट ईस्ट एशियान (Minor East Asian Font)
* `+mj‑ea` - हेडिंग फ़ॉन्ट ईस्ट एशियान (Major East Asian Font)
* `+mn‑cs` - बॉडी फ़ॉन्ट कॉम्प्लेक्स स्क्रिप्ट (Minor Complex Script Font)
* `+mj‑cs` - हेडिंग फ़ॉन्ट कॉम्प्लेक्स स्क्रिप्ट (Major Complex Script Font)

निम्न उदाहरण एक हेडिंग बनाता है जो प्रमुख लैटिन थीम फ़ॉन्ट का उपयोग करता है और एक बॉडी लाइन जो लघु लैटिन थीम फ़ॉन्ट का उपयोग करती है। फिर यह थीम फ़ॉन्ट बदलता है और परिणाम सहेजता है:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape heading = slide.getShapes().addAutoShape(ShapeType.Rectangle, 40, 40, 500, 60);
    heading.getTextFrame().setText("Theme heading");
    heading.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0).getPortionFormat().setLatinFont(new FontData("+mj-lt"));

    IAutoShape body = slide.getShapes().addAutoShape(ShapeType.Rectangle, 40, 120, 500, 60);
    body.getTextFrame().setText("Theme body text");
    body.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0).getPortionFormat().setLatinFont(new FontData("+mn-lt"));

    presentation.getMasterTheme().getFontScheme().getMajor().setLatinFont(new FontData("Aptos Display"));
    presentation.getMasterTheme().getFontScheme().getMinor().setLatinFont(new FontData("Arial"));

    presentation.save("theme-fonts.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

हेडिंग प्रमुख फ़ॉन्ट का अनुसरण करती है और बॉडी टेक्स्ट लघु फ़ॉन्ट का। यदि कोई फ़ॉन्ट नाम स्पष्ट रूप से दिया गया है, तो थीम फ़ॉन्ट योजना बदलने पर वह स्वचालित रूप से नहीं बदलेगा।

मुख्य और लघु फ़ॉन्ट संग्रह में व्यक्तिगत लेखन प्रणालियों (जैसे Cyrillic, Arabic, Japanese, Georgian, Thaana) के लिए फ़ॉन्ट मानचित्रण भी हो सकते हैं। निरीक्षण, जोड़ने, बदलने या हटाने के लिये देखें [Script‑Specific Theme Fonts](/slides/hi/java/script-specific-font-mappings/)।

{{% alert color="info" title="Tip" %}}

प्रेज़ेंटेशन फ़ॉन्ट के बारे में अधिक जानकारी के लिये देखें [PowerPoint Fonts](/slides/hi/java/powerpoint-fonts/)।

{{% /alert %}}

### **थीम फ़ॉन्ट संदर्भों को हल करें**

जब टेक्स्ट का निरीक्षण किया जाता है, तो [IFontData.getFontName](https://reference.aspose.com/slides/java/com.aspose.slides/ifontdata/#getFontName--) थीम संदर्भ जैसे `+mn‑lt` लौट सकता है बजाय फ़ॉन्ट परिवार नाम के। इसे हल करने के लिये उपयुक्त [IThemeEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ithemeeffectivedata/) के साथ [IFontData.getFontName](https://reference.aspose.com/slides/java/com.aspose.slides/ifontdata/#getFontName-com.aspose.slides.IThemeEffectiveData-) को कॉल करें। `+mj` और `+mn` उपसर्ग प्रमुख और लघु फ़ॉन्ट सेट चुनते हैं; `-lt`, `-ea`, और `-cs` प्रत्यय क्रमशः लैटिन, ईस्ट एशियान, और कॉम्प्लेक्स स्क्रिप्ट फ़ॉन्ट चुनते हैं।

वह ऑब्जेक्ट जिसके थीम लागू होती है, उसके लिए [IThemeable.createThemeEffective](https://reference.aspose.com/slides/java/com.aspose.slides/ithemeable/#createThemeEffective--) को कॉल कर प्रभावी थीम प्राप्त करें। सामान्य टेक्स्ट वाले स्लाइड के लिये इस विधि को स्लाइड पर कॉल करें ताकि संदर्भ में स्लाइड की विरासत थीम और स्थानीय ओवरराइड शामिल हों। लेआउट या मास्टर स्वयं का निरीक्षण करते समय उनकी अपनी प्रभावी थीम उपयोग करें। यह न मानें कि पहले मास्टर की थीम सभी स्लाइड पर लागू है।

निम्न उदाहरण एक टेक्स्ट पार्ट बनाता है जो स्पष्ट रूप से लघु लैटिन फ़ॉन्ट को संदर्भित करता है। यह [IOverrideTheme.initFontSchemeFromInherited](https://reference.aspose.com/slides/java/com.aspose.slides/ioverridetheme/#initFontSchemeFromInherited--) के द्वारा स्लाइड फ़ॉन्ट योजना को आरम्भ करता है और प्रमुख एवं लघु लैटिन फ़ॉन्ट परिवार को क्रमशः `Arial` और `Calibri` सेट करता है, ताकि इनपुट फ़ाइल के बिना परिणाम पुनरुत्पादित हो सके।

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IOverrideTheme theme = slide.getThemeManager().getOverrideTheme();
    theme.initFontSchemeFromInherited();
    theme.getFontScheme().getMajor().setLatinFont(new FontData("Arial"));
    theme.getFontScheme().getMinor().setLatinFont(new FontData("Calibri"));

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 60);
    shape.getTextFrame().setText("Text using the minor theme font");

    IPortion portion = shape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0);
    portion.getPortionFormat().setLatinFont(new FontData("+mn-lt"));

    IFontData font = portion.getPortionFormat().getLatinFont();
    IThemeEffectiveData effectiveTheme = slide.createThemeEffective();
    System.out.println(font.getFontName() + " -> " + font.getFontName(effectiveTheme));

    FontData explicitFont = new FontData("Verdana");
    System.out.println(explicitFont.getFontName() + " -> " + explicitFont.getFontName(effectiveTheme));
} finally {
    presentation.dispose();
}
```

आउटपुट `+mn‑lt -> Calibri` के बाद `Verdana -> Verdana` दिखाता है। संग्रहीत संदर्भ अपरिवर्तित रहता है, जबकि स्पष्ट फ़ॉन्ट नाम जैसा है वैसा ही लौटाया जाता है। यदि पार्ट `+mj‑lt` इस्तेमाल करता, तो यह इस थीम में `Arial` को हल करता।

थीम संदर्भ को हल करने से वह फ़ॉन्ट परिवार मिलता है जो थीम द्वारा निर्दिष्ट है। यह फ़ॉन्ट उपलब्धता या रेंडरिंग के दौरान फ़ॉन्ट फ़ाइल चयन/ग्लिफ फॉलबैक को नहीं जाँचता। इन अलग चरणों के लिये देखें [Font Selection Sequence](/slides/hi/java/font-selection-sequence/) और [Font Substitution](/slides/hi/java/font-substitution/)।

## **थीम कॉपी या लागू करें**

नीचे के कार्यप्रवाह विभिन्न थीम‑संबंधी समस्याओं को हल करते हैं।

### **बाहरी थीम को मास्टर‑निर्भर स्लाइड्स पर लागू करें**

जब आपके पास PowerPoint थीम फ़ाइल (`.thmx`) हो और आप किसी विशेष मास्टर पर निर्भर सभी स्लाइड को पुनः‑शैली देना चाहें, तब उपयोग करें [IMasterSlide.applyExternalThemeToDependingSlides](https://reference.aspose.com/slides/java/com.aspose.slides/imasterslide/)。 पहले [Presentation.getMasters](https://reference.aspose.com/slides/java/com.aspose.slides/presentation/) संग्रह से मास्टर चुनें, जो [IMasterSlideCollection](https://reference.aspose.com/slides/java/com.aspose.slides/imasterslidecollection/) लागू करता है, और मेथड को थीम फ़ाइल पाथ पास करें।

विधि निम्न कार्य करती है:

1. चयनित मास्टर के आधार पर नया मास्टर स्लाइड बनाती है।
1. बाहरी थीम को नए मास्टर पर लागू करती है।
1. उन सभी स्लाइड को नया मास्टर असाइन करती है जो पहले चयनित मास्टर पर निर्भर थे।
1. नया बनाया गया [IMasterSlide](https://reference.aspose.com/slides/java/com.aspose.slides/imasterslide/) लौटाती है।

निम्न उदाहरण पहली मास्टर पर निर्भर स्लाइड्स को बाहरी थीम लागू करता है और प्रेज़ेंटेशन को सहेजता है:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("presentation.pptx");
try {
    IMasterSlide selectedMaster = presentation.getMasters().get_Item(0);

    IMasterSlide themedMaster = selectedMaster.applyExternalThemeToDependingSlides("corporate-theme.thmx");
    System.out.println("Created master: " + themedMaster.getName());

    presentation.save("presentation-with-external-theme.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

अमान्य, भ्रष्ट, या असमर्थित थीम से [PptxReadException](https://reference.aspose.com/slides/java/com.aspose.slides/pptxreadexception/) उत्पन्न हो सकता है। उपयोगकर्ता द्वारा प्रदान किए गये पाथ की वैधता जांचें, फ़ाइल‑सिस्टम एक्सेस त्रुटियों को संभालें, और थीम सफलतापूर्वक लागू होने के बाद ही प्रेज़ेंटेशन सहेजें।

केवल वही स्लाइड पुनः‑असाइन होती हैं जो चयनित मास्टर पर निर्भर थीं। अन्य मास्टर से जुड़ी स्लाइड अपने मौजूदा मास्टर और थीम बनाए रखती हैं। थीम‑सेवन रंग, फ़ॉन्ट, भराव, रेखा, बैकग्राउंड और प्रभाव बाहरी थीम के विरुद्ध हल किए जाते हैं। सीधे असाइन किए गये रंग, फ़ॉन्ट, भराव आदि संभवतः अपरिवर्तित रह सकते हैं। लेआउट‑स्तर और स्लाइड‑स्तर के ओवरराइड नए मास्टर से विरासत मूल्यों पर प्राथमिकता ले सकते हैं।

थीम में ऐसे फ़ॉन्ट संदर्भ हो सकते हैं जो रन‑टाइम वातावरण में उपलब्ध न हों। स्थिर रेंडरिंग व निर्यात के लिये आवश्यक फ़ॉन्ट स्थापित करें, उन्हें [custom font sources](/slides/hi/java/custom-font/) के माध्यम से उपलब्ध कराएँ, या [font substitution](/slides/hi/java/font-substitution/) को कॉन्फ़िगर करें।

यह एक सीधा मास्टर‑स्तर कार्यप्रवाह है: विधि `.thmx` फ़ाइल पाथ लेती है और स्लाइड‑स्तर या लेआउट‑स्तर के थीम ओवरराइड को मैन्युअल रूप से बनाने की आवश्यकता नहीं होती।

### **बहु‑मास्टर प्रेज़ेंटेशन में विभिन्न बाहरी थीम लागू करें**

जब संबंधित मास्टर पहले से ज्ञात न हो, तब प्रतिनिधि स्लाइड से [ISlide.getLayoutSlide](https://reference.aspose.com/slides/java/com.aspose.slides/islide/) और [ILayoutSlide.getMasterSlide](https://reference.aspose.com/slides/java/com.aspose.slides/ilayoutslide/) के द्वारा प्राप्त करें। थीम लागू करने से पहले मूल मास्टर संदर्भों को संग्रहीत करें क्योंकि प्रत्येक कॉल प्रेज़ेंटेशन में एक नया मास्टर बनाती है।

निम्न उदाहरण दो भागों की स्लाइड्स से उनके मास्टर ढूँढ़ता है और प्रत्येक समूह पर अलग बाहरी थीम लागू करता है:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("multi-master-presentation.pptx");
try {
    if (presentation.getSlides().size() < 5) {
        System.out.println("The presentation does not contain the expected representative slides.");
    } else {
        IMasterSlide firstGroupMaster = presentation.getSlides().get_Item(0).getLayoutSlide().getMasterSlide();
        IMasterSlide secondGroupMaster = presentation.getSlides().get_Item(4).getLayoutSlide().getMasterSlide();

        if (firstGroupMaster.getSlideId() == secondGroupMaster.getSlideId()) {
            System.out.println("The representative slides use the same master.");
        } else {
            IMasterSlide firstThemedMaster = firstGroupMaster.applyExternalThemeToDependingSlides("blue-theme.thmx");
            IMasterSlide secondThemedMaster = secondGroupMaster.applyExternalThemeToDependingSlides("green-theme.thmx");

            System.out.println("First themed master: " + firstThemedMaster.getName());
            System.out.println("Second themed master: " + secondThemedMaster.getName());

            presentation.save("multi-master-with-external-themes.pptx", SaveFormat.Pptx);
        }
    }
} finally {
    presentation.dispose();
}
```

पहला कॉल केवल `firstGroupMaster` पर निर्भर स्लाइड को प्रभावित करता है, और दूसरा कॉल केवल `secondGroupMaster` पर निर्भर स्लाइड को। अन्य किसी मास्टर की स्लाइडें पुनः‑शैली नहीं की जातीं।

### **स्लाइड को स्थानांतरित करते समय स्रोत थीम को संरक्षित रखें**

यदि आप स्लाइड को किसी अन्य प्रेज़ेंटेशन में ले जाना चाहते हैं और उसकी मूल डिज़ाइन को बनाए रखना चाहते हैं, तो स्रोत मास्टर को लक्ष्य प्रेज़ेंटेशन में [IMasterSlideCollection.addClone](https://reference.aspose.com/slides/java/com.aspose.slides/imasterslidecollection/) द्वारा क्लोन करें, फिर क्लोन किए गये मास्टर के साथ [ISlideCollection.addClone](https://reference.aspose.com/slides/java/com.aspose.slides/islidecollection/) द्वारा स्लाइड क्लोन करें। इससे मास्टर, उसके लेआउट और सम्बद्ध थीम साथ में चलेगा।

```java
import com.aspose.slides.*;

Presentation source = new Presentation("source-theme.pptx");
try {
    Presentation target = new Presentation("target.pptx");
    try {
        ISlide sourceSlide = source.getSlides().get_Item(0);

        IMasterSlide sourceMaster = sourceSlide.getLayoutSlide().getMasterSlide();
        IMasterSlide clonedMaster = target.getMasters().addClone(sourceMaster);

        target.getSlides().addClone(sourceSlide, clonedMaster, true);

        target.save("theme-preserved.pptx", SaveFormat.Pptx);
    } finally {
        target.dispose();
    }
} finally {
    source.dispose();
}
```

यह वह पसंदीदा कार्यप्रवाह है जब स्रोत स्लाइड को लक्ष्य में समान दिखना आवश्यक हो। केवल सामग्री को असंबंधित लक्ष्य मास्टर पर क्लोन करने से थीम‑आधारित रंग, फ़ॉन्ट, बैकग्राउंड और प्रभाव बदल सकते हैं।

### **मौजूदा स्लाइड पर थीम मान लागू करें**

यदि लक्ष्य स्लाइड को वर्तमान मास्टर और लेआउट पर ही रहना है, तो स्रोत थीम से स्लाइड‑स्तर ओवरराइड आरम्भ करें। [OverrideTheme.initColorSchemeFrom](https://reference.aspose.com/slides/java/com.aspose.slides/overridetheme/), [OverrideTheme.initFontSchemeFrom](https://reference.aspose.com/slides/java/com.aspose.slides/overridetheme/), और [OverrideTheme.initFormatSchemeFrom](https://reference.aspose.com/slides/java/com.aspose.slides/overridetheme/) विधियों से तीन मुख्य थीम घटकों को ओवरराइड में कॉपी किया जाता है।

```java
import com.aspose.slides.*;

Presentation source = new Presentation("source-theme.pptx");
try {
    Presentation target = new Presentation("target.pptx");
    try {
        ISlide targetSlide = presentation.getSlides().get_Item(0);

        IOverrideTheme overrideTheme = targetSlide.getThemeManager().getOverrideTheme();
        overrideTheme.initColorSchemeFrom(source.getMasterTheme().getColorScheme());
        overrideTheme.initFontSchemeFrom(source.getMasterTheme().getFontScheme());
        overrideTheme.initFormatSchemeFrom(source.getMasterTheme().getFormatScheme());

        target.save("theme-applied-to-slide.pptx", SaveFormat.Pptx);
    } finally {
        target.dispose();
    }
} finally {
    source.dispose();
}
```

यह उस स्लाइड द्वारा उपयोग की गई थीम को बदलता है बिना अन्य स्लाइड की विरासत थीम बदले। स्थानीय ओवरराइड हटाने और विरासत मानों पर लौटने के लिये कॉल करें [OverrideTheme.clear](https://reference.aspose.com/slides/java/com.aspose.slides/overridetheme/)।

### **लेआउट पर थीम ओवरराइड लागू करें**

लेआउट‑स्तर ओवरराइड उन स्लाइड पर लागू होता है जो उस लेआउट का उपयोग करती हैं, जब तक कि कोई स्लाइड अपना स्वयं का ओवरराइड न रखे। समान आरम्भ विधियों को [LayoutSlideThemeManager](https://reference.aspose.com/slides/java/com.aspose.slides/layoutslidethememanager/) के माध्यम से उपयोग किया जा सकता है:

```java
import com.aspose.slides.*;

Presentation source = new Presentation("source-theme.pptx");
try {
    Presentation target = new Presentation("target.pptx");
    try {
        ISlide targetSlide = presentation.getSlides().get_Item(0);

        ILayoutSlide targetLayout = targetSlide.getLayoutSlide();
        IOverrideTheme overrideTheme = targetLayout.getThemeManager().getOverrideTheme();
        overrideTheme.initColorSchemeFrom(source.getMasterTheme().getColorScheme());
        overrideTheme.initFontSchemeFrom(source.getMasterTheme().getFontScheme());
        overrideTheme.initFormatSchemeFrom(source.getMasterTheme().getFormatScheme());

        target.save("theme-applied-to-layout.pptx", SaveFormat.Pptx);
    } finally {
        target.dispose();
    }
} finally {
    source.dispose();
}
```

जब कई लेआउट और स्लाइड एक ही बेस डिज़ाइन साझा करनी हों, तब मास्टर या प्रेज़ेंटेशन‑स्तर थीम उपयोग करें; जब केवल एक लेआउट परिवार को अलग शैली चाहिए, तब लेआउट ओवरराइड; और केवल विशेष मामलों के लिये स्लाइड ओवरराइड। अत्यधिक स्लाइड‑स्तर ओवरराइड बाद की वैश्विक थीम परिवर्तन को पूर्वानुमानित करना कठिन बना देते हैं।

<!-- visual-explanation:presentation-theme:start -->
[![एक मास्टर थीम दो लेआउट को फ़ीड करता है; एक लेआउट ओवरराइड अपने स्लाइड को प्रभावित करता है सिवाय एक स्लाइड के जिसके पास अधिक स्थानीय ओवरराइड है।](visual-presentation-theme-20ad12f2193b.svg)](visual-presentation-theme-20ad12f2193b.svg)

*लेआउट ओवरराइड उन स्लाइड पर लागू होता है जो उस लेआउट का उपयोग करती हैं जब तक कि स्लाइड अपना स्वयं का ओवरराइड न रखे। थीम‑आधारित मान उनके हल किए गए स्कीम का अनुसरण करते हैं; स्पष्ट रूप से फ़ॉर्मेट की गई वस्तुएँ अपनी स्थानीय उपस्थिति बनाए रख सकती हैं। ओवरराइड को इच्छित डिज़ाइन अपवाद जितना संकीर्ण रखें।*
<!-- visual-explanation:presentation-theme:end -->

## **थीम बैकग्राउंड शैलियों को अपडेट करें**

थीम की बैकग्राउंड भरावें [IFormatScheme.getBackgroundFillStyles](https://reference.aspose.com/slides/java/com.aspose.slides/iformatscheme/) में संग्रहीत होती हैं। PowerPoint यूज़र इंटरफ़ेस में अधिक बैकग्राउंड विकल्प दिखा सकता है जितनी भराव परिभाषाएँ वास्तव में इस संग्रह में मौजूद हैं, क्योंकि UI थीम भराव को थीम रंगों और अन्य शैली संदर्भों के साथ संयोजित कर सकता है।

![PowerPoint बैकग्राउंड शैली गैलरी एक प्रेज़ेंटेशन थीम के लिये](presentation-design_8.png)

बैकग्राउंड शैली उपयोग करने से पहले संग्रहीत संग्रह और वर्तमान [Background.getStyleIndex](https://reference.aspose.com/slides/java/com.aspose.slides/background/) का निरीक्षण करें। `0` का शैली‑इंडेक्स मतलब कोई थीम्ड भराव नहीं; सकारात्मक मान थीम बैकग्राउंड‑स्टाइल संदर्भ होते हैं। यह सीधे जावा संग्रह को `get_Item(0)` से इंडेक्स करने से अलग है, जहाँ `get_Item(0)` पहला संग्रहीत आइटम दर्शाता है। यह न मानें कि हर प्रेज़ेंटेशन में समान संख्या में बैकग्राउंड भराव शैलियां होती हैं।

निम्न उदाहरण उपलब्ध बैकग्राउंड भराव गिनती रिपोर्ट करता है, पहले मास्टर को एक थीम्ड बैकग्राउंड संदर्भ असाइन करता है, और प्रेज़ेंटेशन सहेजता है:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("input.pptx");
try {
    IFillFormatCollection backgroundStyles = presentation.getMasterTheme().getFormatScheme().getBackgroundFillStyles();
    System.out.println("Background fill styles: " + backgroundStyles.size());
    if (backgroundStyles.size() == 0) {
        throw new IllegalStateException("The presentation theme does not contain background fill styles.");
    }

    IMasterSlide masterSlide = presentation.getMasters().get_Item(0);
    masterSlide.getBackground().setType(BackgroundType.Themed);
    masterSlide.getBackground().setStyleIndex(1);

    presentation.save("theme-background.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

दृश्य परिणाम मास्टर द्वारा संदर्भित थीम प्रविष्टि और लेआउट या स्लाइड‑स्तर पर किसी भी बैकग्राउंड ओवरराइड पर निर्भर करता है। यदि स्लाइड अपना स्वयं का बैकग्राउंड उपयोग कर रही है, तो केवल मास्टर बैकग्राउंड बदलने से वह स्लाइड नहीं बदलेगी। विरासत लागू होने के बाद अंतिम बैकग्राउंड जानने के लिये उपयोग करें [Background.getEffective](https://reference.aspose.com/slides/java/com.aspose.slides/background/)।

{{% alert color="warning" title="Warning" %}}

शैली‑इंडेक्स को शून्य‑आधारित संग्रह इंडेक्स न समझें। साथ ही एक फ़ाइल से शैली संख्या हार्ड‑कोड करके दूसरे फ़ाइल में वही उपस्थिति मानना अवांछनीय है; थीम शैली परिभाषाएँ प्रेज़ेंटेशन‑विशिष्ट होती हैं।

{{% /alert %}}

{{% alert color="info" title="Tip" %}}

सीधे बैकग्राउंड फ़ॉर्मेटिंग और बैकग्राउंड विरासत के लिये देखें [Presentation Background](/slides/hi/java/presentation-background/)।

{{% /alert %}}

## **थीम प्रभावों को अपडेट करें**

एक थीम फ़ॉर्मेट योजना में अलग‑अलग भराव, रेखा, और प्रभाव शैली संग्रह होते हैं, जो क्रमशः [IFormatScheme.getFillStyles](https://reference.aspose.com/slides/java/com.aspose.slides/iformatscheme/), [IFormatScheme.getLineStyles](https://reference.aspose.com/slides/java/com.aspose.slides/iformatscheme/), और [IFormatScheme.getEffectStyles](https://reference.aspose.com/slides/java/com.aspose.slides/iformatscheme/) द्वारा उजागर होते हैं। सामान्य Office थीम में अक्सर तीन प्रमुख शैली प्रविष्टियां होती हैं जो दृश्य रूप से Subtle, Moderate, और Intense स्वरूपण को दर्शाती हैं, लेकिन कोड को प्रत्येक संग्रह का निरीक्षण करना चाहिए न कि एक निश्चित गणना मान लेना।

![एक ही आकार पर लागू Subtle, Moderate, और Intense थीम प्रभाव](presentation-design_10.png)

जब आप जावा में इन संग्रहों तक पहुँचते हैं, तो संग्रह इंडेक्स शून्य‑आधारित होता है: `get_Item(0)` पहला संग्रहीत शैली है और `get_Item(2)` तीसरा। किसी आकार की शैली‑संदर्भ इंडेक्स एक अलग अवधारणा है, जो [IShapeStyle](https://reference.aspose.com/slides/java/com.aspose.slides/ishapestyle/) द्वारा उजागर होती है। थीम शैली को बदलने से उन आकारों पर असर पड़ता है जो उस थीम शैली को संदर्भित करते हैं; सीधे फ़ॉर्मेट किए गये आकार अपरिवर्तित रह सकते हैं।

निम्न उदाहरण जांचता है कि आवश्यक शैली प्रविष्टियां मौजूद हैं, पहली रेखा शैली बदलता है, तीसरी भराव शैली बदलता है, तीसरी प्रभाव शैली में बाहरी छाया सक्रिय करता है, और परिणाम सहेजता है:

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation("Subtle_Moderate_Intense.pptx");
try {
    IFormatScheme formatScheme = presentation.getMasterTheme().getFormatScheme();
    if (formatScheme.getLineStyles().size() < 1 || formatScheme.getFillStyles().size() < 3 || formatScheme.getEffectStyles().size() < 3) {
        throw new IllegalStateException("The theme does not contain the style entries required by this example.");
    }
    formatScheme.getLineStyles().get_Item(0).getFillFormat().setFillType(FillType.Solid);
    formatScheme.getLineStyles().get_Item(0).getFillFormat().getSolidFillColor().setColor(Color.RED);
    formatScheme.getFillStyles().get_Item(2).setFillType(FillType.Solid);
    formatScheme.getFillStyles().get_Item(2).getSolidFillColor().setColor(new Color(34, 139, 34));
    IEffectFormat effectFormat = formatScheme.getEffectStyles().get_Item(2).getEffectFormat();
    effectFormat.enableOuterShadowEffect();
    effectFormat.getOuterShadowEffect().setDistance(10f);

    presentation.save("theme-effects.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

इन शैलियों को संदर्भित करने वाले आकारों के लिये पहली थीम रेखा शैली लाल हो जाएगी, तीसरी थीम भराव शैली ठोस फॉरेस्ट ग्रीन हो जाएगी, और तीसरी प्रभाव शैली में 10 पॉइंट दूरी की बाहरी छाया जुड़ जाएगी। वास्तविक दृश्य परिणाम अभी भी इस बात पर निर्भर करता है कि प्रत्येक आकार किन शैली स्लॉट को संदर्भित करता है और क्या सीधे फ़ॉर्मेटिंग थीम को ओवरराइड करती है।

![लाइन, भराव और शैडो सेटिंग बदलने के बाद थीम प्रभाव शैलियां](presentation-design_11.png)

## **एक आकार के लिये थीम भराव और रेखा शैलियों का चयन करें**

एक आकार अपनी भराव और आउटलाइन को स्वतंत्र रूप से चुन सकता है [IShapeStyle.setFillStyleIndex](https://reference.aspose.com/slides/java/com.aspose.slides/ishapestyle/#setFillStyleIndex-short-) और [IShapeStyle.setLineStyleIndex](https://reference.aspose.com/slides/java/com.aspose.slides/ishapestyle/#setLineStyleIndex-int-) द्वारा। दोनों विधियों में इंडेक्स `1` संबंधित थीम संग्रह में पहली प्रविष्टि (`get_Item(0)`) चुनता है, और इंडेक्स `2` दूसरी (`get_Item(1)`) चुनता है।

निम्न उदाहरण नई प्रेज़ेंटेशन की डिफ़ॉल्ट थीम में दो भराव शैलियां (गोल्ड और स्काई ब्लू) और दो रेखा शैलियां (6 pt पर डार्क ब्लू और 12 pt पर डार्क रेड) स्थापित करता है। यह स्लाइड को तीन चरणों में सहेजता है ताकि आप परिणाम PowerPoint में तुलना कर सकें।

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    IFormatScheme styles = presentation.getMasterTheme().getFormatScheme();

    IFillFormat goldFill = styles.getFillStyles().get_Item(0);
    goldFill.setFillType(FillType.Solid);
    goldFill.getSolidFillColor().setColor(new Color(255, 215, 0));
    IFillFormat blueFill = styles.getFillStyles().get_Item(1);
    blueFill.setFillType(FillType.Solid);
    blueFill.getSolidFillColor().setColor(new Color(135, 206, 235));

    ILineFormat thinLine = styles.getLineStyles().get_Item(0);
    thinLine.getFillFormat().setFillType(FillType.Solid);
    thinLine.getFillFormat().getSolidFillColor().setColor(new Color(0, 0, 139));
    thinLine.setWidth(6);
    ILineFormat thickLine = styles.getLineStyles().get_Item(1);
    thickLine.getFillFormat().setFillType(FillType.Solid);
    thickLine.getFillFormat().getSolidFillColor().setColor(new Color(139, 0, 0));
    thickLine.setWidth(12);

    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();
    IAutoShape left = shapes.addAutoShape(ShapeType.Rectangle, 100, 205, 200, 130);
    IAutoShape right = shapes.addAutoShape(ShapeType.Rectangle, 420, 205, 200, 130);
    left.getShapeStyle().setFillStyleIndex((short) 1);
    right.getShapeStyle().setFillStyleIndex((short) 2);
    left.getShapeStyle().setLineStyleIndex(1);
    right.getShapeStyle().setLineStyleIndex(1);
    presentation.save("01-initial.pptx", SaveFormat.Pptx);

    right.getShapeStyle().setLineStyleIndex(2);
    presentation.save("02-line-changed.pptx", SaveFormat.Pptx);

    goldFill.getSolidFillColor().setColor(new Color(46, 139, 87));
    presentation.save("03-theme-changed.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

| प्रारंभिक शैलियां | दाहिनी आउटलाइन बदलें | पहली थीम भराव संपादित करें |
|:---:|:---:|:---:|
| ![गोल्ड और स्काई‑ब्लू आयतें समान थिन डार्क ब्लू आउटलाइन के साथ](theme-style-initial.png) | ![स्काई‑ब्लू आयत अब मोटी डार्क रेड आउटलाइन रखती है](theme-style-line-changed.png) | ![बाईं आयत अब हरे रंग की हो गई है और दोनों आउटलाइन समान रहती हैं](theme-style-fill-changed.png) |

विभिन्न रेखा शैली का चयन केवल दायीं आयत की आउटलाइन बदलता है। पहली थीम भराव को संपादित करने से सभी आकार जो उसे उपयोग करते हैं, अपडेट होते हैं। यहाँ केवल बाईं आयत हरी हो गई।

किसी मौजूदा आकार पर, स्थानीय भराव रंग, रेखा रंग या रेखा चौड़ाई उस थीम शैली के उस भाग को ओवरराइड कर सकती है। यदि शैली‑इंडेक्स बदलने पर कोई दृश्य प्रभाव नहीं दिखता, तो आकार की [direct formatting](/slides/hi/java/shape-formatting/) जाँचें।

## **निर्धारित करें कि प्रभावी ठोस भराव थीम रंग उपयोग करता है या नहीं**

भराव या तो ऑब्जेक्ट पर सीधे संग्रहीत हो सकता है या पैराग्राफ़, लेआउट, मास्टर, थीम शैली या अन्य फ़ॉर्मेट स्तर से विरासत में मिल सकता है। इसे हल करने के लिये कॉल करें [IFillFormat.getEffective](https://reference.aspose.com/slides/java/com.aspose.slides/ifillformat/) जिससे वह पदानुक्रम अस्थिर [IFillFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ifillformateffectivedata/) में बदल जाता है। सबसे पहले जाँचें [IFillFormatEffectiveData.getFillType](https://reference.aspose.com/slides/java/com.aspose.slides/ifillformateffectivedata/)। केवल जब वह `FillType.Solid` हो, तभी ठोस‑भराव गुण पढ़ें।

ठोस भराव के लिये, [IFillFormatEffectiveData.getSolidFillColor](https://reference.aspose.com/slides/java/com.aspose.slides/ifillformateffectivedata/) विरासत, थीम लुक‑अप और रंग परिवर्तन लागू होने के बाद अंतिम RGB मान लौटाता है। [IFillFormatEffectiveData.getSolidFillSchemeColor](https://reference.aspose.com/slides/java/com.aspose.slides/ifillformateffectivedata/) संबंधित तार्किक [SchemeColor](https://reference.aspose.com/slides/java/com.aspose.slides/schemecolor/) स्लॉट, जैसे `Text1` या `Accent6`, लौटाता है। `SchemeColor.NotDefined` का अर्थ है कि प्रभावी ठोस भराव किसी स्कीम रंग पर आधारित नहीं है। ऐसी कार्यप्रवाह में जहाँ भराव या तो थीम रंग या सीधे RGB रंग होते हैं, यह मान सीधे RGB भराव को पहचानता है।

स्थानीय [IColorFormat.getSchemeColor](https://reference.aspose.com/slides/java/com.aspose.slides/icolorformat/) मान को अकेले उपयोग न करें। उदाहरण के लिये, टेक्स्ट भाग के पास स्थानीय रूप से कोई स्कीम रंग परिभाषित नहीं हो सकता, इसलिए उसका स्थानीय मान `NotDefined` है, जबकि प्रभावी भराव थीम रंग से विरासत में लेकर `Text1` या `Accent6` बन सकता है। दूसरी ओर, `getSolidFillSchemeColor` बताता है कि कौन सा तार्किक थीम स्लॉट प्रभावी रंग पैदा किया, पर यह नहीं बताता कि वह स्लॉट ऑब्जेक्ट, पैराग्राफ़, लेआउट, मास्टर या किसी अन्य स्तर से आया है।

निम्न उदाहरण प्रेज़ेंटेशन लोड करता है, दोनों आकार भराव और टेक्स्ट‑पोर्टियन भराव का ऑडिट करता है, प्रत्येक अंतिम RGB मान और सम्बद्ध स्कीम रंग को प्रिंट करता है, और उन ठोस भराव को फ़्लैग करता है जो थीम रंग परिवर्तन को ट्रैक नहीं करेंगे:

```java
import com.aspose.slides.*;
import java.awt.Color;
import java.util.function.BiConsumer;

BiConsumer<String, IFillFormat> auditFill = (objectName, localFill) -> {
    IFillFormatEffectiveData effectiveFill = localFill.getEffective();

    if (effectiveFill.getFillType() != FillType.Solid) {
        System.out.println(objectName + ": fill type = " + effectiveFill.getFillType() + "; not a solid fill.");
        return;
    }

    Color rgb = effectiveFill.getSolidFillColor();
    int effectiveSchemeColor = effectiveFill.getSolidFillSchemeColor();
    int localSchemeColor = localFill.getSolidFillColor().getSchemeColor();

    System.out.printf("%s: RGB = #%02X%02X%02X%n", objectName, rgb.getRed(), rgb.getGreen(), rgb.getBlue());
    System.out.println(objectName + ": local scheme = " + localSchemeColor + ", effective scheme = " + effectiveSchemeColor);

    if (effectiveSchemeColor == SchemeColor.NotDefined) {
        System.out.println(objectName + ": direct RGB or another non-scheme fill; audit as theme-independent.");
    } else {
        System.out.println(objectName + ": theme-dependent through " + effectiveSchemeColor + ".");
    }
};

Presentation presentation = new Presentation("input.pptx");
try {
    int slideCount = presentation.getSlides().size();
    for (int slideIndex = 0; slideIndex < slideCount; slideIndex++) {
        ISlide slide = presentation.getSlides().get_Item(slideIndex);

        int shapeCount = slide.getShapes().size();
        for (int shapeIndex = 0; shapeIndex < shapeCount; shapeIndex++) {
            IShape shape = slide.getShapes().get_Item(shapeIndex);
            String shapeName = "Slide " + (slideIndex + 1) + ", shape " + (shapeIndex + 1);
            auditFill.accept(shapeName, shape.getFillFormat());

            if (shape instanceof IAutoShape) {
                IAutoShape autoShape = (IAutoShape) shape;
                int paragraphCount = autoShape.getTextFrame().getParagraphs().getCount();
                for (int paragraphIndex = 0; paragraphIndex < paragraphCount; paragraphIndex++) {
                    IParagraph paragraph = autoShape.getTextFrame().getParagraphs().get_Item(paragraphIndex);

                    int portionCount = paragraph.getPortions().getCount();
                    for (int portionIndex = 0; portionIndex < portionCount; portionIndex++) {
                        IPortion portion = paragraph.getPortions().get_Item(portionIndex);
                        String portionName = shapeName + ", paragraph " + (paragraphIndex + 1) + ", portion " + (portionIndex + 1);
                        auditFill.accept(portionName, portion.getPortionFormat().getFillFormat());
                    }
                }
            }
        }
    }
} finally {
    presentation.dispose();
}
```

`NotDefined` शाखा उन ठोस भरावों की ऑडिट सूची देती है जो थीम रंग स्लॉट में परिवर्तन पर प्रतिक्रिया नहीं देंगे। ऐसी वस्तुओं को तब देखें जब प्रेज़ेंटेशन को नई ब्रांड पैलेट के अनुरूप बनाना हो। रिपोर्ट किया गया RGB मान अभी भी वर्तमान उपस्थिति दिखाता है, जबकि स्कीम मान यह बताता है कि वह उपस्थिति थीम से जुड़ी है या नहीं।

प्रभावी‑फ़ॉर्मेट वस्तुएँ स्नैपशॉट होती हैं। प्रेज़ेंटेशन थीम, थीम ओवरराइड, या कोई भी विरासत फ़ॉर्मेटिंग बदलने के बाद फिर से `getEffective` कॉल करें और नई `IFillFormatEffectiveData` वस्तु पढ़ें, इससे पहले कि आप रंग तुलना या रिपोर्ट करें।

## **प्रभावी थीम मान पढ़ें**

कच्चे थीम ऑब्जेक्ट बताते हैं कि किसी विशेष स्तर पर क्या परिभाषित है। प्रभावी मान बताते हैं कि स्लाइड या आकार वास्तव में विरासत और स्थानीय ओवरराइड समाधान के बाद क्या उपयोग करता है। स्लाइड के लिये कॉल करें [BaseOverrideThemeManager.createThemeEffective](https://reference.aspose.com/slides/java/com.aspose.slides/baseoverridethememanager/)। बैकग्राउंड के लिये उपयोग करें [Background.getEffective](https://reference.aspose.com/slides/java/com.aspose.slides/background/), और भराव के लिये उपयोग करें [FillFormat.getEffective](https://reference.aspose.com/slides/java/com.aspose.slides/fillformat/)।

निम्न उदाहरण स्लाइड से प्रभावी थीम, बैकग्राउंड, और पहली आकार भराव पढ़ता है:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("input.pptx");
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IThemeEffectiveData effectiveTheme = slide.getThemeManager().createThemeEffective();
    IBackgroundEffectiveData effectiveBackground = slide.getBackground().getEffective();

    System.out.println("Effective major Latin font: " + effectiveTheme.getFontScheme().getMajor().getLatinFont().getFontName());
    System.out.println("Effective minor Latin font: " + effectiveTheme.getFontScheme().getMinor().getLatinFont().getFontName());
    System.out.println("Effective background fill type: " + effectiveBackground.getFillFormat().getFillType());

    if (slide.getShapes().size() > 0) {
        IFillFormatEffectiveData effectiveFill = slide.getShapes().get_Item(0).getFillFormat().getEffective();
        System.out.println("First shape effective fill type: " + effectiveFill.getFillType());
        if (effectiveFill.getFillType() == FillType.Solid) {
            System.out.println("First shape effective fill color: " + effectiveFill.getSolidFillColor());
        }
    }
} finally {
    presentation.dispose();
}
```

रेंडरिंग डायग्नोस्टिक, मान्यकरण, और तुलना के लिये प्रभावी डेटा उपयोग करें। यदि आप केवल [Presentation.getMasterTheme](https://reference.aspose.com/slides/java/com.aspose.slides/presentation/) का निरीक्षण करते हैं, तो आप ऐसे मास्टर, लेआउट, स्लाइड, या आकार ओवरराइड को मिस कर सकते हैं जो अंतिम उपस्थिति बदलते हैं।

## **अक्सर पूछे जाने वाले प्रश्न**

**क्या बाहरी थीम लागू करने से प्रेज़ेंटेशन की हर स्लाइड प्रभावित होती है?**

नहीं। [IMasterSlide.applyExternalThemeToDependingSlides](https://reference.aspose.com/slides/java/com.aspose.slides/imasterslide/) केवल उन स्लाइड को पुनः‑असाइन करता है जो चयनित मास्टर पर निर्भर हैं। अन्य मास्टर उपयोग करने वाली स्लाइड अपनी मौजूदा थीम बरकरार रखती हैं।

**क्या मैं मास्टर बदले बिना किसी एकल स्लाइड पर थीम लागू कर सकता हूँ?**

हाँ। स्लाइड के [SlideThemeManager](https://reference.aspose.com/slides/java/com.aspose.slides/slidethememanager/) का उपयोग करके उसके ओवरराइड थीम को आरम्भ करें। परिवर्तन केवल उस स्लाइड तक सीमित रहता है; अन्य स्लाइड अपनी मौजूदा थीम विरासत में लेती रहती हैं।

**एक प्रेज़ेंटेशन से दूसरे में थीम ले जाने का सबसे सुरक्षित तरीका क्या है?**

जब आप स्लाइड को ले जा रहे हों और उसके स्रोत स्वरूप को संरक्षित रखना चाहें, तो स्रोत मास्टर को लक्ष्य में क्लोन करें और फिर उस मास्टर के साथ स्लाइड को क्लोन करें, इसके लिये उपयोग करें [IMasterSlideCollection.addClone](https://reference.aspose.com/slides/java/com.aspose.slides/imasterslidecollection/) और [ISlideCollection.addClone](https://reference.aspose.com/slides/java/com.aspose.slides/islidecollection/)। यह मास्टर, लेआउट और थीम को साथ रखता है।

**मैं विरासत और ओवरराइड के बाद प्रभावी मान कैसे देख सकता हूँ?**

स्लाइड या लेआउट थीम के लिये कॉल करें [BaseOverrideThemeManager.createThemeEffective](https://reference.aspose.com/slides/java/com.aspose.slides/baseoverridethememanager/) और फ़ॉर्मेट ऑब्जेक्ट जैसे [Background.getEffective](https://reference.aspose.com/slides/java/com.aspose.slides/background/) और [FillFormat.getEffective](https://reference.aspose.com/slides/java/com.aspose.slides/fillformat/) के अनुरूप प्रभावी‑डेटा मेथड्स का प्रयोग करें। ये API विरासत और ओवरराइड लागू होने के बाद हल किए गये मान लौटाते हैं।