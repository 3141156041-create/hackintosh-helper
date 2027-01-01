# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-16c65321-7ab0fb80
"""Clean minimal desktop window for the compatibility helper.

Zero dependencies. Serves the single-file page on 127.0.0.1 and opens it
like a native app (pywebview if installed, else Edge/Chrome ``--app``
window, else default browser). Detection is read-only; the recovery
download only runs after the user confirms in the window, and goes to
the official server via the OpenCore macrecovery script — this tool
never bundles or redistributes a system image. The page pings the local
server; when the window closes the pings stop and this process exits.
"""
import json
import os
import plistlib
import platform
import shutil
import subprocess
import sys
import threading
import time
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from .app_html import HTML, UI
from .cli import config_skeleton, render as render_report
from .detect import detect, list_removable_drives
from .i18n import DEFAULT_LANG, detect_lang, normalize_lang, td
from .installer import download_recovery, recommend_macos, usb_plan
from .rules import suggest

TITLE = "Compatibility Helper"
_ICON_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024">'
    '<rect width="1024" height="1024" rx="228" fill="#64748b"/>'
    '<g stroke="#fff" stroke-width="62" stroke-linecap="round" '
    'stroke-linejoin="round"><circle cx="430" cy="380" r="130" fill="none"/>'
    '<path d="M512 512 L742 742" stroke-width="86"/></g></svg>'
)


def render_html(lang=DEFAULT_LANG):
    ui = json.dumps(UI, ensure_ascii=False).replace("</", "<\\/")
    return (HTML.replace("__UI_JSON__", ui)
                .replace("__ICON_SVG__", _ICON_SVG)
                .replace("__ICON_URI__",
                         urllib.parse.quote(_ICON_SVG, safe=""))
                .replace("__DEFAULT_LANG__", normalize_lang(lang)))


def check_payload(cpu, gpu, wifi, laptop=False, lang=DEFAULT_LANG):
    lang = normalize_lang(lang)
    cpu, gpu, wifi = (str(cpu or "")[:200], str(gpu or "")[:200],
                      str(wifi or "")[:200])
    result = suggest(cpu, gpu, wifi, bool(laptop))
    result["macos"] = recommend_macos(cpu, gpu, wifi)
    level, text = result["overall"]
    return {
        "overall_level": level,
        "overall_text": td(text, lang),
        "verdicts": [{
            "component": td(v.component, lang), "name": td(v.name, lang),
            "level": v.level, "detail": td(v.detail, lang),
            "notes": [td(n, lang) for n in v.notes],
        } for v in result["verdicts"]],
        "macos": {"version": result["macos"].get("version", ""),
                  "why": td(result["macos"].get("why", ""), lang),
                  "alt": td(result["macos"].get("alt", ""), lang)},
        "smbios": result["smbios"],
        "kexts": [td(k, lang) for k in result["kexts"]],
        "acpi": [td(a, lang) for a in result["acpi"]],
        "boot_args": result["boot_args"],
        "bios": [td(b, lang) for b in result["bios"]],
        "usb": [td(s, lang) for s in usb_plan(platform.system())],
        "report": render_report({"cpu": cpu, "gpu": gpu, "wifi": wifi},
                                result, lang),
    }


class _Server(ThreadingHTTPServer):
    daemon_threads = True
    last_ping = 0.0


def make_server(port=0, lang=DEFAULT_LANG):
    html = render_html(lang).encode("utf-8")

    class Handler(BaseHTTPRequestHandler):
        def _send(self, body, ctype="application/json", status=200):
            if isinstance(body, (dict, list)):
                body = json.dumps(body, ensure_ascii=False).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            self.server.last_ping = time.time()
            if self.path.startswith("/__ping"):
                return self._send(b"ok", "text/plain")
            if self.path in ("/", "/index.html"):
                return self._send(html, "text/html; charset=utf-8")
            if self.path == "/api/detect":
                return self._send(detect())
            if self.path == "/api/drives":
                return self._send({"drives": list_removable_drives()})
            return self._send({"error": "not found"}, status=404)

        def do_POST(self):
            self.server.last_ping = time.time()
            try:
                length = int(self.headers.get("Content-Length") or 0)
                data = json.loads(self.rfile.read(length) or b"{}")
            except Exception:
                return self._send({"error": "bad json"}, status=400)
            try:
                if self.path == "/api/check":
                    return self._send(check_payload(
                        data.get("cpu"), data.get("gpu"), data.get("wifi"),
                        data.get("laptop"), data.get("lang", DEFAULT_LANG)))
                if self.path == "/api/efi":
                    cpu = str(data.get("cpu") or "")[:200]
                    gpu = str(data.get("gpu") or "")[:200]
                    wifi = str(data.get("wifi") or "")[:200]
                    lang = normalize_lang(data.get("lang", DEFAULT_LANG))
                    result = suggest(cpu, gpu, wifi, bool(data.get("laptop")))
                    return self._send({
                        "config": plistlib.dumps(
                            config_skeleton(result, lang)).decode("utf-8"),
                        "smbios": result["smbios"],
                        "kexts": result["kexts"], "acpi": result["acpi"]})
                if self.path == "/api/download":
                    smbios = str(data.get("smbios") or "iMac20,1")[:40]
                    out = Path.home() / "hackintosh-recovery"
                    out.mkdir(parents=True, exist_ok=True)
                    cwd = os.getcwd()
                    try:
                        os.chdir(out)
                        r = download_recovery(smbios, dry_run=False)
                    finally:
                        os.chdir(cwd)
                    return self._send({"returncode": r.get("returncode", 1),
                                       "dir": str(out)})
            except Exception as exc:
                return self._send({"error": str(exc)}, status=500)
            return self._send({"error": "not found"}, status=404)

        def log_message(self, *args):
            pass

    srv = _Server(("127.0.0.1", port), Handler)
    srv.last_ping = time.time()
    return srv


