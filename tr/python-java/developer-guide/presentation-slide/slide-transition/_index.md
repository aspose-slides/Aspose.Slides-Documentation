---
title: Sunumlarda Python via Java Kullanarak Slayt Geçişlerini Yönetme
linktitle: Slayt Geçişi
type: docs
weight: 80
url: /tr/python-java/slide-transition/
keywords:
- slayt geçişi
- slayt geçişi ekle
- slayt geçişi uygula
- gelişmiş slayt geçişi
- Morph geçişi
- geçiş türü
- geçiş efekti
- PowerPoint
- OpenDocument
- sunum
- Python
- Java
- Aspose.Slides
description: "Slayt geçişlerini uygulayın, otomatik slayt ilerlemesini yapılandırın ve Aspose.Slides for Python via Java ile Morph ve diğer geçiş efektlerini özelleştirin."
---
## **Genel Bakış**

Slayt geçişleri, slayt gösterisi sırasında slaytların nasıl görüneceğini kontrol eder. Aspose.Slides for Python via Java ile her slayt için bir geçiş efekti seçebilir, geçişi fare tıklaması veya zamanlayıcıyla ilerletmeyi yapılandırabilir ve bir efekti özel seçeneklerle ayarlayabilirsiniz. Bu makale, geçişleri uygulamak, kesin geçiş sürelerini ayarlamak, slayt zamanlamasını yönetmek ve iki slayt arasında Morph geçişi oluşturmak için Python örneklerini kullanır. Örnekler ayrıca ayarların bir PPTX dosyasına kaydedilmesini gösterir.

## **Slayt Geçişi Ekleme**

