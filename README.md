# US FUNDAMENTAL PRO — Stage 01

Institutional dark Android app foundation built with Python + Kivy.

## Stage 01 scope
- Dark institutional UI with gold accents
- Dashboard, Calendar, Markets, Analysis and Settings navigation
- Economic watchlist
- Explicit DEMO / API-not-connected states
- No fabricated live quotes or trade signals

## Run locally
Install Python 3.10+ and Kivy 2.3.1, then:
```bash
pip install -r requirements.txt
python main.py
```

## Android build
The project is prepared for a later Buildozer/GitHub Actions Android build.
The `buildozer.spec` is a starting configuration; Android packaging workflow and API integration are subsequent tasks.

## Data integrity
All market and economic values are intentionally blank until verified providers are connected. Do not present placeholders as real-time data.
