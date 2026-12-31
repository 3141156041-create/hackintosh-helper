import sys, unittest
sys.path.insert(0,"src")
from hackintosh_helper.rules import check_cpu,check_gpu,check_wifi,suggest
from hackintosh_helper.cli import config_skeleton,render

class T(unittest.TestCase):
    def test_intel10_good(self): self.assertEqual(check_cpu("Intel Core i5-10400").level,"good")
    def test_intel13_fixable(self): self.assertEqual(check_cpu("Intel Core i7-13700H").level,"fixable")
    def test_ryzen_fixable(self): self.assertEqual(check_cpu("AMD Ryzen 5 5600").level,"fixable")
    def test_rx580_good(self): self.assertEqual(check_gpu("AMD Radeon RX 580").level,"good")
    def test_rtx_blocked(self): self.assertEqual(check_gpu("NVIDIA GeForce RTX 4060").level,"blocked")
    def test_rx7900_blocked(self): self.assertEqual(check_gpu("AMD Radeon RX 7900 XTX").level,"blocked")
    def test_uhd630_good(self): self.assertEqual(check_gpu("Intel UHD Graphics 630").level,"good")
    def test_ax200_fixable(self): self.assertEqual(check_wifi("Intel Wi-Fi 6 AX200").level,"fixable")
    def test_realtek_wifi_blocked(self): self.assertEqual(check_wifi("Realtek RTL8821CE").level,"blocked")
    def test_suggest_good_build(self):
        r=suggest("Intel Core i5-10400","AMD Radeon RX 580","Intel AX200")
        self.assertEqual(r["overall"][0],"fixable"); self.assertIn("Lilu",r["kexts"]); self.assertTrue(r["smbios"])
    def test_blocked_build(self):
        r=suggest("Intel Core i7-13700H","NVIDIA RTX 4060","Intel AX211")
        self.assertEqual(r["overall"][0],"blocked")
    def test_config_skeleton(self):
        c=config_skeleton(suggest("Intel Core i5-10400","AMD RX 580","Intel AX200"))
        self.assertIn("Kernel",c); self.assertIn("GenSMBIOS",c["PlatformInfo"]["Generic"]["SystemSerialNumber"])
    def test_render_chinese(self):
        r=suggest("Intel Core i5-10400","AMD RX 580","Intel AX200")
        self.assertIn("适配报告",render({},r))
if __name__=="__main__": unittest.main()

from hackintosh_helper.installer import recommend_macos,download_command,usb_plan
class T2(unittest.TestCase):
    def test_recommend_sonoma(self): self.assertIn("Sonoma",recommend_macos("Intel Core i5-10400","AMD RX 580")["version"])
    def test_recommend_nvidia(self): self.assertIn("High Sierra",recommend_macos("Intel Core i5-10400","GTX 1060")["version"])
    def test_recommend_broadcom(self): self.assertIn("Ventura",recommend_macos("Intel Core i5-10400","AMD RX 580","BCM94360")["version"])
    def test_download_cmd_official_board(self):
        c=download_command("iMac20,1"); self.assertIn("macrecovery.py",c[1]); self.assertIn("-b",c)
    def test_usb_plan_windows(self): self.assertTrue(any("EFI" in s for s in usb_plan("Windows")))
