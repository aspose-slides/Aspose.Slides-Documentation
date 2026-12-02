---
title: C++でプレゼンテーションに線形シェイプを追加
linktitle: 線
type: docs
weight: 50
url: /ja/cpp/line/
keywords:
- 線
- 線を作成
- 線を追加
- 単純な線
- 線を構成
- 線をカスタマイズ
- 破線スタイル
- 矢じり
- PowerPoint
- プレゼンテーション
- C++
- Aspose.Slides
description: "Aspose.Slides for C++ を使用して、C++ で PowerPoint スライドに水平線と矢印を追加します。線の幅、破線パターン、色、矢じりをカスタマイズできます。"
---
## **概要**

Aspose.Slides for C++ を使用すると、PowerPoint スライド上に線を描画し、C++ で書式設定できます。以下の例では、同じ水平線を使用して、位置と長さの設定方法、および線幅と矢じりが外観をどのように変更するかを示します。

## **単純な線を作成する**

最初のスライドに線を描画するには、[AddAutoShape](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addautoshape/) と [ShapeType::Line](https://reference.aspose.com/slides/cpp/aspose.slides/shapetype/) を使用します。線は左端から 50pt、上端から 150pt の位置から開始します。幅 300pt、高さ 0 に設定すると、右方向に水平に伸びます。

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

## **矢印形状の線を作成する**

線の書式設定と端点の個別設定には [get_LineFormat](https://reference.aspose.com/slides/cpp/aspose.slides/shape/get_lineformat/) を使用します。この例では、左端に短い楕円があり、右端に長い三角形の矢じりが向いています。マルーン色の線幅は 10pt で、2 本の細いストライプの間に太いストライプがあり、破線・点線が繰り返されます。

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

## **矢じりの幅を比較する**

[set_Width](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_width/) は線の太さをポイントで設定します。各端では、矢じりのスタイルが形状を決定し、長さが線に沿ったサイズを、幅が線に対する横幅を設定します。[set_BeginArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_beginarrowheadwidth/) と [set_EndArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_endarrowheadwidth/) はそれぞれ、[LineArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/linearrowheadwidth/) から事前定義された相対サイズ（`Narrow`、`Medium`、`Wide`）を取得します。フォーマットしたい各端で表示可能な矢じりスタイルを選択します。`None` を使用すると、その端では幅設定は表示上の効果がありません。

この例では、長さが中程度の三角形の矢じりを持つ 6pt の線を 4 本描画します。矢じりの幅だけが変わります。最後の線は、狭い開始矢じりと広い終了矢じりを組み合わせています。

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

上から下へ、PowerPoint は2つの狭い矢じり、2つの中程度の矢じり、2つの広い矢じり、そして左側が狭く右側が広い矢じりを表示します。

![等しい太さで異なる開始と終了の矢じり幅を持つ4本の水平線](arrowhead-widths.png)

## **よくある質問**

**形状が移動したときに線を形状に固定するにはどうすればよいですか？**

[Connector](https://reference.aspose.com/slides/cpp/aspose.slides/connector/) と [attach its endpoints to the shapes](/slides/ja/cpp/connector/) を使用します。単純な線は形状が移動しても位置が保たれます。

**線がテーマ設定を継承した際に PowerPoint が表示する線の書式設定を取得するにはどうすればよいですか？**

[effective properties](/slides/ja/cpp/shape-effective-properties/) を確認します。[ILineFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformateffectivedata/) は解決された線幅設定を提供し、[ILineFillFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilinefillformateffectivedata/) は解決された塗りつぶし設定を提供します。

**ユーザーが線を移動またはサイズ変更できないようにすることはできますか？**

はい。[get_AutoShapeLock](https://reference.aspose.com/slides/cpp/aspose.slides/autoshape/get_autoshapelock/) を使用して、[lock movement, resizing, or both](/slides/ja/cpp/applying-protection-to-presentation/) を行います。