---
title: ".NET में PowerPoint टेक्स्ट पैराग्राफ़ प्रबंधित करें"
linktitle: "पैराग्राफ़ प्रबंधित करें"
type: docs
weight: 40
url: /hi/net/manage-paragraph/
aliases:
  - /net/पैराग्राफ़/
  - /net/भाग/
  - /net/paragraph/
  - /net/portion/
keywords:
  - "टेक्स्ट जोड़ें"
  - "पैराग्राफ़ जोड़ें"
  - "टेक्स्ट प्रबंधित करें"
  - "पैराग्राफ़ प्रबंधित करें"
  - "बुलेट प्रबंधित करें"
  - "पैराग्राफ़ इंडेंट"
  - "हैंगिंग इंडेंट"
  - "पैराग्राफ़ बुलेट"
  - "नंबरड सूची"
  - "बुलेटेड सूची"
  - "पैराग्राफ़ प्रॉपर्टीज़"
  - "HTML आयात करें"
  - "टेक्स्ट को HTML में"
  - "पैराग्राफ़ को HTML में"
  - "पैराग्राफ़ को इमेज में"
  - "टेक्स्ट को इमेज में"
  - "पैराग्राफ़ निर्यात करें"
  - "PowerPoint"
  - "प्रेज़ेंटेशन"
  - ".NET"
  - "C#"
  - "Aspose.Slides"
description: "Aspose.Slides for .NET का उपयोग करके पैराग्राफ़, पोर्शन, बुलेट, नंबरड सूचियाँ, इंडेंट, HTML सामग्री, और पैराग्राफ़ इमेज कैसे बनाएँ और फ़ॉर्मेट करें, सीखें।"
---
## **अवलोकन**

Aspose.Slides for .NET पाठ को टेक्स्ट फ़्रेम, पैराग्राफ़ और पोर्शन की पदानुक्रम में दर्शाता है:

