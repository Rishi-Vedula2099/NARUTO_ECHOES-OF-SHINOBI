Add-Type -AssemblyName System.Drawing

$capturesDir = "C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\Reports\Captures\DCC02G_GateA"
$outPath = Join-Path $capturesDir "DCC02G_GateA_A2R2_Master_Review_Plate.png"
$artifactPath = "C:\Users\Rishi Vedula\.gemini\antigravity\brain\e7bfe4a8-64ad-419a-8219-fdb94cff68bd\DCC02G_GateA_A2R2_Master_Review_Plate.png"

# Source files
$fFront = Join-Path $capturesDir "01_Front_Orthographic_Clay.png"
$fProfile = Join-Path $capturesDir "03_Left_Profile_Clay.png"
$fThreeQ = Join-Path $capturesDir "05_Left_ThreeQuarter_Clay.png"
$fRear = Join-Path $capturesDir "02_Rear_Orthographic_Clay.png"
$fCraniumFront = Join-Path $capturesDir "09_Cranium_Silhouette_Front.png"
$fCraniumProf = Join-Path $capturesDir "10_Cranium_Silhouette_Profile.png"
$fWireFront = Join-Path $capturesDir "13_Wireframe_Diagnostic_Front.png"
$fRefSettei = "C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\ArtRevision\Naruto_Genin_Head_Revision\Ref_Naruto_Canon_Settei_Turnaround.jpg"

$imgFront = [System.Drawing.Image]::FromFile($fFront)
$imgProfile = [System.Drawing.Image]::FromFile($fProfile)
$imgThreeQ = [System.Drawing.Image]::FromFile($fThreeQ)
$imgRear = [System.Drawing.Image]::FromFile($fRear)
$imgCraniumFront = [System.Drawing.Image]::FromFile($fCraniumFront)
$imgCraniumProf = [System.Drawing.Image]::FromFile($fCraniumProf)
$imgWireFront = [System.Drawing.Image]::FromFile($fWireFront)
$imgRefSettei = [System.Drawing.Image]::FromFile($fRefSettei)

# 2560 x 1440 2K Master Canvas
$canvasW = 2560
$canvasH = 1440
$bmp = New-Object System.Drawing.Bitmap $canvasW, $canvasH
$g = [System.Drawing.Graphics]::FromImage($bmp)
$g.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
$g.PixelOffsetMode = [System.Drawing.Drawing2D.PixelOffsetMode]::HighQuality
$g.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::HighQuality

$bgDark = [System.Drawing.Color]::FromArgb(18, 18, 22)
$g.Clear($bgDark)

$colW = 640
$rowH = 720

# Top Row: Clay Renders
$g.DrawImage($imgFront, 0, 0, $colW, $rowH)
$g.DrawImage($imgProfile, $colW, 0, $colW, $rowH)
$g.DrawImage($imgThreeQ, ($colW * 2), 0, $colW, $rowH)
$g.DrawImage($imgRear, ($colW * 3), 0, $colW, $rowH)

# Bottom Row: High-Contrast Silhouettes, Wireframe & Reference
$g.DrawImage($imgCraniumFront, 0, $rowH, $colW, $rowH)
$g.DrawImage($imgCraniumProf, $colW, $rowH, $colW, $rowH)
$g.DrawImage($imgWireFront, ($colW * 2), $rowH, $colW, $rowH)
$g.DrawImage($imgRefSettei, ($colW * 3), $rowH, $colW, $rowH)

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
$brushCyan = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(100, 220, 255))
$brushYellow = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(255, 210, 80))
$brushGreen = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(100, 255, 140))
$bgLabel = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(220, 12, 12, 16))

$panels = @(
    @{ Title = "PANEL 1: FRONT ORTHOGRAPHIC CLAY"; Sub = "Compact Genin Proportions | Full Malar Cheeks | Expressive Wide Mouth"; X = 15; Y = 15; Color = $brushCyan },
    @{ Title = "PANEL 2: LEFT PROFILE ORTHOGRAPHIC CLAY"; Sub = "Straight Nose | Subtle Nasion | 14.9 deg Forehead | 115.2 deg Throat Notch"; X = $colW + 15; Y = 15; Color = $brushCyan },
    @{ Title = "PANEL 3: 3/4 PERSPECTIVE CLAY"; Sub = "Kishimoto Cheek Curve Step | Recessed Orbital Sockets | Turning Volumes"; X = ($colW * 2) + 15; Y = 15; Color = $brushCyan },
    @{ Title = "PANEL 4: REAR ORTHOGRAPHIC CLAY"; Sub = "Volumetric Parietal Dome | Deep Occiput (-8.9cm) | Symmetrical Nape"; X = ($colW * 3) + 15; Y = 15; Color = $brushCyan },
    @{ Title = "PANEL 5: HIGH-CONTRAST SILHOUETTE (FRONT)"; Sub = "Ears Hidden | Solid Black on Studio BG | Pure Cranial Envelope"; X = 15; Y = $rowH + 15; Color = $brushYellow },
    @{ Title = "PANEL 6: HIGH-CONTRAST SILHOUETTE (PROFILE)"; Sub = "Ears Hidden | Solid Black on Studio BG | Continuous Organic Outline"; X = $colW + 15; Y = $rowH + 15; Color = $brushYellow },
    @{ Title = "PANEL 7: TOPOLOGY & WIREFRAME DIAGNOSTIC"; Sub = "94.44% Quads (272 Quads, 16 Tris, 0 Ngons) | 0.000000cm Neck Deviation"; X = ($colW * 2) + 15; Y = $rowH + 15; Color = $brushGreen },
    @{ Title = "PANEL 8: CANONICAL SETTEI TURNAROUND (KISHIMOTO)"; Sub = "Target Proportions & Anatomy (Ref_Naruto_Canon_Settei_Turnaround)"; X = ($colW * 3) + 15; Y = $rowH + 15; Color = $brushGreen }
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
$bannerText = "NARUTO: ECHOES OF SHINOBI - DCC-02G GATE A (CHECKPOINT A2R2 MASTER REVIEW PLATE)"
$bannerSub = "Reference-Led Primary Sculpt Reconstruction | Kishimoto Canonical Settei Alignment | Frozen Neck Contract"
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
Write-Host "Master Review Plate saved to: $outPath"

Copy-Item $outPath $artifactPath -Force
Write-Host "Master Review Plate copied to artifact dir: $artifactPath"

# Dispose
$g.Dispose()
$bmp.Dispose()
$imgFront.Dispose()
$imgProfile.Dispose()
$imgThreeQ.Dispose()
$imgRear.Dispose()
$imgCraniumFront.Dispose()
$imgCraniumProf.Dispose()
$imgWireFront.Dispose()
$imgRefSettei.Dispose()

