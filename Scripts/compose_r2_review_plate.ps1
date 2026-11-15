Add-Type -AssemblyName System.Drawing

$capturesDir = "C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\Reports\Captures\DCC03_GateR2"
$outPath = Join-Path $capturesDir "R2_11_MASTER_RECONSTRUCTION_REVIEW.png"
$artPath = "C:\Users\Rishi Vedula\.gemini\antigravity\brain\e7bfe4a8-64ad-419a-8219-fdb94cff68bd\R2_11_MASTER_RECONSTRUCTION_REVIEW.png"

$f1 = Join-Path $capturesDir "R2_01_FRONT_ORTHOGRAPHIC.png"
$f2 = Join-Path $capturesDir "R2_07_FRONT_OVERLAY_AND_DIFFERENCE.png"
$f3 = Join-Path $capturesDir "R2_02_LEFT_PROFILE_ORTHOGRAPHIC.png"
$f4 = Join-Path $capturesDir "R2_08_LEFT_PROFILE_OVERLAY_AND_DIFFERENCE.png"
$f5 = Join-Path $capturesDir "R2_04_REAR_ORTHOGRAPHIC.png"
$f6 = Join-Path $capturesDir "R2_09_REAR_OVERLAY_AND_DIFFERENCE.png"
$f7 = Join-Path $capturesDir "R2_05_LEFT_THREEQUARTER_PERSPECTIVE.png"
$f8 = Join-Path $capturesDir "R2_10_TRACING_CURVES_3D_STUDIO_SETUP.png"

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

$bgDark = [System.Drawing.Color]::FromArgb(12, 14, 18)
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
$penGrid = New-Object System.Drawing.Pen ([System.Drawing.Color]::FromArgb(60, 65, 80), 2)
$g.DrawLine($penGrid, 0, $rowH, $canvasW, $rowH)
for ($c = 1; $c -lt 4; $c++) {
    $x = $c * $colW
    $g.DrawLine($penGrid, $x, 0, $x, $canvasH)
}

# Typography
$fontTitle = New-Object System.Drawing.Font("Arial", [float]11, [System.Drawing.FontStyle]::Bold)
$fontSub = New-Object System.Drawing.Font("Arial", [float]9, [System.Drawing.FontStyle]::Regular)
$brushWhite = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::White)
$brushCyan = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(90, 220, 255))
$brushYellow = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(255, 215, 75))
$brushGreen = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(100, 255, 140))
$brushOrange = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(255, 170, 45))
$bgLabel = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(235, 10, 12, 16))

