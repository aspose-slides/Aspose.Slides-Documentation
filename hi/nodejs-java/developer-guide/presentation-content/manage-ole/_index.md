---
title: JavaScript का उपयोग करके प्रस्तुतियों में OLE ऑब्जेक्ट प्रबंधित करें
linktitle: OLE प्रबंधित करें
type: docs
weight: 40
url: /hi/nodejs-java/manage-ole/
keywords:
- OLE ऑब्जेक्ट
- ऑब्जेक्ट लिंकिंग एवं एम्बेडिंग
- OLE जोड़ें
- OLE एम्बेड करें
- ऑब्जेक्ट जोड़ें
- ऑब्जेक्ट एम्बेड करें
- फ़ाइल जोड़ें
- फ़ाइल एम्बेड करें
- लिंक्ड ऑब्जेक्ट
- लिंक्ड फ़ाइल
- OLE बदलें
- OLE आइकन
- OLE शीर्षक
- OLE निकालें
- ऑब्जेक्ट निकालें
- फ़ाइल निकालें
- PowerPoint
- प्रस्तुति
- Node.js
- JavaScript
- Aspose.Slides
description: "फ़ाइलों को एम्बेड करें, Excel कार्यपुस्तिकाएँ लिंक करें, OLE प्रीव्यू अपडेट करें, और Aspose.Slides for Node.js via Java के साथ PowerPoint प्रस्तुतियों से एम्बेडेड फ़ाइलों को निकालें।"
---
## **परिचय**

Object Linking and Embedding (OLE) पावरपॉइंट स्लाइड को किसी अन्य अनुप्रयोग में निर्मित वस्तु, जैसे कि एक्सेल वर्कबुक से चार्ट, को शामिल करने की अनुमति देता है। एम्बेडेड ऑब्जेक्ट अपना डेटा प्रस्तुति में संग्रहीत करता है। लिंक्ड ऑब्जेक्ट बाहरी फ़ाइल को संदर्भित करता है।

