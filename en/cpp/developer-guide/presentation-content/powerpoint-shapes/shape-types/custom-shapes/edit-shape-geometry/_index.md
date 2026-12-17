---
title: Edit PowerPoint Shape Geometry in C++
linktitle: Edit Shape Geometry
type: docs
weight: 10
url: /cpp/edit-shape-geometry/
keywords:
- shape geometry
- geometry path
- edit points
- add point
- remove point
- Bezier curve
- PowerPoint
- C++
- Aspose.Slides
description: "Edit PowerPoint shape geometry in C++ with Aspose.Slides for C++. Add and remove points, adjust curves, and apply modified paths to existing shapes."
---

## **Overview**

PowerPoint’s **Edit Points** command lets you reshape an existing object while keeping its fill and outline settings. In Aspose.Slides for C++, you make the same kind of change by editing the shape’s geometry paths. Each path contains an ordered sequence of drawing commands that define where the contour starts, how it bends, and whether it closes.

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

A [GeometryPath](https://reference.aspose.com/slides/cpp/aspose.slides/geometrypath/) represents one contour of an [IGeometryShape](https://reference.aspose.com/slides/cpp/aspose.slides/igeometryshape/). Follow these steps to edit the contour in C++.

1. Call [IGeometryShape::GetGeometryPaths](https://reference.aspose.com/slides/cpp/aspose.slides/igeometryshape/getgeometrypaths/) to retrieve the shape’s paths.
2. For a [GeometryShape](https://reference.aspose.com/slides/cpp/aspose.slides/geometryshape/), read [IGeometryPath::get_PathData](https://reference.aspose.com/slides/cpp/aspose.slides/igeometrypath/get_pathdata/) to identify the segments to change. Use the [IGeometryPath](https://reference.aspose.com/slides/cpp/aspose.slides/igeometrypath/) methods below to add or remove segments.
3. Use [IGeometryPath::set_Stroke](https://reference.aspose.com/slides/cpp/aspose.slides/igeometrypath/set_stroke/) and [IGeometryPath::set_FillMode](https://reference.aspose.com/slides/cpp/aspose.slides/igeometrypath/set_fillmode/) to control how the path is outlined and filled.
4. Apply a single path with [IGeometryShape::SetGeometryPath](https://reference.aspose.com/slides/cpp/aspose.slides/igeometryshape/setgeometrypath/). For a shape with multiple paths, pass the full set of paths to [IGeometryShape::SetGeometryPaths](https://reference.aspose.com/slides/cpp/aspose.slides/igeometryshape/setgeometrypaths/).

## **Simple Editing Operations**

Use the following methods to edit a geometry path. Overloads that accept an index insert a segment at that zero-based position in the path’s segment array.

| Operation | Method |
| --- | --- |
| Append or insert a straight line. | [GeometryPath::LineTo](https://reference.aspose.com/slides/cpp/aspose.slides/geometrypath/lineto/) |
| Append or insert a cubic Bézier curve with two control points and an endpoint. | [GeometryPath::CubicBezierTo](https://reference.aspose.com/slides/cpp/aspose.slides/geometrypath/cubicbezierto/) |
| Append or insert a quadratic Bézier curve with one control point and an endpoint. | [GeometryPath::QuadraticBezierTo](https://reference.aspose.com/slides/cpp/aspose.slides/geometrypath/quadraticbezierto/) |
| Append an elliptical arc with the specified dimensions and angles in degrees. | [GeometryPath::ArcTo](https://reference.aspose.com/slides/cpp/aspose.slides/geometrypath/arcto/) |
| Close the current figure by connecting its endpoint to its starting point. | [GeometryPath::CloseFigure](https://reference.aspose.com/slides/cpp/aspose.slides/geometrypath/closefigure/) |
| Set the starting point of a figure. | [GeometryPath::MoveTo](https://reference.aspose.com/slides/cpp/aspose.slides/geometrypath/moveto/) |
| Remove a segment at a zero-based index. | [GeometryPath::RemoveAt](https://reference.aspose.com/slides/cpp/aspose.slides/geometrypath/removeat/) |

## **Add Custom Points to a Shape**

This example inserts two points into a rectangular shape using [GeometryPath::LineTo](https://reference.aspose.com/slides/cpp/aspose.slides/geometrypath/lineto/) and applies the edited path with [IGeometryShape::SetGeometryPath](https://reference.aspose.com/slides/cpp/aspose.slides/igeometryshape/setgeometrypath/). The coordinates are local to the shape. Both new points are at its center, 100 points from the left and 50 points from the top. Segment indices 1 and 4 place them on the top and bottom edges, pulling those edges inward.

```cpp
#include <DOM/IAutoShape.h>
#include <DOM/IGeometryPath.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/ShapeType.h>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace System;

auto presentation = MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto shape = slide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 100.0f, 100.0f, 200.0f, 100.0f);

auto geometryPath = shape->GetGeometryPaths()->idx_get(0);
geometryPath->LineTo(100.0f, 50.0f, 1);
geometryPath->LineTo(100.0f, 50.0f, 4);

shape->SetGeometryPath(geometryPath);
```

![Rectangle with its top and bottom edges pulled inward](custom_shape_1.png)

## **Remove Points from a Shape**

This example changes a heart-shaped outline by removing the segment at zero-based index 2 with [GeometryPath::RemoveAt](https://reference.aspose.com/slides/cpp/aspose.slides/geometrypath/removeat/). Applying the modified path with [IGeometryShape::SetGeometryPath](https://reference.aspose.com/slides/cpp/aspose.slides/igeometryshape/setgeometrypath/) updates the shape’s contour.

```cpp
#include <DOM/IAutoShape.h>
#include <DOM/IGeometryPath.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/ShapeType.h>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace System;

auto presentation = MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto shape = slide->get_Shapes()->AddAutoShape(ShapeType::Heart, 100.0f, 100.0f, 300.0f, 300.0f);

auto path = shape->GetGeometryPaths()->idx_get(0);
path->RemoveAt(2);

shape->SetGeometryPath(path);
```
![Heart outline after removing a segment](custom_shape_2.png)

## **FAQ**

**What will happen to the fill and outline after replacing the geometry?**

The style remains with the shape. Only the contour changes. The fill and outline are automatically applied to the new geometry.
