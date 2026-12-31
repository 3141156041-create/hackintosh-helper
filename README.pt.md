# hackintosh-helper · Assistente de compatibilidade Hackintosh em uma etapa

> 🖥️ **图形窗口版**：下载 Releases 的 `hackintosh-helper-windows.exe` 后**双击即打开窗口**，填好点按钮就能用，无需命令行；带参数运行仍是原命令行。源码双击 `start-windows.bat` / `start-mac.command` 也打开窗口。

**语言 / Languages:** [中文](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [العربية](README.ar.md)

Informe ou detecte seu hardware e descubra em um minuto se o macOS funciona, qual versão é a mais adequada, como configurar o EFI e onde baixar o instalador.

## Início rápido
```bash
pip install .   # or: PYTHONPATH=src python3 -m hackintosh_helper.cli
hackintosh-helper --lang pt --cpu "Intel Core i5-10400" --gpu "AMD Radeon RX 580" --wifi "Intel AX200"
hackintosh-helper --lang pt --cpu "..." --gpu "..." --download   # official Apple recovery image steps
hackintosh-helper --lang pt --cpu "..." --gpu "..." --usb        # bootable USB steps
```

Esta é uma versão resumida. Veja o README completo em chinês: [README.md](README.md).

MIT License
