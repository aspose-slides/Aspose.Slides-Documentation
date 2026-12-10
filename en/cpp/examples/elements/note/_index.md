---
title: Note
type: docs
weight: 240
url: /cpp/examples/elements/note/
keywords:
- code example
- note
- PowerPoint
- OpenDocument
- presentation
- C++
- Aspose.Slides
description: "Add, read, update, and remove speaker notes with Aspose.Slides for C++."
---

This article demonstrates how to add, read, remove, and update notes slides using **Aspose.Slides for C++**.


[Download the complete CMake project](note-cpp.zip).

## Build and run

1. Install the [tested C++ toolchain and Aspose.Slides 26.11 ZIP](/slides/cpp/examples/getting-started/).
2. Extract the project ZIP. On Windows, use project and build paths without spaces. In an x64 Native Tools Command Prompt, configure with `cmake -S . -B build -G "NMake Makefiles" -DCMAKE_BUILD_TYPE=Release -DCMAKE_TRY_COMPILE_CONFIGURATION=Release -DASPOSE_SLIDES_DIR="C:\path\to\sdk"`. On Linux use `cmake -S . -B build -DCMAKE_BUILD_TYPE=Release -DASPOSE_SLIDES_DIR=/path/to/sdk`. Use the directory that contains both SDK subdirectories.
3. Run `cmake --build build` and `ctest --test-dir build --output-on-failure`. Each program writes its deck and JSON check to `build`.

For a single example, add `-DSLIDES_EXAMPLE=<target>` using the target shown above its source. Set `ASPOSE_LICENSE_PATH` to the absolute path of your valid Aspose.Slides for C++ license for licensed output. Leave it unset for evaluation. Evaluation adds a watermark and can truncate text returned by getters.

## **Add a Notes Slide**

Create a notes slide and assign text to it.

CMake target `add-a-notes-slide`.

```cpp
#include <DOM/INotesSlide.h>
#include <DOM/INotesSlideManager.h>
#include <DOM/ISlide.h>
#include <DOM/ITextFrame.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <Util/License.h>
#include <system/environment.h>
#include <system/object_ext.h>
#include <system/scope_guard.h>
#include <system/smart_ptr.h>
#include <fstream>
#include <iostream>
#include <stdexcept>

using namespace Aspose::Slides;
using namespace System;

static void check(bool condition, const char* assertion)
{
    if (!condition)
        throw std::runtime_error(assertion);
}

int main()
try
{
    const auto licensePath = Environment::GetEnvironmentVariable(u"ASPOSE_LICENSE_PATH");
    const bool licensed = !String::IsNullOrEmpty(licensePath);
    if (licensed)
    {
        try { MakeObject<License>()->SetLicense(licensePath); }
        catch (...) { throw std::runtime_error("Could not apply the Aspose.Slides for C++ license."); }
    }

    auto presentation = MakeObject<Presentation>();
    const auto disposePresentation = MakeScopeGuard([&] { presentation->Dispose(); });
    auto slide = presentation->get_Slide(0);

    auto notesSlide = slide->get_NotesSlideManager()->AddNotesSlide();
    slide->get_NotesSlideManager()->get_NotesSlide()->get_NotesTextFrame()->set_Text(u"Note");

    // Reopen the saved deck and check the result.
    presentation->Save(u"add-a-notes-slide.pptx", Aspose::Slides::Export::SaveFormat::Pptx);
    auto reopened = MakeObject<Presentation>(u"add-a-notes-slide.pptx");
    const auto disposeReopened = MakeScopeGuard([&] { reopened->Dispose(); });
    std::ofstream result("add-a-notes-slide.json");
    check(static_cast<bool>(result), "open results file");
    {
        auto notesSlide = reopened->get_Slide(0)->get_NotesSlideManager()->get_NotesSlide();
        check(notesSlide && notesSlide->get_NotesTextFrame()->get_Text() == u"Note", "notes text after reopen");
        result << "{\"notes\":\"Note\"}\n";
    }
    result.flush();
    check(static_cast<bool>(result), "write results file");
    return 0;
}
catch (const std::exception& error)
{
    std::cerr << error.what() << '\n';
    return 1;
}
```

## **Access a Notes Slide**

Read text from an existing notes slide.

CMake target `access-a-notes-slide`.

```cpp
#include <DOM/INotesSlide.h>
#include <DOM/INotesSlideManager.h>
#include <DOM/ISlide.h>
#include <DOM/ITextFrame.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <Util/License.h>
#include <system/environment.h>
#include <system/object_ext.h>
#include <system/scope_guard.h>
#include <system/smart_ptr.h>
#include <fstream>
#include <iostream>
#include <stdexcept>

using namespace Aspose::Slides;
using namespace System;

static void check(bool condition, const char* assertion)
{
    if (!condition)
        throw std::runtime_error(assertion);
}

int main()
try
{
    const auto licensePath = Environment::GetEnvironmentVariable(u"ASPOSE_LICENSE_PATH");
    const bool licensed = !String::IsNullOrEmpty(licensePath);
    if (licensed)
    {
        try { MakeObject<License>()->SetLicense(licensePath); }
        catch (...) { throw std::runtime_error("Could not apply the Aspose.Slides for C++ license."); }
    }

    auto presentation = MakeObject<Presentation>();
    const auto disposePresentation = MakeScopeGuard([&] { presentation->Dispose(); });
    auto slide = presentation->get_Slide(0);

    auto notesSlide = slide->get_NotesSlideManager()->AddNotesSlide();

    notesSlide->get_NotesTextFrame()->set_Text(u"Read");
    auto notes = notesSlide->get_NotesTextFrame()->get_Text();
    check(notes == u"Read", "access notes text");

    // Reopen the saved deck and check the result.
    presentation->Save(u"access-a-notes-slide.pptx", Aspose::Slides::Export::SaveFormat::Pptx);
    auto reopened = MakeObject<Presentation>(u"access-a-notes-slide.pptx");
    const auto disposeReopened = MakeScopeGuard([&] { reopened->Dispose(); });
    std::ofstream result("access-a-notes-slide.json");
    check(static_cast<bool>(result), "open results file");
    {
        auto notesSlide = reopened->get_Slide(0)->get_NotesSlideManager()->get_NotesSlide();
        check(notesSlide && notesSlide->get_NotesTextFrame()->get_Text() == u"Read", "notes text after reopen");
        result << "{\"notes\":\"Read\"}\n";
    }
    result.flush();
    check(static_cast<bool>(result), "write results file");
    return 0;
}
catch (const std::exception& error)
{
    std::cerr << error.what() << '\n';
    return 1;
}
```

