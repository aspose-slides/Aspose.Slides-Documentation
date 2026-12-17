---
title: Work with Mathematical Functions and Operators in PowerPoint in C++
linktitle: Functions and Operators
type: docs
weight: 10
url: /cpp/math-functions-and-operators/
keywords:
- math function
- trigonometric function
- limit
- n-ary operator
- summation
- integral
- compound operator
- PowerPoint
- PPTX
- C++
- Aspose.Slides
description: "Add functions, limits, sums, and integrals to PowerPoint equations in C++ with Aspose.Slides for C++. Control differential spacing and build compound operators."
---

## **Overview**

In a PowerPoint equation, the function name and its argument are separate parts of the expression. With Aspose.Slides for C++, you can build [a custom function](#add-functions-and-limits) such as `f(x + 1)` from the name `f` and the argument `x + 1`. For a [trigonometric function](#add-trigonometric-functions) such as `cos(2x)`, you can start with the argument and select cosine by name.

A [sum or integral](#add-n-ary-operators-and-integrals) groups an operator with the expression it applies to and any lower and upper limits. For example, in a sum from `k = 0` to `n`, both limits belong to the summation sign. In an integral, you can also [mark `dx` as a differential](#mark-a-differential-in-an-integral) to adjust the space between the integrand and `dx`.

When several characters represent one operator, as in `a == b`, you can [combine them into a compound operator](#create-a-compound-operator) so PowerPoint treats the two equals signs as a unit.

## **Add Functions and Limits**

Use [AsArgumentOfFunction](https://reference.aspose.com/slides/cpp/aspose.slides.mathtext/imathelement/asargumentoffunction/) or [Function](https://reference.aspose.com/slides/cpp/aspose.slides.mathtext/imathelement/function/) for functions such as `sin(x)`, `log(x)`, or custom function names. For limits, put `lim` in a [MathLimit](https://reference.aspose.com/slides/cpp/aspose.slides.mathtext/mathlimit/) or use [SetLowerLimit](https://reference.aspose.com/slides/cpp/aspose.slides.mathtext/imathelement/setlowerlimit/).

![The limit of x as x approaches infinity](powerpoint-math-equations_8.png)

```cpp
#include <DOM/IAutoShape.h>
#include <DOM/IParagraph.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ITextFrame.h>
#include <DOM/MathText/IMathLimit.h>
#include <DOM/MathText/IMathParagraph.h>
#include <DOM/MathText/MathBlock.h>
#include <DOM/MathText/MathPortion.h>
#include <DOM/MathText/MathematicalText.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace Aspose::Slides::MathText;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto mathShape = slide->get_Shapes()->AddMathShape(20.0f, 20.0f, 700.0f, 100.0f);
auto mathPortion = System::ExplicitCast<MathPortion>(mathShape->get_TextFrame()->get_Paragraph(0)->get_Portion(0));
auto mathParagraph = mathPortion->get_MathParagraph();

auto limit = System::MakeObject<MathematicalText>(u"lim")
        ->SetLowerLimit(u"x→∞")
        ->Function(u"x");

mathParagraph->Add(System::MakeObject<MathBlock>(limit));

presentation->Save(u"functions-and-limits.pptx", SaveFormat::Pptx);
presentation->Dispose();
```

For a custom function name, make the function name the current element and call [Function](https://reference.aspose.com/slides/cpp/aspose.slides.mathtext/imathelement/function/) with its argument:

```cpp
#include <DOM/MathText/MathematicalText.h>
using namespace Aspose::Slides::MathText;

auto customFunction = System::MakeObject<MathematicalText>(u"f")->Function(u"x + 1");
```

## **Add Trigonometric Functions**

Use [AsArgumentOfFunction](https://reference.aspose.com/slides/cpp/aspose.slides.mathtext/imathelement/asargumentoffunction/) when the argument is the current element and the function name is known.

![The trigonometric function cos applied to 2x](powerpoint-math-equations_6.png)

```cpp
#include <DOM/IAutoShape.h>
#include <DOM/IParagraph.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ITextFrame.h>
#include <DOM/MathText/IMathParagraph.h>
#include <DOM/MathText/MathBlock.h>
#include <DOM/MathText/MathFunctionsOfOneArgument.h>
#include <DOM/MathText/MathPortion.h>
#include <DOM/MathText/MathematicalText.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace Aspose::Slides::MathText;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto mathShape = slide->get_Shapes()->AddMathShape(20.0f, 20.0f, 700.0f, 100.0f);
auto mathPortion = System::ExplicitCast<MathPortion>(mathShape->get_TextFrame()->get_Paragraph(0)->get_Portion(0));
auto mathParagraph = mathPortion->get_MathParagraph();

auto cosine = System::MakeObject<MathematicalText>(u"2x")
        ->AsArgumentOfFunction(MathFunctionsOfOneArgument::Cos);

mathParagraph->Add(System::MakeObject<MathBlock>(cosine));

presentation->Save(u"trigonometric-function.pptx", SaveFormat::Pptx);
presentation->Dispose();
```

## **Add N-ary Operators and Integrals**

Use [Nary](https://reference.aspose.com/slides/cpp/aspose.slides.mathtext/imathelement/nary/) for summations, unions, intersections, and other large operators. Use [Integral](https://reference.aspose.com/slides/cpp/aspose.slides.mathtext/imathelement/integral/) for integrals. Both methods let you set lower and upper limits.

![A summation with lower and upper limits](powerpoint-math-equations_7.png)

```cpp
#include <DOM/IAutoShape.h>
#include <DOM/IParagraph.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ITextFrame.h>
#include <DOM/MathText/IMathParagraph.h>
#include <DOM/MathText/IMathSuperscriptElement.h>
#include <DOM/MathText/MathBlock.h>
#include <DOM/MathText/MathNaryOperatorTypes.h>
#include <DOM/MathText/MathPortion.h>
#include <DOM/MathText/MathematicalText.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace Aspose::Slides::MathText;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto mathShape = slide->get_Shapes()->AddMathShape(20.0f, 20.0f, 700.0f, 120.0f);
auto mathPortion = System::ExplicitCast<MathPortion>(mathShape->get_TextFrame()->get_Paragraph(0)->get_Portion(0));
auto mathParagraph = mathPortion->get_MathParagraph();

auto summationBase = System::MakeObject<MathematicalText>(u"x")
        ->SetSuperscript(u"k")
        ->Join(System::MakeObject<MathematicalText>(u"a")->SetSuperscript(u"n-k"));

auto summation = summationBase->Nary(MathNaryOperatorTypes::Summation, u"k=0", u"n");

mathParagraph->Add(System::MakeObject<MathBlock>(summation));

presentation->Save(u"nary-operators.pptx", SaveFormat::Pptx);
presentation->Dispose();
```

N-ary operators are for large operators with optional limits. Simple operators such as `+`, `-`, and `=` are usually added as [MathematicalText](https://reference.aspose.com/slides/cpp/aspose.slides.mathtext/mathematicaltext/) and joined into the expression.

For an integral, use [Integral](https://reference.aspose.com/slides/cpp/aspose.slides.mathtext/imathelement/integral/):

```cpp
#include <DOM/MathText/IMathBlock.h>
#include <DOM/MathText/IMathBox.h>
#include <DOM/MathText/IMathElement.h>
#include <DOM/MathText/MathIntegralTypes.h>
#include <DOM/MathText/MathematicalText.h>

using namespace Aspose::Slides::MathText;

auto integralBase = System::MakeObject<MathematicalText>(u"x")->Join(System::MakeObject<MathematicalText>(u"dx")->ToBox());
auto integral = integralBase->Integral(MathIntegralTypes::Simple, u"0", u"1");
```

### **Mark a Differential in an Integral**

To mark `dx` as a differential, call [ToBox](https://reference.aspose.com/slides/cpp/aspose.slides.mathtext/imathelement/tobox/) on the [MathematicalText](https://reference.aspose.com/slides/cpp/aspose.slides.mathtext/mathematicaltext/) containing `dx`. Call [set_Differential](https://reference.aspose.com/slides/cpp/aspose.slides.mathtext/imathbox/set_differential/) on the resulting [IMathBox](https://reference.aspose.com/slides/cpp/aspose.slides.mathtext/imathbox/) with `true`. The default is `false`.

This property controls horizontal spacing in the equation. It does not calculate a derivative, evaluate an integral, or turn the text into a symbolic computation object.

The following example uses [Join](https://reference.aspose.com/slides/cpp/aspose.slides.mathtext/imathelement/join/) to append `dx` to the integrand `x` and [Integral](https://reference.aspose.com/slides/cpp/aspose.slides.mathtext/imathelement/integral/) to create two editable integrals side by side.

```cpp
#include <DOM/IAutoShape.h>
#include <DOM/IParagraph.h>
#include <DOM/IPortion.h>
#include <DOM/IPortionFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ITextFrame.h>
#include <DOM/MathText/IMathBlock.h>
#include <DOM/MathText/IMathBox.h>
#include <DOM/MathText/IMathParagraph.h>
#include <DOM/MathText/MathBlock.h>
#include <DOM/MathText/MathIntegralTypes.h>
#include <DOM/MathText/MathPortion.h>
#include <DOM/MathText/MathematicalText.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace Aspose::Slides::MathText;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

for (auto enabled : { false, true })
{
    auto dx = System::MakeObject<MathematicalText>(u"dx")->ToBox();
    dx->set_Differential(enabled);

    auto integrand = System::MakeObject<MathematicalText>(u"x")->Join(dx);
    auto integral = integrand->Integral(MathIntegralTypes::Simple);

    auto shape = slide->get_Shapes()->AddMathShape(enabled ? 360.0f : 60.0f, 50.0f, 300.0f, 100.0f);
    auto portion = System::ExplicitCast<MathPortion>(shape->get_TextFrame()->get_Paragraph(0)->get_Portion(0));
    portion->get_PortionFormat()->set_FontHeight(36);
    portion->get_MathParagraph()->Add(System::MakeObject<MathBlock>(integral));
}

presentation->Save(u"Differential.pptx", SaveFormat::Pptx);
presentation->Dispose();
```

The saved presentation retains both settings. In Microsoft PowerPoint, the integral on the right (`true`) has more space between `x` and `dx` than the one on the left (`false`).

![PowerPoint shows a wider gap before dx with Differential set to true on the right](integral-differential.png)

## **Create a Compound Operator**

To use `==` as a single operator between two operands, call [ToBox](https://reference.aspose.com/slides/cpp/aspose.slides.mathtext/imathelement/tobox/) on the [MathematicalText](https://reference.aspose.com/slides/cpp/aspose.slides.mathtext/mathematicaltext/) containing both equals signs. On the resulting [IMathBox](https://reference.aspose.com/slides/cpp/aspose.slides.mathtext/imathbox/), call [set_OperatorEmulator](https://reference.aspose.com/slides/cpp/aspose.slides.mathtext/imathbox/set_operatoremulator/) with `true` so the group acts as a mathematical operator. The default is `false`.

[set_NoBreak](https://reference.aspose.com/slides/cpp/aspose.slides.mathtext/imathbox/set_nobreak/) controls line breaks inside the box. The example explicitly sets it to its default value of `true` to keep the two equals signs together. The rest of the equation can still wrap.

```cpp
#include <DOM/IAutoShape.h>
#include <DOM/IParagraph.h>
#include <DOM/IPortion.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ITextFrame.h>
#include <DOM/MathText/IMathBlock.h>
#include <DOM/MathText/IMathBox.h>
#include <DOM/MathText/IMathParagraph.h>
#include <DOM/MathText/IMathPortion.h>
#include <DOM/MathText/MathematicalText.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace Aspose::Slides::MathText;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto shape = slide->get_Shapes()->AddMathShape(20.0f, 20.0f, 300.0f, 60.0f);
auto portion = System::ExplicitCast<IMathPortion>(shape->get_TextFrame()->get_Paragraph(0)->get_Portion(0));

auto compoundOperator = System::MakeObject<MathematicalText>(u"==")->ToBox();
compoundOperator->set_OperatorEmulator(true);
compoundOperator->set_NoBreak(true);

auto equation = System::MakeObject<MathematicalText>(u"a")->Join(compoundOperator)->Join(System::MakeObject<MathematicalText>(u"b"));
portion->get_MathParagraph()->Add(equation);

presentation->Save(u"compound-operator.pptx", SaveFormat::Pptx);
presentation->Dispose();
```

## **FAQ**

**Can I treat two equals signs as one operator?**

Yes. Put both signs in the same math box and [enable operator emulation](#create-a-compound-operator). This lets PowerPoint treat `==` as a single operator between two operands.

**Does marking a differential evaluate the integral?**

No. [Marking the differential](#mark-a-differential-in-an-integral) controls the spacing before it in PowerPoint.
