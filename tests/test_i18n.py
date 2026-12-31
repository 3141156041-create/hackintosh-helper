import contextlib, io, json, plistlib, sys, tempfile, unittest
from pathlib import Path

sys.path.insert(0, "src")
from hackintosh_helper.cli import config_skeleton, main, render
from hackintosh_helper.i18n import (DATA, LANGS, STRINGS, detect_lang,
                                    normalize_lang, t, td)
from hackintosh_helper.installer import recommend_macos, usb_plan
from hackintosh_helper.rules import suggest

CPU, GPU, WIFI = "Intel Core i5-10400", "AMD RX 580", "Intel AX200"


def sample_result():
    r = suggest(CPU, GPU, WIFI)
    r["macos"] = recommend_macos(CPU, GPU, WIFI)
    return r


class TestNormalizeDetect(unittest.TestCase):
    def test_langs(self):
        self.assertEqual(LANGS, ("zh-CN", "en", "ja", "ko", "es",
                                 "fr", "de", "pt", "ru", "ar"))

    def test_normalize_posix_and_region(self):
        self.assertEqual(normalize_lang("en_US.UTF-8"), "en")
        self.assertEqual(normalize_lang("zh_CN.UTF-8"), "zh-CN")
        self.assertEqual(normalize_lang("ja-JP"), "ja")
        self.assertEqual(normalize_lang("pt_BR.UTF-8"), "pt")
        self.assertEqual(normalize_lang("ar_EG"), "ar")
        self.assertEqual(normalize_lang("ES-es"), "es")

    def test_normalize_aliases(self):
        for alias, lang in [("zh", "zh-CN"), ("cn", "zh-CN"),
                            ("english", "en"), ("jp", "ja"),
                            ("korean", "ko"), ("espanol", "es"),
                            ("français", "fr"), ("deutsch", "de"),
                            ("português", "pt"), ("russian", "ru"),
                            ("arabic", "ar")]:
            self.assertEqual(normalize_lang(alias), lang, alias)

    def test_normalize_unknown_default(self):
        self.assertEqual(normalize_lang("xx-YY"), "zh-CN")
        self.assertEqual(normalize_lang(""), "zh-CN")
        self.assertEqual(normalize_lang(None), "zh-CN")
        self.assertIsNone(normalize_lang("xx", default=None))

    def test_detect_lang(self):
        self.assertEqual(detect_lang({}), "zh-CN")
        self.assertEqual(detect_lang({"LANG": "fr_FR.UTF-8"}), "fr")
        self.assertEqual(detect_lang({"LC_ALL": "de_DE.UTF-8",
                                      "LANG": "fr_FR.UTF-8"}), "de")
        self.assertEqual(detect_lang({"HACKINTOSH_HELPER_LANG": "ko",
                                      "LC_ALL": "de_DE.UTF-8"}), "ko")
        self.assertEqual(detect_lang({"LANG": "C"}), "zh-CN")
        self.assertEqual(detect_lang({"LANG": "xx_YY.UTF-8"}), "zh-CN")


class TestTables(unittest.TestCase):
    def test_string_table_complete(self):
        for key, row in STRINGS.items():
            self.assertEqual(len(row), len(LANGS), key)
            self.assertTrue(all(row), key)

    def test_data_table_complete(self):
        for key, row in DATA.items():
            self.assertEqual(len(row), len(LANGS) - 1, key)
            self.assertTrue(all(row), key)

    def test_t_fallback(self):
        self.assertEqual(t("no_such_key", "en"), "no_such_key")
        self.assertEqual(t("conclusion", "xx"), t("conclusion", "zh-CN"))

    def test_td_unmapped_and_zh(self):
        self.assertEqual(td("能装，但有几处要打补丁/注意", "zh-CN"),
                         "能装，但有几处要打补丁/注意")
        self.assertEqual(td("some new string", "en"), "some new string")

    def test_usb_and_download_steps_localised(self):
        for lang in LANGS[1:]:
            for osname in ("Darwin", "Windows", "Linux"):
                for step in usb_plan(osname):
                    self.assertNotEqual(td(step, lang), step, (lang, step))


class TestRender(unittest.TestCase):
    def test_render_all_languages(self):
        r = sample_result()
        zh_title = t("report_title", "zh-CN")
        for lang in LANGS:
            report = render({}, r, lang)
            self.assertTrue(report.strip(), lang)
            self.assertIn(t("report_title", lang), report, lang)
            self.assertIn(t("conclusion", lang), report, lang)
            self.assertIn(t("next_title", lang), report, lang)
            if lang != "zh-CN":
                self.assertNotIn(zh_title, report, lang)
                # overall sentence + verdict detail + macOS why localised
                self.assertNotIn(r["overall"][1], report, lang)
                self.assertNotIn(r["verdicts"][0].detail, report, lang)
                self.assertNotIn(r["macos"]["why"], report, lang)

    def test_render_default_is_chinese(self):
        self.assertIn("适配报告", render({}, sample_result()))

    def test_config_skeleton_localised(self):
        r = sample_result()
        zh = config_skeleton(r)
        self.assertIn("_说明", zh)
        en = config_skeleton(r, "en")
        self.assertIn("_note", en)
        self.assertIn("GenSMBIOS",
                      en["PlatformInfo"]["Generic"]["SystemSerialNumber"])
        self.assertNotIn("用GenSMBIOS生成",
                         en["PlatformInfo"]["Generic"]["SystemSerialNumber"])


class TestMain(unittest.TestCase):
    def run_main(self, lang):
        tmp = tempfile.mkdtemp()
        out = Path(tmp) / "report"
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = main(["--lang", lang, "--cpu", CPU, "--gpu", GPU,
                         "--wifi", WIFI, "--out", str(out)])
        return code, out, buf.getvalue()

    def test_main_en(self):
        code, out, stdout = self.run_main("en")
        self.assertEqual(code, 0)
        self.assertIn("Hackintosh Compatibility Report", stdout)
        self.assertIn("Generated:", stdout)
        for name in ("适配报告.md", "report.en.md", "config.plist",
                     "result.json"):
            self.assertTrue((out / name).is_file(), name)
        report = (out / "report.en.md").read_text(encoding="utf-8")
        self.assertIn("Hackintosh Compatibility Report", report)
        self.assertNotIn("黑苹果适配报告", report)
        self.assertEqual(report,
                         (out / "适配报告.md").read_text(encoding="utf-8"))
        data = json.loads((out / "result.json").read_text(encoding="utf-8"))
        self.assertEqual(data["lang"], "en")
        with open(out / "config.plist", "rb") as f:
            self.assertIn("_note", plistlib.load(f))

    def test_main_lang_alias(self):
        code, out, stdout = self.run_main("ja_JP.UTF-8")
        self.assertEqual(code, 0)
        self.assertTrue((out / "report.ja.md").is_file())
        self.assertIn(t("report_title", "ja"), stdout)


if __name__ == "__main__":
    unittest.main()
