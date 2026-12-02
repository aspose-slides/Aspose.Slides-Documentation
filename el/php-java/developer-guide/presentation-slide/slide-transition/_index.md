---
title: Διαχείριση Μεταβάσεων Διαφανειών σε Παρουσιάσεις με PHP
linktitle: Μετάβαση Διαφάνειας
type: docs
weight: 80
url: /el/php-java/slide-transition/
keywords:
- μετάβαση διαφάνειας
- προσθήκη μετάβασης διαφάνειας
- εφαρμογή μετάβασης διαφάνειας
- προηγμένη μετάβαση διαφάνειας
- μετάβαση Morph
- τύπος μετάβασης
- εφέ μετάβασης
- PowerPoint
- OpenDocument
- παρουσίαση
- PHP
- Aspose.Slides
description: "Εφαρμόστε μεταβάσεις διαφανειών, διαμορφώστε την αυτόματη προώθηση διαφανειών και προσαρμόστε τις μεταβάσεις Morph και άλλες επιδράσεις μετάβασης με το Aspose.Slides για PHP μέσω Java."
---
## **Επισκόπηση**

Οι μεταβάσεις διαφάνειας ελέγχουν πώς εμφανίζονται οι διαφάνειες κατά τη διάρκεια μιας παρουσίασης. Με το Aspose.Slides for PHP μέσω Java, μπορείτε να επιλέξετε μια επίδραση μετάβασης για κάθε διαφάνεια, να διαμορφώσετε την προχωρησή της με κλικ του ποντικιού ή χρονοδιακόπτη, και να ρυθμίσετε επιλογές ειδικές για την επίδραση. Αυτό το άρθρο χρησιμοποιεί παραδείγματα PHP για την εφαρμογή μεταβάσεων, τον καθορισμό ακριβών διάρκειών μετάβασης, τη διαχείριση χρονισμού διαφανειών, και τη δημιουργία μιας μετάβασης Morph μεταξύ δύο διαφανειών. Τα παραδείγματα δείχνουν επίσης πώς να αποθηκεύσετε τις ρυθμίσεις σε αρχείο PPTX.

## **Προσθήκη Μετάβασης Διαφάνειας**

