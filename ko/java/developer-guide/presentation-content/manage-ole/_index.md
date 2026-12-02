---
title: Java에서 프레젠테이션의 OLE 개체 관리
linktitle: OLE 관리
type: docs
weight: 40
url: /ko/java/manage-ole/
keywords:
- OLE 개체
- 객체 연결 및 임베딩
- OLE 추가
- OLE 임베드
- 개체 추가
- 개체 임베드
- 파일 추가
- 파일 임베드
- 링크된 개체
- 링크된 파일
- OLE 변경
- OLE 아이콘
- OLE 제목
- OLE 추출
- 개체 추출
- 파일 추출
- PowerPoint
- 프레젠테이션
- Java
- Aspose.Slides
description: "Aspose.Slides for Java를 사용하여 파일을 임베드하고, Excel 통합 문서를 링크하며, OLE 미리보기를 업데이트하고, PowerPoint 프레젠테이션에서 임베드된 파일을 추출합니다."
---
## **소개**

Object Linking and Embedding (OLE)은 PowerPoint 슬라이드에 Excel 통합 문서의 차트와 같이 다른 응용 프로그램에서 만든 개체를 포함할 수 있게 합니다. 임베드된 개체는 데이터를 프레젠테이션에 저장합니다. 링크된 개체는 외부 파일을 참조합니다.

