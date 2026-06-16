# Local PowerShell pack: rebuild ua_poc.bfs from language0.dat using existing bfs as template
$ErrorActionPreference='Stop'
$root='D:\Flatout_UA'
$template=Join-Path $root 'ua_poc.bfs'   # existing bfs used as header template
$lang=Join-Path $root 'data\language\language0.dat'
$out=Join-Path $root 'ua_poc.bfs'
$backup=Join-Path $root 'ua_poc.partial.bfs'

$DATA_OFFSET=0x2000
$ENTRY_OFFSET=0x1F91
$UNC=$ENTRY_OFFSET+8   # 0x1F99
$CMP=$ENTRY_OFFSET+12  # 0x1F9D

$tpl=[System.IO.File]::ReadAllBytes($template)
if($tpl[0] -ne 0x62 -or $tpl[1] -ne 0x66 -or $tpl[2] -ne 0x73 -or $tpl[3] -ne 0x31){ throw "Not a bfs1 archive" }
if($tpl.Length -lt $DATA_OFFSET){ throw "Template smaller than data offset" }

if((Test-Path $out) -and -not (Test-Path $backup)){ Copy-Item $out $backup }

$payload=[System.IO.File]::ReadAllBytes($lang)

# zlib compress = 0x78 0x9C + raw DEFLATE + Adler32(big-endian)
$msd=New-Object System.IO.MemoryStream
$ds=New-Object System.IO.Compression.DeflateStream($msd,[System.IO.Compression.CompressionMode]::Compress,$true)
$ds.Write($payload,0,$payload.Length)
$ds.Close()
$deflate=$msd.ToArray()

# Adler-32
$MOD=65521; $a=1; $b=0
foreach($byte in $payload){ $a=($a+$byte)%$MOD; $b=($b+$a)%$MOD }
$adler=[byte[]]@( ([byte](($b -shr 8) -band 0xFF)), ([byte]($b -band 0xFF)), ([byte](($a -shr 8) -band 0xFF)), ([byte]($a -band 0xFF)) )

$compressed=New-Object System.Collections.Generic.List[byte]
$compressed.Add([byte]0x78); $compressed.Add([byte]0x9C)
$compressed.AddRange($deflate)
$compressed.AddRange($adler)
$comp=$compressed.ToArray()

$header=New-Object byte[] $DATA_OFFSET
[Array]::Copy($tpl,0,$header,0,$DATA_OFFSET)
[Array]::Copy([BitConverter]::GetBytes([UInt32]$payload.Length),0,$header,$UNC,4)
[Array]::Copy([BitConverter]::GetBytes([UInt32]$comp.Length),0,$header,$CMP,4)

$final=New-Object byte[] ($DATA_OFFSET + $comp.Length)
[Array]::Copy($header,0,$final,0,$DATA_OFFSET)
[Array]::Copy($comp,0,$final,$DATA_OFFSET,$comp.Length)
[System.IO.File]::WriteAllBytes($out,$final)

Write-Host "Wrote: $out"
Write-Host "Uncompressed: $($payload.Length)"
Write-Host "Compressed (zlib): $($comp.Length)"
Write-Host "Archive size: $($final.Length)"
