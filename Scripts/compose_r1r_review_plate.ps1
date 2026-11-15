Add-Type -AssemblyName System.Drawing

$capturesDir = "C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\Reports\Captures\DCC03_GateR1R"
$outPath = Join-Path $capturesDir "R1R_MASTER_CALIBRATION_REVIEW.png"
$artPath = "C:\Users\Rishi Vedula\.gemini\antigravity\brain\e7bfe4a8-64ad-419a-8219-fdb94cff68bd\R1R_MASTER_CALIBRATION_REVIEW.png"

$f1 = Join-Path $capturesDir "R1R_FRONT_REFERENCE_ONLY.png"
$f2 = Join-Path $capturesDir "R1R_FRONT_MODEL_AND_REFERENCE.png"
$f3 = Join-Path $capturesDir "R1R_SIDE_REFERENCE_ONLY.png"
$f4 = Join-Path $capturesDir "R1R_SIDE_MODEL_AND_REFERENCE.png"
$f5 = Join-Path $capturesDir "R1R_REAR_REFERENCE_ONLY.png"
$f6 = Join-Path $capturesDir "R1R_THREEQUARTER_REFERENCE_AND_MODEL.png"
$f7 = Join-Path $capturesDir "R1R_REFERENCE_PLANE_ORIENTATION_DIAGNOSTIC.png"
$f8 = Join-Path $capturesDir "R1R_CAMERA_ALIGNMENT_DIAGNOSTIC.png"

$img1 = [System.Drawing.Image]::FromFile($f1)
$img2 = [System.Drawing.Image]::FromFile($f2)
$img3 = [System.Drawing.Image]::FromFile($f3)
$img4 = [System.Drawing.Image]::FromFile($f4)
$img5 = [System.Drawing.Image]::FromFile($f5)
$img6 = [System.Drawing.Image]::FromFile($f6)
$img7 = [System.Drawing.Image]::FromFile($f7)
$img8 = [System.Drawing.Image]::FromFile($f8)

$canvasW = 2560
$canvasH = 1440
$bmp = New-Object System.Drawing.Bitmap $canvasW, $canvasH
$g = [System.Drawing.Graphics]::FromImage($bmp)
$g.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
$g.PixelOffsetMode = [System.Drawing.Drawing2D.PixelOffsetMode]::HighQuality
$g.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::HighQuality

$bgDark = [System.Drawing.Color]::FromArgb(16, 16, 20)
$g.Clear($bgDark)

$colW = 640
$rowH = 720

# Row 0
$g.DrawImage($img1, 0, 0, $colW, $rowH)
$g.DrawImage($img2, $colW, 0, $colW, $rowH)
$g.DrawImage($img3, ($colW * 2), 0, $colW, $rowH)
$g.DrawImage($img4, ($colW * 3), 0, $colW, $rowH)

# Row 1
$g.DrawImage($img5, 0, $rowH, $colW, $rowH)
$g.DrawImage($img6, $colW, $rowH, $colW, $rowH)
$g.DrawImage($img7, ($colW * 2), $rowH, $colW, $rowH)
$g.DrawImage($img8, ($colW * 3), $rowH, $colW, $rowH)

# Dividing lines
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
    @{ Title = "PANEL 1: FRONT REFERENCE ONLY (UPRIGHT)"; Sub = "Pierrot Model Sheet 846x846 | 42x42cm Vertical Quad | Datum Levels"; X = 15; Y = 15; Color = $brushCyan },
    @{ Title = "PANEL 2: FRONT MODEL & REFERENCE AUDIT"; Sub = "A2R3 Ghost Overlaid | Direct Verification of Cranium & Cheek Alignment"; X = $colW + 15; Y = 15; Color = $brushYellow },
    @{ Title = "PANEL 3: SIDE PROFILE REFERENCE ONLY (UPRIGHT)"; Sub = "Pierrot True Profile 1024x1024 | 42x42cm Vertical Quad | Forehead & Nose Arc"; X = ($colW * 2) + 15; Y = 15; Color = $brushCyan },
    @{ Title = "PANEL 4: SIDE PROFILE MODEL & REFERENCE AUDIT"; Sub = "A2R3 Ghost Overlaid | Exposes Nasion & Submental Profile Discrepancies"; X = ($colW * 3) + 15; Y = 15; Color = $brushYellow },
    @{ Title = "PANEL 5: REAR REFERENCE ONLY (UPRIGHT)"; Sub = "Pierrot Rear 736x698 | Aspect 1.0544 Preserved (44.3x42cm) | Occiput Envelope"; X = 15; Y = $rowH + 15; Color = $brushCyan },
    @{ Title = "PANEL 6: 3/4 REFERENCE & MODEL VIEWPORT"; Sub = "Storm Connections 3D 756x754 | Angled Comparison at Matching 40.9 deg"; X = $colW + 15; Y = $rowH + 15; Color = $brushGreen },
    @{ Title = "PANEL 7: 3D STUDIO REFERENCE PLANE ORIENTATION"; Sub = "Verified Vertical Planes (No Edge-On Compression) | Blender 4.2 LTS Setup"; X = ($colW * 2) + 15; Y = $rowH + 15; Color = $brushGreen },
    @{ Title = "PANEL 8: CAMERA ALIGNMENT & SIGHTLINE DIAGNOSTIC"; Sub = "Direct Perpendicular Camera Sightlines (dot=-1.0000) | Datum Grid Rings"; X = ($colW * 3) + 15; Y = $rowH + 15; Color = $brushOrange }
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
$bannerText = "NARUTO: ECHOES OF SHINOBI - GATE R1R: REMEDIATED REFERENCE PLANE & CAMERA CALIBRATION REVIEW"
$bannerSub = "Elimination of Edge-On Plane Defects | Upright Vertical Quads (42x42cm) | Direct Orthogonal Camera Alignment"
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
Write-Host "R1R Master Calibration Review Plate saved to: $outPath"

$g.Dispose()
$bmp.Dispose()
$img1.Dispose()
$img2.Dispose()
$img3.Dispose()
$img4.Dispose()
$img5.Dispose()
$img6.Dispose()
$img7.Dispose()
$img8.Dispose()

