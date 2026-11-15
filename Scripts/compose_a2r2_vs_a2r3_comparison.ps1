Add-Type -AssemblyName System.Drawing

$capturesDirA2R2 = "C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\Reports\Captures\DCC02G_GateA"
$capturesDirA2R3 = "C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\Reports\Captures\DCC02G_GateA_A2R3"
$outPath = Join-Path $capturesDirA2R3 "DCC02G_GateA_A2R2_vs_A2R3_Comparison.png"
$artPath = "C:\Users\Rishi Vedula\.gemini\antigravity\brain\e7bfe4a8-64ad-419a-8219-fdb94cff68bd\DCC02G_GateA_A2R2_vs_A2R3_Comparison.png"

# Load Images
# A2R2 Images
$fFront_A2R2 = Join-Path $capturesDirA2R2 "01_Front_Orthographic_Clay.png"
$fProf_A2R2 = Join-Path $capturesDirA2R2 "03_Left_Profile_Clay.png"
$fThreeQ_A2R2 = Join-Path $capturesDirA2R2 "05_Left_ThreeQuarter_Clay.png"
$fSil_A2R2 = Join-Path $capturesDirA2R2 "09_Cranium_Silhouette_Front.png"

# A2R3 Images
$fFront_A2R3 = Join-Path $capturesDirA2R3 "01_Front_Orthographic_Clay.png"
$fProf_A2R3 = Join-Path $capturesDirA2R3 "03_Left_Profile_Clay.png"
$fThreeQ_A2R3 = Join-Path $capturesDirA2R3 "05_Left_ThreeQuarter_Clay.png"
$fSil_A2R3 = Join-Path $capturesDirA2R3 "09_Cranium_Silhouette_Front.png"

$imgFront_A2R2 = [System.Drawing.Image]::FromFile($fFront_A2R2)
$imgProf_A2R2 = [System.Drawing.Image]::FromFile($fProf_A2R2)
$imgThreeQ_A2R2 = [System.Drawing.Image]::FromFile($fThreeQ_A2R2)
$imgSil_A2R2 = [System.Drawing.Image]::FromFile($fSil_A2R2)

$imgFront_A2R3 = [System.Drawing.Image]::FromFile($fFront_A2R3)
$imgProf_A2R3 = [System.Drawing.Image]::FromFile($fProf_A2R3)
$imgThreeQ_A2R3 = [System.Drawing.Image]::FromFile($fThreeQ_A2R3)
$imgSil_A2R3 = [System.Drawing.Image]::FromFile($fSil_A2R3)

# 2560 x 1440 Canvas
$canvasW = 2560
$canvasH = 1440
$bmp = New-Object System.Drawing.Bitmap $canvasW, $canvasH
$g = [System.Drawing.Graphics]::FromImage($bmp)
$g.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
$g.PixelOffsetMode = [System.Drawing.Drawing2D.PixelOffsetMode]::HighQuality
$g.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::HighQuality

$bgDark = [System.Drawing.Color]::FromArgb(18, 18, 22)
$g.Clear($bgDark)

# Layout: 4 columns x 2 rows
# Row 0: Clay Views (Col 0: A2R2 Front, Col 1: A2R3 Front, Col 2: A2R2 Profile, Col 3: A2R3 Profile)
# Row 1: Col 0: A2R2 3/4, Col 1: A2R3 3/4, Col 2: A2R2 Silhouette, Col 3: A2R3 Silhouette
$colW = 640
$rowH = 720

# Row 0
$g.DrawImage($imgFront_A2R2, 0, 0, $colW, $rowH)
$g.DrawImage($imgFront_A2R3, $colW, 0, $colW, $rowH)
$g.DrawImage($imgProf_A2R2, ($colW * 2), 0, $colW, $rowH)
$g.DrawImage($imgProf_A2R3, ($colW * 3), 0, $colW, $rowH)

# Row 1
$g.DrawImage($imgThreeQ_A2R2, 0, $rowH, $colW, $rowH)
$g.DrawImage($imgThreeQ_A2R3, $colW, $rowH, $colW, $rowH)
$g.DrawImage($imgSil_A2R2, ($colW * 2), $rowH, $colW, $rowH)
$g.DrawImage($imgSil_A2R3, ($colW * 3), $rowH, $colW, $rowH)

# Grid lines
$penGrid = New-Object System.Drawing.Pen ([System.Drawing.Color]::FromArgb(65, 65, 75), 2)
$g.DrawLine($penGrid, 0, $rowH, $canvasW, $rowH)
for ($c = 1; $c -lt 4; $c++) {
    $x = $c * $colW
    $g.DrawLine($penGrid, $x, 0, $x, $canvasH)
}

# Typography
$fontTitle = New-Object System.Drawing.Font("Arial", [float]11, [System.Drawing.FontStyle]::Bold)
$fontSub = New-Object System.Drawing.Font("Arial", [float]9, [System.Drawing.FontStyle]::Regular)
$brushWhite = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::White)
$brushRed = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(255, 100, 100))
$brushGreen = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(100, 255, 140))
$brushYellow = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(255, 210, 80))
$bgLabel = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(225, 12, 12, 16))

