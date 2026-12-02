---
title: Java में प्रस्तुतियों में OLE ऑब्जेक्ट्स का प्रबंधन
linktitle: OLE प्रबंधित करें
type: docs
weight: 40
url: /hi/java/manage-ole/
keywords:
- OLE ऑब्जेक्ट
- ऑब्जेक्ट लिंकिंग और एम्बेडिंग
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
- Java
- Aspose.Slides
description: "Aspose.Slides for Java के साथ PowerPoint प्रस्तुतियों से फ़ाइलें एम्बेड करें, Excel वर्कबुक लिंक करें, OLE पूर्वावलोकन अपडेट करें, और एम्बेडेड फ़ाइलें निकालें।"
---
## **परिचय**

Object Linking and Embedding (OLE) PowerPoint स्लाइड को किसी अन्य अनुप्रयोग में निर्मित ऑब्जेक्ट, जैसे कि Excel वर्कबुक से चार्ट, शामिल करने की अनुमति देती है। एक एम्बेडेड ऑब्जेक्ट अपना डेटा प्रस्तुति में संग्रहीत करता है। एक लिंक्ड ऑब्जेक्ट बाहरी फ़ाइल को संदर्भित करता है।

PowerPoint ऑब्जेक्ट को आइकन के रूप में प्रदर्शित कर सकता है या उसकी सामग्री का पूर्वावलोकन दिखा सकता है। ऑब्जेक्ट पर दो बार क्लिक करने से, यदि सम्बंधित अनुप्रयोग उपलब्ध हो, तो वह संपादन के लिए सक्रिय हो जाता है। [Aspose.Slides for Java](https://products.aspose.com/slides/java/) एम्बेडेड और लिंक्ड दोनों ऑब्जेक्ट को एक [OleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/oleobjectframe/) के रूप में दर्शाता है।

## **OLE ऑब्जेक्ट फ्रेम्स को स्लाइड्स में जोड़ें**

एक चार्ट के साथ Excel वर्कबुक को एम्बेड करने के लिए, वर्कबुक बाइट्स और `xlsx` एक्सटेंशन को [OleEmbeddedDataInfo](https://reference.aspose.com/slides/java/com.aspose.slides/oleembeddeddatainfo/) को पास करें। एक्सटेंशन फ़ाइल प्रकार को पहचाना है ताकि PowerPoint सम्बंधित अनुप्रयोग का चयन कर सके। इस उदाहरण में, [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) वर्कबुक को पहली स्लाइड पर रखता है और फ्रेम का आकार स्लाइड को कवर करने के लिए निर्धारित करता है।

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.awt.geom.Dimension2D;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);
    Dimension2D slideSize = presentation.getSlideSize().getSize();

    byte[] bytes = Files.readAllBytes(Paths.get("book.xlsx"));
    OleEmbeddedDataInfo data = new OleEmbeddedDataInfo(bytes, "xlsx");
    slide.getShapes().addOleObjectFrame(0, 0, (float) slideSize.getWidth(), (float) slideSize.getHeight(), data);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **लिंक्ड OLE ऑब्जेक्ट फ्रेम्स जोड़ें**

[addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-java.lang.String-java.lang.String-) का लिंक्ड ओवरलोड OLE क्लास पहचानकर्ता और स्रोत फ़ाइल का पथ लेता है। यहाँ, `Excel.Sheet.12` एक Excel वर्कबुक को पहचानता है। उदाहरण पहले स्लाइड के शीर्ष और बाएँ किनारों से 20 पॉइंट की दूरी पर 200 × 150 पॉइंट का फ्रेम रखता है। PowerPoint को खोलने के लिए वर्कबुक को संग्रहीत पथ पर सुलभ रहना चाहिए।

```java
import com.aspose.slides.*;
import java.nio.file.Paths;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    String workbookPath = Paths.get("book.xlsx").toAbsolutePath().normalize().toString();
    slide.getShapes().addOleObjectFrame(20, 20, 200, 150, "Excel.Sheet.12", workbookPath);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **OLE ऑब्जेक्ट फ्रेम्स तक पहुँचें**

[getEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getEmbeddedData--) का उपयोग करके एम्बेडेड OLE फ्रेम में संग्रहीत फ़ाइल को पढ़ें। यह उदाहरण पहली स्लाइड पर पहले आकार का निरीक्षण करता है और एम्बेडेड डेटा उपलब्ध होने पर फ़ाइल एक्सटेंशन और बाइट गिनती को प्रदर्शित करता है।

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("sample.pptx");
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    if (shapes.size() == 0 || !(shapes.get_Item(0) instanceof IOleObjectFrame)) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }
    IOleObjectFrame frame = (IOleObjectFrame) shapes.get_Item(0);
    if (frame.isObjectLink()) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }

    IOleEmbeddedDataInfo data = frame.getEmbeddedData();
    byte[] bytes = data == null ? null : data.getEmbeddedFileData();
    if (bytes == null || bytes.length == 0) {
        System.out.println("The frame contains no embedded file data.");
        return;
    }

    System.out.printf("Embedded file extension: %s, size: %d bytes.%n", data.getEmbeddedFileExtension(), bytes.length);
} finally {
    presentation.dispose();
}
```

### **लिंक्ड OLE ऑब्जेक्ट फ्रेम गुणों तक पहुँचें**

लिंक्ड फ्रेम के लिए, [isObjectLink](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#isObjectLink--) true लौटाता है और [getLinkPathLong](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getLinkPathLong--) स्रोत फ़ाइल की पहचान करता है। यह उदाहरण पहली स्लाइड पर पहले आकार के लिए संग्रहीत पथ को प्रदर्शित करता है। एक PPT प्रस्तुति सापेक्ष पथ भी संग्रहीत कर सकती है, जिसे उदाहरण [getLinkPathRelative](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getLinkPathRelative--) के साथ पढ़ता है और उपलब्ध होने पर प्रदर्शित करता है।

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("sample.ppt");
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    if (shapes.size() == 0 || !(shapes.get_Item(0) instanceof IOleObjectFrame)) {
        System.out.println("The first shape is not a linked OLE object.");
        return;
    }
    IOleObjectFrame frame = (IOleObjectFrame) shapes.get_Item(0);
    if (!frame.isObjectLink()) {
        System.out.println("The first shape is not a linked OLE object.");
        return;
    }

    System.out.println("Linked file: " + frame.getLinkPathLong());
    String relativePath = frame.getLinkPathRelative();
    if (relativePath != null && !relativePath.isEmpty()) {
        System.out.println("Relative path: " + relativePath);
    }
} finally {
    presentation.dispose();
}
```

## **OLE ऑब्जेक्ट डेटा बदलें**

{{% alert color="info" title="Note" %}}
यह उदाहरण एम्बेडेड वर्कबुक को संपादित करने के लिए [Aspose.Cells for Java](https://docs.aspose.com/cells/java/) का उपयोग करता है।
{{% /alert %}}

यह उदाहरण पहली स्लाइड पर पहले आकार में एम्बेडेड XLSX वर्कबुक की अपेक्षा करता है। यह वर्कबुक को मेमोरी से खोलता है, पहले कार्यपत्रक में E1:E4 कोशिकाओं में एक लेबल और तीन मान लिखता है, और वर्कबुक को फिर से मेमोरी में XLSX स्वरूप में सहेजता है। [setEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) फ्रेम में संग्रहीत डेटा को बदल देता है ताकि संपादित कोशिकाएँ एम्बेडेड वर्कबुक खोलने पर उपलब्ध हों।

```java
import com.aspose.slides.*;
import com.aspose.cells.Cells;
import com.aspose.cells.Workbook;
import java.io.ByteArrayInputStream;
import java.io.ByteArrayOutputStream;
import com.aspose.cells.FileFormatType;

Presentation presentation = new Presentation("sample.pptx");
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    if (shapes.size() == 0 || !(shapes.get_Item(0) instanceof IOleObjectFrame)) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }
    IOleObjectFrame frame = (IOleObjectFrame) shapes.get_Item(0);
    if (frame.isObjectLink()) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }

    IOleEmbeddedDataInfo data = frame.getEmbeddedData();
    byte[] bytes = data == null ? null : data.getEmbeddedFileData();
    if (bytes == null || bytes.length == 0) {
        System.out.println("The frame contains no embedded file data.");
        return;
    }

    String extension = data.getEmbeddedFileExtension();
    if (!"xlsx".equalsIgnoreCase(extension) && !".xlsx".equalsIgnoreCase(extension)) {
        System.out.println("The embedded file is not an XLSX workbook.");
        return;
    }

    ByteArrayInputStream input = new ByteArrayInputStream(bytes);
    Workbook workbook = new Workbook(input);
    try {
        Cells cells = workbook.getWorksheets().get(0).getCells();
        cells.get("E1").putValue("E");
        cells.get("E2").putValue(12);
        cells.get("E3").putValue(14);
        cells.get("E4").putValue(15);

        ByteArrayOutputStream output = new ByteArrayOutputStream();
        workbook.save(output, FileFormatType.XLSX);
        byte[] updatedBytes = output.toByteArray();
        OleEmbeddedDataInfo updatedData = new OleEmbeddedDataInfo(updatedBytes, "xlsx");
        frame.setEmbeddedData(updatedData);
    } finally {
        workbook.dispose();
    }

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **स्लाइड्स में अन्य फ़ाइल प्रकार एम्बेड करें**