def _browser_candidates():
    names = []
    if sys.platform.startswith("win"):
        roots = [os.environ.get("ProgramFiles(x86)", ""),
                 os.environ.get("ProgramFiles", ""),
                 os.environ.get("LOCALAPPDATA", "")]
        for root in roots:
            if root:
                names += [os.path.join(root, r"Microsoft\Edge\Application\msedge.exe"),
                          os.path.join(root, r"Google\Chrome\Application\chrome.exe")]
        names += ["msedge", "chrome"]
    elif sys.platform == "darwin":
        names += ["/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
                  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                  "microsoft-edge", "google-chrome"]
    else:
        names += ["microsoft-edge", "google-chrome", "google-chrome-stable",
                  "chromium", "chromium-browser", "brave-browser"]
    found = []
    for n in names:
        path = n if os.path.isfile(n) else shutil.which(n)
        if path and path not in found:
            found.append(path)
    return found


def _open_app_window(url):
    for exe in _browser_candidates():
        profile = Path.home() / ".cache" / "hackintosh-helper" / "browser-profile"
        try:
            profile.mkdir(parents=True, exist_ok=True)
            kwargs = {"stdout": subprocess.DEVNULL,
                      "stderr": subprocess.DEVNULL,
                      "stdin": subprocess.DEVNULL}
            if os.name == "nt":
                # windowed exe 无控制台句柄, 子进程继承会失败/闪黑框
                kwargs["creationflags"] = getattr(
                    subprocess, "CREATE_NO_WINDOW", 0)
            return subprocess.Popen(
                [exe, f"--app={url}", "--window-size=1180,800",
                 f"--user-data-dir={profile}", "--no-first-run",
                 "--disable-extensions"], **kwargs)
        except Exception:
            continue
    return None


def main(argv=None):
    srv = make_server(lang=detect_lang())
    url = f"http://127.0.0.1:{srv.server_address[1]}/"
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        try:
            import webview  # optional: true native window when available
            webview.create_window(TITLE, url, width=1180, height=800,
                                  min_size=(860, 560))
            webview.start()
            return 0
        except ImportError:
            pass
        proc = _open_app_window(url)
        if proc is None:
            # 没有 Edge/Chrome 时不要跳默认浏览器页签: 抛错让入口
            # 打开 Tk 原生窗口兜底 (pack_entry 已处理)。
            raise RuntimeError("no Edge/Chrome app-window browser found")
        # 等窗口心跳: 冷启动/杀毒扫描时浏览器可能 >20s 才打开页面,
        # 首个心跳前给 120s; Edge/Chrome 把 --app 转发给已运行的
        # 同 profile 进程时启动器会立刻退出, 不能据此关服务器,
        # 否则刚打开的窗口就断连。心跳停 20s 才判定窗口已关。
        started = time.time()
        first_ping = srv.last_ping
        proc_exited_at = None
        while True:
            time.sleep(1)
            now = time.time()
            seen_ping = srv.last_ping > first_ping
            if proc.poll() is not None and proc_exited_at is None:
                proc_exited_at = now
            if seen_ping and now - srv.last_ping > 20:
                break
            if not seen_ping and proc_exited_at is not None \
                    and now - proc_exited_at > 15:
                break
            if not seen_ping and now - started > 120:
                break
        return 0
    finally:
        srv.shutdown()
        srv.server_close()


def self_test():
    """Headless smoke test: page renders, check API answers; no GUI."""
    html = render_html()
    for token in ("nav_check", "doCheck", "doDetect", "/api/check",
                  "/api/detect", "/api/efi", "/api/drives", "/api/download",
                  "prefers-color-scheme", "LEVEL_COLOR"):
        assert token in html, token
    srv = make_server()
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        base = f"http://127.0.0.1:{srv.server_address[1]}"
        with urllib.request.urlopen(base + "/", timeout=10) as resp:
            assert resp.status == 200
            assert "Compatibility Helper" in resp.read().decode("utf-8")
        req = urllib.request.Request(
            base + "/api/check",
            data=json.dumps({"cpu": "Intel Core i7-10700K",
                             "gpu": "AMD Radeon RX 6600",
                             "wifi": "Intel AX200", "lang": "en"}).encode(),
            headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        assert data["overall_level"] in ("good", "fixable"), data
        assert len(data["verdicts"]) == 3 and data["kexts"]
    finally:
        srv.shutdown()
        srv.server_close()
    print("self-test ok: helper window page + check served")
    return 0


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        raise SystemExit(self_test())
    raise SystemExit(main())
