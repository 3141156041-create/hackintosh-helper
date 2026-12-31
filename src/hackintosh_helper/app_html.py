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
UI = {lang: dict(zip(_KEYS, row)) for lang, row in _ROWS.items()}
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
    main.innerHTML = `<div class="page"><h1>${esc(u.guide_title)}</h1>
      <p class="lede">${esc(u.guide_body)}</p>
      ${result ? usbSection() : ""}</div>`;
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
  $("#detect").onclick = async ()=>{ sync(); busy="detect"; render();
    try{ const d = await api("/api/detect");
      hw.cpu = d.cpu||hw.cpu; hw.gpu = d.gpu||hw.gpu; hw.wifi = d.wifi||hw.wifi;
    }catch(e){ toast(String(e.message||e)); }
    busy=""; render(); };
  $("#check").onclick = ()=>{ sync(); doCheck(); };
  const rp = $("#report"); if (rp) rp.onclick = downloadReport;
  const dl = $("#download"); if (dl) dl.onclick = confirmDownload;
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
function confirmDownload(){
  const u = ui();
  confirmModal(u.download, u.download_body, async ()=>{
    busy="download"; render();
    try{ const r = await api("/api/download", {smbios:result.smbios});
      toast(r.returncode===0 ? u.done : u.failed);
    }catch(e){ toast(String(e.message||e)); }
    busy=""; render();
  });
}
setInterval(()=>fetch("/__ping").catch(()=>{}), 5000);
renderSide(); render();
if (location.hash === "#demo"){
  hw = {cpu:"Intel Core i7-10700K", gpu:"AMD Radeon RX 6600",
        wifi:"Intel AX200", laptop:false};
  render(); doCheck();
}
</script>
</body>
</html>
"""
