"""Tespit sonucunu ve JPEG görüntüyü UDP ile gönderir / alır.

Paket yapısı: 12 bayt başlık (x, y, yarıçap; float32, little-endian)
+ JPEG verisi. Alan bulunamazsa başlık -1 değerleriyle gönderilir.
"""
import socket
import struct

import cv2
import numpy as np

BASLIK = struct.Struct("<3f")
UDP_MAKS = 65507  # tek UDP paketinin taşıyabileceği en fazla veri (bayt)


class Gonderici:
    def __init__(self, hedef_ip, hedef_port, jpeg_kalite=30):
        self.hedef = (hedef_ip, hedef_port)
        self.kalite = jpeg_kalite
        self.soket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    def gonder(self, goruntu, sonuc):
        ok, jpeg = cv2.imencode(".jpg", goruntu, [int(cv2.IMWRITE_JPEG_QUALITY), self.kalite])
        if not ok:
            return False
        x, y, r = sonuc if sonuc is not None else (-1.0, -1.0, -1.0)
        paket = BASLIK.pack(x, y, r) + jpeg.tobytes()
        if len(paket) > UDP_MAKS:
            return False  # kare tek pakete sığmıyor; kaliteyi düşürmek gerekir
        self.soket.sendto(paket, self.hedef)
        return True


def paket_coz(paket):
    """Gelen paketten (x, y, yarıçap) ve görüntüyü çıkarır."""
    x, y, r = BASLIK.unpack_from(paket)
    goruntu = cv2.imdecode(np.frombuffer(paket[BASLIK.size:], np.uint8), cv2.IMREAD_COLOR)
    sonuc = None if r < 0 else (x, y, r)
    return sonuc, goruntu
