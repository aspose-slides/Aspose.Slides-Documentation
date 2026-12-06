---
title: Δημιουργία και τροποποίηση προσαρμοσμένων συμπεριφορών κίνησης σε Java
linktitle: Προσαρμοσμένη κίνηση
type: docs
weight: 151
url: /el/java/custom-animation/
keywords:
- προσαρμοσμένη κίνηση
- συμπεριφορά κίνησης
- διαδρομή κίνησης
- PowerPoint
- παρουσίαση
- Java
- Aspose.Slides
description: "Δημιουργήστε, επιθεωρήστε και τροποποιήστε προσαρμοσμένες συμπεριφορές κίνησης και επεξεργάσιμες διαδρομές κίνησης σε παρουσιάσεις PowerPoint με το Aspose.Slides για Java."
---
## **Επισκόπηση**

Οι προσαρμοσμένες συμπεριφορές κίνησης σας επιτρέπουν να ελέγχετε μεμονωμένες λειτουργίες εντός ενός εφέ κίνησης, όπως η αλλαγή χρώματος, η περιστροφή ενός σχήματος ή η ακολουθία επεξεργάσιμης διαδρομής κίνησης. Αυτός ο οδηγός δείχνει πώς να δημιουργείτε και να συνδυάζετε συμπεριφορές, να διαμορφώνετε το χρόνο τους, να επιθεωρείτε και να τροποποιείτε υπάρχουσες κινήσεις και να επαληθεύετε ότι οι ιδιότητές τους διατηρούνται μετά την αποθήκευση και το άνοιγμα μιας παρουσίασης.

Για προορισμένα εφέ και ενεργοποιητές κλικ, δείτε [Κίνηση Σχήματος](/slides/el/java/shape-animation/).

## **Κατανοήστε το Μοντέλο Κίνησης**

Μια κίνηση οργανώνεται ως **Timeline → Sequence → Effect → Behaviors**:

