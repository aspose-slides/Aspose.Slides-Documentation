---
title: प्रेजेंटेशन में .NET के साथ लाइन शेप्स जोड़ें
linktitle: लाइन
type: docs
weight: 50
url: /hi/net/line/
aliases:
  - /hi/net/Line/
keywords:
- लाइन
- लाइन बनाएं
- लाइन जोड़ें
- साधारण लाइन
- लाइन कॉन्फ़िगर करें
- लाइन कस्टमाइज़ करें
- डैश शैली
- एरोहेड
- पावरपॉइंट
- प्रस्तुति
- .NET
- C#
- Aspose.Slides
description: "C# के साथ Aspose.Slides for .NET का उपयोग करके PowerPoint स्लाइड्स में क्षैतिज रेखाएँ और तीर जोड़ें। लाइन की चौड़ाई, डैश पैटर्न, रंग और एरोहेड को कस्टमाइज़ करें।"
---
## **अवलोकन**

Aspose.Slides for .NET आपको PowerPoint स्लाइड पर रेखाएँ बनाना और उन्हें C# में फॉर्मेट करना देता है। नीचे दिए गए उदाहरण एक ही क्षैतिज रेखा का उपयोग करके दिखाते हैं कि उसकी स्थिति और लंबाई कैसे सेट की जाती है और उसकी स्ट्रोक और एरोहेड्स उसकी उपस्थिति को कैसे बदलते हैं।

## **साधारण रेखा बनाएं**

