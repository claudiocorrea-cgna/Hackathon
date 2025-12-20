# Hackathon

# 🛡️ Bob Safe – HelmetGuard AI

Sistema de **detección automática de uso de casco en tiempo real**, utilizando **visión por computador + IA (YOLO)**, con transmisión por **WebSockets**, visualización en navegador y **alertas automáticas vía Telegram con evidencia (snapshot)**.

👉 El sistema permite usar **la cámara local del usuario**, procesar la imagen en un servidor (VPS) y mostrar los resultados en tiempo real de forma pública.

---

## 🚀 Características principales

- 🎥 Captura de cámara en navegador (WebRTC)
- 🧠 Detección en tiempo real con **YOLO (Ultralytics)**
- 👷 Clasificación de personas:
  - Con casco
  - Sin casco
- 📊 Contadores en vivo
- 🎯 Reducción de falsos positivos (casco solo si está en la cabeza)
- 🚨 Alertas automáticas por **Telegram**
- 📸 Envío de **imagen de evidencia**
- 🔌 Comunicación en tiempo real vía **WebSockets**
- 🌍 Compatible con despliegue en VPS

---

## 🧩 Arquitectura

1.- [ Cámara local (Browser) ] 
            
2.- WebSocket (WS) 
            
3.- [ Django + Channels + YOLO ] 
            
4.- Resultados en tiempo real 
            
5.- [ Alertas Telegram + Snapshot ]


---

## 🛠️ Tecnologías utilizadas

- **Python 3.10+**
- **Django**
- **Django Channels**
- **Daphne (ASGI)**
- **Ultralytics YOLO**
- **OpenCV**
- **NumPy**
- **WebSockets**
- **Telegram Bot API**
- **HTML5 + Canvas**

---

## 📦 Instalación

### 1️⃣ Clonar el repositorio

```bash
git clone https://github.com/tu-usuario/bob-safe-helmetguard.git
cd bob-safe-helmetguard
```

La versión desplegada públicamente en Render tiene limitaciones importantes que afectan el funcionamiento completo del sistema de detección en tiempo real.

🚫 Limitaciones técnicas

Render ofrece recursos de cómputo muy limitados en su plan gratuito.

El modelo YOLO (Ultralytics + PyTorch) requiere:

CPU potente o GPU

Memoria suficiente para inferencia en tiempo real

En Render:

No hay acceso a GPU

La CPU es insuficiente para inferencia continua por WebSocket



