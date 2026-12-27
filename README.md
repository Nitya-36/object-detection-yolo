# Real-Time Object Detection

Detects everyday objects from a webcam using a pretrained YOLOv8 model.

**Tech:** Python, Ultralytics YOLOv8 (PyTorch), OpenCV

**Run:** `pip install -r requirements.txt`, then `python detect.py`

**Limitations:** Trained on 80 COCO classes, so items like pens are not recognised. Poor lighting reduces accuracy.

![Demo](demo.png)
