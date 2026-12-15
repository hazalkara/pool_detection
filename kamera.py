"""Jetson CSI kamerası için GStreamer boru hattı."""
import cv2


def gstreamer_hatti(yakalama_genislik=1920, yakalama_yukseklik=1080,
                    goruntu_genislik=960, goruntu_yukseklik=540,
                    fps=30, cevirme=0):
    """nvarguscamerasrc ile CSI kamerasından BGR görüntü veren boru hattı.

    cevirme: kamera yönü (dik montajda 0 veya 2).
    """
    return (
        "nvarguscamerasrc ! "
        f"video/x-raw(memory:NVMM), width=(int){yakalama_genislik}, "
        f"height=(int){yakalama_yukseklik}, framerate=(fraction){fps}/1 ! "
        f"nvvidconv flip-method={cevirme} ! "
        f"video/x-raw, width=(int){goruntu_genislik}, height=(int){goruntu_yukseklik}, "
        "format=(string)BGRx ! videoconvert ! "
        "video/x-raw, format=(string)BGR ! appsink drop=True"
    )


def csi_kamera_ac(**ayarlar):
    kamera = cv2.VideoCapture(gstreamer_hatti(**ayarlar), cv2.CAP_GSTREAMER)
    if not kamera.isOpened():
        raise RuntimeError("CSI kamera açılamadı.")
    return kamera
