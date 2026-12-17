---
title: Inspect PowerPoint Shape Geometry in .NET
linktitle: Inspect Shape Geometry
type: docs
weight: 30
url: /net/inspect-shape-geometry/
keywords:
- shape geometry
- geometry path
- path commands
- closed path
- shape elements
- GraphicsPath
- PowerPoint
- C#
- .NET
- Aspose.Slides
description: "Inspect PowerPoint shape geometry in C# with Aspose.Slides for .NET. Check for closed paths, read drawing commands, and extract contour coordinates."
---

## **Overview**

You can inspect a PowerPoint shape to see how its outline is drawn, check whether a path closes, or extract coordinates for a drawing tool. Aspose.Slides for .NET provides two ways to read the contour. The choice depends on which coordinates and drawing details you need.

Use [GetGeometryPaths](https://reference.aspose.com/slides/net/aspose.slides/igeometryshape/getgeometrypaths/) to read the original sequence of drawing commands in the shape’s local coordinate system. You can identify the control points and endpoint of a Bézier curve or check whether the last command closes the path.

Use [CreateShapeElements](https://reference.aspose.com/slides/net/aspose.slides/igeometryshape/createshapeelements/) to get arrays of points and their types. For an ungrouped shape, these coordinates already include its position on the slide. For example, a local starting point of `(0, 0)` on an unrotated, unflipped shape at `(200, 100)` appears as `(200, 100)` in the extracted points.

## **Check Whether Shape Geometry Is Closed**

The following helper checks whether every nonempty geometry path ends with a closing segment. It reads [IGeometryPath.PathData](https://reference.aspose.com/slides/net/aspose.slides/igeometrypath/pathdata/) and compares the final segment’s [IPathSegment.PathCommand](https://reference.aspose.com/slides/net/aspose.slides/ipathsegment/pathcommand/) with [PathCommandType.Close](https://reference.aspose.com/slides/net/aspose.slides/pathcommandtype/). It returns false when there are no nonempty paths. This checks the final command of each path. It does not inspect every subfigure within a path. The example prints `True` for a rectangle.

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 200, 100);
Console.WriteLine(IsGeometryClosed(shape));

bool IsGeometryClosed(IGeometryShape geometryShape)
{
    var hasNonemptyPath = false;

    foreach (var geometryPath in geometryShape.GetGeometryPaths())
    {
        var segments = geometryPath.PathData;
        if (segments.Length == 0)
        {
            continue;
        }

        hasNonemptyPath = true;
        var lastSegment = segments[segments.Length - 1];
        if (lastSegment.PathCommand != PathCommandType.Close)
        {
            return false;
        }
    }

    return hasNonemptyPath;
}
```

## **Inspect Geometry Path Commands**

Download [contour.pptx](contour.pptx) to your working directory. The first slide contains a shape with a straight top edge, a cubic Bézier curve, and a straight closing edge. Use [GetGeometryPaths](https://reference.aspose.com/slides/net/aspose.slides/igeometryshape/getgeometrypaths/) to read its paths. Each path lists its segments in drawing order in [PathData](https://reference.aspose.com/slides/net/aspose.slides/igeometrypath/pathdata/). Each segment's [PathCommand](https://reference.aspose.com/slides/net/aspose.slides/ipathsegment/pathcommand/) determines how to read its [SegmentData](https://reference.aspose.com/slides/net/aspose.slides/ipathsegment/segmentdata/).

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation("contour.pptx");

var shape = (IGeometryShape)presentation.Slides[0].Shapes[0];
var paths = shape.GetGeometryPaths();

for (int i = 0; i < paths.Length; i++)
{
    var segments = paths[i].PathData;
    for (int j = 0; j < segments.Length; j++)
    {
        var command = segments[j].PathCommand;
        var data = segments[j].SegmentData;
        var detail = command switch
        {
            PathCommandType.MoveTo or PathCommandType.LineTo => $"destination=({data[0]}, {data[1]})",
            PathCommandType.CubicBezierTo => $"control1=({data[0]}, {data[1]}) control2=({data[2]}, {data[3]}) end=({data[4]}, {data[5]})",
            PathCommandType.Close => "no coordinates",
            _ => $"raw=[{string.Join(", ", data)}]"
        };
        Console.WriteLine($"Path {i}, segment {j}: {command} {detail}");
    }
}
```

The shape sits at (200, 100) points on the slide. The reported points are local to the shape, with (0, 0) at its upper-left corner, x increasing to the right, and y increasing downward. The closing segment returns to the starting point using no additional coordinates.

```text
Path 0, segment 0: MoveTo destination=(0, 0)
Path 0, segment 1: LineTo destination=(80, 0)
Path 0, segment 2: CubicBezierTo control1=(70, 15) control2=(30, 45) end=(0, 60)
Path 0, segment 3: Close no coordinates
```

![PowerPoint shape with a straight top edge, a curved edge from the upper right to the lower left, and a straight left edge](contour.png)

## **Extract and Inspect Shape Elements**

Use [IGeometryShape.CreateShapeElements](https://reference.aspose.com/slides/net/aspose.slides/igeometryshape/createshapeelements/) to inspect an existing shape as elements containing path points and point types. Cast each returned [IShapeElement](https://reference.aspose.com/slides/net/aspose.slides/ishapeelement/) to [ShapeElement](https://reference.aspose.com/slides/net/aspose.slides/shapeelement/) to read its [PathPoints](https://reference.aspose.com/slides/net/aspose.slides/shapeelement/pathpoints/) and [PathTypes](https://reference.aspose.com/slides/net/aspose.slides/shapeelement/pathtypes/) arrays. This representation is useful for contour analysis or passing geometry to custom drawing tools.

Save a copy of [contour.pptx](contour.pptx) as `input.pptx` in your working directory, or use another presentation with straight and curved segments. The example prints the path segments of the first geometry shape on the first slide. It does not search inside groups.

```csharp
using System;
using System.Linq;
using Aspose.Slides;

using var presentation = new Presentation("input.pptx");
var slide = presentation.Slides[0];

var shape = slide.Shapes.OfType<IGeometryShape>().FirstOrDefault();
if (shape == null)
{
    Console.WriteLine("No geometry shape found on the first slide.");
    return;
}

foreach (IShapeElement element in shape.CreateShapeElements())
{
    var shapeElement = (ShapeElement)element;
    var points = shapeElement.PathPoints;
    var types = shapeElement.PathTypes;
    Console.WriteLine("Shape element:");

    for (var i = 0; i < points.Length; i++)
    {
        var pointType = types[i] & 0x07; // Keep the segment type, excluding flags.
        switch (pointType)
        {
            case 0:
                Console.WriteLine($"Start figure at {points[i]}");
                break;
            case 1:
                Console.WriteLine($"Line to {points[i]}");
                break;
            case 3:
                Console.WriteLine($"Cubic Bezier: controls {points[i]}, {points[i + 1]}; end {points[i + 2]}");
                i += 2; // Consume both control points and the endpoint.
                break;
        }

        if ((types[i] & 0x80) != 0)
        {
            Console.WriteLine("Close subpath back to its starting point.");
        }
    }
}
```

The arrays correspond by index. `points[i]` is a point and `types[i]` describes its role. Type `0` starts a figure, and type `1` draws a line from the previous point to the current point. A cubic Bézier segment starts at the previous endpoint and uses three consecutive type-`3` entries consisting of two control points followed by the new endpoint. The loop consumes these three entries together and checks the endpoint for closure.

Point types also contain flags. Mask with `0x07` to identify the segment type, and test `0x80` separately to detect a closed subpath. For example, `129` (`0x81`) means a line endpoint that closes a subpath, and `131` (`0x83`) means a Bézier endpoint that closes one. Comparing the raw value only with `1` or `3` would miss these cases. Other flags, such as dash (`0x10`) and marker (`0x20`), do not change the base segment type.

**Coordinates and transformations.** Points are measured in points (1/72 inch), with X increasing to the right and Y increasing downward. For an ungrouped shape, the extracted coordinates already include its [X](https://reference.aspose.com/slides/net/aspose.slides/shape/x/) and [Y](https://reference.aspose.com/slides/net/aspose.slides/shape/y/) position and reflect its current width and height. For example, an unrotated rectangle at `(100, 200)` with size `120 × 80` has contour bounds `(100, 200)`–`(220, 280)`. Do not add the shape's position again. Subtract its X and Y to obtain coordinates relative to its unrotated frame.

The extracted points do not apply the shape's [Rotation](https://reference.aspose.com/slides/net/aspose.slides/shape/rotation/) or horizontal and vertical flips. To reproduce the displayed contour, apply those transformations around the shape's center. For grouped shapes, also account for the group coordinate mapping and transformations. Do not assume that the extracted points are the final rendered slide coordinates or apply a translation or scale twice if it is already reflected in the child's frame.

**Inspection versus editing.** Extracted arrays describe the contour. Changing them does not update the original shape. Choose this approach when your analysis or drawing code needs point/type arrays. Use [GetGeometryPaths](https://reference.aspose.com/slides/net/aspose.slides/igeometryshape/getgeometrypaths/) when you need geometry commands in the shape's local coordinate system or want to edit its geometry. Apply edited paths through [SetGeometryPath](https://reference.aspose.com/slides/net/aspose.slides/igeometryshape/setgeometrypath/) or [SetGeometryPaths](https://reference.aspose.com/slides/net/aspose.slides/igeometryshape/setgeometrypaths/).

## **Convert Between GeometryPath and GraphicsPath (Legacy Windows API)**

The [ShapeUtil](https://reference.aspose.com/slides/net/aspose.slides.util/shapeutil/) methods convert between [GeometryPath](https://reference.aspose.com/slides/net/aspose.slides/geometrypath/) and [System.Drawing.Drawing2D.GraphicsPath](https://learn.microsoft.com/en-us/dotnet/api/system.drawing.drawing2d.graphicspath). This example requires a legacy Aspose.Slides for .NET assembly that supports `ShapeUtil.GraphicsPathToGeometryPath`, such as version 25.10, and a Windows environment with `System.Drawing.Common`. The conversion methods were removed in [version 25.11](https://releases.aspose.com/slides/net/release-notes/2025/aspose-slides-for-net-25-11-release-notes/).

This example combines a rectangular outline with text converted to geometry. The outline’s [IGeometryPath.FillMode](https://reference.aspose.com/slides/net/aspose.slides/igeometrypath/fillmode/) is set to disable its fill. A [GraphicsPath](https://learn.microsoft.com/en-us/dotnet/api/system.drawing.drawing2d.graphicspath) stores the text outline, which `ShapeUtil.GraphicsPathToGeometryPath` converts to a filled geometry path. Applying both paths with [IGeometryShape.SetGeometryPaths](https://reference.aspose.com/slides/net/aspose.slides/igeometryshape/setgeometrypaths/) produces a single shape containing the rectangle and text. For conversion in the opposite direction, use `ShapeUtil.GeometryPathToGraphicsPath`.

```csharp
using System.Drawing;
using System.Drawing.Drawing2D;
using Aspose.Slides;
using Aspose.Slides.Util;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 300, 100);

var originalPath = shape.GetGeometryPaths()[0];
originalPath.FillMode = PathFillModeType.None;

using var graphicsPath = new GraphicsPath();
using var fontFamily = new FontFamily("Arial");
using var stringFormat = StringFormat.GenericDefault;

graphicsPath.AddString("Text in shape", fontFamily, (int)FontStyle.Bold, 40, new PointF(10, 10), stringFormat);

var textPath = ShapeUtil.GraphicsPathToGeometryPath(graphicsPath);
textPath.FillMode = PathFillModeType.Normal;

shape.SetGeometryPaths(new[] { originalPath, textPath });
```
![Text inside a rectangular outline](custom_shape_5.png)

## **FAQ**

**Can I edit a shape by changing the extracted points?**

No. The extracted arrays describe the contour. To [edit the shape geometry](/slides/net/edit-shape-geometry/), modify its geometry paths and apply them back to the shape.
