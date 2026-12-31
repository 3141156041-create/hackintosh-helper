# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-16c65321-7ab0fb80
"""Clean minimal window page for the compatibility helper.

White, quiet, lots of whitespace: light sidebar, hairline separators,
rounded app icon and pill buttons. Same visual language as our other apps.
``__UI_JSON__`` / ``__ICON_SVG__`` are replaced at render time.
"""

_KEYS = [
    "title", "sub", "nav_check", "nav_guide", "cpu", "gpu", "wifi",
    "laptop", "detect", "check", "checking", "conclusion", "level_good",
    "level_fixable", "level_blocked", "level_unknown", "macos_best",
    "smbios", "kexts", "acpi", "boot_args", "bios", "download",
    "download_body", "usb", "report", "privacy", "example", "guide_title",
    "guide_body", "cancel", "confirm", "downloading", "done", "failed",
    "fill_first",
]
_ROWS = {
    "zh-CN": ["兼容适配助手", "检测硬件 · 判断能不能装 · 生成配置建议",
              "适配检测", "安装向导", "CPU 型号", "显卡型号", "无线网卡",
              "笔记本", "自动检测这台电脑", "开始检测", "检测中…", "结论",
              "适合", "能装需补丁", "过不了关", "未识别", "最适配系统",
              "推荐机型 SMBIOS", "驱动清单 Kexts", "ACPI 补丁", "启动参数",
              "BIOS 设置", "下载官方恢复镜像",
              "通过 OpenCore 官方脚本从官方服务器下载约 600MB 恢复镜像到本机文件夹。",
              "启动 U 盘计划", "下载报告", "全部在本机运行，不上传任何数据",
              "填入或自动检测硬件后点「开始检测」", "安装向导",
              "先检测适配 → 按驱动清单准备 EFI → 下载官方恢复镜像 → 做启动 U 盘 → BIOS 设置后 U 盘启动安装。制作 U 盘会清空目标盘，务必选对盘并提前备份。",
              "取消", "确认下载", "下载中…", "完成", "失败，检查网络后重试",
              "先填 CPU 和显卡，或点自动检测"],
    "en": ["Compatibility Helper", "Detect hardware · can it run · config advice",
           "Check", "Install guide", "CPU model", "GPU model", "Wi-Fi card",
           "Laptop", "Detect this computer", "Check now", "Checking…",
           "Verdict", "Good fit", "Works with patches", "Blocked", "Unknown",
           "Best-fit macOS", "Suggested SMBIOS", "Kexts", "ACPI patches",
           "Boot args", "BIOS settings", "Download official recovery image",
           "Downloads the ~600MB recovery image from the official server via the OpenCore script.",
           "USB installer plan", "Download report",
           "Runs fully on this computer; nothing is uploaded",
           "Enter hardware or auto-detect, then Check", "Install guide",
           "Check compatibility → prepare EFI from the kext list → download the official recovery image → make a USB installer → set BIOS and boot from USB. Making the USB erases it — pick the right drive and back up first.",
           "Cancel", "Download", "Downloading…", "Done",
           "Failed — check network and retry", "Enter CPU and GPU, or auto-detect"],
    "ja": ["互換アシスタント", "ハード検出 · 動作判定 · 設定アドバイス",
           "互換チェック", "導入ガイド", "CPU型番", "GPU型番", "Wi-Fiカード",
           "ノートPC", "このPCを自動検出", "チェック開始", "チェック中…", "結論",
           "適合", "パッチで可", "不可", "未識別", "最適macOS", "推奨SMBIOS",
           "Kext一覧", "ACPIパッチ", "起動引数", "BIOS設定",
           "公式リカバリイメージをDL",
           "OpenCore公式スクリプトで公式サーバーから約600MBをダウンロードします。",
           "USBインストーラ計画", "レポートDL", "すべてローカル実行、アップロードなし",
           "ハードを入力/自動検出してチェック", "導入ガイド",
           "互換チェック → Kext一覧でEFI準備 → 公式リカバリDL → USB作成 → BIOS設定してUSB起動。USBは消去されます。バックアップ必須。",
           "キャンセル", "DL開始", "DL中…", "完了", "失敗 — ネットワーク確認",
           "CPUとGPUを入力するか自動検出"],
    "ko": ["호환 도우미", "하드웨어 감지 · 설치 가능 여부 · 설정 조언",
           "호환 검사", "설치 가이드", "CPU 모델", "GPU 모델", "Wi-Fi 카드",
           "노트북", "이 컴퓨터 자동 감지", "검사 시작", "검사 중…", "결론",
           "적합", "패치 필요", "불가", "미확인", "최적 macOS", "권장 SMBIOS",
           "Kext 목록", "ACPI 패치", "부트 인자", "BIOS 설정",
           "공식 복구 이미지 다운로드",
           "OpenCore 공식 스크립트로 공식 서버에서 약 600MB를 다운로드합니다.",
           "USB 설치 계획", "보고서 다운로드", "전부 이 PC에서 실행, 업로드 없음",
           "하드웨어 입력/자동 감지 후 검사", "설치 가이드",
           "호환 검사 → Kext 목록으로 EFI 준비 → 공식 복구 다운로드 → USB 제작 → BIOS 설정 후 USB 부팅. USB는 지워집니다. 백업 필수.",
           "취소", "다운로드", "다운로드 중…", "완료", "실패 — 네트워크 확인",
           "CPU와 GPU 입력 또는 자동 감지"],
    "es": ["Asistente de compatibilidad", "Detecta hardware · ¿funciona? · consejos",
           "Comprobar", "Guía de instalación", "Modelo CPU", "Modelo GPU",
           "Tarjeta Wi-Fi", "Portátil", "Detectar este equipo", "Comprobar ahora",
           "Comprobando…", "Conclusión", "Compatible", "Con parches", "Bloqueado",
           "Desconocido", "macOS recomendado", "SMBIOS sugerido", "Kexts",
           "Parches ACPI", "Boot args", "Ajustes BIOS",
           "Descargar imagen oficial de recuperación",
           "Descarga ~600MB del servidor oficial con el script de OpenCore.",
           "Plan USB instalador", "Descargar informe",
           "Todo corre en este equipo; nada se sube",
           "Escribe el hardware o detecta y comprueba", "Guía de instalación",
           "Comprueba compatibilidad → prepara EFI con la lista de kexts → descarga la recuperación oficial → crea el USB → ajusta BIOS y arranca desde USB. El USB se borra: elige bien y haz copia.",
           "Cancelar", "Descargar", "Descargando…", "Hecho",
           "Falló — revisa la red", "Escribe CPU y GPU, o detecta"],
    "fr": ["Assistant compatibilité", "Matériel · faisabilité · conseils config",
           "Vérifier", "Guide d'installation", "Modèle CPU", "Modèle GPU",
           "Carte Wi-Fi", "Portable", "Détecter cet ordinateur", "Vérifier",
           "Vérification…", "Conclusion", "Compatible", "Avec correctifs",
           "Bloqué", "Inconnu", "macOS recommandé", "SMBIOS suggéré", "Kexts",
           "Correctifs ACPI", "Boot args", "Réglages BIOS",
           "Télécharger l'image officielle de récupération",
           "Télécharge ~600 Mo du serveur officiel via le script OpenCore.",
           "Plan clé USB", "Télécharger le rapport",
           "Tout tourne sur cet ordinateur ; rien n'est envoyé",
           "Saisissez le matériel ou détectez, puis Vérifier",
           "Guide d'installation",
           "Vérifiez la compatibilité → préparez l'EFI avec les kexts → téléchargez la récupération officielle → créez la clé USB → réglez le BIOS et démarrez sur USB. La clé sera effacée : sauvegardez d'abord.",
           "Annuler", "Télécharger", "Téléchargement…", "Terminé",
           "Échec — vérifiez le réseau", "Saisissez CPU et GPU, ou détectez"],
    "de": ["Kompatibilitäts-Helfer", "Hardware erkennen · läuft es? · Config-Tipps",
           "Prüfen", "Installationsanleitung", "CPU-Modell", "GPU-Modell",
           "WLAN-Karte", "Laptop", "Diesen Rechner erkennen", "Jetzt prüfen",
           "Prüfe…", "Fazit", "Passt gut", "Mit Patches", "Blockiert",
           "Unbekannt", "Bestes macOS", "Empfohlenes SMBIOS", "Kexts",
           "ACPI-Patches", "Boot-Args", "BIOS-Einstellungen",
           "Offizielles Recovery-Image laden",
           "Lädt ~600 MB vom offiziellen Server über das OpenCore-Skript.",
           "USB-Installer-Plan", "Bericht laden",
           "Läuft komplett auf diesem Rechner; nichts wird hochgeladen",
           "Hardware eingeben/erkennen, dann Prüfen", "Installationsanleitung",
           "Kompatibilität prüfen → EFI nach Kext-Liste vorbereiten → offizielles Recovery laden → USB erstellen → BIOS einstellen und von USB starten. USB wird gelöscht: richtig wählen und sichern.",
           "Abbrechen", "Herunterladen", "Lädt…", "Fertig",
           "Fehlgeschlagen — Netzwerk prüfen", "CPU und GPU eingeben oder erkennen"],
    "pt": ["Assistente de compatibilidade", "Detecta hardware · funciona? · dicas",
           "Verificar", "Guia de instalação", "Modelo CPU", "Modelo GPU",
           "Placa Wi-Fi", "Notebook", "Detectar este computador", "Verificar agora",
           "Verificando…", "Conclusão", "Compatível", "Com patches", "Bloqueado",
           "Desconhecido", "macOS recomendado", "SMBIOS sugerido", "Kexts",
           "Patches ACPI", "Boot args", "Ajustes BIOS",
           "Baixar imagem oficial de recuperação",
           "Baixa ~600MB do servidor oficial pelo script do OpenCore.",
           "Plano USB instalador", "Baixar relatório",
           "Tudo roda neste computador; nada é enviado",
           "Digite o hardware ou detecte e verifique", "Guia de instalação",
           "Verifique a compatibilidade → prepare o EFI pela lista de kexts → baixe a recuperação oficial → crie o USB → ajuste o BIOS e inicie pelo USB. O USB será apagado: escolha certo e faça backup.",
           "Cancelar", "Baixar", "Baixando…", "Pronto",
           "Falhou — verifique a rede", "Digite CPU e GPU, ou detecte"],
    "ru": ["Помощник совместимости", "Железо · заработает ли · советы по конфигу",
           "Проверка", "Руководство", "Модель CPU", "Модель GPU", "Wi-Fi карта",
           "Ноутбук", "Определить этот компьютер", "Проверить", "Проверка…",
           "Вывод", "Подходит", "С патчами", "Заблокировано", "Неизвестно",
           "Лучшая macOS", "Рекомендуемый SMBIOS", "Kexts", "ACPI-патчи",
           "Boot args", "Настройки BIOS", "Скачать официальный образ восстановления",
           "Скачивает ~600 МБ с официального сервера скриптом OpenCore.",
           "План USB-установщика", "Скачать отчёт",
           "Всё работает на этом компьютере; ничего не загружается",
           "Введите железо или определите автоматически", "Руководство",
           "Проверьте совместимость → подготовьте EFI по списку kexts → скачайте официальное восстановление → сделайте USB → настройте BIOS и грузитесь с USB. USB будет стёрт: выберите верно и сделайте копию.",
           "Отмена", "Скачать", "Скачивание…", "Готово",
           "Ошибка — проверьте сеть", "Введите CPU и GPU или определите"],
    "ar": ["مساعد التوافق", "كشف العتاد · هل يعمل · نصائح الإعداد",
           "فحص التوافق", "دليل التثبيت", "طراز CPU", "طراز GPU", "بطاقة Wi-Fi",
           "حاسوب محمول", "كشف هذا الحاسوب", "ابدأ الفحص", "جارٍ الفحص…",
           "الخلاصة", "مناسب", "يعمل مع تصحيحات", "محظور", "غير معروف",
           "أنسب macOS", "SMBIOS المقترح", "Kexts", "تصحيحات ACPI",
           "وسائط الإقلاع", "إعدادات BIOS", "تنزيل صورة الاسترداد الرسمية",
           "ينزّل نحو 600 ميغابايت من الخادم الرسمي بسكربت OpenCore.",
           "خطة USB للتثبيت", "تنزيل التقرير",
           "كل شيء يعمل على هذا الحاسوب؛ لا يُرفع شيء",
           "أدخل العتاد أو اكشفه ثم افحص", "دليل التثبيت",
           "افحص التوافق ← جهّز EFI بقائمة kexts ← نزّل الاسترداد الرسمي ← اصنع USB ← اضبط BIOS وأقلع من USB. سيُمسح USB: اختر الصحيح وانسخ احتياطيًا.",
           "إلغاء", "تنزيل", "جارٍ التنزيل…", "تم", "فشل — تحقق من الشبكة",
           "أدخل CPU وGPU أو اكشف تلقائيًا"],
}
_EXTRA_KEYS = ["detecting", "detected_ok", "detect_failed", "ram",
               "motherboard", "ethernet", "audio", "wiz_sub", "wiz_steps",
               "wiz_efi", "wiz_drives", "wiz_no_drive", "wiz_need_check",
               "wiz_safety"]