$panels = @(
    @{ Title = "A2R2 FRONT CLAY (DEFECTIVE)"; Sub = "Narrow Cranial Capsule | Underdeveloped Malar Cheeks"; X = 15; Y = 15; Color = $brushRed },
    @{ Title = "A2R3 FRONT CLAY (REMEDIATED)"; Sub = "Parietal Width: 17.6cm | Plump Malar Cheeks: 15.6cm | Compact Chin"; X = $colW + 15; Y = 15; Color = $brushGreen },
    @{ Title = "A2R2 LEFT PROFILE (DEFECTIVE)"; Sub = "Angular Mid-Face Steps | Inconsistent Nasal/Mouth Angles"; X = ($colW * 2) + 15; Y = 15; Color = $brushRed },
    @{ Title = "A2R3 LEFT PROFILE (REMEDIATED)"; Sub = "Straight 29.4 deg Nose | Smooth Forehead Arc | 115 deg Throat Sweep"; X = ($colW * 3) + 15; Y = 15; Color = $brushGreen },
    @{ Title = "A2R2 3/4 CLAY (DEFECTIVE)"; Sub = "Tubular Facial Mass | Weak Orbital Bed Recession"; X = 15; Y = $rowH + 15; Color = $brushRed },
    @{ Title = "A2R3 3/4 CLAY (REMEDIATED)"; Sub = "Defined Zygomatic Projection | Recessed Eye Sockets | Full Volume Turning"; X = $colW + 15; Y = $rowH + 15; Color = $brushGreen },
    @{ Title = "A2R2 SILHOUETTE (DEFECTIVE)"; Sub = "Elongated Oval Cranium | Narrow Temple Silhouette"; X = ($colW * 2) + 15; Y = $rowH + 15; Color = $brushRed },
    @{ Title = "A2R3 SILHOUETTE (REMEDIATED)"; Sub = "Authentic Diamond-Compatible Head Silhouette | Wide Temples"; X = ($colW * 3) + 15; Y = $rowH + 15; Color = $brushGreen }
)

foreach ($p in $panels) {
    $tSize = $g.MeasureString($p.Title, $fontTitle)
    $sSize = $g.MeasureString($p.Sub, $fontSub)
    $boxW = [Math]::Max($tSize.Width, $sSize.Width) + 18
    $boxH = $tSize.Height + $sSize.Height + 10
    
    $g.FillRectangle($bgLabel, [float]$p.X, [float]$p.Y, [float]$boxW, [float]$boxH)
    $g.DrawRectangle($penGrid, [float]$p.X, [float]$p.Y, [float]$boxW, [float]$boxH)
    
    $g.DrawString($p.Title, $fontTitle, $p.Color, [float]($p.X + 8), [float]($p.Y + 4))
    $g.DrawString($p.Sub, $fontSub, $brushWhite, [float]($p.X + 8), [float]($p.Y + 4 + $tSize.Height))
}

# Central Banner
$bannerText = "NARUTO: ECHOES OF SHINOBI - CHECKPOINT COMPARISON: A2R2 (DEFECTIVE) VS A2R3 (REMEDIATED)"
$bannerSub = "Side-by-Side Remediation Audit | Resolution of VF-024 (Tall Capsule & Angular Profile Steps) | 100% Neck Boundary Pass"
$bFont = New-Object System.Drawing.Font("Arial", [float]13, [System.Drawing.FontStyle]::Bold)
$bsFont = New-Object System.Drawing.Font("Arial", [float]9, [System.Drawing.FontStyle]::Regular)
$bSize = $g.MeasureString($bannerText, $bFont)
$bsSize = $g.MeasureString($bannerSub, $bsFont)

$bW = [Math]::Max($bSize.Width, $bsSize.Width) + 40
$bH = $bSize.Height + $bsSize.Height + 16
$bX = ($canvasW - $bW) / 2
$bY = $rowH - ($bH / 2)

$brushBannerBg = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(240, 10, 10, 14))
$penBanner = New-Object System.Drawing.Pen ([System.Drawing.Color]::FromArgb(255, 160, 40), 2)

$g.FillRectangle($brushBannerBg, [float]$bX, [float]$bY, [float]$bW, [float]$bH)
$g.DrawRectangle($penBanner, [float]$bX, [float]$bY, [float]$bW, [float]$bH)

$brushOrange = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(255, 175, 45))
$g.DrawString($bannerText, $bFont, $brushOrange, [float]($bX + 20), [float]($bY + 6))
$g.DrawString($bannerSub, $bsFont, $brushWhite, [float]($bX + 20), [float]($bY + 8 + $bSize.Height))

# Save
$bmp.Save($outPath, [System.Drawing.Imaging.ImageFormat]::Png)
Copy-Item $outPath $artPath -Force
Write-Host "A2R2 vs A2R3 Comparison Plate saved to: $outPath"

$g.Dispose()
$bmp.Dispose()
$imgFront_A2R2.Dispose()
$imgProf_A2R2.Dispose()
$imgThreeQ_A2R2.Dispose()
$imgSil_A2R2.Dispose()
$imgFront_A2R3.Dispose()
$imgProf_A2R3.Dispose()
$imgThreeQ_A2R3.Dispose()
$imgSil_A2R3.Dispose()

