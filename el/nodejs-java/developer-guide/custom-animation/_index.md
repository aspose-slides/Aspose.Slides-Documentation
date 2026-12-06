---
title: Δημιουργία και Τροποποίηση Προσαρμοσμένων Συμπεριφορών Κίνησης σε JavaScript
linktitle: Προσαρμοσμένη Κίνηση
type: docs
weight: 151
url: /el/nodejs-java/custom-animation/
keywords:
- προσαρμοσμένη κίνηση
- συμπεριφορά κίνησης
- διαδρομή κίνησης
- PowerPoint
- παρουσίαση
- Node.js
- JavaScript
- Aspose.Slides
description: "Δημιουργήστε, ελέγξτε και τροποποιήστε προσαρμοσμένες συμπεριφορές κίνησης και επεξεργάσιμες διαδρομές κίνησης σε παρουσιάσεις PowerPoint με το Aspose.Slides για Node.js μέσω Java."
---
## **Επισκόπηση**

Οι προσαρμοσμένες συμπεριφορές κίνησης σάς επιτρέπουν να ελέγχετε μεμονωμένες ενέργειες μέσα σε ένα εφέ κίνησης, όπως η αλλαγή χρώματος, η περιστροφή σχήματος ή η ακολουθία επεξεργάσιμης διαδρομής κίνησης. Αυτός ο οδηγός δείχνει πώς να δημιουργήσετε και να συνδυάσετε συμπεριφορές, να ρυθμίσετε το χρονισμό τους, να ελέγξετε και να τροποποιήσετε υπάρχουσες κινήσεις και να επαληθεύσετε ότι οι ιδιότητές τους διατηρούνται μετά την αποθήκευση και το άνοιγμα ξανά μιας παρουσίασης.

Για προορισμένα εφέ και ενεργοποίηση με κλικ, δείτε [Κίνηση Σχήματος](/slides/el/nodejs-java/shape-animation/).

## **Κατανόηση του Μοντέλου Κίνησης**

Μια κίνηση οργανώνεται ως **Timeline → Sequence → Effect → Behaviors**:

