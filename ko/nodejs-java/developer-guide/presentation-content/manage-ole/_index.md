---
title: JavaScript를 사용하여 프레젠테이션에서 OLE 객체 관리
linktitle: OLE 관리
type: docs
weight: 40
url: /ko/nodejs-java/manage-ole/
keywords:
- OLE 객체
- 오브젝트 연결 및 임베딩
- OLE 추가
- OLE 임베드
- 객체 추가
- 객체 임베드
- 파일 추가
- 파일 임베드
- 연결된 객체
- 연결된 파일
- OLE 변경
- OLE 아이콘
- OLE 제목
- OLE 추출
- 객체 추출
- 파일 추출
- PowerPoint
- 프레젠테이션
- Node.js
- JavaScript
- Aspose.Slides
description: "Aspose.Slides for Node.js via Java를 사용하여 PowerPoint 프레젠테이션에서 파일을 임베드하고, Excel 통합 문서를 연결하며, OLE 미리 보기를 업데이트하고, 임베드된 파일을 추출합니다."
---
## **소개**

Object Linking and Embedding (OLE) 은 PowerPoint 슬라이드가 다른 응용 프로그램에서 만든 개체, 예를 들어 Excel 통합 문서의 차트를 포함하도록 합니다. 임베드된 개체는 데이터를 프레젠테이션에 저장하고, 연결된 개체는 외부 파일을 참조합니다.

