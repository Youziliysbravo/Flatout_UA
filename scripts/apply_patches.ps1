$ErrorActionPreference = 'Stop'
$root = 'D:\Flatout_UA'
$baseFile = Join-Path $root 'uk_translations.json'

function Esc([string]$s) {
  $s = $s -replace '\\','\\'
  $s = $s -replace '"','\"'
  $s = $s -replace "`r",''
  $s = $s -replace "`n",'\n'
  $s = $s -replace "`t",'\t'
  return $s
}

$base = Get-Content $baseFile -Raw -Encoding UTF8 | ConvertFrom-Json

$patchFiles = @('_patch_uk.json','_patch_uk_2.json','_patch_uk_3.json','_patch_uk_4.json','_patch_uk_5.json','_patch_uk_6.json','_patch_uk_7.json','_patch_uk_8.json','_patch_uk_9.json','_patch_uk_10.json')
$applied = 0
foreach ($pf in $patchFiles) {
  $p = Get-Content (Join-Path $root $pf) -Raw -Encoding UTF8 | ConvertFrom-Json
  foreach ($prop in $p.PSObject.Properties) {
    $id = $prop.Name
    if ($base.PSObject.Properties.Name -contains $id) {
      $base.$id = $prop.Value
    } else {
      $base | Add-Member -NotePropertyName $id -NotePropertyValue $prop.Value
    }
    $applied++
  }
}

# Emit JSON manually, preserving order and real Cyrillic
$sb = New-Object System.Text.StringBuilder
[void]$sb.Append("{`n")
$props = @($base.PSObject.Properties)
for ($i=0; $i -lt $props.Count; $i++) {
  $k = $props[$i].Name
  $v = [string]$props[$i].Value
  $line = '  "' + (Esc $k) + '": "' + (Esc $v) + '"'
  if ($i -lt $props.Count-1) { $line += ',' }
  [void]$sb.Append($line + "`n")
}
[void]$sb.Append("}`n")

$utf8 = New-Object System.Text.UTF8Encoding($false)
[System.IO.File]::WriteAllText($baseFile, $sb.ToString(), $utf8)

Write-Host "Applied patch entries: $applied"
Write-Host "Total keys now: $($props.Count)"
