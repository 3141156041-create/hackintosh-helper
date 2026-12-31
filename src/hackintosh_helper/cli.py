# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-16c65321-7ab0fb80
"""向导CLI: 检测→判断→生成EFI配置建议 (10 languages, zh-CN default)."""
import argparse, json, plistlib, platform, re, sys
from pathlib import Path
from .detect import detect
from .rules import suggest
from .installer import recommend_macos, download_recovery, usb_plan
from .i18n import detect_lang, normalize_lang, t, td

ICON = {"good": "✅", "fixable": "⚠️", "blocked": "❌", "unknown": "❓"}


def render(hw, result, lang="zh-CN"):
    lang = normalize_lang(lang)
    macos = result.get("macos", {})
    lines = [f"# {t('report_title', lang)}", "", t("warning", lang), "",
             f"## {t('conclusion', lang)} {ICON[result['overall'][0]]} "
             f"{td(result['overall'][1], lang)}", ""]
    for v in result["verdicts"]:
        lines.append(f"- {ICON[v.level]} **{td(v.component, lang)}** "
                     f"{td(v.name, lang)}{t('colon', lang)}{td(v.detail, lang)}")
        for n in v.notes:
            lines.append(f"  - {td(n, lang)}")
    lines += ["", t("macos_best", lang, version=macos.get("version", ""),
                    why=td(macos.get("why", ""), lang)), "",
              t("smbios", lang, smbios=result["smbios"]), "",
              f"## {t('kexts_title', lang)}"] + \
             [f"{i + 1}. {td(k, lang)}" for i, k in enumerate(result["kexts"])]
    lines += ["", f"## {t('acpi_title', lang)}"] + \
             [f"- {td(a, lang)}" for a in result["acpi"]]
    lines += ["", f"## {t('boot_args_title', lang)}",
              "`" + result["boot_args"] + "`" + t("boot_args_note", lang), "",
              f"## {t('bios_title', lang)}"] + \
             [f"- {td(b, lang)}" for b in result["bios"]]
    lines += ["", f"## {t('next_title', lang)}"] + \
             [f"{i}. {t(f'next_{i}', lang)}" for i in range(1, 5)]
    return "\n".join(lines)


def config_skeleton(result, lang="zh-CN"):
    lang = normalize_lang(lang)
    gen = t("gensmbios", lang)
    return {"ACPI": {"Add": [{"Path": a + ".aml", "Enabled": True}
                             for a in result["acpi"]]},
            "Kernel": {"Add": [{"BundlePath": k + ".kext", "Enabled": True}
                               for k in result["kexts"] if "(" not in k]},
            "Misc": {"Boot": {"ShowPicker": True, "Timeout": 5}},
            "NVRAM": {"Add": {"7C436110-AB2A-4BBB-A880-FE41995C9F82":
                              {"boot-args": result["boot_args"]}}},
            "PlatformInfo": {"Generic": {"SystemProductName": result["smbios"],
                                         "SystemSerialNumber": gen,
                                         "MLB": gen, "SystemUUID": gen}},
            t("config_note_key", lang): t("config_note", lang)}


class _Parser(argparse.ArgumentParser):
    """ArgumentParser with localised usage:/options: headings."""

    def __init__(self, *args, lang="zh-CN", **kwargs):
        self._lang = lang
        super().__init__(*args, **kwargs)

    def format_help(self):
        text = super().format_help()
        text = re.sub(r"^usage:", t("usage", self._lang), text, flags=re.M)
        return re.sub(r"^options:", t("options", self._lang), text, flags=re.M)


def _preparse_lang(argv):
    """Find --lang before argparse so --help itself is localised."""
    args = sys.argv[1:] if argv is None else list(argv)
    for i, arg in enumerate(args):
        if arg == "--lang" and i + 1 < len(args):
            return normalize_lang(args[i + 1], default=None) or detect_lang()
        if arg.startswith("--lang="):
            return normalize_lang(arg.split("=", 1)[1], default=None) or detect_lang()
    return detect_lang()


def main(argv=None):
    lang = _preparse_lang(argv)
    p = _Parser(prog="hackintosh-helper", add_help=False, lang=lang,
                                description=t("cli_desc", lang))
    p.add_argument("-h", "--help", action="help", help=t("help_help", lang))
    p.add_argument("--lang", default=lang, help=t("help_lang", lang))
    p.add_argument("--cpu", help=t("help_cpu", lang))
    p.add_argument("--gpu", help=t("help_gpu", lang))
    p.add_argument("--wifi", help=t("help_wifi", lang))
    p.add_argument("--laptop", action="store_true", help=t("help_laptop", lang))
    p.add_argument("--out", default="hackintosh-report", help=t("help_out", lang))
    p.add_argument("--json", action="store_true", help=t("help_json", lang))
    p.add_argument("--download", action="store_true", help=t("help_download", lang))
    p.add_argument("--usb", action="store_true", help=t("help_usb", lang))
    p.add_argument("--yes", action="store_true", help=t("help_yes", lang))
    p.add_argument("--detect", action="store_true",
                   help="detect this computer and print JSON, then exit")
    a = p.parse_args(argv)
    lang = normalize_lang(a.lang, default=None) or detect_lang()
    if a.detect:
        print(json.dumps(detect(), ensure_ascii=False, indent=2))
        return 0
    hw = detect() if not (a.cpu or a.gpu) else {"cpu": "", "gpu": "", "wifi": ""}
    cpu, gpu, wifi = a.cpu or hw["cpu"], a.gpu or hw["gpu"], a.wifi or hw["wifi"]
    if not cpu and not gpu:
        print(t("no_hw", lang))
        cpu = input(t("prompt_cpu", lang)).strip()
        gpu = input(t("prompt_gpu", lang)).strip()
        wifi = input(t("prompt_wifi", lang)).strip()
    result = suggest(cpu, gpu, wifi, a.laptop or bool(hw.get('laptop')))
    result["macos"] = recommend_macos(cpu, gpu, wifi)
    report = render({"cpu": cpu, "gpu": gpu, "wifi": wifi}, result, lang)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    # 适配报告.md kept for compatibility; report.<lang>.md is the same
    # localised report under a language-tagged, ASCII-friendly name.
    report_name = f"report.{lang}.md"
    (out / "适配报告.md").write_text(report, encoding="utf-8")
    (out / report_name).write_text(report, encoding="utf-8")
    with open(out / "config.plist", "wb") as f:
        plistlib.dump(config_skeleton(result, lang), f)
    data = {"cpu": cpu, "gpu": gpu, "wifi": wifi, "lang": lang,
            "overall": result["overall"], "smbios": result["smbios"],
            "kexts": result["kexts"]}
    (out / "result.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(report)
    print(t("generated", lang, out=out, report=report_name))
    if a.download:
        d = download_recovery(result["smbios"], dry_run=not a.yes)
        print("\n" + t("download_title", lang))
        if d.get("dry_run"):
            for step in d["steps"]:
                print("-", td(step, lang))
        else:
            print("returncode =", d["returncode"])
            if d.get("stdout"):
                print(d["stdout"])
            if d.get("stderr"):
                print(d["stderr"])
    if a.usb:
        print("\n" + t("usb_title", lang))
        for step in usb_plan(platform.system()):
            print("-", td(step, lang))
    return 0 if result["overall"][0] in ("good", "fixable") else 2


if __name__ == "__main__":
    raise SystemExit(main())
