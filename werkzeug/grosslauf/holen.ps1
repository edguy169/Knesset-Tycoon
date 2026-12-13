# Holt den neuesten Stand des Spiels (Zweig fable) von GitHub, nur die Dateien, die das Spiel braucht (ohne uebergabe).
# Wird von "Grosslauf starten" aufgerufen. Schreibt stand.txt und ordner.txt in den aktuellen Ordner.
$ErrorActionPreference = 'Stop'
$ProgressPreference = 'SilentlyContinue'
[Net.ServicePointManager]::SecurityProtocol = 'Tls12'
$repo = 'edguy169/Knesset-Tycoon'
$h = @{ 'User-Agent' = 'grosslauf' }

$c = Invoke-RestMethod -Uri "https://api.github.com/repos/$repo/commits/fable" -Headers $h
$sha = $c.sha
$kurz = $sha.Substring(0, 7)
$ziel = Join-Path $PWD "spiel_$kurz"

if (-not (Test-Path (Join-Path $ziel 'fertig.txt'))) {
    $top = Invoke-RestMethod -Uri "https://api.github.com/repos/$repo/git/trees/$($c.commit.tree.sha)" -Headers $h
    $dateien = @()
    foreach ($e in $top.tree) {
        if ($e.path -eq 'uebergabe') { continue }
        if ($e.type -eq 'blob') { $dateien += $e.path }
        elseif ($e.type -eq 'tree') {
            $t = Invoke-RestMethod -Uri "https://api.github.com/repos/$repo/git/trees/$($e.sha)?recursive=1" -Headers $h
            foreach ($x in $t.tree) { if ($x.type -eq 'blob') { $dateien += ($e.path + '/' + $x.path) } }
        }
    }
    Write-Host "  Lade $($dateien.Count) Dateien (Stand fable $kurz) ..."
    foreach ($d in $dateien) {
        $url = "https://raw.githubusercontent.com/$repo/$sha/" + $d
        $pfad = Join-Path $ziel ($d -replace '/', '\')
        New-Item -ItemType Directory -Force -Path (Split-Path $pfad) | Out-Null
        Invoke-WebRequest -Uri $url -OutFile $pfad -UseBasicParsing
    }
    [IO.File]::WriteAllText((Join-Path $ziel 'fertig.txt'), $sha)
} else {
    Write-Host "  Stand fable $kurz ist schon da"
}
[IO.File]::WriteAllText((Join-Path $PWD 'stand.txt'), ('fable ' + $kurz + ' (' + $c.commit.committer.date + ')'))
[IO.File]::WriteAllText((Join-Path $PWD 'ordner.txt'), $ziel)
