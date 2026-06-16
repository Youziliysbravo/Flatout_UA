# Local PowerShell build: overlay uk_translations.json onto base language0.dat
# ASCII-only source to avoid PS 5.1 encoding issues.
$ErrorActionPreference='Stop'
$root='D:\Flatout_UA'
$base=Join-Path $root 'data\language\language0.dat'
$tr=Join-Path $root 'uk_translations.json'
$out=$base

# Font fallback (same mapping as build_ua_poc.py USE_FONT_FALLBACK=True)
# source ukrainian-only letters -> safe substitutes
$src=[char[]]@(
  [char]0x0406, [char]0x0456,  # I i (Ukrainian I)
  [char]0x0407, [char]0x0457,  # Yi yi
  [char]0x0404, [char]0x0454,  # Ye ye
  [char]0x0490, [char]0x0491   # G g (ghe upturn)
)
$dst=[char[]]@(
  [char]0x0049, [char]0x0069,  # Latin I i
  [char]0x0049, [char]0x0069,  # Latin I i
  [char]0x0415, [char]0x0435,  # Cyrillic E e
  [char]0x0413, [char]0x0433   # Cyrillic G g
)
function Fallback([string]$s){
  for($k=0;$k -lt $src.Length;$k++){ $s=$s.Replace($src[$k],$dst[$k]) }
  return $s
}

$bytes=[System.IO.File]::ReadAllBytes($base)
$count=[BitConverter]::ToUInt32($bytes,0)
$strings=New-Object System.Collections.ArrayList
for($i=0;$i -lt $count;$i++){
  $off=[BitConverter]::ToUInt32($bytes,4+$i*8)
  $len=[BitConverter]::ToUInt32($bytes,4+$i*8+4)
  [void]$strings.Add([System.Text.Encoding]::Unicode.GetString($bytes,$off,$len*2))
}

$trans=Get-Content $tr -Raw -Encoding UTF8 | ConvertFrom-Json
$changed=0
foreach($p in $trans.PSObject.Properties){
  $idx=[int]$p.Name
  if($idx -ge 0 -and $idx -lt $strings.Count){
    $strings[$idx]=Fallback ([string]$p.Value)
    $changed++
  }
}

$enc=[System.Text.Encoding]::Unicode
$n=$strings.Count
$headerSize=4+$n*8
$ms=New-Object System.IO.MemoryStream
$bw=New-Object System.IO.BinaryWriter($ms)
$bw.Write([UInt32]$n)
$offset=$headerSize
$encoded=@()
for($i=0;$i -lt $n;$i++){
  $e=$enc.GetBytes([string]$strings[$i])
  $encoded += ,$e
  $bw.Write([UInt32]$offset)
  $bw.Write([UInt32]([string]$strings[$i]).Length)
  $offset += $e.Length + 2
}
foreach($e in $encoded){ $bw.Write($e); $bw.Write([byte]0); $bw.Write([byte]0) }
$bw.Flush()
[System.IO.File]::WriteAllBytes($out,$ms.ToArray())
$bw.Close()

Write-Host "Wrote: $out"
Write-Host "Rows: $n"
Write-Host "Changed: $changed"
Write-Host "Size: $((Get-Item $out).Length)"
