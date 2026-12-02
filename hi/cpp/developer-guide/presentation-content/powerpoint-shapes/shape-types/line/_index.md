---
title: "C++ में प्रस्तुतियों में लाइन आकार जोड़ें"
linktitle: "रेखा"
type: docs
weight: 50
url: /hi/cpp/line/
keywords:
- रेखा
- रेखा बनाएं
- रेखा जोड़ें
- सादी रेखा
- रेखा कॉन्फ़िगर करें
- रेखा अनुकूलित करें
- डैश शैली
- तीर-शिखर
- PowerPoint
- प्रस्तुतीकरण
- C++
- Aspose.Slides
description: "C++ के लिए Aspose.Slides का उपयोग करके PowerPoint स्लाइड्स में क्षैतिज रेखाएँ और तीर जोड़ें। रेखा की चौड़ाई, डैश पैटर्न, रंग और तीर-शिखर को अनुकूलित करें।"
---
## **सारांश**

Aspose.Slides for C++ आपको PowerPoint स्लाइड्स पर रेखाएँ बनाना और उन्हें C++ में फ़ॉर्मेट करना देता है। नीचे के उदाहरण समान क्षैतिज रेखा का उपयोग करते हैं ताकि उसकी स्थिति और लंबाई कैसे सेट की जाती है तथा उसकी स्ट्रोक और तीर‑शिखर उसके स्वरूप को कैसे बदलते हैं, दिखाया जा सके।

## **साधारण रेखा बनाएं**