Για να εφαρμόσετε μια μετάβαση, φορτώστε μια παρουσίαση με την κλάση [Presentation](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/) και αποκτήστε πρόσβαση στις ρυθμίσεις μετάβασης της διαφάνειας μέσω του [getSlideShowTransition](https://reference.aspose.com/slides/php-java/aspose.slides/baseslide/#getSlideShowTransition). Χρησιμοποιήστε το [setType](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setType) με μια τιμή από την απαρίθμηση [TransitionType](https://reference.aspose.com/slides/php-java/aspose.slides/transitiontype/), έπειτα αποθηκεύστε την παρουσίαση.

Το παρακάτω παράδειγμα εφαρμόζει μια μετάβαση Circle στην πρώτη διαφάνεια και μια μετάβαση Comb στη δεύτερη. Χρησιμοποιήστε ένα αρχείο `input.pptx` με τουλάχιστον δύο διαφάνειες.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\TransitionType;

$presentation = new Presentation("input.pptx");
try {
    if (java_values($presentation->getSlides()->size()) >= 2) {
        $presentation->getSlides()->get_Item(0)->getSlideShowTransition()->setType(TransitionType::Circle);
        $presentation->getSlides()->get_Item(1)->getSlideShowTransition()->setType(TransitionType::Comb);

        $presentation->save("slide-transitions.pptx", SaveFormat::Pptx);
    } else {
        echo "The input presentation must contain at least two slides." . PHP_EOL;
    }
} finally {
    $presentation->dispose();
}
```

## **Μετάβαση Τροχού**

Η μέθοδος [setSpokes](https://reference.aspose.com/slides/php-java/aspose.slides/wheeltransition/#setSpokes) ελέγχει πόσοι ακτινικοί τομείς αποκαλύπτουν την προορισμένη διαφάνεια. Χρησιμοποιήστε το [setType](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setType) για να επιλέξετε Wheel από την [TransitionType](https://reference.aspose.com/slides/php-java/aspose.slides/transitiontype/), έπειτα καλέστε το [getValue](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getValue) για πρόσβαση στις ρυθμίσεις του [WheelTransition](https://reference.aspose.com/slides/php-java/aspose.slides/wheeltransition/).

Το παράδειγμα δημιουργεί δύο πανομοιότυπα ζεύγη διαφανειών. Κάθε ζεύγος αρχίζει με μια μαύρη διαφάνεια και τελειώνει με μια διαφάνεια που καλύπτεται από ένα χρυσό ορθογώνιο. Η διαφάνεια 2 χρησιμοποιεί ένα spoke και η διαφάνεια 4 χρησιμοποιεί οκτώ. Και οι δύο μεταβάσεις χρησιμοποιούν την ίδια αργή ταχύτητα, ορισμένη με το [setSpeed](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setSpeed), και μια ρητή διάρκεια 8 000 χιλιοσκοπικών, ορισμένη με το [setDuration](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setDuration).

```php
use aspose\slides\BackgroundType;
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;
use aspose\slides\TransitionSpeed;
use aspose\slides\TransitionType;
use java\awt\Color;

$presentation = new Presentation();
try {
    $slides = $presentation->getSlides();
    $width = java_values($presentation->getSlideSize()->getSize()->getWidth());
    $height = java_values($presentation->getSlideSize()->getSize()->getHeight());

    $blackSlide = $slides->get_Item(0);
    $blackSlide->getShapes()->clear();
    $background = $blackSlide->getBackground();
    $background->setType(BackgroundType::OwnBackground);
    $background->getFillFormat()->setFillType(FillType::Solid);
    $black = new Color(0, 0, 0);
    $background->getFillFormat()->getSolidFillColor()->setColor($black);

    $destinationSlide = $slides->addClone($blackSlide);
    $rectangle = $destinationSlide->getShapes()->addAutoShape(ShapeType::Rectangle, 0, 0, $width, $height);
    $rectangle->getFillFormat()->setFillType(FillType::Solid);
    $gold = new Color(255, 215, 0);
    $rectangle->getFillFormat()->getSolidFillColor()->setColor($gold);
    $rectangle->getTextFrame()->setText("Wheel transition");

    $slides->addClone($blackSlide);
    $slides->addClone($destinationSlide);

    foreach ([1 => 1, 3 => 8] as $slideIndex => $spokes) {
        $transition = $slides->get_Item($slideIndex)->getSlideShowTransition();
        $transition->setType(TransitionType::Wheel);
        $transition->getValue()->setSpokes($spokes);
        $transition->setSpeed(TransitionSpeed::Slow);
        $transition->setDuration(8000);
    }

    $presentation->save("wheel-transitions.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

Ανοίξτε την αποθηκευμένη παρουσίαση στο PowerPoint και εκκινήστε τη παρουσίαση. Προχωρήστε από τη διαφάνεια 1 στη διαφάνεια 2 για να δείτε ένα μοναδικό κυκλικό σάρωση. Στη συνέχεια προχωρήστε από τη διαφάνεια 3 στη διαφάνεια 4 για να δείτε οκτώ ακτινικούς τομείς να αποκαλύπτουν το ίδιο ορθογώνιο ταυτόχρονα.

## **Ορισμός Κατεύθυνσης Περνιέρων και Αναπήδησης**

Στην προορισμένη διαφάνεια, καλέστε το [setType](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setType) με `TransitionType::Flythrough` πριν καλέσετε το [getValue](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getValue) για πρόσβαση στις ρυθμίσεις του [FlyThroughTransition](https://reference.aspose.com/slides/php-java/aspose.slides/flythroughtransition/). Ο επιλεγμένος τύπος καθορίζει ποιες ρυθμίσεις είναι διαθέσιμες. Περναιτέτε `In` ή `Out` από την [TransitionInOutDirectionType](https://reference.aspose.com/slides/php-java/aspose.slides/transitioninoutdirectiontype/) στο [setDirection](https://reference.aspose.com/slides/php-java/aspose.slides/flythroughtransition/#setDirection) για να επιλέξετε την κατεύθυνση κίνησης. Δώστε `true` στο [setBounce](https://reference.aspose.com/slides/php-java/aspose.slides/flythroughtransition/#setBounce) για να προσθέσετε αναπήδηση στην κίνηση.

Το παράδειγμα δημιουργεί μια διαφάνεια με ένα ορθογώνιο και μια διαφάνεια με έναν κύκλο, μετά κλωνοποιεί το ζεύγος. Και οι δύο μεταβάσεις χρησιμοποιούν την εσωτερική κατεύθυνση και διαρκούν δύο δευτερόλεπτα. Μόνο η δεύτερη έχει αναπήδηση.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;
use aspose\slides\TransitionInOutDirectionType;
use aspose\slides\TransitionType;

$presentation = new Presentation();
try {
    $source = $presentation->getSlides()->get_Item(0);
    $destination = $presentation->getSlides()->addEmptySlide($source->getLayoutSlide());
    $source->getShapes()->addAutoShape(ShapeType::Rectangle, 50, 100, 240, 150);
    $destination->getShapes()->addAutoShape(ShapeType::Ellipse, 380, 200, 200, 200);

    $presentation->getSlides()->addClone($source);
    $destinationWithBounce = $presentation->getSlides()->addClone($destination);

    foreach ([$destination, $destinationWithBounce] as $slide) {
        $transition = $slide->getSlideShowTransition();
        $transition->setType(TransitionType::Flythrough);
        $transition->setDuration(2000);

        $flythrough = $transition->getValue();
        $flythrough->setDirection(TransitionInOutDirectionType::In);
        $flythrough->setBounce($slide === $destinationWithBounce);
    }

    $presentation->save("flythrough.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

Ανοίξτε το `flythrough.pptx` στο PowerPoint και πατήστε **F5** για να ξεκινήσετε τη παρουσίαση. Προχωρήστε από τη διαφάνεια 1 στη διαφάνεια 2 για να δείτε την κίνηση χωρίς αναπήδηση, μετά από τη διαφάνεια 3 στη διαφάνεια 4 για να τη δείτε με αναπήδηση. Οι στατικές εικόνες διαφανειών δείχνουν μόνο τα σχήματα σε ηρεμία.

![Side-by-side PowerPoint playback of the inward Flythrough transition without a bounce on the left and with a bounce on the right.](flythrough-bounce.gif)

## **Σβήσιμο Μέσα από Μαύρο με τη Μετάβαση Αποκάλυψης**

Ορίστε τον τύπο μετάβασης της προορισμένης διαφάνειας σε Reveal, μετά καλέστε το [setThroughBlack](https://reference.aspose.com/slides/php-java/aspose.slides/revealtransition/#setThroughBlack) στις ρυθμίσεις του [RevealTransition](https://reference.aspose.com/slides/php-java/aspose.slides/revealtransition/). Το παράδειγμα δημιουργεί μια τελεφερίδα πηχάλα (teal) ως πηγή και μια κοραλί (coral) ως προορισμό, μετά κλωνοποιεί και τα δύο. Κάθε ζεύγος χρησιμοποιεί την ίδια δύο‑δευτερόλεπτη μετάβαση Reveal. Μόνο το δεύτερο ζεύγος σβήνει μέσω του μαύρου.

```php
use aspose\slides\BackgroundType;
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;
use aspose\slides\TransitionLeftRightDirectionType;
use aspose\slides\TransitionSpeed;
use aspose\slides\TransitionType;
use java\awt\Color;

$presentation = new Presentation();
try {
    $source = $presentation->getSlides()->get_Item(0);
    $destination = $presentation->getSlides()->addClone($source);

    foreach ([
        [$source, new Color(0, 128, 128), "Source"],
        [$destination, new Color(255, 127, 80), "Destination"],
    ] as [$slide, $color, $label]) {
        $slide->getBackground()->setType(BackgroundType::OwnBackground);
        $slide->getBackground()->getFillFormat()->setFillType(FillType::Solid);
        $slide->getBackground()->getFillFormat()->getSolidFillColor()->setColor($color);

        $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 160, 180, 400, 130);
        $shape->getTextFrame()->setText($label);
        $shape->getTextFrame()->getParagraphs()->get_Item(0)->getPortions()->get_Item(0)->getPortionFormat()->setFontHeight(44);
    }

    $presentation->getSlides()->addClone($source);
    $clonedDestination = $presentation->getSlides()->addClone($destination);
    foreach ([[$destination, false], [$clonedDestination, true]] as [$slide, $throughBlack]) {
        $slide->getSlideShowTransition()->setType(TransitionType::Reveal);
        $slide->getSlideShowTransition()->setSpeed(TransitionSpeed::Slow);
        $slide->getSlideShowTransition()->setDuration(2000);
        $slide->getSlideShowTransition()->getValue()->setDirection(TransitionLeftRightDirectionType::Left);
        $slide->getSlideShowTransition()->getValue()->setThroughBlack($throughBlack);
    }

    $presentation->save("reveal-transitions.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

Ανοίξτε την αποθηκευμένη παρουσίαση στο PowerPoint και ξεκινήστε τη παρουσίαση. Προχωρήστε από τη διαφάνεια 1 στη διαφάνεια 2 για να δείτε το τελεφερίδα πηχάλα να μετατρέπεται άμεσα σε κοραλί. Στη συνέχεια προχωρήστε από τη διαφάνεια 3 στη διαφάνεια 4. Η οθόνη σκοτεινιάζει προσωρινά σχεδόν στο μαύρο πριν εμφανιστεί η διαφάνεια κοραλί. Και οι δύο διαφάνειες διατηρούν τα αρχικά χρώματα φόντου.

Οι γραμμές παρακάτω δείχνουν καρέ από το PowerPoint σε διαστήματα μισού δευτερολέπτου. Συγκρίνετε το μεσαίο καρέ σε κάθε σειρά για να δείτε το εφέ.

![PowerPoint playback with fade through black disabled (top) and enabled (bottom). Only the bottom row passes through near black.](reveal-through-black.png)

## **Προσθήκη Προηγμένης Μετάβασης Διαφάνειας**

Μπορείτε να διαμορφώσετε πόσο χρόνο παραμένει μια διαφάνεια στην οθόνη και αν ένα κλικ του ποντικιού προχωρά τη παρουσίαση. Οι παρακάτω μέθοδοι ελέγχουν αυτή τη συμπεριφορά:

- [setAdvanceOnClick](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setAdvanceOnClick) επιτρέπει στον θεατή να προχωρήσει με κλικ του ποντικιού.
- [setAdvanceAfter](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setAdvanceAfter) ενεργοποιεί αυτόματη προχώρηση.
- [setAdvanceAfterTime](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setAdvanceAfterTime) καθορίζει την καθυστέρηση πριν την αυτόματη προχώρηση, σε χιλιοσκοπικά.

Ενεργοποιήστε και τα δύο, κλικ και χρονομετρημένη προχώρηση, ώστε ο θεατής να μπορεί να προχωρήσει με κλικ ή να περιμένει τον χρονοδιακόπτη. Για να χρησιμοποιήσετε μόνο το χρονοδιακόπτη, δώστε `false` στο [setAdvanceOnClick](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setAdvanceOnClick). Η καθυστέρηση ελέγχει πότε προχωρά η παρουσίαση· δεν ορίζει τη διάρκεια της οπτικής επίδρασης μετάβασης.

Αυτό το παράδειγμα αναθέτει διαφορετικές επιδράσεις στις πρώτες τρεις διαφάνειες και ενεργοποιεί αυτόματη προχώρηση μετά από 3, 5 και 7 δευτερόλεπτα, αντίστοιχα. Τα κλικ του ποντικιού μπορούν επίσης να προχωρήσουν αυτές τις διαφάνειες. Χρησιμοποιήστε ένα αρχείο `input.pptx` με τουλάχιστον τρεις διαφάνειες.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\TransitionType;

$presentation = new Presentation("input.pptx");
try {
    if (java_values($presentation->getSlides()->size()) >= 3) {
        $firstTransition = $presentation->getSlides()->get_Item(0)->getSlideShowTransition();
        $firstTransition->setType(TransitionType::Circle);
        $firstTransition->setAdvanceOnClick(true);
        $firstTransition->setAdvanceAfter(true);
        $firstTransition->setAdvanceAfterTime(3000);

        $secondTransition = $presentation->getSlides()->get_Item(1)->getSlideShowTransition();
        $secondTransition->setType(TransitionType::Comb);
        $secondTransition->setAdvanceOnClick(true);
        $secondTransition->setAdvanceAfter(true);
        $secondTransition->setAdvanceAfterTime(5000);

        $thirdTransition = $presentation->getSlides()->get_Item(2)->getSlideShowTransition();
        $thirdTransition->setType(TransitionType::Zoom);
        $thirdTransition->setAdvanceOnClick(true);
        $thirdTransition->setAdvanceAfter(true);
        $thirdTransition->setAdvanceAfterTime(7000);

        $presentation->save("advanced-transitions.pptx", SaveFormat::Pptx);
    } else {
        echo "The input presentation must contain at least three slides." . PHP_EOL;
    }
} finally {
    $presentation->dispose();
}
```

Για να ελέγξετε εάν η χρονομετρημένη προχώρηση είναι ενεργή, καλέστε το [getAdvanceAfter](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getAdvanceAfter). Μια αποθηκευμένη καθυστέρηση από μόνη της δεν υποδεικνύει ότι ο χρονοδιακόπτης είναι ενεργός.

Το επόμενο παράδειγμα ανοίγει το αρχείο που αποθηκεύτηκε παραπάνω, αναφέρει κάθε ενεργό χρονοδιακόπτη και απενεργοποιεί την αυτόματη προχώρηση για διαφάνειες με καθυστέρηση μεγαλύτερη από δύο δευτερόλεπτα. Ενεργοποιεί τα κλικ του ποντικιού για αυτές τις διαφάνειες και αποθηκεύει τις ενημερωμένες ρυθμίσεις.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("advanced-transitions.pptx");
try {
    for ($slideIndex = 0; $slideIndex < java_values($presentation->getSlides()->size()); $slideIndex++) {
        $slide = $presentation->getSlides()->get_Item($slideIndex);
        $transition = $slide->getSlideShowTransition();

        if (java_values($transition->getAdvanceAfter())) {
            echo "Slide " . java_values($slide->getSlideNumber()) . ": advance after " . java_values($transition->getAdvanceAfterTime()) . " ms." . PHP_EOL;

            if (java_values($transition->getAdvanceAfterTime()) > 2000) {
                $transition->setAdvanceAfter(false);
                $transition->setAdvanceOnClick(true);
            }
        }
    }

    $presentation->save("adjusted-transitions.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Ακριβής Έλεγχος Χρόνου Μετάβασης**

Χρησιμοποιήστε το [setDuration](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setDuration) για να καθορίσετε το ακριβές μήκος μιας επίδρασης μετάβασης σε χιλιοσκοπικά. Η μέθοδος [getSlideShowTransition](https://reference.aspose.com/slides/php-java/aspose.slides/baseslide/#getSlideShowTransition) της διαφάνειας εκθέτει αυτές τις ρυθμίσεις μέσω του [SlideShowTransition](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/):

| Μέθοδος | Σκοπός |
| --- | --- |
| [setDuration](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setDuration) | Ορίζει τη διάρκεια της ίδιας της επίδρασης μετάβασης, σε χιλιοσκοπικά. |
| [setAdvanceAfterTime](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setAdvanceAfterTime) | Ορίζει την καθυστέρηση πριν η διαφάνεια προχωρήσει αυτόματα, σε χιλιοσκοπικά. Δώστε `true` στο [setAdvanceAfter](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setAdvanceAfter) για να ενεργοποιήσετε αυτόν τον χρονοδιακόπτη. |
| [setSpeed](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setSpeed) | Επιλέγει μια προ‑ορισμένη κατηγορία ταχύτητας από το [TransitionSpeed](https://reference.aspose.com/slides/php-java/aspose.slides/transitionspeed/): Slow, Medium ή Fast. Χρησιμοποιείται όταν δεν έχει καθοριστεί ακριβής διάρκεια. |

Το [setDuration](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setDuration) ελέγχει μόνο την επίδραση της μετάβασης· δεν καθορίζει πόσο χρόνο παραμένει ορατή η διαφάνεια. Διαμορφώστε την αυτόματη καθυστέρηση προχώρησης ξεχωριστά. Όταν δεν έχει οριστεί ρητή διάρκεια, το Aspose.Slides υπολογίζει τη διάρκεια του εφέ από τον τύπο της μετάβασης και την τιμή του [getSpeed](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getSpeed).

<!-- visual-explanation:slide-transition:start -->
[![Separate bars identify the 750‑ms transition duration and 5,000‑ms automatic advancement setting.](visual-slide-transition-1f705a740cf6.svg)](visual-slide-transition-1f705a740cf6.svg)

*The shared example gives each slide a 750‑ms Fade transition and separately enables automatic advancement at 5,000 ms. Transition duration controls the effect; advancement controls when to leave the slide. These bars are schematic settings, not a measured combined timeline.*
<!-- visual-explanation:slide-transition:end -->

### **Εφαρμογή της Ίδιας Διάρκειας σε Όλες τις Διαφάνειες**

Για συνεπή ρυθμό, εφαρμόστε την ίδια επίδραση και ακριβή διάρκεια σε κάθε διαφάνεια. Αυτό το παράδειγμα φορτώνει το `input.pptx`, επιλέγει Fade από την [TransitionType](https://reference.aspose.com/slides/php-java/aspose.slides/transitiontype/), και δίνει σε κάθε μετάβαση διάρκεια 750 χιλιοσκοπικών. Ενεργοποιεί ξεχωριστά αυτόματη προχώρηση μετά από 5 000 χιλιοσκοπικά και απενεργοποιεί την προχώρηση με κλικ ποντικιού, έπειτα αποθηκεύει το αποτέλεσμα ως PPTX.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\TransitionType;

$presentation = new Presentation("input.pptx");
try {
    for ($slideIndex = 0; $slideIndex < java_values($presentation->getSlides()->size()); $slideIndex++) {
        $slide = $presentation->getSlides()->get_Item($slideIndex);
        $transition = $slide->getSlideShowTransition();
        $transition->setType(TransitionType::Fade);
        $transition->setDuration(750);

        // Διαμόρφωση αυτόματης προώθησης ανεξάρτητα από τη διάρκεια της επίδρασης.
        $transition->setAdvanceAfter(true);
        $transition->setAdvanceAfterTime(5000);
        $transition->setAdvanceOnClick(false);
    }

    $presentation->save("precise-transitions.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

### **Ορισμός Διαφορετικών Διάρκειων για Ατομικές Διαφάνειες**

Διαφάνειες μπορούν να έχουν διαφορετικές διάρκειες εφέ. Για παράδειγμα, χρησιμοποιήστε μια σύντομη μετάβαση για μια διαφάνεια τίτλου και μια πιο μακρά για μια εισαγωγή ενότητας. Αυτό το παράδειγμα ορίζει 500 χιλιοσκοπικά για την πρώτη διαφάνεια και 1 200 χιλιοσκοπικά για τη δεύτερη. Χρησιμοποιήστε ένα αρχείο `input.pptx` με τουλάχιστον δύο διαφάνειες.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\TransitionType;

$presentation = new Presentation("input.pptx");
try {
    if (java_values($presentation->getSlides()->size()) >= 2) {
        $firstTransition = $presentation->getSlides()->get_Item(0)->getSlideShowTransition();
        $firstTransition->setType(TransitionType::Fade);
        $firstTransition->setDuration(500);

        $secondTransition = $presentation->getSlides()->get_Item(1)->getSlideShowTransition();
        $secondTransition->setType(TransitionType::Push);
        $secondTransition->setDuration(1200);

        $presentation->save("individual-transition-durations.pptx", SaveFormat::Pptx);
    } else {
        echo "The input presentation must contain at least two slides." . PHP_EOL;
    }
} finally {
    $presentation->dispose();
}
```

### **Συντονισμός Μεταβάσεων με Κινούμενη Έξοδο**

Όταν προετοιμάζετε ένα [animated GIF](/slides/el/php-java/convert-powerpoint-to-animated-gif/), μια [HTML5 presentation](/slides/el/php-java/export-to-html5/), ή ένα [video](/slides/el/php-java/convert-powerpoint-to-video/), ορίστε ακριβείς διάρκειες μεταβάσεων πριν την εξαγωγή για να ταιριάζουν με τον επιθυμητό ρυθμό. Για παράδειγμα, χρησιμοποιήστε ένα fade 600 ms μεταξύ σκηνών και προσαρμόστε ξεχωριστά την καθυστέρηση προχώρησης κάθε διαφάνειας ώστε να υπάρχει χρόνος για αφήγηση ή περιεχόμενο.

Για GIF και βίντεο, συντονίστε το ρυθμό καρέ εξόδου με τη διάρκεια του εφέ: 600 ms αντιστοιχούν σε 18 καρέ στα 30 fps. Στο HTML5, ενεργοποιήστε τις κινούμενες μεταβάσεις στις ρυθμίσεις εξόδου. Ελέγξτε τις υποστηριζόμενες επιδράσεις και επιλογές χρονισμού του επιλεγμένου φορμά εξόδου, και προεπισκοπήστε το αποτέλεσμα για να βεβαιωθείτε για το συγχρονισμό.

### **Ανάγνωση Υπάρχουσας Διάρκειας Μετάβασης**

Καλέστε το [getDuration](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getDuration) πριν τροποποιήσετε τη μετάβαση για να διαπιστώσετε εάν αποθηκεύεται ρητή τιμή. Μία τιμή `-1` σημαίνει ότι δεν έχει οριστεί ρητή διάρκεια· μια μη αρνητική τιμή δηλώνει την αποθηκευμένη διάρκεια σε χιλιοσκοπικά. Η μη ορισμένη τιμή δεν είναι η υπολογισμένη διάρκεια αναπαραγωγής: το Aspose.Slides χρησιμοποιεί τον τύπο της μετάβασης και την τιμή του [getSpeed](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getSpeed) για να προσδιορίσει αυτή τη διάρκεια. Ο καθορισμός ενός τύπου μετάβασης μπορεί να αρχικοποιήσει διάρκεια, γι’ αυτό εξετάστε πρώτα τις αρχικές ρυθμίσεις.

```php
use aspose\slides\Presentation;

$presentation = new Presentation("input.pptx");
try {
    for ($slideIndex = 0; $slideIndex < java_values($presentation->getSlides()->size()); $slideIndex++) {
        $slide = $presentation->getSlides()->get_Item($slideIndex);
        $transition = $slide->getSlideShowTransition();
        $duration = java_values($transition->getDuration());

        if ($duration >= 0) {
            echo "Slide " . java_values($slide->getSlideNumber()) . ": stored transition duration is " . $duration . " ms." . PHP_EOL;
        } else {
            echo "Slide " . java_values($slide->getSlideNumber()) . ": no explicit duration; timing depends on transition type " . java_values($transition->getType()) . " and speed " . java_values($transition->getSpeed()) . "." . PHP_EOL;
        }
    }
} finally {
    $presentation->dispose();
}
```

## **Μετάβαση Morph**

Η μετάβαση Morph κινούμενες αλλαγές μεταξύ αντικειμένων σε διαδοχικές διαφάνειες. Για να δημιουργήσετε ένα απλό εφέ Morph, κλωνοποιήστε μια διαφάνεια, μετακινήστε ή αλλάξτε το μέγεθος ενός αντικειμένου στο κλώνος, και εφαρμόστε τη μετάβαση Morph στη δεύτερη διαφάνεια. Αυτό δίνει στα αντίστοιχα αντικείμενα την δυνατότητα να κινούνται μεταξύ των αρχικών και τροποποιημένων καταστάσεων.

Το παρακάτω παράδειγμα δημιουργεί μια διαφάνεια με ένα ορθογώνιο κειμένου, κλωνοποιεί τη διαφάνεια, και αλλάζει τη θέση και το μέγεθος του ορθογωνίου στο κλώνο. Στη συνέχεια επιλέγει Morph από την [TransitionType](https://reference.aspose.com/slides/php-java/aspose.slides/transitiontype/) για τη δεύτερη διαφάνεια. Ανοίξτε το αποθηκευμένο αρχείο σε προβολέα παρουσίασης που υποστηρίζει Morph για να δείτε το εφέ κατά τη διάρκεια της παρουσίασης.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;
use aspose\slides\TransitionType;

$presentation = new Presentation();
try {
    $firstSlide = $presentation->getSlides()->get_Item(0);
    $rectangle = $firstSlide->getShapes()->addAutoShape(ShapeType::Rectangle, 100, 100, 400, 100);
    $rectangle->getTextFrame()->setText("Morph transition");

    $secondSlide = $presentation->getSlides()->addClone($firstSlide);
    $movedRectangle = $secondSlide->getShapes()->get_Item(0);
    $movedRectangle->setX(java_values($movedRectangle->getX()) + 100);
    $movedRectangle->setY(java_values($movedRectangle->getY()) + 50);
    $movedRectangle->setWidth(java_values($movedRectangle->getWidth()) - 200);
    $movedRectangle->setHeight(java_values($movedRectangle->getHeight()) - 10);

    $secondSlide->getSlideShowTransition()->setType(TransitionType::Morph);

    $presentation->save("morph-transition.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Τύποι Μετάβασης Morph**

Η απαρίθμηση [TransitionMorphType](https://reference.aspose.com/slides/php-java/aspose.slides/transitionmorphtype/) ελέγχει πώς το Morph ταιριάζει και κινεί το περιεχόμενο:

- [ByObject](https://reference.aspose.com/slides/php-java/aspose.slides/transitionmorphtype/#ByObject) αντιμετωπίζει κάθε σχήμα ως ολόκληρο αντικείμενο.
- [ByWord](https://reference.aspose.com/slides/php-java/aspose.slides/transitionmorphtype/#ByWord) κινεί το κείμενο ταιριάζοντας λέξεις όπου είναι δυνατόν.
- [ByChar](https://reference.aspose.com/slides/php-java/aspose.slides/transitionmorphtype/#ByChar) κινεί το κείμενο ταιριάζοντας χαρακτήρες όπου είναι δυνατόν.

Χρησιμοποιήστε το [setType](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setType) για να επιλέξετε Morph πριν προσπελάσετε το [getValue](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getValue). Η τιμή παρέχει τότε ένα αντικείμενο [MorphTransition](https://reference.aspose.com/slides/php-java/aspose.slides/morphtransition/), του οποίου η μέθοδος [setMorphType](https://reference.aspose.com/slides/php-java/aspose.slides/morphtransition/#setMorphType) επιλέγει τη λειτουργία αντιστοίχισης.

Αυτό το παράδειγμα ανοίγει την παρουσίαση που δημιουργήθηκε στην προηγούμενη ενότητα και διαμορφώνει τη δεύτερη διαφάνεια να χρησιμοποιεί Morph με βάση τις λέξεις.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\TransitionMorphType;
use aspose\slides\TransitionType;

$presentation = new Presentation("morph-transition.pptx");
try {
    if (java_values($presentation->getSlides()->size()) >= 2) {
        $transition = $presentation->getSlides()->get_Item(1)->getSlideShowTransition();
        $transition->setType(TransitionType::Morph);
        $morphTransition = $transition->getValue();

        if (!java_is_null($morphTransition)) {
            $morphTransition->setMorphType(TransitionMorphType::ByWord);
            $presentation->save("morph-by-word.pptx", SaveFormat::Pptx);
        } else {
            echo "Morph transition options are unavailable." . PHP_EOL;
        }
    } else {
        echo "The input presentation must contain at least two slides." . PHP_EOL;
    }
} finally {
    $presentation->dispose();
}
```

## **Ορισμός Επιπτώσεων Μετάβασης**

Κάποιες μεταβάσεις εκθέτουν πρόσθετες επιλογές, όπως κατεύθυνση ή αν η επίδραση ξεκινά από μαύρη οθόνη. Οι διαθέσιμες επιλογές εξαρτώνται από τη μετάβαση που επιλέγεται με το [setType](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setType). Ορίστε πρώτα τον τύπο, μετά χρησιμοποιήστε το κατάλληλο αντικείμενο μετάβασης από το [getValue](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getValue).

Το παρακάτω παράδειγμα εφαρμόζει μια μετάβαση Cut στην πρώτη διαφάνεια του `input.pptx`. Καλεί το [setFromBlack](https://reference.aspose.com/slides/php-java/aspose.slides/optionalblacktransition/#setFromBlack) μέσω του [OptionalBlackTransition](https://reference.aspose.com/slides/php-java/aspose.slides/optionalblacktransition/) ώστε η μετάβαση να ξεκινά από μαύρη οθόνη.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\TransitionType;

$presentation = new Presentation("input.pptx");
try {
    $transition = $presentation->getSlides()->get_Item(0)->getSlideShowTransition();
    $transition->setType(TransitionType::Cut);
    $cutTransition = $transition->getValue();

    if (!java_is_null($cutTransition)) {
        $cutTransition->setFromBlack(true);
        $presentation->save("cut-from-black.pptx", SaveFormat::Pptx);
    } else {
        echo "Cut transition options are unavailable." . PHP_EOL;
    }
} finally {
    $presentation->dispose();
}
```

## **ΣΥΧΝΑ ΕΡΩΤΗΜΑΤΑ**

**Μπορώ να ελέγξω την ταχύτητα αναπαραγωγής μιας μετάβασης διαφάνειας;**

Ναι. Προτιμήστε το [setDuration](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setDuration) όταν χρειάζεστε ακριβή διάρκεια εφέ σε χιλιοσκοπικά. Χρησιμοποιήστε το [setSpeed](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setSpeed) όταν αρκεί μια προ‑ορισμένη κατηγορία [TransitionSpeed](https://reference.aspose.com/slides/php-java/aspose.slides/transitionspeed/) — Slow, Medium ή Fast — και δεν έχει οριστεί ρητή διάρκεια. Αυτές οι ρυθμίσεις ελέγχουν την επίδραση της μετάβασης ανεξάρτητα από την καθυστέρηση αυτόματης προχώρησης.

**Μπορώ να προσθέσω ήχο σε μια μετάβαση και να τον επαναλαμβάνω;**

Ναι. Ανάθεσε ενσωματωμένο ήχο με το [setSound](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setSound), δώσε το StartSound από την απαρίθμηση [TransitionSoundMode](https://reference.aspose.com/slides/php-java/aspose.slides/transitionsoundmode/) στο [setSoundMode](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setSoundMode), και ενεργοποίησε το [setSoundLoop](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setSoundLoop) με `true`. Ο ήχος επαναλαμβάνεται μέχρι το επόμενο ηχητικό γεγονός στην παρουσίαση.

**Ποιος είναι ο γρήγορος τρόπος για να εφαρμόσω την ίδια μετάβαση σε κάθε διαφάνεια;**

Διέλθετε μέσω της συλλογής [getSlides](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/#getSlides) της παρουσίασης και καλέστε το [setType](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setType) με την ίδια τιμή για τη μετάβαση κάθε διαφάνειας. Ορίστε τυχόν χρονικές και εφέ επιλογές στον ίδιο βρόχο για να διατηρήσετε τη συμπεριφορά συνεπή σε όλες τις διαφάνειες.

**Πώς μπορώ να ελέγξω ποια μετάβαση είναι τρέχουσα σε μια διαφάνεια;**

Καλέστε το [getType](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getType) στο αποτέλεσμα του [getSlideShowTransition](https://reference.aspose.com/slides/php-java/aspose.slides/baseslide/#getSlideShowTransition) της διαφάνειας. Επιστρέφει μια τιμή από την απαρίθμηση [TransitionType](https://reference.aspose.com/slides/php-java/aspose.slides/transitiontype/); None σημαίνει ότι δεν έχει εφαρμοστεί καμία μετάβαση.