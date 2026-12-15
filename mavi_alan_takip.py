"""CSI kameradan mavi alanı tespit eder, sonucu ve görüntüyü UDP ile yollar.

Kullanım: python mavi_alan_takip.py --ip 192.168.0.10 --port 6666
"""
import argparse

import cv2

from kamera import csi_kamera_ac
from mavi_tespit import mavi_alan_bul
from udp_aktarim import Gonderici


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ip", default="192.168.0.10", help="alıcı bilgisayarın IP adresi")
    ap.add_argument("--port", type=int, default=6666)
    ap.add_argument("--kalite", type=int, default=30, help="JPEG kalitesi (0-100)")
    args = ap.parse_args()

    kamera = csi_kamera_ac()
    gonderici = Gonderici(args.ip, args.port, args.kalite)
    try:
        while True:
            ok, kare = kamera.read()
            if not ok:
                break

            sonuc, mavi = mavi_alan_bul(kare)
            if sonuc is not None:
                x, y, r = sonuc
                print(f"Merkez: ({x:.0f}, {y:.0f}) px, çap: {2 * r:.0f} px")
            gonderici.gonder(mavi, sonuc)

            cv2.imshow("Kamera", kare)
            cv2.imshow("Mavi", mavi)
            if cv2.waitKey(10) & 0xFF in (27, ord("q")):
                break
    finally:
        kamera.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
