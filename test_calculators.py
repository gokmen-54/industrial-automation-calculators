import unittest

from calculators import (
    cold_storage_cooling_load_kw,
    modbus_rtu_crc16,
    reactive_compensation_kvar,
    three_phase_motor_current,
)


class TestCalculators(unittest.TestCase):
    def test_three_phase_motor_current(self) -> None:
        amps = three_phase_motor_current(15.0, 400.0, 0.85, 0.90)
        self.assertAlmostEqual(amps, 28.30, places=2)

    def test_reactive_compensation_kvar(self) -> None:
        kvar = reactive_compensation_kvar(100.0, 0.78, 0.98)
        self.assertAlmostEqual(kvar, 59.92, places=2)
        self.assertEqual(reactive_compensation_kvar(100.0, 0.99, 0.98), 0.0)

    def test_cold_storage_cooling_load(self) -> None:
        res = cold_storage_cooling_load_kw(120.0, 35.0, -18.0, 1000.0)
        self.assertGreater(res["total_estimated_kw"], 0.0)

    def test_modbus_rtu_crc16(self) -> None:
        # Standard Modbus RTU test frame: 01 03 00 00 00 02 -> CRC C4 0B
        crc = modbus_rtu_crc16(bytes.fromhex("01 03 00 00 00 02"))
        self.assertEqual(crc.hex().upper(), "C40B")


if __name__ == "__main__":
    unittest.main()