PowerPoint ऑब्जेक्ट को आइकन के रूप में दिखा सकता है या उसकी सामग्री का पूर्वावलोकन प्रदर्शित कर सकता है। ऑब्जेक्ट पर डबल-क्लिक करने से जब संबंधित अनुप्रयोग उपलब्ध हो तो वह संपादन के लिए सक्रिय हो जाता है। [Aspose.Slides for Node.js via Java](https://products.aspose.com/slides/nodejs-java/) दोनों एम्बेडेड और लिंक्ड ऑब्जेक्ट को एक [OleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/) के रूप में दर्शाता है।

## **स्लाइड्स में OLE ऑब्जेक्ट फ्रेम जोड़ें**

एक चार्ट वाले एक्सेल वर्कबुक को एम्बेड करने के लिए, वर्कबुक बाइट्स और `xlsx` एक्सटेंशन को [OleEmbeddedDataInfo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/) में पास करें। एक्सटेंशन फ़ाइल प्रकार की पहचान करता है ताकि PowerPoint संबंधित अनुप्रयोग का चयन कर सके। इस उदाहरण में, [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) वर्कबुक को पहले स्लाइड पर रखता है और फ्रेम का आकार स्लाइड को कवरेज करने के लिए सेट करता है।

```javascript
const slides = require("aspose.slides.via.java");
const fs = require("fs");
const java = require("java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);
    const slideSize = presentation.getSlideSize().getSize();

    const workbookBuffer = fs.readFileSync("book.xlsx");
    const workbookBytes = java.newArray("byte", Array.from(new Int8Array(workbookBuffer)));
    const data = new slides.OleEmbeddedDataInfo(workbookBytes, "xlsx");
    slide.getShapes().addOleObjectFrame(0, 0, slideSize.getWidth(), slideSize.getHeight(), data);

    presentation.save("output.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **लिंक्ड OLE ऑब्जेक्ट फ्रेम जोड़ें**

लिंक्ड ओवरलोड वाले [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) में OLE क्लास पहचानकर्ता और स्रोत फ़ाइल का पथ दिया जाता है। यहाँ, `Excel.Sheet.12` एक एक्सेल वर्कबुक की पहचान करता है। यह उदाहरण पहले स्लाइड के शीर्ष और बाएँ किनारे से 20 पॉइंट की दूरी पर 200 × 150 पॉइंट का फ्रेम रखता है। वर्कबुक को संग्रहित पथ पर उपलब्ध रहना चाहिए ताकि PowerPoint इसे खोल सके।

```javascript
const slides = require("aspose.slides.via.java");
const path = require("path");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const workbookPath = path.resolve("book.xlsx");
    slide.getShapes().addOleObjectFrame(20, 20, 200, 150, "Excel.Sheet.12", workbookPath);

    presentation.save("output.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **OLE ऑब्जेक्ट फ्रेम तक पहुँच**

एक एम्बेडेड OLE फ्रेम में संग्रहीत फ़ाइल को पढ़ने के लिए [getEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getEmbeddedData) का उपयोग करें। यह उदाहरण पहले स्लाइड पर पहली आकृति को जांचता है और जब एम्बेडेड डेटा उपलब्ध हो तो फ़ाइल एक्सटेंशन और बाइट गिनती प्रदर्शित करता है।

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation("sample.pptx");
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const frame = shapes.size() > 0 ? shapes.get_Item(0) : null;
    if (!frame || !java.instanceOf(frame, "com.aspose.slides.OleObjectFrame") || frame.isObjectLink()) {
        console.log("The first shape is not an embedded OLE object.");
        return;
    }

    const data = frame.getEmbeddedData();
    const bytes = data && data.getEmbeddedFileData();
    if (!bytes || bytes.length === 0) {
        console.log("The frame contains no embedded file data.");
        return;
    }

    console.log(`Embedded file extension: ${data.getEmbeddedFileExtension()}, size: ${bytes.length} bytes.`);
} finally {
    presentation.dispose();
}
```

### **लिंक्ड OLE ऑब्जेक्ट फ्रेम गुणों तक पहुँच**

लिंक्ड फ्रेम के लिए, [isObjectLink](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#isObjectLink) सत्य लौटाता है और [getLinkPathLong](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getLinkPathLong) स्रोत फ़ाइल की पहचान करता है। यह उदाहरण पहले स्लाइड पर पहली आकृति के लिए संग्रहीत पथ को प्रदर्शित करता है। एक PPT प्रस्तुति रिलेटिव पथ भी संग्रहीत कर सकती है, जिसे उदाहरण [getLinkPathRelative](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getLinkPathRelative) के साथ पढ़ता है और जब उपलब्ध हो तो प्रदर्शित करता है।

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation("sample.ppt");
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const frame = shapes.size() > 0 ? shapes.get_Item(0) : null;
    if (!frame || !java.instanceOf(frame, "com.aspose.slides.OleObjectFrame") || !frame.isObjectLink()) {
        console.log("The first shape is not a linked OLE object.");
        return;
    }

    console.log("Linked file:", frame.getLinkPathLong());
    const relativePath = frame.getLinkPathRelative();
    if (relativePath) {
        console.log("Relative path:", relativePath);
    }
} finally {
    presentation.dispose();
}
```

## **OLE ऑब्जेक्ट डेटा बदलें**

{{% alert color="info" title="Note" %}}
यह उदाहरण एम्बेडेड वर्कबुक को संपादित करने के लिए [Aspose.Cells for Java](https://docs.aspose.com/cells/java/) का उपयोग करता है। Aspose.Cells JAR को कार्य निर्देशिका में `aspose-cells.jar` के रूप में रखें ताकि उदाहरण इसे Aspose.Slides लोड करने से पहले क्लासपाथ में जोड़ सके।
{{% /alert %}}

उदाहरण पहले स्लाइड पर पहली आकृति में एक एम्बेडेड XLSX वर्कबुक की अपेक्षा करता है। यह मेमोरी से वर्कबुक खोलता है, पहली worksheet के कोशिकाओं E1:E4 में एक लेबल और तीन मान लिखता है, और वर्कबुक को फिर से मेमोरी में XLSX फॉर्मेट में सहेजता है। [setEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setEmbeddedData) फ्रेम में संग्रहीत डेटा को बदलता है ताकि संपादित कोशिकाएँ एम्बेडेड वर्कबुक खोलने पर उपलब्ध हों।

```javascript
const java = require("java");
const path = require("path");
java.classpath.push(path.resolve("aspose-cells.jar"));
const slides = require("aspose.slides.via.java");

const presentation = new slides.Presentation("sample.pptx");
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const frame = shapes.size() > 0 ? shapes.get_Item(0) : null;
    if (!frame || !java.instanceOf(frame, "com.aspose.slides.OleObjectFrame") || frame.isObjectLink()) {
        console.log("The first shape is not an embedded OLE object.");
        return;
    }

    const data = frame.getEmbeddedData();
    const bytes = data && data.getEmbeddedFileData();
    if (!bytes || bytes.length === 0) {
        console.log("The frame contains no embedded file data.");
        return;
    }

    const extension = data.getEmbeddedFileExtension();
    if (!/^\.?xlsx$/i.test(extension)) {
        console.log("The embedded file is not an XLSX workbook.");
        return;
    }

    const workbookBytes = java.newArray("byte", Array.from(bytes));
    const input = java.newInstanceSync("java.io.ByteArrayInputStream", workbookBytes);
    const workbook = java.newInstanceSync("com.aspose.cells.Workbook", input);
    try {
        const cells = workbook.getWorksheets().get(0).getCells();
        cells.get("E1").putValue("E");
        cells.get("E2").putValue(12);
        cells.get("E3").putValue(14);
        cells.get("E4").putValue(15);

        const output = java.newInstanceSync("java.io.ByteArrayOutputStream");
        const xlsx = java.getStaticFieldValue("com.aspose.cells.SaveFormat", "XLSX");
        workbook.save(output, xlsx);
        const updatedBytes = java.newArray("byte", Array.from(output.toByteArray()));
        const updatedData = new slides.OleEmbeddedDataInfo(updatedBytes, "xlsx");
        frame.setEmbeddedData(updatedData);
    } finally {
        workbook.dispose();
    }

    presentation.save("output.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **स्लाइड्स में अन्य फाइल प्रकार एम्बेड करें**

आप HTML दस्तावेज़, PDF और ZIP अभिलेख भी एम्बेड कर सकते हैं। यह उदाहरण [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) का उपयोग करके पहले स्लाइड पर अलग-अलग फ्रेम में HTML दस्तावेज़ और ZIP अभिलेख रखता है। `true` के साथ [setObjectIcon](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setObjectIcon) को कॉल करने पर प्रत्येक फ़ाइल एक आइकन के रूप में प्रदर्शित होती है जिसे पाठक डबल-क्लिक करके संबंधित अनुप्रयोग में खोल सकता है।

```javascript
const slides = require("aspose.slides.via.java");
const fs = require("fs");
const java = require("java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const htmlBuffer = fs.readFileSync("sample.html");
    const htmlBytes = java.newArray("byte", Array.from(new Int8Array(htmlBuffer)));
    const htmlData = new slides.OleEmbeddedDataInfo(htmlBytes, "html");
    const htmlFrame = slide.getShapes().addOleObjectFrame(150, 120, 50, 50, htmlData);
    htmlFrame.setObjectIcon(true);

    const zipBuffer = fs.readFileSync("sample.zip");
    const zipBytes = java.newArray("byte", Array.from(new Int8Array(zipBuffer)));
    const zipData = new slides.OleEmbeddedDataInfo(zipBytes, "zip");
    const zipFrame = slide.getShapes().addOleObjectFrame(150, 220, 50, 50, zipData);
    zipFrame.setObjectIcon(true);

    presentation.save("output.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **एम्बेडेड ऑब्जेक्ट्स के लिए फाइल प्रकार सेट करें**

[OleEmbeddedDataInfo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/) में एक्सटेंशन प्रदान किए गए बाइट्स के फॉर्मेट का वर्णन करता है। यदि पहले स्लाइड पर पहली आकृति में पहले से ही गलत एक्सटेंशन वाला ZIP अभिलेख है, तो [setEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setEmbeddedData) का उपयोग करके उसका प्रकार ठीक करें। यह उदाहरण वर्तमान एक्सटेंशन को प्रदर्शित करता है और वही अभिलेख बाइट्स `zip` एक्सटेंशन के साथ सहेजता है।

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation("sample.pptx");
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const frame = shapes.size() > 0 ? shapes.get_Item(0) : null;
    if (!frame || !java.instanceOf(frame, "com.aspose.slides.OleObjectFrame") || frame.isObjectLink()) {
        console.log("The first shape is not an embedded OLE object.");
        return;
    }

    const data = frame.getEmbeddedData();
    const bytes = data && data.getEmbeddedFileData();
    if (!bytes || bytes.length === 0) {
        console.log("The frame contains no embedded file data.");
        return;
    }

    console.log("Current embedded file extension:", data.getEmbeddedFileExtension());
    const archiveBytes = java.newArray("byte", Array.from(bytes));
    const archiveData = new slides.OleEmbeddedDataInfo(archiveBytes, "zip");
    frame.setEmbeddedData(archiveData);

    presentation.save("output.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **एम्बेडेड ऑब्जेक्ट्स के लिए आइकन इमेज और शीर्षक सेट करें**

एक एम्बेडेड ऑब्जेक्ट के आइकन को अनुकूलित करने के लिए, [getSubstitutePictureFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat) द्वारा लौटाए गए पिक्चर फॉर्मेट के माध्यम से प्रस्तुति के इमेज कलेक्शन से एक इमेज असाइन करें और [setSubstitutePictureTitle](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle) से शीर्षक सेट करें। यह उदाहरण पहले स्लाइड पर पहली आकृति के लिए PNG इमेज का उपयोग करता है और `true` के साथ [setObjectIcon](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setObjectIcon) को कॉल करके आइकन और शीर्षक प्रदर्शित करता है।

```javascript
const slides = require("aspose.slides.via.java");
const fs = require("fs");
const java = require("java");

const presentation = new slides.Presentation("sample.pptx");
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const frame = shapes.size() > 0 ? shapes.get_Item(0) : null;
    if (!frame || !java.instanceOf(frame, "com.aspose.slides.OleObjectFrame") || frame.isObjectLink()) {
        console.log("The first shape is not an embedded OLE object.");
        return;
    }

    const imageBuffer = fs.readFileSync("image.png");
    const imageBytes = java.newArray("byte", Array.from(new Int8Array(imageBuffer)));
    const iconImage = presentation.getImages().addImage(imageBytes);
    frame.setObjectIcon(true);
    frame.getSubstitutePictureFormat().getPicture().setImage(iconImage);
    frame.setSubstitutePictureTitle("Embedded workbook");

    presentation.save("output.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **OLE ऑब्जेक्ट फ्रेम को आकार बदलने और स्थान बदलने से रोकें**

जब PowerPoint लिंक्ड ऑब्जेक्ट का प्रीव्यू रिफ्रेश करता है, तो फ्रेम का स्थान बदल सकता है या आकार बदल सकता है। उस लिंक के लिए मैन्युअल अपडेट की अनुरोध करने हेतु [setUpdateAutomatic](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) को `false` के साथ कॉल करें। यह उदाहरण इस सेटिंग को पहले स्लाइड पर पहली आकृति पर लागू करता है जब वह लिंक्ड OLE फ्रेम हो।

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation("sample.pptx");
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const frame = shapes.size() > 0 ? shapes.get_Item(0) : null;
    if (!frame || !java.instanceOf(frame, "com.aspose.slides.OleObjectFrame") || !frame.isObjectLink()) {
        console.log("The first shape is not a linked OLE object.");
        return;
    }

    frame.setUpdateAutomatic(false);

    presentation.save("output.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **एम्बेडेड फ़ाइलें निकालें**

मूल बाइट्स निकालने के लिए [getEmbeddedFileData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) पढ़ें और आउटपुट नाम देने के लिए [getEmbeddedFileExtension](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) पढ़ें। यह उदाहरण पहले स्लाइड पर टॉप-लेवल शेप्स को स्कैन करता है, लिंक्ड ऑब्जेक्ट्स को छोड़ता है, और प्रत्येक एम्बेडेड फ़ाइल को वर्तमान डायरेक्टरी में लिखता है। शेप इंडेक्स समान एक्सटेंशन वाली फ़ाइलों को अलग करता है।

```javascript
const slides = require("aspose.slides.via.java");
const fs = require("fs");
const java = require("java");

const presentation = new slides.Presentation("sample.pptx");
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    let extracted = 0;
    for (let index = 0; index < shapes.size(); index++) {
        const frame = shapes.get_Item(index);
        if (!java.instanceOf(frame, "com.aspose.slides.OleObjectFrame") || frame.isObjectLink()) {
            continue;
        }

        const data = frame.getEmbeddedData();
        const bytes = data && data.getEmbeddedFileData();
        if (!bytes || bytes.length === 0) {
            console.log(`Shape ${index} contains no embedded file data.`);
            continue;
        }

        const extension = data.getEmbeddedFileExtension() || "";
        const suffix = extension.replace(/^\.+/, "");
        const fileName = "OLE_object_" + index + (suffix ? "." + suffix : "");
        fs.writeFileSync(fileName, Buffer.from(bytes));
        extracted++;
    }

    console.log(`Extracted ${extracted} embedded files.`);
} finally {
    presentation.dispose();
}
```

## **एम्बेडेड और लिंक्ड OLE ऑब्जेक्ट्स की सूची**

[getObjectProgId](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getObjectProgId) मेथड एप्लिकेशन से जुड़े OLE ऑब्जेक्ट प्रकार की पहचान करता है। उदाहरण के लिए, `Word.Document.12` एक Word दस्तावेज़ को पहचानता है। एम्बेडेड फ़ाइल एक्सटेंशन एक अलग मान है। केवल ProgID संग्रहीत डेटा के फॉर्मेट या वैधता की पुष्टि नहीं कर सकता।

यह उदाहरण `sample.pptx` में प्रत्येक स्लाइड को स्कैन करता है और [GroupShape.getShapes](https://reference.aspose.com/slides/nodejs-java/aspose.slides/groupshape/#getShapes) के साथ नेस्टेड ग्रुप्स में जाता है। प्रत्येक [OleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/) के लिए, यह स्लाइड नंबर, [shape name](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getName), [isObjectLink](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#isObjectLink) और मूल ProgID को प्रदर्शित करता है। अनजान ProgID जैसा है वैसा ही दिखता है। खाली ProgID अंतिम कॉलम को खाली छोड़ देता है। यह उदाहरण केवल मेटाडाटा पढ़ता है, OLE सामग्री को निकालने, खोलने या सक्रिय करने के बिना।

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation("sample.pptx");
try {
    function reportObjects(shapes, slideNumber) {
        for (let index = 0; index < shapes.size(); index++) {
            const shape = shapes.get_Item(index);
            if (java.instanceOf(shape, "com.aspose.slides.OleObjectFrame")) {
                const progId = shape.getObjectProgId() || "";
                console.log(`${slideNumber} | ${shape.getName()} | ${shape.isObjectLink()} | ${progId}`);
            } else if (java.instanceOf(shape, "com.aspose.slides.GroupShape")) {
                reportObjects(shape.getShapes(), slideNumber);
            }
        }
    }

    console.log("Slide | Shape | IsObjectLink | ObjectProgId");
    const slideCollection = presentation.getSlides();
    for (let index = 0; index < slideCollection.size(); index++) {
        const slide = slideCollection.get_Item(index);
        reportObjects(slide.getShapes(), slide.getSlideNumber());
    }
} finally {
    presentation.dispose();
}
```

## **अक्सर पूछे जाने वाले प्रश्न**

**OLE ऑब्जेक्ट को PDF या इमेज में निर्यात करने पर क्या दिखाई देता है?**  
निर्यात में स्लाइड पर दिखाई देने वाला आइकन या पूर्वावलोकन इमेज दिखता है। उसकी उपस्थिति को नियंत्रित करने के लिए निर्यात से पहले एक कस्टम प्रीव्यू सेट करें। एम्बेडेड फ़ाइल को PDF अटैचमेंट के रूप में शामिल करने के लिए, [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/pdfoptions/#setIncludeOleData) को `true` के साथ कॉल करें। यह विकल्प डिफ़ॉल्ट रूप से अक्षम है। देखें [PDF अटैचमेंट के रूप में एम्बेडेड OLE फ़ाइलों को संरक्षित करें](/slides/hi/nodejs-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments)।

**PowerPoint में OLE फ्रेम के आकस्मिक बदलावों को कैसे रोकें?**  
फ़्रेम को स्थानांतरित करने या आकार बदलने जैसे कार्यों को प्रतिबंधित करने के लिए [शेप-लेवल लॉक](/slides/hi/nodejs-java/applying-protection-to-presentation/) लागू करें।

**जब मैं प्रस्तुति खोलता हूँ तब लिंक्ड Excel ऑब्जेक्ट क्यों चलता या आकार बदलता है?**  
PowerPoint लिंक्ड कार्यपत्रक रेंज के आयामों का उपयोग करके प्रीव्यू रिफ्रेश कर सकता है। आयामों को स्थिर रखने के लिए फ्रेम को रेंज के अनुसार फिट करें या रेंज को एक निश्चित फ्रेम में स्केल करें और एक मेल खाने वाला प्रीव्यू प्रदान करें। देखें [वर्कशीट रीसाइज़िंग के लिए कार्यशील समाधान](/slides/hi/nodejs-java/working-solution-for-worksheet-resizing/)।

**क्या PPTX प्रस्तुति लिंक्ड OLE ऑब्जेक्ट के लिए रिलेटिव पथ संग्रहीत कर सकती है?**  
रिलेटिव पथ केवल पुराने PPT फॉर्मेट में उपलब्ध है। PPTX के लिए, प्राप्तकर्ता द्वारा पहुँच योग्य पूर्ण पथ का प्रयोग करें या फ़ाइल को प्रस्तुति में एम्बेड करें।