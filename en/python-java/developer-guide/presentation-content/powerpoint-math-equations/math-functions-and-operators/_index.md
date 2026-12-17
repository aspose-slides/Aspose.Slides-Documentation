---
title: Work with Mathematical Functions and Operators in PowerPoint in Python
linktitle: Functions and Operators
type: docs
weight: 10
url: /python-java/math-functions-and-operators/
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
- Python
- Java
- Aspose.Slides
description: "Add functions, limits, sums, and integrals to PowerPoint equations in Python with Aspose.Slides for Python via Java. Control differential spacing and build compound operators."
---

## **Overview**

In a PowerPoint equation, the function name and its argument are separate parts of the expression. With Aspose.Slides for Python via Java, you can build [a custom function](#add-functions-and-limits) such as `f(x + 1)` from the name `f` and the argument `x + 1`. For a [trigonometric function](#add-trigonometric-functions) such as `cos(2x)`, you can start with the argument and select cosine by name.

A [sum or integral](#add-n-ary-operators-and-integrals) groups an operator with the expression it applies to and any lower and upper limits. For example, in a sum from `k = 0` to `n`, both limits belong to the summation sign. In an integral, you can also [mark `dx` as a differential](#mark-a-differential-in-an-integral) to adjust the space between the integrand and `dx`.

When several characters represent one operator, as in `a == b`, you can [combine them into a compound operator](#create-a-compound-operator) so PowerPoint treats the two equals signs as a unit.

## **Add Functions and Limits**

Use [asArgumentOfFunction](https://reference.aspose.com/slides/python-java/aspose.slides/mathelementbase/#asArgumentOfFunction) or [function](https://reference.aspose.com/slides/python-java/aspose.slides/mathelementbase/#function) for functions such as `sin(x)`, `log(x)`, or custom function names. For limits, put `lim` in a [MathLimit](https://reference.aspose.com/slides/python-java/aspose.slides/mathlimit/) or use [setLowerLimit](https://reference.aspose.com/slides/python-java/aspose.slides/mathelementbase/#setLowerLimit).

![The limit of x as x approaches infinity](powerpoint-math-equations_8.png)

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import MathBlock, MathematicalText, Presentation, SaveFormat

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    math_shape = slide.getShapes().addMathShape(20, 20, 700, 100)
    math_paragraph = math_shape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0).getMathParagraph()

    limit = MathematicalText("lim").setLowerLimit("x\u2192\u221E").function("x")

    math_block = MathBlock(limit)
    math_paragraph.add(math_block)

    presentation.save("functions-and-limits.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

For a custom function name, make the function name the current element and call [function](https://reference.aspose.com/slides/python-java/aspose.slides/mathelementbase/#function) with its argument:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import MathematicalText

custom_function = MathematicalText("f").function("x + 1")
```

## **Add Trigonometric Functions**

Use [asArgumentOfFunction](https://reference.aspose.com/slides/python-java/aspose.slides/mathelementbase/#asArgumentOfFunction) when the argument is the current element and the function name is known.

![The trigonometric function cos applied to 2x](powerpoint-math-equations_6.png)

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import MathBlock, MathFunctionsOfOneArgument, MathematicalText, Presentation, SaveFormat

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    math_shape = slide.getShapes().addMathShape(20, 20, 700, 100)
    math_paragraph = math_shape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0).getMathParagraph()

    cosine = MathematicalText("2x").asArgumentOfFunction(MathFunctionsOfOneArgument.Cos)

    math_block = MathBlock(cosine)
    math_paragraph.add(math_block)

    presentation.save("trigonometric-function.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **Add N-ary Operators and Integrals**

Use [nary](https://reference.aspose.com/slides/python-java/aspose.slides/mathelementbase/#nary) for summations, unions, intersections, and other large operators. Use [integral](https://reference.aspose.com/slides/python-java/aspose.slides/mathelementbase/#integral) for integrals. Both methods let you set lower and upper limits.

![A summation with lower and upper limits](powerpoint-math-equations_7.png)

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import MathBlock, MathNaryOperatorTypes, MathematicalText, Presentation, SaveFormat

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    math_shape = slide.getShapes().addMathShape(20, 20, 700, 120)
    math_paragraph = math_shape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0).getMathParagraph()

    a_power = MathematicalText("a").setSuperscript("n-k")
    summation_base = MathematicalText("x").setSuperscript("k").join(a_power)

    summation = summation_base.nary(MathNaryOperatorTypes.Summation, "k=0", "n")

    math_block = MathBlock(summation)
    math_paragraph.add(math_block)

    presentation.save("nary-operators.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

N-ary operators are for large operators with optional limits. Simple operators such as `+`, `-`, and `=` are usually added as [MathematicalText](https://reference.aspose.com/slides/python-java/aspose.slides/mathematicaltext/) and joined into the expression.

For an integral, use [integral](https://reference.aspose.com/slides/python-java/aspose.slides/mathelementbase/#integral):

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import MathIntegralTypes, MathematicalText

differential = MathematicalText("dx").toBox()
integral_base = MathematicalText("x").join(differential)
integral = integral_base.integral(MathIntegralTypes.Simple, "0", "1")
```

### **Mark a Differential in an Integral**

To mark `dx` as a differential, call [toBox](https://reference.aspose.com/slides/python-java/aspose.slides/mathelementbase/#toBox) on the [MathematicalText](https://reference.aspose.com/slides/python-java/aspose.slides/mathematicaltext/) containing `dx`. Call [setDifferential](https://reference.aspose.com/slides/python-java/aspose.slides/mathbox/#setDifferential) on the resulting [MathBox](https://reference.aspose.com/slides/python-java/aspose.slides/mathbox/) with `True`. The default is `False`.

This setting controls horizontal spacing in the equation. It does not calculate a derivative, evaluate an integral, or turn the text into a symbolic computation object.

The following example uses [join](https://reference.aspose.com/slides/python-java/aspose.slides/mathelementbase/#join) to append `dx` to the integrand `x` and [integral](https://reference.aspose.com/slides/python-java/aspose.slides/mathelementbase/#integral) to create two editable integrals side by side.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import MathBlock, MathIntegralTypes, MathematicalText, Presentation, SaveFormat

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    for enabled in (False, True):
        dx = MathematicalText("dx").toBox()
        dx.setDifferential(enabled)

        integrand = MathematicalText("x").join(dx)
        integral = integrand.integral(MathIntegralTypes.Simple)

        shape = slide.getShapes().addMathShape(360 if enabled else 60, 50, 300, 100)
        portion = shape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0)
        portion.getPortionFormat().setFontHeight(36)
        portion.getMathParagraph().add(MathBlock(integral))

    presentation.save("Differential.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

The saved presentation retains both settings. In Microsoft PowerPoint, the integral on the right (`True`) has more space between `x` and `dx` than the one on the left (`False`).

![PowerPoint shows a wider gap before dx with setDifferential(True) on the right](integral-differential.png)

## **Create a Compound Operator**

To use `==` as a single operator between two operands, call [toBox](https://reference.aspose.com/slides/python-java/aspose.slides/mathelementbase/#toBox) on the [MathematicalText](https://reference.aspose.com/slides/python-java/aspose.slides/mathematicaltext/) containing both equals signs. On the resulting [MathBox](https://reference.aspose.com/slides/python-java/aspose.slides/mathbox/), call [setOperatorEmulator](https://reference.aspose.com/slides/python-java/aspose.slides/mathbox/#setOperatorEmulator) with `True` so the group acts as a mathematical operator. The default is `False`.

[setNoBreak](https://reference.aspose.com/slides/python-java/aspose.slides/mathbox/#setNoBreak) controls line breaks inside the box. The example explicitly sets this option to its default value of `True` to keep the two equals signs together. The rest of the equation can still wrap.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import MathematicalText, Presentation, SaveFormat

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    math_shape = slide.getShapes().addMathShape(20, 20, 300, 60)
    portion = math_shape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0)

    compound_operator = MathematicalText("==").toBox()
    compound_operator.setOperatorEmulator(True)
    compound_operator.setNoBreak(True)

    equation = MathematicalText("a").join(compound_operator).join(MathematicalText("b"))
    portion.getMathParagraph().add(equation)

    presentation.save("compound-operator.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **FAQ**

**Can I treat two equals signs as one operator?**

Yes. Put both signs in the same math box and [enable operator emulation](#create-a-compound-operator). This lets PowerPoint treat `==` as a single operator between two operands.

**Does marking a differential evaluate the integral?**

No. [Marking the differential](#mark-a-differential-in-an-integral) controls the spacing before it in PowerPoint.