आप HTML दस्तावेज़, PDF और ZIP अभिलेखों को भी एम्बेड कर सकते हैं। यह उदाहरण [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) का उपयोग करके पहली स्लाइड पर अलग-अलग फ्रेम में एक HTML दस्तावेज़ और एक ZIP अभिलेख रखता है। [setObjectIcon](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) को `true` के साथ कॉल करने से प्रत्येक फ़ाइल को एक आइकन के रूप में दिखाया जाता है जिसे पाठक दो बार क्लिक कर सम्बंधित अनुप्रयोग में खोल सकता है।

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Paths;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    byte[] htmlBytes = Files.readAllBytes(Paths.get("sample.html"));
    OleEmbeddedDataInfo htmlData = new OleEmbeddedDataInfo(htmlBytes, "html");
    IOleObjectFrame htmlFrame = slide.getShapes().addOleObjectFrame(150, 120, 50, 50, htmlData);
    htmlFrame.setObjectIcon(true);

    byte[] zipBytes = Files.readAllBytes(Paths.get("sample.zip"));
    OleEmbeddedDataInfo zipData = new OleEmbeddedDataInfo(zipBytes, "zip");
    IOleObjectFrame zipFrame = slide.getShapes().addOleObjectFrame(150, 220, 50, 50, zipData);
    zipFrame.setObjectIcon(true);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **एम्बेडेड ऑब्जेक्ट्स के फ़ाइल प्रकार सेट करें**

