"""Görüntüdeki en büyük mavi alanı HSV renk maskesiyle bulur."""
import cv2
import numpy as np

# Mavi renk için HSV aralığı
MAVI_ALT = np.array([75, 100, 100])
MAVI_UST = np.array([130, 255, 255])


def mavi_alan_bul(goruntu, min_yaricap=5):
    """En büyük mavi konturun merkezini ve yarıçapını (px) döndürür.

    Alan yoksa None döner. İkinci dönüş değeri, sadece mavi bölgeleri
    gösteren maskelenmiş görüntüdür.
    """
    hsv = cv2.cvtColor(goruntu, cv2.COLOR_BGR2HSV)
    maske = cv2.inRange(hsv, MAVI_ALT, MAVI_UST)
    mavi = cv2.bitwise_and(goruntu, goruntu, mask=maske)

    konturlar = cv2.findContours(maske, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)[-2]
    if not konturlar:
        return None, mavi

    en_buyuk = max(konturlar, key=cv2.contourArea)
    (x, y), yaricap = cv2.minEnclosingCircle(en_buyuk)
    if yaricap < min_yaricap:
        return None, mavi

    cv2.circle(mavi, (int(x), int(y)), int(yaricap), (0, 255, 255), 3)
    return (x, y, yaricap), mavi
