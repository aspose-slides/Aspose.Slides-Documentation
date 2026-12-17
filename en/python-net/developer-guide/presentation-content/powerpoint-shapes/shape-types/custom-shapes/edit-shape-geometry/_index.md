---
title: Edit PowerPoint Shape Geometry in Python
linktitle: Edit Shape Geometry
type: docs
weight: 10
url: /python-net/edit-shape-geometry/
keywords:
- shape geometry
- geometry path
- edit points
- add point
- remove point
- Bezier curve
- PowerPoint
- Python
- Aspose.Slides
description: "Edit PowerPoint shape geometry in Python with Aspose.Slides for Python via .NET. Add and remove points, adjust curves, and apply modified paths to existing shapes."
---

## **Overview**

PowerPoint’s **Edit Points** command lets you reshape an existing object while keeping its fill and outline settings. In Aspose.Slides for Python via .NET, you make the same kind of change by editing the shape’s geometry paths. Each path contains an ordered sequence of drawing commands that define where the contour starts, how it bends, and whether it closes.

When you insert a point, its coordinates determine where it appears, and its position in the sequence determines which edge changes. For example, inserting the same center point into the top and bottom edges of a rectangle pulls both edges inward. You can also remove a segment to simplify a contour, as shown in the heart example.

After editing, apply the updated path to the shape. If the shape has several paths, include the unchanged paths as well to preserve the rest of the outline.

## **Change a Shape Using Edit Points**

In PowerPoint, you can use **Edit Points** to modify a square in several ways.

* Move a corner inward or outward.
* Adjust the curvature at a point.
* Add new points.

Editing points lets you modify a shape’s outline or use an existing shape as the basis for a new one.

## **Shape Editing Tips**

![Anchor points and control handles on a PowerPoint shape](custom_shape_0.png)

When editing PowerPoint shapes, keep these concepts in mind.

* A shape (or its path) can either be closed or open.
* A shape’s path consists of anchor points connected by segments.
* A segment can be straight or curved. Anchor points and control handles determine its shape.
* Anchor points exist as corner points, straight points, or smooth points.
  * At a corner point, adjoining segments can meet at an angle.
  * At a smooth point, the two control handles are aligned and equally distant from the anchor point.
  * At a straight point, the two control handles are aligned but can be different distances from the anchor point.
* Moving anchor points or adjusting their handles changes the shape’s outline.

A [GeometryPath](https://reference.aspose.com/slides/python-net/aspose.slides/geometrypath/) represents one contour of a [GeometryShape](https://reference.aspose.com/slides/python-net/aspose.slides/geometryshape/). Follow these steps to edit the contour in Python.

1. Call [GeometryShape.get_geometry_paths](https://reference.aspose.com/slides/python-net/aspose.slides/geometryshape/get_geometry_paths/) to retrieve the shape’s paths.
2. For a [GeometryShape](https://reference.aspose.com/slides/python-net/aspose.slides/geometryshape/), read [GeometryPath.path_data](https://reference.aspose.com/slides/python-net/aspose.slides/geometrypath/path_data/) to identify the segments to change. Use the [GeometryPath](https://reference.aspose.com/slides/python-net/aspose.slides/geometrypath/) methods below to add or remove segments.
3. Use [GeometryPath.stroke](https://reference.aspose.com/slides/python-net/aspose.slides/geometrypath/stroke/) and [GeometryPath.fill_mode](https://reference.aspose.com/slides/python-net/aspose.slides/geometrypath/fill_mode/) to control how the path is outlined and filled.
4. Apply a single path with [GeometryShape.set_geometry_path](https://reference.aspose.com/slides/python-net/aspose.slides/geometryshape/set_geometry_path/). For a shape with multiple paths, pass the full set of paths to [GeometryShape.set_geometry_paths](https://reference.aspose.com/slides/python-net/aspose.slides/geometryshape/set_geometry_paths/).

## **Simple Editing Operations**

Use the following methods to edit a geometry path. Overloads that accept an index insert a segment at that zero-based position in the path’s segment array.

| Operation | Method |
| --- | --- |
| Append or insert a straight line. | [GeometryPath.line_to](https://reference.aspose.com/slides/python-net/aspose.slides/geometrypath/line_to/) |
| Append or insert a cubic Bézier curve with two control points and an endpoint. | [GeometryPath.cubic_bezier_to](https://reference.aspose.com/slides/python-net/aspose.slides/geometrypath/cubic_bezier_to/) |
| Append or insert a quadratic Bézier curve with one control point and an endpoint. | [GeometryPath.quadratic_bezier_to](https://reference.aspose.com/slides/python-net/aspose.slides/geometrypath/quadratic_bezier_to/) |
| Append an elliptical arc with the specified dimensions and angles in degrees. | [GeometryPath.arc_to](https://reference.aspose.com/slides/python-net/aspose.slides/geometrypath/arc_to/) |
| Close the current figure by connecting its endpoint to its starting point. | [GeometryPath.close_figure](https://reference.aspose.com/slides/python-net/aspose.slides/geometrypath/close_figure/) |
| Set the starting point of a figure. | [GeometryPath.move_to](https://reference.aspose.com/slides/python-net/aspose.slides/geometrypath/move_to/) |
| Remove a segment at a zero-based index. | [GeometryPath.remove_at](https://reference.aspose.com/slides/python-net/aspose.slides/geometrypath/remove_at/) |

## **Add Custom Points to a Shape**

This example inserts two points into a rectangular shape using [GeometryPath.line_to](https://reference.aspose.com/slides/python-net/aspose.slides/geometrypath/line_to/) and applies the edited path with [GeometryShape.set_geometry_path](https://reference.aspose.com/slides/python-net/aspose.slides/geometryshape/set_geometry_path/). The coordinates are local to the shape. Both new points are at its center, 100 points from the left and 50 points from the top. Segment indices 1 and 4 place them on the top and bottom edges, pulling those edges inward.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 200, 100)

    geometry_path = shape.get_geometry_paths()[0]
    geometry_path.line_to(100, 50, 1)
    geometry_path.line_to(100, 50, 4)

    shape.set_geometry_path(geometry_path)
```

![Rectangle with its top and bottom edges pulled inward](custom_shape_1.png)

## **Remove Points from a Shape**

This example changes a heart-shaped outline by removing the segment at zero-based index 2 with [GeometryPath.remove_at](https://reference.aspose.com/slides/python-net/aspose.slides/geometrypath/remove_at/). Applying the modified path with [GeometryShape.set_geometry_path](https://reference.aspose.com/slides/python-net/aspose.slides/geometryshape/set_geometry_path/) updates the shape’s contour.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.HEART, 100, 100, 300, 300)

    path = shape.get_geometry_paths()[0]
    path.remove_at(2)

    shape.set_geometry_path(path)
```
![Heart outline after removing a segment](custom_shape_2.png)

## **FAQ**

**What will happen to the fill and outline after replacing the geometry?**

The style remains with the shape. Only the contour changes. The fill and outline are automatically applied to the new geometry.
