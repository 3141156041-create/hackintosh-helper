# hackintosh-helper · مساعد توافق Hackintosh في خطوة واحدة

> 🖥️ **图形窗口版**：下载 Releases 的 `hackintosh-helper-windows.exe` 后**双击即打开窗口**，填好点按钮就能用，无需命令行；带参数运行仍是原命令行。源码双击 `start-windows.bat` / `start-mac.command` 也打开窗口。

**语言 / Languages:** [中文](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [العربية](README.ar.md)

أدخل عتادك أو اكتشفه تلقائيًا واعرف في دقيقة ما إذا كان macOS سيعمل، وما الإصدار الأنسب، وكيفية إعداد EFI، ومن أين تنزّل المثبّت.

## بدء سريع
```bash
pip install .   # or: PYTHONPATH=src python3 -m hackintosh_helper.cli
hackintosh-helper --lang ar --cpu "Intel Core i5-10400" --gpu "AMD Radeon RX 580" --wifi "Intel AX200"
hackintosh-helper --lang ar --cpu "..." --gpu "..." --download   # official Apple recovery image steps
hackintosh-helper --lang ar --cpu "..." --gpu "..." --usb        # bootable USB steps
```

هذه نسخة مختصرة. راجع README الكامل بالصينية: [README.md](README.md).

MIT License