पहली स्लाइड पर रेखा बनाने के लिए [AddAutoShape](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addautoshape/) को [ShapeType.Line](https://reference.aspose.com/slides/net/aspose.slides/shapetype/) के साथ उपयोग करें। रेखा बाएँ किनारे से 50 पॉइंट और शीर्ष से 150 पॉइंट पर शुरू होती है। 300 पॉइंट की चौड़ाई और शून्य ऊँचाई इसे क्षैतिज रूप से दाएँ विस्तार देती है।

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

slide.Shapes.AddAutoShape(ShapeType.Line, 50, 150, 300, 0);

presentation.Save("PlainLine.pptx", SaveFormat.Pptx);
```

## **तीर-आकार वाली रेखा बनाएं**

रेखा को शैली देने और उसके अंत बिंदुओं को स्वतंत्र रूप से सेट करने के लिए [LineFormat](https://reference.aspose.com/slides/net/aspose.slides/shape/lineformat/) का उपयोग करें। इस उदाहरण में, बाएँ छोर को एक छोटा अंडाकार चिह्नित करता है और दाएँ छोर को एक लंबा त्रिकोणीय तीर दर्शाता है। मारून स्ट्रोक की चौड़ाई 10 पॉइंट है, जिसमें दो पतली धारियों के बीच एक मोटी धारी और दोहरावदार डैश-डॉट पैटर्न है।

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var arrow = slide.Shapes.AddAutoShape(ShapeType.Line, 50, 150, 300, 0);
var lineFormat = arrow.LineFormat;

lineFormat.Style = LineStyle.ThickBetweenThin;
lineFormat.Width = 10;
lineFormat.DashStyle = LineDashStyle.DashDot;
lineFormat.FillFormat.FillType = FillType.Solid;
lineFormat.FillFormat.SolidFillColor.Color = Color.Maroon;

lineFormat.BeginArrowheadStyle = LineArrowheadStyle.Oval;
lineFormat.BeginArrowheadLength = LineArrowheadLength.Short;
lineFormat.EndArrowheadStyle = LineArrowheadStyle.Triangle;
lineFormat.EndArrowheadLength = LineArrowheadLength.Long;

presentation.Save("ArrowLine.pptx", SaveFormat.Pptx);
```

## **एरोहेड चौड़ाइयों की तुलना**

[Width](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/width/) रेखा की मोटाई पॉइंट में सेट करता है। प्रत्येक छोर पर, एरोहेड शैली आकार निर्धारित करती है, लंबाई रेखा के साथ इसकी लंबाई सेट करती है, और चौड़ाई रेखा के पार इसकी चौड़ाई सेट करती है। [BeginArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/beginarrowheadwidth/) और [EndArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/endarrowheadwidth/) क्रमशः [LineArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/linearrowheadwidth/) से पूर्वनिर्धारित सापेक्ष आकार लेते हैं: `Narrow`, `Medium`, या `Wide`। प्रत्येक छोर पर एक दृश्यमान एरोहेड शैली चुनें जिसे आप फॉर्मेट करना चाहते हैं। `None` के साथ, चौड़ाई सेटिंग का उस छोर पर कोई दृश्य प्रभाव नहीं होता।

यह उदाहरण चार 6- पॉइंट रेखाएँ मध्य-लंबाई त्रिकोणीय एरोहेड्स के साथ बनाता है। केवल एरोहेड की चौड़ाइयाँ बदलती हैं। अंतिम रेखा में एक संकरी प्रारंभिक एरोहेड और एक विस्तृत समाप्ति एरोहेड संयोजित होते हैं।

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var narrow = LineArrowheadWidth.Narrow;
var medium = LineArrowheadWidth.Medium;
var wide = LineArrowheadWidth.Wide;
var widths = new[] { (narrow, narrow), (medium, medium), (wide, wide), (narrow, wide) };

var y = 60;
foreach (var (startWidth, endWidth) in widths)
{
    var line = slide.Shapes.AddAutoShape(ShapeType.Line, 50, y, 300, 0);
    var format = line.LineFormat;
    format.Width = 6;
    format.BeginArrowheadStyle = format.EndArrowheadStyle = LineArrowheadStyle.Triangle;
    format.BeginArrowheadLength = format.EndArrowheadLength = LineArrowheadLength.Medium;
    format.BeginArrowheadWidth = startWidth;
    format.EndArrowheadWidth = endWidth;
    y += 50;
}

presentation.Save("ArrowheadWidths.pptx", SaveFormat.Pptx);
```

ऊपर से नीचे की ओर, PowerPoint दो संकरी एरोहेड, दो मध्यम एरोहेड, दो विस्तृत एरोहेड, और एक संकरी बायीं एरोहेड के साथ विस्तृत दायीं एरोहेड दिखाता है।

![समान मोटाई वाली चार क्षैतिज रेखाएँ विभिन्न प्रारम्भ और समाप्ति एरोहेड चौड़ाइयों के साथ](arrowhead-widths.png)

## **अक्सर पूछे जाने वाले प्रश्न**

**मैं कैसे सुनिश्चित करूँ कि रेखा आकारों से जुड़ी रहे जब वे मूव हों?**

एक [Connector](https://reference.aspose.com/slides/net/aspose.slides/connector/) का उपयोग करें और [उसके अंत बिंदुओं को आकारों से संलग्न करें](/slides/hi/net/connector/)। एक साधारण रेखा आकारों के गति करने पर भी अपनी जगह बनी रहती है।

**मैं कैसे पढ़ सकता हूँ कि PowerPoint रेखा के थीम सेटिंग्स विरासत में लेने पर कौन सा फॉर्मेट दिखाता है?**

[effective properties](/slides/hi/net/shape-effective-properties/) के बारे में पढ़ें। [ILineFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilineformateffectivedata/) आपको हल किए गए स्ट्रोक सेटिंग्स देता है, और [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilinefillformateffectivedata/) आपको हल किए गए भराव सेटिंग्स देता है।

**क्या मैं उपयोगकर्ताओं को रेखा को स्थानांतरित या आकार बदलने से रोक सकता हूँ?**

हां। [AutoShapeLock](https://reference.aspose.com/slides/net/aspose.slides/autoshape/autoshapelock/) का उपयोग करके [गति, आकार परिवर्तन, या दोनों को लॉक करें](/slides/hi/net/applying-protection-to-presentation/)।