$panels = @(
    @{ Title = "PANEL 1: FRONT RECONSTRUCTED ORTHOGRAPHIC"; Sub = "Broad Upper-Face | Chubby Juvenile Cheeks | Modeled Eyeballs | Compact Chin"; X = 15; Y = 15; Color = $brushCyan },
    @{ Title = "PANEL 2: FRONT REFERENCE & TRACE OVERLAY"; Sub = "Pierrot Sheet #1 Aligned | Tracing Curve (Cyan) Matches Cheek Flare & Chin"; X = $colW + 15; Y = 15; Color = $brushYellow },
    @{ Title = "PANEL 3: LEFT PROFILE RECONSTRUCTED ORTHOGRAPHIC"; Sub = "15 deg Forehead | Nasion Notch | Anime Nose Tip (Y=12.3cm) | 115 deg Throat"; X = ($colW * 2) + 15; Y = 15; Color = $brushCyan },
    @{ Title = "PANEL 4: PROFILE REFERENCE & TRACE OVERLAY"; Sub = "Pierrot True Profile Aligned | Anterior Curve (Gold) & Posterior (Magenta)"; X = ($colW * 3) + 15; Y = 15; Color = $brushYellow },
    @{ Title = "PANEL 5: REAR RECONSTRUCTED ORTHOGRAPHIC"; Sub = "Parietal Breadth (17.6cm) | Occipital Dome | Modeled Ears | Neck Contract"; X = 15; Y = $rowH + 15; Color = $brushCyan },
    @{ Title = "PANEL 6: REAR REFERENCE & TRACE OVERLAY"; Sub = "Pierrot Rear Head Aligned | Tracing Curve (Green) Confirms Cranial Volume"; X = $colW + 15; Y = $rowH + 15; Color = $brushYellow },
    @{ Title = "PANEL 7: 3/4 TURNING VOLUME INTEGRITY"; Sub = "Deep Orbital Recesses | Natural Zygomatic Turning Plane | Integrated Muzzle"; X = ($colW * 2) + 15; Y = $rowH + 15; Color = $brushGreen },
    @{ Title = "PANEL 8: 3D TRACING CURVES & STUDIO SETUP"; Sub = "Simultaneous 3-View Hard Constraints | 17 Datums | Frozen Neck Contract PASS"; X = ($colW * 3) + 15; Y = $rowH + 15; Color = $brushOrange }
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

# Top Central Header Banner
$bannerText = "NARUTO: ECHOES OF SHINOBI - DCC-03 GATE R2: REFERENCE-LOCKED ORTHOGRAPHIC RECONSTRUCTION"
$bannerSub = "Simultaneous Front/Profile/Rear 3D Constraint | Inspectable Tracing Curves | Frozen Neck Contract (0.000000cm)"
$bFont = New-Object System.Drawing.Font("Arial", [float]13, [System.Drawing.FontStyle]::Bold)
$bsFont = New-Object System.Drawing.Font("Arial", [float]9, [System.Drawing.FontStyle]::Regular)
$bSize = $g.MeasureString($bannerText, $bFont)
$bsSize = $g.MeasureString($bannerSub, $bsFont)
$bannerBoxW = [Math]::Max($bSize.Width, $bsSize.Width) + 36
$bannerBoxH = $bSize.Height + $bsSize.Height + 14
$bannerX = ($canvasW - $bannerBoxW) / 2.0
$bannerY = 12

$brushBannerBg = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(245, 10, 12, 16))
$penBanner = New-Object System.Drawing.Pen ([System.Drawing.Color]::FromArgb(90, 220, 255), 2)
$g.FillRectangle($brushBannerBg, [float]$bannerX, [float]$bannerY, [float]$bannerBoxW, [float]$bannerBoxH)
$g.DrawRectangle($penBanner, [float]$bannerX, [float]$bannerY, [float]$bannerBoxW, [float]$bannerBoxH)

$g.DrawString($bannerText, $bFont, $brushCyan, [float]($bannerX + 18), [float]($bannerY + 6))
$g.DrawString($bannerSub, $bsFont, $brushWhite, [float]($bannerX + 18), [float]($bannerY + 6 + $bSize.Height))

# Bottom Central Verdict Badge
$footText = "GATE R2 BALD HEAD RECONSTRUCTION SUBMITTED FOR ART DIRECTION APPROVAL | HAIR & BODY GATES ON STRICT HOLD"
$fFont = New-Object System.Drawing.Font("Arial", [float]10, [System.Drawing.FontStyle]::Bold)
$fSize = $g.MeasureString($footText, $fFont)
$footBoxW = $fSize.Width + 28
$footBoxH = $fSize.Height + 10
$footX = ($canvasW - $footBoxW) / 2.0
$footY = $canvasH - $footBoxH - 12

$brushFootBg = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(245, 12, 18, 24))
$penFoot = New-Object System.Drawing.Pen ([System.Drawing.Color]::FromArgb(100, 255, 140), 2)
$g.FillRectangle($brushFootBg, [float]$footX, [float]$footY, [float]$footBoxW, [float]$footBoxH)
$g.DrawRectangle($penFoot, [float]$footX, [float]$footY, [float]$footBoxW, [float]$footBoxH)
$g.DrawString($footText, $fFont, $brushGreen, [float]($footX + 14), [float]($footY + 5))

# Save
$bmp.Save($outPath, [System.Drawing.Imaging.ImageFormat]::Png)
Write-Host "Successfully generated 2K Master Review Plate at: $outPath"

Copy-Item -Path $outPath -Destination $artPath -Force
Write-Host "Mirrored to Artifact Directory: $artPath"

# Dispose
$img1.Dispose()
$img2.Dispose()
$img3.Dispose()
$img4.Dispose()
$img5.Dispose()
$img6.Dispose()
$img7.Dispose()
$img8.Dispose()
$g.Dispose()
$bmp.Dispose()

