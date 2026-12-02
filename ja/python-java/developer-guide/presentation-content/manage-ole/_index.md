---
title: Python でプレゼンテーションの OLE オブジェクトを管理
linktitle: OLE の管理
type: docs
weight: 40
url: /ja/python-java/manage-ole/
keywords:
- OLE オブジェクト
- オブジェクトリンク & 埋め込み
- OLE を追加
- OLE を埋め込む
- オブジェクトを追加
- オブジェクトを埋め込む
- ファイルを追加
- ファイルを埋め込む
- リンクされたオブジェクト
- リンクされたファイル
- OLE を変更
- OLE アイコン
- OLE タイトル
- OLE を抽出
- オブジェクトを抽出
- ファイルを抽出
- PowerPoint
- プレゼンテーション
- Python
- Java
- Aspose.Slides
description: "Aspose.Slides for Python via Java を使用して、ファイルの埋め込み、Excel ワークブックのリンク、OLE プレビューの更新、PowerPoint プレゼンテーションから埋め込みファイルの抽出を行います。"
---
## **概要**

Object Linking and Embedding (OLE) は、PowerPoint スライドに別のアプリケーションで作成されたオブジェクト（たとえば Excel ワークブックのチャート）を含めることを可能にします。埋め込みオブジェクトはデータをプレゼンテーションに保存します。リンクされたオブジェクトは外部ファイルを参照します。

