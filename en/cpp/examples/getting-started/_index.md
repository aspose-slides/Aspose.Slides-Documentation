---
title: Get Started With C++ Examples
linktitle: Getting Started
type: docs
weight: 10
url: /cpp/examples/getting-started/
description: "Build and run a native CMake project that creates, reopens, and exports a PowerPoint presentation with Aspose.Slides for C++."
---

Build a native C++ program that creates a one-slide PowerPoint presentation, reopens it, and exports PDF and PNG files. The CMake project includes the exact source below.

[Download the C++ starter project](starter-cpp.zip).

## Install the SDK

Download and extract the native Aspose.Slides 26.11 ZIP for your platform. Verify its SHA-256 before extracting. Use the extracted directory that contains both `Aspose.Slides.Cpp` and `CodePorting.Translator.Cs2Cpp.Framework`.

| Platform | Artifact | SHA-256 |
|---|---|---|
| Windows x64 | [aspose-slides-cpp-windows-26.11.zip](https://releases.aspose.com/slides/cpp/new-releases/aspose.slides-for-c%2B%2B-26.11-windows/) | `ce9cb98154d68fcf5c9e0c82480ca9d77195f6f8c15cfe0eb363f107c28556d6` |
| Linux x64 | [aspose-slides-cpp-linux-26.11.zip](https://releases.aspose.com/slides/cpp/new-releases/aspose.slides-for-c%2B%2B-26.11-linux/) | `0d8ca55702e522fe2229c3434decc355db17eaf25e6454d0b117aa207b85f4bc` |

## Prepare your build tools

- **Windows x64.** Tested with Visual Studio 2019 Build Tools, MSVC v142 19.29.30153, Windows SDK 10.0.19041.0, CMake 4.2.3 and x64 VC runtime 14.51.36247.0. Start in an **x64 Native Tools Command Prompt for Visual Studio**. Use project and build paths without spaces for NMake. Extract the whole SDK ZIP because the package configuration checks the x64 debug import files even for a Release build. CMake copies the native SDK DLLs beside the executables.
- **Linux x86_64.** Tested in Debian 12 with GCC 12.5.0, glibc 2.36 and CMake 3.25.1. Install GNU make, fontconfig and fonts. This demonstration uses default fonts. The tested Linux container has DejaVu Sans installed, and the Windows host has Arial. For production rendering install the fonts used in your decks or choose suitable substitutes. Keep the SDK in place after building because the generated library search path points to it.

Use CMake 3.21 or later with these projects. The SDK and your compiler must target the same architecture.

## Licensing and evaluation

Leave `ASPOSE_LICENSE_PATH` unset to run in evaluation mode. Evaluation adds a watermark to output and can truncate text read through the API. The starter checks that distinction. For licensed output, set `ASPOSE_LICENSE_PATH` to the absolute path of your valid Aspose.Slides for C++ license before running CTest. The archive contains source and CMake files. [C++ licensing guide](/slides/cpp/licensing/).

## Build and run

1. Extract the project ZIP. On Windows, use project and build paths without spaces. In an x64 Native Tools Command Prompt, configure with `cmake -S . -B build -G "NMake Makefiles" -DCMAKE_BUILD_TYPE=Release -DCMAKE_TRY_COMPILE_CONFIGURATION=Release -DASPOSE_SLIDES_DIR="C:\path\to\sdk"`. On Linux use `cmake -S . -B build -DCMAKE_BUILD_TYPE=Release -DASPOSE_SLIDES_DIR=/path/to/sdk`. Use the directory that contains both SDK subdirectories.
2. Run `cmake --build build` and `ctest --test-dir build --output-on-failure`. Each program writes its deck and JSON check to `build`.

The starter target is `start-slides`. Set `ASPOSE_LICENSE_PATH` to the absolute path of your valid Aspose.Slides for C++ license for licensed output. Leave it unset for evaluation. Evaluation adds a watermark and can truncate text returned by getters.

The starter writes `start-slides.pptx`, `start-slides.pdf`, `start-slides.png`, and `start-slides.json`. The deck has one slide, the PDF has one page, and the PNG measures 720 × 540 pixels. Run the same project again with the license to check unrestricted text.

## Complete program

```cpp
#include <DOM/IAutoShape.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/ITextFrame.h>
#include <DOM/Presentation.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <IImage.h>
#include <ImageFormat.h>
#include <Util/License.h>
#include <system/environment.h>
#include <system/io/memory_stream.h>
#include <system/object_ext.h>
#include <system/smart_ptr.h>

#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>

using namespace Aspose::Slides;
using Aspose::Slides::Export::SaveFormat;
using namespace System;

void require(bool condition, const char* description)
{
    if (!condition)
        throw std::runtime_error(description);
}

int main()
{
    const auto licensePath = Environment::GetEnvironmentVariable(u"ASPOSE_LICENSE_PATH");
    const bool licensed = !String::IsNullOrEmpty(licensePath);
    const char* stage = "license";
    try
    {
        if (licensed)
        {
            MakeObject<License>()->SetLicense(licensePath);
        }

        stage = "create";
        const String text = u"Hello, Aspose.Slides!";
        auto deck = MakeObject<Presentation>();
        require(deck->get_Slides()->get_Count() == 1, "new deck slide count");
        auto slide = deck->get_Slide(0);
        auto shape = slide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 50, 50, 400, 100);
        shape->get_TextFrame()->set_Text(text);
        const auto created = shape->get_TextFrame()->get_Text();
        if (licensed)
            require(created == text, "licensed in-memory exact text");
        else
            require(created.StartsWith(u"Hello...") && created.Contains(u"evaluation version limitation"),
                    "evaluation in-memory getter diagnostic");

        stage = "save file and stream";
        deck->Save(u"start-slides.pptx", SaveFormat::Pptx);
        auto stream = MakeObject<IO::MemoryStream>();
        deck->Save(stream, SaveFormat::Pptx);
        require(stream->get_CanRead() && stream->get_Length() > 1000, "save left ownership with caller");
        stream->set_Position(0);
        deck->Dispose();
        require(stream->get_CanRead(), "source dispose left stream readable");

        stage = "reopen file and stream";
        auto fileDeck = MakeObject<Presentation>(u"start-slides.pptx");
        auto streamDeck = MakeObject<Presentation>(stream);
        require(fileDeck->get_Slides()->get_Count() == 1, "file round-trip slide count");
        require(streamDeck->get_Slides()->get_Count() == 1, "stream round-trip slide count");
        auto fileShape = ExplicitCast<IAutoShape>(fileDeck->get_Slide(0)->get_Shape(0));
        auto streamShape = ExplicitCast<IAutoShape>(streamDeck->get_Slide(0)->get_Shape(0));
        const auto actual = fileShape->get_TextFrame()->get_Text();
        require(actual == streamShape->get_TextFrame()->get_Text(), "file and stream text agree");
        if (licensed)
            require(actual == text, "licensed exact text");
        else
            require(actual == created, "evaluation getter diagnostic survives round trip");
        streamDeck->Dispose();
        require(stream->get_CanRead(), "reopen dispose left stream readable");
        stream->Dispose();

        stage = "PDF and PNG";
        fileDeck->Save(u"start-slides.pdf", SaveFormat::Pdf);
        auto image = fileDeck->get_Slide(0)->GetImage(1.0f, 1.0f);
        require(image->get_Width() == 720 && image->get_Height() == 540, "image dimensions");
        image->Save(u"start-slides.png", ImageFormat::Png);
        std::ofstream result("start-slides.json");
        result << "{\"slides\":" << fileDeck->get_Slides()->get_Count()
               << ",\"width\":" << image->get_Width() << ",\"height\":" << image->get_Height() << "}\n";
        result.flush();
        require(static_cast<bool>(result), "write results file");
        image->Dispose();
        fileDeck->Dispose();
        std::cout << "Created the PowerPoint, PDF, and PNG files.\n";
    }
    catch (const std::exception& error)
    {
        std::cerr << "FAIL at " << stage;
        if (std::string(stage) != "license")
            std::cerr << ": " << error.what();
        else
        {
            const std::string message = error.what();
            for (const auto* category : {"not valid","not valid for","not included","product","expired","signature","subscription","cannot find","could not find","not found","unavailable"})
                if (message.find(category) != std::string::npos)
                    std::cerr << " category=" << category;
        }
        std::cerr << '\n';
        return 1;
    }
    catch (...)
    {
        std::cerr << "FAIL at " << stage << '\n';
        return 1;
    }
}
```

## CMake project

```cmake
cmake_minimum_required(VERSION 3.21)
project(SlidesExamples LANGUAGES CXX)
enable_testing()

set(CMAKE_CXX_STANDARD 14)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)
set(ASPOSE_SLIDES_DIR "" CACHE PATH "Full path to the extracted Aspose.Slides C++ SDK")
set(SLIDES_EXAMPLE "" CACHE STRING "Build one example by target name. Empty builds all examples.")
if(NOT IS_DIRECTORY "${ASPOSE_SLIDES_DIR}")
    message(FATAL_ERROR "Set ASPOSE_SLIDES_DIR to the extracted 26.11 ZIP directory.")
endif()
find_package(CodePorting.Translator.Cs2Cpp.Framework 26.11 REQUIRED CONFIG
    PATHS "${ASPOSE_SLIDES_DIR}" NO_DEFAULT_PATH)
find_package(Aspose.Slides.Cpp 26.11 EXACT REQUIRED CONFIG
    PATHS "${ASPOSE_SLIDES_DIR}" NO_DEFAULT_PATH)

set(recipes start-slides)
if(SLIDES_EXAMPLE)
    if(NOT SLIDES_EXAMPLE IN_LIST recipes)
        message(FATAL_ERROR "Unknown example: ${SLIDES_EXAMPLE}")
    endif()
    set(recipes "${SLIDES_EXAMPLE}")
endif()

foreach(recipe IN LISTS recipes)
    add_executable("${recipe}" "src/${recipe}.cpp")
    target_link_libraries("${recipe}" PRIVATE Aspose.Slides.Cpp)
    if(WIN32)
        add_custom_command(TARGET "${recipe}" POST_BUILD
            COMMAND "${CMAKE_COMMAND}" -E copy_if_different
                $<TARGET_RUNTIME_DLLS:${recipe}> "$<TARGET_FILE_DIR:${recipe}>"
            COMMAND_EXPAND_LISTS)
    endif()
    add_test(NAME "${recipe}" COMMAND "$<TARGET_FILE:${recipe}>")
endforeach()
```

## Common setup failures

- If CMake cannot find the packages, point `ASPOSE_SLIDES_DIR` to the parent of both extracted SDK directories.
- If you cannot find MSVC or see Windows architecture errors, start a fresh x64 Native Tools Command Prompt and configure in a fresh build directory.
- If the Windows DLL loader cannot start the program, check that the x64 C++ runtime is installed and that both SDK DLLs are beside the executable.
- If loading a Linux shared library fails, restore the extracted SDK to the configured location or reconfigure with its actual parent directory.
- If output contains an evaluation watermark, check the license path and ensure the license covers Aspose.Slides for C++.
