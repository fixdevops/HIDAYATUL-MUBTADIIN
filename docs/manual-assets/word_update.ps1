param(
    [Parameter(Mandatory=$true)][string]$Docx,
    [string]$Pdf = ""
)
$ErrorActionPreference = "Stop"
$word = $null
$doc = $null
try {
    $docxPath = (Resolve-Path $Docx).Path
    if ([string]::IsNullOrWhiteSpace($Pdf)) {
        $Pdf = [System.IO.Path]::ChangeExtension($docxPath, ".pdf")
    }
    $pdfPath = [System.IO.Path]::GetFullPath($Pdf)
    if (Test-Path $pdfPath) { Remove-Item $pdfPath -Force }

    $word = New-Object -ComObject Word.Application
    $word.Visible = $false
    $word.DisplayAlerts = 0
    $doc = $word.Documents.Open($docxPath, $false, $false)

    # Perbarui seluruh field: nomor halaman, caption, daftar isi/gambar/tabel.
    $doc.Fields.Update() | Out-Null
    foreach ($field in $doc.Fields) { $field.Update() | Out-Null }
    for ($i = 1; $i -le $doc.TablesOfContents.Count; $i++) { $doc.TablesOfContents.Item($i).Update() }
    for ($i = 1; $i -le $doc.TablesOfFigures.Count; $i++) { $doc.TablesOfFigures.Item($i).Update() }
    $doc.Repaginate()

    $doc.Save()

    $pages = $doc.ComputeStatistics(2)
    $words = $doc.ComputeStatistics(0)
    $doc.ExportAsFixedFormat($pdfPath, 17, $false, 0, 0, 0, 0, 0, $true, $true, 1, $true, $true, $false)

    Write-Output "PAGES=$pages"
    Write-Output "WORDS=$words"
    Write-Output "PDF=$pdfPath"
}
finally {
    if ($doc -ne $null) { $doc.Close($false) | Out-Null }
    if ($word -ne $null) { $word.Quit() | Out-Null }
    [System.Runtime.Interopservices.Marshal]::ReleaseComObject($word) | Out-Null
    [GC]::Collect()
    [GC]::WaitForPendingFinalizers()
}
