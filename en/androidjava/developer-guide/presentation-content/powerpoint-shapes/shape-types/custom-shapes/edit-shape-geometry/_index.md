---
title: Edit PowerPoint Shape Geometry on Android
linktitle: Edit Shape Geometry
type: docs
weight: 10
url: /androidjava/edit-shape-geometry/
keywords:
- shape geometry
- geometry path
- edit points
- add point
- remove point
- Bezier curve
- PowerPoint
- Android
- Java
- Aspose.Slides
description: "Edit PowerPoint shape geometry on Android with Aspose.Slides for Android via Java. Add and remove points, adjust curves, and apply modified paths to existing shapes."
---

## **Overview**

PowerPoint’s **Edit Points** command lets you reshape an existing object while keeping its fill and outline settings. In Aspose.Slides for Android via Java, you make the same kind of change by editing the shape’s geometry paths. Each path contains an ordered sequence of drawing commands that define where the contour starts, how it bends, and whether it closes.

When you insert a point, its coordinates determine where it appears, and its position in the sequence determines which edge changes. For example, inserting the same center point into the top and bottom edges of a rectangle pulls both edges inward. You can also remove a segment to simplify a contour, as shown in the heart example.

After editing, apply the updated path to the shape. If the shape has several paths, include the unchanged paths as well to preserve the rest of the outline.

## **Change a Shape Using Edit Points**

In PowerPoint, you can use **Edit Points** to modify a square in several ways.

* Move a corner inward or outward.
* Adjust the curvature at a point.
* Add new points.

Editing points lets you modify a shape’s outline or use an existing shape as the basis for a new one.

## **Shape Editing Tips**

![Edit Points command in the context menu for a PowerPoint shape](custom_shape_0.png)

When editing PowerPoint shapes, keep these concepts in mind.

* A shape (or its path) can either be closed or open.
* A shape’s path consists of anchor points connected by segments.
* A segment can be straight or curved. Anchor points and control handles determine its shape.
* Anchor points exist as corner points, straight points, or smooth points.
  * At a corner point, adjoining segments can meet at an angle.
  * At a smooth point, the two control handles are aligned and equally distant from the anchor point.
  * At a straight point, the two control handles are aligned but can be different distances from the anchor point.
* Moving anchor points or adjusting their handles changes the shape’s outline.

A [GeometryPath](https://reference.aspose.com/slides/androidjava/com.aspose.slides/geometrypath/) represents one contour of an [IGeometryShape](https://reference.aspose.com/slides/androidjava/com.aspose.slides/igeometryshape/). Follow these steps to edit the contour on Android.

1. Call [IGeometryShape.getGeometryPaths](https://reference.aspose.com/slides/androidjava/com.aspose.slides/igeometryshape/#getGeometryPaths--) to retrieve the shape’s paths.
2. For a [GeometryShape](https://reference.aspose.com/slides/androidjava/com.aspose.slides/geometryshape/), read [IGeometryPath.getPathData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/igeometrypath/#getPathData--) to identify the segments to change. Use the [IGeometryPath](https://reference.aspose.com/slides/androidjava/com.aspose.slides/igeometrypath/) methods below to add or remove segments.
3. Use [IGeometryPath.setStroke](https://reference.aspose.com/slides/androidjava/com.aspose.slides/igeometrypath/#setStroke-boolean-) and [IGeometryPath.setFillMode](https://reference.aspose.com/slides/androidjava/com.aspose.slides/igeometrypath/#setFillMode-byte-) to control how the path is outlined and filled.
4. Apply a single path with [IGeometryShape.setGeometryPath](https://reference.aspose.com/slides/androidjava/com.aspose.slides/igeometryshape/#setGeometryPath-com.aspose.slides.IGeometryPath-). For a shape with multiple paths, pass the full set of paths to [IGeometryShape.setGeometryPaths](https://reference.aspose.com/slides/androidjava/com.aspose.slides/igeometryshape/#setGeometryPaths-com.aspose.slides.IGeometryPath---).

## **Simple Editing Operations**

Use the following methods to edit a geometry path. Overloads that accept an index insert a segment at that zero-based position in the path’s segment array.

| Operation | Method |
| --- | --- |
| Append or insert a straight line. | [GeometryPath.lineTo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/geometrypath/#lineTo-float-float-) |
| Append or insert a cubic Bézier curve with two control points and an endpoint. | [GeometryPath.cubicBezierTo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/geometrypath/#cubicBezierTo-float-float-float-float-float-float-) |
| Append or insert a quadratic Bézier curve with one control point and an endpoint. | [GeometryPath.quadraticBezierTo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/geometrypath/#quadraticBezierTo-float-float-float-float-) |
| Append an elliptical arc with the specified dimensions and angles in degrees. | [GeometryPath.arcTo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/geometrypath/#arcTo-float-float-float-float-) |
| Close the current figure by connecting its endpoint to its starting point. | [GeometryPath.closeFigure](https://reference.aspose.com/slides/androidjava/com.aspose.slides/geometrypath/#closeFigure--) |
| Set the starting point of a figure. | [GeometryPath.moveTo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/geometrypath/#moveTo-float-float-) |
| Remove a segment at a zero-based index. | [GeometryPath.removeAt](https://reference.aspose.com/slides/androidjava/com.aspose.slides/geometrypath/#removeAt-int-) |

## **Add Custom Points to a Shape**

This example inserts two points into a rectangular shape using [GeometryPath.lineTo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/geometrypath/#lineTo-float-float-long-) and applies the edited path with [IGeometryShape.setGeometryPath](https://reference.aspose.com/slides/androidjava/com.aspose.slides/igeometryshape/#setGeometryPath-com.aspose.slides.IGeometryPath-). The coordinates are local to the shape. Both new points are at its center, 100 points from the left and 50 points from the top. Segment indices 1 and 4 place them on the top and bottom edges, pulling those edges inward.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 200, 100);

    IGeometryPath geometryPath = shape.getGeometryPaths()[0];
    geometryPath.lineTo(100, 50, 1);
    geometryPath.lineTo(100, 50, 4);

    shape.setGeometryPath(geometryPath);
} finally {
    presentation.dispose();
}
```

![Rectangle with its top and bottom edges pulled inward](custom_shape_1.png)

## **Remove Points from a Shape**

This example changes a heart-shaped outline by removing the segment at zero-based index 2 with [GeometryPath.removeAt](https://reference.aspose.com/slides/androidjava/com.aspose.slides/geometrypath/#removeAt-int-). Applying the modified path with [IGeometryShape.setGeometryPath](https://reference.aspose.com/slides/androidjava/com.aspose.slides/igeometryshape/#setGeometryPath-com.aspose.slides.IGeometryPath-) updates the shape’s contour.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Heart, 100, 100, 300, 300);

    IGeometryPath path = shape.getGeometryPaths()[0];
    path.removeAt(2);

    shape.setGeometryPath(path);
} finally {
    presentation.dispose();
}
```
![Heart outline after removing a segment](custom_shape_2.png)

## **FAQ**

**What will happen to the fill and outline after replacing the geometry?**

The style remains with the shape. Only the contour changes. The fill and outline are automatically applied to the new geometry.