- Η μέθοδος [getTimeline](https://reference.aspose.com/slides/nodejs-java/aspose.slides/baseslide/#getTimeline) επιστρέφει τη χρονογραμμή της διαφάνειας, η οποία περιέχει την κύρια ακολουθία και τις διαδραστικές ακολουθίες.
- Μια [Sequence](https://reference.aspose.com/slides/nodejs-java/aspose.slides/sequence/) περιέχει εφέ, πιθανόν με διαφορετικά σχήματα-στόχους.
- Ένα [Effect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effect/) προσδιορίζει το σχήμα-στόχο, το preset, τον υποτύπο και το χρονισμό του εφέ.
- Η συλλογή που επιστρέφει το [Effect.getBehaviors](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effect/#getBehaviors) περιλαμβάνει τις ενέργειες που υλοποιούν το εφέ: αλλαγή χρώματος, μετακίνηση, περιστροφή, ορισμός ιδιότητας κ.λπ.

## **Δημιουργία Μεμονωμένων Συμπεριφορών**

Καλέστε το [Sequence.addEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/sequence/#addEffect) για να δημιουργήσετε ένα εφέ και να αποκτήσετε πρόσβαση στη συλλογή [getBehaviors](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effect/#getBehaviors). Ένα preset μπορεί να γεμίσει αυτόματα τη συλλογή. Κρατήστε τις ενέργειές του όταν επεκτείνετε το preset ή χρησιμοποιήστε το [clear](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/#clear) όταν προοριζόμενα τις αντικαθιστάτε.

[BehaviorFactory](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/) δημιουργεί τους οκτώ τύπους συμπεριφοράς που φαίνονται παρακάτω. Η κίνηση καλύπτεται στο [Δημιουργία Διαδρομής Κίνησης](#build-a-motion-path). Κάθε απόσπασμα περιλαμβάνει τις εισαγωγές του module του και μπορεί να τρέξει ως script Node.js με τα πακέτα `aspose.slides.via.java` και `java` εγκατεστημένα. Εκτελέστε τα παραδείγματα δημιουργίας αρχείων πριν από τα παραδείγματα ανάγνωσης των εξόδων τους. Τα παραδείγματα επεξεργασίας αναφέρουν ποιο αρχείο εξόδου χρησιμοποιούν.

### **Περιστροφή**

Χρησιμοποιήστε το [createRotationEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createRotationEffect) για να δημιουργήσετε μια περιστροφή. Το [getBy](https://reference.aspose.com/slides/nodejs-java/aspose.slides/rotationeffect/#getBy) ορίζει μια σχετική γωνία σε μοίρες· τα [getFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/rotationeffect/#getFrom) και [getTo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/rotationeffect/#getTo) ορίζουν τα άκρα.

Το παράδειγμα ξεκινά με ένα εφέ Spin, αντικαθιστά τις προεπιλεγμένες ενέργειές του με μία συμπεριφορά περιστροφής και δίνει σε αυτήν διάρκεια δύο δευτερολέπτων. Μία σχετική γωνία 90 μοιρών εκφράζει μια τέταρτη στροφή από την αρχική προσανατολισμό του σχήματος, οπότε δεν χρειάζεται ρητή αρχική γωνία.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 100, 160, 80);

    const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.Spin, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    const factory = new aspose.slides.BehaviorFactory();
    const rotation = factory.createRotationEffect();
    rotation.setBy(90);
    rotation.getTiming().setDuration(2);

    effect.getBehaviors().add(rotation);

    presentation.save("rotation.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`rotation.pptx` περιέχει ένα σχήμα και μία συμπεριφορά περιστροφής. Τα παραδείγματα συλλογής, χρονισμού και επεξεργασίας περιστροφής παρακάτω χρησιμοποιούν αυτό το αρχείο.

### **Κλιμάκωση**

Χρησιμοποιήστε το [createScaleEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createScaleEffect) με ποσοστά X/Y: τα [getFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/scaleeffect/#getFrom) και [getTo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/scaleeffect/#getTo) περιγράφουν το αρχικό και το τελικό μέγεθος, ενώ το [getBy](https://reference.aspose.com/slides/nodejs-java/aspose.slides/scaleeffect/#getBy) περιγράφει μια σχετική αλλαγή. Εδώ, 100 σημαίνει το αρχικό μέγεθος.

Το παράδειγμα αυξάνει και τις δύο διαστάσεις από 100 % σε 125 % σε δύο δευτερόλεπτα. Η χρήση ίσων οριζόντιων και κάθετων ποσοστών διατηρεί τις αναλογίες του σχήματος· διαφορετικά ποσοστά θα τεντώσουν τη μία διάσταση περισσότερο από την άλλη.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 100, 160, 80);

    const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.GrowShrink, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    const factory = new aspose.slides.BehaviorFactory();
    const scale = factory.createScaleEffect();
    scale.setFrom(java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(100), java.newFloat(100)));
    scale.setTo(java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(125), java.newFloat(125)));
    scale.getTiming().setDuration(2);

    effect.getBehaviors().add(scale);

    presentation.save("scale.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Χρώμα**

Επιλέξτε πώς το PowerPoint παρεμβάλλει μεταξύ των χρωμάτων γεμίσματος [getFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/coloreffect/#getFrom) και [getTo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/coloreffect/#getTo) με το [ColorEffect.setColorSpace](https://reference.aspose.com/slides/nodejs-java/aspose.slides/coloreffect/#setColorSpace). Το [ColorSpace.RGB](https://reference.aspose.com/slides/nodejs-java/aspose.slides/colorspace/#RGB) παρεμβάλλει τα κανάλια κόκκινο, πράσινο και μπλε. Το HSL χρησιμοποιεί απόχρωση, κορεσμό και φωτεινότητα. Για HSL, το [ColorEffect.setDirection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/coloreffect/#setDirection) επιλέγει τη διαδρομή [clockwise or counterclockwise](https://reference.aspose.com/slides/nodejs-java/aspose.slides/colordirection/) γύρω από τον χρωματικό τροχό. Και οι δύο κατευθύνσεις παίζουν από το αρχικό χρώμα στο τελικό, ενώ το σχήμα παραμένει στη θέση του.

Το παράδειγμα χρησιμοποιεί το [createColorEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createColorEffect) για να κινήσει το γέμισμα τριών ορθογωνίων από κόκκινο σε μπλε. Και τα τρία ξεκινούν μαζί και τρέχουν για έξι δευτερόλεπτα.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const factory = new aspose.slides.BehaviorFactory();

    const red = java.getStaticFieldValue("java.awt.Color", "RED");
    const blue = java.getStaticFieldValue("java.awt.Color", "BLUE");
    const labels = ["RGB", "HSL clockwise", "HSL counterclockwise"];
    const spaces = [aspose.slides.ColorSpace.RGB, aspose.slides.ColorSpace.HSL, aspose.slides.ColorSpace.HSL];
    const directions = [aspose.slides.ColorDirection.Clockwise, aspose.slides.ColorDirection.Clockwise, aspose.slides.ColorDirection.CounterClockwise];

    let x = 30;
    for (let i = 0; i < labels.length; i++) {
        const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, x, 190, 210, 120);
        shape.addTextFrame(labels[i]);
        shape.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
        shape.getFillFormat().getSolidFillColor().setColor(red);

        const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.ChangeFillColor, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.WithPrevious);
        effect.getBehaviors().clear();

        const color = factory.createColorEffect();
        color.getProperties().add(aspose.slides.BehaviorProperty.getFillColor().getValue());
        color.getFrom().setColor(red);
        color.getTo().setColor(blue);
        color.setColorSpace(spaces[i]);
        color.setDirection(directions[i]);
        color.getTiming().setDuration(6);
        effect.getBehaviors().add(color);

        x += 225;
    }

    presentation.save("color-spaces.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Ανοίξτε το `color-spaces.pptx` στο PowerPoint και πατήστε **F5** για να ξεκινήσει η παρουσίαση. Παρακολουθήστε τα γέμισματα στη μέση της μετάβασης. Το ορθογώνιο RGB περνάει από σκούρο μωβ, το HSL με τη φορά του ρολογιού περνάει από πράσινο, και το HSL αντίθετης φοράς περνάει από φωτεινό ματζέντα.

![Τρία ορθογώνια που αλλάζουν από κόκκινο σε μπλε στο PowerPoint μέσω σκούρου μωβ, πράσινου και ματζέντα αντίστοιχα.](color-spaces.gif)

### **Φιλτράρισμα**

Χρησιμοποιήστε το [createFilterEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createFilterEffect) για να επιλέξετε ένα wipe. Τα [getType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/filtereffect/#getType), [getSubtype](https://reference.aspose.com/slides/nodejs-java/aspose.slides/filtereffect/#getSubtype) και [getReveal](https://reference.aspose.com/slides/nodejs-java/aspose.slides/filtereffect/#getReveal) προσδιορίζουν το φίλτρο, την κατεύθυνση και εάν θα αποκαλύψουν ή θα κρύψουν το σχήμα.

Αυτό το παράδειγμα ρυθμίζει ένα wipe δύο δευτερολέπτων που αποκαλύπτει το σχήμα με υποτύπο κατεύθυνσης δεξιά. Οι ρυθμίσεις του φίλτρου ανήκουν στη συμπεριφορά μέσα στο εφέ, επομένως διαμορφώνονται αφού αφαιρεθούν οι αρχικές ενέργειες του preset.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 100, 160, 80);

    const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.Wipe, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    const factory = new aspose.slides.BehaviorFactory();
    const filter = factory.createFilterEffect();
    filter.setType(aspose.slides.FilterEffectType.Wipe);
    filter.setSubtype(aspose.slides.FilterEffectSubtype.Right);
    filter.setReveal(aspose.slides.FilterEffectRevealType.In);
    filter.getTiming().setDuration(2);

    effect.getBehaviors().add(filter);

    presentation.save("filter.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Ιδιότητα**

Χρησιμοποιήστε το [createPropertyEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createPropertyEffect) για να κινήσετε την απενεδρία (opacity). Τα [getFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/propertyeffect/#getFrom), [getTo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/propertyeffect/#getTo) και [getBy](https://reference.aspose.com/slides/nodejs-java/aspose.slides/propertyeffect/#getBy) είναι συμβολοσειρές που ερμηνεύονται μέσω των [getValueType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/propertyeffect/#getValueType) και [getCalcMode](https://reference.aspose.com/slides/nodejs-java/aspose.slides/propertyeffect/#getCalcMode). Επιλέξτε άκρα ή σχετικό offset αντί να ορίσετε και τα τρία ακατάσχετα.

Εδώ, το επιλεγμένο χαρακτηριστικό είναι η απενεδρία, και οι αριθμητικές συμβολοσειρές αντιπροσωπεύουν αλλαγή από 25 % απενεδρίας σε πλήρη απενεδρία. Η γραμμική παρεμβολή περιγράφει μια ομαλή αλλαγή μεταξύ των τιμών. Όταν προσαρμόζετε αυτό το παράδειγμα σε άλλο χαρακτηριστικό, επιλέξτε τύπο τιμής και τιμές άκρων κατάλληλες για το χαρακτηριστικό.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 100, 160, 80);

    const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.Fade, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    const factory = new aspose.slides.BehaviorFactory();
    const property = factory.createPropertyEffect();
    property.getProperties().add(aspose.slides.BehaviorProperty.getStyleOpacity().getValue());
    property.setValueType(aspose.slides.PropertyValueType.Number);
    property.setCalcMode(aspose.slides.PropertyCalcModeType.Linear);
    property.setFrom("0.25");
    property.setTo("1");
    property.getTiming().setDuration(2);

    effect.getBehaviors().add(property);

    presentation.save("property.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Ορισμός**

Χρησιμοποιήστε το [createSetEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createSetEffect) για να ορίσετε την ορατότητα μέσω του [getTo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/seteffect/#getTo). Μία συμπεριφορά set δεν παρεμβάλλει μεταξύ των άκρων.

Το παράδειγμα επιλέγει το χαρακτηριστικό ορατότητας και θέτει τη συμβολοσειρά `visible` όταν εκτελείται η συμπεριφορά. Το ορθογώνιο είναι ήδη ορατό σε αυτή την ελάχιστη παρουσίαση, οπότε η ανάθεση ίσως να μην παράγει εμφανή οπτική αλλαγή από μόνη της. Μια τέτοια ενέργεια είναι χρήσιμη ως μέρος ενός μεγαλύτερου εφέ που ελέγχει επίσης πότε το σχήμα κρύβεται ή γίνεται ορατό.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 100, 160, 80);

    const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.Appear, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    const factory = new aspose.slides.BehaviorFactory();
    const set = factory.createSetEffect();
    set.getProperties().add(aspose.slides.BehaviorProperty.getStyleVisibility().getValue());
    set.setTo("visible");

    effect.getBehaviors().add(set);

    presentation.save("set.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Εντολή**

Χρησιμοποιήστε το [createCommandEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createCommandEffect) και διαμορφώστε τα [getType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/commandeffect/#getType), [getCommandString](https://reference.aspose.com/slides/nodejs-java/aspose.slides/commandeffect/#getCommandString) και [getShapeTarget](https://reference.aspose.com/slides/nodejs-java/aspose.slides/commandeffect/#getShapeTarget). Τοποθετήστε μια εγγραφή WAV με όνομα `sample.wav` στον τρέχοντα φάκελο. Αυτό το παράδειγμα την ενσωματώνει με το [addAudioFrameEmbedded](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addAudioFrameEmbedded) και προσθέτει εντολή αναπαραγωγής στο audio frame.

Το audio frame είναι τόσο ο στόχος του εφέ όσο και του εντολής. Αυτό συνδέει το αίτημα αναπαραγωγής με την ενσωματωμένη εγγραφή· μια αλφαριθμητική εντολή από μόνη της δεν προσδιορίζει ποιο αντικείμενο πολυμέσων θα ελεγχθεί. Το εφέ ρυθμίζεται να ξεκινά με κλικ κατά τη διάρκεια της παρουσίασης.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const audioStream = java.newInstanceSync("java.io.FileInputStream", "sample.wav");
    try {
        const audioFrame = slide.getShapes().addAudioFrameEmbedded(100, 100, 40, 40, audioStream);

        const effect = slide.getTimeline().getMainSequence().addEffect(audioFrame, aspose.slides.EffectType.MediaPlay, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
        effect.getBehaviors().clear();

        const factory = new aspose.slides.BehaviorFactory();
        const command = factory.createCommandEffect();
        command.setType(java.newByte(aspose.slides.CommandEffectType.Call));
        command.setCommandString("play");
        command.setShapeTarget(audioFrame);

        effect.getBehaviors().add(command);

        presentation.save("command.pptx", aspose.slides.SaveFormat.Pptx);
    } finally {
        audioStream.close();
    }
} finally {
    presentation.dispose();
}
```

Η αποθήκευση αποθηκεύει την εντολή στο `command.pptx`; δεν αναπαράγει την εγγραφή. Για αναπαραγωγή απαιτείται πρόγραμμα παρουσίασης που υποστηρίζει την εντολή και το μέσο-στόχο της.

## **Διαχείριση Συλλογής Συμπεριφορών**

Η [BehaviorCollection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/) υποστηρίζει τις μεθόδους [add](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/#add), [insert](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/#insert), [remove](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/#remove) και [removeAt](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/#removeAt). Αυτό το παράδειγμα ανοίγει το `rotation.pptx`, προσθέτει κλιμάκωση, τη μετακινεί πριν από την περιστροφή και αφαιρεί την περιστροφή. Η αφαίρεση και η επαναεισαγωγή του ίδιου αντικειμένου αλλάζει τη θέση του στην αποθήκευση χωρίς να δημιουργηθεί αντίγραφο.

Η ακολουθία επεξεργασιών αλλάζει τη συλλογή από περιστροφή–κλιμάκωση σε κλιμάκωση–περιστροφή, και στη συνέχεια μόνο σε κλιμάκωση. Οι δείκτες αναφέρονται στην τρέχουσα συλλογή, έτσι η αφαίρεση χρησιμοποιεί το νέο δείκτη της περιστροφής μετά την αναδιάταξη. Η τελική απαρίθμηση επιβεβαιώνει ποια συμπεριφορά θα αποθηκευτεί.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("rotation.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    const behaviors = effect.getBehaviors();

    const factory = new aspose.slides.BehaviorFactory();
    const scale = factory.createScaleEffect();
    scale.setTo(java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(125), java.newFloat(125)));
    scale.getTiming().setDuration(2);

    behaviors.add(scale);

    behaviors.remove(scale);
    behaviors.insert(0, scale);
    behaviors.removeAt(1);

    for (let i = 0; i < behaviors.getCount(); i++) {
        const behavior = behaviors.get_Item(i);
        console.log(behavior.getClass().getSimpleName());
    }

    presentation.save("collection-edited.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Το αποτέλεσμα είναι `ScaleEffect`: μένει μόνο η κλιμάκωση. Η σειρά της συλλογής δεν προγραμματίζει αυτόματα τις συμπεριφορές τη μία μετά την άλλη. Καθαρίστε τη συλλογή μόνο όταν αντικαθιστάτε όλες τις ενέργειές της.

## **Διαμόρφωση Χρονισμού Συμπεριφοράς**

Η μέθοδος [Behavior.getTiming](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behavior/#getTiming) εκθέτει το [Timing](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/), ανεξάρτητα από το [Effect.getTiming](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effect/#getTiming). Ο χρονισμός του εφέ προγραμματίζει το περιβάλλον εφέ· ο χρονισμός της συμπεριφοράς περιγράφει μια ενέργεια μέσα σε αυτό.

### **Ορισμός Διάρκειας, Καθυστέρησης, Επανάληψης και Επιτάχυνσης**

Ανοίξτε το `rotation.pptx` και ορίστε τη διάρκεια ([getDuration](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getDuration)) και την καθυστέρηση ενεργοποίησης ([getTriggerDelayTime](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getTriggerDelayTime)) σε δευτερόλεπτα, έπειτα ρυθμίστε τον αριθμό επαναλήψεων με το [setRepeatCount](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#setRepeatCount). Τα [getAccelerate](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getAccelerate) και [getDecelerate](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getDecelerate) είναι κλάσματα της διάρκειας· διατηρήστε το άθροισμά τους το πολύ 1.

Το αρχείο εισόδου είναι αυτό που δημιουργήθηκε στο παράδειγμα περιστροφής, όπου η πρώτη συμπεριφορά είναι γνωστή ως περιστροφή. Αυτό το παράδειγμα αλλάζει μόνο το χρονισμό εκείνης της συμπεριφοράς· η γωνία των 90 μοίρων παραμένει αμετάβλητη. Η διατήρηση της γωνίας και του χρονισμού ξεχωριστά διευκολύνει την προσαρμογή του ρυθμού χωρίς επαναδημιουργία της κίνησης.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("rotation.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    const rotation = effect.getBehaviors().get_Item(0);
    rotation.getTiming().setDuration(2);
    rotation.getTiming().setTriggerDelayTime(java.newFloat(0.5));
    rotation.getTiming().setRepeatCount(3);
    rotation.getTiming().setAccelerate(java.newFloat(0.2));
    rotation.getTiming().setDecelerate(java.newFloat(0.2));

    presentation.save("timing.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Η συμπεριφορά χρησιμοποιεί διάρκεια δύο δευτερολέπτων, καθυστέρηση μισού δευτερολέπτου και αριθμό επαναλήψεων 3. Το πρώτο και το τελευταίο 20 % της διάρκειάς της χρησιμοποιείται για επιτάχυνση και επιβράδυνση.

Άλλες πολιτικές επανάληψης περιλαμβάνουν τα [getRepeatDuration](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getRepeatDuration), [getRepeatUntilEndSlide](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getRepeatUntilEndSlide) και [getRepeatUntilNextClick](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getRepeatUntilNextClick)· επιλέξτε μία πολιτική αντί να τις ενεργοποιήσετε όλες μαζί. Η μέθοδος [getAutoReverse](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getAutoReverse) παίζει την κίνηση ανάποδα μετά την προώθηση. Η επιτάχυνση και η επιβράδυνση εφαρμόζονται σε συνεχείς αλλαγές, όχι σε διακριτές αναθέσεις ή εντολές.

## **Δημιουργία Διαδρομής Κίνησης**

Χρησιμοποιήστε το [createMotionEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createMotionEffect) για να δημιουργήσετε κίνηση. Τα [getFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioneffect/#getFrom), [getTo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioneffect/#getTo) και [getBy](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioneffect/#getBy) περιγράφουν συντεταγμένες ή offset με βάση τα ποσοστά. Για μια επεξεργάσιμη διαδρομή, δημιουργήστε ένα [MotionPath](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motionpath/) και το αναθέστε με το [MotionEffect.setPath](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioneffect/#setPath). Το [MotionPath](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motionpath/) αποθηκεύει τις εντολές διαδρομής.

[MotionCommandPathType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioncommandpathtype/) επιλέγει την ενέργεια:

| Εντολή | Σημεία | Νόημα |
| --- | --- | --- |
| MoveTo | One | Ορισμός της αρχικής θέσης. |
| LineTo | One | Μετακίνηση κατά ευθύ τμήμα προς το άκρο του. |
| CurveTo | Three | Ακολούθηση κυρτής καμπύλης που ορίζεται από δύο σημεία ελέγχου και ένα άκρο. |
| CloseLoop | None | Επιστροφή στην αρχική θέση. |
| End | None | Λήξη της διαδρομής. |

[MotionPathPointsType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motionpathpointstype/) περιγράφει χαρακτηριστικά επεξεργασίας σημείων, όπως γωνιακά ή λυμένα σημεία. Δεν αντικαθιστά τον τύπο εντολής. Χρησιμοποιήστε τύπο σημείου καμπύλης για το παράδειγμα καμπύλης παρακάτω και τύπο σημείου γωνίας για τα ευθύ τμήματα.

Οι συντεταγμένες της διαδρομής είναι κανονικοποιημένες στις διαστάσεις της διαφάνειας: μια μετατόπιση X 0.25 αντιπροσωπεύει το ένα τέταρτο του πλάτους της διαφάνειας, όχι 0.25 points. Θετικό Y τρέχει προς τα κάτω. Οι απόλυτες εντολές καθορίζουν θέσεις στο σύστημα συντεταγμένων της διαδρομής· οι σχετικές εντολές καθορίζουν offset από την τρέχουσα θέση. Αυτό ξεχωρίζεται από το [getOrigin](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioneffect/#getOrigin), που επιλέγει το πλαίσιο αναφοράς της διαδρομής, και το [getPathEditMode](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioneffect/#getPathEditMode), που ελέγχει πώς η διαδρομή κινείται όταν το σχήμα μετακινείται.

### **Δημιουργία Ευθείας Διαδρομής**

Δημιουργήστε μια κίνηση με σημείο εκκίνησης, ένα ευθύ τμήμα και εντολή λήξης. Η μέθοδος [MotionPath.add](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motionpath/#add) παίρνει τον τύπο εντολής, τα σημεία της, τον τύπο σημείου και μια σημαία σχετικής-συντεταγμένης.

Η εντολή εκκίνησης θέτει (0, 0) και η γραμμή λήγει στο (0.25, 0), δίνοντας στη διαδρομή μετατόπιση οριζόντιας ενός τετάρτου του πλάτους της διαφάνειας. Η εντολή λήξης δεν έχει σημεία. Μόλις η διαδρομή ανατεθεί, η προσθήκη της κίνησης στο εφέ συνδέει τη διαδρομή με το ορθογώνιο.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 100, 160, 80);

    const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.PathRight, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    const factory = new aspose.slides.BehaviorFactory();
    const motion = factory.createMotionEffect();
    motion.setOrigin(aspose.slides.MotionOriginType.Layout);
    motion.getTiming().setDuration(2);

    const path = new aspose.slides.MotionPath();
    path.add(aspose.slides.MotionCommandPathType.MoveTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0), java.newFloat(0))]), aspose.slides.MotionPathPointsType.Auto, false);
    path.add(aspose.slides.MotionCommandPathType.LineTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.25), java.newFloat(0))]), aspose.slides.MotionPathPointsType.Corner, false);
    path.add(aspose.slides.MotionCommandPathType.End, java.newArray("java.awt.geom.Point2D$Float", []), aspose.slides.MotionPathPointsType.None, false);

    motion.setPath(path);
    effect.getBehaviors().add(motion);

    presentation.save("motion.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`motion.pptx` περιέχει μία κίνηση με τρεις εντολές διαδρομής. Τα παραδείγματα επεξεργασίας αρχείων που ακολουθούν χρησιμοποιούν αυτή τη γνωστή δομή.

### **Σύγκριση Απόλυτων και Σχετικών Συντεταγμένων**

Αυτά τα δύο αντικείμενα διαδρομής περιγράφουν την ίδια διαδρομή. Η απόλυτη εντολή λήγει στο (0.3, 0.1); η σχετική εντολή προσθέτει (0.1, 0.1) στη τρέχουσα θέση, (0.2, 0).

Και οι δύο διαδρομές ξεκινούν στην ίδια θέση. Για τη σχετική γραμμή, προσθέστε τα offset X και Y στη τρέχουσα θέση για να λάβετε το άκρο· για την απόλυτη, διαβάστε το άκρο άμεσα. Η αλλαγή της σημαίας χωρίς μετατροπή των συντεταγμένων θα περιγράψει διαφορετική διαδρομή.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const absolutePath = new aspose.slides.MotionPath();
absolutePath.add(aspose.slides.MotionCommandPathType.MoveTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.2), java.newFloat(0))]), aspose.slides.MotionPathPointsType.Auto, false);
absolutePath.add(aspose.slides.MotionCommandPathType.LineTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.3), java.newFloat(0.1))]), aspose.slides.MotionPathPointsType.Corner, false);

const relativePath = new aspose.slides.MotionPath();
relativePath.add(aspose.slides.MotionCommandPathType.MoveTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.2), java.newFloat(0))]), aspose.slides.MotionPathPointsType.Auto, false);
relativePath.add(aspose.slides.MotionCommandPathType.LineTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.1), java.newFloat(0.1))]), aspose.slides.MotionPathPointsType.Corner, true);
```

Αναθέστε τη μία ή την άλλη διαδρομή σε μια κίνηση για χρήση στην παρουσίαση. Το τελικό λογικό όρισμα επιλέγει σχετικές συντεταγμένες για εκείνη την εντολή.

### **Αντικατάσταση Γραμμής με Καμπύλη**

Ανοίξτε το `motion.pptx` και αντικαταστήστε την εντολή γραμμής με μια κυρτή καμπύλη. Πρώτα δώστε τα δύο σημεία ελέγχου, έπειτα το άκρο.

Η αρχική θέση παρέχεται από την προηγούμενη εντολή. Τα πρώτα δύο σημεία σχηματίζουν την καμπύλη, ενώ το τρίτο είναι ο προορισμός· δεν πρόκειται για τρία διαδοχικά άκρα. Η ενημέρωση του τύπου εντολής, του τύπου επεξεργασίας σημείου και του πίνακα σημείων μαζί διατηρεί το τμήμα συνεπές με τη νέα του γεωμετρία.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("motion.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    const motion = effect.getBehaviors().get_Item(0);

    const path = motion.getPath();
    path.get_Item(1).setCommandType(aspose.slides.MotionCommandPathType.CurveTo);
    path.get_Item(1).setPointsType(aspose.slides.MotionPathPointsType.CurveSmooth);
    path.get_Item(1).setPoints(java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.1), java.newFloat(0)), java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.2), java.newFloat(0.1)), java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.3), java.newFloat(0.1))]));

    presentation.save("curve.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Η διαδρομή στο `curve.pptx` εξακολουθεί να έχει τρεις εντολές· η μεσαία εντολή ορίζεται τώρα ως καμπύλη.

<!-- visual-explanation:custom-animation:start -->
[![Το πορτοκαλί ευθύ τμήμα λήγει στο .25,0· η μπλε κυρτή αντικατάσταση χρησιμοποιεί δύο σημειωμένα σημεία ελέγχου και λήγει στο .3,.1.](visual-custom-animation-b1f00ab59d82.svg)](visual-custom-animation-b1f00ab59d82.svg)

*Η αρχική γραμμή λήγει στο (0.25, 0). Η κυρτή αντικατάστασή της χρησιμοποιεί σημεία ελέγχου (0.1, 0) και (0.2, 0.1) και λήγει στο (0.3, 0.1). Η προηγούμενη εντολή παρέχει την έναρξη· τα σημεία ελέγχου δεν είναι διαδοχικοί προορισμοί.*
<!-- visual-explanation:custom-animation:end -->

## **Επιθεώρηση και Επεξεργασία Αποθηκευμένης Διαδρομής**

Κάθε [MotionCmdPath](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioncmdpath/) εκθέτει τις μεθόδους [getPoints](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioncmdpath/#getPoints), [getCommandType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioncmdpath/#getCommandType), [getPointsType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioncmdpath/#getPointsType) και [isRelative](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioncmdpath/#isRelative). Τα παρακάτω παραδείγματα χρησιμοποιούν τη γνωστή τριεντολή διαδρομή στο `motion.pptx`. Για αυθαίρετη είσοδο, εντοπίστε το επιθυμητό εφέ και ελέγξτε τους τύπους εντολών και αριθμό σημείων πριν την επεξεργασία με δείκτη.

### **Ανάγνωση Εντολών και Συντεταγμένων**

Διαβάστε τη διαδρομή χωρίς να την τροποποιήσετε. Οι εντολές End και CloseLoop δεν χρειάζονται σημεία, επομένως θέστε δυνατότητα για null array σημείων.

Η έξοδος ζευγάρει κάθε αριθμητικό τύπο εντολής με τη σημαία σχετικών συντεταγμένων πριν καταγράψει τα σημεία του. Αυτό σας επιτρέπει να ξεχωρίσετε ένα άκρο από ένα offset πριν επεξεργαστείτε τη διαδρομή. Μια καμπύλη θα καταγράψει τρία σημεία, ενώ η ευθεία γραμμή σε αυτό το αρχείο καταγράφει μόνο ένα.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("motion.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    const motion = effect.getBehaviors().get_Item(0);

    const path = motion.getPath();
    for (let i = 0; i < path.getCount(); i++) {
        const segment = path.get_Item(i);
        console.log(segment.getCommandType() + ", relative: " + segment.isRelative());
        const points = segment.getPoints();
        if (points != null) {
            for (const point of points) {
                console.log("X=" + point.getX() + ", Y=" + point.getY());
            }
        }
    }
} finally {
    presentation.dispose();
}
```

Η λίστα περιλαμβάνει σημείο εκκίνησης, ευθεία γραμμή απόλυτη στο (0.25, 0) και εντολή End.

### **Αλλαγή Τελικού Σημείου**

Ανοίξτε το `motion.pptx` και αντικαταστήστε τον πίνακα σημείων της γραμμής για να μετακινήσετε το άκρο της.

Στο αρχείο εισόδου, ο δείκτης 0 είναι η εντολή εκκίνησης και ο 1 είναι η γραμμή. Η αντικατάσταση του μοναδικού σημείου της γραμμής αλλάζει τον προορισμό της χωρίς να αλλάζει τον τύπο εντολής, τον χρονισμό ή τη θέση της στη συλλογή. Επειδή η εντολή χρησιμοποιεί απόλυτες συντεταγμένες, το νέο ζεύγος καθορίζει θέση και όχι πρόσθετο offset.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("motion.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    const motion = effect.getBehaviors().get_Item(0);
    motion.getPath().get_Item(1).setPoints(java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.4), java.newFloat(0.1))]));

    presentation.save("motion-endpoint.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Η γραμμή στο `motion-endpoint.pptx` λήγει στο (0.4, 0.1); το αρχικό αρχείο παραμένει αμετάβλητο.

### **Αντικατάσταση Τμήματος**

Χρησιμοποιήστε τις μεθόδους [insert](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motionpath/#insert) και [removeAt](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motionpath/#removeAt) για να αντικαταστήσετε τη γραμμή στο `motion.pptx`. Η εισαγωγή μετατοπίζει την παλιά γραμμή στο δείκτη 2.

Αυτή η προσέγγιση αντικαθιστά ένα αντικείμενο εντολής αντί να επεξεργαστεί τις υπάρχουσες συντεταγμένες του. Μετά την εισαγωγή, η συλλογή περιέχει προσωρινά την εντολή εκκίνησης, τη νέα γραμμή, την παλιά γραμμή και την εντολή End. Η αφαίρεση του δείκτη 2 απορρίπτει την παλιά γραμμή και αφήνει τη νέα διαδρομή στη θέση της.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("motion.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    const motion = effect.getBehaviors().get_Item(0);

    const path = motion.getPath();
    path.insert(1, aspose.slides.MotionCommandPathType.LineTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.2), java.newFloat(0.1))]), aspose.slides.MotionPathPointsType.Corner, false);
    path.removeAt(2);

    presentation.save("motion-edited.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Το αποθηκευμένο μονοπάτι διατηρεί τρεις εντολές, με τη νέα γραμμή να λήγει στο (0.2, 0.1) και την εντολή End στο τέλος.

## **Τροποποίηση και Επαλήθευση Υπάρχουσας Συμπεριφοράς**

Όταν ο δείκτης της συμπεριφοράς είναι άγνωστος, επιλέξτε την κατά τύπο. Αυτό το παράδειγμα ανοίγει το `rotation.pptx`, εντοπίζει το [RotationEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/rotationeffect/), αλλάζει τη γωνία και ελέγχει την αποθηκευμένη τιμή μετά το άνοιγμα ξανά.

Ο έλεγχος τύπου επιτρέπει στο βρόχο να παραλείψει συμπεριφορές που δεν είναι περιστροφές. Το δεύτερο φόρτωμα διαβάζει το αποθηκευμένο αρχείο σε ξεχωριστό αντικείμενο παρουσίασης, έτσι η σύγκριση ελέγχει δεδομένα που διατηρήθηκαν, όχι την τιμή που παραμένει στη μνήμη. Το παράδειγμα υποθέτει ακόμα ότι το γνωστό εφέ είναι το πρώτο στην κύρια ακολουθία· η επιλογή με βάση τον τύπο δεν εντοπίζει σωστά το εφέ σε αυθαίρετη παρουσίαση.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("rotation.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    for (let i = 0; i < effect.getBehaviors().getCount(); i++) {
        const behavior = effect.getBehaviors().get_Item(i);
        if (java.instanceOf(behavior, "com.aspose.slides.IRotationEffect")) {
            const rotation = behavior;
            rotation.setBy(180);
        }
    }

    presentation.save("rotation-edited.pptx", aspose.slides.SaveFormat.Pptx);

    const reopened = new aspose.slides.Presentation("rotation-edited.pptx");
    try {
        const savedEffect = reopened.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

        for (let i = 0; i < savedEffect.getBehaviors().getCount(); i++) {
            const behavior = savedEffect.getBehaviors().get_Item(i);
            if (java.instanceOf(behavior, "com.aspose.slides.IRotationEffect")) {
                const rotation = behavior;
                console.log("Rotation preserved: " + (Math.abs(rotation.getBy() - 180) < 0.001));
            }
        }
    } finally {
        reopened.dispose();
    }
} finally {
    presentation.dispose();
}
```

Το αποτέλεσμα είναι `Rotation preserved: true`. Εφαρμόστε το ίδιο μοτίβο ελέγχου τύπου σε άλλες συμπεριφορές. Για πλήρη έλεγχο διατήρησης, συγκρίνετε το σχήμα-στόχο, το εφέ, τους τύπους και τη σειρά των συμπεριφορών, τον χρονισμό και τις εντολές διαδρομής. Χρησιμοποιήστε αριθμητική ανοχή για τιμές κινητής υποδιαστολής. Για παρουσίαση με άγνωστη διάταξη κίνησης, δείτε [Read Shape Animations](/slides/el/nodejs-java/shape-animation/#read-shape-animations) για την εξερεύνηση των κύριων και διαδραστικών ακολουθιών.

## **Σειρά Συμπεριφορών, Προεπιλογές και Αναπαραγωγή**

Η σειρά στην [BehaviorCollection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/) είναι η αποθηκευμένη σειρά των ενέργειών του εφέ. Δεν αποτελεί λίστα αναπαραγωγής όπου κάθε συμπεριφορά περιμένει αυτόματα την προηγούμενη. Ο χρονισμός και το περιβάλλον εφέ καθορίζουν το πρόγραμμα. Οι συμπεριφορές μπορούν να επικαλύπτονται, και οι ενέργειες στην ίδια ιδιότητα μπορεί να αλληλεπιδρούν μέσω των [getAdditive](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behavior/#getAdditive) και [getAccumulate](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behavior/#getAccumulate). Μην χρησιμοποιείτε μόνο την επαναδιαρρύθμιση της συλλογής για να προγραμματίσετε «μετακίνηση, μετά περιστροφή»· χρησιμοποιήστε ρητό χρονισμό ή ξεχωριστά εφέ όπως περιγράφεται στο [Κίνηση Σχήματος](/slides/el/nodejs-java/shape-animation/).

Το [getType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effect/#getType) και το [getSubtype](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effect/#getSubtype) του εφέ περιγράφουν το preset του. Δεν αποτελούν πλήρη περιγραφή ενός επεξεργασμένου δέντρου συμπεριφορών. Επιλέξτε το preset και τον υποτύπο πριν προσαρμόσετε τις συμπεριφορές: η αλλαγή του preset μπορεί να ξαναχτίσει τη συλλογή και να αφαιρέσει τις προσαρμοσμένες ενέργειές σας. Για παράδειγμα, η αλλαγή ενός προσαρμοσμένου εφέ Spin σε Fade μπορεί να αντικαταστήσει τη συμπεριφορά περιστροφής με συμπεριφορές set και filter. Ελέγξτε ξανά τη συλλογή μετά την αλλαγή preset ή υποτύπου. Η εκκαθάριση των συμπεριφορών preset μπορεί επίσης να αφαιρέσει ενέργειες ορατότητας ή αρχικοποίησης που απαιτεί το preset. Τα παραδείγματα χρησιμοποιούν σχήματα ορατά και αντικαθιστούν τις συμπεριφορές· δεν επαναδημιουργούν την υλοποίηση κάθε preset.

## **Συμβατότητα Μορφής**

Ένα διατηρημένο δέντρο συμπεριφορών δεν εγγυάται την ίδια αναπαραγωγή σε κάθε πρόγραμμα προβολής ή εξαγωγέα. Ελέγξτε τα αποθηκευμένα δεδομένα και την παραχθείσα έξοδο χωριστά.

| Μορφή ή έξοδος | Τι να επαληθευτεί |
| --- | --- |
| PPTX | Χρησιμοποιήστε το ως κύρια μορφή για αυτά τα παραδείγματα. Ανοίξτε το ξανά για να ελέγξετε το επεξεργάσιμο δέντρο συμπεριφορών, έπειτα ελέγξτε την αναπαραγωγή στην ενδεδειγμένη έκδοση του PowerPoint. |
| PPT | Η παλαιότερη δυαδική αναπαράσταση μπορεί να διαφέρει από το PPTX. Δοκιμάστε ξεχωριστό κύκλο αποθήκευσης‑ανοίγματος και αναπαραγωγής· μην υποθέτετε υποστήριξη για κάθε συνδυασμό από την επιτυχία του PPTX. |
| PDF, PNG, JPEG και άλλες στατικές εικόνες διαφάνειας | Περιέχουν στατική αναπαράσταση διαφάνειας, όχι αναγνώσιμο χρονοδιάγραμμα κίνησης ή εγγυημένο τελικό καρέ κίνησης. |
| [HTML5](/slides/el/nodejs-java/export-to-html5/) | Μπορεί να παίξει υποστηριζόμενες κινήσεις όταν η κίνηση σχήματος είναι ενεργοποιημένη στις επιλογές εξαγωγής. Δοκιμάστε προσαρμοσμένους συνδυασμούς στο πρόγραμμα περιήγησης. |
| [Animated GIF](/slides/el/nodejs-java/convert-powerpoint-to-animated-gif/) | Αποθηκεύει καρέ που αποδόθηκαν, όχι επεξεργάσιμες συμπεριφορές ή αλληλεπίδραση κλικ. Ελέγξτε την πραγματική κίνηση που αποδόθηκε. |
| [Video](/slides/el/nodejs-java/convert-powerpoint-to-video/) | Αποδίδει καρέ κίνησης και τα κωδικοποιεί ως βίντεο. Η υποστήριξη περιορίζεται στις [supported animations and effects](/slides/el/nodejs-java/convert-powerpoint-to-video/#supported-animations-and-effects) του renderer· οι εντολές και τα διαδραστικά γεγονότα δεν γίνονται επεξεργάσιμο χρονοδιάγραμμα. |

## **Συχνές Ερωτήσεις**

**Γιατί το εφέ μου περιέχει συμπεριφορές πριν προσθέσω καμία;**

Η δημιουργία προεπιλεγμένου εφέ μπορεί να δημιουργήσει τις υποκείμενες ενέργειές του. Εξετάστε τες πριν αποφασίσετε αν θα επεκτείνετε το preset ή θα αντικαταστήσετε τις συμπεριφορές του.

**Κάνει η μετακίνηση μιας συμπεριφοράς στην αρχή το να παιχθεί πρώτη;**

Όχι απαραίτητα. Η σειρά της συλλογής δεν αντικαθιστά τον χρονισμό. Ελέγξτε τις καθυστερήσεις, τις διάρκειες και τις αλληλεπιδράσεις μεταξύ των εντολών στην ίδια ιδιότητα.

**Γιατί μια εντολή End δεν έχει σημεία;**

Σηματοδοτεί το τέλος της διαδρομής και δεν χρειάζεται συντεταγμένες. Ελέγξτε για null array σημείων όταν εξετάζετε μια διαδρομή που διαβάζεται από αρχείο.

**Είναι ένα επιτυχημένο round‑trip επαρκές για την επιβεβαίωση της αναπαραγωγής;**

Όχι. Η επαναφορά ελέγχει μόνο τη διατήρηση των ιδιοτήτων που ελέγξατε. Δοκιμάστε τον προορισμένο προγραμματιστή παρουσίασης ή την εξαγωγή animation ξεχωριστά για να επιβεβαιώσετε τη οπτική συμπεριφορά.