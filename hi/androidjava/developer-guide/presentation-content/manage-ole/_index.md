---
title: Android पर प्रस्तुतियों में OLE ऑब्जेक्ट प्रबंधित करें
linktitle: OLE प्रबंधित करें
type: docs
weight: 40
url: /hi/androidjava/manage-ole/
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
- Android
- Java
- Aspose.Slides
description: "फ़ाइलें एम्बेड करें, Excel वर्कबुक को लिंक करें, OLE पूर्वावलोकन अपडेट करें, और Aspose.Slides for Android via Java के साथ PowerPoint प्रस्तुतियों से एम्बेडेड फ़ाइलें निकालें।"
---
## **परिचय**

Object Linking and Embedding (OLE) एक PowerPoint स्लाइड को अनुमति देता है कि वह किसी अन्य एप्लिकेशन में निर्मित ऑब्जेक्ट को शामिल करे, जैसे कि Excel वर्कबुक से एक चार्ट। एक एंबेडेड ऑब्जेक्ट अपना डेटा प्रस्तुति में संग्रहीत करता है। एक लिंक्ड ऑब्जेक्ट एक बाहरी फ़ाइल का संदर्भ देता है।

PowerPoint ऑब्जेक्ट को एक आइकन के रूप में प्रदर्शित कर सकता है या उसकी सामग्री का पूर्वावलोकन दिखा सकता है। ऑब्जेक्ट पर डबल-क्लिक करने से वह संपादन के लिए सक्रिय हो जाता है जब संबद्ध एप्लिकेशन उपलब्ध हो। [Aspose.Slides for Android via Java](https://products.aspose.com/slides/androidjava/) दोनों एंबेडेड और लिंक्ड ऑब्जेक्ट को एक [OleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/oleobjectframe/) के रूप में दर्शाता है।

## **स्लाइड्स में OLE ऑब्जेक्ट फ्रेम जोड़ें**

एक चार्ट के साथ Excel वर्कबुक को एंबेड करने के लिए, वर्कबुक बाइट्स और `xlsx` एक्सटेंशन को [OleEmbeddedDataInfo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/oleembeddeddatainfo/) में पास करें। एक्सटेंशन फ़ाइल प्रकार को पहचानता है जिससे PowerPoint संबंधित एप्लिकेशन चुन सकता है। इस उदाहरण में, [addOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) वर्कबुक को पहली स्लाइड पर रखता है और फ्रेम का आकार स्लाइड को कवर करने के लिये सेट करता है।

```java
import com.aspose.slides.*;
import java.io.DataInputStream;
import java.io.File;
import java.io.FileInputStream;
import com.aspose.slides.android.SizeF;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);
    SizeF slideSize = presentation.getSlideSize().getSize();

    File bookFile = new File("book.xlsx");
    byte[] bytes = new byte[(int) bookFile.length()];
    try (DataInputStream input = new DataInputStream(new FileInputStream(bookFile))) {
        input.readFully(bytes);
    }
    OleEmbeddedDataInfo data = new OleEmbeddedDataInfo(bytes, "xlsx");
    slide.getShapes().addOleObjectFrame(0, 0, slideSize.getWidth(), slideSize.getHeight(), data);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **लिंक्ड OLE ऑब्जेक्ट फ्रेम जोड़ें**

लिंक्ड ओवरलोड [addOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-java.lang.String-java.lang.String-) एक OLE क्लास पहचानकर्ता और स्रोत फ़ाइल का पाथ लेता है। यहाँ, `Excel.Sheet.12` एक Excel वर्कबुक को पहचानता है। इस उदाहरण में 200 × 150 पॉइंट का फ्रेम पहली स्लाइड के शीर्ष और बाएँ किनारों से 20 पॉइंट की दूरी पर रखा जाता है। वर्कबुक को संग्रहीत पाथ पर सुलभ रहना चाहिए ताकि PowerPoint उसे खोल सके।

```java
import com.aspose.slides.*;
import java.io.File;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    String workbookPath = new File("book.xlsx").getCanonicalPath();
    slide.getShapes().addOleObjectFrame(20, 20, 200, 150, "Excel.Sheet.12", workbookPath);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **OLE ऑब्जेक्ट फ्रेम तक पहुँच**

[getEmbeddedData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getEmbeddedData--) का उपयोग करके एंबेडेड OLE फ्रेम में संग्रहीत फ़ाइल को पढ़ें। यह उदाहरण पहली स्लाइड पर पहले आकार की जाँच करता है और जब एंबेडेड डेटा उपलब्ध हो तो फ़ाइल एक्सटेंशन और बाइट गिनती को प्रिंट करता है।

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

### **लिंक्ड OLE ऑब्जेक्ट फ्रेम गुणों तक पहुँच**

लिंक्ड फ्रेम के लिए, [isObjectLink](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#isObjectLink--) true लौटाता है और [getLinkPathLong](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getLinkPathLong--) स्रोत फ़ाइल को पहचानता है। यह उदाहरण पहली स्लाइड पर पहले आकार के लिए संग्रहीत पाथ को प्रिंट करता है। एक PPT प्रस्तुति एक सापेक्ष पाथ भी संग्रहीत कर सकती है, जिसे उदाहरण [getLinkPathRelative](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getLinkPathRelative--) से पढ़ता है और उपलब्ध होने पर प्रिंट करता है।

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
यह उदाहरण एंबेडेड वर्कबुक को संपादित करने के लिए [Aspose.Cells for Android via Java](https://docs.aspose.com/cells/androidjava/) का उपयोग करता है।
{{% /alert %}}

उदाहरण पहली स्लाइड पर पहले आकार में एक एंबेडेड XLSX वर्कबुक की अपेक्षा करता है। यह वर्कबुक को मेमोरी से खोलता है, पहले वर्कशीट के सेल E1:E4 में एक लेबल और तीन मान लिखता है, और वर्कबुक को XLSX फ़ॉर्मेट में मेमोरी में वापस सहेजता है। [setEmbeddedData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) फ्रेम में संग्रहीत डेटा को बदलता है ताकि संपादित सेल एंबेडेड वर्कबुक खोलने पर उपलब्ध हों।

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

## **स्लाइड्स में अन्य फ़ाइल प्रकार एंबेड करें**

आप HTML दस्तावेज़, PDF, और ZIP अभिलेख भी एंबेड कर सकते हैं। इस उदाहरण में [addOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) का उपयोग करके पहली स्लाइड पर एक HTML दस्तावेज़ और एक ZIP अभिलेख अलग-अलग फ्रेम में रखा गया है। [setObjectIcon](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) को `true` के साथ कॉल करने से प्रत्येक फ़ाइल एक आइकन के रूप में प्रदर्शित होती है जिसे पाठक डबल-क्लिक करके संबद्ध एप्लिकेशन में खोल सकता है।

```java
import com.aspose.slides.*;
import java.io.DataInputStream;
import java.io.File;
import java.io.FileInputStream;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    File htmlFile = new File("sample.html");
    byte[] htmlBytes = new byte[(int) htmlFile.length()];
    try (DataInputStream input = new DataInputStream(new FileInputStream(htmlFile))) {
        input.readFully(htmlBytes);
    }
    OleEmbeddedDataInfo htmlData = new OleEmbeddedDataInfo(htmlBytes, "html");
    IOleObjectFrame htmlFrame = slide.getShapes().addOleObjectFrame(150, 120, 50, 50, htmlData);
    htmlFrame.setObjectIcon(true);

    File zipFile = new File("sample.zip");
    byte[] zipBytes = new byte[(int) zipFile.length()];
    try (DataInputStream input = new DataInputStream(new FileInputStream(zipFile))) {
        input.readFully(zipBytes);
    }
    OleEmbeddedDataInfo zipData = new OleEmbeddedDataInfo(zipBytes, "zip");
    IOleObjectFrame zipFrame = slide.getShapes().addOleObjectFrame(150, 220, 50, 50, zipData);
    zipFrame.setObjectIcon(true);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **एंबेडेड ऑब्जेक्ट के फ़ाइल प्रकार सेट करें**

[OleEmbeddedDataInfo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/oleembeddeddatainfo/) में एक्सटेंशन प्रदान किए गए बाइट्स के फ़ॉर्मेट को दर्शाता है। यदि पहली स्लाइड पर पहले आकार में पहले से ही एक ZIP अभिलेख गलत एक्सटेंशन के साथ है, तो [setEmbeddedData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) का उपयोग करके उसका प्रकार सुधारा जा सकता है। यह उदाहरण वर्तमान एक्सटेंशन को प्रिंट करता है और वही अभिलेख बाइट्स `zip` एक्सटेंशन के साथ सहेजता है।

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

## **एंबेडेड ऑब्जेक्ट के लिए आइकन चित्र और शीर्षक सेट करें**

एक एंबेडेड ऑब्जेक्ट के आइकन को कस्टमाइज़ करने के लिए, प्रस्तुति की इमेज कलेक्शन से एक चित्र को [getSubstitutePictureFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getSubstitutePictureFormat--) द्वारा लौटाए गए पिक्चर फॉर्मेट के माध्यम से असाइन करें और [setSubstitutePictureTitle](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setSubstitutePictureTitle-java.lang.String-) से कैप्शन सेट करें। यह उदाहरण पहली स्लाइड पर पहले आकार के लिए एक PNG चित्र का उपयोग करता है और आइकन व कैप्शन दिखाने के लिए [setObjectIcon](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) को `true` के साथ कॉल करता है।

```java
import com.aspose.slides.*;
import java.io.DataInputStream;
import java.io.File;
import java.io.FileInputStream;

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

    File imageFile = new File("image.png");
    byte[] imageBytes = new byte[(int) imageFile.length()];
    try (DataInputStream input = new DataInputStream(new FileInputStream(imageFile))) {
        input.readFully(imageBytes);
    }
    IPPImage iconImage = presentation.getImages().addImage(imageBytes);
    frame.setObjectIcon(true);
    frame.getSubstitutePictureFormat().getPicture().setImage(iconImage);
    frame.setSubstitutePictureTitle("Embedded workbook");

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **OLE ऑब्जेक्ट फ्रेम को आकार बदलने और पुनःस्थापित होने से रोकें**

जब PowerPoint लिंक्ड ऑब्जेक्ट के पूर्वावलोकन को रीफ़्रेश करता है, तो फ्रेम स्थान बदल सकता है या आकार बदल सकता है। उस लिंक के लिए मैन्युअल अपडेट का अनुरोध करने हेतु [setUpdateAutomatic](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setUpdateAutomatic-boolean-) को `false` के साथ कॉल करें। यह उदाहरण पहली स्लाइड पर पहले आकार के लिए यह सेटिंग लागू करता है जब वह एक लिंक्ड OLE फ्रेम है।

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

## **एंबेडेड फ़ाइलें निकालें**

[getEmbeddedFileData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileData--) को पढ़कर मूल बाइट्स निकालें और आउटपुट का नाम रखने के लिए [getEmbeddedFileExtension](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileExtension--) का उपयोग करें। यह उदाहरण पहली स्लाइड पर शीर्ष-स्तर के आकारों को स्कैन करता है, लिंक्ड ऑब्जेक्ट को छोड़ता है, और प्रत्येक एंबेडेड फ़ाइल को वर्तमान निर्देशिका में लिखता है। आकार इंडेक्स समान एक्सटेंशन वाली फ़ाइलों को अलग करता है।

```java
import com.aspose.slides.*;
import java.io.FileOutputStream;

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
        try (FileOutputStream output = new FileOutputStream(fileName)) {
            output.write(bytes);
        }
        extracted++;
    }

    System.out.printf("Extracted %d embedded files.%n", extracted);
} finally {
    presentation.dispose();
}
```

## **एंबेडेड और लिंक्ड OLE ऑब्जेक्ट सूचीबद्ध करें**

[getObjectProgId](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getObjectProgId--) मेथड OLE ऑब्जेक्ट प्रकार को पहचानता है जो किसी एप्लिकेशन से जुड़ा होता है। उदाहरण के लिए, `Word.Document.12` एक Word दस्तावेज़ को पहचानता है। एंबेडेड फ़ाइल एक्सटेंशन एक अलग मान है। केवल ProgID संग्रहीत डेटा के फ़ॉर्मेट या वैधता की पुष्टि नहीं कर सकता।

यह उदाहरण `sample.pptx` की प्रत्येक स्लाइड को स्कैन करता है और [IGroupShape.getShapes](https://reference.aspose.com/slides/androidjava/com.aspose.slides/igroupshape/#getShapes--) के माध्यम से नेस्टेड समूहों में जाता है। प्रत्येक [IOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/) के लिए यह स्लाइड नंबर, [shape name](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishape/#getName--), [isObjectLink](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#isObjectLink--), और मूल ProgID को प्रिंट करता है। अपरिचित ProgID जैसा है वैसा ही दिखता है। खाली ProgID अंतिम कॉलम को खाली छोड़ देता है। यह उदाहरण केवल मेटाडाटा पढ़ता है, बिना OLE सामग्री को निकाले, खुले या सक्रिय किए।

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

## **FAQ**

**जब मैं OLE ऑब्जेक्ट को PDF या इमेज में एक्सपोर्ट करता हूँ तो क्या दिखता है?**  
निर्यात में स्लाइड पर दिखाई देने वाला आइकन या पूर्वावलोकन चित्र दिखता है। उसकी उपस्थिति को नियंत्रित करने के लिए, निर्यात से पहले एक कस्टम पूर्वावलोकन सेट करें। एंबेडेड फ़ाइल को PDF अटैचमेंट के रूप में शामिल करने के लिए, [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/pdfoptions/#setIncludeOleData-boolean-) को `true` के साथ कॉल करें। यह विकल्प डिफ़ॉल्ट रूप से अक्षम है। देखें [Preserve Embedded OLE Files as PDF Attachments](/slides/hi/androidjava/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**फ़्रेम को स्थानांतरित करने या आकार बदलने जैसी क्रियाओं को प्रतिबंधित करने के लिए क्या कर सकता हूँ?**  
फ़्रेम को स्थानांतरित करने या आकार बदलने जैसी क्रियाओं को प्रतिबंधित करने के लिए [shape-level locks](/slides/hi/androidjava/applying-protection-to-presentation/) लागू करें।

**जब मैं प्रस्तुति खोलता हूँ तो एक लिंक्ड Excel ऑब्जेक्ट क्यों स्थान बदलता या आकार बदलता है?**  
PowerPoint लिंक्ड वर्कशीट रेंज के आयामों का उपयोग करके पूर्वावलोकन को रीफ़्रेश कर सकता है। आयामों को समान रखने के लिए, फ्रेम को रेंज के अनुसार फिट करें या रेंज को स्थिर फ्रेम में स्केल करें और एक मेल खाने वाला पूर्वावलोकन प्रदान करें। देखें [Working Solution for Worksheet Resizing](/slides/hi/androidjava/working-solution-for-worksheet-resizing/).

**क्या PPTX प्रस्तुति लिंक्ड OLE ऑब्जेक्ट के लिए सापेक्ष पाथ संग्रहीत कर सकती है?**  
सापेक्ष पाथ केवल पुराने PPT फ़ॉर्मेट में उपलब्ध है। PPTX के लिए, पूर्ण पाथ उपयोग करें जिसे प्राप्तकर्ता एक्सेस कर सकें या फ़ाइल को प्रस्तुति में एंबेड करें।