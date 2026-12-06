---
title: Δημιουργία και Τροποποίηση Προσαρμοσμένων Συμπεριφορών Κίνησης σε .NET
linktitle: Προσαρμοσμένη Κίνηση
type: docs
weight: 151
url: /el/net/custom-animation/
keywords:
- προσαρμοσμένη κίνηση
- συμπεριφορά κίνησης
- διαδρομή κίνησης
- PowerPoint
- παρουσίαση
- .NET
- C#
- Aspose.Slides
description: "Δημιουργήστε, εξετάστε και τροποποιήστε προσαρμοσμένες συμπεριφορές κίνησης και επεξεργάσιμες διαδρομές κίνησης σε παρουσιάσεις PowerPoint με το Aspose.Slides για .NET."
---
## **Επισκόπηση**

Οι προσαρμοσμένες συμπεριφορές κίνησης σάς επιτρέπουν να ελέγχετε μεμονωμένες λειτουργίες εντός μίας εφέ κίνησης, όπως η αλλαγή χρώματος, η περιστροφή ενός σχήματος ή η ακολουθία επεξεργάσιμης διαδρομής κίνησης. Αυτός ο οδηγός δείχνει πώς να δημιουργείτε και να συνδυάζετε συμπεριφορές, να διαμορφώνετε το χρόνο τους, να ελέγχετε και να τροποποιείτε υπάρχουσες κινήσεις και να επαληθεύετε ότι οι ιδιότητές τους παραμένουν μετά την αποθήκευση και το άνοιγμα ξανά μιας παρουσίασης.

Για προορισμένες εφέ και ενεργοποιητές κλικ, δείτε [Κίνηση Σχήματος](/slides/el/net/shape-animation/).

## **Κατανόηση του Μοντέλου Ανιματισμού**

Ένα ανιμάτισμα οργανώνεται ως **Timeline → Sequence → Effect → Behaviors**:

- Το [Timeline](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/timeline/) της διαφάνειας περιέχει την κύρια ακολουθία και τις διαδραστικές ακολουθίες.
- Ένα [ISequence](https://reference.aspose.com/slides/net/aspose.slides.animation/isequence/) περιέχει εφέ, πιθανώς απευθυνόμενα σε διαφορετικά σχήματα.
- Ένα [IEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/) προσδιορίζει το σχήμα-στόχο, το preset, το υποτύπο και το χρόνο του εφέ.
- Το [IEffect.Behaviors](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/behaviors/) περιέχει τις λειτουργίες που υλοποιούν το εφέ: αλλαγή χρώματος, μετακίνηση, περιστροφή, ορισμός ιδιότητας κ.λπ.

## **Δημιουργία Μεμονωμένων Συμπεριφορών**

Καλέστε το [ISequence.AddEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/isequence/addeffect/) για να δημιουργήσετε ένα εφέ και να προσπελάσετε τη συλλογή [Behaviors](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/behaviors/). Ένα preset μπορεί να γεμίσει αυτήν τη συλλογή αυτόματα. Διατηρήστε τις λειτουργίες του όταν επεκτείνετε το preset ή χρησιμοποιήστε το [Clear](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/clear/) όταν τις αντικαθιστάτε εσκεμμένα.

[IBehaviorFactory](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/) δημιουργεί τους οκτώ τύπους συμπεριφορών που απεικονίζονται παρακάτω. Η κίνηση καλύπτεται στην ενότητα [Build a Motion Path](#build-a-motion-path). Κάθε παράδειγμα δημιουργίας είναι ένα πλήρες πρόγραμμα· τα μεταγενέστερα παραδείγματα επεξεργασίας δηλώνουν ποιο αρχείο εξόδου χρησιμοποιούν.

### **Περιστροφή**

Χρησιμοποιήστε το [CreateRotationEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createrotationeffect/) για να δημιουργήσετε μια περιστροφή. Το [By](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/by/) καθορίζει γωνία σε μοίρες σχετική· τα [From](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/from/) και [To](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/to/) καθορίζουν τα άκρα.

Το παράδειγμα ξεκινά με εφέ Spin, αντικαθιστά τις προεπιλεγμένες λειτουργίες του με μία συμπεριφορά περιστροφής και δίνει σε αυτήν διάρκεια δύο δευτερολέπτων. Μία σχετική γωνία 90 μοιρών εκφράζει τεταρτημοίριο στροφής από την αρχική προσανατολισμένη θέση του σχήματος, οπότε δεν απαιτείται ρητή αρχική γωνία.

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.Spin, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var rotation = factory.CreateRotationEffect();
rotation.By = 90f;
rotation.Timing.Duration = 2f;

effect.Behaviors.Add(rotation);

presentation.Save("rotation.pptx", SaveFormat.Pptx);
```

`rotation.pptx` περιέχει ένα σχήμα και μία συμπεριφορά περιστροφής. Η συλλογή, ο χρόνος και τα παραδείγματα επεξεργασίας περιστροφής πιο κάτω χρησιμοποιούν αυτό το αρχείο.

### **Κλίμακα**

Χρησιμοποιήστε το [CreateScaleEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createscaleeffect/) με ποσοστά X/Y: τα [From](https://reference.aspose.com/slides/net/aspose.slides.animation/iscaleeffect/from/) και [To](https://reference.aspose.com/slides/net/aspose.slides.animation/iscaleeffect/to/) περιγράφουν το αρχικό και το τελικό μέγεθος, ενώ το [By](https://reference.aspose.com/slides/net/aspose.slides.animation/iscaleeffect/by/) περιγράφει αλλαγή σχετική. Εδώ, 100 σημαίνει το αρχικό μέγεθος.

Το παράδειγμα αυξάνει και τις δύο διαστάσεις από 100 % σε 125 % σε δύο δευτερόλεπτα. Η χρήση ίσων οριζόντιας και κάθετης τιμών διατηρεί τις αναλογίες του σχήματος· διαφορετικές τιμές τεντώσουν τη μία διάσταση περισσότερο από την άλλη.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.GrowShrink, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var scale = factory.CreateScaleEffect();
scale.From = new PointF(100, 100);
scale.To = new PointF(125, 125);
scale.Timing.Duration = 2f;

effect.Behaviors.Add(scale);

presentation.Save("scale.pptx", SaveFormat.Pptx);
```

### **Χρώμα**

Επιλέξτε πώς το PowerPoint παρεμβάλλει μεταξύ των χρωμάτων [From](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/from/) και [To](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/to/) με βάση το [IColorEffect.ColorSpace](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/colorspace/). Το [ColorSpace.RGB](https://reference.aspose.com/slides/net/aspose.slides.animation/colorspace/) παρεμβάλλει τα κανάλια κόκκινο, πράσινο και μπλε. Το HSL χρησιμοποιεί τόνου, κορεσμού και φωτεινότητας. Για HSL, το [IColorEffect.Direction](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/direction/) επιλέγει το [clockwise or counterclockwise](https://reference.aspose.com/slides/net/aspose.slides.animation/colordirection/) μονοπάτι γύρω από τον τροχό τόνου. Και οι δύο κατευθύνσεις παίζουν από το αρχικό χρώμα προς το τελικό ενώ το σχήμα παραμένει στη θέση του.

Το παράδειγμα χρησιμοποιεί το [CreateColorEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createcoloreffect/) για να ανιματίσει τη γεμίσ­μα τριών ορθογωνίων από κόκκινο σε μπλε. Τα τρία ξεκινούν ταυτόχρονα και τρέχουν για έξι δευτερόλεπτα.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

IBehaviorFactory factory = new BehaviorFactory();

var settings = new[]
{
    ("RGB", ColorSpace.RGB, ColorDirection.Clockwise),
    ("HSL clockwise", ColorSpace.HSL, ColorDirection.Clockwise),
    ("HSL counterclockwise", ColorSpace.HSL, ColorDirection.CounterClockwise)
};

int x = 30;
foreach (var (label, space, direction) in settings)
{
    var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, x, 190, 210, 120);
    shape.AddTextFrame(label);
    shape.FillFormat.FillType = FillType.Solid;
    shape.FillFormat.SolidFillColor.Color = Color.Red;

    var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.ChangeFillColor, EffectSubtype.None, EffectTriggerType.WithPrevious);
    effect.Behaviors.Clear();

    var color = factory.CreateColorEffect();
    color.Properties.Add(BehaviorProperty.FillColor);
    color.From.Color = Color.Red;
    color.To.Color = Color.Blue;
    color.ColorSpace = space;
    color.Direction = direction;
    color.Timing.Duration = 6f;
    effect.Behaviors.Add(color);
    
    x += 225;
}

presentation.Save("color-spaces.pptx", SaveFormat.Pptx);
```

Ανοίξτε το `color-spaces.pptx` στο PowerPoint και πατήστε **F5** για να ξεκινήσει η παρουσίαση. Παρακολουθήστε τις γεμίσεις στη μέση της μετάβασης. Το ορθογώνιο RGB περνάει από σκούρο μωβ, το HSL‑clockwise από πράσινο και το HSL‑counterclockwise από έυζωτο ματζέντα.

![Three rectangles changing from red to blue in PowerPoint through dark purple, green, and magenta respectively.](color-spaces.gif)

### **Φίλτρο**

Χρησιμοποιήστε το [CreateFilterEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createfiltereffect/) για να επιλέξετε μια σάρωση. Τα [Type](https://reference.aspose.com/slides/net/aspose.slides.animation/ifiltereffect/type/), [Subtype](https://reference.aspose.com/slides/net/aspose.slides.animation/ifiltereffect/subtype/) και [Reveal](https://reference.aspose.com/slides/net/aspose.slides.animation/ifiltereffect/reveal/) καθορίζουν το φίλτρο, την κατεύθυνση και το αν θα αποκαλυφθεί ή θα κρυφτεί το σχήμα.

Αυτό το παράδειγμα ρυθμίζει μια σάρωση δύο δευτερολέπτων που αποκαλύπτει το σχήμα με υποτύπο δεξιάς κατεύθυνσης. Οι ρυθμίσεις φίλτρου ανήκουν στη συμπεριφορά μέσα στο εφέ, οπότε ρυθμίζονται μετά την αφαίρεση των αρχικών λειτουργιών του preset.

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.Wipe, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var filter = factory.CreateFilterEffect();
filter.Type = FilterEffectType.Wipe;
filter.Subtype = FilterEffectSubtype.Right;
filter.Reveal = FilterEffectRevealType.In;
filter.Timing.Duration = 2f;

effect.Behaviors.Add(filter);

presentation.Save("filter.pptx", SaveFormat.Pptx);
```

### **Ιδιότητα**

Χρησιμοποιήστε το [CreatePropertyEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createpropertyeffect/) για να ανιματίσετε τη διαφάνεια. Τα [From](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/from/), [To](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/to/) και [By](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/by/) είναι συμβολοσειρές που ερμηνεύονται με βάση το [ValueType](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/valuetype/) και το [CalcMode](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/calcmode/). Επιλέξτε άκρα ή σχετική μετατόπιση αντί να ορίσετε και τα τρία χωρίς διάκριση.

Εδώ η επιλεγμένη ιδιότητα είναι η διαφάνεια, και οι αριθμητικές συμβολοσειρές αντιπροσωπεύουν αλλαγή από 25 % διαφάνειας σε πλήρη διαφάνεια. Η γραμμική παρεμβολή περιγράφει σταδιακή αλλαγή μεταξύ των τιμών. Όταν προσαρμόσετε αυτό το παράδειγμα σε άλλη ιδιότητα, επιλέξτε τύπο τιμής και τιμές άκρων κατάλληλες για εκείνη την ιδιότητα.

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.Fade, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var property = factory.CreatePropertyEffect();
property.Properties.Add(BehaviorProperty.StyleOpacity);
property.ValueType = PropertyValueType.Number;
property.CalcMode = PropertyCalcModeType.Linear;
property.From = "0.25";
property.To = "1";
property.Timing.Duration = 2f;

effect.Behaviors.Add(property);

presentation.Save("property.pptx", SaveFormat.Pptx);
```

### **Ορισμός**

Χρησιμοποιήστε το [CreateSetEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createseteffect/) για να ορίσετε την ορατότητα μέσω του [To](https://reference.aspose.com/slides/net/aspose.slides.animation/iseteffect/to/). Μία συμπεριφορά set δεν παρεμβάλλει μεταξύ άκρων.

Το παράδειγμα επιλέγει την ιδιότητα ορατότητας και ορίζει τη συμβολοσειρά `visible` όταν η συμπεριφορά εκτελείται. Το ορθογώνιο είναι ήδη ορατό σε αυτή τη μίνι παρουσίαση, οπότε η ανάθεση μπορεί να μην δημιουργήσει εμφανή οπτική αλλαγή από μόνη της. Μια τέτοια λειτουργία είναι χρήσιμη ως μέρος ενός μεγαλύτερου εφέ που ελέγχει επίσης πότε το σχήμα γίνεται κρυφό ή ορατό.

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.Appear, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var set = factory.CreateSetEffect();
set.Properties.Add(BehaviorProperty.StyleVisibility);
set.To = "visible";

effect.Behaviors.Add(set);

presentation.Save("set.pptx", SaveFormat.Pptx);
```

### **Εντολή**

Χρησιμοποιήστε το [CreateCommandEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createcommandeffect/) και ρυθμίστε τα [Type](https://reference.aspose.com/slides/net/aspose.slides.animation/icommandeffect/type/), [CommandString](https://reference.aspose.com/slides/net/aspose.slides.animation/icommandeffect/commandstring/) και [ShapeTarget](https://reference.aspose.com/slides/net/aspose.slides.animation/icommandeffect/shapetarget/). Τοποθετήστε το αρχείο ήχου WAV `sample.wav` στον φάκελο εργασίας. Αυτό το παράδειγμα το ενσωματώνει με το [AddAudioFrameEmbedded](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addaudioframeembedded/) και συνδέει μια εντολή αναπαραγωγής στο ηχητικό καρέ.

Το ηχητικό καρέ είναι ταυτόχρονα στόχος του εφέ και του εντολής. Αυτό συνδέει το αίτημα αναπαραγωγής με την ενσωματωμένη ηχογράφηση· μια συμβολοσειρά εντολής από μόνη της δεν προσδιορίζει ποιο αντικείμενο πολυμέσων ελέγχει. Το εφέ ρυθμίζεται ώστε να ξεκινά με κλικ κατά τη διάρκεια της παρουσίασης.

```csharp
using System.IO;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

using var audioStream = File.OpenRead("sample.wav");
var audioFrame = slide.Shapes.AddAudioFrameEmbedded(100, 100, 40, 40, audioStream);

var effect = slide.Timeline.MainSequence.AddEffect(audioFrame, EffectType.MediaPlay, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var command = factory.CreateCommandEffect();
command.Type = CommandEffectType.Call;
command.CommandString = "play";
command.ShapeTarget = audioFrame;

effect.Behaviors.Add(command);

presentation.Save("command.pptx", SaveFormat.Pptx);
```

Η αποθήκευση αποθηκεύει την εντολή στο `command.pptx`; δεν αναπαράγει την ηχογράφηση. Η αναπαραγωγή απαιτεί προγράμματα προβολής που υποστηρίζουν την εντολή και το μέσο‑στόχο της.

## **Διαχείριση της Συλλογής Συμπεριφορών**

Το [IBehaviorCollection](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/) υποστηρίζει τις μεθόδους [Add](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/add/), [Insert](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/insert/), [Remove](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/remove/) και [RemoveAt](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/removeat/). Αυτό το παράδειγμα ανοίγει το `rotation.pptx`, προσθέτει κλιμάκωση, τη μετακινεί πριν από την περιστροφή και αφαιρεί την περιστροφή. Η αφαίρεση και η επανατοποθέτηση του ίδιου αντικειμένου αλλάζει τη θέση του χωρίς να δημιουργεί αντίγραφο.

Η σειρά των επεξεργασιών αλλάζει τη συλλογή από περιστροφή‑κλιμάκωση σε κλιμάκωση‑περιστροφή, και στη συνέχεια σε μόνο κλιμάκωση. Οι δείκτες αναφέρονται στη τρέχουσα συλλογή, επομένως η αφαίρεση χρησιμοποιεί το νέο δείκτη της περιστροφής μετά την ανακατάταξη. Η τελική απαρίθμηση επιβεβαιώνει ποια συμπεριφορά θα αποθηκευτεί.

```csharp
using System;
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("rotation.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];
var behaviors = effect.Behaviors;

IBehaviorFactory factory = new BehaviorFactory();
var scale = factory.CreateScaleEffect();
scale.To = new PointF(125, 125);
scale.Timing.Duration = 2f;

behaviors.Add(scale);

behaviors.Remove(scale);
behaviors.Insert(0, scale);
behaviors.RemoveAt(1);

foreach (var behavior in behaviors)
    Console.WriteLine(behavior.GetType().Name);

presentation.Save("collection-edited.pptx", SaveFormat.Pptx);
```

Η έξοδος είναι `ScaleEffect`: παραμένει μόνο η κλιμάκωση. Η σειρά της συλλογής, από μόνη της, δεν προγραμματίζει τις συμπεριφορές η μία μετά την άλλη. Καθαρίστε τη συλλογή μόνο όταν αντικαθιστάτε όλες τις λειτουργίες της.

## **Διαμόρφωση Χρόνου Συμπεριφοράς**

Το [IBehavior.Timing](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehavior/timing/) αποκαλύπτει το [ITiming](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/), ανεξάρτητα από το [IEffect.Timing](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/timing/). Ο χρόνος του εφέ προγραμματίζει το γύρω εφέ· ο χρόνος της συμπεριφοράς περιγράφει μια λειτουργία εντός αυτού.

### **Ορισμός Διάρκειας, Καθυστέρησης, Επανάληψης και Επιτάχυνσης**

Ανοίξτε το `rotation.pptx` και ορίστε το [Duration](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/duration/) και το [TriggerDelayTime](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/triggerdelaytime/) σε δευτερόλεπτα, στη συνέχεια ρυθμίστε το [RepeatCount](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatcount/). Τα [Accelerate](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/accelerate/) και [Decelerate](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/decelerate/) είναι κλάσματα της διάρκειας· διατηρήστε το άθροισμά τους το πολύ 1.

Το αρχείο εισόδου είναι αυτό που δημιουργήθηκε στο παράδειγμα περιστροφής, όπου η πρώτη συμπεριφορά είναι γνωστό ότι είναι περιστροφή. Αυτό το παράδειγμα αλλάζει μόνο το χρόνο αυτής της συμπεριφοράς· η γωνία των 90 μοιρών παραμένει αμετάβλητη. Η διατήρηση της γωνίας και του χρόνου ξεχωριστά καθιστά πιο εύκολη την προσαρμογή του ρυθμού χωρίς να χρειάζεται ξανά δημιουργία του εφέ.

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("rotation.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];

var rotation = (IRotationEffect)effect.Behaviors[0];
rotation.Timing.Duration = 2f;
rotation.Timing.TriggerDelayTime = 0.5f;
rotation.Timing.RepeatCount = 3f;
rotation.Timing.Accelerate = 0.2f;
rotation.Timing.Decelerate = 0.2f;

presentation.Save("timing.pptx", SaveFormat.Pptx);
```

Η συμπεριφορά χρησιμοποιεί διάρκεια δύο δευτερολέπτων, καθυστέρηση μισού δευτερολέπτου και επανάληψη 3 φορές. Το πρώτο και το τελευταίο 20 % της διάρκειάς της χρησιμοποιούνται για επιτάχυνση και επιβράδυνση.

Άλλες πολιτικές επανάληψης περιλαμβάνουν το [RepeatDuration](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatduration/), το [RepeatUntilEndSlide](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatuntilendslide/) και το [RepeatUntilNextClick](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatuntilnextclick/); επιλέξτε μία πολιτική αντί να ενεργοποιήσετε όλες μαζί. Το [AutoReverse](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/autoreverse/) παίζει το εφέ αντίστροφα μετά το προώθημα. Η επιτάχυνση και η επιβράδυνση εφαρμόζονται σε συνεχείς αλλαγές, όχι σε διακριτές εκχωρήσεις ή εντολές.

## **Δημιουργία Διαδρομής Κίνησης**

Χρησιμοποιήστε το [CreateMotionEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createmotioneffect/) για να δημιουργήσετε κίνηση. Τα [From](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/from/), [To](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/to/) και [By](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/by/) περιγράφουν συντεταγμένες ή μετατοπίσεις με βάση ποσοστά. Για επεξεργάσιμη διαδρομή, δημιουργήστε ένα [MotionPath](https://reference.aspose.com/slides/net/aspose.slides.animation/motionpath/) και εκχωρήστε το στο [IMotionEffect.Path](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/path/). Το [IMotionPath](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/) αποθηκεύει τις εντολές της διαδρομής.

Το [MotionCommandPathType](https://reference.aspose.com/slides/net/aspose.slides.animation/motioncommandpathtype/) επιλέγει τη λειτουργία:

| Εντολή | Σημεία | Νόημα |
| --- | --- | --- |
| MoveTo | One | Ορίζει τη θέση εκκίνησης. |
| LineTo | One | Μετακινεί κατά ευθεία κατακόρυφη κομμάτι προς το άκρο του. |
| CurveTo | Three | Ακολουθεί καμπύλη κυβικού τύπου που ορίζεται από δύο σημεία ελέγχου και ένα άκρο. |
| CloseLoop | None | Επιστρέφει στη θέση εκκίνησης. |
| End | None | Ολοκληρώνει τη διαδρομή. |

Το [MotionPathPointsType](https://reference.aspose.com/slides/net/aspose.slides.animation/motionpathpointstype/) περιγράφει χαρακτηριστικά επεξεργασίας σημείων, όπως γωνίες ή λείες κουκίδες. Δεν αντικαθιστά τον τύπο εντολής. Χρησιμοποιήστε τύπο σημείου καμπύλης για το παράδειγμα καμπύλης παρακάτω και τύπο σημείου γωνίας για τα ευθύγραμμα τμήματα.

Οι συντεταγμένες της διαδρομής είναι κανονικοποιημένες στις διαστάσεις της διαφάνειας: μια μετατόπιση X 0,25 αντιπροσωπεύει το ένα τέταρτο του πλάτους της διαφάνειας, όχι 0,25 μονάδες. Θετικό Y κατεβαίνει προς τα κάτω. Οι απόλυτες εντολές καθορίζουν θέσεις στο σύστημα συντεταγμένων της διαδρομής· οι σχετικές εντολές καθορίζουν μετατοπίσεις από τη τρέχουσα θέση. Αυτό είναι ξεχωριστό από το [Origin](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/origin/), το οποίο επιλέγει το πλαίσιο αναφοράς της διαδρομής, και το [PathEditMode](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/patheditmode/), που ελέγχει πώς η διαδρομή κινείται όταν το σχήμα μετακινείται.

### **Δημιουργία Ευθύγραμμης Διαδρομής**

Δημιουργήστε μια συμπεριφορά κίνησης με σημείο εκκίνησης, ένα ευθύγραμμο τμήμα και εντολή λήξης. Το [IMotionPath.Add](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/add/) δέχεται τον τύπο εντολής, τα σημεία του, τον τύπο σημείου και μια σημαία σχετικής‑συντεταγμένης.

Η εντολή εκκίνησης ορίζει (0, 0) και η γραμμή λήγει στο (0.25, 0), δGiving the route a horizontal displacement of one quarter of the slide width. The ending command has no coordinate points. Once the path is assigned, adding the motion behavior to the effect connects that route to the rectangle.

```csharp
using System;
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.PathRight, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var motion = factory.CreateMotionEffect();
motion.Origin = MotionOriginType.Layout;
motion.Timing.Duration = 2f;

var path = new MotionPath();
path.Add(MotionCommandPathType.MoveTo, new[] { new PointF(0, 0) }, MotionPathPointsType.Auto, false);
path.Add(MotionCommandPathType.LineTo, new[] { new PointF(0.25f, 0) }, MotionPathPointsType.Corner, false);
path.Add(MotionCommandPathType.End, Array.Empty<PointF>(), MotionPathPointsType.None, false);

motion.Path = path;
effect.Behaviors.Add(motion);

presentation.Save("motion.pptx", SaveFormat.Pptx);
```

`motion.pptx` περιέχει μία συμπεριφορά κίνησης με τρεις εντολές διαδρομής. Τα παρακάτω παραδείγματα επεξεργασίας αρχείου χρησιμοποιούν αυτή τη δομή.

### **Σύγκριση Απόλυτων και Σχετικών Συντεταγμένων**

Αυτά τα δύο αντικείμενα διαδρομής περιγράφουν την ίδια διαδρομή. Η απόλυτη εντολή λήγει στο (0.3, 0.1); η σχετική εντολή προσθέτει (0.1, 0.1) στη τρέχουσα θέση, (0.2, 0).

Και οι δύο διαδρομές ξεκινούν στην ίδια θέση. Για τη σχετική γραμμή, προσθέστε τις μετατοπίσεις X και Y στη τρέχουσα θέση για να βρείτε το άκρο· για την απόλυτη, διαβάστε το άκρο άμεσα. Η αλλαγή της σημαίας χωρίς μετατροπή των συντεταγμένων θα περιέγραφε διαφορετική διαδρομή.

```csharp
using System.Drawing;
using Aspose.Slides.Animation;

var absolutePath = new MotionPath();
absolutePath.Add(MotionCommandPathType.MoveTo, new[] { new PointF(0.2f, 0) }, MotionPathPointsType.Auto, false);
absolutePath.Add(MotionCommandPathType.LineTo, new[] { new PointF(0.3f, 0.1f) }, MotionPathPointsType.Corner, false);

var relativePath = new MotionPath();
relativePath.Add(MotionCommandPathType.MoveTo, new[] { new PointF(0.2f, 0) }, MotionPathPointsType.Auto, false);
relativePath.Add(MotionCommandPathType.LineTo, new[] { new PointF(0.1f, 0.1f) }, MotionPathPointsType.Corner, true);
```

Αναθέστε οποιαδήποτε από τις διαδρομές σε μια συμπεριφορά κίνησης για να τη χρησιμοποιήσετε σε παρουσίαση. Το τελικό λογικό όρισμα επιλέγει σχετικές συντεταγμένες για εκείνη την εντολή.


<!-- visual-explanation:custom-animation:start -->
[![Equivalent routes start at .2,0 and end at .3,.1, using either an absolute endpoint or a relative .1,.1 offset.](visual-custom-animation-2b5c03cbaedf.svg)](visual-custom-animation-2b5c03cbaedf.svg)

*Both path commands end at (0.3, 0.1). The absolute command specifies that endpoint; the relative command adds (0.1, 0.1) to the current position (0.2, 0). The diagrams show path-coordinate arithmetic, not measured slide pixels.*
<!-- visual-explanation:custom-animation:end -->

### **Αντικατάσταση Γραμμής με Καμπύλη**

Ανοίξτε το `motion.pptx` και αντικαταστήστε την εντολή γραμμής με μια κυβική καμπύλη. Πρώτα καθορίστε τα δύο σημεία ελέγχου, στη συνέχεια το άκρο.

Η θέση εκκίνησης παρέχεται από την προηγούμενη εντολή. Τα πρώτα δύο σημεία διαμορφώνουν την καμπύλη, ενώ το τρίτο είναι ο προορισμός· δεν είναι τρία διαδοχικά άκρα. Η ενημέρωση του τύπου εντολής, του τύπου επεξεργασίας σημείου και της λίστας σημείων μαζί διατηρεί το τμήμα συνεπή με τη νέα του γεωμετρία.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("motion.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];
var motion = (IMotionEffect)effect.Behaviors[0];

var path = motion.Path;
path[1].CommandType = MotionCommandPathType.CurveTo;
path[1].PointsType = MotionPathPointsType.CurveSmooth;
path[1].Points = new[] { new PointF(0.1f, 0), new PointF(0.2f, 0.1f), new PointF(0.3f, 0.1f) };

presentation.Save("curve.pptx", SaveFormat.Pptx);
```

Η διαδρομή στο `curve.pptx` εξακολουθεί να έχει τρεις εντολές· η μεσαία εντολή τώρα ορίζεται ως καμπύλη.

## **Επιθεώρηση και Επεξεργασία Αποθηκευμένης Διαδρομής**

Κάθε [IMotionCmdPath](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/) αποκαλύπτει τα [Points](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/points/), το [CommandType](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/commandtype/), το [PointsType](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/pointstype/) και το [IsRelative](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/isrelative/). Τα παρακάτω παραδείγματα χρησιμοποιούν τη γνωστή τρι‑εντολών διαδρομή στο `motion.pptx`. Για τυχαία είσοδο, εντοπίστε το επιθυμητό εφέ και ελέγξτε τους τύπους εντολών και τους αριθμούς σημείων πριν την επεξεργασία κατά δείκτη.

### **Ανάγνωση Εντολών και Συντεταγμένων**

Διαβάστε τη διαδρομή χωρίς να την αλλάξετε. Οι εντολές end και close‑loop δεν χρειάζονται σημεία, επομένως επιτρέψτε έναν μηδενικό πίνακα σημείων.

Η έξοδος ζεύγει κάθε εντολή με τη σημαία σχετικής‑συντεταγμένης πριν καταγράψει τα σημεία της. Αυτό σας επιτρέπει να διακρίνετε ένα άκρο από μια μετατόπιση προτού τροποποιήσετε τη διαδρομή. Μια καμπύλη θα καταγράψει τρία σημεία, ενώ η ευθεία γραμμή σε αυτό το αρχείο καταγράφει μόνο ένα.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Animation;

using var presentation = new Presentation("motion.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];
var motion = (IMotionEffect)effect.Behaviors[0];

var path = motion.Path;
foreach (var segment in path)
{
    Console.WriteLine($"{segment.CommandType}, relative: {segment.IsRelative}");
    if (segment.Points != null)
        foreach (var point in segment.Points)
            Console.WriteLine($"X={point.X}, Y={point.Y}");
}
```

Η λίστα περιλαμβάνει σημείο εκκίνησης, απόλυτη γραμμή που λήγει στο (0.25, 0) και εντολή end.

### **Αλλαγή Άκρου**

Ανοίξτε το `motion.pptx` και αντικαταστήστε τον πίνακα σημείων της γραμμής για να μετακινήσετε το άκρο της.

Στο αρχείο εισόδου, ο δείκτης 0 είναι η εντολή εκκίνησης και ο δείκτης 1 είναι η γραμμή. Η αντικατάσταση του μοναδικού σημείου της γραμμής αλλάζει τον προορισμό της χωρίς να αλλάζει τον τύπο εντολής, το χρόνο ή τη θέση της στη συλλογή. Επειδή η εντολή χρησιμοποιεί απόλυτες συντεταγμένες, το νέο ζεύγος προσδιορίζει θέση παρά προστιθέμενη μετατόπιση.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("motion.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];

var motion = (IMotionEffect)effect.Behaviors[0];
motion.Path[1].Points = new[] { new PointF(0.4f, 0.1f) };

presentation.Save("motion-endpoint.pptx", SaveFormat.Pptx);
```

Η γραμμή στο `motion-endpoint.pptx` λήγει στο (0.4, 0.1); το αρχικό αρχείο παραμένει αμετάβλητο.

### **Αντικατάσταση Τμηματος**

Χρησιμοποιήστε το [Insert](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/insert/) και το [RemoveAt](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/removeat/) για να αντικαταστήσετε τη γραμμή στο `motion.pptx`. Η εισαγωγή μετακινεί την παλιά γραμμή στο δείκτη 2.

Αυτό δείχνει αντικατάσταση αντικειμένου εντολής αντί για επεξεργασία των υπαρχόντων συντεταγμένων. Μετά την εισαγωγή, η συλλογή περιέχει προσωρινά την εντολή εκκίνησης, τη νέα γραμμή, την παλιά γραμμή και την εντολή end. Η αφαίρεση του δείκτη 2 απορρίπτει την παλιά γραμμή και αφήνει τη νέα διαδρομή στη θέση της.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("motion.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];
var motion = (IMotionEffect)effect.Behaviors[0];

var path = motion.Path;
path.Insert(1, MotionCommandPathType.LineTo, new[] { new PointF(0.2f, 0.1f) }, MotionPathPointsType.Corner, false);
path.RemoveAt(2);

presentation.Save("motion-edited.pptx", SaveFormat.Pptx);
```

Η αποθηκευμένη διαδρομή εξακολουθεί να έχει τρεις εντολές· η νέα γραμμή λήγει στο (0.2, 0.1) και η εντολή end παραμένει τελευταία.

## **Τροποποίηση και Επαλήθευση Υπάρχουσας Συμπεριφοράς**

Όταν ο δείκτης της συμπεριφοράς είναι άγνωστος, επιλέξτε το με βάση τον τύπο. Αυτό το παράδειγμα ανοίγει το `rotation.pptx`, βρίσκει το [IRotationEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/), αλλάζει τη γωνία και ελέγχει την αποθηκευμένη τιμή μετά το άνοιγμα ξανά.

Ο έλεγχος τύπου επιτρέπει στο βρόχο να παραλείψει συμπεριφορές που δεν είναι περιστροφές. Το δεύτερο άνοιγμα διαβάζει το αποθηκευμένο αρχείο σε ξεχωριστό αντικείμενο παρουσίασης, ώστε η σύγκριση να ελέγχει τα διατηρημένα δεδομένα αντί της τιμής που παραμένει στη μνήμη. Αυτό το παράδειγμα υποθέτει ότι το γνωστό εφέ είναι πρώτο στην κύρια ακολουθία· η επιλογή συμπεριφοράς με βάση τον τύπο δεν βρίσκει το σωστό εφέ σε τυχαία παρουσίαση.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("rotation.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];

foreach (var behavior in effect.Behaviors)
{
    if (behavior is IRotationEffect rotation)
        rotation.By = 180f;
}

presentation.Save("rotation-edited.pptx", SaveFormat.Pptx);

using var reopened = new Presentation("rotation-edited.pptx");
var savedEffect = reopened.Slides[0].Timeline.MainSequence[0];

foreach (var behavior in savedEffect.Behaviors)
{
    if (behavior is IRotationEffect rotation)
        Console.WriteLine($"Rotation preserved: {Math.Abs(rotation.By - 180f) < 0.001f}");
}
```

Η έξοδος είναι `Rotation preserved: True`. Εφαρμόστε το ίδιο μοτίβο ελέγχου τύπου σε άλλες συμπεριφορές. Για πλήρη έλεγχο διατήρησης, συγκρίνετε το σχήμα‑στόχο, το εφέ, τους τύπους και τη σειρά των συμπεριφορών, το χρόνο, και τις εντολές διαδρομής. Χρησιμοποιήστε αριθμητική ανοχή για τιμές κινητής υποδιαστολής. Για παρουσίαση με άγνωστη διάταξη κινήσεων, δείτε [Read Shape Animations](/slides/el/net/shape-animation/#read-shape-animations) για περιήγηση στις κύριες και διαδραστικές ακολουθίες.

## **Σειρά Συμπεριφορών, Προρυθμίσεις και Αναπαραγωγή**

Η σειρά στο [IBehaviorCollection](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/) είναι η αποθηκευμένη σειρά των λειτουργιών ενός εφέ. Δεν είναι μια λίστα αναπαραγωγής όπου κάθε συμπεριφορά περιμένει αυτόματα την προηγούμενη. Ο χρόνος και το περιβάλλον εφέ καθορίζουν τον προγραμματισμό. Οι συμπεριφορές μπορούν να επικαλύπτονται, και οι λειτουργίες στην ίδια ιδιότητα μπορεί να αλληλεπιδρούν μέσω των [Additive](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehavior/additive/) και [Accumulate](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehavior/accumulate/). Μην χρησιμοποιείτε μόνο την ανακατάταξη της συλλογής για να προγραμματίσετε “μετακίνηση, έπειτα περιστροφή”; χρησιμοποιήστε ρητό χρόνο ή χωριστά εφέ όπως περιγράφεται στο [Shape Animation](/slides/el/net/shape-animation/).

Ο [Type](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/type/) και ο [Subtype](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/subtype/) του εφέ περιγράφουν το preset. Δεν αποτελούν πλήρη περιγραφή ενός επεξεργασμένου δένδρου συμπεριφορών. Επιλέξτε το preset και το subtype πριν προσαρμόσετε τις συμπεριφορές: η αλλαγή του preset μπορεί να ξαναχτίσει τη συλλογή και να διαγράψει τις προσαρμοσμένες λειτουργίες σας. Για παράδειγμα, η αλλαγή ενός προσαρμοσμένου εφέ Spin σε Fade μπορεί να αντικαταστήσει τη συμπεριφορά περιστροφής με set και filter. Ελέγξτε ξανά τη συλλογή μετά την αλλαγή preset ή subtype. Η εκκαθάριση των προεπιλεγμένων συμπεριφορών μπορεί επίσης να αφαιρέσει λειτουργίες ορατότητας ή αρχικοποίησης που χρειάζεται το preset. Τα παραδείγματα χρησιμοποιούν ορατά σχήματα και αντικαθιστούν τις συμπεριφορές· δεν ξαναχτίζουν την υλοποίηση κάθε preset.

## **Συμβατότητα Μορφής**

Ένα διατηρημένο δέντρο συμπεριφορών δεν εγγυάται ταυτόσημη αναπαραγωγή σε κάθε προβολέα ή εξαγωγέα. Ελέγξτε τα αποθηκευμένα δεδομένα και το παραγόμενο αποτέλεσμα ξεχωριστά.

| Μορφή ή έξοδος | Τι πρέπει να ελεγχθεί |
| --- | --- |
| PPTX | Χρησιμοποιήστε ως κύρια μορφή για αυτά τα παραδείγματα. Ανοίξτε ξανά για να επαληθεύσετε το επεξεργάσιμο δέντρο συμπεριφορών, έπειτα ελέγξτε την αναπαραγωγή στην επιθυμητή έκδοση του PowerPoint. |
| PPT | Η παλαιότερη δυαδική αναπαράσταση μπορεί να διαφέρει από το PPTX. Δοκιμάστε έναν ξεχωριστό κύκλο αποθήκευσης‑ανοίγματος και αναπαραγωγής· μην εξαγάγετε ότι η υποστήριξη υπάρχει για κάθε προσαρμοσμένο συνδυασμό από το επιτυχημένο PPTX. |
| PDF, PNG, JPEG, and other static slide images | Περιέχουν στατική αναπαράσταση διαφάνειας, όχι εκτελέσιμο χρονοδιάγραμμα ή εγγυημένο τελικό καρέ κίνησης. |
| [HTML5](/slides/el/net/export-to-html5/) | Μπορεί να αναπαράγει υποστηριζόμενες κινήσεις όταν η κίνηση σχήματος είναι ενεργή στις επιλογές εξαγωγής. Δοκιμάστε προσαρμοσμένους συνδυασμούς στον φυλλομετρητή. |
| [Animated GIF](/slides/el/net/convert-powerpoint-to-animated-gif/) | Αποθηκεύει τα δημιουργηθέντα καρέ, όχι επεξεργάσιμες κινήσεις ή αλληλεπιδράσεις κλικ. Ελέγξτε την πραγματική κίνηση που αποδίδεται. |
| [Video](/slides/el/net/convert-powerpoint-to-video/) | Δημιουργεί καρέ κίνησης και τα κωδικοποιεί ως βίντεο. Η υποστήριξη περιορίζεται στις [supported animations and effects](/slides/el/net/convert-powerpoint-to-video/#supported-animations-and-effects) του εξαγωγέα· οι εντολές και τα διαδραστικά συμβάντα δεν γίνονται επεξεργάσιμο χρονοδιάγραμμα. |

## **Συχνές Ερωτήσεις**

**Γιατί το εφέ μου περιέχει συμπεριφορές πριν προσθέσω κάποια;**

Η δημιουργία προεπιλεγμένου εφέ μπορεί να δημιουργήσει τις υποκείμενες λειτουργίες του. Ελέγξτε τες πριν αποφασίσετε αν θα επεκτείνετε το preset ή θα αντικαταστήσετε τις συμπεριφορές του.

**Κάνει η μετακίνηση μιας συμπεριφοράς στην αρχή να παίζει πρώτη;**

Όχι απαραίτητα. Η σειρά της συλλογής δεν υποκαθιστά τον χρόνο. Ελέγξτε καθυστερήσεις, διάρκειες και αλληλεπιδράσεις μεταξύ λειτουργιών στην ίδια ιδιότητα.

**Γιατί η εντολή end δεν έχει σημεία;**

Σημαδεύει το τέλος της διαδρομής και δεν χρειάζεται συντεταγμένες. Ελέγξτε για μηδενικό πίνακα σημείων όταν ελέγχετε μια διαδρομή που διαβάζεται από αρχείο.

**Είναι επαρκής ένας επιτυχημένος κύκλος αποθήκευσης‑ανοίγματος για να επιβεβαιωθεί η αναπαραγωγή;**

Όχι. Το άνοιγμα ξανά επιβεβαιώνει τη διατήρηση των ιδιοτήτων που ελέγξατε. Δοκιμάστε ξεχωριστά τον προβολέα παρουσίασης ή την εξαγωγή animated για να επαληθεύσετε τη συμπεριφορά του.