_EXTRA = {
    "zh-CN": ["正在自动检测这台电脑…", "已自动检测到这台电脑",
              "自动检测没读到硬件，请手动填写（或以管理员身份运行再试）",
              "内存", "主板", "有线网卡", "声卡",
              "一键准备、一步步引导：检测 → 下载恢复镜像 → 生成 EFI 配置 → 启动 U 盘 → BIOS 与安装。真正安装需重启后手动完成，本向导不自动格式化任何磁盘。",
              "1 检测这台电脑|自动读取 CPU/显卡/网卡/内存并判断能不能装;2 下载官方恢复镜像|从官方服务器下载约 600MB 恢复镜像到本机;3 生成 EFI 配置|按你的硬件生成 config.plist 与驱动清单;4 准备启动 U 盘|插入 16GB+ U 盘，查看制作计划（会清空 U 盘，务必选对）;5 BIOS 设置与安装|按清单设置 BIOS，U 盘启动进入安装界面",
              "生成并下载 EFI 配置", "查看 U 盘", "没检测到可移动 U 盘，先插入再点查看",
              "先完成第 1 步检测", "制作 U 盘会清空目标盘：选对盘、提前备份。"],
    "en": ["Detecting this computer…", "This computer detected automatically",
           "Auto-detect found no hardware — enter it manually (or run as admin)",
           "RAM", "Motherboard", "Ethernet", "Audio",
           "One-click prep, step by step: detect → recovery image → EFI config → USB installer → BIOS & install. The install itself needs a reboot; this wizard never formats a disk automatically.",
           "1 Detect this computer|Reads CPU/GPU/Wi-Fi/RAM and checks fit;2 Download official recovery|~600MB from the official server;3 Generate EFI config|config.plist + kext list for your hardware;4 Prepare USB installer|Insert a 16GB+ USB and see the plan (it will be erased);5 BIOS & install|Set BIOS from the checklist, boot from USB",
           "Generate & download EFI config", "Find USB drives",
           "No removable USB found — insert one and retry",
           "Finish step 1 first", "Making the USB erases it: pick the right drive, back up first."],
    "ja": ["このPCを自動検出中…", "このPCを自動検出しました",
           "自動検出できませんでした。手動入力してください（管理者実行も可）",
           "メモリ", "マザーボード", "有線LAN", "オーディオ",
           "ワンクリック準備：検出→リカバリ→EFI設定→USB→BIOSとインストール。再起動後の手動作業が必要です。ディスクは自動消去しません。",
           "1 このPCを検出|CPU/GPU/Wi-Fi/メモリを読み判定;2 公式リカバリDL|公式サーバーから約600MB;3 EFI設定生成|config.plistとKext一覧;4 USB準備|16GB以上のUSBを挿入（消去されます）;5 BIOSとインストール|チェックリスト通り設定しUSB起動",
           "EFI設定を生成してDL", "USBを探す", "USBが見つかりません。挿入して再試行",
           "先にステップ1を完了", "USB作成で消去されます。正しいドライブを選びバックアップを。"],
    "ko": ["이 컴퓨터 자동 감지 중…", "이 컴퓨터를 자동 감지했습니다",
           "자동 감지 실패 — 직접 입력하세요(관리자 실행도 가능)",
           "메모리", "메인보드", "유선 랜", "오디오",
           "원클릭 준비: 감지 → 복구 이미지 → EFI 설정 → USB → BIOS/설치. 실제 설치는 재부팅 후 수동이며 디스크를 자동 포맷하지 않습니다.",
           "1 이 컴퓨터 감지|CPU/GPU/Wi-Fi/메모리 읽고 판정;2 공식 복구 다운로드|공식 서버에서 약 600MB;3 EFI 설정 생성|config.plist와 Kext 목록;4 USB 준비|16GB+ USB 삽입(지워집니다);5 BIOS와 설치|체크리스트대로 설정 후 USB 부팅",
           "EFI 설정 생성/다운로드", "USB 찾기", "USB가 없습니다. 삽입 후 다시 시도",
           "먼저 1단계를 완료하세요", "USB 제작 시 지워집니다. 올바른 드라이브 선택, 백업 필수."],
    "es": ["Detectando este equipo…", "Equipo detectado automáticamente",
           "La detección no encontró hardware: escríbelo a mano (o ejecuta como admin)",
           "RAM", "Placa base", "Ethernet", "Audio",
           "Preparación en un clic: detectar → recuperación → EFI → USB → BIOS e instalación. La instalación requiere reiniciar; nunca formatea un disco automáticamente.",
           "1 Detectar este equipo|Lee CPU/GPU/Wi-Fi/RAM y comprueba;2 Descargar recuperación oficial|~600MB del servidor oficial;3 Generar EFI|config.plist y lista de kexts;4 Preparar USB|Inserta un USB de 16GB+ (se borrará);5 BIOS e instalación|Ajusta BIOS y arranca desde USB",
           "Generar y descargar EFI", "Buscar USB", "Sin USB extraíble: inserta uno y reintenta",
           "Completa primero el paso 1", "Crear el USB lo borra: elige bien y haz copia."],
    "fr": ["Détection de cet ordinateur…", "Ordinateur détecté automatiquement",
           "Détection sans résultat : saisissez à la main (ou en admin)",
           "RAM", "Carte mère", "Ethernet", "Audio",
           "Préparation en un clic : détecter → récupération → EFI → USB → BIOS et installation. L'installation exige un redémarrage ; aucun disque n'est formaté automatiquement.",
           "1 Détecter cet ordinateur|Lit CPU/GPU/Wi-Fi/RAM et vérifie;2 Télécharger la récupération|~600 Mo du serveur officiel;3 Générer l'EFI|config.plist et liste de kexts;4 Préparer l'USB|Clé 16 Go+ (elle sera effacée);5 BIOS et installation|Réglez le BIOS, démarrez sur USB",
           "Générer et télécharger l'EFI", "Chercher les clés USB",
           "Aucune clé USB : insérez-en une et réessayez",
           "Terminez d'abord l'étape 1", "La clé sera effacée : choisissez bien, sauvegardez."],
    "de": ["Erkenne diesen Rechner…", "Rechner automatisch erkannt",
           "Automatische Erkennung leer — manuell eingeben (oder als Admin starten)",
           "RAM", "Mainboard", "Ethernet", "Audio",
           "Ein-Klick-Vorbereitung: erkennen → Recovery → EFI → USB → BIOS & Installation. Installation braucht Neustart; es wird nie automatisch formatiert.",
           "1 Rechner erkennen|CPU/GPU/WLAN/RAM lesen und prüfen;2 Offizielles Recovery laden|~600 MB vom offiziellen Server;3 EFI erzeugen|config.plist und Kext-Liste;4 USB vorbereiten|16GB+ USB einstecken (wird gelöscht);5 BIOS & Installation|BIOS nach Liste, von USB starten",
           "EFI erzeugen & laden", "USB-Laufwerke suchen",
           "Kein USB gefunden — einstecken und erneut versuchen",
           "Zuerst Schritt 1 abschließen", "USB wird gelöscht: richtig wählen, vorher sichern."],
    "pt": ["Detectando este computador…", "Computador detectado automaticamente",
           "Detecção vazia: digite manualmente (ou execute como admin)",
           "RAM", "Placa-mãe", "Ethernet", "Áudio",
           "Preparo em um clique: detectar → recuperação → EFI → USB → BIOS e instalação. A instalação exige reiniciar; nunca formata disco automaticamente.",
           "1 Detectar este computador|Lê CPU/GPU/Wi-Fi/RAM e verifica;2 Baixar recuperação oficial|~600MB do servidor oficial;3 Gerar EFI|config.plist e lista de kexts;4 Preparar USB|Insira USB de 16GB+ (será apagado);5 BIOS e instalação|Ajuste o BIOS e inicie pelo USB",
           "Gerar e baixar EFI", "Procurar USB", "Nenhum USB: insira um e tente de novo",
           "Conclua o passo 1 primeiro", "Criar o USB apaga tudo: escolha certo e faça backup."],
    "ru": ["Определяю этот компьютер…", "Компьютер определён автоматически",
           "Автоопределение пусто — введите вручную (или запустите от админа)",
           "Память", "Материнская плата", "Ethernet", "Аудио",
           "Подготовка в один клик: определение → восстановление → EFI → USB → BIOS и установка. Установка требует перезагрузки; диски автоматически не форматируются.",
           "1 Определить компьютер|Читает CPU/GPU/Wi-Fi/RAM и проверяет;2 Скачать восстановление|~600 МБ с официального сервера;3 Создать EFI|config.plist и список kexts;4 Подготовить USB|Вставьте USB 16ГБ+ (будет стёрт);5 BIOS и установка|Настройте BIOS, грузитесь с USB",
           "Создать и скачать EFI", "Найти USB", "USB не найден: вставьте и повторите",
           "Сначала завершите шаг 1", "USB будет стёрт: выберите верно и сделайте копию."],
    "ar": ["جارٍ كشف هذا الحاسوب…", "تم كشف الحاسوب تلقائيًا",
           "الكشف التلقائي فارغ — أدخل يدويًا (أو شغّل كمسؤول)",
           "الذاكرة", "اللوحة الأم", "إيثرنت", "الصوت",
           "تحضير بنقرة واحدة: كشف ← استرداد ← EFI ← USB ← BIOS والتثبيت. التثبيت يحتاج إعادة تشغيل؛ لا يُهيَّأ أي قرص تلقائيًا.",
           "1 كشف الحاسوب|يقرأ CPU/GPU/Wi-Fi/RAM ويتحقق;2 تنزيل الاسترداد الرسمي|نحو 600 ميغابايت من الخادم الرسمي;3 إنشاء EFI|config.plist وقائمة kexts;4 تحضير USB|أدخل USB بسعة 16GB+ (سيُمسح);5 BIOS والتثبيت|اضبط BIOS وأقلع من USB",
           "إنشاء EFI وتنزيله", "البحث عن USB", "لا يوجد USB: أدخله وحاول مجددًا",
           "أكمل الخطوة 1 أولًا", "سيُمسح USB: اختر الصحيح وانسخ احتياطيًا."],
}
assert all(len(row) == len(_EXTRA_KEYS) for row in _EXTRA.values())
UI = {lang: {**dict(zip(_KEYS, row)),
             **dict(zip(_EXTRA_KEYS, _EXTRA[lang]))}
      for lang, row in _ROWS.items()}