- Η μέθοδος [getTimeline](https://reference.aspose.com/slides/java/com.aspose.slides/ibaseslide/#getTimeline--) επιστρέφει τη γραμμή χρόνου της διαφάνειας, η οποία περιέχει την κύρια ακολουθία της και τις διαδραστικές ακολουθίες.
- Ένα [ISequence](https://reference.aspose.com/slides/java/com.aspose.slides/isequence/) περιέχει εφέ, ενδεχομένως με διαφορετικά σχήματα-στόχους.
- Ένα [IEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffect/) προσδιορίζει το σχήμα-στόχο, το προεπιλεγμένο, τον υποτύπο και το χρόνο του εφέ.
- Η συλλογή που επιστρέφεται από το [IEffect.getBehaviors](https://reference.aspose.com/slides/java/com.aspose.slides/ieffect/#getBehaviors--) περιέχει τις λειτουργίες που υλοποιούν το εφέ: αλλαγή χρώματος, κίνηση, περιστροφή, ορισμός ιδιότητας κ.λπ.

## **Δημιουργία Ατομικών Συμπεριφορών**

Καλέστε το [ISequence.addEffect](https://reference.aspose.com/slides/java/com.aspose.slides/isequence/#addEffect-com.aspose.slides.IShape-int-int-int-) για να δημιουργήσετε ένα εφέ και να αποκτήσετε πρόσβαση στη συλλογή [getBehaviors](https://reference.aspose.com/slides/java/com.aspose.slides/ieffect/#getBehaviors--). Ένα προεπιλεγμένο εφέ μπορεί να γεμίσει αυτόματα αυτή τη συλλογή. Διατηρήστε τις λειτουργίες του όταν επεκτείνετε το προεπιλεγμένο, ή χρησιμοποιήστε το [clear](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorcollection/#clear--) όταν θέλετε να τις αντικαταστήσετε σκόπιμα.

[IBehaviorFactory](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/) δημιουργεί τους οκτώ τύπους συμπεριφορών που απεικονίζονται παρακάτω. Η κίνηση καλύπτεται στο [Build a Motion Path](#build-a-motion-path). Κάθε απόσπασμα περιλαμβάνει τις εισαγωγές του· τοποθετήστε τις εκτελέσιμες δηλώσεις μέσα σε μία μέθοδο. Τα παραδείγματα επεξεργασίας που ακολουθούν αναφέρουν ποιο αρχείο εξόδου χρησιμοποιούν.

### **Περιστροφή**

Χρησιμοποιήστε το [createRotationEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createRotationEffect--) για να δημιουργήσετε μια περιστροφή. Το [getBy](https://reference.aspose.com/slides/java/com.aspose.slides/irotationeffect/#getBy--) καθορίζει γωνία σε μοίρες· τα [getFrom](https://reference.aspose.com/slides/java/com.aspose.slides/irotationeffect/#getFrom--) και [getTo](https://reference.aspose.com/slides/java/com.aspose.slides/irotationeffect/#getTo--) ορίζουν τα άκρα.

Το παράδειγμα ξεκινά με εφέ Spin, αντικαθιστά τις προεπιλεγμένες λειτουργίες του με μία συμπεριφορά περιστροφής και δίνει σε αυτή τη λειτουργία διάρκεια δύο δευτερολέπτων. Μία σχετική γωνία 90 μοιρών εκφράζει τέταρτο κύκλο από την αρχική προσανατολισμό του σχήματος, επομένως δεν απαιτείται ρητή γωνία εκκίνησης.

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

`rotation.pptx` περιέχει ένα σχήμα και μία συμπεριφορά περιστροφής. Η συλλογή, ο χρόνος και τα παραδείγματα επεξεργασίας περιστροφής παρακάτω χρησιμοποιούν αυτό το αρχείο.

### **Κλίμακα**

Χρησιμοποιήστε το [createScaleEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createScaleEffect--) με X/Y ποσοστά: τα [getFrom](https://reference.aspose.com/slides/java/com.aspose.slides/iscaleeffect/#getFrom--) και [getTo](https://reference.aspose.com/slides/java/com.aspose.slides/iscaleeffect/#getTo--) περιγράφουν το αρχικό και τελικό μέγεθος, ενώ το [getBy](https://reference.aspose.com/slides/java/com.aspose.slides/iscaleeffect/#getBy--) περιγράφει τη σχετική αλλαγή. Εδώ, 100 σημαίνει το αρχικό μέγεθος.

Το παράδειγμα αυξάνει και τις δύο διαστάσεις από 100 % σε 125 % σε δύο δευτερόλεπτα. Η χρήση ίσων οριζόντιων και κάθετων ποσοστών διατηρεί τις αναλογίες του σχήματος· διαφορετικά ποσοστά θα τεντώσουν τη μία διάσταση περισσότερο από την άλλη.

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.GrowShrink, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    IScaleEffect scale = factory.createScaleEffect();
    scale.setFrom(new Point2D.Float(100, 100));
    scale.setTo(new Point2D.Float(125, 125));
    scale.getTiming().setDuration(2f);

    effect.getBehaviors().add(scale);

    presentation.save("scale.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Χρώμα**

Επιλέξτε πώς το PowerPoint παρεμβάλει μεταξύ των χρωμάτων γεμίσματος [getFrom](https://reference.aspose.com/slides/java/com.aspose.slides/icoloreffect/#getFrom--) και [getTo](https://reference.aspose.com/slides/java/com.aspose.slides/icoloreffect/#getTo--) με το [IColorEffect.setColorSpace](https://reference.aspose.com/slides/java/com.aspose.slides/icoloreffect/#setColorSpace-int-). Το [ColorSpace.RGB](https://reference.aspose.com/slides/java/com.aspose.slides/colorspace/#RGB) παρεμβάλει τα κανάλια κόκκινου, πράσινου και μπλε. Το HSL χρησιμοποιεί απόχρωση, κορεσμό και φωτεινότητα. Για το HSL, το [IColorEffect.setDirection](https://reference.aspose.com/slides/java/com.aspose.slides/icoloreffect/#setDirection-int-) επιλέγει την κατεύθυνση [clockwise or counterclockwise](https://reference.aspose.com/slides/java/com.aspose.slides/colordirection/) γύρω από τον χρονοδιάγραμμα απόχρωσης. Και οι δύο κατευθύνσεις παίζουν από το αρχικό χρώμα στο τελικό ενώ το σχήμα παραμένει στη θέση του.

Το παράδειγμα χρησιμοποιεί το [createColorEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createColorEffect--) για να κινήσει το γέμισμα τριών ορθογωνίων από κόκκινο σε μπλε. Όλα τα τρία ξεκινούν μαζί και τρέχουν για έξι δευτερόλεπτα.

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IBehaviorFactory factory = new BehaviorFactory();

    String[] labels = { "RGB", "HSL clockwise", "HSL counterclockwise" };
    int[] spaces = { ColorSpace.RGB, ColorSpace.HSL, ColorSpace.HL };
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

Ανοίξτε το `color-spaces.pptx` στο PowerPoint και πατήστε **F5** για να ξεκινήσετε την παρουσίαση. Παρακολουθήστε τα γέμιστρα στη μέση της μετάβασης. Το ορθογώνιο RGB περνά από σκούρο μωβ, το ορθογώνιο HSL (σωστή φορά) από πράσινο, και το ορθογώνιο HSL (αντίστροφη) από φωτεινό ματζέντα.

![Τρία ορθογώνια που αλλάζουν από κόκκινο σε μπλε στο PowerPoint, μέσω σκούρου μωβ, πράσινου και ματζέντας αντίστοιχα.](color-spaces.gif)

### **Φίλτρο**

Χρησιμοποιήστε το [createFilterEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createFilterEffect--) για να επιλέξετε ένα ξέπλυμα. Τα [getType](https://reference.aspose.com/slides/java/com.aspose.slides/ifiltereffect/#getType--), [getSubtype](https://reference.aspose.com/slides/java/com.aspose.slides/ifiltereffect/#getSubtype--), και [getReveal](https://reference.aspose.com/slides/java/com.aspose.slides/ifiltereffect/#getReveal--) καθορίζουν το φίλτρο, την κατεύθυνση και το αν αποκαλύπτεται ή κρύβεται το σχήμα.

Αυτό το παράδειγμα ρυθμίζει ένα ξέπλυμα δύο δευτερολέπτων που αποκαλύπτει το σχήμα με το υποτύπο δεξιάς κατεύθυνσης. Οι ρυθμίσεις του φίλτρου ανήκουν στη συμπεριφορά μέσα στο εφέ, οπότε ρυθμίζονται μετά την αφαίρεση των αρχικών λειτουργιών του προεπιλεγμένου εφέ.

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

Χρησιμοποιήστε το [createPropertyEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createPropertyEffect--) για να κινήσετε τη διαφάνεια. Τα [getFrom](https://reference.aspose.com/slides/java/com.aspose.slides/ipropertyeffect/#getFrom--), [getTo](https://reference.aspose.com/slides/java/com.aspose.slides/ipropertyeffect/#getTo--), και [getBy](https://reference.aspose.com/slides/java/com.aspose.slides/ipropertyeffect/#getBy--) είναι συμβολοσειρές που ερμηνεύονται με το [getValueType](https://reference.aspose.com/slides/java/com.aspose.slides/ipropertyeffect/#getValueType--) και το [getCalcMode](https://reference.aspose.com/slides/java/com.aspose.slides/ipropertyeffect/#getCalcMode--). Επιλέξτε άκρα ή σχετική μετατόπιση αντί να ορίσετε και τα τρία απροσδόκητα.

Εδώ, το επιλεγμένο χαρακτηριστικό είναι η διαφάνεια, και οι αριθμητικές συμβολοσειρές αντιπροσωπεύουν αλλαγή από 25 % διαφάνειας σε πλήρη διαφάνεια. Η γραμμική παρεμβολή περιγράφει μια βαθμιαία αλλαγή μεταξύ αυτών των τιμών. Όταν προσαρμόζετε αυτό το παράδειγμα σε άλλο χαρακτηριστικό, επιλέξτε τύπο τιμής και τιμές άκρων κατάλληλες για το χαρακτηριστικό αυτό.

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

### **Ορισμός**

Χρησιμοποιήστε το [createSetEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createSetEffect--) για να ορίσετε ορατότητα μέσω του [getTo](https://reference.aspose.com/slides/java/com.aspose.slides/iseteffect/#getTo--). Μια συμπεριφορά set δεν παρεμβάλει μεταξύ των άκρων.

Το παράδειγμα επιλέγει το χαρακτηριστικό ορατότητας και ορίζει τη συμβολοσειρά `visible` όταν εκτελείται η συμπεριφορά. Το ορθογώνιο είναι ήδη ορατό σε αυτή τη μίνι παρουσίαση, οπότε η ανάθεση μπορεί να μην παράγει εμφανή οπτική αλλαγή από μόνη της. Μία τέτοια λειτουργία είναι χρήσιμη ως μέρος μεγαλύτερου εφέ που ελέγχει επίσης πότε το σχήμα κρύβεται ή γίνεται ορατό.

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

Χρησιμοποιήστε το [createCommandEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createCommandEffect--) και ρυθμίστε τα [getType](https://reference.aspose.com/slides/java/com.aspose.slides/icommandeffect/#getType--), [getCommandString](https://reference.aspose.com/slides/java/com.aspose.slides/icommandeffect/#getCommandString--), και [getShapeTarget](https://reference.aspose.com/slides/java/com.aspose.slides/icommandeffect/#getShapeTarget--). Τοποθετήστε μια ηχογράφημα WAV με όνομα `sample.wav` στον φάκελο εργασίας. Αυτό το παράδειγμα το ενσωματώνει με το [addAudioFrameEmbedded](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addAudioFrameEmbedded-float-float-float-float-java.io.InputStream-) και προσθέτει εντολή αναπαραγωγής στο ηχητικό πλαίσιο.

Το ηχητικό πλαίσιο είναι τόσο ο στόχος του εφέ όσο και ο στόχος της εντολής. Αυτό συνδέει το αίτημα αναπαραγωγής με την ενσωματωμένη ηχογράφηση· μια συμβολοσειρά εντολής από μόνη της δεν προσδιορίζει ποιο αντικείμενο πολυμέσων ελέγχει. Το εφέ ρυθμίζεται να ξεκινά με κλικ κατά τη διάρκεια της παρουσίασης.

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

Η αποθήκευση αποθηκεύει την εντολή στο `command.pptx`; δεν αναπαράγει την ηχογράφηση. Η αναπαραγωγή απαιτεί ένα πρόγραμμα προβολής που υποστηρίζει την εντολή και τον στόχο πολυμέσων της.

## **Διαχείριση της Συλλογής Συμπεριφορών**

[IBehaviorCollection](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorcollection/) υποστηρίζει τις μεθόδους [add](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorcollection/#add-com.aspose.slides.IBehavior-), [insert](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorcollection/#insert-int-com.aspose.slides.IBehavior-), [remove](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorcollection/#remove-com.aspose.slides.IBehavior-), και [removeAt](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorcollection/#removeAt-int-). Αυτό το παράδειγμα ανοίγει το `rotation.pptx`, προσθέτει κλιμάκωση, τη μετακινεί πριν την περιστροφή και αφαιρεί την περιστροφή. Η αφαίρεση και η επανεισαγωγή του ίδιου αντικειμένου αλλάζει τη θέση του χωρίς να δημιουργεί αντίγραφο.

Η ακολουθία των επεξεργασιών αλλάζει τη συλλογή από περιστροφή–κλιμάκωση σε κλιμάκωση–περιστροφή και τέλος σε κλιμάκωση μόνο. Οι δείκτες αναφέρονται στη τρέχουσα συλλογή, επομένως η αφαίρεση χρησιμοποιεί το νέο δείκτη της περιστροφής μετά την αναδιάταξη. Η τελική απαρίθμηση επιβεβαιώνει ποια συμπεριφορά θα αποθηκευτεί.

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

Presentation presentation = new Presentation("rotation.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    IBehaviorCollection behaviors = effect.getBehaviors();

    IBehaviorFactory factory = new BehaviorFactory();
    IScaleEffect scale = factory.createScaleEffect();
    scale.setTo(new Point2D.Float(125, 125));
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

Η έξοδος είναι `ScaleEffect`: παραμένει μόνο η κλιμάκωση. Η σειρά της συλλογής από μόνη της δεν προγραμματίζει τις συμπεριφορές η μία μετά την άλλη. Καθαρίστε τη συλλογή μόνο όταν αντικαθιστάτε όλες τις λειτουργίες της.

## **Διαμόρφωση Χρόνου Συμπεριφοράς**

[IBehavior.getTiming](https://reference.aspose.com/slides/java/com.aspose.slides/ibehavior/#getTiming--) αποκαλύπτει το [ITiming](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/), ανεξάρτητα από το [IEffect.getTiming](https://reference.aspose.com/slides/java/com.aspose.slides/ieffect/#getTiming--). Ο χρόνος εφέ προγραμματίζει το περιβάλλον εφέ· ο χρόνος συμπεριφοράς περιγράφει μια λειτουργία μέσα σ' αυτό.

### **Ορισμός Διάρκειας, Καθυστέρησης, Επανάληψης και Επιτάχυνσης**

Ανοίξτε το `rotation.pptx` και ορίστε τη διάρκεια ([getDuration](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getDuration--)) και την καθυστέρηση ενεργοποίησης ([getTriggerDelayTime](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getTriggerDelayTime--)) σε δευτερόλεπτα, έπειτα διαμορφώστε τον αριθμό επαναλήψεων μέσω του [setRepeatCount](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#setRepeatCount-float-). Τα [getAccelerate](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getAccelerate--) και [getDecelerate](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getDecelerate--) είναι κλάσματα της διάρκειας· διατηρήστε το άθροισμά τους το πολύ 1.

Το αρχείο εισόδου είναι το αρχείο που δημιουργήθηκε στο παράδειγμα περιστροφής, όπου η πρώτη συμπεριφορά είναι γνωστό ότι είναι περιστροφή. Αυτό το παράδειγμα αλλάζει μόνο το χρόνο αυτής της συμπεριφοράς· η γωνία των 90 μοιρών παραμένει αμετάβλητη. Η διατήρηση της γωνίας και του χρόνου ξεχωριστά καθιστά πιο εύκολο τον ρυθμό χωρίς επανδόμηση της κίνησης.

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

Η συμπεριφορά χρησιμοποιεί διάρκεια δύο δευτερολέπτων, καθυστέρηση μισού δευτερολέπτου και αριθμό επανάληψης 3. Το πρώτο και το τελευταίο 20 % της διάρκειάς της χρησιμοποιείται για επιτάχυνση και επιβράδυνση.

Άλλες πολιτικές επανάληψης περιλαμβάνουν τα [getRepeatDuration](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getRepeatDuration--), [getRepeatUntilEndSlide](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getRepeatUntilEndSlide--), και [getRepeatUntilNextClick](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getRepeatUntilNextClick--); επιλέξτε μία πολιτική αντί να τις ενεργοποιείτε όλες μαζί. Το [getAutoReverse](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getAutoReverse--) παίζει την κίνηση ανάποδα μετά το προώθημα. Η επιτάχυνση και η επιβράδυνση εφαρμόζονται σε συνεχείς αλλαγές, όχι σε διακριτές αναθέσεις ή εντολές.

## **Δημιουργία Διαδρομής Κίνησης**

Χρησιμοποιήστε το [createMotionEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createMotionEffect--) για να δημιουργήσετε κίνηση. Τα [getFrom](https://reference.aspose.com/slides/java/com.aspose.slides/imotioneffect/#getFrom--), [getTo](https://reference.aspose.com/slides/java/com.aspose.slides/imotioneffect/#getTo--), και [getBy](https://reference.aspose.com/slides/java/com.aspose.slides/imotioneffect/#getBy--) περιγράφουν συντεταγμένες ή μετατοπίσεις βάσει ποσοστών. Για επεξεργάσιμη διαδρομή, δημιουργήστε ένα [MotionPath](https://reference.aspose.com/slides/java/com.aspose.slides/motionpath/) και αναθέστε το με το [IMotionEffect.setPath](https://reference.aspose.com/slides/java/com.aspose.slides/imotioneffect/#setPath-com.aspose.slides.IMotionPath-). Το [IMotionPath](https://reference.aspose.com/slides/java/com.aspose.slides/imotionpath/) αποθηκεύει τις εντολές διαδρομής.

[MotionCommandPathType](https://reference.aspose.com/slides/java/com.aspose.slides/motioncommandpathtype/) επιλέγει τη λειτουργία:

| Command | Points | Meaning |
| --- | --- | --- |
| MoveTo | One | Set the starting position. |
| LineTo | One | Move along a straight segment to its endpoint. |
| CurveTo | Three | Follow a cubic curve defined by two control points and an endpoint. |
| CloseLoop | None | Return to the starting position. |
| End | None | Finish the path. |

[MotionPathPointsType](https://reference.aspose.com/slides/java/com.aspose.slides/motionpathpointstype/) περιγράφει χαρακτηριστικά επεξεργασίας σημείων, όπως γωνιακά ή λεια σημεία. Δεν αντικαθιστά τον τύπο εντολής. Χρησιμοποιήστε τύπο σημείου καμπύλης για το παράδειγμα καμπύλης παρακάτω και τύπο σημείου γωνίας για τα ευθύ γραμμικά τμήματα.

Οι συντεταγμένες της διαδρομής είναι κανονικοποιημένες στις διαστάσεις της διαφάνειας: μια μετατόπιση X 0,25 αντιπροσωπεύει το ένα τέταρτο του πλάτους της διαφάνειας, όχι 0,25 μονάδες. Θετικό Y τρέχει προς τα κάτω. Οι απόλυτες εντολές καθορίζουν θέσεις στο σύστημα συντεταγμένων της διαδρομής· οι σχετικές εντολές καθορίζουν μετατοπίσεις από την τρέχουσα θέση. Αυτό είναι διαφορετικό από το [getOrigin](https://reference.aspose.com/slides/java/com.aspose.slides/imotioneffect/#getOrigin--) που επιλέγει το πλαίσιο αναφοράς της διαδρομής, και το [getPathEditMode](https://reference.aspose.com/slides/java/com.aspose.slides/imotioneffect/#getPathEditMode--) που ελέγχει πώς η διαδρομή κινείται όταν το σχήμα μετακινείται.

### **Δημιουργία Ευθείας Διαδρομής**

Δημιουργήστε μια συμπεριφορά κίνησης με σημείο εκκίνησης, ένα ευθύ τμήμα και εντολή λήξης. Η μέθοδος [IMotionPath.add](https://reference.aspose.com/slides/java/com.aspose.slides/imotionpath/#add-int-java.awt.geom.Point2D.Float---int-boolean-) δέχεται τον τύπο εντολής, τα σημεία του, τον τύπο σημείου και μια σημαία σχετική-συντεταγμένης.

Η εντολή εκκίνησης καθορίζει (0, 0), και η γραμμή λήγει στο (0.25, 0), δίνοντας στη διαδρομή οριζόντια μετατόπιση του ενός τετάρτου του πλάτους της διαφάνειας. Η εντολή λήξης δεν έχει σημεία συντεταγμένων. Μόλις η διαδρομή ανατεθεί, η προσθήκη της συμπεριφοράς κίνησης στο εφέ συνδέει αυτή τη διαδρομή με το ορθογώνιο.

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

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
    path.add(MotionCommandPathType.MoveTo, new Point2D.Float[] { new Point2D.Float(0, 0) }, MotionPathPointsType.Auto, false);
    path.add(MotionCommandPathType.LineTo, new Point2D.Float[] { new Point2D.Float(0.25f, 0) }, MotionPathPointsType.Corner, false);
    path.add(MotionCommandPathType.End, new Point2D.Float[0], MotionPathPointsType.None, false);

    motion.setPath(path);
    effect.getBehaviors().add(motion);

    presentation.save("motion.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`motion.pptx` περιέχει μία συμπεριφορά κίνησης με τρεις εντολές διαδρομής. Τα παρακάτω παραδείγματα επεξεργασίας αρχείων χρησιμοποιούν αυτή τη γνωστή δομή.

### **Σύγκριση Απόλυτων και Σχετικών Συντεταγμένων**

Αυτά τα δύο αντικείμενα διαδρομής περιγράφουν την ίδια διαδρομή. Η απόλυτη εντολή λήγει στο (0.3, 0.1); η σχετική εντολή προσθέτει (0.1, 0.1) στη τρέχουσα θέση, (0.2, 0).

Και οι δύο διαδρομές ξεκινούν στην ίδια θέση. Για τη σχετική γραμμή, προσθέστε τις μετατοπίσεις X και Y στη τρέχουσα θέση για να λάβετε το άκρο· για την απόλυτη γραμμή, διαβάστε το άκρο απευθείας. Η αλλαγή της σημαίας χωρίς μετατροπή των συντεταγμένων θα περιέγραφε διαφορετική διαδρομή.

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

MotionPath absolutePath = new MotionPath();
absolutePath.add(MotionCommandPathType.MoveTo, new Point2D.Float[] { new Point2D.Float(0.2f, 0) }, MotionPathPointsType.Auto, false);
absolutePath.add(MotionCommandPathType.LineTo, new Point2D.Float[] { new Point2D.Float(0.3f, 0.1f) }, MotionPathPointsType.Corner, false);

MotionPath relativePath = new MotionPath();
relativePath.add(MotionCommandPathType.MoveTo, new Point2D.Float[] { new Point2D.Float(0.2f, 0) }, MotionPathPointsType.Auto, false);
relativePath.add(MotionCommandPathType.LineTo, new Point2D.Float[] { new Point2D.Float(0.1f, 0.1f) }, MotionPathPointsType.Corner, true);
```

Αναθέστε οποιαδήποτε διαδρομή σε μια συμπεριφορά κίνησης για χρήση σε παρουσίαση. Το τελικό λογικό όρισμα επιλέγει σχετικές συντεταγμένες για εκείνη την εντολή.

### **Αντικατάσταση Γραμμής με Καμπύλη**

Ανοίξτε το `motion.pptx` και αντικαταστήστε την εντολή γραμμής του με μια κυρτή καμπύλη. Παρέχετε πρώτα τα δύο σημεία ελέγχου, και στη συνέχεια το άκρο.

Η αρχική θέση παρέχεται από την προηγούμενη εντολή. Τα πρώτα δύο σημεία διαμορφώνουν την καμπύλη, ενώ το τρίτο είναι ο προορισμός της· δεν είναι τρία διαδοχικά σημεία προορισμού. Η ενημέρωση του τύπου εντολής, του τύπου επεξεργασίας σημείων και του πίνακα σημείων μαζί διατηρεί το τμήμα συνεπές με τη νέα γεωμετρία του.

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

Presentation presentation = new Presentation("motion.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    IMotionEffect motion = (IMotionEffect)effect.getBehaviors().get_Item(0);

    IMotionPath path = motion.getPath();
    path.get_Item(1).setCommandType(MotionCommandPathType.CurveTo);
    path.get_Item(1).setPointsType(MotionPathPointsType.CurveSmooth);
    path.get_Item(1).setPoints(new Point2D.Float[] { new Point2D.Float(0.1f, 0), new Point2D.Float(0.2f, 0.1f), new Point2D.Float(0.3f, 0.1f) });

    presentation.save("curve.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Η διαδρομή στο `curve.pptx` εξακολουθεί να έχει τρεις εντολές· η μεσαία εντολή τώρα ορίζει καμπύλη.


<!-- visual-explanation:custom-animation:start -->
[![Τρία ορθογώνια που αλλάζουν από κόκκινο σε μπλε στο PowerPoint, μέσω σκούρου μωβ, πράσινου και ματζέντας αντίστοιχα.](visual-custom-animation-b1f00ab59d82.svg)](visual-custom-animation-b1f00ab59d82.svg)

*Η αρχική γραμμή λήγει στο (0.25, 0). Η κυρτή αντικατάστασή της χρησιμοποιεί σημεία ελέγχου (0.1, 0) και (0.2, 0.1), και λήγει στο (0.3, 0.1). Η προηγούμενη εντολή παρέχει την εκκίνηση· τα σημεία ελέγχου δεν είναι διαδοχικοί προορισμοί.*
<!-- visual-explanation:custom-animation:end -->

## **Επιθεώρηση και Επεξεργασία Αποθηκευμένης Διαδρομής**

Κάθε [IMotionCmdPath](https://reference.aspose.com/slides/java/com.aspose.slides/imotioncmdpath/) εκθέτει τα [getPoints](https://reference.aspose.com/slides/java/com.aspose.slides/imotioncmdpath/#getPoints--), [getCommandType](https://reference.aspose.com/slides/java/com.aspose.slides/imotioncmdpath/#getCommandType--), [getPointsType](https://reference.aspose.com/slides/java/com.aspose.slides/imotioncmdpath/#getPointsType--), και [isRelative](https://reference.aspose.com/slides/java/com.aspose.slides/imotioncmdpath/#isRelative--). Τα παρακάτω παραδείγματα χρησιμοποιούν τη γνωστή διαδρομή τριών εντολών στο `motion.pptx`. Για τυχαία είσοδο, εντοπίστε το επιθυμητό εφέ και ελέγξτε τους τύπους εντολών και αριθμούς σημείων πριν την επεξεργασία κατά δείκτη.

### **Ανάγνωση Εντολών και Συντεταγμένων**

Διαβάστε τη διαδρομή χωρίς να την τροποποιήσετε. Εντολές λήξης και κλεισίματος βρόχου δεν χρειάζονται σημεία, επομένως επιτρέψτε έναν μηδενικό πίνακα σημείων.

Η έξοδος ζεύγει κάθε αριθμητικό τύπο εντολής με τη σημαία σχετικής-συντεταγμένης πριν την καταγραφή των σημείων της. Αυτό σας επιτρέπει να διακρίνετε ένα άκρο από μια μετατόπιση πριν την τροποποίηση της διαδρομής. Μια καμπύλη θα καταγράψει τρία σημεία, ενώ η ευθεία γραμμή σε αυτό το αρχείο καταγράγει μόνο ένα.

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

Presentation presentation = new Presentation("motion.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    IMotionEffect motion = (IMotionEffect)effect.getBehaviors().get_Item(0);

    IMotionPath path = motion.getPath();
    for (IMotionCmdPath segment : path)
    {
        System.out.println(segment.getCommandType() + ", relative: " + segment.isRelative());
        if (segment.getPoints() != null)
            for (Point2D.Float point : segment.getPoints())
                System.out.println("X=" + point.x + ", Y=" + point.y);
    }
} finally {
    presentation.dispose();
}
```

Η λίστα περιέχει σημείο εκκίνησης, μια απόλυτη γραμμή που λήγει στο (0.25, 0) και εντολή λήξης.

### **Αλλαγή Άκρου**

Ανοίξτε το `motion.pptx` και αντικαταστήστε τον πίνακα σημείων της γραμμής για να μετακινήσετε το άκρο της.

Στο αρχείο εισόδου, ο δείκτης 0 είναι η εντολή εκκίνησης και ο δείκτης 1 είναι η γραμμή. Η αντικατάσταση του μοναδικού σημείου της γραμμής αλλάζει τον προορισμό της χωρίς αλλαγή του τύπου εντολής, του χρόνου ή της θέσης στη συλλογή. Επειδή η εντολή χρησιμοποιεί απόλυτες συντεταγμένες, το νέο ζεύγος καθορίζει θέση αντί για προστέθηκε μετατόπιση.

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

Presentation presentation = new Presentation("motion.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    IMotionEffect motion = (IMotionEffect)effect.getBehaviors().get_Item(0);
    motion.getPath().get_Item(1).setPoints(new Point2D.Float[] { new Point2D.Float(0.4f, 0.1f) });

    presentation.save("motion-endpoint.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Η γραμμή στο `motion-endpoint.pptx` λήγει στο (0.4, 0.1); το αρχικό αρχείο παραμένει αμετάβλητο.

### **Αντικατάσταση Τμήματος**

Χρησιμοποιήστε το [insert](https://reference.aspose.com/slides/java/com.aspose.slides/imotionpath/#insert-int-int-java.awt.geom.Point2D.Float---int-boolean-) και το [removeAt](https://reference.aspose.com/slides/java/com.aspose.slides/imotionpath/#removeAt-int-) για να αντικαταστήσετε τη γραμμή στο `motion.pptx`. Η εισαγωγή μετατοπίζει την παλιά γραμμή στον δείκτη 2.

Αυτό δείχνει την αντικατάσταση ενός αντικειμένου εντολής αντί της επεξεργασίας των υπαρχουσών συντεταγμένων του. Μετά την εισαγωγή, η συλλογή περιέχει προσωρινά την εντολή εκκίνησης, την καινούρια γραμμή, την παλιά γραμμή και την εντολή λήξης. Η αφαίρεση του δείκτη 2 απορρίπτει την παλιά γραμμή και αφήνει τη νέα διαδρομή στη θέση της.

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

Presentation presentation = new Presentation("motion.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    IMotionEffect motion = (IMotionEffect)effect.getBehaviors().get_Item(0);

    IMotionPath path = motion.getPath();
    path.insert(1, MotionCommandPathType.LineTo, new Point2D.Float[] { new Point2D.Float(0.2f, 0.1f) }, MotionPathPointsType.Corner, false);
    path.removeAt(2);

    presentation.save("motion-edited.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Η αποθηκευμένη διαδρομή εξακολουθεί να έχει τρεις εντολές, με τη νέα γραμμή να λήγει στο (0.2, 0.1) και την εντολή λήξης στο τέλος.

## **Τροποποίηση και Επαλήθευση Υπάρχουσας Συμπεριφοράς**

Όταν ο δείκτης της συμπεριφοράς είναι άγνωστος, επιλέξτε τη βάσει τύπου. Αυτό το παράδειγμα ανοίγει το `rotation.pptx`, εντοπίζει το [IRotationEffect](https://reference.aspose.com/slides/java/com.aspose.slides/irotationeffect/), αλλάζει τη γωνία και ελέγχει την αποθηκευμένη τιμή μετά το άνοιγμα ξανά.

Ο έλεγχος τύπου επιτρέπει στο βρόχο να παραλείψει συμπεριφορές που δεν είναι περιστροφές. Η δεύτερη φόρτωση διαβάζει το αποθηκευμένο αρχείο σε διαφορετικό αντικείμενο παρουσίασης, ώστε η σύγκριση να ελέγχει τα διατηρημένα δεδομένα και όχι την τιμή που παραμένει στη μνήμη. Το παράδειγμα υποθέτει ότι το γνωστό εφέ είναι πρώτο στην κύρια ακολουθία· η επιλογή συμπεριφοράς βάσει τύπου δεν εντοπίζει το σωστό εφέ σε τυχαία παρουσίαση.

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

Η έξοδος είναι `Rotation preserved: true`. Εφαρμόστε το ίδιο μοτίβο ελέγχου τύπου σε άλλες συμπεριφορές. Για πλήρη έλεγχο διατήρησης, συγκρίνετε το σχήμα-στόχο, το εφέ, τους τύπους και τη σειρά των συμπεριφορών, το χρόνο, και τις εντολές διαδρομής. Χρησιμοποιήστε αριθμητική ανοχή για τιμές κινητής υποδιαστολής. Για παρουσίαση με άγνωστη διάταξη κίνησης, δείτε [Read Shape Animations](/slides/el/java/shape-animation/#read-shape-animations) για τη διέλευση των κύριων και διαδραστικών ακολουθιών.

## **Σειρά Συμπεριφορών, Προεπιλογές και Αναπαραγωγή**

Η σειρά στην [IBehaviorCollection](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorcollection/) είναι η αποθηκευμένη σειρά των λειτουργιών ενός εφέ. Δεν είναι λίστα αναπαραγωγής όπου κάθε συμπεριφορά περιμένει αυτόματα την προηγούμενη. Ο χρόνος και το περιβάλλον εφέ καθορίζουν το προγραμματισμό. Οι συμπεριφορές μπορούν να επικαλύπτονται, και οι λειτουργίες στην ίδια ιδιότητα μπορεί να αλληλεπιδράσουν μέσω των [getAdditive](https://reference.aspose.com/slides/java/com.aspose.slides/ibehavior/#getAdditive--) και [getAccumulate](https://reference.aspose.com/slides/java/com.aspose.slides/ibehavior/#getAccumulate--). Μην χρησιμοποιείτε μόνο την επαναταξινόμηση της συλλογής για να προγραμματίσετε “μετακίνηση, έπειτα περιστροφή”; χρησιμοποιήστε ρητό χρόνο ή ξεχωριστά εφέ όπως περιγράφεται στο [Shape Animation](/slides/el/java/shape-animation/).

Ο [getType](https://reference.aspose.com/slides/java/com.aspose.slides/ieffect/#getType--) και ο [getSubtype](https://reference.aspose.com/slides/java/com.aspose.slides/ieffect/#getSubtype--) του εφέ περιγράφουν το προεπιλεγμένο του εφέ. Δεν αποτελούν πλήρη περιγραφή ενός επεξεργασμένου δέντρου συμπεριφορών. Επιλέξτε το προεπιλεγμένο και το υποτύπο πριν προσαρμόσετε συμπεριφορές: η αλλαγή του προεπιλεγμένου μπορεί να ξαναχτίσει τη συλλογή και να διαγράψει τις προσαρμοσμένες λειτουργίες σας. Για παράδειγμα, η αλλαγή ενός προσαρμοσμένου εφέ Spin σε Fade μπορεί να αντικαταστήσει τη συμπεριφορά περιστροφής με set και filter. Ελέγξτε ξανά τη συλλογή μετά την αλλαγή προεπιλογής ή υποτύπου. Η εκκαθάριση των προεπιλεγμένων συμπεριφορών μπορεί επίσης να αφαιρέσει λειτουργίες ορατότητας ή αρχικοποίησης που απαιτούνται από το προεπιλεγμένο. Τα παραδείγματα χρησιμοποιούν σχήματα ορατά και αντικαθιστούν τις συμπεριφορές· δεν επαναδημιουργούν κάθε υλοποίηση προεπιλογής.

## **Συμβατότητα Μορφών**

Ένα διατηρημένο δέντρο συμπεριφορών δεν εγγυάται ταυτόσημη αναπαραγωγή σε κάθε προβολέα ή εξαγώγιμο δημιουργό. Ελέγξτε τα αποθηκευμένα δεδομένα και την παραγόμενη απόδοση ξεχωριστά.

| Format or output | What to verify |
| --- | --- |
| PPTX | Use as the primary format for these examples. Reopen it to verify the editable behavior tree, then check playback in the intended PowerPoint version. |
| PPT | Legacy binary representation can differ from PPTX. Test a separate save-and-reopen cycle and playback; do not infer support for every custom combination from successful PPTX output. |
| PDF, PNG, JPEG, and other static slide images | Contain a static slide representation, not a playable behavior timeline or a guaranteed final animation frame. |
| [HTML5](/slides/el/java/export-to-html5/) | Can play supported animations when shape animation is enabled in the export options. Test custom combinations in the browser. |
| [Animated GIF](/slides/el/java/convert-powerpoint-to-animated-gif/) | Stores rendered frames, not editable behaviors or click-triggered interaction. Check the actual rendered motion. |
| [Video](/slides/el/java/convert-powerpoint-to-video/) | Render animation frames and encode them as video. Support is limited to the renderer's [supported animations and effects](/slides/el/java/convert-powerpoint-to-video/#supported-animations-and-effects); commands and interactive events do not become an editable timeline. |

## **Συχνές Ερωτήσεις**

**Γιατί το εφέ μου περιέχει συμπεριφορές πριν προσθέσω καμία;**

Η δημιουργία ενός προεπιλεγμένου εφέ μπορεί να δημιουργήσει τις υποκείμενες λειτουργίες του. Εξετάστε τις πριν αποφασίσετε αν θα επεκτείνετε το προεπιλεγμένο ή θα αντικαταστήσετε τις συμπεριφορές του.

**Κάνει η μετακίνηση μιας συμπεριφοράς στην αρχή να την παίζει πρώτη;**

Όχι απαραίτητα. Η σειρά της συλλογής δεν αντικαθιστά το χρόνο. Ελέγξτε τις καθυστερήσεις, τις διάρκειες και τις αλληλεπιδράσεις μεταξύ λειτουργιών στην ίδια ιδιότητα.

**Γιατί η εντολή λήξης δεν έχει σημεία;**

Δηλώνει το τέλος της διαδρομής και δεν χρειάζεται συντεταγμένες. Ελέγξτε για μηδενικό πίνακα σημείων όταν εξετάζετε μια διαδρομή που διαβάστηκε από αρχείο.

**Αρκετά το επιτυχές γύρισμα για επιβεβαίωση αναπαραγωγής;**

Όχι. Η επανέναρξη επαληθεύει τη διατήρηση των ιδιοτήτων που ελέγξατε. Δοκιμάστε τον προβολέα παρουσίασης ή την εξαγωγή animation ξεχωριστά για να επιβεβαιώσετε τη οπτική συμπεριφορά.