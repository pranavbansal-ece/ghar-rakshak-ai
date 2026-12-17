# GharRakshak AI — No-Camera Elder Safety System

**ECE + AI learning project by Pranav Bansal** | Simulated prototype (honest label)

Akele rehne wale buzurgon ki safety — **bina camera, bina wearable band**.
Room sensors ki harkat, kitchen gas, garmi aur roz ke routine ko milakar system
ek **Risk Score (0–100)** banata hai aur family ko samay par alert dene ka
prototype dikhata hai. Goal: girne/accident ke baad madad ka time ghanton se
minutes me lana.

> ⚠️ Honest label: Abhi sensor data **simulated** hai (code se banaya gaya).
> Real hardware abhi nahi laga. Ye medical device nahi hai — student learning
> project hai. Research aur demand evidence: [RESEARCH.md](RESEARCH.md)

## Features
- Multi-sensor fusion: movement (PIR), kitchen gas (MQ-6), temperature/humidity
  (DHT22), light (LDR), door sensor, kitchen heat
- Routine learning: roz ke active hours se deviation pakadna
- Risk Score 0–100 with reasons (Hindi-friendly explanations)
- Anomaly alerts: gas leak spike, lambi inactivity, heat risk, raat ko door open
- Temperature prediction (agle ghante ka trend estimate)
- Energy/cost saving estimate (khaali room me fan waste)
- CSV report export (`safety_report.csv`, columns labelled `_simulated`)

## Architecture
```
Sensors (simulated now / ESP32 later)
   PIR | MQ-6 gas | DHT22 | LDR | Door | Heat
              |
     Risk Fusion Engine (Python)
     routine model + weighted risk score + prediction
              |
   Alert levels: SAFE / MEDIUM / HIGH / CRITICAL
              |
   Future: family phone alert (call/WhatsApp), buzzer, auto fan/light
```

## How to run
```bash
python3 main.py              # demo day simulation + alerts + report
python3 test_ghar_rakshak.py # 7 tests
```
Standard library only — koi pip install nahi chahiye. Demo output: `DEMO_OUTPUT.txt`

## Hardware roadmap (real version)
| Part | Kaam | Approx role |
|---|---|---|
| ESP32 | Main controller + Wi-Fi | Brain |
| PIR sensor x2-3 | Room/kitchen movement | Inactivity detection |
| MQ-6 | LPG gas sensing | Kitchen leak alert |
| DHT22 | Temperature + humidity | Heat risk |
| LDR | Light | Din/raat routine |
| Magnetic door sensor | Darwaza | Raat security |
| Buzzer + LED | Ghar me alert | Local warning |
| Battery backup | Power cut me chale | India-first design |

Steps: 1) Ek room prototype → 2) Apne ghar me 7 din routine data →
3) Threshold tune → 4) Family alert (Telegram/WhatsApp API) →
5) TinyML on ESP32 (Edge AI) → 6) Hostel/PG version.

## Future improvements — duniya me jo abhi kami hai
- Bina camera ke bathroom fall detection (mmWave radar / Wi-Fi CSI sensing)
- Dawai (medicine) time reminder + liya ya nahi, sensor se confirm
- Paani piya ya nahi — dehydration risk in summer
- LPG cylinder khatm hone ka prediction + auto booking reminder
- Power-cut me bhi 24 ghante chalne wala low-cost design
- Hindi/Punjabi voice alert buzurg ke liye, bina phone operate kiye
- Doctor/family ke liye weekly health-routine report (privacy ke saath)
- Gaon ke liye bina internet, sirf SMS/call par alert

## What I learned
Sensor fusion, routine modelling, risk scoring, anomaly detection,
prediction, testing, aur real problem research karke project banana.
