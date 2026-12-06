---
title: Δημιουργία και Τροποποίηση Προσαρμοσμένων Συμπεριφορών Κίνησης σε Android
linktitle: Προσαρμοσμένη Κίνηση
type: docs
weight: 151
url: /el/androidjava/custom-animation/
keywords:
- προσαρμοσμένη κίνηση
- συμπεριφορά κίνησης
- διαδρομή κίνησης
- PowerPoint
- παρουσίαση
- Android
- Java
- Aspose.Slides
description: "Δημιουργία, έλεγχος και τροποποίηση προσαρμοσμένων συμπεριφορών κίνησης και επεξεργάσιμων διαδρομών κίνησης σε παρουσιάσεις PowerPoint με το Aspose.Slides για Android μέσω Java."
---
## **Επισκόπηση**

Οι προσαρμοσμένες συμπεριφορές κίνησης σάς επιτρέπουν να ελέγχετε μεμονωμένες λειτουργίες μέσα σε ένα εφέ κίνησης, όπως η αλλαγή χρώματος, η περιστροφή σχήματος ή η ακολουθία επεξεργάσιμης διαδρομής κίνησης. Αυτός ο οδηγός δείχνει πώς να δημιουργείτε και να συνδυάζετε συμπεριφορές, να ρυθμίζετε το χρονοδιάγραμμα τους, να ελέγχετε και να τροποποιείτε υπάρχουσες κινήσεις και να επαληθεύετε ότι οι ιδιότητές τους παραμένουν μετά την αποθήκευση και το άνοιγμα μιας παρουσίασης.

Για προορισμένα εφέ και ενεργοποιητές κλικ, δείτε [Κίνηση Σχήματος](/slides/el/androidjava/shape-animation/).

## **Κατανόηση του Μοντέλου Κίνησης**

Μία κίνηση οργανώνεται ως **Timeline → Sequence → Effect → Behaviors**:

- Η μέθοδος [getTimeline](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibaseslide/#getTimeline--) επιστρέφει το χρονοδιάγραμμα της διαφάνειας, το οποίο περιέχει την κύρια ακολουθία του και τις διαδραστικές ακολουθίες.
- Ένα [ISequence](https://reference.aspose.com/slides/androidjava/com.aspose.slides/isequence/) περιέχει εφέ, πιθανόν με στόχο διαφορετικά σχήματα.
- Ένα [IEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffect/) προσδιορίζει το σχήμα-στόχο, το προεπιλεγμένο εφέ, τον υποτύπο και το χρονοδιάγραμμα του εφέ.
- Η συλλογή που επιστρέφεται από το [IEffect.getBehaviors](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffect/#getBehaviors--) περιέχει τις λειτουργίες που υλοποιούν το εφέ: αλλαγή χρώματος, μετακίνηση, περιστροφή, ορισμός ιδιότητας κ.ά.

## **Δημιουργία Μεμονωμένων Συμπεριφορών**

Καλέστε το [ISequence.addEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/isequence/#addEffect-com.aspose.slides.IShape-int-int-int-) για να δημιουργήσετε ένα εφέ και να έχετε πρόσβαση στη συλλογή [getBehaviors](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffect/#getBehaviors--). Ένα προεπιλογή μπορεί να γεμίσει αυτόματα αυτή τη συλλογή. Διατηρήστε τις λειτουργίες της όταν επεκτείνετε το προεπιλογή, ή χρησιμοποιήστε το [clear](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorcollection/#clear--) όταν τις αντικαθιστάτε εκ προθέσεων.

[IBehaviorFactory](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorfactory/) δημιουργεί τους οκτώ τύπους συμπεριφορών που απεικονίζονται παρακάτω. Η κίνηση καλύπτεται στο [Δημιουργία Διαδρομής Κίνησης](#build-a-motion-path). Κάθε απόσπασμα κώδικα περιλαμβάνει τις εισαγωγές του· τοποθετήστε τις εκτελέσιμες δηλώσεις μέσα σε μια μέθοδο. Παραδείγματα επεξεργασίας σε επόμενα βήματα αναφέρουν το αρχείο εξόδου που χρησιμοποιούν. Στο Android, αντικαταστήστε τα ονόματα των αρχείων δείγματος με πλήρεις διαδρομές σε φάκελο προσβάσιμο από την εφαρμογή, όπως ο φάκελος αρχείων της εφαρμογής σας.

### **Περιστροφή**

Χρησιμοποιήστε το [createRotationEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorfactory/#createRotationEffect--) για να δημιουργήσετε μια περιστροφή. Το [getBy](https://reference.aspose.com/slides/androidjava/com.aspose.slides/irotationeffect/#getBy--) ορίζει μια σχετική γωνία σε μοίρες· τα [getFrom](https://reference.aspose.com/slides/androidjava/com.aspose.slides/irotationeffect/#getFrom--) και [getTo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/irotationeffect/#getTo--) ορίζουν τα άκρα.

Το παράδειγμα ξεκινά με εφέ Spin, αντικαθιστά τις λειτουργίες του προεπιλεγμένου με μία συμπεριφορά περιστροφής και δίνει σε αυτή τη λειτουργία διάρκεια δύο δευτερολέπτων. Μια σχετική γωνία 90 μοιρών αντιπροσωπεύει τέταρτο πλήρους στροφής από την αρχική προσανατολισμένη θέση του σχήματος, οπότε δεν απαιτείται ρητή αρχική γωνία.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Spin, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    IRotationEffect rotation = factory.createRotationEffect();
    rotation.setBy(90f);
    rotation.getTiming().setDuration(2f);

    effect.getBehaviors().add(rotation);

    presentation.save("rotation.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`rotation.pptx` περιέχει ένα σχήμα και μία συμπεριφορά περιστροφής. Η συλλογή, το χρονοδιάγραμμα και τα παραδείγματα επεξεργασίας περιστροφής παρακάτω χρησιμοποιούν αυτό το αρχείο.

### **Κλιμάκωση**

Χρησιμοποιήστε το [createScaleEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorfactory/#createScaleEffect--) με ποσοστά X/Y: τα [getFrom](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iscaleeffect/#getFrom--) και [getTo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iscaleeffect/#getTo--) περιγράφουν το αρχικό και το τελικό μέγεθος, ενώ το [getBy](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iscaleeffect/#getBy--) περιγράφει μια σχετική αλλαγή. Εδώ, 100 σημαίνει το αρχικό μέγεθος.

Το παράδειγμα αυξάνει και τις δύο διαστάσεις από 100 % σε 125 % σε δύο δευτερόλεπτα. Η χρήση ίσων οριζόντιων και κάθετων ποσοστών διατηρεί τις αναλογίες του σχήματος· διαφορετικά ποσοστά θα τεντώσουν τη μία διάσταση περισσότερο από την άλλη.

```java
import com.aspose.slides.*;
import android.graphics.PointF;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.GrowShrink, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    IScaleEffect scale = factory.createScaleEffect();
    scale.setFrom(new PointF(100, 100));
    scale.setTo(new PointF(125, 125));
    scale.getTiming().setDuration(2f);

    effect.getBehaviors().add(scale);

    presentation.save("scale.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Χρώμα**

Επιλέξτε πώς το PowerPoint παρεμβάλλει μεταξύ των χρωμάτων γέμισης [getFrom](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icoloreffect/#getFrom--) και [getTo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icoloreffect/#getTo--) με το [IColorEffect.setColorSpace](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icoloreffect/#setColorSpace-int-). Το [ColorSpace.RGB](https://reference.aspose.com/slides/androidjava/com.aspose.slides/colorspace/#RGB) παρεμβάλλει τα κανάλια κόκκινο, πράσινο και μπλε. Το HSL χρησιμοποιεί απόχρωση, κορεσμό και φωτεινότητα. Για HSL, το [IColorEffect.setDirection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icoloreffect/#setDirection-int-) επιλέγει την [clockwise or counterclockwise](https://reference.aspose.com/slides/androidjava/com.aspose.slides/colordirection/) διαδρομή γύρω από τον τροχό απόχρωσης. Και οι δύο κατευθύνσεις προχωρούν από το αρχικό χρώμα στο τελικό ενώ το σχήμα παραμένει στη θέση του.

Το παράδειγμα χρησιμοποιεί το [createColorEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorfactory/#createColorEffect--) για να ανιματοποιήσει τη γέμιση τριών ορθογωνίων από κόκκινο σε μπλε. Και τα τρία ξεκινούν ταυτόχρονα και τρέχουν για έξι δευτερόλεπτα.

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IBehaviorFactory factory = new BehaviorFactory();

    String[] labels = { "RGB", "HSL clockwise", "HSL counterclockwise" };
    int[] spaces = { ColorSpace.RGB, ColorSpace.HSL, ColorSpace.HSL };
    int[] directions = { ColorDirection.Clockwise, ColorDirection.Clockwise, ColorDirection.CounterClockwise };

    int x = 30;
    for (int i = 0; i < labels.length; i++) {
        IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, x, 190, 210, 120);
        shape.addTextFrame(labels[i]);
        shape.getFillFormat().setFillType(FillType.Solid);
        shape.getFillFormat().getSolidFillColor().setColor(Color.RED);

        IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.ChangeFillColor, EffectSubtype.None, EffectTriggerType.WithPrevious);
        effect.getBehaviors().clear();

        IColorEffect color = factory.createColorEffect();
        color.getProperties().add(BehaviorProperty.getFillColor().getValue());
        color.getFrom().setColor(Color.RED);
        color.getTo().setColor(Color.BLUE);
        color.setColorSpace(spaces[i]);
        color.setDirection(directions[i]);
        color.getTiming().setDuration(6f);
        effect.getBehaviors().add(color);

        x += 225;
    }

    presentation.save("color-spaces.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Ανοίξτε το `color-spaces.pptx` στο PowerPoint και πατήστε **F5** για να ξεκινήσει η παρουσίαση. Παρατηρήστε τις γέμισεις στα μέσα της μετάβασης. Το ορθογώνιο RGB διασχίζει σκούρο μωβ, το HSL σε δεξιό στροφή διασχίζει πράσινο, και το HSL σε αριστερό στροφή διασχίζει έντονο ματζέντα.

![Three rectangles changing from red to blue in PowerPoint through dark purple, green, and magenta respectively.](color-spaces.gif)

### **Φίλτρο**

Χρησιμοποιήστε το [createFilterEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorfactory/#createFilterEffect--) για να επιλέξετε μια σκίαση. Τα [getType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifiltereffect/#getType--), [getSubtype](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifiltereffect/#getSubtype--), και [getReveal](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifiltereffect/#getReveal--) ορίζουν το φίλτρο, την κατεύθυνση και το αν θα αποκαλυφθεί ή θα κρυφτεί το σχήμα.

Αυτό το παράδειγμα ρυθμίζει μια σκίαση διάρκειας δύο δευτερολέπτων που αποκαλύπτει το σχήμα χρησιμοποιώντας τον υποτύπο δεξιάς κατεύθυνσης. Οι ρυθμίσεις του φίλτρου ανήκουν στη συμπεριφορά μέσα στο εφέ, γι’ αυτό ρυθμίζονται αφού αφαιρεθούν οι αρχικές λειτουργίες του προεπιλεγμένου εφέ.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Wipe, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    IFilterEffect filter = factory.createFilterEffect();
    filter.setType(FilterEffectType.Wipe);
    filter.setSubtype(FilterEffectSubtype.Right);
    filter.setReveal(FilterEffectRevealType.In);
    filter.getTiming().setDuration(2f);

    effect.getBehaviors().add(filter);

    presentation.save("filter.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Ιδιότητα**

Χρησιμοποιήστε το [createPropertyEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorfactory/#createPropertyEffect--) για να ανιματοποιήσετε τη διαφάνεια. Τα [getFrom](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ipropertyeffect/#getFrom--), [getTo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ipropertyeffect/#getTo--), και [getBy](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ipropertyeffect/#getBy--) είναι συμβολοσειρές που ερμηνεύονται με χρήση των [getValueType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ipropertyeffect/#getValueType--) και [getCalcMode](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ipropertyeffect/#getCalcMode--). Επιλέξτε άκρα ή σχετική μετατόπιση αντί να ορίσετε και τα τρία ανεξάρτητα.

Εδώ, το επιλεγμένο χαρακτηριστικό είναι η διαφάνεια, και οι αριθμητικές συμβολοσειρές αντιπροσωπεύουν αλλαγή από 25 % διαφάνειας σε πλήρη διαφάνεια. Η γραμμική παρεμβολή περιγράφει μια σταδιακή αλλαγή μεταξύ των τιμών. Όταν προσαρμόζετε αυτό το παράδειγμα για άλλο χαρακτηριστικό, επιλέξτε τύπο τιμής και τιμές άκρων κατάλληλες για το συγκεκριμένο χαρακτηριστικό.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Fade, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    IPropertyEffect property = factory.createPropertyEffect();
    property.getProperties().add(BehaviorProperty.getStyleOpacity().getValue());
    property.setValueType(PropertyValueType.Number);
    property.setCalcMode(PropertyCalcModeType.Linear);
    property.setFrom("0.25");
    property.setTo("1");
    property.getTiming().setDuration(2f);

    effect.getBehaviors().add(property);

    presentation.save("property.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Θέση**

Χρησιμοποιήστε το [createSetEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorfactory/#createSetEffect--) για να ορίσετε την ορατότητα μέσω του [getTo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iseteffect/#getTo--). Μία συμπεριφορά set δεν παρεμβάλλει μεταξύ των άκρων.

Το παράδειγμα επιλέγει το χαρακτηριστικό ορατότητας και ορίζει τη συμβολοσειρά `visible` όταν εκτελείται η συμπεριφορά. Το ορθογώνιο είναι ήδη ορατό σε αυτή τη μινιμαλιστική παρουσίαση, έτσι η ανάθεση μπορεί να μην δημιουργήσει εμφανή οπτική αλλαγή από μόνη της. Μια τέτοια λειτουργία είναι χρήσιμη ως μέρος ενός μεγαλύτερου εφέ που ελέγχει επίσης πότε το σχήμα κρύβεται ή γίνεται ορατό.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Appear, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    ISetEffect set = factory.createSetEffect();
    set.getProperties().add(BehaviorProperty.getStyleVisibility().getValue());
    set.setTo("visible");

    effect.getBehaviors().add(set);

    presentation.save("set.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Εντολή**

Χρησιμοποιήστε το [createCommandEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorfactory/#createCommandEffect--) και ρυθμίστε τα [getType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icommandeffect/#getType--), [getCommandString](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icommandeffect/#getCommandString--), και [getShapeTarget](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icommandeffect/#getShapeTarget--). Τοποθετήστε μια ηχογράφηση WAV με όνομα `sample.wav` στον τρέχον κατάλογο εργασίας. Αυτό το παράδειγμα την ενσωματώνει με το [addAudioFrameEmbedded](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addAudioFrameEmbedded-float-float-float-float-java.io.InputStream-) και προσθέτει μια εντολή αναπαραγωγής στο πλαίσιο ήχου.

Το πλαίσιο ήχου είναι τόσο ο στόχος του εφέ όσο και του εντολής. Αυτό συνδέει το αίτημα αναπαραγωγής με την ενσωματωμένη ηχογράφηση· μια αλφαριθμητική εντολή από μόνη της δεν προσδιορίζει ποιο αντικείμενο πολυμέσων ελέγχει. Το εφέ ρυθμίζεται να ξεκινά με κλικ κατά τη διάρκεια της παρουσίασης.

```java
import com.aspose.slides.*;
import java.io.FileInputStream;
import java.io.IOException;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    try (FileInputStream audioStream = new FileInputStream("sample.wav")) {
        IAudioFrame audioFrame = slide.getShapes().addAudioFrameEmbedded(100, 100, 40, 40, audioStream);

        IEffect effect = slide.getTimeline().getMainSequence().addEffect(audioFrame, EffectType.MediaPlay, EffectSubtype.None, EffectTriggerType.OnClick);
        effect.getBehaviors().clear();

        IBehaviorFactory factory = new BehaviorFactory();
        ICommandEffect command = factory.createCommandEffect();
        command.setType(CommandEffectType.Call);
        command.setCommandString("play");
        command.setShapeTarget(audioFrame);

        effect.getBehaviors().add(command);

        presentation.save("command.pptx", SaveFormat.Pptx);
    } catch (IOException exception) {
        System.out.println("Unable to read sample.wav: " + exception.getMessage());
    }
} finally {
    presentation.dispose();
}
```

Η αποθήκευση καταγράφει την εντολή στο `command.pptx`; δεν αναπαράγει την ηχογράφηση. Η αναπαραγωγή απαιτεί πρόγραμμα παρουσίασης που υποστηρίζει την εντολή και τον στόχο πολυμέσων της.

## **Διαχείριση της Συλλογής Συμπεριφορών**

[IBehaviorCollection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorcollection/) υποστηρίζει τα [add](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorcollection/#add-com.aspose.slides.IBehavior-), [insert](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorcollection/#insert-int-com.aspose.slides.IBehavior-), [remove](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorcollection/#remove-com.aspose.slides.IBehavior-), και [removeAt](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorcollection/#removeAt-int-). Αυτό το παράδειγμα ανοίγει το `rotation.pptx`, προσθέτει κλιμάκωση, τη μετακινεί πριν από την περιστροφή και αφαιρεί την περιστροφή. Η αφαίρεση και η επανεισαγωγή του ίδιου αντικειμένου αλλάζει τη θέση του στην αποθηκευμένη σειρά χωρίς δημιουργία αντιγράφου.

Η σειρά επεξεργασιών αλλάζει τη συλλογή από περιστροφή‑κλιμάκωση σε κλιμάκωση‑περιστροφή, έπειτα σε μόνο κλιμάκωση. Οι δείκτες αναφέρονται στη τρέχουσα συλλογή, έτσι η αφαίρεση χρησιμοποιεί το νέο δείκτη της περιστροφής μετά την αναδιάταξη. Η τελική απαρίθμηση επιβεβαιώνει ποια συμπεριφορά θα αποθηκευτεί.

```java
import com.aspose.slides.*;
import android.graphics.PointF;

Presentation presentation = new Presentation("rotation.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    IBehaviorCollection behaviors = effect.getBehaviors();

    IBehaviorFactory factory = new BehaviorFactory();
    IScaleEffect scale = factory.createScaleEffect();
    scale.setTo(new PointF(125, 125));
    scale.getTiming().setDuration(2f);

    behaviors.add(scale);

    behaviors.remove(scale);
    behaviors.insert(0, scale);
    behaviors.removeAt(1);

    for (IBehavior behavior : behaviors)
        System.out.println(behavior.getClass().getSimpleName());

    presentation.save("collection-edited.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Η έξοδος είναι `ScaleEffect`: μόνο η κλιμάκωση παραμένει. Η σειρά της συλλογής από μόνη της δεν καθορίζει προγραμματισμό των συμπεριφορών η μία μετά την άλλη. Αδειάστε τη συλλογή μόνο όταν αντικαθιστάτε όλες τις λειτουργίες της.

## **Ρύθμιση Χρονοδιαγράμματος Συμπεριφοράς**

[IBehavior.getTiming](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehavior/#getTiming--) αποκαλύπτει το [ITiming](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itiming/), ανεξάρτητα από το [IEffect.getTiming](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffect/#getTiming--). Το χρονοδιάγραμμα εφέ προγραμματίζει το περιβάλλον εφέ· το χρονοδιάγραμμα συμπεριφοράς περιγράφει μια λειτουργία μέσα σε αυτό.

### **Ορισμός Διάρκειας, Καθυστέρησης, Επανάληψης και Επιτάχυνσης**

Ανοίξτε το `rotation.pptx` και ορίστε τη διάρκεια ([getDuration](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itiming/#getDuration--)) και την καθυστέρηση ενεργοποίησης ([getTriggerDelayTime](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itiming/#getTriggerDelayTime--)) σε δευτερόλεπτα, έπειτα ρυθμίστε τον αριθμό επαναλήψεων μέσω του [setRepeatCount](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itiming/#setRepeatCount-float-). Τα [getAccelerate](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itiming/#getAccelerate--) και [getDecelerate](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itiming/#getDecelerate--) είναι κλάσματα της διάρκειας· διατηρήστε το άθροισμά τους το πολύ 1.

Το αρχείο εισόδου είναι αυτό που δημιουργήθηκε στο παράδειγμα περιστροφής, όπου η πρώτη συμπεριφορά είναι γνωστή ως περιστροφή. Αυτό το παράδειγμα αλλάζει μόνο το χρονοδιάγραμμα εκείνης της συμπεριφοράς· η γωνία 90 μοίρας παραμένει αμετάβλητη. Η διατήρηση της γωνίας και του χρονοδιαγράμματος ξεχωριστά κάνει ευκολότερο τον έλεγχο του ρυθμού χωρίς την ανάγκη επαναδημιουργίας της κίνησης.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("rotation.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    IRotationEffect rotation = (IRotationEffect)effect.getBehaviors().get_Item(0);
    rotation.getTiming().setDuration(2f);
    rotation.getTiming().setTriggerDelayTime(0.5f);
    rotation.getTiming().setRepeatCount(3f);
    rotation.getTiming().setAccelerate(0.2f);
    rotation.getTiming().setDecelerate(0.2f);

    presentation.save("timing.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Η συμπεριφορά χρησιμοποιεί διάρκεια δύο δευτερολέπτων, καθυστέρηση μισού δευτερολέπτου και επανάληψη 3 φορές. Τα πρώτα και τελευταία 20 % της διάρκειάς της χρησιμοποιούνται για επιτάχυνση και επιβράδυνση.

Άλλες πολιτικές επανάληψης περιλαμβάνουν τα [getRepeatDuration](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itiming/#getRepeatDuration--), [getRepeatUntilEndSlide](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itiming/#getRepeatUntilEndSlide--), και [getRepeatUntilNextClick](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itiming/#getRepeatUntilNextClick--); επιλέξτε μία πολιτική αντί να τις ενεργοποιείτε όλες μαζί. Το [getAutoReverse](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itiming/#getAutoReverse--) παίζει την κίνηση προς τα πίσω μετά το εμπρός πέρασμα. Η επιτάχυνση και η επιβράδυνση εφαρμόζονται σε συνεχείς αλλαγές, όχι σε διακριτές αναθέσεις ή εντολές.

## **Δημιουργία Διαδρομής Κίνησης**

Χρησιμοποιήστε το [createMotionEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorfactory/#createMotionEffect--) για να δημιουργήσετε κίνηση. Τα [getFrom](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioneffect/#getFrom--), [getTo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioneffect/#getTo--), και [getBy](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioneffect/#getBy--) περιγράφουν συντεταγμένες ή μετατοπίσεις με βάση το ποσοστό. Για επεξεργάσιμη διαδρομή, δημιουργήστε ένα [MotionPath](https://reference.aspose.com/slides/androidjava/com.aspose.slides/motionpath/) και αντιστοιχίστε το με το [IMotionEffect.setPath](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioneffect/#setPath-com.aspose.slides.IMotionPath-). Το [IMotionPath](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotionpath/) αποθηκεύει τις εντολές διαδρομής.

[MotionCommandPathType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/motioncommandpathtype/) επιλέγει τη λειτουργία:

| Command | Points | Meaning |
| --- | --- | --- |
| MoveTo | One | Set the starting position. |
| LineTo | One | Move along a straight segment to its endpoint. |
| CurveTo | Three | Follow a cubic curve defined by two control points and an endpoint. |
| CloseLoop | None | Return to the starting position. |
| End | None | Finish the path. |

[MotionPathPointsType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/motionpathpointstype/) περιγράφει χαρακτηριστικά επεξεργασίας σημείου, όπως γωνιακά ή λείοι σημεία. Δεν αντικαθιστά τον τύπο εντολής. Χρησιμοποιήστε τύπο σημείου καμπύλης για το παράδειγμα καμπύλης παρακάτω, και τύπο σημείου γωνίας για τα ευθύγραμμα τμήματα.

Οι συντεταγμένες διαδρομής κανονικοποιούνται στις διαστάσεις της διαφάνειας: μια μετατόπιση X 0,25 αντιπροσωπεύει το ένα τέταρτο του πλάτους της διαφάνειας, όχι 0,25 μονάδες. Θετικό Y κινείται προς τα κάτω. Οι απόλυτες εντολές ορίζουν θέσεις στο σύστημα συντεταγμένων της διαδρομής· οι σχετικές εντολές ορίζουν μετατοπίσεις από την τρέχουσα θέση. Αυτό είναι ξεχωριστό από το [getOrigin](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioneffect/#getOrigin--), που επιλέγει το πλαίσιο αναφοράς της διαδρομής, και το [getPathEditMode](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioneffect/#getPathEditMode--), που ελέγχει πώς η διαδρομή κινείται όταν το σχήμα μετακινείται.

### **Δημιουργία Ευθείας Διαδρομής**

Δημιουργήστε μια συμπεριφορά κίνησης με σημείο εκκίνησης, ένα ευθύ τμήμα και εντολή λήξης. Το [IMotionPath.add](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotionpath/#add-int-android.graphics.PointF---int-boolean-) δέχεται τον τύπο εντολής, τα σημεία της, τον τύπο σημείου, και μια σημαία σχετικής συντεταγμένης.

Η εντολή εκκίνησης καθορίζει (0, 0), και η γραμμή λήγει στο (0.25, 0), δίνοντας στη διαδρομή οριζόντια μετατόπιση ένα τέταρτο του πλάτους της διαφάνειας. Η εντολή λήξης δεν έχει σημεία συντεταγμένων. Μόλις η διαδρομή αντιστοιχιστεί, η προσθήκη της συμπεριφοράς κίνησης στο εφέ συνδέει αυτή τη διαδρομή με το ορθογώνιο.

```java
import com.aspose.slides.*;
import android.graphics.PointF;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.PathRight, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    IMotionEffect motion = factory.createMotionEffect();
    motion.setOrigin(MotionOriginType.Layout);
    motion.getTiming().setDuration(2f);

    IMotionPath path = new MotionPath();
    path.add(MotionCommandPathType.MoveTo, new PointF[] { new PointF(0, 0) }, MotionPathPointsType.Auto, false);
    path.add(MotionCommandPathType.LineTo, new PointF[] { new PointF(0.25f, 0) }, MotionPathPointsType.Corner, false);
    path.add(MotionCommandPathType.End, new PointF[0], MotionPathPointsType.None, false);

    motion.setPath(path);
    effect.getBehaviors().add(motion);

    presentation.save("motion.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`motion.pptx` περιέχει μία συμπεριφορά κίνησης με τρεις εντολές διαδρομής. Τα παρακάτω παραδείγματα επεξεργασίας αρχείων χρησιμοποιούν αυτή τη γνωστή δομή.

### **Σύγκριση Απόλυτων και Σχετικών Συντεταγμένων**

Αυτά τα δύο αντικείμενα διαδρομής περιγράφουν την ίδια διαδρομή. Η απόλυτη εντολή λήγει στο (0.3, 0.1); η σχετική εντολή προσθέτει (0.1, 0.1) στην τρέχουσα θέση, (0.2, 0).

Και οι δύο διαδρομές ξεκινούν στην ίδια θέση. Για τη σχετική γραμμή, προσθέστε τις μετατοπίσεις X και Y στην τρέχουσα θέση για να βρείτε το σημείο λήξης· για την απόλυτη γραμμή, διαβάστε άμεσα το σημείο λήξης. Η αλλαγή της σημαίας χωρίς μετατροπή των συντεταγμένων θα περιγράψει διαφορετική διαδρομή.

```java
import com.aspose.slides.*;
import android.graphics.PointF;

MotionPath absolutePath = new MotionPath();
absolutePath.add(MotionCommandPathType.MoveTo, new PointF[] { new PointF(0.2f, 0) }, MotionPathPointsType.Auto, false);
absolutePath.add(MotionCommandPathType.LineTo, new PointF[] { new PointF(0.3f, 0.1f) }, MotionPathPointsType.Corner, false);

MotionPath relativePath = new MotionPath();
relativePath.add(MotionCommandPathType.MoveTo, new PointF[] { new PointF(0.2f, 0) }, MotionPathPointsType.Auto, false);
relativePath.add(MotionCommandPathType.LineTo, new PointF[] { new PointF(0.1f, 0.1f) }, MotionPathPointsType.Corner, true);
```

Αντιστοιχίστε όποια διαδρομή και αν είναι στη συμπεριφορά κίνησης για χρήση σε παρουσίαση. Το τελικό λογικό όρισμα επιλέγει σχετικές συντεταγμένες για εκείνη την εντολή.

### **Αντικατάσταση Γραμμής με Καμπύλη**

Ανοίξτε το `motion.pptx` και αντικαταστήστε την εντολή γραμμής με μια κυβική καμπύλη. Πρώτα δώστε τα δύο σημεία ελέγχου, μετά το σημείο λήξης.

Η θέση εκκίνησης παρέχεται από την προηγούμενη εντολή. Τα πρώτα δύο σημεία διαμορφώνουν την καμπύλη, ενώ το τρίτο είναι ο προορισμός· δεν πρόκειται για τρία διαδοχικά σημεία προορισμού. Η ενημέρωση του τύπου εντολής, του τύπου επεξεργασίας σημείου και του πίνακα σημείων μαζί διατηρεί το τμήμα συνεπές με τη νέα γεωμετρία του.

```java
import com.aspose.slides.*;
import android.graphics.PointF;

Presentation presentation = new Presentation("motion.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    IMotionEffect motion = (IMotionEffect)effect.getBehaviors().get_Item(0);

    IMotionPath path = motion.getPath();
    path.get_Item(1).setCommandType(MotionCommandPathType.CurveTo);
    path.get_Item(1).setPointsType(MotionPathPointsType.CurveSmooth);
    path.get_Item(1).setPoints(new PointF[] { new PointF(0.1f, 0), new PointF(0.2f, 0.1f), new PointF(0.3f, 0.1f) });

    presentation.save("curve.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Η διαδρομή στο `curve.pptx` εξακολουθεί να έχει τρεις εντολές· η μεσαία εντολή ορίζεται τώρα ως καμπύλη.


<!-- visual-explanation:custom-animation:start -->
[![Orange straight segment ends at .25,0; its blue cubic replacement uses two labelled control points and ends at .3,.1.](visual-custom-animation-b1f00ab59d82.svg)](visual-custom-animation-b1f00ab59d82.svg)

*The original line ends at (0.25, 0). Its cubic replacement uses control points (0.1, 0) and (0.2, 0.1), then ends at (0.3, 0.1). The preceding command supplies the start; control points are not successive destinations.*
<!-- visual-explanation:custom-animation:end -->

## **Έλεγχος και Επεξεργασία Αποθηκευμένης Διαδρομής**

Κάθε [IMotionCmdPath](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioncmdpath/) αποκαλύπτει τα [getPoints](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioncmdpath/#getPoints--), [getCommandType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioncmdpath/#getCommandType--), [getPointsType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioncmdpath/#getPointsType--), και [isRelative](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioncmdpath/#isRelative--). Τα παρακάτω παραδείγματα χρησιμοποιούν τη γνωστή τριστοιχειδής διαδρομή στο `motion.pptx`. Για αυθαίρετη είσοδο, εντοπίστε το επιθυμητό εφέ και ελέγξτε τους τύπους εντολών και τον αριθμό σημείων πριν την επεξεργασία με δείκτη.

### **Ανάγνωση Εντολών και Συντεταγμένων**

Διαβάστε τη διαδρομή χωρίς τροποποίηση. Οι εντολές `end` και `close-loop` δεν χρειάζονται σημεία, οπότε προβλέψτε έναν μηδενικό πίνακα σημείων.

Η έξοδος συνδυάζει κάθε αριθμητικό τύπο εντολής με τη σημαία σχετικής συντεταγμένης πριν αναγράψει τα σημεία του. Αυτό σας επιτρέπει να διακρίνετε ένα σημείο λήξης από μια μετατόπιση πριν τροποποιήσετε τη διαδρομή. Μια καμπύλη θα εμφανίσει τρία σημεία, ενώ η ευθεία γραμμή σε αυτό το αρχείο εμφανίζει μόνο ένα.

```java
import com.aspose.slides.*;
import android.graphics.PointF;

Presentation presentation = new Presentation("motion.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    IMotionEffect motion = (IMotionEffect)effect.getBehaviors().get_Item(0);

    IMotionPath path = motion.getPath();
    for (IMotionCmdPath segment : path)
    {
        System.out.println(segment.getCommandType() + ", relative: " + segment.isRelative());
        if (segment.getPoints() != null)
            for (PointF point : segment.getPoints())
                System.out.println("X=" + point.x + ", Y=" + point.y);
    }
} finally {
    presentation.dispose();
}
```

Η λίστα περιλαμβάνει σημείο εκκίνησης, ευθεία γραμμή απόλυτη που λήγει στο (0.25, 0) και εντολή λήξης.

### **Αλλαγή Τελικού Σημείου**

Ανοίξτε το `motion.pptx` και αντικαταστήστε τον πίνακα σημείων της γραμμής για να μετακινήσετε το τελικό της σημείο.

Στο αρχείο εισόδου, ο δείκτης 0 είναι η εντολή εκκίνησης και ο 1 η γραμμή. Η αντικατάσταση του μοναδικού σημείου της γραμμής αλλάζει τον προορισμό της χωρίς να αλλάξει τον τύπο της εντολής, το χρονοδιάγραμμα ή τη θέση της στη συλλογή. Επειδή η εντολή χρησιμοποιεί απόλυτες συντεταγμένες, το νέο ζεύγος ορίζει θέση αντί για προσθήκη μετατόπισης.

```java
import com.aspose.slides.*;
import android.graphics.PointF;

Presentation presentation = new Presentation("motion.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    IMotionEffect motion = (IMotionEffect)effect.getBehaviors().get_Item(0);
    motion.getPath().get_Item(1).setPoints(new PointF[] { new PointF(0.4f, 0.1f) });

    presentation.save("motion-endpoint.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Η γραμμή στο `motion-endpoint.pptx` λήγει στο (0.4, 0.1); το αρχικό αρχείο παραμένει αμετάβλητο.

### **Αντικατάσταση Τμηματος**

Χρησιμοποιήστε τα [insert](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotionpath/#insert-int-int-android.graphics.PointF---int-boolean-) και [removeAt](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotionpath/#removeAt-int-) για να αντικαταστήσετε τη γραμμή στο `motion.pptx`. Η εισαγωγή μετατοπίζει την παλιά γραμμή στο δείκτη 2.

Αυτό επιδεικνύει αντικατάσταση αντικειμένου εντολής αντί για επεξεργασία των υπαρχουσών συντεταγμένων του. Μετά την εισαγωγή, η συλλογή περιέχει προσωρινά την εντολή εκκίνησης, τη νέα γραμμή, την παλιά γραμμή και την εντολή λήξης. Η αφαίρεση του δείκτη 2 απορρίπτει την παλιά γραμμή και αφήνει τη νέα διαδρομή στη θέση της.

```java
import com.aspose.slides.*;
import android.graphics.PointF;

Presentation presentation = new Presentation("motion.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    IMotionEffect motion = (IMotionEffect)effect.getBehaviors().get_Item(0);

    IMotionPath path = motion.getPath();
    path.insert(1, MotionCommandPathType.LineTo, new PointF[] { new PointF(0.2f, 0.1f) }, MotionPathPointsType.Corner, false);
    path.removeAt(2);

    presentation.save("motion-edited.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Η αποθηκευμένη διαδρομή παραμένει τριών εντολών, με τη νέα γραμμή να λήγει στο (0.2, 0.1) και την εντολή λήξης στο τέλος.

## **Τροποποίηση και Επαλήθευση Υπάρχουσας Συμπεριφοράς**

Όταν δεν γνωρίζετε τον δείκτη της συμπεριφοράς, επιλέξτε την ανά τύπο. Αυτό το παράδειγμα ανοίγει το `rotation.pptx`, εντοπίζει το [IRotationEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/irotationeffect/), αλλάζει τη γωνία και ελέγχει την αποθηκευμένη τιμή μετά το άνοιγμα ξανά.

Ο έλεγχος τύπου επιτρέπει στην επανάληψη να παραλείπει συμπεριφορές που δεν είναι περιστροφές. Η δεύτερη φόρτωση διαβάζει το αποθηκευμένο αρχείο σε διαφορετικό αντικείμενο παρουσίασης, ώστε η σύγκριση να ελέγχει τα δεδομένα που έχουν παραμείνει, όχι την τιμή που παραμένει στη μνήμη. Το παράδειγμα αυτό εξακολουθεί να υποθέτει ότι το γνωστό εφέ είναι πρώτο στην κύρια ακολουθία· η επιλογή συμπεριφοράς ανά τύπο δεν εντοπίζει σωστά το εφέ σε αυθαίρετη παρουσίαση.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("rotation.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    for (IBehavior behavior : effect.getBehaviors())
    {
        if (behavior instanceof IRotationEffect) {
            IRotationEffect rotation = (IRotationEffect) behavior;
            rotation.setBy(180f);
        }
    }

    presentation.save("rotation-edited.pptx", SaveFormat.Pptx);

    Presentation reopened = new Presentation("rotation-edited.pptx");
    try {
        IEffect savedEffect = reopened.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

        for (IBehavior behavior : savedEffect.getBehaviors())
        {
            if (behavior instanceof IRotationEffect) {
                IRotationEffect rotation = (IRotationEffect) behavior;
                System.out.println("Rotation preserved: " + (Math.abs(rotation.getBy() - 180f) < 0.001f));
            }
        }
    } finally {
        reopened.dispose();
    }
} finally {
    presentation.dispose();
}
```

Η έξοδος είναι `Rotation preserved: true`. Εφαρμόστε το ίδιο μοτίβο ελέγχου τύπου σε άλλες συμπεριφορές. Για πλήρη έλεγχο διατήρησης, συγκρίνετε το σχήμα‑στόχο, το εφέ, τους τύπους και τη σειρά των συμπεριφορών, το χρονοδιάγραμμα, και τις εντολές διαδρομής. Χρησιμοποιήστε αριθμητική ανοχή για τιμές κινητής υποδιαστολής. Για παρουσίαση με άγνωστη διάταξη κίνησης, δείτε [Read Shape Animations](/slides/el/androidjava/shape-animation/#read-shape-animations) για διέλευση κύριων και διαδραστικών ακολουθιών.

## **Σειρά Συμπεριφορών, Προεπιλογές και Αναπαραγωγή**

Η σειρά στο [IBehaviorCollection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorcollection/) είναι η αποθηκευμένη σειρά των λειτουργιών ενός εφέ. Δεν είναι λίστα αναπαραγωγής στην οποία κάθε συμπεριφορά περιμένει αυτόματα την προηγούμενη. Το χρονοδιάγραμμα και το περιβάλλον εφέ καθορίζουν τον προγραμματισμό. Οι συμπεριφορές μπορούν να επικαλύπτονται, και οι λειτουργίες στο ίδιο χαρακτηριστικό μπορεί να αλληλεπιδρούν μέσω των [getAdditive](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehavior/#getAdditive--) και [getAccumulate](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehavior/#getAccumulate--). Μην χρησιμοποιείτε μόνο την αναδιάταξη της συλλογής για να προγραμματίσετε “μετακίνηση, μετά περιστροφή”· χρησιμοποιήστε ρητό χρονοδιάγραμμα ή χωριστά εφέ όπως περιγράφεται στην [Κίνηση Σχήματος](/slides/el/androidjava/shape-animation/).

Το [getType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffect/#getType--) και το [getSubtype](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffect/#getSubtype--) του εφέ περιγράφουν το προεπιλεγμένο του. Δεν αποτελούν πλήρη περιγραφή ενός επεξεργασμένου δέντρου συμπεριφορών. Επιλέξτε το προεπιλεγμένο και τον υποτύπο πριν προσαρμόσετε τις συμπεριφορές: η αλλαγή του προεπιλεγμένου μπορεί να αναδημιουργήσει τη συλλογή και να αφαιρέσει τις προσαρμοσμένες λειτουργίες σας. Για παράδειγμα, η αλλαγή ενός προσαρμοσμένου εφέ Spin σε Fade μπορεί να αντικαταστήσει τη συμπεριφορά περιστροφής με set και filter. Επανεξετάστε τη συλλογή μετά την αλλαγή προεπιλογής ή υποτύπου. Η αφαίρεση προεπιλεγμένων συμπεριφορών μπορεί επίσης να διαγράψει λειτουργίες ορατότητας ή αρχικοποίησης που απαιτούνται από την προεπιλογή. Τα παραδείγματα χρησιμοποιούν εμφανή σχήματα και αντικαθιστούν τις λειτουργίες· δεν επαναδημιουργούν κάθε υλοποίηση προεπιλογής.

## **Συμβατότητα Μορφής**

Ένα διατηρημένο δέντρο συμπεριφορών δεν εγγυάται ταυτόχρονη αναπαραγωγή σε κάθε προβολέα ή εξαγωγέα. Ελέγξτε τα αποθηκευμένα δεδομένα και την παραγόμενη έξοδο ξεχωριστά.

| Format or output | What to verify |
| --- | --- |
| PPTX | Use as the primary format for these examples. Reopen it to verify the editable behavior tree, then check playback in the intended PowerPoint version. |
| PPT | Legacy binary representation can differ from PPTX. Test a separate save-and-reopen cycle and playback; do not infer support for every custom combination from successful PPTX output. |
| PDF, PNG, JPEG, and other static slide images | Contain a static slide representation, not a playable behavior timeline or a guaranteed final animation frame. |
| [HTML5](/slides/el/androidjava/export-to-html5/) | Can play supported animations when shape animation is enabled in the export options. Test custom combinations in the browser. |
| [Animated GIF](/slides/el/androidjava/convert-powerpoint-to-animated-gif/) | Stores rendered frames, not editable behaviors or click‑triggered interaction. Check the actual rendered motion. |
| [Video](/slides/el/androidjava/convert-powerpoint-to-video/) | Render animation frames and encode them as video. Support is limited to the renderer's [supported animations and effects](/slides/el/androidjava/convert-powerpoint-to-video/#supported-animations-and-effects); commands and interactive events do not become an editable timeline. |

## **Συχνές Ερωτήσεις**

**Γιατί το εφέ μου περιέχει συμπεριφορές πριν προσθέσω κάτι;**

Η δημιουργία προεπιλεγμένου εφέ μπορεί να δημιουργήσει τις υποκείμενες λειτουργίες του. Ελέγξτε τες πριν αποφασίσετε αν θα επεκτείνετε το προεπιλεγμένο ή θα αντικαταστήσετε τις συμπεριφορές του.

**Η μετακίνηση μιας συμπεριφοράς στην αρχή την κάνει να παίζει πρώτη;**

Δεν απαραίτητα. Η σειρά της συλλογής δεν αντικαθιστά το χρονοδιάγραμμα. Ελέγξτε καθυστερήσεις, διάρκειες και αλληλεπιδράσεις μεταξύ λειτουργιών στο ίδιο χαρακτηριστικό.

**Γιατί η εντολή λήξης δεν έχει σημεία;**

Σηματοδοτεί το τέλος της διαδρομής και δεν χρειάζεται συντεταγμένες. Ελέγξτε για μηδενικό πίνακα σημείων όταν ελέγχετε μια διαδρομή που διαβάστηκε από αρχείο.

**Μα επιβεβαιώνεται η αναπαραγωγή με έναν επιτυχημένο κύκλο αποθήκευσης‑ανοίγματος;**

Όχι. Το άνοιγμα ελέγχει τη διατήρηση των ιδιοτήτων που ελέγξατε. Δοκιμάστε το πρόγραμμα παρουσίασης ή την εξαγωγή animation ξεχωριστά για να επιβεβαιώσετε τη οπτική συμπεριφορά.