// Knesset Tycoon.exe. Eigenes Fenster im Vollbild, das Spiel selbst rechnet in program\pythonw.exe und wird über WebView2 angezeigt.
// Ohne WebView2 zeigt es Edge oder Chrome als Fenster ohne Leisten, erst danach kommt der normale Browser.
#ifndef UNICODE
#define UNICODE
#endif
#define COBJMACROS
#define CINTERFACE
#include <windows.h>
#include <shlobj.h>
#include <shellapi.h>
#include <wchar.h>
#include <stdio.h>
#include "WebView2.h"
#define BLAU RGB(0, 56, 184)
#define WM_DIENST (WM_APP + 1)
#define WM_ENDE (WM_APP + 2)
#define WM_ERSATZ (WM_APP + 3)
static wchar_t ort[32768], daten[MAX_PATH * 2], url[128];
static HWND fenster; static HANDLE dienst, hin, her, job, fremd; static int port, voll = 1, ersatz;
static ICoreWebView2Controller *steuer; static ICoreWebView2 *sicht;

static void groesse(void) { RECT r; if (steuer) { GetClientRect(fenster, &r); ICoreWebView2Controller_put_Bounds(steuer, r); } }
static void vollbild(int an) {
    MONITORINFO m = {sizeof m}; GetMonitorInfoW(MonitorFromWindow(fenster, MONITOR_DEFAULTTONEAREST), &m); voll = an;
    if (an) { SetWindowLongPtrW(fenster, GWL_STYLE, WS_POPUP | WS_VISIBLE | WS_CLIPCHILDREN);
        SetWindowPos(fenster, HWND_TOP, m.rcMonitor.left, m.rcMonitor.top, m.rcMonitor.right - m.rcMonitor.left, m.rcMonitor.bottom - m.rcMonitor.top, SWP_FRAMECHANGED | SWP_SHOWWINDOW); }
    else { int b = (m.rcWork.right - m.rcWork.left) * 9 / 10, h = (m.rcWork.bottom - m.rcWork.top) * 9 / 10;
        SetWindowLongPtrW(fenster, GWL_STYLE, WS_OVERLAPPEDWINDOW | WS_VISIBLE | WS_CLIPCHILDREN);
        SetWindowPos(fenster, NULL, m.rcWork.left + b / 18, m.rcWork.top + h / 18, b, h, SWP_FRAMECHANGED | SWP_NOZORDER | SWP_SHOWWINDOW); }
    groesse();
}

// ---- Rückrufe von WebView2, ein Objekt je Art, sie leben bis zum Ende des Programms
static ULONG STDMETHODCALLTYPE eins(void *t) { (void)t; return 1; }
#define FRAGE(name, art) static HRESULT STDMETHODCALLTYPE name(void *t, REFIID i, void **o) { if (IsEqualIID(i, &IID_IUnknown) || IsEqualIID(i, &art)) { *o = t; return S_OK; } *o = NULL; return E_NOINTERFACE; }
FRAGE(frage_t, IID_ICoreWebView2AcceleratorKeyPressedEventHandler)
FRAGE(frage_s, IID_ICoreWebView2CreateCoreWebView2ControllerCompletedHandler)
FRAGE(frage_u, IID_ICoreWebView2CreateCoreWebView2EnvironmentCompletedHandler)

static HRESULT STDMETHODCALLTYPE taste(ICoreWebView2AcceleratorKeyPressedEventHandler *t, ICoreWebView2Controller *c, ICoreWebView2AcceleratorKeyPressedEventArgs *a) {
    COREWEBVIEW2_KEY_EVENT_KIND k; UINT v; (void)t; (void)c;
    ICoreWebView2AcceleratorKeyPressedEventArgs_get_KeyEventKind(a, &k); ICoreWebView2AcceleratorKeyPressedEventArgs_get_VirtualKey(a, &v);
    if (k == COREWEBVIEW2_KEY_EVENT_KIND_KEY_DOWN && v == VK_F11) { ICoreWebView2AcceleratorKeyPressedEventArgs_put_Handled(a, TRUE); PostMessageW(fenster, WM_KEYDOWN, VK_F11, 0); }
    if (k == COREWEBVIEW2_KEY_EVENT_KIND_SYSTEM_KEY_DOWN && v == VK_F4) { ICoreWebView2AcceleratorKeyPressedEventArgs_put_Handled(a, TRUE); PostMessageW(fenster, WM_CLOSE, 0, 0); }
    return S_OK;
}
static ICoreWebView2AcceleratorKeyPressedEventHandlerVtbl tasteV = {(void *)frage_t, (void *)eins, (void *)eins, taste};
static ICoreWebView2AcceleratorKeyPressedEventHandler tasteO = {&tasteV};

