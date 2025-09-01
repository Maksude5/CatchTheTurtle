# Catch The Turtle

Bu proje, Python'un `turtle` modülünü kullanarak oluşturulmuş basit bir tıklama oyunudur. Oyuncunun amacı, ekrandaki kaplumbağaya tıklayarak puan kazanmaktır. Oyun belirli bir süre boyunca devam eder ve süre dolduğunda oyun sona erer.

## Özellikler
- Kaplumbağa rastgele bir konuma hareket eder.
- Oyuncu kaplumbağaya tıkladığında puan kazanır.
- Ekranda kalan süre ve skor görüntülenir.
- Süre dolduğunda oyun sona erer.

## Gereksinimler
Bu oyunu çalıştırmak için aşağıdaki gereksinimlere ihtiyacınız var:
- Python 3.x
- `turtle` modülü (Python ile birlikte gelir)

## Kurulum
1. Bu projeyi bilgisayarınıza klonlayın:
   ```bash
   git clone https://github.com/Maksude5/CatchTheTurtle.git
   cd CatchTheTurtle
 2.Python'u çalıştırarak oyunu başlatın:
 python CatchTheTurtle.py

##Kod Açıklaması
MyTurtle Sınıfı: Kaplumbağanın özelliklerini ve davranışlarını tanımlar.
move_random Metodu: Kaplumbağayı rastgele bir konuma taşır.
update_score Metodu: Oyuncunun skorunu günceller.
update_timer_display Fonksiyonu: Kalan süreyi ekranda gösterir.
end_game Fonksiyonu: Oyunu bitirir ve mesaj görüntüler.
on_click Fonksiyonu: Kaplumbağaya tıklanıldığında skoru artırır.

##Geliştirme
Bu projeyi geliştirmek için aşağıdaki fikirleri deneyebilirsiniz:

Kaplumbağanın hızını artırmak veya azaltmak.
Farklı zorluk seviyeleri eklemek.
Kaplumbağanın boyutunu rastgele değiştirmek.
Daha fazla görsel efekt veya ses eklemek.