* [ITextFrame](https://reference.aspose.com/slides/net/aspose.slides/itextframe/) शेप में टेक्स्ट कंटेनर को दर्शाता है और इसके पैराग्राफ़ संग्रह तक पहुँच प्रदान करता है।
* [IParagraph](https://reference.aspose.com/slides/net/aspose.slides/iparagraph/) टेक्स्ट फ़्रेम में एक पैराग्राफ़ को दर्शाता है और इसके पोर्शन और पैराग्राफ‑स्तर फ़ॉर्मेटिंग तक पहुँच प्रदान करता है।
* [IPortion](https://reference.aspose.com/slides/net/aspose.slides/iportion/) पैराग्राफ़ के भीतर एक टेक्स्ट रन को दर्शाता है। प्रत्येक पोर्शन का अपना टेक्स्ट और कैरेक्टर‑स्तर फ़ॉर्मेटिंग हो सकता है।

इसलिए एक पैराग्राफ़ कई पोर्शन का उपयोग करके विभिन्न फ़ॉन्ट, रंग, आकार और अन्य फ़ॉर्मेटिंग वाले पाठ को समाहित कर सकता है।

## **पैराग्राफ़ बनाएं और फ़ॉर्मेट करें**

शेप के टेक्स्ट फ़्रेम में पैराग्राफ़ बनाएं और व्यक्तिगत टेक्स्ट रन को फ़ॉर्मेट करने के लिए पोर्शन का उपयोग करें। यह खंड दिखाता है कि प्रत्येक पैराग्राफ़ में कई पोर्शन को कैसे जोड़ें और अलग‑अलग रंग, फ़ॉन्ट आकार और शैलियों को कैसे लागू करें।

### **कई पोर्शन वाले पैराग्राफ़ बनाएं**

निम्न C# उदाहरण तीन पैराग्राफ़ बनाता है, प्रत्येक में उसके [IParagraph.Portions](https://reference.aspose.com/slides/net/aspose.slides/iparagraph/portions/) संग्रह में तीन टेक्स्ट रन होते हैं। यह डिफ़ॉल्ट पैराग्राफ़ और उसकी खाली पोर्शन को पुनः उपयोग करता है, फिर शेष पैराग्राफ़ और पोर्शन जोड़ता है। फ़ॉर्मेटिंग [IPortion.PortionFormat](https://reference.aspose.com/slides/net/aspose.slides/iportion/portionformat/) के माध्यम से लागू की जाती है: प्रत्येक पैराग्राफ़ की पहली पोर्शन लाल, बोल्ड और 15 पॉइंट है; दूसरी नीली, इटैलिक और 18 पॉइंट है। तीसरी पोर्शन अपनी डिफ़ॉल्ट फ़ॉर्मेटिंग बनाए रखती है:

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 50, 150, 300, 150);
var textFrame = shape.TextFrame;

var firstParagraph = textFrame.Paragraphs[0];
firstParagraph.Portions.Add(new Portion());
firstParagraph.Portions.Add(new Portion());

var secondParagraph = new Paragraph();
secondParagraph.Portions.Add(new Portion());
secondParagraph.Portions.Add(new Portion());
secondParagraph.Portions.Add(new Portion());
textFrame.Paragraphs.Add(secondParagraph);

var thirdParagraph = new Paragraph();
thirdParagraph.Portions.Add(new Portion());
thirdParagraph.Portions.Add(new Portion());
thirdParagraph.Portions.Add(new Portion());
textFrame.Paragraphs.Add(thirdParagraph);

var paragraphCount = textFrame.Paragraphs.Count;
for (var paragraphIndex = 0; paragraphIndex < paragraphCount; paragraphIndex++)
{
    var paragragaph = textFrame.Paragraphs[paragraphIndex];
    var portionCount = paragragaph.Portions.Count;
    for (var portionIndex = 0; portionIndex < portionCount; portionIndex++)
    {
        var portion = paragragaph.Portions[portionIndex];
        portion.Text = $"Portion {paragraphIndex + 1}.{portionIndex + 1}";

        if (portionIndex == 0)
        {
            portion.PortionFormat.FillFormat.FillType = FillType.Solid;
            portion.PortionFormat.FillFormat.SolidFillColor.Color = Color.Red;
            portion.PortionFormat.FontBold = NullableBool.True;
            portion.PortionFormat.FontHeight = 15;
        }
        else if (portionIndex == 1)
        {
            portion.PortionFormat.FillFormat.FillType = FillType.Solid;
            portion.PortionFormat.FillFormat.SolidFillColor.Color = Color.Blue;
            portion.PortionFormat.FontItalic = NullableBool.True;
            portion.PortionFormat.FontHeight = 18;
        }
    }
}

presentation.Save("paragraphs_with_portions.pptx", SaveFormat.Pptx);
```

## **बुलेटेड और नंबरड सूची बनाएं**

पैराग्राफ़ टेक्स्ट को प्रतीक, संख्या या कस्टम इमेज के साथ सूचियों में व्यवस्थित करें। इस खंड में बुलेट फ़ॉर्मेटिंग, मल्टी‑लेवल सूचियाँ और कस्टम प्रारंभिक नंबरों को कवर किया गया है।

### **बुलेटेड या नंबरड सूची बनाएं**

बुलेट और नंबरिंग संबंधित आइटम को जल्दी स्कैन करने में मदद करती हैं। Aspose.Slides में सूची सेटिंग्स [IBulletFormat](https://reference.aspose.com/slides/net/aspose.slides/ibulletformat/) के माध्यम से परिभाषित की जाती हैं।

यह C# उदाहरण एक ही टेक्स्ट फ़्रेम में एक प्रतीक बुलेट और एक नंबरड आइटम जोड़ता है। [IBulletFormat.Type](https://reference.aspose.com/slides/net/aspose.slides/ibulletformat/type/) बुलेट प्रकार चुनता है, जबकि [IBulletFormat.Char](https://reference.aspose.com/slides/net/aspose.slides/ibulletformat/char/) प्रतीक देता है और [IBulletFormat.NumberedBulletStyle](https://reference.aspose.com/slides/net/aspose.slides/ibulletformat/numberedbulletstyle/) नंबरिंग शैली चुनता है। दोनों आइटम काले बुलेट उपयोग करते हैं जिनकी ऊँचाई 100 % है और पैराग्राफ़ इंडेंट 25 पॉइंट है:

```csharp
using System;
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 200, 200, 400, 200);
var textFrame = shape.TextFrame;
textFrame.Paragraphs.Clear();

var symbolParagraph = new Paragraph { Text = "Welcome to Aspose.Slides" };
symbolParagraph.ParagraphFormat.Bullet.Type = BulletType.Symbol;
symbolParagraph.ParagraphFormat.Bullet.Char = Convert.ToChar(0x2022);
symbolParagraph.ParagraphFormat.Indent = 25;
symbolParagraph.ParagraphFormat.Bullet.Color.ColorType = ColorType.RGB;
symbolParagraph.ParagraphFormat.Bullet.Color.Color = Color.Black;
symbolParagraph.ParagraphFormat.Bullet.IsBulletHardColor = NullableBool.True;
symbolParagraph.ParagraphFormat.Bullet.Height = 100;
textFrame.Paragraphs.Add(symbolParagraph);

var numberedParagraph = new Paragraph { Text = "This is a numbered item" };
numberedParagraph.ParagraphFormat.Bullet.Type = BulletType.Numbered;
numberedParagraph.ParagraphFormat.Bullet.NumberedBulletStyle = NumberedBulletStyle.BulletCircleNumWDBlackPlain;
numberedParagraph.ParagraphFormat.Indent = 25;
numberedParagraph.ParagraphFormat.Bullet.Color.ColorType = ColorType.RGB;
numberedParagraph.ParagraphFormat.Bullet.Color.Color = Color.Black;
numberedParagraph.ParagraphFormat.Bullet.IsBulletHardColor = NullableBool.True;
numberedParagraph.ParagraphFormat.Bullet.Height = 100;
textFrame.Paragraphs.Add(numberedParagraph);

presentation.Save("bulleted_and_numbered_list.pptx", SaveFormat.Pptx);
```

### **चित्र बुलेट का उपयोग करें**

चित्र बुलेट आपको प्रतीक या संख्या के बजाय कस्टम इमेज उपयोग करने की अनुमति देती है।

यह C# उदाहरण प्रस्तुति की इमेज कलेक्शन में एक [IPPImage](https://reference.aspose.com/slides/net/aspose.slides/ippimage/) के रूप में इमेज जोड़ता है और उसे पैराग्राफ़ बुलेट के रूप में उपयोग करता है। यह [IBulletFormat.Type](https://reference.aspose.com/slides/net/aspose.slides/ibulletformat/type/) को चित्र बुलेट के लिए सेट करता है और इमेज को [IBulletFormat.Picture](https://reference.aspose.com/slides/net/aspose.slides/ibulletformat/picture/) के माध्यम से असाइन करता है। [IBulletFormat.Height](https://reference.aspose.com/slides/net/aspose.slides/ibulletformat/height/) को 100 % पर सेट किया जाता है ताकि बुलेट पैराग्राफ़ टेक्स्ट के अनुपात में आकार ले:

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

using var bulletImage = Images.FromFile("bullets.png");
var presentationImage = presentation.Images.AddImage(bulletImage);

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 200, 200, 400, 200);
var textFrame = shape.TextFrame;
textFrame.Paragraphs.Clear();

var paragraph = new Paragraph { Text = "Welcome to Aspose.Slides" };
paragraph.ParagraphFormat.Bullet.Type = BulletType.Picture;
paragraph.ParagraphFormat.Bullet.Picture.Image = presentationImage;
paragraph.ParagraphFormat.Bullet.Height = 100;
textFrame.Paragraphs.Add(paragraph);

presentation.Save("picture_bullet.pptx", SaveFormat.Pptx);
presentation.Save("picture_bullet.ppt", SaveFormat.Ppt);
```

### **मल्टीलेवल सूची बनाएं**

[IParagraphFormat.Depth](https://reference.aspose.com/slides/net/aspose.slides/iparagraphformat/depth/) सेट करके पैराग्राफ़ को सूची के विभिन्न स्तरों पर रखा जाता है। शीर्ष स्तर का Depth `0` है।

यह C# उदाहरण चार पैराग्राफ़ को 0 से 3 तक के [IParagraphFormat.Depth](https://reference.aspose.com/slides/net/aspose.slides/iparagraphformat/depth/) मान असाइन करता है, जिससे एक ही टेक्स्ट फ़्रेम में पदानुक्रम बन जाता है। प्रत्येक पैराग्राफ़ प्रतीक बुलेट उपयोग करता है, जहाँ [IBulletFormat.Char](https://reference.aspose.com/slides/net/aspose.slides/ibulletformat/char/) गोल बुलेट और हाइफ़न के बीच बदलता रहता है ताकि आसन्न स्तरों में अंतर दिखे:

```csharp
using System;
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 200, 200, 400, 200);
var textFrame = shape.TextFrame;
textFrame.Paragraphs.Clear();

var firstParagraph = new Paragraph { Text = "Content" };
firstParagraph.ParagraphFormat.Bullet.Type = BulletType.Symbol;
firstParagraph.ParagraphFormat.Bullet.Char = Convert.ToChar(0x2022);
firstParagraph.ParagraphFormat.DefaultPortionFormat.FillFormat.FillType = FillType.Solid;
firstParagraph.ParagraphFormat.DefaultPortionFormat.FillFormat.SolidFillColor.Color = Color.Black;
firstParagraph.ParagraphFormat.Depth = 0;

var secondParagraph = new Paragraph { Text = "Second level" };
secondParagraph.ParagraphFormat.Bullet.Type = BulletType.Symbol;
secondParagraph.ParagraphFormat.Bullet.Char = '-';
secondParagraph.ParagraphFormat.DefaultPortionFormat.FillFormat.FillType = FillType.Solid;
secondParagraph.ParagraphFormat.DefaultPortionFormat.FillFormat.SolidFillColor.Color = Color.Black;
secondParagraph.ParagraphFormat.Depth = 1;

var thirdParagraph = new Paragraph { Text = "Third level" };
thirdParagraph.ParagraphFormat.Bullet.Type = BulletType.Symbol;
thirdParagraph.ParagraphFormat.Bullet.Char = Convert.ToChar(0x2022);
thirdParagraph.ParagraphFormat.DefaultPortionFormat.FillFormat.FillType = FillType.Solid;
thirdParagraph.ParagraphFormat.DefaultPortionFormat.FillFormat.SolidFillColor.Color = Color.Black;
thirdParagraph.ParagraphFormat.Depth = 2;

var fourthParagraph = new Paragraph { Text = "Fourth level" };
fourthParagraph.ParagraphFormat.Bullet.Type = BulletType.Symbol;
fourthParagraph.ParagraphFormat.Bullet.Char = '-';
fourthParagraph.ParagraphFormat.DefaultPortionFormat.FillFormat.FillType = FillType.Solid;
fourthParagraph.ParagraphFormat.DefaultPortionFormat.FillFormat.SolidFillColor.Color = Color.Black;
fourthParagraph.ParagraphFormat.Depth = 3;

textFrame.Paragraphs.Add(firstParagraph);
textFrame.Paragraphs.Add(secondParagraph);
textFrame.Paragraphs.Add(thirdParagraph);
textFrame.Paragraphs.Add(fourthParagraph);

presentation.Save("multilevel_list.pptx", SaveFormat.Pptx);
```

### **कस्टम मानों से नंबरड सूची आइटम शुरू करें**

[IBulletFormat.NumberedBulletStartWith](https://reference.aspose.com/slides/net/aspose.slides/ibulletformat/numberedbulletstartwith/) का उपयोग करके नंबरड पैराग्राफ़ के लिए प्रदर्शित प्रारंभिक संख्या निर्धारित की जाती है।

यह C# उदाहरण तीन पैराग्राफ़ के लिए नंबरिंग उपयोग करने हेतु [IBulletFormat.Type](https://reference.aspose.com/slides/net/aspose.slides/ibulletformat/type/) सेट करता है और [IBulletFormat.NumberedBulletStartWith](https://reference.aspose.com/slides/net/aspose.slides/ibulletformat/numberedbulletstartwith/) के मान क्रमशः 2, 3 और 7 असाइन करता है। प्रारंभिक मान प्रत्येक पैराग्राफ़ के लिए अलग‑अलग कॉन्फ़िगर किया जाता है, जिससे प्रदर्शित संख्याएँ मानों को छोड़ सकती हैं:

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 200, 200, 400, 200);
var textFrame = shape.TextFrame;
textFrame.Paragraphs.Clear();

var firstParagraph = new Paragraph { Text = "Start at 2" };
firstParagraph.ParagraphFormat.Bullet.Type = BulletType.Numbered;
firstParagraph.ParagraphFormat.Bullet.NumberedBulletStartWith = 2;
textFrame.Paragraphs.Add(firstParagraph);

var secondParagraph = new Paragraph { Text = "Start at 3" };
secondParagraph.ParagraphFormat.Bullet.Type = BulletType.Numbered;
secondParagraph.ParagraphFormat.Bullet.NumberedBulletStartWith = 3;
textFrame.Paragraphs.Add(secondParagraph);

var thirdParagraph = new Paragraph { Text = "Start at 7" };
thirdParagraph.ParagraphFormat.Bullet.Type = BulletType.Numbered;
thirdParagraph.ParagraphFormat.Bullet.NumberedBulletStartWith = 7;
textFrame.Paragraphs.Add(thirdParagraph);

presentation.Save("custom_numbered_list.pptx", SaveFormat.Pptx);
```

## **पैराग्राफ़ लेआउट और एंड प्रॉपर्टीज़ नियंत्रित करें**

पहली पंक्ति और रैप की गई पंक्तियों की स्थिति को नियंत्रित करने के लिए पैराग्राफ़ मार्जिन और इंडेंट समायोजित करें। आप पैराग्राफ़ एंड मार्क को दृश्यमान टेक्स्ट पोर्शन से अलग भी फ़ॉर्मेट कर सकते हैं।

### **पहली‑पंक्ति इंडेंट सेट करें**

[IParagraphFormat.Indent](https://reference.aspose.com/slides/net/aspose.slides/iparagraphformat/indent/) प्रॉपर्टी का उपयोग करके पैराग्राफ़ की पहली‑पंक्ति इंडेंट को नियंत्रित करें। यह प्रॉपर्टी केवल पहली पंक्ति को पैराग्राफ़ के बाएँ मार्जिन के सापेक्ष ले जाती है। सकारात्मक मान पहली पंक्ति को दाएँ शिफ्ट करता है, जबकि शेष पंक्तियों को पैराग्राफ़ बॉडी के साथ संरेखित रखता है।

यदि आपको पूरे पैराग्राफ़ को ले जाना हो तो [IParagraphFormat.MarginLeft](https://reference.aspose.com/slides/net/aspose.slides/iparagraphformat/marginleft/) इस्तेमाल करें। केवल पहली पंक्ति को ले जाने के लिए [IParagraphFormat.Indent](https://reference.aspose.com/slides/net/aspose.slides/iparagraphformat/indent/) उपयोग करें।

निम्न उदाहरण तीन पैराग्राफ़ को समान [IParagraphFormat.MarginLeft](https://reference.aspose.com/slides/net/aspose.slides/iparagraphformat/marginleft/) 20 पॉइंट और [IParagraphFormat.Indent](https://reference.aspose.com/slides/net/aspose.slides/iparagraphformat/indent/) मान क्रमशः 0, 20 और 40 पॉइंट देता है। पहली पंक्तियों का ऑफ़सेट क्रमशः बढ़ता है, जबकि रैप की गई पंक्तियों का बायाँ मार्जिन समान रहता है:

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 50, 50, 420, 220);
shape.FillFormat.FillType = FillType.NoFill;
shape.LineFormat.FillFormat.FillType = FillType.Solid;
shape.LineFormat.FillFormat.SolidFillColor.Color = Color.Gray;

var textFrame = shape.TextFrame;
textFrame.TextFrameFormat.AutofitType = TextAutofitType.Shape;
textFrame.Paragraphs.Clear();

var firstParagraph = new Paragraph { Text = "No first-line indent. Wrapped lines start at the same position as the first line." };
firstParagraph.ParagraphFormat.DefaultPortionFormat.FillFormat.FillType = FillType.Solid;
firstParagraph.ParagraphFormat.DefaultPortionFormat.FillFormat.SolidFillColor.Color = Color.Black;
firstParagraph.ParagraphFormat.MarginLeft = 20;
firstParagraph.ParagraphFormat.Indent = 0;

var secondParagraph = new Paragraph { Text = "First-line indent of 20 points. The first line moves to the right, while wrapped lines remain aligned to the paragraph body." };
secondParagraph.ParagraphFormat.DefaultPortionFormat.FillFormat.FillType = FillType.Solid;
secondParagraph.ParagraphFormat.DefaultPortionFormat.FillFormat.SolidFillColor.Color = Color.Black;
secondParagraph.ParagraphFormat.MarginLeft = 20;
secondParagraph.ParagraphFormat.Indent = 20;

var thirdParagraph = new Paragraph { Text = "First-line indent of 40 points. This paragraph shows a larger first-line offset to make the effect easier to see." };
thirdParagraph.ParagraphFormat.DefaultPortionFormat.FillFormat.FillType = FillType.Solid;
thirdParagraph.ParagraphFormat.DefaultPortionFormat.FillFormat.SolidFillColor.Color = Color.Black;
thirdParagraph.ParagraphFormat.MarginLeft = 20;
thirdParagraph.ParagraphFormat.Indent = 40;

textFrame.Paragraphs.Add(firstParagraph);
textFrame.Paragraphs.Add(secondParagraph);
textFrame.Paragraphs.Add(thirdParagraph);

presentation.Save("paragraph_indent.pptx", SaveFormat.Pptx);
```

परिणाम:

![The first-line indent of the paragraphs](first_line_indent.png)

### **हैंगिंग इंडेंट सेट करें**

हैंगिंग इंडेंट वह पैराग्राफ़ लेआउट है जहाँ पहली पंक्ति शेष पंक्तियों के बाएँ शुरू होती है। Aspose.Slides में इसे आप [IParagraphFormat.Indent](https://reference.aspose.com/slides/net/aspose.slides/iparagraphformat/indent/) प्रॉपर्टी के साथ बना सकते हैं। `Indent` को नकारात्मक मान पर सेट करने से पहली पंक्ति पैराग्राफ़ बॉडी के सापेक्ष बाएँ शिफ्ट होते हैं।

व्यवहार में, [IParagraphFormat.MarginLeft](https://reference.aspose.com/slides/net/aspose.slides/iparagraphformat/marginleft/) पैराग्राफ़ बॉडी की बायीँ स्थिति निर्धारित करता है, जबकि [IParagraphFormat.Indent](https://reference.aspose.com/slides/net/aspose.slides/iparagraphformat/indent/) उस मार्जिन के सापेक्ष पहली पंक्ति की स्थिति निर्धारित करता है। हैंगिंग इंडेंट बनाने के लिए एक सकारात्मक `MarginLeft` मान और नकारात्मक `Indent` मान सेट करें।

यह फ़ॉर्मेटिंग ग्रंथसूची, संदर्भ, शब्दकोश प्रविष्टियों आदि में उपयोगी है जहाँ रैप की गई पंक्तियाँ पैराग्राफ़ बॉडी के नीचे संरेखित हों, न कि पहली पंक्ति के प्रथम अक्षर के नीचे।

निम्न C# उदाहरण में [IParagraphFormat.MarginLeft](https://reference.aspose.com/slides/net/aspose.slides/iparagraphformat/marginleft/) को 40 और 60 पॉइंट तथा [IParagraphFormat.Indent](https://reference.aspose.com/slides/net/aspose.slides/iparagraphformat/indent/) को क्रमशः -20 और -30 पॉइंट सेट किया गया है। प्रत्येक पैराग्राफ़ में पहली पंक्ति रैप की गई पंक्तियों के बाएँ शुरू होती है; दूसरे पैराग्राफ़ में गहरा हैंगिंग इंडेंट है:

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 50, 50, 420, 220);
shape.FillFormat.FillType = FillType.NoFill;
shape.LineFormat.FillFormat.FillType = FillType.Solid;
shape.LineFormat.FillFormat.SolidFillColor.Color = Color.Gray;

var textFrame = shape.TextFrame;
textFrame.TextFrameFormat.AutofitType = TextAutofitType.Shape;
textFrame.Paragraphs.Clear();

var firstParagraph = new Paragraph { Text = "A hanging indent is created by combining a positive left margin with a negative indent. The first line starts to the left, while wrapped lines align with the paragraph body." };
firstParagraph.ParagraphFormat.DefaultPortionFormat.FillFormat.FillType = FillType.Solid;
firstParagraph.ParagraphFormat.DefaultPortionFormat.FillFormat.SolidFillColor.Color = Color.Black;
firstParagraph.ParagraphFormat.MarginLeft = 40;
firstParagraph.ParagraphFormat.Indent = -20;

var secondParagraph = new Paragraph { Text = "This second example uses a deeper hanging indent so the difference between the first line and the wrapped lines is easier to compare." };
secondParagraph.ParagraphFormat.DefaultPortionFormat.FillFormat.FillType = FillType.Solid;
secondParagraph.ParagraphFormat.DefaultPortionFormat.FillFormat.SolidFillColor.Color = Color.Black;
secondParagraph.ParagraphFormat.MarginLeft = 60;
secondParagraph.ParagraphFormat.Indent = -30;

textFrame.Paragraphs.Add(firstParagraph);
textFrame.Paragraphs.Add(secondParagraph);

presentation.Save("hanging_indent.pptx", SaveFormat.Pptx);
```

परिणाम:

![The hanging indent of the paragraphs](hanging_indent.png)

### **एंड पैराग्राफ़ रन प्रॉपर्टीज़ सेट करें**

[IParagraph.EndParagraphPortionFormat](https://reference.aspose.com/slides/net/aspose.slides/iparagraph/endparagraphportionformat/) प्रॉपर्टी पैराग्राफ़ एंड मार्क के फ़ॉर्मेट को नियंत्रित करती है। निम्न उदाहरण एक [PortionFormat](https://reference.aspose.com/slides/net/aspose.slides/portionformat/) बनाता है जिसमें [IBasePortionFormat.FontHeight](https://reference.aspose.com/slides/net/aspose.slides/ibaseportionformat/fontheight/) 48 पॉइंट और [IBasePortionFormat.LatinFont](https://reference.aspose.com/slides/net/aspose.slides/ibaseportionformat/latinfont/) Times New Roman पर सेट है। यह फ़ॉर्मेट दूसरे पैराग्राफ़ के एंड मार्क को असाइन किया जाता है, जबकि दृश्यमान टेक्स्ट पोर्शन अपरिवर्तित रहते हैं:

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("Test.pptx");
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 10, 10, 200, 250);
var textFrame = shape.TextFrame;
textFrame.Paragraphs.Clear();

var firstParagraph = new Paragraph();
firstParagraph.Portions.Add(new Portion("Sample text"));

var secondParagraph = new Paragraph();
secondParagraph.Portions.Add(new Portion("Sample text 2"));

var endParagraphFormat = new PortionFormat();
endParagraphFormat.FontHeight = 48;
endParagraphFormat.LatinFont = new FontData("Times New Roman");
secondParagraph.EndParagraphPortionFormat = endParagraphFormat;

textFrame.Paragraphs.Add(firstParagraph);
textFrame.Paragraphs.Add(secondParagraph);

presentation.Save("end_paragraph_format.pptx", SaveFormat.Pptx);
```

## **रेंडर की गई पंक्तियों की गणना करें**

पैराग्राफ़ नियम जो स्वचालित रैपिंग और लाइन समाप्ति पर विराम चिह्न को प्रभावित करते हैं, उनके लिए देखें [Control Line Breaking](/slides/hi/net/text-formatting/#control-line-breaking) और [Control Hanging Punctuation](/slides/hi/net/text-formatting/#control-hanging-punctuation)。

पैराग्राफ़ के लेआउट के बाद टेक्स्ट द्वारा अधिग्रहित लाइनों की संख्या गिनने के लिए [IParagraph.GetLinesCount](https://reference.aspose.com/slides/net/aspose.slides/iparagraph/getlinescount/) उपयोग करें। यह स्वचालित रैपिंग सहित उपयोगी है जब आप प्रस्तुति टेम्प्लेट में टेक्स्ट लंबाई और लेआउट की जाँच करना चाहते हैं।

पैराग्राफ़ एक आइटम है [ITextFrame.Paragraphs](https://reference.aspose.com/slides/net/aspose.slides/itextframe/paragraphs/) में, और यह कई रेंडर की गई लाइनों को कवर कर सकता है। पैराग्राफ़ के भीतर एक स्पष्ट लाइन ब्रेक नई पंक्ति बनाता है बिना नया पैराग्राफ़ बनाए। स्वचालित रैपिंग उपलब्ध चौड़ाई के आधार पर लाइनों का निर्माण करती है लेकिन टेक्स्ट में स्पष्ट लाइन‑ब्रेक नहीं डालती। इसलिए पैराग्राफ़ या लाइन‑ब्रेक कैरेक्टर गिनना रेंडर लाइनों की संख्या नहीं देता।

निम्न उदाहरण एक टेक्स्ट शैप बनाता है, उसकी लाइनों की गणना करता है, शैप को संकरी करता है और फिर टेक्स्ट को छोटे स्ट्रिंग से बदलता है। उदाहरण [ITextFrameFormat.WrapText](https://reference.aspose.com/slides/net/aspose.slides/itextframeformat/wraptext/) सक्षम करता है और [ITextFrameFormat.AutofitType](https://reference.aspose.com/slides/net/aspose.slides/itextframeformat/autofittype/) को अक्षम करता है ताकि शैप की चौड़ाई रैपिंग को नियंत्रित करे बिना टेक्स्ट को स्वचालित रूप से छोटा किए या शैप को री‑साइज़ किए। प्रत्येक माप [IParagraph.GetLinesCount](https://reference.aspose.com/slides/net/aspose.slides/iparagraph/getlinescount/) का उपयोग करता है। शैप आयाम पॉइंट में हैं। अंत में उदाहरण एक और पैराग्राफ़ जोड़ता है और टेक्स्ट फ़्रेम में सभी लाइन काउंट का योग करता है:

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 50, 50, 400, 200);
var textFrame = shape.TextFrame;
textFrame.TextFrameFormat.WrapText = NullableBool.True;
textFrame.TextFrameFormat.AutofitType = TextAutofitType.None;

var paragraph = textFrame.Paragraphs[0];
paragraph.ParagraphFormat.DefaultPortionFormat.FontHeight = 20;
paragraph.Text = "This text demonstrates how automatic wrapping changes the number of rendered lines.";
Console.WriteLine($"Original width: {paragraph.GetLinesCount()}");

shape.Width = 150;
Console.WriteLine($"Narrower shape: {paragraph.GetLinesCount()}");

paragraph.Text = "Short text.";
Console.WriteLine($"Shorter text: {paragraph.GetLinesCount()}");

var secondParagraph = new Paragraph { Text = "Another paragraph." };
secondParagraph.ParagraphFormat.DefaultPortionFormat.FontHeight = 20;
textFrame.Paragraphs.Add(secondParagraph);

var totalLineCount = 0;
foreach (var currentParagraph in textFrame.Paragraphs)
{
    totalLineCount += currentParagraph.GetLinesCount();
}
Console.WriteLine($"Total lines in the text frame: {totalLineCount}");
```

इन टेक्स्ट और आयामों के साथ, शैप को संकीर्ण करने से लाइन काउंट बढ़ता है, जबकि छोटे स्ट्रिंग से बदलने पर घटता है। सटीक गणना फ़ॉन्ट उपलब्धता, प्रतिस्थापन, फ़ॉन्ट आकार, मार्जिन, इंडेंट, रैपिंग और ऑटो‑फिट सेटिंग्स पर निर्भर करती है। टेम्प्लेट जाँचते समय लक्ष्य पर्यावरण के लिए अभिप्रेत फ़ॉन्ट और लेआउट सेटिंग्स उपयोग करें।

केवल लाइन काउंट यह निर्धारित नहीं करता कि टेक्स्ट कंटेनर से बाहर निकलेगा या नहीं। उपलब्ध ऊँचाई, लाइन‑हाइट, पैराग्राफ़ व लाइन स्पेसिंग, और ऑटो‑फिट व्यवहार भी महत्वपूर्ण हैं; यहाँ‑तक कि जब रैपिंग निष्क्रिय है तो एक ही लाइन भी उपलब्ध चौड़ाई से अधिक हो सकती है।

## **पैराग्राफ़ सामग्री आयात और निर्यात करें**

HTML का उपयोग करके टेक्स्ट को प्रस्तुति में लाएँ या मौजूदा पैराग्राफ़ को बाहर उपयोग के लिए निर्यात करें। यह खंड यह भी दिखाता है कि व्यक्तिगत पैराग्राफ़ को इमेज के रूप में कैसे रेंडर करें, जिसमें टेबल सेल में पैराग्राफ़ भी शामिल हैं।

### **HTML टेक्स्ट को पैराग्राफ़ में आयात करें**

[ParagraphCollection.AddFromHtml](https://reference.aspose.com/slides/net/aspose.slides/paragraphcollection/addfromhtml/) का उपयोग करके HTML मार्कअप को टेक्स्ट फ़्रेम में पैराग्राफ़ और पोर्शन में परिवर्तित करें।

यह C# उदाहरण फ़ाइल से HTML पढ़ता है और मार्कअप को [ParagraphCollection.AddFromHtml](https://reference.aspose.com/slides/net/aspose.slides/paragraphcollection/addfromhtml/) को पास करता है। यह टेक्स्ट फ़्रेम के डिफ़ॉल्ट पैराग्राफ़ को साफ़ करता है ताकि फ़्रेम में केवल आयातित सामग्री रहे। आयताकार शैप स्लाइड के प्रत्येक किनारे पर 10‑पॉइंट मार्जिन छोड़ता है:

```csharp
using System.IO;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shapeWidth = presentation.SlideSize.Size.Width - 20;
var shapeHeight = presentation.SlideSize.Size.Height - 20;
var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 10, 10, shapeWidth, shapeHeight);
shape.FillFormat.FillType = FillType.NoFill;
shape.TextFrame.Paragraphs.Clear();

using var reader = new StreamReader("file.html");
var html = reader.ReadToEnd();
shape.TextFrame.Paragraphs.AddFromHtml(html);

presentation.Save("html_text.pptx", SaveFormat.Pptx);
```

### **पैराग्राफ़ टेक्स्ट को HTML में निर्यात करें**

[ParagraphCollection.ExportToHtml](https://reference.aspose.com/slides/net/aspose.slides/paragraphcollection/exporttohtml/) का उपयोग करके चयनित पैराग्राफ़ रेंज को HTML के रूप में निर्यात करें। जब आप प्रस्तुति टेक्स्ट को वेबसाइट पर पुन: उपयोग करते हैं, तो आप स्थानीय जोर को फ़ॉन्ट, आकार या टेक्स्ट बॉक्स शैली को ले जा‑बिना संरक्षित करना चाह सकते हैं। निर्यातक कितनी दूर तक फ़ॉर्मेटिंग इनहेरिटेंस का अनुसरण करता है, इसे नियंत्रित करने के लिए [TextToHtmlConversionOptions.TextInheritanceLimit](https://reference.aspose.com/slides/net/aspose.slides.export/texttohtmlconversionoptions/textinheritancelimit/) सेट करें।

[the sample presentation](text-inheritance.pptx) डाउनलोड करें और इसे एप्लिकेशन की कार्य निदेशिका में रखें। इसकी पहली स्लाइड में एक टेक्स्ट शैप है जिसमें टेक्स्ट "Inherited text; explicit red 18pt" है। इनपुट जानबूझकर कई फ़ॉर्मेटिंग स्तरों का उपयोग करता है:

- प्रस्तुति की डिफ़ॉल्ट टेक्स्ट शैली Calibri और 28 pt आकार प्रदान करती है।
- टेक्स्ट फ़्रेम की प्रथम‑स्तर टेक्स्ट शैली नीला टेक्स्ट और इटैलिक देती है।
- पैराग्राफ़ स्पष्ट रूप से बोल्ड टेक्स्ट सेट करता है।
- दूसरा पोर्शन, "explicit red 18pt", स्पष्ट रूप से लाल टेक्स्ट और 18 pt आकार सेट करता है।

निम्न पूर्ण उदाहरण वही पैराग्राफ़ तीन बार निर्यात करता है। यह निर्यात मेथड को [TextToHtmlConversionOptions](https://reference.aspose.com/slides/net/aspose.slides.export/texttohtmlconversionoptions/) पास करता है और प्रत्येक परिणाम को अलग‑अलग UTF‑8 HTML फ़ाइल के रूप में लिखता है:

```csharp
using System.IO;
using System.Text;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("text-inheritance.pptx");
var textShape = (IAutoShape)presentation.Slides[0].Shapes[0];

var paragraphs = textShape.TextFrame.Paragraphs;
var modes = new[] { TextInheritanceLimit.All, TextInheritanceLimit.TextBox, TextInheritanceLimit.ParagraphOnly };

foreach (var mode in modes)
{
    var options = new TextToHtmlConversionOptions { TextInheritanceLimit = mode };

    var html = paragraphs.ExportToHtml(0, paragraphs.Count, options);
    File.WriteAllText($"{mode}.html", html, Encoding.UTF8);
}
```

जेनरेटेड HTML में प्रथम पोर्शन के लिए निम्न CSS शामिल है, "Inherited text; ". तालिका संबंधित डिक्लेरेशन दिखाती है; अन्य जेनरेटेड प्रॉपर्टी स्पष्टता के लिये छोड़ दी गई हैं।

| आउटपुट | प्रथम पोर्शन के लिए संबंधित CSS | रूप |
| --- | --- | --- |
| `All.html` | `font-family:'Calibri'; font-size:28pt; color:#0000ff; font-style:italic; font-weight:bold` | नीला, बोल्ड, इटैलिक टेक्स्ट 28 pt में Calibri, यदि वह फ़ॉन्ट उपलब्ध हो। |
| `TextBox.html` | `color:#0000ff; font-style:italic; font-weight:bold` | नीला, बोल्ड, इटैलिक टेक्स्ट; आसपास का पृष्ठ या ब्राउज़र फ़ॉन्ट परिवार और आकार प्रदान करता है। |
| `ParagraphOnly.html` | `font-weight:bold` | बोल्ड टेक्स्ट; आसपास का पृष्ठ या ब्राउज़र फ़ॉन्ट परिवार, आकार, रंग और इटैलिक शैली प्रदान करता है। |

दूसरा पोर्शन सभी तीन आउटपुट में `color:#ff0000`, `font-size:18pt` और `font-weight:bold` बनाए रखता है। यह `All` और `TextBox` में इटैलिक भी रखता है, लेकिन `ParagraphOnly` में नहीं। इनहेरिटेंस को प्रतिबंधित करने से पैराग्राफ़ या पोर्शन को स्पष्ट रूप से असाइन किया गया फ़ॉर्मेट हटता नहीं है।

फ़ाइलें एक ही ब्राउज़र में खोलें और तुलना करें। दो प्रतिबंधित मोड में छोड़ी गई CSS प्रॉपर्टी गंतव्य पृष्ठ की शैली या ब्राउज़र डिफ़ॉल्ट द्वारा हल की जाती हैं, इसलिए अंतिम रूप इस पर निर्भर करता है कि HTML कहाँ उपयोग किया गया है।

### **निर्यातित पैराग्राफ़ को UTF‑8 HTML के रूप में सहेजें**

[ITextToHtmlConversionOptions.EncodingName](https://reference.aspose.com/slides/net/aspose.slides.export/itexttohtmlconversionoptions/encodingname/) वह charset सेट करता है जो [ParagraphCollection.ExportToHtml](https://reference.aspose.com/slides/net/aspose.slides/paragraphcollection/exporttohtml/) द्वारा लौटाए गए HTML स्ट्रिंग में घोषित होता है। जब आप उस स्ट्रिंग को सहेजते हैं, तो `File.WriteAllText` को दिया गया एन्कोडिंग वास्तविक बाइट्स तय करता है। दोनों में समान एन्कोडिंग उपयोग करें ताकि ब्राउज़र बहुभाषी टेक्स्ट को ठीक से डिकोड कर सके।

```csharp
using System.IO;
using System.Text;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 0, 0, 400, 100);
shape.TextFrame.Text = "Café | Ωω | 日本語 | 😀";

var options = new TextToHtmlConversionOptions 
{ 
    EncodingName = "utf-8", 
    AddClipboardFragmentHeader = false 
};

var paragraphs = shape.TextFrame.Paragraphs;
var html = paragraphs.ExportToHtml(0, paragraphs.Count, options);
File.WriteAllText("paragraphs.html", html, new UTF8Encoding(false));
```

सहेजी गई फ़ाइल `charset=utf-8` घोषित करती है और UTF‑8 बाइट्स रखती है। ब्राउज़र में `paragraphs.html` खोलने पर टेक्स्ट “Café | Ωω | 日本語 | 😀” संरक्षित रहता है।

### **HTML क्लिपबोर्ड फ्रैगमेंट जेनरेट करें**

[AddClipboardFragmentHeader](https://reference.aspose.com/slides/net/aspose.slides.export/texttohtmlconversionoptions/addclipboardfragmentheader/) को `false` रखने से साधारण HTML मिलती है और `true` रखने से क्लिपबोर्ड हेडर सहित HTML मिलती है। दोनों कॉल एक स्ट्रिंग लौटाते हैं। हेडर आसपास के HTML (`StartHTML` और `EndHTML`) और पेस्ट करने वाले सामग्री (`StartFragment` और `EndFragment`) के UTF‑8 बाइट ऑफ़सेट देता है।

यह उदाहरण दो फ़ॉर्मेटेड पैराग्राफ़ को साधारण HTML (`html`) और HTML क्लिपबोर्ड फ्रैगमेंट (`clipboardHtml`) के रूप में निर्यात करता है। फ्रैगमेंट को सिस्टम क्लिपबोर्ड पर लिखना एक अलग एप्लिकेशन चरण है। एक क्लिपबोर्ड API जो रॉ HTML क्लिपबोर्ड बाइट्स स्वीकार करती है, वह BOM‑रहित UTF‑8 की आवश्यकता रखती है।

```cs
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 0, 0, 400, 100);
var paragraphs = shape.TextFrame.Paragraphs;
paragraphs.Clear();
paragraphs.AddFromHtml("<p>Status: <b>Ready</b></p><p><i>Next steps</i></p>");

var options = new TextToHtmlConversionOptions { AddClipboardFragmentHeader = false };
var html = paragraphs.ExportToHtml(0, paragraphs.Count, options);

options.AddClipboardFragmentHeader = true;
var clipboardHtml = paragraphs.ExportToHtml(0, paragraphs.Count, options);
```

### **पैराग्राफ़ को इमेज के रूप में रेंडर करें**

[IParagraph.GetImage](https://reference.aspose.com/slides/net/aspose.slides/iparagraph/getimage/) व्यक्तिगत पैराग्राफ़ को सीधे रेंडर करता है और एक [IImage](https://reference.aspose.com/slides/net/aspose.slides/iimage/) लौटाता है। आप परिणाम को [IImage.Save](https://reference.aspose.com/slides/net/aspose.slides/iimage/save/) से फ़ाइल या स्ट्रीम में सहेज सकते हैं। आपको कंटेनिंग शैप को रेंडर करने या बिटमैप को मैन्युअली क्रॉप करने की आवश्यकता नहीं।

यदि पैराग्राफ़ नहीं मिला, वैध रेंडरिंग बाउंड नहीं है, या रेंडर नहीं हो सकता, तो [IParagraph.GetImage](https://reference.aspose.com/slides/net/aspose.slides/iparagraph/getimage/) `null` लौटा सकता है। सहेजने से पहले परिणाम की जाँच करें और उपयोग के बाद लौटाए गये इमेज को डिस्पोज़ करें।

#### **डिफ़ॉल्ट स्केल पर पैराग्राफ़ रेंडर करें**

उदाहरण एक प्रस्तुति का उपयोग करता है जिसमें एक स्लाइड है और उसकी पहली शैप एक टेक्स्ट बॉक्स है जिसमें तीन पैराग्राफ़ हैं।

![The text box with three paragraphs](paragraph_to_image_input.png)

निम्न उदाहरण इंडेक्स 1 पर स्थित दूसरे पैराग्राफ़ को चुनता है और [IParagraph.GetImage](https://reference.aspose.com/slides/net/aspose.slides/iparagraph/getimage/) को बिना स्केल पैरामीटर के कॉल करता है। यह जाँचता है कि शैप में आवश्यक पैराग्राफ़ मौजूद है और रेंडरिंग इमेज लौटाती है, फिर [IImage.Save](https://reference.aspose.com/slides/net/aspose.slides/iimage/save/) से PNG प्रारूप में सहेजता है। `using` घोषणा उपयोग के बाद इमेज को डिस्पोज़ करती है।

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation("sample.pptx");
var shape = presentation.Slides[0].Shapes[0];

if (shape is IAutoShape textShape && 
    textShape.TextFrame != null && 
    textShape.TextFrame.Paragraphs.Count > 1)
{
    var paragraph = textShape.TextFrame.Paragraphs[1];
    using var paragraphImage = paragraph.GetImage();

    if (paragraphImage != null)
    {
        paragraphImage.Save("paragraph.png", ImageFormat.Png);
    }
    else
    {
        Console.WriteLine("The paragraph could not be rendered.");
    }
}
else
{
    Console.WriteLine("The expected text shape or paragraph was not found.");
}
```

परिणाम:

![The paragraph image](paragraph_to_image_output.png)

#### **टेबल सेल में स्केल के साथ पैराग्राफ़ रेंडर करें**

`float scaleX` और `float scaleY` पैरामीटर स्वीकार करने वाले [IParagraph.GetImage](https://reference.aspose.com/slides/net/aspose.slides/iparagraph/getimage/) ओवरलोड का उपयोग करके क्षैतिज और लंबवत स्केल फ़ैक्टर सेट करें। निम्न उदाहरण एक टेबल बनाता है, पहले सेल में पैराग्राफ़ को उसकी डिफ़ॉल्ट चौड़ाई और ऊँचाई के दो गुना पर रेंडर करता है, और परिणाम PNG इमेज के रूप में सहेजता है।

```csharp
using System;
using Aspose.Slides;

var scaleX = 2f;
var scaleY = 2f;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var table = slide.Shapes.AddTable(50, 50, new[] { 300d }, new[] { 80d });
var paragraph = table[0, 0].TextFrame.Paragraphs[0];
paragraph.Text = "Text in a table cell";

using var paragraphImage = paragraph.GetImage(scaleX, scaleY);
if (paragraphImage != null)
{
    paragraphImage.Save("table_paragraph.png", ImageFormat.Png);
}
else
{
    Console.WriteLine("The paragraph could not be rendered.");
}
```

स्केल फ़ैक्टर `1` उस अक्ष को डिफ़ॉल्ट पिक्सेल आकार पर रखता है। उदाहरण के लिए, दोनों फ़ैक्टर `2` होने से इमेज की चौड़ाई और ऊँचाई लगभग दो गुना हो जाती है, जिससे चार गुना पिक्सेल बनते हैं। बड़े फ़ैक्टर सामान्यतः ज़ूम या हाई‑रेज़ोल्यूशन आउटपुट के लिए तेज़ टेक्स्ट बनाते हैं, लेकिन मेमोरी उपयोग और फ़ाइल आकार भी बढ़ाते हैं। `1` से नीचे के फ़ैक्टर छोटे इमेज बनाते हैं जिसमें विवरण कम होता है। समान फ़ैक्टर का उपयोग करके पैराग्राफ़ के अनुपात को बनाए रखें; विभिन्न क्षैतिज और लंबवत फ़ैक्टर आउटपुट को अलग‑अलग स्ट्रेच करेंगे।

पूर्ण शैप को [IShape.GetImage](https://reference.aspose.com/slides/net/aspose.slides/ishape/getimage/) से रेंडर करना तब उपयोगी रहता है जब आउटपुट में शैप का फ़िल, बॉर्डर या अन्य दृश्य संदर्भ शामिल हो। केवल पैराग्राफ़‑इमेज के लिए [IParagraph.GetImage](https://reference.aspose.com/slides/net/aspose.slides/iparagraph/getimage/) उपयोग करें।

## **FAQ**

**क्या मैं टेक्स्ट फ़्रेम में लाइन रैपिंग को पूरी तरह बंद कर सकता हूँ?**

हां। लाइन रैपिंग को बंद करने के लिए [ITextFrameFormat.WrapText](https://reference.aspose.com/slides/net/aspose.slides/itextframeformat/wraptext/) को `false` सेट करें।

**मैं किसी विशिष्ट पैराग्राफ़ की स्लाइड पर सटीक बॉउंड्स कैसे प्राप्त करूँ?**

पैराग्राफ़ का बाउंडिंग रेक्टेंगल प्राप्त करने के लिए [IParagraph.GetRect](https://reference.aspose.com/slides/net/aspose.slides/iparagraph/getrect/) इस्तेमाल करें। व्यक्तिगत पोर्शन की बॉउंड्स के लिए [IPortion.GetRect](https://reference.aspose.com/slides/net/aspose.slides/iportion/getrect/) उपयोग करें।

**पैराग्राफ़ संरेखण (बाएँ, दाएँ, केंद्र या जस्टिफ़ाई) कहाँ नियंत्रित होता है?**

[IParagraphFormat.Alignment](https://reference.aspose.com/slides/net/aspose.slides/iparagraphformat/alignment/) पैराग्राफ़‑स्तर सेटिंग है और यह पूरे पैराग्राफ़ पर लागू होती है, चाहे व्यक्तिगत पोर्शन फ़ॉर्मेटिंग कुछ भी हो।

हर पंक्ति में विभिन्न फ़ॉन्ट आकार वाले पोर्शन को ऊर्ध्वाधर रूप से संरेखित करने के लिए देखें [Align Fonts Within a Line](/slides/hi/net/text-formatting/#align-fonts-within-a-line)।

**क्या मैं पैराग्राफ़ के भाग के लिए प्रूफ़िंग भाषा सेट कर सकता हूँ?**

हां। व्यक्तिगत पोर्शन के लिए [IBasePortionFormat.LanguageId](https://reference.aspose.com/slides/net/aspose.slides/ibaseportionformat/languageid/) सेट करें, जिससे एक पैराग्राफ़ में कई भाषाओं का टेक्स्ट हो सकता है।