static HRESULT STDMETHODCALLTYPE steuer_da(ICoreWebView2CreateCoreWebView2ControllerCompletedHandler *t, HRESULT h, ICoreWebView2Controller *c) {
    ICoreWebView2Settings *s = NULL; ICoreWebView2Settings3 *s3 = NULL; EventRegistrationToken m; (void)t;
    if (ersatz) { if (c) ICoreWebView2Controller_Close(c); return S_OK; }
    if (FAILED(h) || !c) { PostMessageW(fenster, WM_ERSATZ, 0, 0); return S_OK; }
    ICoreWebView2Controller_AddRef(c); steuer = c; ICoreWebView2Controller_get_CoreWebView2(c, &sicht);
    if (SUCCEEDED(ICoreWebView2_get_Settings(sicht, &s)) && s) {
        ICoreWebView2Settings_put_AreDefaultContextMenusEnabled(s, FALSE); ICoreWebView2Settings_put_AreDevToolsEnabled(s, FALSE); ICoreWebView2Settings_put_IsStatusBarEnabled(s, FALSE);
        if (SUCCEEDED(ICoreWebView2Settings_QueryInterface(s, &IID_ICoreWebView2Settings3, (void **)&s3)) && s3) ICoreWebView2Settings3_put_AreBrowserAcceleratorKeysEnabled(s3, FALSE);
    }
    ICoreWebView2Controller_add_AcceleratorKeyPressed(c, &tasteO, &m);
    KillTimer(fenster, 1); groesse(); ICoreWebView2_Navigate(sicht, url); ICoreWebView2Controller_MoveFocus(c, COREWEBVIEW2_MOVE_FOCUS_REASON_PROGRAMMATIC);
    return S_OK;
}
static ICoreWebView2CreateCoreWebView2ControllerCompletedHandlerVtbl steuerV = {(void *)frage_s, (void *)eins, (void *)eins, steuer_da};
static ICoreWebView2CreateCoreWebView2ControllerCompletedHandler steuerO = {&steuerV};

static HRESULT STDMETHODCALLTYPE umgebung_da(ICoreWebView2CreateCoreWebView2EnvironmentCompletedHandler *t, HRESULT h, ICoreWebView2Environment *e) {
    (void)t; if (ersatz) return S_OK;
    if (FAILED(h) || !e || FAILED(ICoreWebView2Environment_CreateCoreWebView2Controller(e, fenster, &steuerO))) PostMessageW(fenster, WM_ERSATZ, 0, 0);
    return S_OK;
}
static ICoreWebView2CreateCoreWebView2EnvironmentCompletedHandlerVtbl umgebungV = {(void *)frage_u, (void *)eins, (void *)eins, umgebung_da};
static ICoreWebView2CreateCoreWebView2EnvironmentCompletedHandler umgebungO = {&umgebungV};

typedef HRESULT(STDAPICALLTYPE *ANLEGEN)(PCWSTR, PCWSTR, ICoreWebView2EnvironmentOptions *, ICoreWebView2CreateCoreWebView2EnvironmentCompletedHandler *);
static void zeigen(void) {
    wchar_t p[33000], d[MAX_PATH * 2 + 32]; HMODULE m; ANLEGEN f;
    swprintf(p, 33000, L"%ls\\WebView2Loader.dll", ort); swprintf(d, MAX_PATH * 2 + 32, L"%ls\\window", daten);
    m = LoadLibraryW(p); f = m ? (ANLEGEN)(void *)GetProcAddress(m, "CreateCoreWebView2EnvironmentWithOptions") : NULL;
    SetTimer(fenster, 1, 25000, NULL);
    if (!f || FAILED(f(NULL, d, NULL, &umgebungO))) PostMessageW(fenster, WM_ERSATZ, 0, 0);
}

