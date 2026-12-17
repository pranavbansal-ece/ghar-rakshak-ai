"""
GharRakshak AI - No-Camera Elder Safety System (SIMULATED prototype)
ECE + AI learning project by Pranav Bansal.

Idea: Akele rehne wale buzurg ki safety bina camera aur bina wearable band ke.
Room sensors (simulated) se multi-risk fusion:
  movement (PIR) + kitchen gas (MQ-6) + temperature/humidity (DHT22)
  + light + door + roz ka routine
Sab milkar Risk Score (0-100), prediction, alert aur saving estimate dete hain.

HONEST LABEL: Data simulated hai, real hardware abhi nahi laga.
Ye medical device nahi hai, student learning project hai.
Standard library only - koi pip install nahi chahiye.
"""
import csv
import math
import random
from dataclasses import dataclass, field

random.seed(42)

# ---------------- Simulated sensors ----------------

@dataclass
class Reading:
    hour: int
    minute: int
    movement: bool          # PIR motion sensor
    gas_ppm: float          # MQ-6 LPG gas sensor (simulated ppm)
    temp_c: float           # DHT22 temperature
    humidity: float         # DHT22 humidity %
    light_lux: float        # LDR light
    door_open: bool         # magnetic door sensor
    fan_on: bool
    kitchen_heat: bool      # stove/heat sensor

def simulate_day():
    """Ek din ka simulated sensor data, 30-minute steps, ek buzurg ke routine ke saath.
    Kuch events jaan-bujh kar daale gaye hain demo ke liye:
    - 07:30 kitchen me gas leak jaisa spike
    - 13:00-16:00 lambi inactivity (girne jaisi sthiti ka simulation)
    - 15:00 zyada garmi (heat risk)
    - Raat ko khaali room me fan on (energy waste)
    """
    readings = []
    for step in range(48):
        hour, minute = step // 2, (step % 2) * 30
        # Roz ka routine: subah 6 baje uthna, raat 22 baje sona
        awake = 6 <= hour < 22
        movement = awake and random.random() > 0.25
        temp = 28 + 6 * math.sin((hour - 9) / 24 * 2 * math.pi) + random.uniform(-0.7, 0.7)
        humidity = 55 - (temp - 28) * 1.2 + random.uniform(-3, 3)
        light = max(0, 700 * math.sin((hour - 6) / 12 * math.pi)) if 6 <= hour <= 18 else 5
        gas = random.uniform(80, 160)
        kitchen_heat = hour in (7, 12, 19)  # khana banane ka time
        if kitchen_heat:
            gas += random.uniform(150, 350)
        door_open = hour in (6, 17) and minute == 0
        fan_on = temp > 30 or hour >= 22  # raat ko bhool kar fan on

        # --- Demo events ---
        if hour == 7 and minute == 30:
            gas = 1450  # gas leak spike
        if 13 <= hour < 16:
            movement = False  # lambi inactivity
        if hour == 15:
            temp = 41.5  # heat risk
        readings.append(Reading(hour, minute, movement, round(gas, 0), round(temp, 1),
                                round(humidity, 0), round(light, 0), door_open, fan_on, kitchen_heat))
    return readings

# ---------------- AI logic: routine learning + risk fusion ----------------

@dataclass
class RoutineModel:
    """Seekha hua routine: kis ghante me aam taur par movement hota hai."""
    active_hours: set = field(default_factory=lambda: set(range(6, 22)))
    wake_hour: int = 6
    sleep_hour: int = 22

    def expected_active(self, hour):
        return hour in self.active_hours