## **Remove a Notes Slide**

Remove the notes slide associated with a slide.

CMake target `remove-a-notes-slide`.

```cpp
#include <DOM/INotesSlide.h>
#include <DOM/INotesSlideManager.h>
#include <DOM/ISlide.h>
#include <DOM/ITextFrame.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <Util/License.h>
#include <system/environment.h>
#include <system/object_ext.h>
#include <system/scope_guard.h>
#include <system/smart_ptr.h>
#include <fstream>
#include <iostream>
#include <stdexcept>

using namespace Aspose::Slides;
using namespace System;

static void check(bool condition, const char* assertion)
{
    if (!condition)
        throw std::runtime_error(assertion);
}

int main()
try
{
    const auto licensePath = Environment::GetEnvironmentVariable(u"ASPOSE_LICENSE_PATH");
    const bool licensed = !String::IsNullOrEmpty(licensePath);
    if (licensed)
    {
        try { MakeObject<License>()->SetLicense(licensePath); }
        catch (...) { throw std::runtime_error("Could not apply the Aspose.Slides for C++ license."); }
    }

    auto presentation = MakeObject<Presentation>();
    const auto disposePresentation = MakeScopeGuard([&] { presentation->Dispose(); });
    auto slide = presentation->get_Slide(0);

    auto notesSlide = slide->get_NotesSlideManager()->AddNotesSlide();

    slide->get_NotesSlideManager()->RemoveNotesSlide();

    // Reopen the saved deck and check the result.
    presentation->Save(u"remove-a-notes-slide.pptx", Aspose::Slides::Export::SaveFormat::Pptx);
    auto reopened = MakeObject<Presentation>(u"remove-a-notes-slide.pptx");
    const auto disposeReopened = MakeScopeGuard([&] { reopened->Dispose(); });
    std::ofstream result("remove-a-notes-slide.json");
    check(static_cast<bool>(result), "open results file");
    {
        check(reopened->get_Slide(0)->get_NotesSlideManager()->get_NotesSlide() == nullptr, "notes removed");
        result << "{\"has_notes\":false}\n";
    }
    result.flush();
    check(static_cast<bool>(result), "write results file");
    return 0;
}
catch (const std::exception& error)
{
    std::cerr << error.what() << '\n';
    return 1;
}
```

## **Update Notes Text**

Change the text of a notes slide.

CMake target `update-notes-text`.

```cpp
#include <DOM/INotesSlide.h>
#include <DOM/INotesSlideManager.h>
#include <DOM/ISlide.h>
#include <DOM/ITextFrame.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <Util/License.h>
#include <system/environment.h>
#include <system/object_ext.h>
#include <system/scope_guard.h>
#include <system/smart_ptr.h>
#include <fstream>
#include <iostream>
#include <stdexcept>

using namespace Aspose::Slides;
using namespace System;

static void check(bool condition, const char* assertion)
{
    if (!condition)
        throw std::runtime_error(assertion);
}

int main()
try
{
    const auto licensePath = Environment::GetEnvironmentVariable(u"ASPOSE_LICENSE_PATH");
    const bool licensed = !String::IsNullOrEmpty(licensePath);
    if (licensed)
    {
        try { MakeObject<License>()->SetLicense(licensePath); }
        catch (...) { throw std::runtime_error("Could not apply the Aspose.Slides for C++ license."); }
    }

    auto presentation = MakeObject<Presentation>();
    const auto disposePresentation = MakeScopeGuard([&] { presentation->Dispose(); });
    auto slide = presentation->get_Slide(0);

    auto notesSlide = slide->get_NotesSlideManager()->AddNotesSlide();

    slide->get_NotesSlideManager()->get_NotesSlide()->get_NotesTextFrame()->set_Text(u"Old");
    slide->get_NotesSlideManager()->get_NotesSlide()->get_NotesTextFrame()->set_Text(u"New");

    // Reopen the saved deck and check the result.
    presentation->Save(u"update-notes-text.pptx", Aspose::Slides::Export::SaveFormat::Pptx);
    auto reopened = MakeObject<Presentation>(u"update-notes-text.pptx");
    const auto disposeReopened = MakeScopeGuard([&] { reopened->Dispose(); });
    std::ofstream result("update-notes-text.json");
    check(static_cast<bool>(result), "open results file");
    {
        auto notesSlide = reopened->get_Slide(0)->get_NotesSlideManager()->get_NotesSlide();
        check(notesSlide && notesSlide->get_NotesTextFrame()->get_Text() == u"New", "notes text after reopen");
        result << "{\"notes\":\"New\"}\n";
    }
    result.flush();
    check(static_cast<bool>(result), "write results file");
    return 0;
}
catch (const std::exception& error)
{
    std::cerr << error.what() << '\n';
    return 1;
}
```
