---
title: Format and Arrange Mathematical Expressions in PowerPoint in .NET
linktitle: Formatting and Layout
type: docs
weight: 20
url: /net/math-formatting-and-layout/
keywords:
- math formatting
- equation layout
- border box
- math phantom
- grouping character
- overbar
- underbar
- symbol font
- PowerPoint
- PPTX
- .NET
- C#
- Aspose.Slides
description: "Use Aspose.Slides for .NET to format PowerPoint equations in C#. Add borders, bars, and braces, control spacing with phantoms, and change math fonts."
---

## **Overview**

In a PowerPoint equation, the order in which you build and format an expression determines which terms a bar or brace covers. For example, to [place a bar under](#apply-an-underbar-to-an-expression) the entire sum `F + 1/y`, join the terms first. To place the bar under only `F`, apply the bar before adding the fraction.

With Aspose.Slides for .NET, you can [group terms with a brace](#group-terms) and add a label, or [draw a diagonal line through a fraction](#add-a-border-box) to show cancellation. To hide a term while keeping the surrounding symbols in place, use a [phantom element](#control-visibility-and-layout-with-phantom-elements) that reserves the space the term occupies.

Text formatting can also apply at different levels. You can [choose a symbol font](#use-a-symbol-font-in-an-equation) for a single arrow or [resize text throughout an existing equation](#format-text-in-an-existing-equation), including text inside fractions, subscripts, and radicals.

## **Add a Border Box**

Call [ToBorderBox](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/toborderbox/) on a fraction to frame the entire expression. The returned [IMathBorderBox](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathborderbox/) shows all four sides by default. Use [HideTop](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathborderbox/hidetop/), [HideBottom](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathborderbox/hidebottom/), [HideLeft](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathborderbox/hideleft/), and [HideRight](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathborderbox/hideright/) to remove individual sides.

The example places six copies of the same fraction on one slide. To show cancellation, hide all four sides and set [StrikethroughBottomLeftToTopRight](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathborderbox/strikethroughbottomlefttotopright/) for a rising diagonal (↗) or [StrikethroughTopLeftToBottomRight](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathborderbox/strikethroughtoplefttobottomright/) for a falling diagonal (↘). You can also use [StrikethroughHorizontal](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathborderbox/strikethroughhorizontal/) or [StrikethroughVertical](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathborderbox/strikethroughvertical/) with any combination of visible sides.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.MathText;

using var presentation = new Presentation();
presentation.SlideSize.SetSize(540, 220, SlideSizeScaleType.DoNotScale);
var slide = presentation.Slides[0];

IMathBorderBox AddFraction(float x, float y, bool hideBorder = false)
{
    var fraction = new MathematicalText("x+1").Divide("y+2");
    var box = fraction.ToBorderBox();
    box.HideTop = box.HideBottom = box.HideLeft = box.HideRight = hideBorder;

    var shape = slide.Shapes.AddMathShape(x, y, 160, 90);
    var portion = (MathPortion)shape.TextFrame.Paragraphs[0].Portions[0];
    portion.PortionFormat.FontHeight = 28;
    portion.MathParagraph.Add(new MathBlock(box));
    return box;
}

AddFraction(10, 10);

var partial = AddFraction(190, 10);
partial.HideTop = true;
partial.HideRight = true;

AddFraction(370, 10, hideBorder: true).StrikethroughBottomLeftToTopRight = true;
AddFraction(10, 120, hideBorder: true).StrikethroughTopLeftToBottomRight = true;
AddFraction(190, 120, hideBorder: true).StrikethroughHorizontal = true;
AddFraction(370, 120).StrikethroughVertical = true;

presentation.Save("border-box.pptx", SaveFormat.Pptx);
```

![Six editable fractions in PowerPoint. Top row: full border, bottom and left sides, rising diagonal. Bottom row: falling diagonal, horizontal strike, vertical strike with a full border.](border-box-fractions.png)

On this fraction, the horizontal strike overlaps the fraction bar. The vertical strike crosses both the numerator and the denominator while the surrounding border stays visible. These lines decorate the whole expression. Ordinary text strikethrough applies to characters in a text run. After reopening the presentation in PowerPoint, you can still edit the numerator and denominator independently.

## **Control Visibility and Layout with Phantom Elements**

Wrap an expression in [MathPhantom](https://reference.aspose.com/slides/net/aspose.slides.mathtext/mathphantom/) to control its visibility and the space it contributes to an equation independently. The [IMathPhantom](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathphantom/) properties control the following:

| Property | Effect |
| --- | --- |
| [Show](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathphantom/show/) | Set to `false` to hide the expression. Its dimensions still contribute to layout unless the corresponding properties below are `true`. |
| [ZeroWidth](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathphantom/zerowidth/) | Treat the expression's horizontal width as zero, allowing neighboring elements to move closer together. |
| [ZeroAsc](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathphantom/zeroasc/) | Treat its ascent, the height above the baseline, as zero. This can reduce the space reserved above neighboring elements. |
| [ZeroDesc](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathphantom/zerodesc/) | Treat its descent, the depth below the baseline, as zero. This can move a fraction bar or other content below the expression closer to its neighbors. |

The baseline is the reference line on which ordinary mathematical letters sit. Hiding content does not remove its dimensions, and treating a dimension as zero does not delete the expression. The underlying expression remains available through [Base](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathphantom/base/). Set [Show](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathphantom/show/) back to `true` to display it again; the dimension settings remain unchanged.

The example below creates five side-by-side variants: a visible fraction, a hidden fraction that reserves space, and three hidden fractions with one dimension treated as zero. Each variant uses the same surrounding expression and Cambria Math at 24 points. All equation shapes have the same top position, marked by the gray guide. Placing the phantom in the numerator of an outer fraction makes the vertical layout changes easier to see.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.MathText;

using var presentation = new Presentation();
presentation.SlideSize.SetSize(1000, 180, SlideSizeScaleType.DoNotScale);
var slide = presentation.Slides[0];

var labels = new[] { "Visible", "Hidden: reserves space", "Hidden: ZeroWidth", "Hidden: ZeroAsc", "Hidden: ZeroDesc" };

var guide = slide.Shapes.AddAutoShape(ShapeType.Line, 10, 60, 980, 0);
guide.LineFormat.FillFormat.FillType = FillType.Solid;
guide.LineFormat.FillFormat.SolidFillColor.Color = System.Drawing.Color.LightGray;

for (var i = 0; i < labels.Length; i++)
{
    var left = 10 + i * 200;

    var label = slide.Shapes.AddAutoShape(ShapeType.Rectangle, left, 10, 190, 30);
    label.FillFormat.FillType = FillType.NoFill;
    label.LineFormat.FillFormat.FillType = FillType.NoFill;
    label.TextFrame.Text = labels[i];

    var labelFormat = label.TextFrame.Paragraphs[0].Portions[0].PortionFormat;
    labelFormat.FontHeight = 14;
    labelFormat.FillFormat.FillType = FillType.Solid;
    labelFormat.FillFormat.SolidFillColor.Color = System.Drawing.Color.Black;

    var fraction = new MathFraction(CreateText("a+b"), CreateText("c+d"));
    var phantom = new MathPhantom(fraction);
    phantom.Show = i == 0;
    phantom.ZeroWidth = i == 2;
    phantom.ZeroAsc = i == 3;
    phantom.ZeroDesc = i == 4;

    var numerator = new MathBlock(CreateText("x+")).Join(phantom).Join(CreateText("+y"));
    var equation = new MathFraction(numerator, CreateText("z"));

    var shape = slide.Shapes.AddMathShape(left, 60, 190, 100);
    shape.TextFrame.TextFrameFormat.AnchoringType = TextAnchorType.Top;

    var mathParagraph = ((IMathPortion)shape.TextFrame.Paragraphs[0].Portions[0]).MathParagraph;
    mathParagraph.Add(new MathBlock(equation));
}

presentation.Save("math-phantom.pptx", SaveFormat.Pptx);

MathematicalText CreateText(string value)
{
    var text = new MathematicalText(value);
    text.Format.FontHeight = 24;
    text.Format.LatinFont = new FontData("Cambria Math");
    return text;
}
```

![Five equations in PowerPoint comparing a visible fraction, a hidden fraction that reserves space, and hidden fractions with ZeroWidth, ZeroAsc, or ZeroDesc enabled](math-phantom.png)


## **Group Terms**

Use [Group](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/group/) to place a grouping character above or below an expression. Add a limit to label the grouped terms.

![The expression x plus y grouped with the label any text below it](powerpoint-math-equations_15.png)

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.MathText;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var mathShape = slide.Shapes.AddMathShape(20, 20, 700, 120);
var mathParagraph = ((MathPortion)mathShape.TextFrame.Paragraphs[0].Portions[0]).MathParagraph;

var grouped = new MathematicalText("x + y")
    .Group('\u23DF', MathTopBotPositions.Bottom, MathTopBotPositions.Top)
    .SetLowerLimit("any text");

mathParagraph.Add(new MathBlock(grouped));

presentation.Save("grouped-terms.pptx", SaveFormat.Pptx);
```

### **Control Baseline Alignment**

Use [Position](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathgroupingcharacter/position/) to place the grouping character above or below the expression. Use [VerticalJustification](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathgroupingcharacter/verticaljustification/) to align the top or bottom part of the group with the baseline of the surrounding math text.

The following example places the same underbrace (U+23DF) below `x+y` in both equations. Compare the position of `x+y` relative to `a=` and `+b` as the last argument to [Group](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/group/) changes.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.MathText;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

void AddEquation(float x, MathTopBotPositions justification)
{
    var group = new MathematicalText("x+y").Group('\u23DF', MathTopBotPositions.Bottom, justification);
    var equation = new MathematicalText("a=").Join(group).Join("+b");

    var shape = slide.Shapes.AddMathShape(x, 100, 300, 100);
    var portion = (IMathPortion)shape.TextFrame.Paragraphs[0].Portions[0];
    portion.MathParagraph.Add(equation);
}

AddEquation(40, MathTopBotPositions.Top);
AddEquation(380, MathTopBotPositions.Bottom);

presentation.Save("GroupingCharacter.pptx", SaveFormat.Pptx);
```

PowerPoint displays the two equations side by side.

| VerticalJustification = Top | VerticalJustification = Bottom |
|:---:|:---:|
| ![The expression x+y shares the baseline of the surrounding text.](grouping-character-top.png) | ![The expression x+y sits above the baseline of the surrounding text.](grouping-character-bottom.png) |

- **Top** aligns `x+y` with the surrounding text. The underbrace extends below the baseline.
- **Bottom** raises `x+y` above the baseline. The underbrace now sits closer to the baseline of the surrounding text.

These settings affect only the grouped terms within the equation. They do not move the text within its frame. To add a label above or below the group, use [SetUpperLimit](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/setupperlimit/) or [SetLowerLimit](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/setlowerlimit/).

## **Format Math Elements**

You can place a bar above or below a single term or a whole expression. You can also format text within an equation, for example by choosing a symbol font for one character or changing the font size throughout the equation.

### **Apply an Overbar to an Expression**

Use formatting helpers only where they clarify the formula. For example, [Overbar](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/overbar/) places a bar above a math element.

![A math expression ABC with an overbar](powerpoint-math-equations_14.png)

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.MathText;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var mathShape = slide.Shapes.AddMathShape(20, 20, 700, 100);
var mathParagraph = ((MathPortion)mathShape.TextFrame.Paragraphs[0].Portions[0]).MathParagraph;

var overbar = new MathematicalText("ABC").Overbar();

mathParagraph.Add(new MathBlock(overbar));

presentation.Save("overbar.pptx", SaveFormat.Pptx);
```

### **Apply an Underbar to an Expression**

[Underbar](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/underbar/) places a bar beneath the element you call it on. To extend the bar across all of `F + 1/y`, create the fraction with [Divide](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/divide/), assemble the expression with [Join](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/join/), and then call Underbar on the completed block. To place the bar under just `F`, call Underbar on `F` before joining the remaining terms.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.MathText;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var sum = new MathematicalText("F").Join("+").Join(UnitFraction());
var wholeExpression = new MathBlock(sum.Underbar());
var firstOperandOnly = new MathematicalText("F").Underbar().Join("+").Join(UnitFraction());

AddEquation(80, wholeExpression);
AddEquation(380, firstOperandOnly);

presentation.Save("underbar-scope.pptx", SaveFormat.Pptx);

IMathFraction UnitFraction() => new MathematicalText("1").Divide("y");

void AddEquation(float x, IMathBlock block)
{
    var shape = slide.Shapes.AddMathShape(x, 100, 260, 100);
    var portion = (IMathPortion)shape.TextFrame.Paragraphs[0].Portions[0];
    portion.MathParagraph.Add(block);
}
```

![PowerPoint equations side by side, with a bar spanning the entire sum on the left and only F on the right](underbar-scope.png)

*Left: underbar on the whole expression. Right: underbar on F only.*

The bar is part of the equation structure. Text underline formatting applies to individual characters, and a manually drawn line is a separate slide shape.

### **Use a Symbol Font in an Equation**

To insert a Wingdings arrow between two operands, create a separate [MathematicalText](https://reference.aspose.com/slides/net/aspose.slides.mathtext/mathematicaltext/) element for the arrow. Set its [SymbolFont](https://reference.aspose.com/slides/net/aspose.slides/ibaseportionformat/symbolfont/) through [MathematicalText.Format](https://reference.aspose.com/slides/net/aspose.slides.mathtext/mathematicaltext/format/). This gives only the arrow the Wingdings font and preserves the formatting of both operands.

Choose the character code and symbol font together. Wingdings displays `U+F0E0` as a right arrow. Another font may display a different glyph at that code point or have no glyph for it.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.MathText;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddMathShape(20, 20, 240, 90);
var mathPortion = (IMathPortion)shape.TextFrame.Paragraphs[0].Portions[0];

var left = new MathematicalText("A");
var arrow = new MathematicalText("\uF0E0");
var right = new MathematicalText("B");
arrow.Format.SymbolFont = new FontData("Wingdings");

var block = new MathBlock();
block.Add(left);
block.Add(arrow);
block.Add(right);
mathPortion.MathParagraph.Add(block);

presentation.Save("symbol-font-arrow.pptx", SaveFormat.Pptx);
```

PowerPoint displays the saved equation as shown below. All three elements remain editable.

![Editable equation with a Wingdings right arrow between A and B](symbol-font-arrow.png)

[LoadOptions.DefaultSymbolFont](https://reference.aspose.com/slides/net/aspose.slides/loadoptions/defaultsymbolfont/) configures the default symbol font when loading a presentation. Assigning a symbol font to an individual element does not embed the font in the presentation. Wingdings must be available in the rendering environment.

### **Format Text in an Existing Equation**

To format text throughout an existing equation, traverse each math block's element tree. [IMathElement.GetChildren](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/getchildren/) returns only the immediate children, so call it recursively to reach text inside fractions, scripts, radicals, and other nested structures. Check the current element as well as its children to include the starting element when it is [MathematicalText](https://reference.aspose.com/slides/net/aspose.slides.mathtext/mathematicaltext/).

This example assumes that `input.pptx` contains an equation such as `z = xᵢ / ∛y`, with a fraction containing a subscript in its numerator and a radical in its denominator. Processing only the block's top-level elements would miss the text inside the fraction. The example finds mathematical portions in slide text frames, accesses their blocks through [IMathPortion.MathParagraph](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathportion/mathparagraph/), and sets [FontHeight](https://reference.aspose.com/slides/net/aspose.slides/baseportionformat/fontheight/) to 28 points through each text element's [Format](https://reference.aspose.com/slides/net/aspose.slides.mathtext/mathematicaltext/format/) property.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.MathText;

using var presentation = new Presentation("input.pptx");

foreach (var slide in presentation.Slides)
{
    foreach (var shape in slide.Shapes)
    {
        if (shape is not IAutoShape autoShape || autoShape.TextFrame == null)
            continue;

        foreach (var paragraph in autoShape.TextFrame.Paragraphs)
        {
            foreach (var portion in paragraph.Portions)
            {
                if (portion is IMathPortion mathPortion)
                {
                    foreach (var block in mathPortion.MathParagraph)
                        FormatMathText(block);
                }
            }
        }
    }
}

presentation.Save("formatted-equations.pptx", SaveFormat.Pptx);

void FormatMathText(IMathElement element)
{
    if (element is MathematicalText text)
        text.Format.FontHeight = 28;

    foreach (var child in element.GetChildren())
        FormatMathText(child);
}
```

The saved presentation contains the updated text formatting at every level of each processed equation, while preserving its text content and mathematical structure.

## **FAQ**

**How can I hide a term without moving the terms around it?**

[Use a phantom](#control-visibility-and-layout-with-phantom-elements) with visibility turned off and leave its width, ascent, and descent unchanged.

**How do I extend a bar under an entire sum?**

[Join the terms first](#apply-an-underbar-to-an-expression), then apply the underbar to the completed block.
