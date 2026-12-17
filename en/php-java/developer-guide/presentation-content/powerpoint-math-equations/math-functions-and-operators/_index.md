---
title: Work with Mathematical Functions and Operators in PowerPoint in PHP
linktitle: Functions and Operators
type: docs
weight: 10
url: /php-java/math-functions-and-operators/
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
- PHP
- Aspose.Slides
description: "Add functions, limits, sums, and integrals to PowerPoint equations in PHP with Aspose.Slides for PHP via Java. Control differential spacing and build compound operators."
---

## **Overview**

In a PowerPoint equation, the function name and its argument are separate parts of the expression. With Aspose.Slides for PHP via Java, you can build [a custom function](#add-functions-and-limits) such as `f(x + 1)` from the name `f` and the argument `x + 1`. For a [trigonometric function](#add-trigonometric-functions) such as `cos(2x)`, you can start with the argument and select cosine by name.

A [sum or integral](#add-n-ary-operators-and-integrals) groups an operator with the expression it applies to and any lower and upper limits. For example, in a sum from `k = 0` to `n`, both limits belong to the summation sign. In an integral, you can also [mark `dx` as a differential](#mark-a-differential-in-an-integral) to adjust the space between the integrand and `dx`.

When several characters represent one operator, as in `a == b`, you can [combine them into a compound operator](#create-a-compound-operator) so PowerPoint treats the two equals signs as a unit.

## **Add Functions and Limits**

Use [asArgumentOfFunction](https://reference.aspose.com/slides/php-java/aspose.slides/mathelementbase/#asArgumentOfFunction) or [function](https://reference.aspose.com/slides/php-java/aspose.slides/mathelementbase/#function) for functions such as `sin(x)`, `log(x)`, or custom function names. For limits, put `lim` in a [MathLimit](https://reference.aspose.com/slides/php-java/aspose.slides/mathlimit/) or use [setLowerLimit](https://reference.aspose.com/slides/php-java/aspose.slides/mathelementbase/#setLowerLimit).

![The limit of x as x approaches infinity](powerpoint-math-equations_8.png)

```php
use aspose\slides\MathBlock;
use aspose\slides\MathematicalText;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $mathShape = $slide->getShapes()->addMathShape(20, 20, 700, 100);
    $mathParagraph = $mathShape->getTextFrame()->getParagraphs()
        ->get_Item(0)->getPortions()->get_Item(0)->getMathParagraph();

    $limit = (new MathematicalText("lim"))
        ->setLowerLimit("x\u{2192}\u{221E}")
        ->function("x");

    $mathParagraph->add(new MathBlock($limit));

    $presentation->save("functions-and-limits.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

For a custom function name, make the function name the current element and call [function](https://reference.aspose.com/slides/php-java/aspose.slides/mathelementbase/#function) with its argument:

```php
use aspose\slides\MathematicalText;

$customFunction = (new MathematicalText("f"))->function("x + 1");
```

## **Add Trigonometric Functions**

Use [asArgumentOfFunction](https://reference.aspose.com/slides/php-java/aspose.slides/mathelementbase/#asArgumentOfFunction) when the argument is the current element and the function name is known.

![The trigonometric function cos applied to 2x](powerpoint-math-equations_6.png)

```php
use aspose\slides\MathBlock;
use aspose\slides\MathFunctionsOfOneArgument;
use aspose\slides\MathematicalText;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $mathShape = $slide->getShapes()->addMathShape(20, 20, 700, 100);
    $mathParagraph = $mathShape->getTextFrame()->getParagraphs()
        ->get_Item(0)->getPortions()->get_Item(0)->getMathParagraph();

    $cosine = (new MathematicalText("2x"))
        ->asArgumentOfFunction(MathFunctionsOfOneArgument::Cos);

    $mathParagraph->add(new MathBlock($cosine));

    $presentation->save("trigonometric-function.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Add N-ary Operators and Integrals**

Use [nary](https://reference.aspose.com/slides/php-java/aspose.slides/mathelementbase/#nary) for summations, unions, intersections, and other large operators. Use [integral](https://reference.aspose.com/slides/php-java/aspose.slides/mathelementbase/#integral) for integrals. Both methods let you set lower and upper limits.

![A summation with lower and upper limits](powerpoint-math-equations_7.png)

```php
use aspose\slides\MathBlock;
use aspose\slides\MathNaryOperatorTypes;
use aspose\slides\MathematicalText;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $mathShape = $slide->getShapes()->addMathShape(20, 20, 700, 120);
    $mathParagraph = $mathShape->getTextFrame()->getParagraphs()
        ->get_Item(0)->getPortions()->get_Item(0)->getMathParagraph();

    $summationBase = (new MathematicalText("x"))
        ->setSuperscript("k")
        ->join((new MathematicalText("a"))->setSuperscript("n-k"));

    $summation = $summationBase->nary(MathNaryOperatorTypes::Summation, "k=0", "n");

    $mathParagraph->add(new MathBlock($summation));

    $presentation->save("nary-operators.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

N-ary operators are for large operators with optional limits. Simple operators such as `+`, `-`, and `=` are usually added as [MathematicalText](https://reference.aspose.com/slides/php-java/aspose.slides/mathematicaltext/) and joined into the expression.

For an integral, use [integral](https://reference.aspose.com/slides/php-java/aspose.slides/mathelementbase/#integral):

```php
use aspose\slides\MathIntegralTypes;
use aspose\slides\MathematicalText;

$integralBase = (new MathematicalText("x"))->join((new MathematicalText("dx"))->toBox());
$integral = $integralBase->integral(MathIntegralTypes::Simple, "0", "1");
```

### **Mark a Differential in an Integral**

To mark `dx` as a differential, call [toBox](https://reference.aspose.com/slides/php-java/aspose.slides/mathelementbase/#toBox) on the [MathematicalText](https://reference.aspose.com/slides/php-java/aspose.slides/mathematicaltext/) containing `dx`. Call [setDifferential](https://reference.aspose.com/slides/php-java/aspose.slides/mathbox/#setDifferential) on the resulting [MathBox](https://reference.aspose.com/slides/php-java/aspose.slides/mathbox/) with `true`. The default is `false`.

This setting controls horizontal spacing in the equation. It does not calculate a derivative, evaluate an integral, or turn the text into a symbolic computation object.

The following example uses [join](https://reference.aspose.com/slides/php-java/aspose.slides/mathelementbase/#join) to append `dx` to the integrand `x` and [integral](https://reference.aspose.com/slides/php-java/aspose.slides/mathelementbase/#integral) to create two editable integrals side by side.

```php
use aspose\slides\MathBlock;
use aspose\slides\MathIntegralTypes;
use aspose\slides\MathematicalText;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    foreach ([false, true] as $enabled) {
        $dx = (new MathematicalText("dx"))->toBox();
        $dx->setDifferential($enabled);

        $integrand = (new MathematicalText("x"))->join($dx);
        $integral = $integrand->integral(MathIntegralTypes::Simple);

        $shape = $slide->getShapes()->addMathShape($enabled ? 360 : 60, 50, 300, 100);
        $portion = $shape->getTextFrame()->getParagraphs()->get_Item(0)->getPortions()->get_Item(0);
        $portion->getPortionFormat()->setFontHeight(36);
        $portion->getMathParagraph()->add(new MathBlock($integral));
    }

    $presentation->save("Differential.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

The saved presentation retains both settings. In Microsoft PowerPoint, the integral on the right (`true`) has more space between `x` and `dx` than the one on the left (`false`).

![PowerPoint shows a wider gap before dx with setDifferential(true) on the right](integral-differential.png)

## **Create a Compound Operator**

To use `==` as a single operator between two operands, call [toBox](https://reference.aspose.com/slides/php-java/aspose.slides/mathelementbase/#toBox) on the [MathematicalText](https://reference.aspose.com/slides/php-java/aspose.slides/mathematicaltext/) containing both equals signs. On the resulting [MathBox](https://reference.aspose.com/slides/php-java/aspose.slides/mathbox/), call [setOperatorEmulator](https://reference.aspose.com/slides/php-java/aspose.slides/mathbox/#setOperatorEmulator) with `true` so the group acts as a mathematical operator. The default is `false`.

[setNoBreak](https://reference.aspose.com/slides/php-java/aspose.slides/mathbox/#setNoBreak) controls line breaks inside the box. The example explicitly sets this option to its default value of `true` to keep the two equals signs together. The rest of the equation can still wrap.

```php
use aspose\slides\MathematicalText;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addMathShape(20, 20, 300, 60);
    $portion = $shape->getTextFrame()->getParagraphs()->get_Item(0)->getPortions()->get_Item(0);

    $compoundOperator = (new MathematicalText("=="))->toBox();
    $compoundOperator->setOperatorEmulator(true);
    $compoundOperator->setNoBreak(true);

    $equation = (new MathematicalText("a"))->join($compoundOperator)->join(new MathematicalText("b"));
    $portion->getMathParagraph()->add($equation);

    $presentation->save("compound-operator.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **FAQ**

**Can I treat two equals signs as one operator?**

Yes. Put both signs in the same math box and [enable operator emulation](#create-a-compound-operator). This lets PowerPoint treat `==` as a single operator between two operands.

**Does marking a differential evaluate the integral?**

No. [Marking the differential](#mark-a-differential-in-an-integral) controls the spacing before it in PowerPoint.