PowerPoint는 개체를 아이콘으로 표시하거나 내용 미리보기를 보여줄 수 있습니다. 개체를 두 번 클릭하면 연결된 애플리케이션이 사용 가능할 때 편집을 위해 활성화됩니다. [Aspose.Slides for Java](https://products.aspose.com/slides/java/)은 임베드 및 링크된 개체를 모두 [OleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/oleobjectframe/)으로 나타냅니다.

## **OLE 개체 프레임을 슬라이드에 추가**

Excel 통합 문서의 차트를 임베드하려면 워크북 바이트와 `xlsx` 확장자를 [OleEmbeddedDataInfo](https://reference.aspose.com/slides/java/com.aspose.slides/oleembeddeddatainfo/)에 전달합니다. 확장자는 파일 형식을 식별하여 PowerPoint가 연결된 애플리케이션을 선택하도록 합니다. 이 예제에서는 [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-)를 사용해 워크북을 첫 번째 슬라이드에 배치하고 프레임 크기를 슬라이드 전체에 맞춥니다.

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

### **링크된 OLE 개체 프레임 추가**

[addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-java.lang.String-java.lang.String-)의 링크 오버로드는 OLE 클래스 식별자와 원본 파일 경로를 사용합니다. 여기서 `Excel.Sheet.12`는 Excel 통합 문서를 식별합니다. 예제는 200 × 150 포인트 프레임을 첫 번째 슬라이드의 상단 및 좌측 가장자리에서 각각 20 포인트 떨어진 위치에 배치합니다. 워크북은 PowerPoint가 열 수 있도록 저장된 경로에 계속 접근 가능해야 합니다.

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

## **OLE 개체 프레임 액세스**

임베드된 OLE 프레임에 저장된 파일을 읽으려면 [getEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getEmbeddedData--)를 사용합니다. 이 예제는 첫 번째 슬라이드의 첫 번째 모양을 검사하고 임베드 데이터가 존재할 때 파일 확장자와 바이트 수를 출력합니다.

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

### **링크된 OLE 개체 프레임 속성 액세스**

링크된 프레임의 경우 [isObjectLink](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#isObjectLink--)이 true를 반환하고 [getLinkPathLong](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getLinkPathLong--)이 원본 파일 경로를 식별합니다. 예제는 첫 번째 슬라이드의 첫 번째 모양에 저장된 경로를 출력합니다. PPT 프레젠테이션은 상대 경로를 저장할 수도 있으며, 예제는 [getLinkPathRelative](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getLinkPathRelative--)을 사용해 이를 읽고 사용할 수 있을 때 출력합니다.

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

## **OLE 개체 데이터 변경**

{{% alert color="info" title="Note" %}}
이 예제는 임베드된 워크북을 편집하기 위해 [Aspose.Cells for Java](https://docs.aspose.com/cells/java/)를 사용합니다.
{{% /alert %}}

예제는 첫 번째 슬라이드의 첫 번째 모양에 임베드된 XLSX 워크북이 있다고 가정합니다. 메모리에서 워크북을 열고 첫 번째 워크시트의 셀 E1:E4에 레이블과 세 값을 쓰고, 워크북을 다시 메모리의 XLSX 형식으로 저장합니다. [setEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-)를 호출해 프레임에 저장된 데이터를 교체하므로 편집된 셀을 포함한 워크북이 열릴 때 적용됩니다.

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

## **다른 파일 형식을 슬라이드에 임베드**

HTML 문서, PDF 및 ZIP 아카이브도 임베드할 수 있습니다. 이 예제는 [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-)을 사용해 HTML 문서와 ZIP 아카이브를 첫 번째 슬라이드의 별도 프레임에 배치합니다. [setObjectIcon](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-)에 `true`를 전달하면 각 파일이 아이콘으로 표시되어 사용자가 두 번 클릭해 연결된 애플리케이션에서 열 수 있습니다.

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

## **임베드된 개체의 파일 형식 설정**

[OleEmbeddedDataInfo](https://reference.aspose.com/slides/java/com.aspose.slides/oleembeddeddatainfo/)의 확장자는 제공된 바이트의 형식을 설명합니다. 첫 번째 슬라이드의 첫 번째 모양에 이미 잘못된 확장자를 가진 ZIP 아카이브가 포함된 경우, [setEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-)를 사용해 유형을 수정합니다. 예제는 현재 확장자를 출력하고 동일한 아카이브 바이트를 `zip` 확장자로 저장합니다.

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

## **임베드된 개체의 아이콘 이미지 및 제목 설정**

임베드된 개체의 아이콘을 사용자 정의하려면 [getSubstitutePictureFormat](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getSubstitutePictureFormat--)이 반환하는 그림 형식을 통해 프레젠테이션의 이미지 컬렉션에서 이미지를 할당하고, [setSubstitutePictureTitle](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setSubstitutePictureTitle-java.lang.String-)으로 캡션을 설정합니다. 예제는 첫 번째 슬라이드의 첫 번째 모양에 PNG 이미지를 사용하고, [setObjectIcon](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-)에 `true`를 전달해 아이콘과 캡션을 표시합니다.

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

## **OLE 개체 프레임의 크기 조정 및 위치 이동 방지**

PowerPoint가 링크된 개체의 미리보기를 새로 고칠 때 프레임이 이동하거나 크기가 변경될 수 있습니다. 해당 링크에 대해 수동 업데이트를 요청하려면 [setUpdateAutomatic](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setUpdateAutomatic-boolean-)에 `false`를 설정합니다. 예제는 첫 번째 슬라이드의 첫 번째 모양이 링크된 OLE 프레임인 경우 이 설정을 적용합니다.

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

## **임베드된 파일 추출**

원본 바이트를 추출하려면 [getEmbeddedFileData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileData--)를 읽고, 출력 파일명을 지정하려면 [getEmbeddedFileExtension](https://reference.aspose.com/slides/java/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileExtension--)를 사용합니다. 이 예제는 첫 번째 슬라이드의 최상위 모양을 스캔하여 링크된 개체를 건너뛰고 각 임베드 파일을 현재 디렉터리에 저장합니다. 모양 인덱스는 동일한 확장자를 가진 파일을 구별합니다.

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

## **임베드 및 링크된 OLE 개체 목록**

[getObjectProgId](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getObjectProgId--) 메서드는 애플리케이션과 연결된 OLE 개체 유형을 식별합니다. 예를 들어 `Word.Document.12`는 Word 문서를 나타냅니다. 임베드된 파일 확장자는 별도의 값이며, ProgID만으로는 저장된 데이터의 형식이나 유효성을 확인할 수 없습니다.

예제는 `sample.pptx`의 모든 슬라이드를 스캔하고 [IGroupShape.getShapes](https://reference.aspose.com/slides/java/com.aspose.slides/igroupshape/#getShapes--)을 따라 중첩 그룹을 탐색합니다. 각 [IOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/)에 대해 슬라이드 번호, [shape name](https://reference.aspose.com/slides/java/com.aspose.slides/ishape/#getName--), [isObjectLink](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#isObjectLink--) 및 원본 ProgID를 출력합니다. 익숙하지 않은 ProgID는 그대로 표시되고, 빈 ProgID는 마지막 열을 비워 둡니다. 예제는 메타데이터만 읽으며 OLE 콘텐츠를 추출, 열기 또는 활성화하지 않습니다.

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

**OLE 개체를 PDF 또는 이미지로 내보낼 때 무엇이 나타납니까?**

내보내기는 슬라이드에 보이는 아이콘 또는 미리보기 이미지를 표시합니다. 표시를 제어하려면 내보내기 전에 사용자 정의 미리보기를 설정하십시오. 임베드된 파일을 PDF 첨부 파일로 포함하려면 [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/java/com.aspose.slides/pdfoptions/#setIncludeOleData-boolean-)에 `true`를 전달합니다. 이 옵션은 기본적으로 비활성화되어 있습니다. 자세한 내용은 [Preserve Embedded OLE Files as PDF Attachments](/slides/ko/java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments) 를 참조하십시오.

**PowerPoint에서 OLE 프레임의 실수로 인한 변경을 방지하려면 어떻게 해야 합니까?**

[shape-level locks](/slides/ko/java/applying-protection-to-presentation/)을 적용하여 프레임 이동이나 크기 조정과 같은 동작을 제한할 수 있습니다.

**프레젠테이션을 열 때 링크된 Excel 개체가 이동하거나 크기가 변경되는 이유는 무엇입니까?**

PowerPoint는 링크된 워크시트 범위의 치수를 사용해 미리보기를 새로 고칠 수 있습니다. 치수를 일관되게 유지하려면 프레임을 범위에 맞추거나 고정 프레임에 맞게 범위를 스케일링하고 일치하는 미리보기를 제공하십시오. 자세한 내용은 [Working Solution for Worksheet Resizing](/slides/ko/java/working-solution-for-worksheet-resizing/)를 참조하십시오.

**PPTX 프레젠테이션이 링크된 OLE 개체에 대한 상대 경로를 저장할 수 있나요?**

상대 경로는 이전 PPT 형식에서만 사용할 수 있습니다. PPTX에서는 수신자가 접근할 수 있는 전체 경로를 사용하거나 파일을 프레젠테이션에 임베드하십시오.