// ---- Ersatz ohne WebView2
static int programm(const wchar_t *n, wchar_t *aus) {
    wchar_t k[200]; HKEY w[2] = {HKEY_CURRENT_USER, HKEY_LOCAL_MACHINE};
    swprintf(k, 200, L"SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\App Paths\\%ls", n);
    for (int i = 0; i < 2; i++) { DWORD g = MAX_PATH * 2; if (RegGetValueW(w[i], k, NULL, RRF_RT_REG_SZ, NULL, aus, &g) == ERROR_SUCCESS && GetFileAttributesW(aus) != INVALID_FILE_ATTRIBUTES) return 1; }
    return 0;
}
static DWORD WINAPI warte_fremd(void *x) { (void)x; WaitForSingleObject(fremd, INFINITE); PostMessageW(fenster, WM_ENDE, 0, 0); return 0; }
static void schluss(void);
static void ersatz_zeigen(void) {
    static wchar_t p[MAX_PATH * 2], c[4096]; STARTUPINFOW s = {sizeof s}; PROCESS_INFORMATION i;
    if (ersatz || steuer) return;
    ersatz = 1; KillTimer(fenster, 1);
    if (programm(L"msedge.exe", p) || programm(L"chrome.exe", p)) {
        swprintf(c, 4096, L"\"%ls\" --app=%ls --start-fullscreen --user-data-dir=\"%ls\\window2\" --no-first-run --no-default-browser-check --disable-extensions", p, url, daten);
        if (CreateProcessW(p, c, NULL, NULL, FALSE, 0, NULL, NULL, &s, &i)) { AssignProcessToJobObject(job, i.hProcess); fremd = i.hProcess; CloseHandle(i.hThread); ShowWindow(fenster, SW_HIDE); CloseHandle(CreateThread(NULL, 0, warte_fremd, NULL, 0, NULL)); return; }
    }
    schluss();   // im normalen Browser meldet sich die Seite selbst, das Spiel braucht dann diese Exe nicht mehr
    swprintf(p, MAX_PATH * 2, L"%ls\\pythonw.exe", ort); swprintf(c, 4096, L"\"%ls\" -X utf8 -m spielstart --browser", p);
    if (CreateProcessW(p, c, NULL, NULL, FALSE, 0, NULL, ort, &s, &i)) { CloseHandle(i.hThread); CloseHandle(i.hProcess); }
    DestroyWindow(fenster);
}

// ---- Das Spiel im Hintergrund
static DWORD WINAPI lies(void *x) {
    char b[256]; DWORD n, g = 0; (void)x;
    while (g < 255 && ReadFile(her, b + g, 1, &n, NULL) && n) { if (b[g] == '\n') { b[g] = 0; if (sscanf(b, "PORT %d", &port) == 1) PostMessageW(fenster, WM_DIENST, 0, 0); g = 0; } else g++; if (g == 255) g = 0; }
    WaitForSingleObject(dienst, INFINITE); PostMessageW(fenster, WM_ENDE, 0, 0); return 0;
}
static int starten(void) {
    static wchar_t e[33000], c[33100]; SECURITY_ATTRIBUTES a = {sizeof a, NULL, TRUE}; HANDLE r1, w1, r2, w2; STARTUPINFOW s = {sizeof s}; PROCESS_INFORMATION p; JOBOBJECT_EXTENDED_LIMIT_INFORMATION l = {0};
    swprintf(e, 33000, L"%ls\\pythonw.exe", ort); swprintf(c, 33100, L"\"%ls\" -X utf8 -m spielstart --dienst", e);
    CreatePipe(&r1, &w1, &a, 0); CreatePipe(&r2, &w2, &a, 0); SetHandleInformation(r1, HANDLE_FLAG_INHERIT, 0); SetHandleInformation(w2, HANDLE_FLAG_INHERIT, 0);
    job = CreateJobObjectW(NULL, NULL); l.BasicLimitInformation.LimitFlags = JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE; SetInformationJobObject(job, JobObjectExtendedLimitInformation, &l, sizeof l);
    s.dwFlags = STARTF_USESTDHANDLES; s.hStdInput = r2; s.hStdOutput = w1; s.hStdError = NULL;
    if (!CreateProcessW(e, c, NULL, NULL, TRUE, 0, NULL, ort, &s, &p)) return 0;
    AssignProcessToJobObject(job, p.hProcess); CloseHandle(p.hThread); CloseHandle(w1); CloseHandle(r2); dienst = p.hProcess; her = r1; hin = w2;
    CloseHandle(CreateThread(NULL, 0, lies, NULL, 0, NULL)); return 1;
}
static void schluss(void) {   // Zuleitung schließen, das Spiel sichert und beendet sich selbst
    if (hin) { CloseHandle(hin); hin = NULL; if (steuer) { ICoreWebView2Controller_Close(steuer); steuer = NULL; } ShowWindow(fenster, SW_HIDE); WaitForSingleObject(dienst, 15000); }
}