assert all(len(row) == len(_KEYS) for row in _ROWS.values())

HTML = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Compatibility Helper</title>
<link rel="icon" href="data:image/svg+xml,__ICON_URI__">
<style>
:root{--bg:#fff;--side:#f5f5f7;--text:#1d1d1f;--sub:#86868b;--line:#e8e8ed;
--blue:#0071e3;--link:#0066cc;--pill:#f0f0f5;--hover:#ececf1;--sel:#e3e3ea;
--search:#e8e8ed;--card:#fbfbfd;--green:#248a3d;--amber:#b25000;--red:#d70015}
@media (prefers-color-scheme:dark){:root{--bg:#1c1c1e;--side:#242426;--text:#f5f5f7;
--sub:#98989f;--line:#38383a;--link:#2997ff;--pill:#3a3a3c;--hover:#323234;
--sel:#3a3a3c;--search:#3a3a3c;--card:#242426}}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%}
body{font-family:system-ui,"Segoe UI","Microsoft YaHei",sans-serif;background:var(--bg);
color:var(--text);-webkit-font-smoothing:antialiased;font-size:14px}
button{font:inherit;cursor:pointer;background:none;border:0;color:inherit}
#app{display:flex;height:100vh;overflow:hidden}
#side{width:248px;flex:0 0 248px;background:var(--side);border-right:1px solid var(--line);
padding:18px 14px;display:flex;flex-direction:column;gap:2px;overflow-y:auto}
.brand{display:flex;gap:11px;align-items:center;padding:2px 8px 16px}
.brand .bicon{width:44px;height:44px;border-radius:10px;overflow:hidden;flex:0 0 44px}
.brand .bicon svg{width:100%;height:100%;display:block}
.brand b{font-size:15px;letter-spacing:-.01em;display:block}
.brand span{font-size:11px;color:var(--sub);line-height:1.4;display:block;margin-top:2px}
.nav{display:flex;align-items:center;gap:9px;width:100%;text-align:left;padding:6px 10px;
border-radius:7px;font-size:14px}
.nav:hover{background:var(--hover)} .nav.on{background:var(--sel);font-weight:600}
#side .spacer{flex:1}
#lang{width:100%;border:1px solid var(--line);background:var(--bg);color:var(--text);
border-radius:8px;padding:6px 8px;font-size:13px;outline:0}
.sidefoot{font-size:11px;color:var(--sub);padding:10px 10px 0;line-height:1.5}
#main{flex:1;overflow-y:auto;scroll-behavior:smooth}
.page{max-width:920px;margin:0 auto;padding:36px 44px 64px;animation:fade .18s ease}
@keyframes fade{from{opacity:0}to{opacity:1}}
h1{font-size:32px;font-weight:700;letter-spacing:-.02em}
.lede{color:var(--sub);font-size:15px;margin-top:6px;line-height:1.6}
.form{margin-top:26px;display:grid;grid-template-columns:1fr 1fr;gap:14px 18px;max-width:760px}
.field label{font-size:12px;font-weight:600;color:var(--sub);display:block;margin-bottom:6px}
.field input{width:100%;border:0;outline:0;background:var(--search);border-radius:9px;
padding:10px 12px;font-size:14px;color:var(--text)}
.check{display:flex;align-items:center;gap:8px;font-size:14px;padding-top:22px}
.actions{display:flex;gap:10px;margin-top:22px;flex-wrap:wrap;align-items:center}
.get{background:var(--pill);color:var(--link);font-weight:700;font-size:13px;
border-radius:999px;padding:7px 20px}
.get:hover{background:var(--hover)} .get:disabled{color:var(--sub);cursor:default}
.get.big{background:var(--blue);color:#fff;padding:9px 30px;font-size:14px}
.get.big:hover{opacity:.88}
.ghost{border:1px solid var(--line);border-radius:999px;padding:7px 18px;font-size:13px;font-weight:500}
section{margin-top:34px}
.sec-head{border-bottom:1px solid var(--line);padding-bottom:10px;margin-bottom:6px}
.sec-head h2{font-size:21px;font-weight:700;letter-spacing:-.01em}
.verdict{display:flex;gap:14px;padding:15px 2px;border-bottom:1px solid var(--line);align-items:flex-start}
.vicon{width:44px;height:44px;flex:0 0 44px;border-radius:11px;display:flex;align-items:center;
justify-content:center;color:#fff;font-weight:700;font-size:13px}
.vmain{flex:1;min-width:0}
.vname{font-size:15px;font-weight:600}
.vdetail{font-size:13px;color:var(--sub);margin-top:2px;line-height:1.5}
.level{flex:0 0 auto;font-size:12px;font-weight:700;border-radius:999px;padding:5px 13px;background:var(--pill)}
.level.good{color:var(--green)} .level.fixable{color:var(--amber)}
.level.blocked{color:var(--red)} .level.unknown{color:var(--sub)}
.overall{font-size:17px;font-weight:700;margin-top:16px;line-height:1.5}
.list{list-style:none}
.list li{padding:9px 2px;border-bottom:1px solid var(--line);font-size:14px;line-height:1.55}
code{background:var(--pill);border-radius:6px;padding:2px 8px;
font:13px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
.info{display:grid;grid-template-columns:repeat(3,1fr);margin-top:8px}
.info div{padding:12px 14px 12px 0;border-bottom:1px solid var(--line)}
.info dt{font-size:11px;color:var(--sub);text-transform:uppercase;letter-spacing:.04em}
.info dd{font-size:14px;font-weight:600;margin-top:3px;word-break:break-all}
.note{color:var(--sub);font-size:13px;padding:26px 2px;text-align:center}
.status{margin-top:18px;font-size:13px;color:var(--sub);display:flex;gap:8px;align-items:center}
.status .dot{width:8px;height:8px;border-radius:50%;background:#c7c7cc;flex:0 0 8px}
.status.ok{color:var(--green)} .status.ok .dot{background:#30d158}
.status.bad{color:var(--red)} .status.bad .dot{background:#ff453a}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}
.chip{background:var(--pill);border-radius:999px;padding:5px 13px;font-size:12px;color:var(--sub)}
.chip b{color:var(--text);font-weight:600}
.step{display:flex;gap:16px;padding:20px 2px;border-bottom:1px solid var(--line)}
.step .num{width:34px;height:34px;flex:0 0 34px;border-radius:50%;background:var(--pill);
display:flex;align-items:center;justify-content:center;font-weight:700;font-size:15px}
.step.done .num{background:#30d158;color:#fff}
.step h3{font-size:16px;font-weight:600}
.step p{font-size:13px;color:var(--sub);line-height:1.6;margin-top:3px;max-width:620px}
.step .actions{margin-top:12px}
#modal{position:fixed;inset:0;background:rgba(0,0,0,.32);display:none;align-items:center;
justify-content:center;z-index:20}
#modal.show{display:flex}
.sheet{background:var(--bg);border-radius:16px;padding:26px;width:min(430px,90vw);
box-shadow:0 18px 60px rgba(0,0,0,.25)}
.sheet h3{font-size:18px;margin-bottom:10px}
.sheet p{font-size:14px;color:var(--sub);line-height:1.6}
.sheet .row2{display:flex;gap:10px;justify-content:flex-end;margin-top:22px}
#toast{position:fixed;left:50%;bottom:28px;transform:translate(-50%,16px);
background:rgba(29,29,31,.92);color:#fff;font-size:13px;padding:10px 18px;border-radius:999px;
opacity:0;pointer-events:none;transition:.22s;max-width:82vw;text-align:center;z-index:30}
#toast.show{opacity:1;transform:translate(-50%,0)}
@media(max-width:820px){#side{display:none}.form{grid-template-columns:1fr}
.page{padding:24px 20px 48px}.info{grid-template-columns:1fr 1fr}}
</style>
</head>
<body>
<div id="app">
  <aside id="side">
    <div class="brand"><div class="bicon">__ICON_SVG__</div>
      <div><b id="btitle"></b><span id="bsub"></span></div></div>
    <div id="nav"></div>
    <div class="spacer"></div>
    <select id="lang" aria-label="language"></select>
    <div class="sidefoot" id="sidefoot"></div>
  </aside>
  <main id="main"></main>
</div>
<div id="modal"><div class="sheet"><h3 id="mtitle"></h3><p id="mbody"></p>
  <div class="row2"><button class="ghost" id="mcancel"></button>
  <button class="get big" id="mok"></button></div></div></div>
<div id="toast"></div>
<script>
const UI = __UI_JSON__;
const LANG_NAMES = {"zh-CN":"简体中文","en":"English","ja":"日本語","ko":"한국어",
"es":"Español","fr":"Français","de":"Deutsch","pt":"Português","ru":"Русский","ar":"العربية"};
const LEVEL_COLOR = {good:"#22c55e",fixable:"#f59e0b",blocked:"#ef4444",unknown:"#64748b"};
let lang = localStorage.getItem("hh-lang") || "__DEFAULT_LANG__";
if (!UI[lang]) lang = "zh-CN";
let view = "check", result = null, hw = {cpu:"",gpu:"",wifi:"",laptop:false}, busy = "";
let detectState = "", extra = {}, drives = null, wizDone = {};
const $ = s => document.querySelector(s);
const ui = () => UI[lang];
const esc = s => String(s ?? "").replace(/[&<>"']/g, c =>
  ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
function toast(msg){ const t=$("#toast"); t.textContent=msg; t.classList.add("show");
  clearTimeout(t._h); t._h=setTimeout(()=>t.classList.remove("show"),3400); }
async function api(path, body){
  const r = await fetch(path, body ? {method:"POST",
    headers:{"Content-Type":"application/json"}, body:JSON.stringify(body)} : {});
  const data = await r.json().catch(()=>({}));
  if (!r.ok) throw new Error(data.error || r.status);
  return data;
}
function renderSide(){
  const u = ui();
  document.documentElement.lang = lang;
  document.documentElement.dir = lang === "ar" ? "rtl" : "ltr";
  $("#btitle").textContent = u.title; $("#bsub").textContent = u.sub;
  $("#nav").innerHTML = [["check","◎"],["guide","✎"]].map(([k,ic]) =>
    `<button class="nav ${view===k?"on":""}" data-nav="${k}">
     <span>${ic}</span>${esc(u["nav_"+k])}</button>`).join("");
  document.querySelectorAll("[data-nav]").forEach(b=>b.onclick=()=>{
    view=b.dataset.nav; renderSide(); render(); });
  const sel = $("#lang");
  sel.innerHTML = Object.keys(UI).map(l =>
    `<option value="${l}" ${l===lang?"selected":""}>${LANG_NAMES[l]}</option>`).join("");
  sel.onchange = ()=>{ lang=sel.value; localStorage.setItem("hh-lang",lang);
    renderSide(); render(); if (result) doCheck(); };
  $("#sidefoot").textContent = u.privacy;
}
function render(){
  const u = ui(), main = $("#main");
  if (view === "guide"){
    const steps = u.wiz_steps.split(";").map(x=>x.split("|"));
    const btns = [
      `<button class="get big" id="wiz1" ${busy?"disabled":""}>${esc(u.detect)}</button>`,
      `<button class="get big" id="wiz2" ${busy?"disabled":""}>${esc(u.download)}</button>`,
      `<button class="get big" id="wiz3" ${busy?"disabled":""}>${esc(u.wiz_efi)}</button>`,
      `<button class="ghost" id="wiz4" ${busy?"disabled":""}>${esc(u.wiz_drives)}</button>`,
      ""];
    main.innerHTML = `<div class="page"><h1>${esc(u.guide_title)}</h1>
      <p class="lede">${esc(u.wiz_sub)}</p>
      ${steps.map((st,i)=>`<div class="step ${wizDone[i]?"done":""}">
        <div class="num">${wizDone[i]?"✓":i+1}</div>
        <div><h3>${esc(st[0].replace(/^\d+\s*/,""))}</h3><p>${esc(st[1]||"")}</p>
        ${i===3&&drives!==null?`<p>${drives.length?drives.map(d=>
          `<span class="chip"><b>${esc(d.name)}</b> ${esc(d.size_gb)}GB ${esc(d.label||"")}</span>`).join(" ")
          :esc(u.wiz_no_drive)}</p><p>${esc(u.wiz_safety)}</p>`:""}
        ${i===4&&result?`<p>${result.bios.map(b=>"· "+esc(b)).join("<br>")}</p>`:""}
        <div class="actions">${btns[i]}</div></div></div>`).join("")}
      ${result ? usbSection() : ""}</div>`;
    const w1=$("#wiz1"); if(w1) w1.onclick=async()=>{ await doDetect(); if(result) wizDone[0]=1; render(); };
    const w2=$("#wiz2"); if(w2) w2.onclick=()=>{ if(!result){toast(u.wiz_need_check);return;}
      confirmDownload(()=>{ wizDone[1]=1; render(); }); };
    const w3=$("#wiz3"); if(w3) w3.onclick=downloadEfi;
    const w4=$("#wiz4"); if(w4) w4.onclick=listDrives;
    return;
  }
  main.innerHTML = `<div class="page">
    <h1>${esc(u.title)}</h1><div class="lede">${esc(u.sub)}</div>
    <div class="form">
      <div class="field"><label>${esc(u.cpu)}</label>
        <input id="cpu" value="${esc(hw.cpu)}" placeholder="Intel Core i7-10700K"></div>
      <div class="field"><label>${esc(u.gpu)}</label>
        <input id="gpu" value="${esc(hw.gpu)}" placeholder="AMD Radeon RX 6600"></div>
      <div class="field"><label>${esc(u.wifi)}</label>
        <input id="wifi" value="${esc(hw.wifi)}" placeholder="Intel AX200"></div>
      <label class="check"><input type="checkbox" id="laptop" ${hw.laptop?"checked":""}>
        ${esc(u.laptop)}</label>
    </div>
    ${detectState?`<div class="status ${detectState==="ok"?"ok":detectState==="bad"?"bad":""}">
      <span class="dot"></span>${esc(detectState==="busy"?u.detecting:
        detectState==="ok"?u.detected_ok:u.detect_failed)}</div>`:""}
    ${extraChips()}
    <div class="actions">
      <button class="get big" id="check" ${busy?"disabled":""}>
        ${esc(busy==="check"?u.checking:u.check)}</button>
      <button class="ghost" id="detect" ${busy?"disabled":""}>${esc(u.detect)}</button>
      ${result?`<button class="ghost" id="report">${esc(u.report)}</button>`:""}
    </div>
    ${result ? resultHTML() : `<div class="note">${esc(u.example)}</div>`}
  </div>`;
  const sync = ()=>{ hw = {cpu:$("#cpu").value, gpu:$("#gpu").value,
    wifi:$("#wifi").value, laptop:$("#laptop").checked}; };
  ["cpu","gpu","wifi","laptop"].forEach(id=>$("#"+id).onchange=sync);
  $("#detect").onclick = ()=>{ sync(); doDetect(); };
  $("#check").onclick = ()=>{ sync(); doCheck(); };
  const rp = $("#report"); if (rp) rp.onclick = downloadReport;
  const dl = $("#download"); if (dl) dl.onclick = confirmDownload;
}
function extraChips(){
  const u = ui(), items = [];
  if (extra.model) items.push(["", extra.model]);
  if (extra.ram_gb) items.push([u.ram, extra.ram_gb+" GB"]);
  if (extra.motherboard) items.push([u.motherboard, extra.motherboard]);
  if (extra.ethernet) items.push([u.ethernet, extra.ethernet]);
  if (extra.audio) items.push([u.audio, extra.audio]);
  return items.length ? `<div class="chips">${items.map(([k,v])=>
    `<span class="chip">${k?esc(k)+" ":""}<b>${esc(v)}</b></span>`).join("")}</div>` : "";
}
async function doDetect(){
  busy="detect"; detectState="busy"; render();
  try{
    const d = await api("/api/detect");
    extra = d;
    if (d.cpu) hw.cpu = d.cpu;
    if (d.gpu) hw.gpu = d.gpu;
    if (d.wifi) hw.wifi = d.wifi;
    if (typeof d.laptop === "boolean") hw.laptop = d.laptop;
    detectState = d.detected ? "ok" : "bad";
    busy=""; render();
    if (d.detected) await doCheck();
  }catch(e){ detectState="bad"; busy=""; render(); toast(ui().detect_failed); }
}
async function downloadEfi(){
  const u = ui();
  if (!result){ toast(u.wiz_need_check); return; }
  busy="efi"; render();
  try{
    const d = await api("/api/efi", {...hw, lang});
    const blob = new Blob([d.config], {type:"application/xml"});
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob); a.download = "config.plist"; a.click();
    URL.revokeObjectURL(a.href);
    wizDone[2]=1; toast(u.done);
  }catch(e){ toast(String(e.message||e)); }
  busy=""; render();
}
async function listDrives(){
  busy="drives"; render();
  try{ drives = (await api("/api/drives")).drives || []; }
  catch(e){ drives = []; toast(String(e.message||e)); }
  busy=""; render();
}
async function doCheck(){
  const u = ui();
  if (!hw.cpu.trim() && !hw.gpu.trim()){ toast(u.fill_first); return; }
  busy="check"; render();
  try{ result = await api("/api/check", {...hw, lang}); }
  catch(e){ toast(String(e.message||e)); }
  busy=""; render();
}
function resultHTML(){
  const u = ui(), r = result;
  return `<section><div class="sec-head"><h2>${esc(u.conclusion)}</h2></div>
    <div class="overall"><span class="level ${r.overall_level}">
      ${esc(u["level_"+r.overall_level])}</span> ${esc(r.overall_text)}</div>
    ${r.verdicts.map(v=>`<div class="verdict">
      <div class="vicon" style="background:${LEVEL_COLOR[v.level]}">
        ${esc(v.component.slice(0,3).toUpperCase())}</div>
      <div class="vmain"><div class="vname">${esc(v.component)} · ${esc(v.name)}</div>
      <div class="vdetail">${esc(v.detail)}</div>
      ${v.notes.map(n=>`<div class="vdetail">· ${esc(n)}</div>`).join("")}</div>
      <span class="level ${v.level}">${esc(u["level_"+v.level])}</span></div>`).join("")}
    <dl class="info">
      <div><dt>${esc(u.macos_best)}</dt><dd>${esc(r.macos.version)}</dd></div>
      <div><dt>${esc(u.smbios)}</dt><dd>${esc(r.smbios)}</dd></div>
      <div><dt>${esc(u.boot_args)}</dt><dd><code>${esc(r.boot_args)}</code></dd></div>
    </dl>
    <p class="lede">${esc(r.macos.why)}${r.macos.alt?" · "+esc(r.macos.alt):""}</p>
    <div class="actions"><button class="get big" id="download" ${busy?"disabled":""}>
      ${esc(busy==="download"?u.downloading:u.download)}</button></div>
  </section>
  <section><div class="sec-head"><h2>${esc(u.kexts)}</h2></div>
    <ul class="list">${r.kexts.map(k=>`<li>${esc(k)}</li>`).join("")}</ul></section>
  <section><div class="sec-head"><h2>${esc(u.acpi)}</h2></div>
    <ul class="list">${r.acpi.map(k=>`<li>${esc(k)}</li>`).join("")}</ul></section>
  <section><div class="sec-head"><h2>${esc(u.bios)}</h2></div>
    <ul class="list">${r.bios.map(k=>`<li>${esc(k)}</li>`).join("")}</ul></section>
  ${usbSection()}`;
}
function usbSection(){
  const u = ui();
  return `<section><div class="sec-head"><h2>${esc(u.usb)}</h2></div>
    <ul class="list">${result.usb.map((s,i)=>`<li>${i+1}. ${esc(s)}</li>`).join("")}</ul>
  </section>`;
}
function downloadReport(){
  const blob = new Blob([result.report], {type:"text/markdown"});
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob); a.download = "report."+lang+".md"; a.click();
  URL.revokeObjectURL(a.href);
}
let modalOk = null;
function confirmModal(title, body, onOk){
  $("#mtitle").textContent=title; $("#mbody").textContent=body;
  $("#mcancel").textContent=ui().cancel; $("#mok").textContent=ui().confirm;
  modalOk=onOk; $("#modal").classList.add("show");
}
$("#mcancel").onclick=()=>$("#modal").classList.remove("show");
$("#mok").onclick=async()=>{ $("#modal").classList.remove("show");
  if (modalOk) await modalOk(); };
function confirmDownload(onDone){
  const u = ui();
  confirmModal(u.download, u.download_body, async ()=>{
    busy="download"; render();
    try{ const r = await api("/api/download", {smbios:result.smbios});
      toast(r.returncode===0 ? u.done : u.failed);
      if (r.returncode===0 && onDone) onDone();
    }catch(e){ toast(String(e.message||e)); }
    busy=""; render();
  });
}
setInterval(()=>fetch("/__ping").catch(()=>{}), 5000);
renderSide(); render();
if (location.hash !== "#demo") doDetect();
if (location.hash === "#demo"){
  hw = {cpu:"Intel Core i7-10700K", gpu:"AMD Radeon RX 6600",
        wifi:"Intel AX200", laptop:false};
  render(); doCheck();
}
</script>
</body>
</html>
"""
