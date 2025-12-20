from ultralytics import YOLO

# Ruta real de tu modelo
model = YOLO("monitor/models/helmet.pt")

CLASS_NAMES = model.names

CONF_THRESHOLD_PERSON = 0.25
CONF_THRESHOLD_HELMET = 0.40


def detect_objects(frame):
    results = model(frame, verbose=False)[0]

    detections = []

    if results.boxes is None:
        return detections

    for box in results.boxes:
        cls_id = int(box.cls[0])
        conf = float(box.conf[0])
        cname = CLASS_NAMES[cls_id]

        # Umbral distinto para persona / casco
        if cname == "person" and conf < CONF_THRESHOLD_PERSON:
            continue
        if cname != "person" and conf < CONF_THRESHOLD_HELMET:
            continue

        x1, y1, x2, y2 = map(int, box.xyxy[0])

        detections.append({
            "class": cname,
            "confidence": round(conf, 2),
            "bbox": [x1, y1, x2, y2]
        })

    return detections
