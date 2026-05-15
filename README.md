# LensGuard Model 🔍

> Training pipeline for a YOLOv8-based hidden camera lens detector,
> optimized for real-time on-device inference on Android.

## Why this exists

Hidden cameras in hotel rooms, Airbnbs, and changing rooms are a 
growing privacy concern. This project trains a lightweight object 
detection model that runs entirely on a phone — no cloud, no data 
upload, no privacy trade-off — to help users scan a room for 
suspicious lenses using just their phone's flash and camera.

## Highlights

- 🧠 Fine-tuned YOLOv8n on a custom dataset of hidden camera lenses
- 📱 Quantized (INT8) TFLite model under 10 MB
- ⚡ Real-time inference on mid-range Android devices
- 🌐 Fully open dataset construction pipeline (scrapers + video frame extraction)