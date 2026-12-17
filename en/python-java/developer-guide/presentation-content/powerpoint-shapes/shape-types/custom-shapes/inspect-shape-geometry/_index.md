---
title: Inspect PowerPoint Shape Geometry in Python via Java
linktitle: Inspect Shape Geometry
type: docs
weight: 30
url: /python-java/inspect-shape-geometry/
keywords:
- shape geometry
- geometry path
- path commands
- closed path
- shape elements
- Java AWT
- PowerPoint
- Python
- Aspose.Slides
description: "Inspect PowerPoint shape geometry in Python with Aspose.Slides for Python via Java. Check for closed paths, read drawing commands, and extract contour coordinates."
---

## **Overview**

You can inspect a PowerPoint shape to see how its outline is drawn, check whether a path closes, or extract coordinates for a drawing tool. Aspose.Slides for Python via Java provides two ways to read the contour. The choice depends on which coordinates and drawing details you need.

Use [getGeometryPaths](https://reference.aspose.com/slides/python-java/aspose.slides/geometryshape/#getGeometryPaths) to read the original sequence of drawing commands in the shape’s local coordinate system. You can identify the control points and endpoint of a Bézier curve or check whether the last command closes the path.

Use [createShapeElements](https://reference.aspose.com/slides/python-java/aspose.slides/geometryshape/#createShapeElements) to get arrays of points and their types. For an ungrouped shape, these coordinates already include its position on the slide. For example, a local starting point of `(0, 0)` on an unrotated, unflipped shape at `(200, 100)` appears as `(200, 100)` in the extracted points.

## **Check Whether Shape Geometry Is Closed**

The following helper checks whether every nonempty geometry path ends with a closing segment. It reads [GeometryPath.getPathData](https://reference.aspose.com/slides/python-java/aspose.slides/geometrypath/#getPathData) and compares the final segment’s [PathSegment.getPathCommand](https://reference.aspose.com/slides/python-java/aspose.slides/pathsegment/#getPathCommand) with [PathCommandType.Close](https://reference.aspose.com/slides/python-java/aspose.slides/pathcommandtype/). It returns `False` when there are no nonempty paths. This checks the final command of each path. It does not inspect every subfigure within a path. The example prints `True` for a rectangle.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, ShapeType, PathCommandType

def is_geometry_closed(geometry_shape):
    has_nonempty_path = False

    for geometry_path in geometry_shape.getGeometryPaths():
        path_data = geometry_path.getPathData()
        if len(path_data) == 0:
            continue

        has_nonempty_path = True
        last_segment = path_data[-1]
        if last_segment.getPathCommand() != PathCommandType.Close:
            return False

    return has_nonempty_path

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 200, 100)

    closed = is_geometry_closed(shape)
    print(closed)
finally:
    presentation.dispose()
```

## **Inspect Geometry Path Commands**

Download [contour.pptx](contour.pptx) to your working directory. The first slide contains a shape with a straight top edge, a cubic Bézier curve, and a straight closing edge. Use [getGeometryPaths](https://reference.aspose.com/slides/python-java/aspose.slides/geometryshape/#getGeometryPaths) to read its paths. Each path lists its segments in drawing order in [getPathData](https://reference.aspose.com/slides/python-java/aspose.slides/geometrypath/#getPathData). Each segment's [getPathCommand](https://reference.aspose.com/slides/python-java/aspose.slides/pathsegment/#getPathCommand) determines how to read its [getSegmentData](https://reference.aspose.com/slides/python-java/aspose.slides/pathsegment/#getSegmentData).

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import GeometryShape, PathCommandType, Presentation

presentation = Presentation("contour.pptx")
try:
    shapes = presentation.getSlides().get_Item(0).getShapes()
    if shapes.size() == 0 or not isinstance(shapes.get_Item(0), GeometryShape):
        print("The first slide has no geometry shape at index 0.")
    else:
        shape = shapes.get_Item(0)
        paths = shape.getGeometryPaths()

        for i, path in enumerate(paths):
            for j, segment in enumerate(path.getPathData()):
                command = segment.getPathCommand()
                data = segment.getSegmentData()
                if command in (PathCommandType.MoveTo, PathCommandType.LineTo):
                    detail = f"destination=({data[0]}, {data[1]})"
                elif command == PathCommandType.CubicBezierTo:
                    detail = f"control1=({data[0]}, {data[1]}) control2=({data[2]}, {data[3]}) end=({data[4]}, {data[5]})"
                elif command == PathCommandType.Close:
                    detail = "no coordinates"
                else:
                    detail = f"raw={list(data)}"
                name = PathCommandType.getName(PathCommandType.class_, command)
                print(f"Path {i}, segment {j}: {name} {detail}")
finally:
    presentation.dispose()
```

The shape sits at (200, 100) points on the slide. The reported points are local to the shape, with (0, 0) at its upper-left corner, x increasing to the right, and y increasing downward. The closing segment returns to the starting point using no additional coordinates.

```text
Path 0, segment 0: MoveTo destination=(0.0, 0.0)
Path 0, segment 1: LineTo destination=(80.0, 0.0)
Path 0, segment 2: CubicBezierTo control1=(70.0, 15.0) control2=(30.0, 45.0) end=(0.0, 60.0)
Path 0, segment 3: Close no coordinates
```

![PowerPoint shape with a straight top edge, a curved edge from the upper right to the lower left, and a straight left edge](contour.png)

## **Extract and Inspect Shape Elements**

Use [GeometryShape.createShapeElements](https://reference.aspose.com/slides/python-java/aspose.slides/geometryshape/#createShapeElements) to inspect an existing shape as elements containing path points and point types. Check that each returned element is a [ShapeElement](https://reference.aspose.com/slides/python-java/aspose.slides/shapeelement/) before reading the point and type arrays with [getPathPoints](https://reference.aspose.com/slides/python-java/aspose.slides/shapeelement/#getPathPoints) and [getPathTypes](https://reference.aspose.com/slides/python-java/aspose.slides/shapeelement/#getPathTypes). This representation is useful for contour analysis or passing geometry to custom drawing tools.

Save a copy of [contour.pptx](contour.pptx) as `input.pptx` in your working directory, or use another presentation with straight and curved segments. The example prints the path segments of the first geometry shape on the first slide. It does not search inside groups.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, GeometryShape, ShapeElement

presentation = Presentation("input.pptx")
try:
    slide = presentation.getSlides().get_Item(0)

    shape = None
    for candidate in slide.getShapes():
        if isinstance(candidate, GeometryShape):
            shape = candidate
            break

    if shape is None:
        print("No geometry shape found on the first slide.")
    else:
        for element in shape.createShapeElements():
            if not isinstance(element, ShapeElement):
                print("Unexpected shape element type.")
                continue

            points = element.getPathPoints()
            types = element.getPathTypes()
            print("Shape element:")

            i = 0
            while i < len(points):
                point_type = types[i] & 0x07  # Keep the segment type, excluding flags.
                if point_type == 0:
                    print(f"Start figure at {points[i]}")
                elif point_type == 1:
                    print(f"Line to {points[i]}")
                elif point_type == 3:
                    print(f"Cubic Bezier: controls {points[i]}, {points[i + 1]}; end {points[i + 2]}")
                    i += 2  # Consume both control points and the endpoint.

                if types[i] & 0x80:
                    print("Close subpath back to its starting point.")
                i += 1
finally:
    presentation.dispose()
```

The arrays correspond by index. `points[i]` is a point and `types[i]` describes its role. Type `0` starts a figure, and type `1` draws a line from the previous point to the current point. A cubic Bézier segment starts at the previous endpoint and uses three consecutive type-`3` entries consisting of two control points followed by the new endpoint. The loop consumes these three entries together and checks the endpoint for closure.

Point types also contain flags. Mask with `0x07` to identify the segment type, and test `0x80` separately to detect a closed subpath. For example, `129` (`0x81`) means a line endpoint that closes a subpath, and `131` (`0x83`) means a Bézier endpoint that closes one. JPype exposes Java byte values as signed integers. Masking preserves the intended bit values. Comparing the raw value only with `1` or `3` would miss these cases. Other flags, such as dash (`0x10`) and marker (`0x20`), do not change the base segment type.

**Coordinates and transformations.** Points are measured in points (1/72 inch), with X increasing to the right and Y increasing downward. For an ungrouped shape, the extracted coordinates already include the position returned by [getX](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getX) and [getY](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getY) and reflect its current width and height. For example, an unrotated rectangle at `(100, 200)` with size `120 × 80` has contour bounds `(100, 200)`–`(220, 280)`. Do not add the shape's position again. Subtract its X and Y to obtain coordinates relative to its unrotated frame.

The extracted points do not apply the shape's rotation, returned by [getRotation](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getRotation), or horizontal and vertical flips. To reproduce the displayed contour, apply those transformations around the shape's center. For grouped shapes, also account for the group coordinate mapping and transformations. Do not assume that the extracted points are the final rendered slide coordinates or apply a translation or scale twice if it is already reflected in the child's frame.

**Inspection versus editing.** Extracted arrays describe the contour. Changing them does not update the original shape. Choose this approach when your analysis or drawing code needs point/type arrays. Use [getGeometryPaths](https://reference.aspose.com/slides/python-java/aspose.slides/geometryshape/#getGeometryPaths) when you need geometry commands in the shape's local coordinate system or want to edit its geometry. Apply edited paths through [setGeometryPath](https://reference.aspose.com/slides/python-java/aspose.slides/geometryshape/#setGeometryPath) or [setGeometryPaths](https://reference.aspose.com/slides/python-java/aspose.slides/geometryshape/#setGeometryPaths).

## **Convert a Java AWT Shape to GeometryPath**

This example combines a rectangular outline with text converted to geometry. The outline's [setFillMode](https://reference.aspose.com/slides/python-java/aspose.slides/geometrypath/#setFillMode) method disables its fill. A [GlyphVector](https://docs.oracle.com/javase/8/docs/api/java/awt/font/GlyphVector.html) creates the text outline in a [java.awt.Shape](https://docs.oracle.com/javase/8/docs/api/java/awt/Shape.html). Its [PathIterator](https://docs.oracle.com/javase/8/docs/api/java/awt/geom/PathIterator.html) supplies move, line, quadratic, cubic, and closing segments, which the example replays on a [GeometryPath](https://reference.aspose.com/slides/python-java/aspose.slides/geometrypath/).

The text uses a 40-point bold Arial font. The outline is offset 10 points horizontally and positioned with its visual top 10 points below the shape's top edge. The text path is filled, while the original rectangle remains an outline. Applying both paths with [GeometryShape.setGeometryPaths](https://reference.aspose.com/slides/python-java/aspose.slides/geometryshape/#setGeometryPaths) produces a single shape containing the rectangle and text.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, ShapeType, GeometryPath, PathFillModeType

from java.awt import Font, RenderingHints
from java.awt.font import FontRenderContext
from java.awt.geom import PathIterator

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 300, 100)

    original_path = shape.getGeometryPaths()[0]
    original_path.setFillMode(PathFillModeType.None_)

    font = Font("Arial", Font.BOLD, 40)
    antialiasing = RenderingHints.VALUE_TEXT_ANTIALIAS_ON
    metrics = RenderingHints.VALUE_FRACTIONALMETRICS_ON
    font_context = FontRenderContext(None, antialiasing, metrics)
    glyph_vector = font.createGlyphVector(font_context, "Text in shape")
    text_bounds = glyph_vector.getVisualBounds()
    baseline = 10 - text_bounds.getY()
    graphics_path = glyph_vector.getOutline(10.0, baseline)

    text_path = GeometryPath()
    path_iterator = graphics_path.getPathIterator(None)
    points = jpype.JArray(jpype.JFloat)(6)

    while not path_iterator.isDone():
        segment_type = path_iterator.currentSegment(points)
        if segment_type == PathIterator.SEG_MOVETO:
            text_path.moveTo(points[0], points[1])
        elif segment_type == PathIterator.SEG_LINETO:
            text_path.lineTo(points[0], points[1])
        elif segment_type == PathIterator.SEG_QUADTO:
            text_path.quadraticBezierTo(points[0], points[1], points[2], points[3])
        elif segment_type == PathIterator.SEG_CUBICTO:
            text_path.cubicBezierTo(points[0], points[1], points[2], points[3], points[4], points[5])
        elif segment_type == PathIterator.SEG_CLOSE:
            text_path.closeFigure()
        path_iterator.next()

    text_path.setFillMode(PathFillModeType.Normal)

    shape.setGeometryPaths([original_path, text_path])
finally:
    presentation.dispose()
```
![Text inside a rectangular outline](custom_shape_5.png)

## **FAQ**

**Can I edit a shape by changing the extracted points?**

No. The extracted arrays describe the contour. To [edit the shape geometry](/slides/python-java/edit-shape-geometry/), modify its geometry paths and apply them back to the shape.
