from channels.generic.websocket import AsyncWebsocketConsumer
import json, base64, cv2, numpy as np, time, os

from .detector import detect_objects
from .alerts import send_telegram_alert


# ─────────────────────────────────────────────
# UTILIDADES
# ─────────────────────────────────────────────

def helmet_on_head(person_bbox, helmet_bbox):
    px1, py1, px2, py2 = person_bbox
    hx1, hy1, hx2, hy2 = helmet_bbox

    head_y_limit = py1 + 0.35 * (py2 - py1)

    return (
        hx1 > px1 and hx2 < px2 and
        hy2 < head_y_limit
    )


# ─────────────────────────────────────────────
# CONSUMER
# ─────────────────────────────────────────────

class CameraConsumer(AsyncWebsocketConsumer):

    async def connect(self):
        await self.accept()
        self.no_helmet_since = None
        self.alert_sent = False

    async def receive(self, text_data):
        data = json.loads(text_data)
        img_b64 = data["img"]

        _, encoded = img_b64.split(",", 1)
        frame = cv2.imdecode(
            np.frombuffer(base64.b64decode(encoded), np.uint8),
            cv2.IMREAD_COLOR
        )

        frame = cv2.resize(frame, (640, 360))
        detections = detect_objects(frame)
        print("DETECTIONS:", detections)

        persons = []
        helmets = []

        for d in detections:
            cname = d["class"].lower()
            if cname == "person":
                persons.append(d)
            elif "helmet" in cname or "casco" in cname:
                helmets.append(d)

        results = []
        count_person = len(persons)
        count_helmet = 0
        count_no_helmet = 0

        # 🔑 ESTA VARIABLE ES CLAVE
        someone_without_helmet = False

        for p in persons:
            has_helmet = False
            best_conf = 0.0

            for h in helmets:
                if helmet_on_head(p["bbox"], h["bbox"]):
                    has_helmet = True
                    best_conf = max(best_conf, h["confidence"])

            if has_helmet:
                count_helmet += 1
            else:
                count_no_helmet += 1
                someone_without_helmet = True  # 👈 AQUÍ SE ACTIVA

            results.append({
                "bbox": p["bbox"],
                "helmet": has_helmet,
                "confidence": round(best_conf, 2)
            })

        # ───── LÓGICA DE ALERTA TEMPORAL ─────
        now = time.time()

        if someone_without_helmet:
            if self.no_helmet_since is None:
                self.no_helmet_since = now

            if now - self.no_helmet_since > 15 and not self.alert_sent:
                os.makedirs("alerts", exist_ok=True)
                snapshot_path = f"alerts/alert_{int(now)}.jpg"
                cv2.imwrite(snapshot_path, frame)

                send_telegram_alert(
                    snapshot_path,
                    "🚨 HelmetGuard\nPersona detectada SIN casco"
                )

                print("🚨 ALERTA ENVIADA A TELEGRAM")
                self.alert_sent = True
        else:
            self.no_helmet_since = None
            self.alert_sent = False

        await self.send(json.dumps({
            "detections": results,
            "count_person": count_person,
            "count_helmet": count_helmet,
            "count_no_helmet": count_no_helmet
        }))
