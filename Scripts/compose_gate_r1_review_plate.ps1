Add-Type -AssemblyName System.Drawing

$capturesDir = "C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\Reports\Captures\DCC03_GateR1"
$outPath = Join-Path $capturesDir "DCC03_GateR1_Master_Calibration_Review_Plate.png"
$artPath = "C:\Users\Rishi Vedula\.gemini\antigravity\brain\e7bfe4a8-64ad-419a-8219-fdb94cff68bd\GATE_R1_Master_Calibration_Review_Plate.png"

# Source files
$fFront = Join-Path $capturesDir "01_Front_Calibrated_Plane.png"
$fSide = Join-Path $capturesDir "02_Side_Calibrated_Plane.png"
$fRear = Join-Path $capturesDir "03_Rear_Calibrated_Plane.png"
$fThreeQ = Join-Path $capturesDir "04_ThreeQuarter_Viewport_Setup.png"
$fStudio = Join-Path $capturesDir "05_Studio_Overview_3D.png"
$fFull = Join-Path $capturesDir "06_FullBody_Turnaround_Calibration.png"
$fGhostFront = Join-Path $capturesDir "07_A2R3_Ghost_Discrepancy_Front.png"
$fGhostSide = Join-Path $capturesDir "08_A2R3_Ghost_Discrepancy_Profile.png"

$imgFront = [System.Drawing.Image]::FromFile($fFront)
$imgSide = [System.Drawing.Image]::FromFile($fSide)
$imgRear = [System.Drawing.Image]::FromFile($fRear)
$imgThreeQ = [System.Drawing.Image]::FromFile($fThreeQ)
$imgStudio = [System.Drawing.Image]::FromFile($fStudio)
$imgFull = [System.Drawing.Image]::FromFile($fFull)
$imgGhostFront = [System.Drawing.Image]::FromFile($fGhostFront)
$imgGhostSide = [System.Drawing.Image]::FromFile($fGhostSide)

# 2560 x 1440 Master Canvas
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

# Row 0: Calibrated Head Planes
$g.DrawImage($imgFront, 0, 0, $colW, $rowH)
$g.DrawImage($imgSide, $colW, 0, $colW, $rowH)
$g.DrawImage($imgRear, ($colW * 2), 0, $colW, $rowH)
$g.DrawImage($imgThreeQ, ($colW * 3), 0, $colW, $rowH)

# Row 1: Studio Setup, Full-Body Scale & Ghost Discrepancy Audits
$g.DrawImage($imgStudio, 0, $rowH, $colW, $rowH)
$g.DrawImage($imgFull, $colW, $rowH, $colW, $rowH)
$g.DrawImage($imgGhostFront, ($colW * 2), $rowH, $colW, $rowH)
$g.DrawImage($imgGhostSide, ($colW * 3), $rowH, $colW, $rowH)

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
$brushOrange = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(255, 175, 45))
$bgLabel = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(225, 12, 12, 16))

$panels = @(
    @{ Title = "PANEL 1: FRONT CALIBRATED REFERENCE PLANE"; Sub = "Pierrot Model Sheet | Datum Lines: Eyes (122cm), Chin (112.4cm), Neck (104cm)"; X = 15; Y = 15; Color = $brushCyan },
    @{ Title = "PANEL 2: SIDE PROFILE CALIBRATED PLANE"; Sub = "Pierrot True Profile | Matching Elevation: 14.0 deg Slope, 29.4 deg Nose Bridge"; X = $colW + 15; Y = 15; Color = $brushCyan },
    @{ Title = "PANEL 3: REAR CALIBRATED PLANE"; Sub = "Pierrot Rear Sheet | Parietal Envelope & Occiput Curvature Registration"; X = ($colW * 2) + 15; Y = 15; Color = $brushCyan },
    @{ Title = "PANEL 4: 3/4 CALIBRATED VIEWPORT"; Sub = "Spatial Alignment & Orthogonal Intersections in 3D Space"; X = ($colW * 3) + 15; Y = 15; Color = $brushCyan },
    @{ Title = "PANEL 5: 3D STUDIO SPATIAL OVERVIEW"; Sub = "Orthogonal Planes, Ground Plane (0.0cm), Datum Grid & Cameras"; X = 15; Y = $rowH + 15; Color = $brushGreen },
    @{ Title = "PANEL 6: FULL-BODY PROPORTION TURNAROUND"; Sub = "Canonical 1:5.4 Genin Proportions on 145.30cm Total Height"; X = $colW + 15; Y = $rowH + 15; Color = $brushGreen },
    @{ Title = "PANEL 7: A2R3 GHOST DISCREPANCY AUDIT (FRONT)"; Sub = "Wireframe Ghost Overlaid on Reference Sheet (Exposes Silhouette Gap)"; X = ($colW * 2) + 15; Y = $rowH + 15; Color = $brushOrange },
    @{ Title = "PANEL 8: A2R3 GHOST DISCREPANCY AUDIT (PROFILE)"; Sub = "Wireframe Ghost Overlaid on Profile Sheet (Exposes Midface & Occiput Gap)"; X = ($colW * 3) + 15; Y = $rowH + 15; Color = $brushOrange }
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
$bannerText = "NARUTO: ECHOES OF SHINOBI - GATE R1: CALIBRATED MULTI-VIEW REFERENCE SCENE SETUP"
$bannerSub = "Reference-First Reconstruction Branch (DCC_03) | Pierrot Canonical Settei Calibration | Frozen Neck Contract (Z=104cm)"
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

$g.DrawString($bannerText, $bFont, $brushOrange, [float]($bX + 20), [float]($bY + 6))
$g.DrawString($bannerSub, $bsFont, $brushWhite, [float]($bX + 20), [float]($bY + 8 + $bSize.Height))

# Save
$bmp.Save($outPath, [System.Drawing.Imaging.ImageFormat]::Png)
Copy-Item $outPath $artPath -Force
Write-Host "Gate R1 Master Calibration Review Plate saved to: $outPath"

$g.Dispose()
$bmp.Dispose()
$imgFront.Dispose()
$imgSide.Dispose()
$imgRear.Dispose()
$imgThreeQ.Dispose()
$imgStudio.Dispose()
$imgFull.Dispose()
$imgGhostFront.Dispose()
$imgGhostSide.Dispose()

