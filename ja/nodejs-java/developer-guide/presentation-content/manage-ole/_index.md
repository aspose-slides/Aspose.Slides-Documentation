---
title: JavaScript を使用したプレゼンテーションの OLE オブジェクト管理
linktitle: OLE の管理
type: docs
weight: 40
url: /ja/nodejs-java/manage-ole/
keywords:
- OLE オブジェクト
- オブジェクトのリンクと埋め込み
- OLE の追加
- OLE の埋め込み
- オブジェクトの追加
- オブジェクトの埋め込み
- ファイルの追加
- ファイルの埋め込み
- リンクされたオブジェクト
- リンクされたファイル
- OLE の変更
- OLE アイコン
- OLE タイトル
- OLE の抽出
- オブジェクトの抽出
- ファイルの抽出
- PowerPoint
- プレゼンテーション
- Node.js
- JavaScript
- Aspose.Slides
description: "Aspose.Slides for Node.js via Java を使用して、ファイルを埋め込み、Excel ワークブックをリンクし、OLE プレビューを更新し、PowerPoint プレゼンテーションから埋め込みファイルを抽出します。"
---
## **概要**

Object Linking and Embedding (OLE) は、PowerPoint のスライドに別のアプリケーションで作成されたオブジェクト（例: Excel ワークブックのチャート）を含めることを可能にします。埋め込みオブジェクトはデータをプレゼンテーションに格納します。リンクされたオブジェクトは外部ファイルを参照します。