PowerPoint はオブジェクトをアイコンとして表示したり、内容のプレビューを表示したりできます。オブジェクトをダブルクリックすると、関連アプリケーションが利用可能な場合に編集用にアクティブ化されます。[Aspose.Slides for Python via Java](https://products.aspose.com/slides/python-java/) は、埋め込みオブジェクトとリンクオブジェクトの両方を [OleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/) として表します。

## **スライドへの OLE オブジェクト フレームの追加**

チャートを含む Excel ワークブックを埋め込むには、ワークブックのバイト配列と `xlsx` 拡張子を [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/) に渡します。拡張子はファイルタイプを識別し、PowerPoint が関連アプリケーションを選択できるようにします。この例では、[addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame) がワークブックを最初のスライドに配置し、フレームのサイズをスライド全体に合わせます。

```python
from pathlib import Path

import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleEmbeddedDataInfo, Presentation, SaveFormat

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)
    slide_size = presentation.getSlideSize().getSize()

    file_data = Path("book.xlsx").read_bytes()
    file_data = jpype.JArray(jpype.JByte)(file_data)
    data_info = OleEmbeddedDataInfo(file_data, "xlsx")
    frame_width = jpype.JFloat(slide_size.getWidth())
    frame_height = jpype.JFloat(slide_size.getHeight())
    slide.getShapes().addOleObjectFrame(0, 0, frame_width, frame_height, data_info)

    presentation.save("output.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

### **リンクされた OLE オブジェクト フレームの追加**

リンクされたオーバーロードの [addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame) は OLE クラス識別子とソースファイルへのパスを受け取ります。ここで `Excel.Sheet.12` は Excel ワークブックを識別します。この例では、最初のスライドの上端と左端からそれぞれ 20 ポイント離れた位置に、200 × 150 ポイントのフレームを配置します。PowerPoint が開くために、ワークブックは保存されたパスでアクセス可能な状態である必要があります。

```python
from pathlib import Path

import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    workbook_path = str(Path("book.xlsx").resolve())
    slide.getShapes().addOleObjectFrame(20, 20, 200, 150, "Excel.Sheet.12", workbook_path)

    presentation.save("output.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **OLE オブジェクト フレームへのアクセス**

[getEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getEmbeddedData) を使用して、埋め込み OLE フレームに保存されているファイルを読み取ります。この例は最初のスライドの最初のシェイプを調べ、埋め込みデータが利用可能な場合にファイル拡張子とバイト数を出力します。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleObjectFrame, Presentation


def describe_embedded_file(presentation):
    shapes = presentation.getSlides().get_Item(0).getShapes()
    frame = shapes.get_Item(0) if shapes.size() else None

    if not isinstance(frame, OleObjectFrame) or frame.isObjectLink():
        print("The first shape is not an embedded OLE object.")
        return

    data = frame.getEmbeddedData()
    file_data = data.getEmbeddedFileData() if data is not None else None
    if file_data is None or len(file_data) == 0:
        print("The frame contains no embedded file data.")
        return

    print(f"Embedded file extension: {data.getEmbeddedFileExtension()}, size: {len(file_data)} bytes.")


presentation = Presentation("sample.pptx")
try:
    describe_embedded_file(presentation)
finally:
    presentation.dispose()
```

### **リンクされた OLE オブジェクト フレームのプロパティへのアクセス**

リンクされたフレームの場合、[isObjectLink](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#isObjectLink) は true を返し、[getLinkPathLong](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getLinkPathLong) がソースファイルを識別します。この例は最初のスライドの最初のシェイプに対して保存されたパスを出力します。PPT プレゼンテーションは相対パスも保存でき、例では [getLinkPathRelative](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getLinkPathRelative) を使用して読み取り、利用可能な場合に出力します。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleObjectFrame, Presentation


def print_link_paths(presentation):
    shapes = presentation.getSlides().get_Item(0).getShapes()
    frame = shapes.get_Item(0) if shapes.size() else None

    if not isinstance(frame, OleObjectFrame) or not frame.isObjectLink():
        print("The first shape is not a linked OLE object.")
        return

    print(f"Linked file: {frame.getLinkPathLong()}")
    relative_path = frame.getLinkPathRelative()
    if relative_path:
        print(f"Relative path: {relative_path}")


presentation = Presentation("sample.ppt")
try:
    print_link_paths(presentation)
finally:
    presentation.dispose()
```

## **OLE オブジェクト データの変更**

{{% alert color="info" title="Note" %}}
この例では、埋め込みワークブックを編集するために [Aspose.Cells for Python via Java](https://docs.aspose.com/cells/python-java/) を使用します。
{{% /alert %}}

この例は、最初のスライドの最初のシェイプに埋め込まれた XLSX ワークブックがあることを前提としています。メモリ上でワークブックを開き、1 番目のワークシートのセル E1:E4 にラベルと 3 つの値を書き込み、XLSX 形式でメモリに戻して保存します。[setEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setEmbeddedData) はフレームに保存されたデータを置き換えるため、埋め込みワークブックを開く際に編集されたセルが利用可能になります。

```python
import jpype
import asposeslides
import asposecells

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleEmbeddedDataInfo, OleObjectFrame, Presentation, SaveFormat
from asposecells.api import Workbook
from asposecells.api import SaveFormat as CellsSaveFormat
from java.io import ByteArrayInputStream, ByteArrayOutputStream


def update_workbook(presentation):
    shapes = presentation.getSlides().get_Item(0).getShapes()
    frame = shapes.get_Item(0) if shapes.size() else None

    if not isinstance(frame, OleObjectFrame) or frame.isObjectLink():
        print("The first shape is not an embedded OLE object.")
        return

    data = frame.getEmbeddedData()
    file_data = data.getEmbeddedFileData() if data is not None else None
    if file_data is None or len(file_data) == 0:
        print("The frame contains no embedded file data.")
        return

    extension = data.getEmbeddedFileExtension()
    if str(extension).lower() not in ("xlsx", ".xlsx"):
        print("The embedded file is not an XLSX workbook.")
        return

    input_stream = ByteArrayInputStream(file_data)
    workbook = Workbook(input_stream)
    try:
        cells = workbook.getWorksheets().get(0).getCells()
        cells.get("E1").putValue("E")
        cells.get("E2").putValue(jpype.JInt(12))
        cells.get("E3").putValue(jpype.JInt(14))
        cells.get("E4").putValue(jpype.JInt(15))

        output_stream = ByteArrayOutputStream()
        workbook.save(output_stream, CellsSaveFormat.XLSX)
        updated_bytes = output_stream.toByteArray()
        updated_data = OleEmbeddedDataInfo(updated_bytes, "xlsx")
        frame.setEmbeddedData(updated_data)
    finally:
        workbook.dispose()

    presentation.save("output.pptx", SaveFormat.Pptx)


presentation = Presentation("sample.pptx")
try:
    update_workbook(presentation)
finally:
    presentation.dispose()
```

## **スライドへの他のファイルタイプの埋め込み**

HTML ドキュメント、PDF、ZIP アーカイブも埋め込むことができます。この例では、[addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame) を使用して、HTML ドキュメントと ZIP アーカイブを最初のスライドの別々のフレームに配置します。`True` を指定して [setObjectIcon](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setObjectIcon) を呼び出すと、各ファイルがアイコンとして表示され、読者はダブルクリックして関連アプリケーションで開くことができます。

```python
from pathlib import Path

import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleEmbeddedDataInfo, Presentation, SaveFormat

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    html_data = Path("sample.html").read_bytes()
    html_data = jpype.JArray(jpype.JByte)(html_data)
    html_data_info = OleEmbeddedDataInfo(html_data, "html")
    html_frame = slide.getShapes().addOleObjectFrame(150, 120, 50, 50, html_data_info)
    html_frame.setObjectIcon(True)

    zip_data = Path("sample.zip").read_bytes()
    zip_data = jpype.JArray(jpype.JByte)(zip_data)
    zip_data_info = OleEmbeddedDataInfo(zip_data, "zip")
    zip_frame = slide.getShapes().addOleObjectFrame(150, 220, 50, 50, zip_data_info)
    zip_frame.setObjectIcon(True)

    presentation.save("output.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **埋め込みオブジェクトのファイルタイプの設定**

[OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/) の拡張子は、提供されたバイトの形式を示します。最初のスライドの最初のシェイプがすでに拡張子が誤っている ZIP アーカイブを含んでいる場合、[setEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setEmbeddedData) を使用してタイプを修正します。この例は現在の拡張子を出力し、同じアーカイブバイトを `zip` 拡張子で保存します。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleEmbeddedDataInfo, OleObjectFrame, Presentation, SaveFormat


def correct_archive_extension(presentation):
    shapes = presentation.getSlides().get_Item(0).getShapes()
    frame = shapes.get_Item(0) if shapes.size() else None

    if not isinstance(frame, OleObjectFrame) or frame.isObjectLink():
        print("The first shape is not an embedded OLE object.")
        return

    data = frame.getEmbeddedData()
    file_data = data.getEmbeddedFileData() if data is not None else None
    if file_data is None or len(file_data) == 0:
        print("The frame contains no embedded file data.")
        return

    print(f"Current embedded file extension: {data.getEmbeddedFileExtension()}")
    archive_data = OleEmbeddedDataInfo(file_data, "zip")
    frame.setEmbeddedData(archive_data)

    presentation.save("output.pptx", SaveFormat.Pptx)


presentation = Presentation("sample.pptx")
try:
    correct_archive_extension(presentation)
finally:
    presentation.dispose()
```

## **埋め込みオブジェクトのアイコン画像とタイトルの設定**

埋め込みオブジェクトのアイコンをカスタマイズするには、[getSubstitutePictureFormat](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat) が返すピクチャ フォーマットを通じてプレゼンテーションの画像コレクションから画像を割り当て、[setSubstitutePictureTitle](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle) でキャプションを設定します。この例では、最初のスライドの最初のシェイプに PNG 画像を使用し、`True` を指定して [setObjectIcon](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setObjectIcon) を呼び出し、アイコンとキャプションを表示します。

```python
from pathlib import Path

import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleObjectFrame, Presentation, SaveFormat


def set_workbook_icon(presentation):
    shapes = presentation.getSlides().get_Item(0).getShapes()
    frame = shapes.get_Item(0) if shapes.size() else None

    if not isinstance(frame, OleObjectFrame) or frame.isObjectLink():
        print("The first shape is not an embedded OLE object.")
        return

    image_data = Path("image.png").read_bytes()
    image_bytes = jpype.JArray(jpype.JByte)(image_data)
    icon_image = presentation.getImages().addImage(image_bytes)
    frame.setObjectIcon(True)
    frame.getSubstitutePictureFormat().getPicture().setImage(icon_image)
    frame.setSubstitutePictureTitle("Embedded workbook")

    presentation.save("output.pptx", SaveFormat.Pptx)


presentation = Presentation("sample.pptx")
try:
    set_workbook_icon(presentation)
finally:
    presentation.dispose()
```

## **OLE オブジェクト フレームのサイズ変更と再配置を防止する**

PowerPoint がリンクされたオブジェクトのプレビューを更新すると、フレームが移動したりサイズが変わったりすることがあります。`False` を指定して [setUpdateAutomatic](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) を呼び出すと、そのリンクの手動更新を要求できます。この例では、リンクされた OLE フレームである場合に、最初のスライドの最初のシェイプにこの設定を適用します。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleObjectFrame, Presentation, SaveFormat


def set_manual_updates(presentation):
    shapes = presentation.getSlides().get_Item(0).getShapes()
    frame = shapes.get_Item(0) if shapes.size() else None

    if not isinstance(frame, OleObjectFrame) or not frame.isObjectLink():
        print("The first shape is not a linked OLE object.")
        return

    frame.setUpdateAutomatic(False)

    presentation.save("output.pptx", SaveFormat.Pptx)


presentation = Presentation("sample.pptx")
try:
    set_manual_updates(presentation)
finally:
    presentation.dispose()
```

## **埋め込みファイルの抽出**

[getEmbeddedFileData](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) を読み取って元のバイトを抽出し、[getEmbeddedFileExtension](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) で出力ファイル名を決定します。この例は最初のスライドのトップレベルシェイプを走査し、リンクオブジェクトを除外して、各埋め込みファイルをカレントディレクトリに書き出します。シェイプインデックスは同じ拡張子のファイルを区別します。

```python
from pathlib import Path

import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleObjectFrame, Presentation

presentation = Presentation("sample.pptx")
try:
    shapes = presentation.getSlides().get_Item(0).getShapes()

    extracted = 0
    for index in range(shapes.size()):
        frame = shapes.get_Item(index)
        if not isinstance(frame, OleObjectFrame) or frame.isObjectLink():
            continue

        data = frame.getEmbeddedData()
        file_data = data.getEmbeddedFileData() if data is not None else None
        if file_data is None or len(file_data) == 0:
            print(f"Shape {index} contains no embedded file data.")
            continue

        extension = data.getEmbeddedFileExtension()
        suffix = str(extension or "").lstrip(".")
        file_name = f"OLE_object_{index}" + (f".{suffix}" if suffix else "")
        Path(file_name).write_bytes(bytes(file_data))
        extracted += 1

    print(f"Extracted {extracted} embedded files.")
finally:
    presentation.dispose()
```

## **埋め込みおよびリンク OLE オブジェクトの一覧**

[getObjectProgId](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getObjectProgId) メソッドは、アプリケーションに関連付けられた OLE オブジェクトのタイプを識別します。たとえば、`Word.Document.12` は Word 文書を示します。埋め込みファイルの拡張子は別の値です。ProgID だけでは、保存されたデータの形式や有効性を確認できません。

この例は `sample.pptx` のすべてのスライドを走査し、[GroupShape.getShapes](https://reference.aspose.com/slides/python-java/aspose.slides/groupshape/#getShapes) を使用して入れ子になったグループへ進みます。各 [OleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/) について、スライド番号、[shape name](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getName)、[isObjectLink](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#isObjectLink) および元の ProgID を出力します。未知の ProgID はそのまま表示されます。空の ProgID は最終列が空白のままです。この例はメタデータのみを読み取り、OLE コンテンツの抽出、開く、またはアクティブ化は行いません。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import GroupShape, OleObjectFrame, Presentation


def report_objects(shapes, slide_number):
    for shape in shapes:
        if isinstance(shape, OleObjectFrame):
            prog_id = shape.getObjectProgId()
            print(f"{slide_number} | {shape.getName()} | {shape.isObjectLink()} | {prog_id or ''}")
        elif isinstance(shape, GroupShape):
            report_objects(shape.getShapes(), slide_number)


presentation = Presentation("sample.pptx")
try:
    print("Slide | Shape | IsObjectLink | ObjectProgId")
    for slide in presentation.getSlides():
        report_objects(slide.getShapes(), slide.getSlideNumber())
finally:
    presentation.dispose()
```

## **FAQ**

**PDF または画像に OLE オブジェクトをエクスポートしたときに何が表示されますか？**

エクスポートでは、スライド上に表示されているアイコンまたはプレビュー画像が表示されます。外観を制御するには、エクスポート前にカスタムプレビューを設定します。埋め込みファイルを PDF の添付ファイルとして含めるには、[PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/python-java/aspose.slides/pdfoptions/#setIncludeOleData) を `True` で呼び出します。このオプションはデフォルトで無効です。詳しくは [埋め込み OLE ファイルを PDF 添付として保持](/slides/ja/python-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments) を参照してください。

**PowerPoint で OLE フレームの誤操作による変更を防ぐにはどうすればよいですか？**

[シェイプレベル ロック](/slides/ja/python-java/applying-protection-to-presentation/) を適用して、フレームの移動やサイズ変更などの操作を制限します。

**プレゼンテーションを開くとリンクされた Excel オブジェクトが移動したりサイズが変わったりするのはなぜですか？**

PowerPoint は、リンクされたワークシートの範囲サイズを使用してプレビューを更新することがあります。サイズを一定に保つには、フレームを範囲に合わせるか、範囲を固定フレームにスケーリングし、対応するプレビューを提供します。[ワークシートのサイズ変更に対する実用的な解決策](/slides/ja/python-java/working-solution-for-worksheet-resizing/) を参照してください。

**PPTX プレゼンテーションはリンクされた OLE オブジェクトの相対パスを保存できますか？**

相対パスは旧来の PPT 形式でのみ利用可能です。PPTX では、受信者がアクセスできるフルパスを使用するか、ファイルをプレゼンテーションに埋め込んでください。