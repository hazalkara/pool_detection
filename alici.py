"""Gönderilen görüntüyü ve tespit sonucunu alıp gösterir.

Kullanım: python alici.py --port 6666
"""
import argparse
import socket

import cv2

from udp_aktarim import UDP_MAKS, paket_coz


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=6666)
    args = ap.parse_args()

    soket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    soket.bind(("0.0.0.0", args.port))
    print(f"{args.port} portu dinleniyor...")

    while True:
        paket, _ = soket.recvfrom(UDP_MAKS)
        sonuc, goruntu = paket_coz(paket)
        if goruntu is None:
            continue
        if sonuc is not None:
            x, y, r = sonuc
            cv2.putText(goruntu, f"({x:.0f}, {y:.0f})  cap: {2 * r:.0f} px", (10, 25),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
        cv2.imshow("Alinan", goruntu)
        if cv2.waitKey(1) & 0xFF in (27, ord("q")):
            break
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