[AddAutoShape](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addautoshape/) को [ShapeType::Line](https://reference.aspose.com/slides/cpp/aspose.slides/shapetype/) के साथ उपयोग करके पहले स्लाइड पर रेखा बनाएँ। रेखा बाएँ किनारे से 50 पॉइंट और शीर्ष से 150 पॉइंट पर शुरू होती है। 300 पॉइंट की चौड़ाई और शून्य ऊँचाई इसे दाएँ की ओर क्षैतिज रूप से विस्तारित करती है।

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/IAutoShape.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

slide->get_Shapes()->AddAutoShape(ShapeType::Line, 50, 150, 300, 0);

presentation->Save(u"PlainLine.pptx", SaveFormat::Pptx);
```

## **तीर‑आकार की रेखा बनाएं**

[get_LineFormat](https://reference.aspose.com/slides/cpp/aspose.slides/shape/get_lineformat/) का उपयोग करके रेखा को शैलीबद्ध करें और उसके अंत बिंदुओं को स्वतंत्र रूप से सेट करें। इस उदाहरण में, बाएँ छोर को एक छोटा अंडाकार दर्शाता है और दाएँ छोर को एक लंबा त्रिकोणीय तीर‑शिखर दिखाता है। Maroon स्ट्रोक 10 पॉइंट चौड़ी है, दो पतली स्ट्राइप के बीच एक मोटी स्ट्राइप है और दोहराया गया dash‑dot पैटर्न है।

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/IAutoShape.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <DOM/ILineFormat.h>
#include <DOM/LineArrowheadStyle.h>
#include <DOM/LineArrowheadLength.h>
#include <DOM/IColorFormat.h>
#include <DOM/ILineFillFormat.h>
#include <DOM/FillType.h>
#include <DOM/LineStyle.h>
#include <DOM/LineDashStyle.h>
#include <drawing/color.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto arrow = slide->get_Shapes()->AddAutoShape(ShapeType::Line, 50, 150, 300, 0);
auto lineFormat = arrow->get_LineFormat();

lineFormat->set_Style(LineStyle::ThickBetweenThin);
lineFormat->set_Width(10);
lineFormat->set_DashStyle(LineDashStyle::DashDot);
lineFormat->get_FillFormat()->set_FillType(FillType::Solid);
lineFormat->get_FillFormat()->get_SolidFillColor()->set_Color(System::Drawing::Color::get_Maroon());

lineFormat->set_BeginArrowheadStyle(LineArrowheadStyle::Oval);
lineFormat->set_BeginArrowheadLength(LineArrowheadLength::Short);
lineFormat->set_EndArrowheadStyle(LineArrowheadStyle::Triangle);
lineFormat->set_EndArrowheadLength(LineArrowheadLength::Long);

presentation->Save(u"ArrowLine.pptx", SaveFormat::Pptx);
```

## **तीर‑शिखर की चौड़ाई की तुलना**

[set_Width](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_width/) पॉइंट में रेखा की मोटाई सेट करता है। प्रत्येक छोर पर, तीर‑शिखर शैली आकार निर्धारित करती है, लंबाई रेखा के साथ उसका आकार तय करती है, और चौड़ाई रेखा के पार उसका आकार सेट करती है। [set_BeginArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_beginarrowheadwidth/) और [set_EndArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_endarrowheadwidth/) प्रत्येक [LineArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/linearrowheadwidth/) से पूर्वनिर्धारित सापेक्ष आकार लेते हैं: `Narrow`, `Medium`, या `Wide`। आप प्रत्येक छोर पर एक दृश्यमान तीर‑शिखर शैली चुनें जिसे आप स्वरूपित करना चाहते हैं। `None` के साथ, उस छोर पर चौड़ाई सेटिंग का कोई दृश्यमान प्रभाव नहीं होता।

यह उदाहरण चार 6‑पॉइंट रेखाओं को मध्यम‑लंबाई के त्रिकोणीय तीर‑शिखर के साथ बनाता है। केवल तीर‑शिखर की चौड़ाई बदली गई है। अंतिम रेखा में संकीर्ण प्रारंभिक तीर‑शिखर और विस्तृत अंतिम तीर‑शिखर का संयोजन है।

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/IAutoShape.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <DOM/ILineFormat.h>
#include <DOM/LineArrowheadStyle.h>
#include <DOM/LineArrowheadLength.h>
#include <DOM/LineArrowheadWidth.h>
#include <utility>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto narrow = LineArrowheadWidth::Narrow;
auto medium = LineArrowheadWidth::Medium;
auto wide = LineArrowheadWidth::Wide;
const std::pair<LineArrowheadWidth, LineArrowheadWidth> widths[] = {{narrow, narrow}, {medium, medium}, {wide, wide}, {narrow, wide}};

auto y = 60;
for (const auto& width : widths)
{
    auto line = slide->get_Shapes()->AddAutoShape(ShapeType::Line, 50, y, 300, 0);
    auto format = line->get_LineFormat();
    format->set_Width(6);
    format->set_BeginArrowheadStyle(LineArrowheadStyle::Triangle);
    format->set_EndArrowheadStyle(LineArrowheadStyle::Triangle);
    format->set_BeginArrowheadLength(LineArrowheadLength::Medium);
    format->set_EndArrowheadLength(LineArrowheadLength::Medium);
    format->set_BeginArrowheadWidth(width.first);
    format->set_EndArrowheadWidth(width.second);
    y += 50;
}

presentation->Save(u"ArrowheadWidths.pptx", SaveFormat::Pptx);
```

ऊपर से नीचे की ओर, PowerPoint दो संकीर्ण तीर‑शिखर, दो मध्यम तीर‑शिखर, दो विस्तृत तीर‑शिखर, और एक संकीर्ण बायाँ तीर‑शिखर को विस्तृत दायाँ तीर‑शिखर के साथ दिखाता है।

![विभिन्न प्रारंभ तथा समाप्ति तीर‑शिखर चौड़ाई के साथ समान मोटाई वाली चार क्षैतिज रेखाएँ](arrowhead-widths.png)

## **अक्सर पूछे जाने वाले प्रश्न**

**मैं कैसे सुनिश्चित करूँ कि जब आकृतियां हिलें तो रेखा उनसे जुड़ी रहे?**

एक [Connector](https://reference.aspose.com/slides/cpp/aspose.slides/connector/) का उपयोग करें और [अपनी सिरे आकृतियों से जोड़ें](/slides/hi/cpp/connector/)। साधारण रेखा आकृतियों के चलने पर भी अपनी जगह बनी रहती है।

**जब रेखा थीम सेटिंग्स विरासत में लेती है तो PowerPoint द्वारा प्रदर्शित रेखा फ़ॉर्मेटिंग को कैसे पढ़ूं?**

[प्रभावी गुणों](/slides/hi/cpp/shape-effective-properties/) को पढ़ें। [ILineFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformateffectivedata/) आपको हल हुई स्ट्रोक सेटिंग्स देता है, और [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilinefillformateffectivedata/) आपको हल हुई फ़िल सेटिंग्स देता है।

**क्या मैं उपयोगकर्ताओं को रेखा को स्थानांतरित या आकार बदलने से रोक सकता हूँ?**

हाँ। [get_AutoShapeLock](https://reference.aspose.com/slides/cpp/aspose.slides/autoshape/get_autoshapelock/) का उपयोग करके [स्थानांतरण, आकार बदलना, या दोनों को लॉक करें](/slides/hi/cpp/applying-protection-to-presentation/)।