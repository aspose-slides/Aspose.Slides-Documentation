---
title: PHP를 사용하여 프레젠테이션에서 OLE 개체 관리
linktitle: OLE 관리
type: docs
weight: 40
url: /ko/php-java/manage-ole/
keywords:
- OLE 개체
- 객체 연결 및 임베딩
- OLE 추가
- OLE 임베드
- 개체 추가
- 개체 임베드
- 파일 추가
- 파일 임베드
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
- PHP
- Aspose.Slides
description: "Aspose.Slides for PHP via Java를 사용하여 파일을 임베드하고, Excel 통합 문서를 연결하며, OLE 미리보기를 업데이트하고, PowerPoint 프레젠테이션에서 임베드된 파일을 추출합니다."
---
## **소개**

Object Linking and Embedding (OLE) 를 사용하면 PowerPoint 슬라이드에 Excel 통합 문서의 차트와 같이 다른 응용 프로그램에서 만든 개체를 포함할 수 있습니다. 임베드된 개체는 데이터를 프레젠테이션에 저장하고, 링크된 개체는 외부 파일을 참조합니다.

PowerPoint는 개체를 아이콘으로 표시하거나 내용 미리보기를 보여줄 수 있습니다. 개체를 더블 클릭하면 연결된 응용 프로그램이 있을 경우 편집 모드로 전환됩니다. [Aspose.Slides for PHP via Java](https://products.aspose.com/slides/php-java/) 은 임베드 및 링크된 개체를 모두 [OleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/) 으로 표현합니다.

## **슬라이드에 OLE 개체 프레임 추가**

Excel 통합 문서와 차트를 임베드하려면 워크북 바이트와 `xlsx` 확장자를 [OleEmbeddedDataInfo](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/) 에 전달합니다. 확장자는 파일 형식을 식별하여 PowerPoint가 연관된 응용 프로그램을 선택하도록 합니다. 이 예제에서는 [addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) 이 워크북을 첫 번째 슬라이드에 배치하고 프레임 크기를 슬라이드 전체에 맞춥니다.

```php
use aspose\slides\OleEmbeddedDataInfo;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);
    $slideSize = $presentation->getSlideSize()->getSize();

    $files = new JavaClass("java.nio.file.Files");
    $workbookFile = new Java("java.io.File", "book.xlsx");
    $workbookBytes = $files->readAllBytes($workbookFile->toPath());
    $data = new OleEmbeddedDataInfo($workbookBytes, "xlsx");
    $slide->getShapes()->addOleObjectFrame(0, 0, $slideSize->getWidth(), $slideSize->getHeight(), $data);

    $presentation->save("output.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

### **연결된 OLE 개체 프레임 추가**

[addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) 의 연결(overload) 버전은 OLE 클래스 식별자와 원본 파일 경로를 받습니다. 여기서 `Excel.Sheet.12` 은 Excel 워크북을 나타냅니다. 예제는 첫 번째 슬라이드에 200 × 150 포인트 프레임을 상단과 왼쪽 가장자리에서 20 포인트 떨어진 위치에 배치합니다. 워크북은 PowerPoint가 열 수 있도록 지정된 경로에 계속 존재해야 합니다.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $workbookPath = realpath("book.xlsx");
    if ($workbookPath === false) {
        echo "Cannot locate book.xlsx." . PHP_EOL;
        return;
    }
    $slide->getShapes()->addOleObjectFrame(20, 20, 200, 150, "Excel.Sheet.12", $workbookPath);

    $presentation->save("output.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **OLE 개체 프레임 액세스**

[getEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getEmbeddedData) 를 사용하여 임베드된 OLE 프레임에 저장된 파일을 읽을 수 있습니다. 이 예제는 첫 번째 슬라이드의 첫 번째 도형을 확인하고, 임베드된 데이터가 있을 경우 파일 확장자와 바이트 수를 출력합니다.

```php
use aspose\slides\Presentation;

$presentation = new Presentation("sample.pptx");
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    if (java_values($shapes->size()) == 0) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }
    $frame = $shapes->get_Item(0);
    if (!java_instanceof($frame, new JavaClass("com.aspose.slides.OleObjectFrame")) || java_values($frame->isObjectLink())) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }

    $data = $frame->getEmbeddedData();
    $bytes = java_is_null($data) ? null : $data->getEmbeddedFileData();
    $array = new JavaClass("java.lang.reflect.Array");
    if (java_is_null($bytes) || java_values($array->getLength($bytes)) == 0) {
        echo "The frame contains no embedded file data." . PHP_EOL;
        return;
    }

    printf("Embedded file extension: %s, size: %d bytes.\n", $data->getEmbeddedFileExtension(), java_values($array->getLength($bytes)));
} finally {
    $presentation->dispose();
}
```

### **연결된 OLE 개체 프레임 속성 액세스**

연결된 프레임의 경우 [isObjectLink](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#isObjectLink) 가 true 를 반환하고, [getLinkPathLong](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getLinkPathLong) 이 원본 파일을 식별합니다. 예제는 첫 번째 슬라이드의 첫 번째 도형에 저장된 경로를 출력합니다. PPT 프레젠테이션은 상대 경로도 저장할 수 있으며, 예제에서는 [getLinkPathRelative](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getLinkPathRelative) 로 해당 경로를 읽어 사용할 수 있을 때 출력합니다.

```php
use aspose\slides\Presentation;

