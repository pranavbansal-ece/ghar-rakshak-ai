# Research — Why This Project, Why Now

## Chosen problem (one line)
**Ghar me akele rehne wale buzurg (elderly) ki safety — bina camera, bina wearable band ke.**
Camera se privacy khatm hoti hai, band pehenna buzurg bhool jaate hain. Isliye ye system
room ke sensors se samajhta hai: harkat (movement) hai ya nahi, kitchen me gas/heat risk
hai ya nahi, aur roz ke routine se kuch alag ho raha hai ya nahi.

## Who needs it
- Akele ya sirf pati-patni ke saath rehne wale buzurg
- Unke bacche jo dusre sheher/desh me kaam karte hain
- Chhote sheher/gaon ke ghar jahan hospital door hai
- Hostel/PG me akele rehne wale students ke liye bhi same idea kaam karega (future version)

## Demand evidence (sources found in research)
- India me 60+ umar ke log 2022 me 10.5% the, 2050 tak 20.8% ho jayenge; 60+ population
  2022–2050 me lagbhag 134% badhegi (UNFPA India Ageing Report 2023, cited in sources below).
- Lagbhag har 5 me se 1 buzurg akele ya sirf spouse ke saath rehta hai.
- Girne (fall) ke baad sabse bada khatra "long lie" hai — ghanton farsh par pade rehna.
  Ek BMJ cohort me 90+ umar ke girne walon me 80% khud uth nahi paye; 82% falls akele hote
  hue hue, aur alarm button hone ke baad bhi 80% cases me button use hi nahi hua —
  matlab **button wala solution asal moment me fail hota hai**.
- India me LPG kitchen accidents bhi bade hain: NCRB 2024 ke hisaab se cooking gas/stove
  burst se 1,355 fires aur 1,389 deaths; 33.13 crore domestic LPG connections hain.
  Matlab kitchen risk ko elder safety ke saath jodna real demand hai.
- Paani tank overflow (50–150 litre per event) aur kirana cold-storage spoilage bhi real
  problems hain, lekin unke liye market me ready products pehle se bahut hain.
  Elder safety + kitchen + heat ka **combined, no-camera, no-wearable** system abhi bhi
  underserved hai — yahi gap ye project bharta hai.

### Sources
- https://dekryptlabs.com/blog/fall-detection-elderly-long-lie
- https://noblink.ai/guides/elderly-falls-india-statistics
- https://www.fettlecare.com/blog/fettle-blog-1/elderly-safety-statistics-india-7
- https://howtosurvive.in/%f0%9f%91%a9%f0%9f%8d%b3-kitchen-gas-leak-accidents-prevention-statistics-2019-2025/
- https://factly.in/data-maharashtra-up-tamil-nadu-bihar-and-rajasthan-account-for-half-of-lpg-accidents-in-last-few-years/
- https://www.aquabrim.com/blogs/how-much-water-is-wasted-by-overflowing-tanks/
- https://shelflifepro.in/blog/dairy-cold-chain-indian-summer-spoilage-prevention/

## Existing solutions and their gaps
| Solution | Gap |
|---|---|
| SOS button / pendant | Girne ke baad buzurg button daba hi nahi paata (upar evidence) |
| Camera CCTV | Privacy khatm, bathroom/bedroom me nahi lag sakta, internet chahiye |
| Smart watch / band | Charge karna, pehenna bhool jaate hain; mehenga |
| Sirf gas detector | Sirf ek risk dekhta hai, routine/inactivity nahi samajhta |
| Sirf fall detector | Kitchen gas, heat stroke, paani/garmi risk nahi dekhta |
| Foreign elder-care systems | Mehenga, India ke ghar/power-cut/LPG ke hisaab se design nahi |

## Why this project is unique
1. **No camera, no wearable** — privacy safe, pehenne/charge karne ki tension nahi.
2. **Multi-risk fusion** — movement + kitchen gas + temperature + routine, sab milkar ek
   **Risk Score (0–100)** banate hain, sirf ek sensor ka alarm nahi.
3. **Routine learning** — system seekhta hai buzurg roz kab uthte hain, kab kitchen jaate
   hain; routine se bada deviation hi asli warning hai.
4. **Time-to-help focus** — goal fall detect karna nahi, madad ka time ghanton se
   minutes me lana hai.
5. **India-first design** — LPG kitchen, garmi/heat, power cut, kam budget, Hindi alert
   message family ke phone par (future), buzurg ko kuch operate nahi karna.
6. **Energy/cost saving bhi** — khaali room me fan/light, kitchen me bina wajah gas/heat
   chalne par saving estimate, taaki system sirf safety nahi, paisa bhi bachaye.

## Honest label
Ye abhi **simulated prototype** hai — sensor data code se banaya gaya hai, real hardware
abhi nahi laga. Real version ka roadmap README me hai (ESP32 + PIR + MQ-2/MQ-6 + DHT22).
Koi fake claim nahi: ye medical device nahi hai, ye student learning project hai.
