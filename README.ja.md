# hackintosh-helper · ワンステップHackintosh互換性ヘルパー

**语言 / Languages:** [中文](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [العربية](README.ar.md)

ハードウェアを入力または自動検出し、macOSが動くか、最適なバージョン、EFI設定、インストーラの入手先を1分で確認できます。

## クイックスタート
```bash
pip install .   # or: PYTHONPATH=src python3 -m hackintosh_helper.cli
hackintosh-helper --lang ja --cpu "Intel Core i5-10400" --gpu "AMD Radeon RX 580" --wifi "Intel AX200"
hackintosh-helper --lang ja --cpu "..." --gpu "..." --download   # official Apple recovery image steps
hackintosh-helper --lang ja --cpu "..." --gpu "..." --usb        # bootable USB steps
```

これは簡易版です。完全版（中国語）は [README.md](README.md) を参照してください。

MIT License