static LRESULT CALLBACK ereignis(HWND h, UINT m, WPARAM w, LPARAM l) {
    switch (m) {
    case WM_SIZE: groesse(); InvalidateRect(h, NULL, TRUE); return 0;
    case WM_MOVE: if (steuer) ICoreWebView2Controller_NotifyParentWindowPositionChanged(steuer); return 0;
    case WM_SETFOCUS: if (steuer) ICoreWebView2Controller_MoveFocus(steuer, COREWEBVIEW2_MOVE_FOCUS_REASON_PROGRAMMATIC); return 0;
    case WM_KEYDOWN: if (w == VK_F11) vollbild(!voll); return 0;
    case WM_DPICHANGED: if (!voll) { RECT *r = (RECT *)l; SetWindowPos(h, NULL, r->left, r->top, r->right - r->left, r->bottom - r->top, SWP_NOZORDER | SWP_NOACTIVATE); } return 0;
    case WM_GETMINMAXINFO: ((MINMAXINFO *)l)->ptMinTrackSize.x = 960; ((MINMAXINFO *)l)->ptMinTrackSize.y = 600; return 0;
    case WM_TIMER: case WM_ERSATZ: ersatz_zeigen(); return 0;
    case WM_DIENST: swprintf(url, 128, L"http://127.0.0.1:%d/index.html", port); zeigen(); return 0;
    case WM_PAINT: { PAINTSTRUCT p; RECT r; HDC d = BeginPaint(h, &p); GetClientRect(h, &r); FillRect(d, &p.rcPaint, (HBRUSH)GetClassLongPtrW(h, GCLP_HBRBACKGROUND));
        if (!steuer) { HFONT f = CreateFontW(-(r.bottom / 12), 0, 0, 0, FW_BOLD, 0, 0, 0, DEFAULT_CHARSET, 0, 0, CLEARTYPE_QUALITY, 0, L"Segoe UI"), v = SelectObject(d, f); SetBkMode(d, TRANSPARENT); SetTextColor(d, RGB(255, 255, 255)); DrawTextW(d, L"Knesset Tycoon", -1, &r, DT_CENTER | DT_VCENTER | DT_SINGLELINE); SelectObject(d, v); DeleteObject(f); }
        EndPaint(h, &p); return 0; }
    case WM_ENDE: if (!port) MessageBoxW(h, L"The game could not start. Please send the file log.txt, the readme says where it is.", L"Knesset Tycoon", MB_ICONERROR);   // fällt durch
    case WM_CLOSE: schluss(); DestroyWindow(h); return 0;
    case WM_ENDSESSION: if (w) schluss(); return 0;
    case WM_DESTROY: PostQuitMessage(0); return 0;
    }
    return DefWindowProcW(h, m, w, l);
}

int WINAPI wWinMain(HINSTANCE h, HINSTANCE v, PWSTR arg, int z) {
    WNDCLASSW k = {0}; MSG m; DWORD n; typedef BOOL(WINAPI * DPI)(HANDLE); DPI dpi; (void)v; (void)arg; (void)z;
    n = GetModuleFileNameW(NULL, ort, 32000); while (n && ort[n - 1] != L'\\') n--; ort[n] = 0; wcscat(ort, L"program");
    dpi = (DPI)(void *)GetProcAddress(GetModuleHandleW(L"user32"), "SetProcessDpiAwarenessContext"); if (dpi) dpi((HANDLE)-4);
    SHGetFolderPathW(NULL, CSIDL_LOCAL_APPDATA, NULL, 0, daten); wcscat(daten, L"\\Knesset-Tycoon"); CreateDirectoryW(daten, NULL);
    CoInitializeEx(NULL, COINIT_APARTMENTTHREADED);
    k.lpfnWndProc = ereignis; k.hInstance = h; k.lpszClassName = L"KnessetTycoon"; k.hIcon = LoadIconW(h, MAKEINTRESOURCEW(1)); k.hCursor = LoadCursorW(NULL, (LPCWSTR)IDC_ARROW); k.hbrBackground = CreateSolidBrush(BLAU); RegisterClassW(&k);
    fenster = CreateWindowExW(0, k.lpszClassName, L"Knesset Tycoon", WS_POPUP | WS_CLIPCHILDREN, 0, 0, 1280, 720, NULL, NULL, h, NULL);
    vollbild(1); UpdateWindow(fenster); SetForegroundWindow(fenster);
    if (!starten()) { MessageBoxW(fenster, L"The game could not start. Please unzip the whole download first (right click, Extract All) and start it from there. An antivirus program can also block it.", L"Knesset Tycoon", MB_ICONERROR); return 1; }
    while (GetMessageW(&m, NULL, 0, 0) > 0) { TranslateMessage(&m); DispatchMessageW(&m); }
    return 0;
}