$presentation = new Presentation("sample.ppt");
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    if (java_values($shapes->size()) == 0) {
        echo "The first shape is not a linked OLE object." . PHP_EOL;
        return;
    }
    $frame = $shapes->get_Item(0);
    if (!java_instanceof($frame, new JavaClass("com.aspose.slides.OleObjectFrame")) || !java_values($frame->isObjectLink())) {
        echo "The first shape is not a linked OLE object." . PHP_EOL;
        return;
    }

    echo "Linked file: " . $frame->getLinkPathLong() . PHP_EOL;
    $relativePath = java_values($frame->getLinkPathRelative());
    if ($relativePath !== null && $relativePath !== "") {
        echo "Relative path: " . $relativePath . PHP_EOL;
    }
} finally {
    $presentation->dispose();
}
```

## **OLE 개체 데이터 변경**

{{% alert color="info" title="Note" %}}
이 예제는 [Aspose.Cells for PHP via Java](https://docs.aspose.com/cells/php-java/) 를 사용하여 임베드된 워크북을 편집합니다.
{{% /alert %}}

예제는 첫 번째 슬라이드의 첫 번째 도형에 임베드된 XLSX 워크북이 있다고 가정합니다. 메모리에서 워크북을 열고 첫 번째 워크시트의 셀 E1:E4 에 레이블과 세 값을 기록한 뒤, XLSX 형식으로 메모리에 다시 저장합니다. [setEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setEmbeddedData) 는 프레임에 저장된 데이터를 교체하여 편집된 셀을 포함하도록 합니다.

```php
use aspose\cells\FileFormatType;
use aspose\cells\Workbook;
use aspose\slides\OleEmbeddedDataInfo;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("sample.pptx");
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    if (java_values($shapes->size()) == 0) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }
    $frame = $shapes->get_Item(0);
    if (!java_instanceof($frame, new JavaClass("com.aspose.slides.OleObjectFrame")) || java_values($frame->isObjectLink())) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }

    $data = $frame->getEmbeddedData();
    $bytes = java_is_null($data) ? null : $data->getEmbeddedFileData();
    $array = new JavaClass("java.lang.reflect.Array");
    if (java_is_null($bytes) || java_values($array->getLength($bytes)) == 0) {
        echo "The frame contains no embedded file data." . PHP_EOL;
        return;
    }

    $extension = (string) $data->getEmbeddedFileExtension();
    if (!in_array(strtolower($extension), ["xlsx", ".xlsx"], true)) {
        echo "The embedded file is not an XLSX workbook." . PHP_EOL;
        return;
    }

    $input = new Java("java.io.ByteArrayInputStream", $bytes);
    $workbook = new Workbook($input);
    try {
        $cells = $workbook->getWorksheets()->get(0)->getCells();
        $cells->get("E1")->putValue("E");
        $cells->get("E2")->putValue(12);
        $cells->get("E3")->putValue(14);
        $cells->get("E4")->putValue(15);

        $output = new Java("java.io.ByteArrayOutputStream");
        $workbook->save($output, FileFormatType::XLSX);
        $updatedBytes = $output->toByteArray();
        $updatedData = new OleEmbeddedDataInfo($updatedBytes, "xlsx");
        $frame->setEmbeddedData($updatedData);
    } finally {
        $workbook->dispose();
    }

    $presentation->save("output.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **슬라이드에 다른 파일 형식 삽입**

HTML 문서, PDF, ZIP 아카이브 등도 임베드할 수 있습니다. 이 예제는 [addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) 을 사용하여 첫 번째 슬라이드에 HTML 문서와 ZIP 아카이브를 각각 별도 프레임에 배치합니다. [setObjectIcon](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setObjectIcon) 에 `true` 를 전달하면 각 파일이 아이콘으로 표시되어 사용자가 더블 클릭해 연관된 응용 프로그램에서 열 수 있습니다.

```php
use aspose\slides\OleEmbeddedDataInfo;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);
    $files = new JavaClass("java.nio.file.Files");

    $htmlFile = new Java("java.io.File", "sample.html");
    $htmlBytes = $files->readAllBytes($htmlFile->toPath());
    $htmlData = new OleEmbeddedDataInfo($htmlBytes, "html");
    $htmlFrame = $slide->getShapes()->addOleObjectFrame(150, 120, 50, 50, $htmlData);
    $htmlFrame->setObjectIcon(true);

    $zipFile = new Java("java.io.File", "sample.zip");
    $zipBytes = $files->readAllBytes($zipFile->toPath());
    $zipData = new OleEmbeddedDataInfo($zipBytes, "zip");
    $zipFrame = $slide->getShapes()->addOleObjectFrame(150, 220, 50, 50, $zipData);
    $zipFrame->setObjectIcon(true);

    $presentation->save("output.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **삽입된 개체의 파일 형식 설정**

[OleEmbeddedDataInfo](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/) 의 확장자는 제공된 바이트의 형식을 나타냅니다. 첫 번째 슬라이드의 첫 번째 도형에 이미 ZIP 아카이브가 잘못된 확장자로 포함된 경우, [setEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setEmbeddedData) 를 사용해 형식을 올바르게 수정할 수 있습니다. 예제는 현재 확장자를 출력하고 동일한 아카이브 바이트를 `zip` 확장자로 저장합니다.

```php
use aspose\slides\OleEmbeddedDataInfo;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("sample.pptx");
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    if (java_values($shapes->size()) == 0) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }
    $frame = $shapes->get_Item(0);
    if (!java_instanceof($frame, new JavaClass("com.aspose.slides.OleObjectFrame")) || java_values($frame->isObjectLink())) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }

    $data = $frame->getEmbeddedData();
    $bytes = java_is_null($data) ? null : $data->getEmbeddedFileData();
    $array = new JavaClass("java.lang.reflect.Array");
    if (java_is_null($bytes) || java_values($array->getLength($bytes)) == 0) {
        echo "The frame contains no embedded file data." . PHP_EOL;
        return;
    }

    echo "Current embedded file extension: " . $data->getEmbeddedFileExtension() . PHP_EOL;
    $archiveData = new OleEmbeddedDataInfo($bytes, "zip");
    $frame->setEmbeddedData($archiveData);

    $presentation->save("output.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **삽입된 개체의 아이콘 이미지 및 제목 설정**

임베드된 개체의 아이콘을 사용자 지정하려면 [getSubstitutePictureFormat](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat) 로 반환되는 그림 형식을 통해 프레젠테이션의 이미지 컬렉션에서 이미지를 할당하고, [setSubstitutePictureTitle](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle) 로 캡션을 설정합니다. 예제는 첫 번째 슬라이드의 첫 번째 도형에 PNG 이미지를 사용하고, `true` 로 [setObjectIcon](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setObjectIcon) 을 호출해 아이콘과 캡션을 표시합니다.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("sample.pptx");
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    if (java_values($shapes->size()) == 0) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }
    $frame = $shapes->get_Item(0);
    if (!java_instanceof($frame, new JavaClass("com.aspose.slides.OleObjectFrame")) || java_values($frame->isObjectLink())) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }

    $files = new JavaClass("java.nio.file.Files");
    $imageFile = new Java("java.io.File", "image.png");
    $imageBytes = $files->readAllBytes($imageFile->toPath());
    $iconImage = $presentation->getImages()->addImage($imageBytes);
    $frame->setObjectIcon(true);
    $frame->getSubstitutePictureFormat()->getPicture()->setImage($iconImage);
    $frame->setSubstitutePictureTitle("Embedded workbook");

    $presentation->save("output.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **OLE 개체 프레임이 크기 조정 및 위치 변경되는 것을 방지**

PowerPoint가 연결된 개체의 미리보기를 새로 고칠 때 프레임이 이동하거나 크기가 변할 수 있습니다. 해당 링크에 대해 수동 업데이트를 요청하려면 [setUpdateAutomatic](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) 에 `false` 를 전달합니다. 예제는 첫 번째 슬라이드의 첫 번째 도형이 연결된 OLE 프레임인 경우에 이 설정을 적용합니다.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("sample.pptx");
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    if (java_values($shapes->size()) == 0) {
        echo "The first shape is not a linked OLE object." . PHP_EOL;
        return;
    }
    $frame = $shapes->get_Item(0);
    if (!java_instanceof($frame, new JavaClass("com.aspose.slides.OleObjectFrame")) || !java_values($frame->isObjectLink())) {
        echo "The first shape is not a linked OLE object." . PHP_EOL;
        return;
    }

    $frame->setUpdateAutomatic(false);

    $presentation->save("output.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **삽입된 파일 추출**

[getEmbeddedFileData](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) 로 원본 바이트를 추출하고, [getEmbeddedFileExtension](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) 로 출력 파일 이름에 사용할 확장자를 얻을 수 있습니다. 이 예제는 첫 번째 슬라이드의 최상위 도형을 스캔하여 연결된 개체는 건너뛰고, 각 임베드 파일을 현재 디렉터리에 저장합니다. 도형 인덱스를 사용해 동일한 확장자를 가진 파일을 구분합니다.

```php
use aspose\slides\Presentation;

$presentation = new Presentation("sample.pptx");
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    $extracted = 0;
    $shapeCount = java_values($shapes->size());
    $array = new JavaClass("java.lang.reflect.Array");
    for ($index = 0; $index < $shapeCount; $index++) {
        $frame = $shapes->get_Item($index);
        if (!java_instanceof($frame, new JavaClass("com.aspose.slides.OleObjectFrame")) || java_values($frame->isObjectLink())) {
            continue;
        }

        $data = $frame->getEmbeddedData();
        $bytes = java_is_null($data) ? null : $data->getEmbeddedFileData();
        if (java_is_null($bytes) || java_values($array->getLength($bytes)) == 0) {
            printf("Shape %d contains no embedded file data.\n", $index);
            continue;
        }

        $extension = (string) java_values($data->getEmbeddedFileExtension());
        $suffix = ltrim($extension, ".");
        $fileName = "OLE_object_" . $index . ($suffix === "" ? "" : "." . $suffix);
        $output = new Java("java.io.FileOutputStream", $fileName);
        try {
            $output->write($bytes);
        } finally {
            $output->close();
        }
        $extracted++;
    }

    printf("Extracted %d embedded files.\n", $extracted);
} finally {
    $presentation->dispose();
}
```

## **삽입 및 연결된 OLE 개체 목록**

[getObjectProgId](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getObjectProgId) 메서드는 해당 응용 프로그램과 연결된 OLE 개체 유형을 식별합니다. 예를 들어 `Word.Document.12` 은 워드 문서를 나타냅니다. 임베드된 파일 확장자는 별도의 값으로 제공됩니다. ProgID 만으로는 저장된 데이터의 형식이나 유효성을 확인할 수 없습니다.

예제는 `sample.pptx` 의 모든 슬라이드를 스캔하고, [GroupShape::getShapes](https://reference.aspose.com/slides/php-java/aspose.slides/groupshape/#getShapes) 로 중첩된 그룹을 탐색합니다. 각 [OleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/) 에 대해 슬라이드 번호, [shape name](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getName), [isObjectLink](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#isObjectLink), 원본 ProgID 를 출력합니다. 익숙하지 않은 ProgID 는 그대로 저장된 형태로 표시되며, 빈 ProgID 는 마지막 열을 비워 둡니다. 예제는 메타데이터만 읽으며 OLE 내용의 추출, 열기 또는 활성화를 수행하지 않습니다.

```php
use aspose\slides\Presentation;

$presentation = new Presentation("sample.pptx");
try {
    $reportObjects = function ($shapes, $slideNumber) use (&$reportObjects) {
        $shapeCount = java_values($shapes->size());
        for ($i = 0; $i < $shapeCount; $i++) {
            $shape = $shapes->get_Item($i);
            if (java_instanceof($shape, new JavaClass("com.aspose.slides.OleObjectFrame"))) {
                $progId = java_values($shape->getObjectProgId());
                $linked = java_values($shape->isObjectLink());
                printf("%d | %s | %s | %s\n", $slideNumber, $shape->getName(), $linked ? "true" : "false", $progId ?? "");
            } elseif (java_instanceof($shape, new JavaClass("com.aspose.slides.GroupShape"))) {
                $reportObjects($shape->getShapes(), $slideNumber);
            }
        }
    };

    echo "Slide | Shape | IsObjectLink | ObjectProgId" . PHP_EOL;
    $slides = $presentation->getSlides();
    $slideCount = java_values($slides->size());
    for ($i = 0; $i < $slideCount; $i++) {
        $slide = $slides->get_Item($i);
        $reportObjects($slide->getShapes(), java_values($slide->getSlideNumber()));
    }
} finally {
    $presentation->dispose();
}
```

## **FAQ**

**OLE 개체를 PDF 또는 이미지로 내보낼 때 무엇이 표시됩니까?**

내보낼 때 슬라이드에 보이는 아이콘 또는 미리보기 이미지가 표시됩니다. 표시 방식을 제어하려면 내보내기 전에 사용자 정의 미리보기를 설정하십시오. 임베드된 파일을 PDF 첨부 파일로 포함하려면 [PdfOptions::setIncludeOleData](https://reference.aspose.com/slides/php-java/aspose.slides/pdfoptions/#setIncludeOleData) 에 `true` 를 전달합니다. 이 옵션은 기본적으로 비활성화되어 있습니다. 자세한 내용은 [Preserve Embedded OLE Files as PDF Attachments](/slides/ko/php-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments) 를 참조하십시오.

**PowerPoint에서 OLE 프레임을 실수로 변경하지 않으려면 어떻게 해야 합니까?**

[shape-level locks](/slides/ko/php-java/applying-protection-to-presentation/) 을 적용하여 프레임 이동이나 크기 조정과 같은 작업을 제한할 수 있습니다.

**연결된 Excel 개체가 프레젠테이션을 열 때 이동하거나 크기가 변하는 이유는 무엇입니까?**

PowerPoint는 연결된 워크시트 영역의 크기를 사용해 미리보기를 새로 고칠 수 있습니다. 크기를 일정하게 유지하려면 프레임을 영역에 맞추거나 영역을 고정 프레임에 맞게 스케일링하고 일치하는 미리보기를 제공하십시오. 자세한 내용은 [Working Solution for Worksheet Resizing](/slides/ko/php-java/working-solution-for-worksheet-resizing/) 를 확인하십시오.

**PPTX 프레젠테이션이 연결된 OLE 개체에 대해 상대 경로를 저장할 수 있습니까?**

상대 경로는 오래된 PPT 형식에서만 지원됩니다. PPTX 에서는 수신자가 접근할 수 있는 전체 경로를 사용하거나 파일을 프레젠테이션에 삽입해야 합니다.