import json
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from hackintosh_helper import detect as det
from hackintosh_helper.rules import suggest

WIN_JSON = json.dumps({
    "cpu": "AMD Ryzen 9 7945HX with Radeon Graphics",
    "gpu": ["AMD Radeon(TM) Graphics",
            "NVIDIA GeForce RTX 4070 Laptop GPU",
            "Microsoft Basic Display Adapter"],
    "net": ["Realtek Gaming 2.5GbE Family Controller",
            "MediaTek Wi-Fi 6E MT7922"],
    "audio": ["Realtek High Definition Audio"],
    "board": "LENOVO 82WM", "ram": 40, "model": "LENOVO 82WM",
    "chassis": [10], "pc_type": 2})


class TestWindowsParse(unittest.TestCase):
    def test_full_payload(self):
        hw = det._parse_windows_json(WIN_JSON)
        self.assertIn("Ryzen 9 7945HX", hw["cpu"])
        self.assertIn("RTX 4070", hw["gpu"])
        self.assertNotIn("Basic Display", hw["gpu"])  # virtual filtered
        self.assertEqual(hw["wifi"], "MediaTek Wi-Fi 6E MT7922")
        self.assertIn("2.5GbE", hw["ethernet"])
        self.assertEqual(hw["ram_gb"], 40)
        self.assertTrue(hw["laptop"])  # chassis 10 = notebook

    def test_garbage_and_empty(self):
        for text in ("", "not json", "{}", "[]"):
            hw = det._parse_windows_json(text)
            self.assertEqual(hw["cpu"], "")
            self.assertFalse(hw["laptop"])

    def test_desktop_chassis(self):
        hw = det._parse_windows_json(json.dumps(
            {"cpu": "Intel Core i7-10700K", "chassis": [3], "pc_type": 1}))
        self.assertFalse(hw["laptop"])

    def test_single_values_not_lists(self):
        hw = det._parse_windows_json(json.dumps(
            {"cpu": "Intel Core i5-10400", "gpu": "Intel UHD Graphics 630",
             "net": "Intel Wi-Fi 6 AX200", "chassis": 9}))
        self.assertIn("UHD", hw["gpu"])
        self.assertIn("AX200", hw["wifi"])
        self.assertTrue(hw["laptop"])

    def test_registry_fallback_when_powershell_fails(self):
        with mock.patch.object(det, "_run", return_value=""), \
             mock.patch.object(det, "_win_registry_cpu",
                               return_value="Intel Core i7-10700K"):
            hw = det._detect_windows()
        self.assertEqual(hw["cpu"], "Intel Core i7-10700K")

    def test_run_never_raises_and_decodes_gbk_garbage(self):
        fake = mock.Mock(stdout="显卡".encode("gbk"))
        with mock.patch.object(det.subprocess, "run", return_value=fake):
            self.assertIsInstance(det._run("whatever"), str)
        with mock.patch.object(det.subprocess, "run",
                               side_effect=OSError("no powershell")):
            self.assertEqual(det._run("whatever"), "")


class TestDetectShape(unittest.TestCase):
    def test_detect_always_full_dict(self):
        hw = det.detect()
        for key in ("os", "cpu", "gpu", "wifi", "ethernet", "audio",
                    "motherboard", "ram_gb", "model", "laptop", "detected"):
            self.assertIn(key, hw)
        self.assertEqual(hw["detected"], bool(hw["cpu"] or hw["gpu"]))

    def test_clean_name(self):
        self.assertEqual(
            det.clean_name("Intel(R) Core(TM) i7-10700K CPU @ 3.80GHz"),
            "Intel Core i7-10700K")

    def test_rules_for_detected_laptop(self):
        hw = det._parse_windows_json(WIN_JSON)
        r = suggest(hw["cpu"], hw["gpu"], hw["wifi"], hw["laptop"])
        levels = {v.component: v.level for v in r["verdicts"]}
        self.assertEqual(levels["GPU"], "blocked")   # RTX 4070
        self.assertEqual(levels["网卡"], "blocked")  # MediaTek
        self.assertEqual(r["smbios"], "MacBookPro16,1")


if __name__ == "__main__":
    unittest.main()
