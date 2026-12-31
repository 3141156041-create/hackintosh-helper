import json
import sys
import threading
import unittest
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from hackintosh_helper import webui
from hackintosh_helper.app_html import UI
from hackintosh_helper.i18n import LANGS


class TestPage(unittest.TestCase):
    def test_ten_langs_same_keys(self):
        self.assertEqual(sorted(UI), sorted(LANGS))
        base = set(UI["zh-CN"])
        for lang in LANGS:
            self.assertEqual(set(UI[lang]), base, lang)
            for key, text in UI[lang].items():
                self.assertTrue(text.strip(), f"{lang}:{key}")

    def test_clean_minimal_no_flashy(self):
        html = webui.render_html()
        for token in ("prefers-color-scheme", "#f5f5f7", "doCheck",
                      "/api/check", "/api/download", "nav_check"):
            self.assertIn(token, html)
        for banned in ("linear-gradient", "backdrop-filter", "App Store",
                       "苹果商店", "Mac App"):
            self.assertNotIn(banned, html)

    def test_icon_embedded(self):
        self.assertIn("#64748b", webui.render_html())


class TestApi(unittest.TestCase):
    def test_check_good_hardware(self):
        data = webui.check_payload("Intel Core i7-10700K",
                                   "AMD Radeon RX 6600", "Intel AX200",
                                   False, "zh-CN")
        self.assertIn(data["overall_level"], ("good", "fixable"))
        self.assertEqual(len(data["verdicts"]), 3)
        self.assertTrue(data["kexts"] and data["report"] and data["usb"])

    def test_check_blocked_gpu(self):
        data = webui.check_payload("Intel Core i7-10700K",
                                   "NVIDIA GeForce RTX 4070", "", False, "en")
        self.assertEqual(data["overall_level"], "blocked")

    def test_page_auto_detects_on_load(self):
        html = webui.render_html()
        for token in ("doDetect", "/api/detect", "/api/efi", "/api/drives",
                      "wiz_steps", "detectState"):
            self.assertIn(token, html)

    def test_detect_and_efi_endpoints(self):
        srv = webui.make_server()
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        try:
            base = f"http://127.0.0.1:{srv.server_address[1]}"
            with urllib.request.urlopen(base + "/api/detect", timeout=30) as r:
                d = json.loads(r.read().decode("utf-8"))
            self.assertIn("detected", d)
            self.assertIn("laptop", d)
            with urllib.request.urlopen(base + "/api/drives", timeout=30) as r:
                self.assertIn("drives", json.loads(r.read().decode("utf-8")))
            req = urllib.request.Request(
                base + "/api/efi",
                data=json.dumps({"cpu": "Intel Core i7-10700K",
                                 "gpu": "AMD Radeon RX 6600",
                                 "wifi": "Intel AX200"}).encode(),
                headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=15) as r:
                efi = json.loads(r.read().decode("utf-8"))
            self.assertIn("<plist", efi["config"])
            self.assertTrue(efi["kexts"])
        finally:
            srv.shutdown(); srv.server_close()

    def test_server_roundtrip(self):
        srv = webui.make_server()
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        try:
            base = f"http://127.0.0.1:{srv.server_address[1]}"
            with urllib.request.urlopen(base + "/", timeout=10) as r:
                self.assertEqual(r.status, 200)
            req = urllib.request.Request(
                base + "/api/check",
                data=json.dumps({"cpu": "AMD Ryzen 7 5800X",
                                 "gpu": "AMD Radeon RX 6800",
                                 "wifi": "", "lang": "en"}).encode(),
                headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=15) as r:
                data = json.loads(r.read().decode("utf-8"))
            self.assertIn(data["overall_level"],
                          ("good", "fixable", "blocked", "unknown"))
        finally:
            srv.shutdown()
            srv.server_close()


if __name__ == "__main__":
    unittest.main()