def risk_score(r: Reading, routine: RoutineModel, inactive_minutes: int):
    """Multi-sensor fusion se 0-100 risk score + wajah (reasons)."""
    score, reasons = 0, []
    # 1) Gas risk
    if r.gas_ppm > 1000:
        score += 45; reasons.append("Kitchen gas bahut zyada - leak ho sakta hai")
    elif r.gas_ppm > 600:
        score += 25; reasons.append("Kitchen gas normal se zyada")
    # 2) Heat risk
    if r.temp_c >= 40:
        score += 25; reasons.append("Room temperature khatarnak zyada (heat risk)")
    elif r.temp_c >= 36:
        score += 12; reasons.append("Room bahut garam hai")
    # 3) Inactivity vs routine
    if routine.expected_active(r.hour) and inactive_minutes >= 120:
        score += 35; reasons.append(f"{inactive_minutes} minute se koi harkat nahi, routine ke khilaf")
    elif routine.expected_active(r.hour) and inactive_minutes >= 60:
        score += 18; reasons.append(f"{inactive_minutes} minute se koi harkat nahi")
    # 4) Kitchen heat bina movement ke (chulha on, koi paas nahi)
    if r.kitchen_heat and not r.movement and r.gas_ppm > 400:
        score += 15; reasons.append("Kitchen garam hai par paas koi nahi")
    # 5) Raat ko door open
    if r.door_open and (r.hour >= 23 or r.hour < 5):
        score += 20; reasons.append("Raat ko darwaza khula")
    return min(score, 100), reasons

def predict_next_hour(readings, idx):
    """Simple prediction: temperature trend se agle ghante ka andaza."""
    if idx < 2:
        return None
    trend = readings[idx].temp_c - readings[idx - 2].temp_c
    return round(min(readings[idx].temp_c + max(-3, min(trend, 3)), 45), 1)

def alert_level(score):
    if score >= 70: return "CRITICAL"
    if score >= 45: return "HIGH"
    if score >= 25: return "MEDIUM"
    return "SAFE"

def saving_estimate(readings):
    """Khaali room me fan/light waste se saving estimate (Rs/month)."""
    waste_slots = sum(1 for r in readings if r.fan_on and not r.movement and r.hour >= 22)
    # 75W fan, 30 min slot, Rs 7/unit
    kwh_day = waste_slots * 0.5 * 0.075
    return waste_slots, round(kwh_day * 30, 2), round(kwh_day * 30 * 7, 0)

# ---------------- Main run ----------------

def main():
    routine = RoutineModel()
    readings = simulate_day()
    print("=" * 72)
    print("GharRakshak AI | No-Camera Elder Safety | SIMULATED sensor data")
    print("=" * 72)
    inactive = 0
    alerts = []
    rows = []
    for i, r in enumerate(readings):
        inactive = 0 if r.movement else inactive + 30
        score, reasons = risk_score(r, routine, inactive)
        level = alert_level(score)
        pred = predict_next_hour(readings, i)
        rows.append([f"{r.hour:02d}:{r.minute:02d}", r.movement, r.gas_ppm, r.temp_c,
                     r.humidity, inactive, score, level])
        if level in ("HIGH", "CRITICAL", "MEDIUM"):
            alerts.append((f"{r.hour:02d}:{r.minute:02d}", level, score, reasons, pred))
    for time, level, score, reasons, pred in alerts:
        print(f"\n[{time}] {level}  Risk Score: {score}/100")
        for reason in reasons:
            print(f"   -> {reason}")
        if pred:
            print(f"   -> Prediction: agle ghante temperature lagbhag {pred} C ho sakta hai")
        if level == "CRITICAL":
            print("   -> ACTION: Family ko turant alert bhejo (future: phone call/WhatsApp)")
    waste, kwh, rupees = saving_estimate(readings)
    print("\n" + "-" * 72)
    print(f"Summary: {len(alerts)} alert slots | Critical: {sum(1 for a in alerts if a[1]=='CRITICAL')}")
    print(f"Energy waste: raat ko khaali room me fan {waste} slots on raha")
    print(f"Saving estimate: ~{kwh} kWh/month = lagbhag Rs {rupees:.0f}/month")
    print("Note: Ye simulated prototype hai, real hardware roadmap README me hai.")
    with open("safety_report.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["time", "movement_simulated", "gas_ppm_simulated", "temp_c_simulated",
                    "humidity_simulated", "inactive_minutes", "risk_score", "alert_level"])
        w.writerows(rows)
    print("Report saved: safety_report.csv")

if __name__ == "__main__":
    main()
