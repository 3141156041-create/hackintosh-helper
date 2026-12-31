> 🖥️ **Clean window**: download `hackintosh-helper-windows.exe` from Releases and double-click — enter or auto-detect CPU/GPU/Wi-Fi, click Check for the verdict, kext list and config advice, download the report and official recovery image, 10 languages. Args still run the CLI; `--tk` is the legacy window.

![Window](screenshots/window-check.png)

# hackintosh-helper · One-step Hackintosh compatibility helper


**语言 / Languages:** [中文](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [العربية](README.ar.md)

Enter or auto-detect your hardware and learn in a minute whether macOS can run on it, which version fits best, how to configure the EFI, and where to download the installer.

## Quick start
```bash
pip install .   # or: PYTHONPATH=src python3 -m hackintosh_helper.cli
hackintosh-helper --lang en --cpu "Intel Core i5-10400" --gpu "AMD Radeon RX 580" --wifi "Intel AX200"
hackintosh-helper --lang en --cpu "..." --gpu "..." --download   # official Apple recovery image steps
hackintosh-helper --lang en --cpu "..." --gpu "..." --usb        # bootable USB steps
```

This is a short version. See the full Chinese README: [README.md](README.md).

MIT License
