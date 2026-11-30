# Copies an HTML report to the Windows clipboard as rich HTML, so Ctrl+V in Google Docs keeps tables and colours.
# Usage: powershell -NoProfile -STA -File scripts\seo_clip.ps1 seo\reports\report-YYYY-MM-DD.html
param([Parameter(Mandatory = $true)][string]$Path)
Add-Type -AssemblyName System.Windows.Forms
$html = [System.IO.File]::ReadAllText((Resolve-Path $Path), [System.Text.Encoding]::UTF8)
$frag = $html -replace '(?s)^.*?<body>', '' -replace '(?s)</body>.*$', ''
$pre = "<html><body><!--StartFragment-->"
$post = "<!--EndFragment--></body></html>"
$enc = [System.Text.Encoding]::UTF8
$hdr = "Version:0.9`r`nStartHTML:{0:D10}`r`nEndHTML:{1:D10}`r`nStartFragment:{2:D10}`r`nEndFragment:{3:D10}`r`n"
$hlen = $enc.GetByteCount(($hdr -f 0, 0, 0, 0))
$startHtml = $hlen
$startFrag = $startHtml + $enc.GetByteCount($pre)
$endFrag = $startFrag + $enc.GetByteCount($frag)
$endHtml = $endFrag + $enc.GetByteCount($post)
$cf = ($hdr -f $startHtml, $endHtml, $startFrag, $endFrag) + $pre + $frag + $post
$data = New-Object System.Windows.Forms.DataObject
$data.SetData([System.Windows.Forms.DataFormats]::Html, $cf)
$data.SetData([System.Windows.Forms.DataFormats]::UnicodeText, ($frag -replace '<[^>]+>', ' '))
[System.Windows.Forms.Clipboard]::SetDataObject($data, $true)
"copied $($enc.GetByteCount($frag)) bytes of HTML"