PowerPoint はオブジェクトをアイコンとして表示したり、内容のプレビューを表示したりできます。オブジェクトをダブルクリックすると、関連アプリケーションが利用可能な場合に編集モードが起動します。[Aspose.Slides for Node.js via Java](https://products.aspose.com/slides/nodejs-java/) は、埋め込みオブジェクトとリンクオブジェクトの両方を [OleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/) として表現します。

## **スライドへのOLEオブジェクトフレームの追加**

チャートを含むExcel ワークブックを埋め込むには、ワークブックのバイト配列と `xlsx` 拡張子を [OleEmbeddedDataInfo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/) に渡します。拡張子はファイルタイプを識別し、PowerPoint が該当するアプリケーションを選択できるようにします。この例では、[addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) を使用してワークブックを最初のスライドに配置し、フレームのサイズをスライド全体に合わせています。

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

### **リンクされたOLEオブジェクトフレームの追加**

リンクされたバージョンの [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) は OLE クラス識別子とソースファイルへのパスを受け取ります。ここでは `Excel.Sheet.12` が Excel ワークブックを示します。この例では、最初のスライドの上端と左端からそれぞれ 20 ポイント離れた位置に、200 × 150 ポイントのフレームを配置しています。PowerPoint が開くために、ワークブックは保存されたパスでアクセス可能である必要があります。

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

## **OLEオブジェクトフレームへのアクセス**

[getEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getEmbeddedData) を使用して、埋め込み OLE フレームに格納されたファイルを読み取ります。この例では、最初のスライドの最初のシェイプを調べ、埋め込みデータがある場合にファイル拡張子とバイト数を出力します。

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

### **リンクされたOLEオブジェクトフレームのプロパティへのアクセス**

リンクされたフレームの場合、[isObjectLink](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#isObjectLink) は true を返し、[getLinkPathLong](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getLinkPathLong) がソースファイルを特定します。この例では、最初のスライドの最初のシェイプに対して保存されたパスを出力します。PPT プレゼンテーションは相対パスも保存でき、例では [getLinkPathRelative](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getLinkPathRelative) で読み取り、利用可能な場合に出力します。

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

## **OLEオブジェクトデータの変更**

{{% alert color="info" title="Note" %}}
この例では、埋め込みワークブックの編集に [Aspose.Cells for Java](https://docs.aspose.com/cells/java/) を使用します。Aspose.Cells の JAR を作業ディレクトリに `aspose-cells.jar` として配置し、例が Aspose.Slides をロードする前にクラスパスに追加できるようにします。
{{% /alert %}}

この例は、最初のスライドの最初のシェイプに埋め込まれた XLSX ワークブックがあることを前提としています。メモリ上でワークブックを開き、最初のワークシートのセル E1:E4 にラベルと 3 つの値を書き込み、XLSX 形式でメモリに戻して保存します。[setEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setEmbeddedData) はフレームに保存されたデータを置き換えるため、埋め込みワークブックを開いたときに編集されたセルが利用可能になります。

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

## **スライドへの他のファイルタイプの埋め込み**

HTML 文書、PDF、ZIP アーカイブも埋め込むことができます。この例では、[addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) を使用して、最初のスライド上に HTML 文書と ZIP アーカイブを別々のフレームに配置します。[setObjectIcon](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setObjectIcon) を `true` で呼び出すと、各ファイルがアイコンとして表示され、読者はダブルクリックして関連アプリケーションで開くことができます。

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

## **埋め込みオブジェクトのファイルタイプ設定**

[OleEmbeddedDataInfo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/) の拡張子は、提供されたバイト列の形式を示します。最初のスライドの最初のシェイプに既に拡張子が誤った ZIP アーカイブが含まれている場合は、[setEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setEmbeddedData) を使用してタイプを修正します。この例では現在の拡張子を出力し、同じアーカイブバイトを `zip` 拡張子で保存します。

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

## **埋め込みオブジェクトのアイコン画像とタイトルの設定**

埋め込みオブジェクトのアイコンをカスタマイズするには、[getSubstitutePictureFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat) が返すピクチャーフォーマットを通じてプレゼンテーションの画像コレクションから画像を割り当て、[setSubstitutePictureTitle](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle) でキャプションを設定します。この例では、最初のスライドの最初のシェイプに PNG 画像を使用し、[setObjectIcon](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setObjectIcon) を `true` で呼び出してアイコンとキャプションを表示しています。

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

## **OLEオブジェクトフレームのサイズ変更と再配置を防止する**

PowerPoint はリンクされたオブジェクトのプレビューを更新すると、フレームが移動したりサイズが変わったりすることがあります。[setUpdateAutomatic](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) を `false` で呼び出すと、そのリンクの手動更新を要求できます。この例では、リンクされた OLE フレームである場合に、最初のスライドの最初のシェイプにこの設定を適用しています。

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

## **埋め込みファイルの抽出**

[getEmbeddedFileData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) を読み取り、元のバイト列を抽出し、[getEmbeddedFileExtension](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) で出力ファイル名を決定します。この例では、最初のスライドのトップレベルシェイプを走査し、リンクされたオブジェクトを除外して、各埋め込みファイルを現在のディレクトリに書き出します。シェイプインデックスは同じ拡張子のファイルを区別します。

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

## **埋め込みおよびリンクされたOLEオブジェクトの一覧**

[getObjectProgId](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getObjectProgId) メソッドは、アプリケーションに関連付けられた OLE オブジェクトのタイプを特定します。たとえば `Word.Document.12` は Word 文書を示します。埋め込みファイルの拡張子は別の値です。ProgID だけでは保存データの形式や有効性は確認できません。

この例では `sample.pptx` のすべてのスライドを走査し、[GroupShape.getShapes](https://reference.aspose.com/slides/nodejs-java/aspose.slides/groupshape/#getShapes) を使ってネストされたグループへ入っていきます。各 [OleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/) について、スライド番号、[shape name](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getName)、[isObjectLink](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#isObjectLink)、元の ProgID を出力します。未知の ProgID はそのまま表示され、空の ProgID は最後の列が空白のままです。この例はメタデータのみを読み取り、OLE コンテンツの抽出、開封、またはアクティベーションは行いません。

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

## **よくある質問**

**OLEオブジェクトをPDFまたは画像にエクスポートすると何が表示されますか？**

エクスポートでは、スライド上に表示されているアイコンまたはプレビュー画像が表示されます。表示を制御するには、エクスポート前にカスタムプレビューを設定します。埋め込みファイルを PDF の添付ファイルとして含めるには、[PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/pdfoptions/#setIncludeOleData) を `true` で呼び出します。このオプションはデフォルトで無効です。詳細は [Preserve Embedded OLE Files as PDF Attachments](/slides/ja/nodejs-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments) を参照してください。

**PowerPoint で OLE フレームが誤って変更されるのを防ぐにはどうすればよいですか？**

フレームの移動やサイズ変更などの操作を制限するには、[shape-level locks](/slides/ja/nodejs-java/applying-protection-to-presentation/) を適用します。

**プレゼンテーションを開くとリンクされた Excel オブジェクトが移動またはサイズ変更するのはなぜですか？**

PowerPoint はリンクされたワークシートの範囲サイズを使用してプレビューを更新することがあるため、フレームが移動したりサイズが変わったりします。サイズを一定に保つには、フレームを範囲に合わせるか、範囲を固定フレームにスケーリングし、対応するプレビューを提供してください。[Working Solution for Worksheet Resizing](/slides/ja/nodejs-java/working-solution-for-worksheet-resizing/) を参照してください。

**PPTX プレゼンテーションはリンクされた OLE オブジェクトの相対パスを保存できますか？**

相対パスは古い PPT 形式でのみ利用可能です。PPTX では、受信者がアクセスできるフルパスを使用するか、ファイルをプレゼンテーションに埋め込んでください。