[OleEmbeddedDataInfo](https://reference.aspose.com/slides/java/com.aspose.slides/oleembeddeddatainfo/) में एक्सटेंशन प्रदान किए गए बाइट्स के स्वरूप का वर्णन करता है। यदि पहली स्लाइड पर पहले आकार में पहले से ही एक गलत एक्सटेंशन वाला ZIP अभिलेख है, तो उसके प्रकार को ठीक करने के लिए [setEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) का प्रयोग करें। यह उदाहरण वर्तमान एक्सटेंशन को प्रदर्शित करता है और समान अभिलेख बाइट्स को `zip` एक्सटेंशन के साथ सहेजता है।

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("sample.pptx");
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    if (shapes.size() == 0 || !(shapes.get_Item(0) instanceof IOleObjectFrame)) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }
    IOleObjectFrame frame = (IOleObjectFrame) shapes.get_Item(0);
    if (frame.isObjectLink()) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }

    IOleEmbeddedDataInfo data = frame.getEmbeddedData();
    byte[] bytes = data == null ? null : data.getEmbeddedFileData();
    if (bytes == null || bytes.length == 0) {
        System.out.println("The frame contains no embedded file data.");
        return;
    }

    System.out.println("Current embedded file extension: " + data.getEmbeddedFileExtension());
    OleEmbeddedDataInfo archiveData = new OleEmbeddedDataInfo(bytes, "zip");
    frame.setEmbeddedData(archiveData);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **एम्बेडेड ऑब्जेक्ट्स के लिए आइकन छवियां और शीर्षक सेट करें**

एक एम्बेडेड ऑब्जेक्ट के लिए आइकन को अनुकूलित करने के लिए, प्रस्तुति की इमेज कलेक्शन से [getSubstitutePictureFormat](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getSubstitutePictureFormat--) द्वारा लौटाए गए पिक्चर फ़ॉर्मेट के माध्यम से एक छवि असाइन करें और [setSubstitutePictureTitle](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setSubstitutePictureTitle-java.lang.String-) से कैप्शन सेट करें। उदाहरण पहली स्लाइड पर पहले आकार के लिए एक PNG छवि का उपयोग करता है और आइकन तथा कैप्शन दिखाने के लिए `true` के साथ [setObjectIcon](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) को कॉल करता है।

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Paths;

