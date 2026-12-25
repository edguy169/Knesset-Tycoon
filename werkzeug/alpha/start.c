#ifndef UNICODE
#define UNICODE
#endif
#include <windows.h>
#include <wchar.h>
int WINAPI wWinMain(HINSTANCE h, HINSTANCE v, PWSTR arg, int z) {
    static wchar_t dir[32768], exe[32768], cmd[33000];
    DWORD n = GetModuleFileNameW(NULL, dir, 32000);
    while (n && dir[n - 1] != L'\\') n--;
    dir[n] = 0; wcscat(dir, L"program");
    wcscpy(exe, dir); wcscat(exe, L"\\pythonw.exe");
    if (GetFileAttributesW(exe) == INVALID_FILE_ATTRIBUTES) {
        MessageBoxW(NULL, L"The folder \"program\" is missing. Please unzip the whole download first (right click, Extract All) and start the game from there.", L"Knesset Tycoon", MB_ICONERROR); return 1; }
    wcscpy(cmd, L"\""); wcscat(cmd, exe); wcscat(cmd, L"\" -X utf8 -m spielstart");
    if (arg && wcsstr(arg, L"--browser")) wcscat(cmd, L" --browser");
    STARTUPINFOW s = {0}; PROCESS_INFORMATION p = {0}; s.cb = sizeof s;
    if (!CreateProcessW(exe, cmd, NULL, NULL, FALSE, 0, NULL, dir, &s, &p)) {
        MessageBoxW(NULL, L"The game could not start. Your antivirus program may have blocked it.", L"Knesset Tycoon", MB_ICONERROR); return 1; }
    CloseHandle(p.hThread); CloseHandle(p.hProcess); return 0;
}