Bir geçiş uygulamak için, [Sunum](https://reference.aspose.com/slides/python-java/aspose.slides/presentation/) sınıfı ile bir sunumu yükleyin ve slaytın geçiş ayarlarına [getSlideShowTransition](https://reference.aspose.com/slides/python-java/aspose.slides/baseslide/#getSlideShowTransition) üzerinden erişin. [setType](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setType) yöntemini, [TransitionType](https://reference.aspose.com/slides/python-java/aspose.slides/transitiontype/) enumaratöründen bir değerle kullanın, ardından sunumu kaydedin.

Aşağıdaki örnek, ilk slayta Circle geçişi ve ikinci slayta Comb geçişi uygular. En az iki slaytı olan bir `input.pptx` dosyası kullanın.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, TransitionType

presentation = Presentation("input.pptx")
try:
    if presentation.getSlides().size() >= 2:
        presentation.getSlides().get_Item(0).getSlideShowTransition().setType(TransitionType.Circle)
        presentation.getSlides().get_Item(1).getSlideShowTransition().setType(TransitionType.Comb)

        presentation.save("slide-transitions.pptx", SaveFormat.Pptx)
    else:
        print("The input presentation must contain at least two slides.")
finally:
    presentation.dispose()
```

## **Wheel Geçişi**

[setType](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setType) kullanarak [TransitionType](https://reference.aspose.com/slides/python-java/aspose.slides/transitiontype/) içinden Wheel'ı seçin. Ardından [getValue](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getValue) yöntemiyle [WheelTransition](https://reference.aspose.com/slides/python-java/aspose.slides/wheeltransition/) ayarlarına erişin. Bu sınıfın [setSpokes](https://reference.aspose.com/slides/python-java/aspose.slides/wheeltransition/#setSpokes) yöntemi, hedef slaytı gösteren radyal sektör sayısını kontrol eder.

Örnek, iki aynı slayt çiftini oluşturur. Her çift, siyah bir slayt ile başlar ve tam slayt altın bir dikdörtgenle biter. Her iki hedef slayt da aynı yavaş hız ([setSpeed](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setSpeed) ile ayarlanmış) ve [setDuration](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setDuration) ile 8.000 milisaniye olarak belirlenmiş aynı açık sürede görüntülenir. Sadece spoke sayısı değişir.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BackgroundType, FillType, Presentation, SaveFormat, ShapeType, TransitionSpeed, TransitionType

Color = jpype.JClass("java.awt.Color")
presentation = Presentation()
try:
    width = jpype.JFloat(presentation.getSlideSize().getSize().getWidth())
    height = jpype.JFloat(presentation.getSlideSize().getSize().getHeight())

    slides = presentation.getSlides()
    black_slide = slides.get_Item(0)
    black_slide.getShapes().clear()
    background = black_slide.getBackground()
    background.setType(BackgroundType.OwnBackground)
    background.getFillFormat().setFillType(FillType.Solid)
    background.getFillFormat().getSolidFillColor().setColor(Color.BLACK)

    destination_slide = slides.addClone(black_slide)
    rectangle = destination_slide.getShapes().addAutoShape(ShapeType.Rectangle, 0, 0, width, height)
    rectangle.getFillFormat().setFillType(FillType.Solid)
    rectangle.getFillFormat().getSolidFillColor().setColor(Color(255, 215, 0))
    rectangle.getTextFrame().setText("Wheel transition")

    slides.addClone(black_slide)
    slides.addClone(destination_slide)
    for slide_index, spokes in ((1, 1), (3, 8)):
        transition = slides.get_Item(slide_index).getSlideShowTransition()
        transition.setType(TransitionType.Wheel)
        wheel_transition = transition.getValue()
        wheel_transition.setSpokes(spokes)
        transition.setSpeed(TransitionSpeed.Slow)
        transition.setDuration(8000)

    presentation.save("wheel-transitions.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

`wheel-transitions.pptx` dosyasını PowerPoint'te açın ve slayt gösterisini başlatın. 1. slayttan 2. slayta geçerken saat yönünde bir süpürme ile altın dikdörtgenin ortaya çıkmasını izleyin. Ardından 3. slayttan 4. slayta geçerek sekiz radyal sektörün aynı dikdörtgeni aynı anda ortaya çıkarmasını görün.

## **Flythrough Yönünü ve Sekmeyi Ayarlama**

Hedef slaytta, [setType](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setType) yöntemini [TransitionType.Flythrough](https://reference.aspose.com/slides/python-java/aspose.slides/transitiontype/#Flythrough) ile çağırdıktan sonra [getValue](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getValue) ile [FlyThroughTransition](https://reference.aspose.com/slides/python-java/aspose.slides/flythroughtransition/) ayarlarına erişin. Seçilen tip hangi ayarların mevcut olduğunu belirler. [TransitionInOutDirectionType](https://reference.aspose.com/slides/python-java/aspose.slides/transitioninoutdirectiontype/) içinden `In` veya `Out` değerini [setDirection](https://reference.aspose.com/slides/python-java/aspose.slides/flythroughtransition/#setDirection) metoduna geçirerek hareket yönünü seçin. `True` değerini [setBounce](https://reference.aspose.com/slides/python-java/aspose.slides/flythroughtransition/#setBounce) metoduna geçirerek harekete sekme ekleyin.

Örnek, bir dikdörtgen ve bir daire içeren bir slayt oluşturur, ardından çifti klonlar. Her iki geçiş de içe yönü kullanır ve iki saniye sürer. Sadece ikincisi sekme içerir.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType, TransitionInOutDirectionType, TransitionType

presentation = Presentation()
try:
    slides = presentation.getSlides()
    source = slides.get_Item(0)
    destination = slides.addEmptySlide(source.getLayoutSlide())
    source.getShapes().addAutoShape(ShapeType.Rectangle, 50, 100, 240, 150)
    destination.getShapes().addAutoShape(ShapeType.Ellipse, 380, 200, 200, 200)

    slides.addClone(source)
    destination_with_bounce = slides.addClone(destination)

    for slide in (destination, destination_with_bounce):
        transition = slide.getSlideShowTransition()
        transition.setType(TransitionType.Flythrough)
        transition.setDuration(2000)

        flythrough = transition.getValue()
        flythrough.setDirection(TransitionInOutDirectionType.In)
        flythrough.setBounce(slide is destination_with_bounce)

    presentation.save("flythrough.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

`flythrough.pptx` dosyasını PowerPoint'te açın ve slayt gösterisini başlatmak için **F5** tuşuna basın. 1. slayttan 2. slayta geçerken sekmesiz hareketi, ardından 3. slayttan 4. slayta geçerken sekmeli hareketi izleyin. Statik slayt görüntüleri yalnızca şekillerin duruş halini gösterir.

![Sol tarafta sekmesiz içe Flythrough geçişi, sağ tarafta ise sekmeli görüntü.](flythrough-bounce.gif)

## **Reveal Geçişi ile Siyah Üzerinden Kararma**

Hedef slaydın geçiş tipini Reveal olarak ayarlayın, ardından [RevealTransition](https://reference.aspose.com/slides/python-java/aspose.slides/revealtransition/) ayarları üzerindeki [setThroughBlack](https://reference.aspose.com/slides/python-java/aspose.slides/revealtransition/#setThroughBlack) yöntemini çağırın. Örnek, bir teal kaynak slaytı ve bir mercan hedef slaytı oluşturur, ardından ikisini de klonlar. Her çift aynı iki saniyelik Reveal geçişini kullanır. Sadece ikinci çift siyah üzerinden kararmayı içerir.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BackgroundType, FillType, PresetColor, Presentation, SaveFormat, ShapeType
from asposeslides.api import TransitionLeftRightDirectionType, TransitionSpeed, TransitionType


def style_slide(slide, background_color, label):
    slide.getBackground().setType(BackgroundType.OwnBackground)
    fill = slide.getBackground().getFillFormat()
    fill.setFillType(FillType.Solid)
    fill.getSolidFillColor().setPresetColor(background_color)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 160, 180, 400, 130)
    shape.getTextFrame().setText(label)
    portion = shape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0)
    portion.getPortionFormat().setFontHeight(44)


presentation = Presentation()
try:
    source = presentation.getSlides().get_Item(0)
    destination = presentation.getSlides().addClone(source)
    style_slide(source, PresetColor.Teal, "Source")
    style_slide(destination, PresetColor.Coral, "Destination")

    presentation.getSlides().addClone(source)
    cloned_destination = presentation.getSlides().addClone(destination)
    for slide in (destination, cloned_destination):
        transition = slide.getSlideShowTransition()
        transition.setType(TransitionType.Reveal)
        transition.setSpeed(TransitionSpeed.Slow)
        transition.setDuration(2000)

        reveal = transition.getValue()
        reveal.setDirection(TransitionLeftRightDirectionType.Left)
        reveal.setThroughBlack(slide is cloned_destination)

    presentation.save("reveal-transitions.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

`reveal-transitions.pptx` dosyasını PowerPoint'te açın ve slayt gösterisini başlatın. 1. slayttan 2. slayta geçerken teal doğrudan mercana akar. Ardından 3. slayttan 4. slayta geçin. Ekran kısa bir süre neredeyse karanlığa döner, ardından mercan slayt ortaya çıkar. Her iki slayt da orijinal arka plan renklerini korur.

Aşağıdaki satırlar, PowerPoint'ten yarım saniyelik aralıklarla alınmış kareleri gösterir. Etkiyi görmek için her satırdaki orta kareyi karşılaştırın.

![Alt kısmı siyah üzerinden kararmayı etkinleştirilmiş (alt) ve devre dışı bırakılmış (üst) PowerPoint oynatması. Yalnızca alt satır neredeyse siyaha geçiş yapar.](reveal-through-black.png)

## **Gelişmiş Slayt Geçişi Ekleme**

Bir slaydın ekranda ne kadar süre kalacağını ve fare tıklamasıyla slayt gösterisinin ilerleyip ilerlemeyeceğini yapılandırabilirsiniz. Aşağıdaki yöntemler bu davranışı kontrol eder:

- [setAdvanceOnClick](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setAdvanceOnClick) izleyicinin fare tıklamasıyla ilerlemesini sağlar.
- [setAdvanceAfter](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setAdvanceAfter) otomatik ilerlemeyi etkinleştirir.
- [setAdvanceAfterTime](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setAdvanceAfterTime) otomatik ilerleme gecikmesini milisaniye cinsinden belirler.

Hem tıklamayı hem de zamanlayıcıyı etkinleştirerek izleyicinin tıklama ile ilerlemesini ya da zamanlayıcıyı beklemesini sağlayın. Yalnızca zamanlayıcıyı kullanmak için [setAdvanceOnClick](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setAdvanceOnClick) metoduna `False` gönderin. Gecikme, slayt gösterisinin ne zaman ilerleyeceğini kontrol eder; görsel geçiş efektinin süresini belirlemez.

Bu örnek ilk üç slayta farklı efektler atar ve otomatik ilerlemeyi sırasıyla 3, 5 ve 7 saniye sonra etkinleştirir. Bu slaytlar fare tıklamasıyla da ilerleyebilir. En az üç slaytı olan bir `input.pptx` dosyası kullanın.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, TransitionType

presentation = Presentation("input.pptx")
try:
    if presentation.getSlides().size() >= 3:
        first_transition = presentation.getSlides().get_Item(0).getSlideShowTransition()
        first_transition.setType(TransitionType.Circle)
        first_transition.setAdvanceOnClick(True)
        first_transition.setAdvanceAfter(True)
        first_transition.setAdvanceAfterTime(3000)

        second_transition = presentation.getSlides().get_Item(1).getSlideShowTransition()
        second_transition.setType(TransitionType.Comb)
        second_transition.setAdvanceOnClick(True)
        second_transition.setAdvanceAfter(True)
        second_transition.setAdvanceAfterTime(5000)

        third_transition = presentation.getSlides().get_Item(2).getSlideShowTransition()
        third_transition.setType(TransitionType.Zoom)
        third_transition.setAdvanceOnClick(True)
        third_transition.setAdvanceAfter(True)
        third_transition.setAdvanceAfterTime(7000)

        presentation.save("advanced-transitions.pptx", SaveFormat.Pptx)
    else:
        print("The input presentation must contain at least three slides.")
finally:
    presentation.dispose()
```

Zamanlayıcı ilerlemesinin etkin olup olmadığını kontrol etmek için [getAdvanceAfter](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getAdvanceAfter) metodunu çağırın. Depolanmış bir gecikme yalnızca zamanlayıcının aktif olduğunu göstermez.

Sonraki örnek, yukarıda kaydedilen dosyayı açar, etkin her zamanlayıcıyı bildirir ve iki saniyeden uzun gecikmeye sahip slaytlar için otomatik ilerlemeyi devre dışı bırakır. Bu slaytlar için fare tıklamasını etkinleştirir ve güncellenmiş ayarları kaydeder.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat

presentation = Presentation("advanced-transitions.pptx")
try:
    for slide in presentation.getSlides():
        transition = slide.getSlideShowTransition()

        if transition.getAdvanceAfter():
            print(f"Slide {slide.getSlideNumber()}: advance after {transition.getAdvanceAfterTime()} ms.")

            if transition.getAdvanceAfterTime() > 2000:
                transition.setAdvanceAfter(False)
                transition.setAdvanceOnClick(True)

    presentation.save("adjusted-transitions.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **Geçiş Zamanlamasını Kesin Olarak Kontrol Etme**

[setDuration](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setDuration) metodunu milisaniye cinsinden geçiş efektinin tam uzunluğunu belirtmek için kullanın. Slaytın [getSlideShowTransition](https://reference.aspose.com/slides/python-java/aspose.slides/baseslide/#getSlideShowTransition) yöntemi, bu ayarları [SlideShowTransition](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/) aracılığıyla açığa çıkarır:

| Metod | Açıklama |
| --- | --- |
| [setDuration](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setDuration) | Geçiş efektinin kendisinin süresini milisaniye cinsinden ayarlar. |
| [setAdvanceAfterTime](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setAdvanceAfterTime) | Slaytın otomatik olarak ilerlemesinden önceki gecikmeyi milisaniye cinsinden ayarlar. Bu zamanlayıcıyı etkinleştirmek için [setAdvanceAfter](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setAdvanceAfter) metoduna `True` gönderin. |
| [setSpeed](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setSpeed) | [TransitionSpeed](https://reference.aspose.com/slides/python-java/aspose.slides/transitionspeed/) enumaratöründen önceden tanımlı bir hız kategorisini (Slow, Medium, Fast) seçer. Kesin bir süre belirtilmediğinde kullanılır. |

[setDuration](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setDuration) yalnızca geçiş efektini kontrol eder; slaytın ekranda ne kadar süre kalacağını belirlemez. Otomatik ilerleme gecikmesini ayrı olarak yapılandırın. Açık bir süre ayarlanmamışsa, Aspose.Slides geçiş tipine ve [getSpeed](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getSpeed) değerine göre süreyi belirler.

<!-- visual-explanation:slide-transition:start -->
[![Ayrı çubuklar 750 ms geçiş süresi ve 5.000 ms otomatik ilerleme ayarını gösterir.](visual-slide-transition-1f705a740cf6.svg)](visual-slide-transition-1f705a740cf6.svg)

*Ortak örnek, her slayta 750 ms Fade geçişi verir ve ayrıca otomatik ilerlemeyi 5.000 ms'de etkinleştirir. Geçiş süresi efekti kontrol eder; ilerleme ise slayttan ne zaman ayrılacağını kontrol eder. Bu çubuklar ölçülmüş bir zaman çizelgesi değil, şematik ayarlardır.*
<!-- visual-explanation:slide-transition:end -->

### **Her Slayta Aynı Süreyi Uygulama**

Tutarlı bir tempo için aynı efekti ve kesin süreyi her slayta uygulayın. Bu örnek, `input.pptx` dosyasını yükler, [TransitionType](https://reference.aspose.com/slides/python-java/aspose.slides/transitiontype/) içinden Fade'i seçer ve her geçişe 750 milisaniye süresi verir. Ayrıca otomatik ilerlemeyi 5.000 milisaniye sonra etkinleştirir ve fare tıklamasını devre dışı bırakır, ardından sonucu PPTX olarak kaydeder.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, TransitionType

presentation = Presentation("input.pptx")
try:
    for slide in presentation.getSlides():
        transition = slide.getSlideShowTransition()
        transition.setType(TransitionType.Fade)
        transition.setDuration(750)

        # Efekt süresinden bağımsız olarak otomatik ilerlemeyi yapılandır.
        transition.setAdvanceAfter(True)
        transition.setAdvanceAfterTime(5000)
        transition.setAdvanceOnClick(False)

    presentation.save("precise-transitions.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

### **Tek Tek Slaytlara Farklı Süreler Atama**

Farklı slaytlar farklı efekt süreleri kullanabilir. Örneğin, başlık slaytı için kısa bir geçiş, bölüm giriş slaytı için daha uzun bir geçiş kullanın. Bu örnek, birinci slayta 500 milisaniye, ikinci slayta 1.200 milisaniye ayarlar. En az iki slaytı olan bir `input.pptx` dosyası kullanın.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, TransitionType

presentation = Presentation("input.pptx")
try:
    if presentation.getSlides().size() >= 2:
        first_transition = presentation.getSlides().get_Item(0).getSlideShowTransition()
        first_transition.setType(TransitionType.Fade)
        first_transition.setDuration(500)

        second_transition = presentation.getSlides().get_Item(1).getSlideShowTransition()
        second_transition.setType(TransitionType.Push)
        second_transition.setDuration(1200)

        presentation.save("individual-transition-durations.pptx", SaveFormat.Pptx)
    else:
        print("The input presentation must contain at least two slides.")
finally:
    presentation.dispose()
```

### **Animasyonlu Çıktıyla Geçişleri Koordine Etme**

Bir [animasyonlu GIF](/slides/tr/python-java/convert-powerpoint-to-animated-gif/), [HTML5 sunumu](/slides/tr/python-java/export-to-html5/) veya [video](/slides/tr/python-java/convert-powerpoint-to-video/) hazırlarken, ihracattan önce kesin geçiş sürelerini ayarlayarak istenen tempo ile eşleşmesini sağlayın. Örneğin, sahneler arasında 600 milisaniyelik bir solma geçişi kullanın ve her slaydın anlatım veya içeriği için yeterli zaman tanımak üzere ilerleme gecikmesini ayrı ayrı ayarlayın.

GIF ve video için, kare hızı ile efekt süresini eşleştirin: 600 milisaniye, 30 fps'de 18 kareye karşılık gelir. HTML5'te, ihracat ayarlarında animasyonlu geçişleri etkinleştirin. Seçilen ihracat formatının desteklediği efekt ve zaman seçeneklerini kontrol edin ve senkronizasyonu doğrulamak için çıktıyı önizleyin.

### **Mevcut Bir Geçiş Süresini Okuma**

Geçişi değiştirmeden önce, açık bir değer depolanıp depolanmadığını anlamak için [getDuration](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getDuration) metodunu çağırın. `-1` değeri, açık bir sürenin ayarlanmadığını; negatif olmayan bir değer ise milisaniye cinsinden depolanmış sürenin olduğunu gösterir. Ayarlanmamış değer, oynatma süresi değildir; Aspose.Slides geçiş tipini ve [getSpeed](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getSpeed) değerini kullanarak bu süreci belirler. Bir geçiş tipi ayarlamak bir sürenin ilk değerini oluşturabilir, bu yüzden önce orijinal ayarları inceleyin.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation

presentation = Presentation("input.pptx")
try:
    for slide in presentation.getSlides():
        transition = slide.getSlideShowTransition()
        duration = transition.getDuration()

        if duration >= 0:
            print(f"Slide {slide.getSlideNumber()}: stored transition duration is {duration} ms.")
        else:
            print(f"Slide {slide.getSlideNumber()}: no explicit duration; timing depends on transition type {transition.getType()} and speed {transition.getSpeed()}.")
finally:
    presentation.dispose()
```

## **Morph Geçişi**

Morph geçişi, ardışık slaytlar arasındaki nesnelerdeki değişiklikleri canlandırır. Basit bir Morph etkisi oluşturmak için bir slaytı klonlayın, klon üzerindeki bir nesneyi taşıyın veya boyutunu değiştirin ve ikinci slayta Morph geçişi uygulayın. Bu, orijinal ve değiştirilmiş durumlar arasında ilgili nesneleri canlandırır.

Aşağıdaki örnek, bir metin dikdörtgeni içeren bir slayt oluşturur, slaytı klonlar ve klon üzerindeki dikdörtgenin konum ve boyutunu değiştirir. Ardından ikinci slayt için [TransitionType](https://reference.aspose.com/slides/python-java/aspose.slides/transitiontype/) enumaratöründen Morph'u seçer. Morph'u destekleyen bir sunum görüntüleyicide kaydedilen dosyayı açarak slayt gösterisi sırasında etkiyi izleyin.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, TransitionType, ShapeType

presentation = Presentation()
try:
    first_slide = presentation.getSlides().get_Item(0)
    rectangle = first_slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 400, 100)
    rectangle.getTextFrame().setText("Morph transition")

    second_slide = presentation.getSlides().addClone(first_slide)
    moved_rectangle = second_slide.getShapes().get_Item(0)
    moved_rectangle.setX(moved_rectangle.getX() + 100)
    moved_rectangle.setY(moved_rectangle.getY() + 50)
    moved_rectangle.setWidth(moved_rectangle.getWidth() - 200)
    moved_rectangle.setHeight(moved_rectangle.getHeight() - 10)

    second_slide.getSlideShowTransition().setType(TransitionType.Morph)

    presentation.save("morph-transition.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **Morph Geçişi Türleri**

[TransitionMorphType](https://reference.aspose.com/slides/python-java/aspose.slides/transitionmorphtype/) enumaratörü, Morph'un içeriği nasıl eşleştirip canlandırdığını kontrol eder:

- [ByObject](https://reference.aspose.com/slides/python-java/aspose.slides/transitionmorphtype/#ByObject) her şekli bütün bir nesne olarak ele alır.
- [ByWord](https://reference.aspose.com/slides/python-java/aspose.slides/transitionmorphtype/#ByWord) mümkün olduğunda kelimelere göre metni canlandırır.
- [ByChar](https://reference.aspose.com/slides/python-java/aspose.slides/transitionmorphtype/#ByChar) mümkün olduğunda karakterlere göre metni canlandırır.

Morph'u seçmek için [setType](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setType) metodunu kullanın, ardından [getValue](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getValue) ile değere erişin. Bu değer, [MorphTransition](https://reference.aspose.com/slides/python-java/aspose.slides/morphtransition/) sınıfının bir örneği olur; [setMorphType](https://reference.aspose.com/slides/python-java/aspose.slides/morphtransition/#setMorphType) metodu eşleştirme modunu belirler.

Bu örnek, önceki bölümde oluşturulan sunumu açar ve ikinci slaytı kelime temelli Morph animasyonu kullanacak şekilde yapılandırır.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, TransitionType, TransitionMorphType, MorphTransition

presentation = Presentation("morph-transition.pptx")
try:
    if presentation.getSlides().size() >= 2:
        transition = presentation.getSlides().get_Item(1).getSlideShowTransition()
        transition.setType(TransitionType.Morph)
        transition_value = transition.getValue()

        if isinstance(transition_value, MorphTransition):
            morph_transition = transition_value
            morph_transition.setMorphType(TransitionMorphType.ByWord)
            presentation.save("morph-by-word.pptx", SaveFormat.Pptx)
        else:
            print("Morph transition options are unavailable.")
    else:
        print("The input presentation must contain at least two slides.")
finally:
    presentation.dispose()
```

## **Geçiş Efektlerini Ayarlama**

Bazı geçişler, yön gibi ek seçenekler veya efektin siyah bir ekrandan başlaması gibi ayarlar sunar. Kullanılabilir seçenekler, [setType](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setType) ile seçilen geçişe bağlıdır. Önce tipi ayarlayın, ardından [getValue](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getValue) üzerinden uygun sınıfı kullanın.

Aşağıdaki örnek, `input.pptx` dosyasının ilk slaytına Cut geçişi uygular. [OptionalBlackTransition](https://reference.aspose.com/slides/python-java/aspose.slides/optionalblacktransition/) üzerinden [setFromBlack](https://reference.aspose.com/slides/python-java/aspose.slides/optionalblacktransition/#setFromBlack) metodunu çağırarak geçişin siyah bir ekrandan başlamasını sağlar.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, TransitionType, OptionalBlackTransition

presentation = Presentation("input.pptx")
try:
    transition = presentation.getSlides().get_Item(0).getSlideShowTransition()
    transition.setType(TransitionType.Cut)
    transition_value = transition.getValue()

    if isinstance(transition_value, OptionalBlackTransition):
        cut_transition = transition_value
        cut_transition.setFromBlack(True)
        presentation.save("cut-from-black.pptx", SaveFormat.Pptx)
    else:
        print("Cut transition options are unavailable.")
finally:
    presentation.dispose()
```

## **SSS**

**Bir slayt geçişinin oynatma hızını kontrol edebilir miyim?**

Evet. Milisaniye cinsinden kesin bir efekt süresi gerektiğinde **[setDuration](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setDuration)** metodunu tercih edin. Önceden tanımlı bir [TransitionSpeed](https://reference.aspose.com/slides/python-java/aspose.slides/transitionspeed/) (Slow, Medium, Fast) yeterli olduğunda ve açık bir süre belirtilmediğinde **[setSpeed](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setSpeed)** metodunu kullanın. Bu ayarlar geçiş efektini, otomatik ilerleme gecikmesinden bağımsız olarak kontrol eder.

**Geçişe ses ekleyip döngüye alabilir miyim?**

Evet. Gömülü ses dosyasını **[setSound](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setSound)** ile atayın, [TransitionSoundMode](https://reference.aspose.com/slides/python-java/aspose.slides/transitionsoundmode/) enumaratöründen **StartSound** değerini **[setSoundMode](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setSoundMode)** metoduna gönderin ve **[setSoundLoop](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setSoundLoop)** metoduna `True` aktarın. Ses, slayt gösterisinde bir sonraki ses olayı gerçekleşene kadar döngüye girer.

**Her slayta aynı geçişi uygulamanın en hızlı yolu nedir?**

Sunumun **[getSlides](https://reference.aspose.com/slides/python-java/aspose.slides/presentation/#getSlides)** koleksiyonunu döngüye alın ve her slaydın geçişi için aynı değerle **[setType](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setType)** metodunu çağırın. Aynı döngü içinde zamanlama ve efekt seçeneklerini ayarlayarak davranışı tüm slaytlarda tutarlı tutun.

**Bir slaytta şu anda hangi geçişin ayarlı olduğunu nasıl kontrol ederim?**

Slaydın **[getSlideShowTransition](https://reference.aspose.com/slides/python-java/aspose.slides/baseslide/#getSlideShowTransition)** sonucunda **[getType](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getType)** metodunu çağırın. Bu, [TransitionType](https://reference.aspose.com/slides/python-java/aspose.slides/transitiontype/) enumaratöründen bir değer döndürür; **None_** değeri geçiş efekti uygulanmadığını gösterir.