# Industrial Automation & Electrical Engineering Calculators

Open-source Python engineering utilities for **PLC/SCADA engineers, electrical panel builders (IEC 61439), and industrial maintenance teams**, maintained by **[GKM Elektrik & Mühendislik](https://muhendislik.gkmelektrik.com/)** (Sakarya / Turkey).

## Included Utilities (`calculators.py`)

| Function | Engineering Use Case | Technical Guide |
|---|---|---|
| `three_phase_motor_current()` | 3-phase AC motor nominal current (`I_n`) for breaker & cable sizing | [IEC 61439 Elektrik Panosu İmalatı](https://muhendislik.gkmelektrik.com/rehber/elektrik-panosu-imalati-iec-61439-adp-mcc-tip-testli-pano/) |
| `reactive_compensation_kvar()` | Capacitor bank kVAr sizing (`cos φ` correction) | [Sakarya Elektrikçi & Bakım Hizmetleri](https://muhendislik.gkmelektrik.com/rehber/elektrikci-makine-bakimci-sakarya-adapazari-geyve-kocaeli/) |
| `cold_storage_cooling_load_kw()` | Preliminary cold room cooling load estimation for PLC/SCADA sizing | [Soğuk Hava Deposu PLC & SCADA Otomasyonu](https://muhendislik.gkmelektrik.com/rehber/soguk-hava-deposu-merkezi-plc-ve-scada-sicaklik-takip-otomasyonu/) |
| `modbus_rtu_crc16()` | Standard Modbus RTU CRC-16 checksum generator (`0xA001` poly) | [SCADA Sistemleri & Endüstriyel IoT İzleme](https://muhendislik.gkmelektrik.com/rehber/scada-sistemleri-turkiye-geneli-endustriyel-iot-izleme/) |

## Quick Start

```bash
python calculators.py
python -m unittest test_calculators.py
```

## Related Engineering Resources (Turkish)

- **[GKM Elektrik & Mühendislik Ana Portal](https://muhendislik.gkmelektrik.com/)**
- **[Makine Otomasyonu, Servo & HMI Çözümleri](https://muhendislik.gkmelektrik.com/rehber/makine-otomasyonu-ozel-makine-servo-hmi-yazilim-cozumleri/)**
- **[SCADA Sistemleri & Endüstriyel IoT İzleme](https://muhendislik.gkmelektrik.com/rehber/scada-sistemleri-turkiye-geneli-endustriyel-iot-izleme/)**
- **[Elektrik Panosu İmalatı (IEC 61439 / ADP / MCC)](https://muhendislik.gkmelektrik.com/rehber/elektrik-panosu-imalati-iec-61439-adp-mcc-tip-testli-pano/)**
- **[Soğuk Hava Deposu Merkezi PLC & SCADA Otomasyonu](https://muhendislik.gkmelektrik.com/rehber/soguk-hava-deposu-merkezi-plc-ve-scada-sicaklik-takip-otomasyonu/)**
- **[GKM Elektrik Resmi Web Sitesi](https://gkmelektrik.com/)**
