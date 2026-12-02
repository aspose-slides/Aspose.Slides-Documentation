---
title: Android에서 프레젠테이션의 OLE 개체 관리
linktitle: OLE 관리
type: docs
weight: 40
url: /ko/androidjava/manage-ole/
keywords:
- OLE 개체
- 객체 연결 및 포함
- OLE 추가
- OLE 삽입
- 개체 추가
- 개체 삽입
- 파일 추가
- 파일 삽입
- 연결된 개체
- 연결된 파일
- OLE 변경
- OLE 아이콘
- OLE 제목
- OLE 추출
- 개체 추출
- 파일 추출
- PowerPoint
- 프레젠테이션
- Android
- Java
- Aspose.Slides
description: "Aspose.Slides for Android via Java를 사용하여 파일을 삽입하고, Excel 통합 문서를 연결하고, OLE 미리보기를 업데이트하며, PowerPoint 프레젠테이션에서 삽입된 파일을 추출합니다."
---
## **소개**

Object Linking and Embedding (OLE)은 PowerPoint 슬라이드에 Excel 통합 문서의 차트와 같이 다른 응용 프로그램에서 만든 개체를 포함할 수 있게 합니다. 삽입된 개체는 데이터를 프레젠테이션에 저장하고, 링크된 개체는 외부 파일을 참조합니다.