Presentation presentation = new Presentation("sample.pptx");
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    if (shapes.size() == 0 || !(shapes.get_Item(0) instanceof IOleObjectFrame)) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }
    IOleObjectFrame frame = (IOleObjectFrame) shapes.get_Item(0);
    if (frame.isObjectLink()) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }

    byte[] imageBytes = Files.readAllBytes(Paths.get("image.png"));
    IPPImage iconImage = presentation.getImages().addImage(imageBytes);
    frame.setObjectIcon(true);
    frame.getSubstitutePictureFormat().getPicture().setImage(iconImage);
    frame.setSubstitutePictureTitle("Embedded workbook");

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **OLE ऑब्जेक्ट फ्रेम को आकार बदलने और पुन: स्थित करने से रोकें**

जब PowerPoint लिंक्ड ऑब्जेक्ट के पूर्वावलोकन को रिफ्रेश करता है, तो फ्रेम स्थानांतरित या आकार में बदल सकता है। उस लिंक के लिए मैनुअल अपडेट का अनुरोध करने हेतु [setUpdateAutomatic](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setUpdateAutomatic-boolean-) को `false` के साथ कॉल करें। यह उदाहरण पहली स्लाइड पर पहले आकार पर यह सेटिंग लागू करता है जब वह एक लिंक्ड OLE फ्रेम होता है।

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("sample.pptx");
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    if (shapes.size() == 0 || !(shapes.get_Item(0) instanceof IOleObjectFrame)) {
        System.out.println("The first shape is not a linked OLE object.");
        return;
    }
    IOleObjectFrame frame = (IOleObjectFrame) shapes.get_Item(0);
    if (!frame.isObjectLink()) {
        System.out.println("The first shape is not a linked OLE object.");
        return;
    }

    frame.setUpdateAutomatic(false);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **एम्बेडेड फ़ाइलें निकालें**

[getEmbeddedFileData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileData--) को पढ़कर मूल बाइट्स निकाले जा सकते हैं और आउटपुट को नाम देने के लिए [getEmbeddedFileExtension](https://reference.aspose.com/slides/java/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileExtension--) का उपयोग करें। यह उदाहरण पहली स्लाइड पर शीर्ष-स्तर के आकारों को स्कैन करता है, लिंक्ड ऑब्जेक्ट को छोड़ता है, और प्रत्येक एम्बेडेड फ़ाइल को वर्तमान डायरेक्टरी में लिखता है। आकार सूचकांक समान एक्सटेंशन वाली फ़ाइलों को अलग करता है।

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Paths;

Presentation presentation = new Presentation("sample.pptx");
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    int extracted = 0;
    for (int index = 0; index < shapes.size(); index++) {
        IShape shape = shapes.get_Item(index);
        if (!(shape instanceof IOleObjectFrame)) {
            continue;
        }
        IOleObjectFrame frame = (IOleObjectFrame) shape;
        if (frame.isObjectLink()) {
            continue;
        }

        IOleEmbeddedDataInfo data = frame.getEmbeddedData();
        byte[] bytes = data == null ? null : data.getEmbeddedFileData();
        if (bytes == null || bytes.length == 0) {
            System.out.printf("Shape %d contains no embedded file data.%n", index);
            continue;
        }

        String extension = data.getEmbeddedFileExtension();
        String suffix = extension == null ? "" : extension.replaceFirst("^\\.+", "");
        String fileName = "OLE_object_" + index + (suffix.isEmpty() ? "" : "." + suffix);
        Files.write(Paths.get(fileName), bytes);
        extracted++;
    }

    System.out.printf("Extracted %d embedded files.%n", extracted);
} finally {
    presentation.dispose();
}
```

## **एम्बेडेड और लिंक्ड OLE ऑब्जेक्ट्स की सूची बनाएं**

[getObjectProgId](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getObjectProgId--) मेथड वह OLE ऑब्जेक्ट प्रकार पहचानता है जो किसी अनुप्रयोग से जुड़ा होता है। उदाहरण के लिए, `Word.Document.12` एक Word दस्तावेज़ को पहचानता है। एम्बेडेड फ़ाइल एक्सटेंशन एक अलग मान है। केवल ProgID संग्रहीत डेटा के स्वरूप या वैधता की पुष्टि नहीं कर सकता।

यह उदाहरण `sample.pptx` में हर स्लाइड को स्कैन करता है और नेस्टेड ग्रुप्स में प्रवेश करने के लिए [IGroupShape.getShapes](https://reference.aspose.com/slides/java/com.aspose.slides/igroupshape/#getShapes--) को फॉलो करता है। प्रत्येक [IOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/) के लिये, यह स्लाइड नंबर, [shape name](https://reference.aspose.com/slides/java/com.aspose.slides/ishape/#getName--), [isObjectLink](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#isObjectLink--), और मूल ProgID को प्रदर्शित करता है। अपरिचित ProgID जैसा है वैसा ही दिखता है। खाली ProgID अंतिम कॉलम को खाली छोड़ देता है। उदाहरण केवल मेटाडाटा पढ़ता है, बिना OLE सामग्री को एक्सट्रैक्ट, खोल या सक्रिय किए।

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("sample.pptx");
try {
    class ObjectReporter {
        void reportObjects(IShapeCollection shapes, int slideNumber) {
            for (IShape shape : shapes) {
                if (shape instanceof IOleObjectFrame) {
                    IOleObjectFrame frame = (IOleObjectFrame) shape;
                    String progId = frame.getObjectProgId();
                    System.out.printf("%d | %s | %b | %s%n", slideNumber, shape.getName(), frame.isObjectLink(), progId == null ? "" : progId);
                } else if (shape instanceof IGroupShape) {
                    IGroupShape group = (IGroupShape) shape;
                    reportObjects(group.getShapes(), slideNumber);
                }
            }
        }
    }

    System.out.println("Slide | Shape | IsObjectLink | ObjectProgId");
    ObjectReporter reporter = new ObjectReporter();
    for (ISlide slide : presentation.getSlides()) {
        reporter.reportObjects(slide.getShapes(), slide.getSlideNumber());
    }
} finally {
    presentation.dispose();
}
```

