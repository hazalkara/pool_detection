# CSI Kamera ile Mavi Alan Tespiti ve Görüntü Aktarımı

Jetson üzerindeki CSI kameradan görüntü alır, HSV renk maskesiyle en büyük mavi alanı tespit eder, merkezini ve çapını hesaplar. Sonuç ve görüntü UDP ile başka bir bilgisayara aktarılır.

## Yöntem

- Mavi için HSV aralığı: `[75, 100, 100]` – `[130, 255, 255]`.
- En büyük konturun çevreleyen çemberinden merkez (x, y) ve çap bulunur.
- Her kare JPEG'e sıkıştırılır ve tek UDP paketiyle gönderilir. Paketin başında 12 baytlık bir başlık (x, y, yarıçap) vardır, böylece alıcı tespit sonucunu da alır.

## Dosyalar

- `mavi_alan_takip.py` — Jetson tarafı: kamera, tespit ve gönderme.
- `alici.py` — Alıcı bilgisayar: görüntüyü ve sonucu gösterir.
- `mavi_tespit.py` — Mavi alanı bulan fonksiyon.
- `kamera.py` — CSI kamera için GStreamer boru hattı.
- `udp_aktarim.py` — Paket yapısı, gönderme ve çözme.

## Gereksinimler

```bash
pip install opencv-python numpy
```

Jetson'da: `python mavi_alan_takip.py --ip <alıcı_ip>` · Alıcıda: `python alici.py` (çıkmak için `q`).