PowerPoint 는 개체를 아이콘으로 표시하거나 내용 미리 보기를 보여줄 수 있습니다. 개체를 더블 클릭하면 연결된 응용 프로그램이 사용 가능한 경우 편집을 위해 활성화됩니다. [Aspose.Slides for Node.js via Java](https://products.aspose.com/slides/nodejs-java/) 은 임베드 및 연결된 개체를 모두 [OleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/) 로 나타냅니다.

## **슬라이드에 OLE 객체 프레임 추가**

차트가 포함된 Excel 통합 문서를 임베드하려면 통합 문서 바이트와 `xlsx` 확장자를 [OleEmbeddedDataInfo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/) 에 전달합니다. 확장자는 파일 형식을 식별하여 PowerPoint 가 연결된 응용 프로그램을 선택하도록 합니다. 이 예제에서는 [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) 이 첫 번째 슬라이드에 통합 문서를 배치하고 프레임 크기를 슬라이드 전체에 맞춥니다.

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

### **연결된 OLE 객체 프레임 추가**

[addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) 의 연결된 오버로드는 OLE 클래스 식별자와 원본 파일 경로를 사용합니다. 여기서 `Excel.Sheet.12` 는 Excel 통합 문서를 식별합니다. 예제는 첫 번째 슬라이드의 상단 및 왼쪽 가장자리에서 각각 20포인트 떨어진 위치에 200 × 150포인트 프레임을 배치합니다. PowerPoint 가 열 수 있도록 통합 문서는 저장된 경로에 계속 접근 가능해야 합니다.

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

## **OLE 객체 프레임 액세스**

임베드된 OLE 프레임에 저장된 파일을 읽으려면 [getEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getEmbeddedData) 를 사용합니다. 이 예제는 첫 번째 슬라이드의 첫 번째 도형을 검사하고, 임베드된 데이터가 있으면 파일 확장자와 바이트 수를 출력합니다.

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

### **연결된 OLE 객체 프레임 속성 액세스**

연결된 프레임의 경우 [isObjectLink](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#isObjectLink) 이 true 를 반환하고, [getLinkPathLong](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getLinkPathLong) 이 원본 파일을 식별합니다. 예제는 첫 번째 슬라이드의 첫 번째 도형에 대해 저장된 경로를 출력합니다. PPT 프레젠테이션은 상대 경로도 저장할 수 있으며, 예제는 [getLinkPathRelative](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getLinkPathRelative) 로 이를 읽어 사용 가능한 경우 출력합니다.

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

## **OLE 객체 데이터 변경**

{{% alert color="info" title="Note" %}}
이 예제는 [Aspose.Cells for Java](https://docs.aspose.com/cells/java/) 를 사용해 임베드된 통합 문서를 편집합니다. 작업 디렉터리에 `aspose-cells.jar` 파일을 `aspose-cells.jar` 이름으로 배치하면 예제가 클래스를 클래스패스에 추가한 후 Aspose.Slides 를 로드할 수 있습니다.
{{% /alert %}}

예제는 첫 번째 슬라이드의 첫 번째 도형에 임베드된 XLSX 통합 문서를 가정합니다. 메모리에서 통합 문서를 열고 첫 번째 워크시트의 셀 E1:E4 에 레이블과 세 값을 기록한 뒤, XLSX 형식으로 다시 메모리에 저장합니다. [setEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setEmbeddedData) 은 프레임에 저장된 데이터를 교체하여 편집된 셀을 임베드된 통합 문서를 열 때 사용할 수 있게 합니다.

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

## **슬라이드에 다른 파일 유형 임베드**

HTML 문서, PDF 및 ZIP 압축 파일도 임베드할 수 있습니다. 이 예제는 [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) 를 사용해 HTML 문서와 ZIP 압축 파일을 첫 번째 슬라이드의 개별 프레임에 배치합니다. `true` 로 [setObjectIcon](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setObjectIcon) 를 호출하면 각 파일을 아이콘으로 표시하고, 사용자는 아이콘을 더블 클릭하여 연결된 응용 프로그램에서 열 수 있습니다.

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

## **임베드된 객체의 파일 유형 설정**

[OleEmbeddedDataInfo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/) 에 지정된 확장자는 제공된 바이트의 형식을 설명합니다. 첫 번째 슬라이드의 첫 번째 도형에 이미 잘못된 확장자를 가진 ZIP 압축 파일이 포함된 경우, [setEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setEmbeddedData) 로 유형을 올바르게 수정합니다. 예제는 현재 확장자를 출력하고 동일한 압축 파일 바이트를 `zip` 확장자로 저장합니다.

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

## **임베드된 객체의 아이콘 이미지 및 제목 설정**

임베드된 객체의 아이콘을 사용자 지정하려면 [getSubstitutePictureFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat) 가 반환하는 그림 형식을 통해 프레젠테이션 이미지 컬렉션에서 이미지를 할당하고, [setSubstitutePictureTitle](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle) 로 캡션을 설정합니다. 예제는 첫 번째 슬라이드의 첫 번째 도형에 PNG 이미지를 사용하고, `true` 로 [setObjectIcon](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setObjectIcon) 를 호출해 아이콘과 캡션을 표시합니다.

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

## **OLE 객체 프레임이 크기 조정 및 위치 변경되지 않도록 방지**

PowerPoint 가 연결된 개체의 미리 보기를 새로 고칠 때 프레임이 이동하거나 크기가 바뀔 수 있습니다. 해당 링크에 대해 수동 업데이트를 요청하려면 [setUpdateAutomatic](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) 를 `false` 로 설정하십시오. 예제는 첫 번째 슬라이드의 첫 번째 도형이 연결된 OLE 프레임인 경우 이 설정을 적용합니다.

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

## **임베드된 파일 추출**

[getEmbeddedFileData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) 로 원본 바이트를 추출하고, [getEmbeddedFileExtension](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) 로 출력 파일 이름에 사용할 확장자를 얻습니다. 이 예제는 첫 번째 슬라이드의 최상위 도형을 스캔하고, 연결된 개체는 건너뛰며, 각 임베드된 파일을 현재 디렉터리에 기록합니다. 도형 인덱스는 동일한 확장자를 가진 파일을 구분합니다.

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

## **임베드 및 연결된 OLE 객체 목록**

[getObjectProgId](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getObjectProgId) 메서드는 응용 프로그램에 연결된 OLE 객체 유형을 식별합니다. 예를 들어 `Word.Document.12` 은 Word 문서를 나타냅니다. 임베드된 파일 확장자는 별도의 값으로 제공됩니다. ProgID 만으로는 저장된 데이터의 형식이나 유효성을 확인할 수 없습니다.

예제는 `sample.pptx` 에 있는 모든 슬라이드를 스캔하고 [GroupShape.getShapes](https://reference.aspose.com/slides/nodejs-java/aspose.slides/groupshape/#getShapes) 로 중첩 그룹을 탐색합니다. 각 [OleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/) 에 대해 슬라이드 번호, [shape name](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getName), [isObjectLink](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#isObjectLink) 여부 및 원본 ProgID 를 출력합니다. 알 수 없는 ProgID 는 그대로 표시되고, 빈 ProgID 는 마지막 열을 비워 둡니다. 예제는 메타데이터만 읽으며 OLE 콘텐츠를 추출, 열기 또는 활성화하지 않습니다.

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

## **FAQ**

**OLE 객체를 PDF 또는 이미지로 내보낼 때 무엇이 표시됩니까?**

내보내기에서는 슬라이드에 보이던 아이콘 또는 미리 보기 이미지가 표시됩니다. 표시 방식을 제어하려면 내보내기 전에 사용자 정의 미리 보기를 설정하십시오. 임베드된 파일을 PDF 첨부 파일로 포함하려면 [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/pdfoptions/#setIncludeOleData) 를 `true` 로 호출합니다. 이 옵션은 기본적으로 비활성화되어 있습니다. 자세한 내용은 [Preserve Embedded OLE Files as PDF Attachments](/slides/ko/nodejs-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments) 를 참고하십시오.

**PowerPoint에서 OLE 프레임이 실수로 변경되는 것을 어떻게 방지할 수 있습니까?**

[shape-level locks](/slides/ko/nodejs-java/applying-protection-to-presentation/) 을 적용하여 프레임 이동이나 크기 조정과 같은 동작을 제한할 수 있습니다.

**프레젠테이션을 열 때 연결된 Excel 객체가 이동하거나 크기가 바뀌는 이유는 무엇입니까?**

PowerPoint 가 연결된 워크시트 범위의 크기를 사용해 미리 보기를 새로 고칠 수 있습니다. 크기를 일관되게 유지하려면 프레임을 범위에 맞추거나 범위를 고정 프레임에 맞게 스케일링하고 일치하는 미리 보기를 제공하십시오. 자세한 내용은 [Working Solution for Worksheet Resizing](/slides/ko/nodejs-java/working-solution-for-worksheet-resizing/) 를 확인하십시오.

**PPTX 프레젠테이션이 연결된 OLE 객체에 대해 상대 경로를 저장할 수 있습니까?**

상대 경로는 오래된 PPT 형식에서만 사용할 수 있습니다. PPTX에서는 수신자가 접근할 수 있는 전체 경로를 사용하거나 파일을 프레젠테이션에 임베드해야 합니다.