PowerPoint은 개체를 아이콘으로 표시하거나 내용 미리보기를 보여줄 수 있습니다. 개체를 두 번 클릭하면 연결된 애플리케이션이 사용 가능한 경우 편집 모드가 활성화됩니다. [Aspose.Slides for Android via Java](https://products.aspose.com/slides/androidjava/)은 삽입 및 링크된 개체를 모두 **OleObjectFrame**([OleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/oleobjectframe/))으로 나타냅니다.

## **슬라이드에 OLE 개체 프레임 추가**

차트가 포함된 Excel 통합 문서를 삽입하려면 워크북 바이트와 `xlsx` 확장자를 [OleEmbeddedDataInfo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/oleembeddeddatainfo/)에 전달합니다. 확장자는 파일 형식을 식별하여 PowerPoint이 해당 애플리케이션을 선택하도록 합니다. 이 예제에서는 [addOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-)을 사용해 워크북을 첫 번째 슬라이드에 배치하고 프레임을 슬라이드 전체를 가리도록 크기를 지정합니다.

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

### **링크된 OLE 개체 프레임 추가**

[addOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-java.lang.String-java.lang.String-)의 링크 오버로드는 OLE 클래스 식별자와 원본 파일 경로를 받습니다. 여기서 `Excel.Sheet.12`는 Excel 통합 문서를 식별합니다. 예제에서는 첫 번째 슬라이드에 200 × 150 포인트 프레임을 상단 및 왼쪽 가장자리에서 각각 20 포인트 떨어진 위치에 배치합니다. 워크북은 PowerPoint이 열 수 있도록 저장된 경로에서 계속 접근 가능해야 합니다.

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

## **OLE 개체 프레임에 접근**

[getEmbeddedData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getEmbeddedData--)을 사용해 삽입된 OLE 프레임에 저장된 파일을 읽을 수 있습니다. 이 예제는 첫 번째 슬라이드의 첫 번째 도형을 검사하고, 삽입된 데이터가 있을 때 파일 확장자와 바이트 수를 출력합니다.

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

### **링크된 OLE 개체 프레임 속성에 접근**

링크된 프레임의 경우 [isObjectLink](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#isObjectLink--)이 true를 반환하고, [getLinkPathLong](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getLinkPathLong--)이 원본 파일을 식별합니다. 예제는 첫 번째 슬라이드의 첫 번째 도형에 저장된 경로를 출력합니다. PPT 프레젠테이션은 상대 경로도 저장할 수 있으며, 예제는 [getLinkPathRelative](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getLinkPathRelative--)을 사용해 이를 읽고 사용 가능한 경우 출력합니다.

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
이 예제는 삽입된 워크북을 편집하기 위해 [Aspose.Cells for Android via Java](https://docs.aspose.com/cells/androidjava/)를 사용합니다.
{{% /alert %}}

예제는 첫 번째 슬라이드의 첫 번째 도형에 삽입된 XLSX 워크북이 있다고 가정합니다. 워크북을 메모리에서 열고 첫 번째 워크시트의 셀 E1:E4에 라벨과 세 값을 기록한 뒤, XLSX 형식으로 다시 메모리에 저장합니다. [setEmbeddedData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-)은 프레임에 저장된 데이터를 교체하여 편집된 셀을 포함하도록 합니다.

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

## **슬라이드에 다른 파일 형식 삽입**

HTML 문서, PDF 및 ZIP 압축 파일도 삽입할 수 있습니다. 이 예제는 [addOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-)을 사용해 첫 번째 슬라이드에 HTML 문서와 ZIP 압축 파일을 각각 별도의 프레임으로 배치합니다. [setObjectIcon](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-)을 `true`와 함께 호출하면 각 파일이 아이콘으로 표시되어 독자가 두 번 클릭해 연관된 애플리케이션에서 열 수 있습니다.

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

## **삽입된 개체의 파일 형식 설정**

[OleEmbeddedDataInfo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/oleembeddeddatainfo/)의 확장자는 제공된 바이트의 형식을 설명합니다. 첫 번째 슬라이드의 첫 번째 도형에 이미 잘못된 확장자를 가진 ZIP 압축 파일이 포함된 경우, [setEmbeddedData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-)을 사용해 형식을 바로잡을 수 있습니다. 예제는 현재 확장자를 출력하고 동일한 압축 파일 바이트를 `zip` 확장자로 저장합니다.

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

## **삽입된 개체의 아이콘 이미지와 제목 설정**

삽입된 개체의 아이콘을 사용자 정의하려면 [getSubstitutePictureFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getSubstitutePictureFormat--)이 반환하는 그림 형식을 통해 프레젠테이션 이미지 컬렉션에서 이미지를 할당하고, [setSubstitutePictureTitle](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setSubstitutePictureTitle-java.lang.String-)으로 캡션을 설정합니다. 예제는 첫 번째 슬라이드의 첫 번째 도형에 PNG 이미지를 사용하고, [setObjectIcon](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-)을 `true`와 함께 호출해 아이콘과 캡션을 표시합니다.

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

## **OLE 개체 프레임이 크기 조정 및 위치 이동되는 것을 방지**

PowerPoint가 링크된 개체의 미리보기를 새로 고칠 때 프레임이 이동하거나 크기가 바뀔 수 있습니다. 해당 링크에 대해 수동 업데이트를 요청하려면 [setUpdateAutomatic](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setUpdateAutomatic-boolean-)을 `false`와 함께 호출합니다. 예제는 첫 번째 슬라이드의 첫 번째 도형이 링크된 OLE 프레임인 경우 이 설정을 적용합니다.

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

## **삽입된 파일 추출**

[getEmbeddedFileData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileData--)을 읽어 원본 바이트를 추출하고, [getEmbeddedFileExtension](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileExtension--)을 사용해 출력 파일명을 지정합니다. 이 예제는 첫 번째 슬라이드의 최상위 도형을 스캔하면서 링크된 개체는 건너뛰고, 각 삽입된 파일을 현재 디렉터리에 저장합니다. 도형 인덱스는 동일한 확장자를 가진 파일을 구분하는 데 사용됩니다.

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

## **삽입 및 링크된 OLE 개체 목록**

[getObjectProgId](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getObjectProgId--) 메서드는 애플리케이션과 연결된 OLE 개체 유형을 식별합니다. 예를 들어 `Word.Document.12`는 Word 문서를 나타냅니다. 삽입된 파일 확장자는 별도의 값이며, ProgID만으로는 저장된 데이터의 형식이나 유효성을 확인할 수 없습니다.

예제는 `sample.pptx`의 모든 슬라이드를 스캔하고 [IGroupShape.getShapes](https://reference.aspose.com/slides/androidjava/com.aspose.slides/igroupshape/#getShapes--)을 따라 중첩 그룹을 탐색합니다. 각 [IOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/)에 대해 슬라이드 번호, [shape name](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishape/#getName--), [isObjectLink](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#isObjectLink--), 원본 ProgID를 출력합니다. 익숙하지 않은 ProgID는 그대로 표시되고, 빈 ProgID는 마지막 열을 비워 둡니다. 예제는 메타데이터만 읽으며 OLE 내용을 추출, 열거나 활성화하지 않습니다.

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

**OLE 개체를 PDF 또는 이미지로 내보낼 때 무엇이 표시됩니까?**

내보내기에서는 슬라이드에 보이던 아이콘 또는 미리보기 이미지가 표시됩니다. 표시 방식을 제어하려면 내보내기 전에 사용자 정의 미리보기를 설정하세요. 삽입된 파일을 PDF 첨부 파일로 포함하려면 [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/pdfoptions/#setIncludeOleData-boolean-)을 `true`와 함께 호출합니다. 이 옵션은 기본적으로 비활성화되어 있습니다. 자세한 내용은 [Preserve Embedded OLE Files as PDF Attachments](/slides/ko/androidjava/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments)를 참조하세요.

**PowerPoint에서 OLE 프레임이 우연히 변경되는 것을 어떻게 방지할 수 있습니까?**

[shape-level locks](/slides/ko/androidjava/applying-protection-to-presentation/)을 적용해 프레임 이동이나 크기 조정과 같은 동작을 제한합니다.

**프레젠테이션을 열 때 링크된 Excel 개체가 이동하거나 크기가 바뀌는 이유는 무엇입니까?**

PowerPoint는 링크된 워크시트 범위의 차원을 사용해 미리보기를 새로 고칠 수 있습니다. 차원을 일관되게 유지하려면 프레임을 범위에 맞추거나 범위를 고정 프레임에 맞게 스케일링한 뒤 일치하는 미리보기를 제공하세요. 자세한 내용은 [Working Solution for Worksheet Resizing](/slides/ko/androidjava/working-solution-for-worksheet-resizing/)를 참조하세요.

**PPTX 프레젠테이션에서 링크된 OLE 개체에 대한 상대 경로를 저장할 수 있습니까?**

상대 경로는 오래된 PPT 형식에서만 지원됩니다. PPTX에서는 수신자가 접근할 수 있는 전체 경로를 사용하거나 파일을 프레젠테이션에 삽입하세요.