## **अक्सर पूछे जाने वाले प्रश्न**

**जब मैं OLE ऑब्जेक्ट को PDF या छवि में निर्यात करता हूँ तो क्या दिखता है?**  
निर्यात में स्लाइड पर दिखाई देने वाला आइकन या पूर्वावलोकन छवि प्रदर्शित होती है। उसकी उपस्थिति को नियंत्रित करने के लिए निर्यात से पहले एक कस्टम पूर्वावलोकन सेट करें। एम्बेडेड फ़ाइल को PDF अटैचमेंट के रूप में शामिल करने के लिए, [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/java/com.aspose.slides/pdfoptions/#setIncludeOleData-boolean-) को `true` के साथ कॉल करें। यह विकल्प डिफ़ॉल्ट रूप से निष्क्रिय रहता है। देखें [Preserve Embedded OLE Files as PDF Attachments](/slides/hi/java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments)।

**मैं PowerPoint में OLE फ्रेम में आकस्मिक बदलावों को कैसे रोक सकता हूँ?**  
[shape-level locks](/slides/hi/java/applying-protection-to-presentation/) लागू करें ताकि फ्रेम को स्थानांतरित करने या आकार बदलने जैसी क्रियाओं को प्रतिबंधित किया सके।

**जब मैं प्रस्तुति खोलता हूँ तो लिंक्ड Excel ऑब्जेक्ट क्यों स्थानांतरित या आकार में बदलता है?**  
PowerPoint लिंक्ड वर्कशीट रेंज के आकार का उपयोग करके पूर्वावलोकन को रिफ्रेश कर सकता है। आयामों को स्थिर रखने के लिए, फ्रेम को रेंज के अनुसार फिट करें या रेंज को एक निश्चित फ्रेम पर स्केल करें और एक मेल खाने वाला पूर्वावलोकन प्रदान करें। देखें [Working Solution for Worksheet Resizing](/slides/hi/java/working-solution-for-worksheet-resizing/)।

**क्या PPTX प्रस्तुति लिंक्ड OLE ऑब्जेक्ट के लिए सापेक्ष पथ संग्रहीत कर सकती है?**  
सापेक्ष पथ केवल पुराने PPT फ़ॉर्मेट में उपलब्ध है। PPTX के लिए, ऐसा पूर्ण पथ उपयोग करें जिसे प्राप्तकर्ता एक्सेस कर सके या फ़ाइल को प्रस्तुति में एम्बेड करें।