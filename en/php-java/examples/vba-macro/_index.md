---
title: VbaMacro
type: docs
weight: 150
url: /php-java/examples/elements/vba-macro/
keywords:
- vba macro
- add vba macro
- access vba macro
- remove vba macro
- code examples
- PowerPoint
- OpenDocument
- presentation
- PHP
- Aspose.Slides
description: "Work with VBA macros in PHP using Aspose.Slides: add or edit projects and modules, sign or remove macros, and save presentations in PPT, PPTX and ODP."
---

Illustrates how to add, access, and remove VBA macros using **Aspose.Slides for PHP via Java**.

[Download the complete example project](example.zip) and follow its README to [set up the local bridge](/slides/php-java/examples/getting-started/). Run `python bridge.py run-all.php` from the extracted directory or pass an individual PHP filename. Linux users can use `python3`. The PHP files read the bundled fixtures and write their results beside the scripts. Examples that read a slide element print its observed value and save the same result as JSON.

## **Add a VBA Macro**

Create a presentation with a VBA project and a simple macro module.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\VbaProject;

function addVbaMacro() {
    $presentation = new Presentation();
    try {
        $presentation->setVbaProject(new VbaProject());

        $module = $presentation->getVbaProject()->getModules()->addEmptyModule("Module");
        $module->setSourceCode("Sub Test()\n MsgBox \"Hi\" \nEnd Sub");

        $presentation->save(__DIR__ . '/vba_macro.pptm', SaveFormat::Pptm);
    } finally {
        $presentation->dispose();
    }
}

addVbaMacro();
```

## **Access a VBA Macro**

Retrieve the first module from the VBA project.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;

function accessVbaMacro() {
    $presentation = new Presentation(__DIR__ . '/fixtures/vba_macro.pptm');
    try {
        $firstModule = $presentation->getVbaProject()->getModules()->get_Item(0);
        $value = java_values($firstModule->getName());
        echo json_encode($value, JSON_THROW_ON_ERROR) . PHP_EOL;
        file_put_contents(__DIR__ . '/accessVbaMacro.json', json_encode(['value' => $value], JSON_THROW_ON_ERROR));
    } finally {
        $presentation->dispose();
    }
}

accessVbaMacro();
```

## **Remove a VBA Macro**

Delete a module from the VBA project.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function removeVbaMacro() {
    $presentation = new Presentation(__DIR__ . '/fixtures/vba_macro.pptm');
    try {
        // Assuming there is at least one module in the VBA project.
        $module = $presentation->getVbaProject()->getModules()->get_Item(0);

        $project = $presentation->getVbaProject();
        $project->getModules()->remove($module);
        if (java_values($project->getModules()->size()) === 0) {
            // The supplied file has a single module. Drop the empty project.
            $presentation->setVbaProject(null);
        }

        $presentation->save(__DIR__ . '/vba_macro_removed.pptm', SaveFormat::Pptm);
    } finally {
        $presentation->dispose();
    }
}

removeVbaMacro();
```
