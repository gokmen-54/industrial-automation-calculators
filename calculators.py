"""Open-source industrial electrical & automation engineering calculators.

Maintained by GKM Elektrik & Muhendislik (https://muhendislik.gkmelektrik.com/).
"""

from __future__ import annotations

import math
from typing import Dict


def three_phase_motor_current(
    power_kw: float,
    voltage_v: float = 400.0,
    power_factor: float = 0.85,
    efficiency: float = 0.90,
) -> float:
    """Calculate nominal line current (A) for a 3-phase AC induction motor."""
    if power_kw <= 0 or voltage_v <= 0 or not (0 < power_factor <= 1.0) or not (0 < efficiency <= 1.0):
        raise ValueError("Motor parameters must be positive and factors within (0, 1].")
    watts = power_kw * 1000.0
    return round(watts / (math.sqrt(3.0) * voltage_v * power_factor * efficiency), 2)


def reactive_compensation_kvar(
    active_power_kw: float,
    current_cos_phi: float,
    target_cos_phi: float = 0.98,
) -> float:
    """Calculate required capacitor bank reactive power (kVAr) to improve cos(phi)."""
    if active_power_kw <= 0:
        raise ValueError("Active power must be positive.")
    if not (0 < current_cos_phi < 1.0) or not (0 < target_cos_phi <= 1.0):
        raise ValueError("Power factor values must be within (0, 1].")
    if target_cos_phi <= current_cos_phi:
        return 0.0
    tan_1 = math.tan(math.acos(current_cos_phi))
    tan_2 = math.tan(math.acos(target_cos_phi))
    return round(active_power_kw * (tan_1 - tan_2), 2)


def cold_storage_cooling_load_kw(
    volume_m3: float,
    ambient_temp_c: float = 35.0,
    target_temp_c: float = -18.0,
    daily_product_kg: float = 1000.0,
    specific_heat_kj_kg_c: float = 3.2,
) -> Dict[str, float]:
    """Estimate preliminary cold room cooling capacity (kW) for PLC/SCADA sizing."""
    if volume_m3 <= 0 or daily_product_kg < 0:
        raise ValueError("Volume must be positive and daily product mass non-negative.")
    delta_t = max(0.0, ambient_temp_c - target_temp_c)
    transmission_kw = (volume_m3 ** (2.0 / 3.0)) * 6.0 * 0.25 * delta_t / 1000.0
    product_kw = (daily_product_kg * specific_heat_kj_kg_c * delta_t) / (24.0 * 3600.0)
    infiltration_safety_kw = (transmission_kw + product_kw) * 0.25
    total_kw = round(transmission_kw + product_kw + infiltration_safety_kw, 2)
    return {
        "transmission_kw": round(transmission_kw, 2),
        "product_load_kw": round(product_kw, 2),
        "safety_and_infiltration_kw": round(infiltration_safety_kw, 2),
        "total_estimated_kw": total_kw,
    }


def modbus_rtu_crc16(frame: bytes) -> bytes:
    """Compute standard Modbus RTU CRC-16 (little-endian 2-byte suffix)."""
    if not frame:
        raise ValueError("Modbus frame cannot be empty.")
    crc = 0xFFFF
    for byte in frame:
        crc ^= byte
        for _ in range(8):
            if crc & 0x0001:
                crc = (crc >> 1) ^ 0xA001
            else:
                crc >>= 1
    return crc.to_bytes(2, byteorder="little")


if __name__ == "__main__":
    print("15 kW 400V Motor Current (A):", three_phase_motor_current(15.0))
    print("100 kW Compensation 0.78 -> 0.98 (kVAr):", reactive_compensation_kvar(100.0, 0.78, 0.98))
    print("120 m3 Cold Storage (-18C) Load:", cold_storage_cooling_load_kw(120.0))
    sample = bytes.fromhex("01 03 00 00 00 02")
    print("Modbus RTU CRC16 for 01 03 00 00 00 02:", modbus_rtu_crc16(sample).hex().upper())
