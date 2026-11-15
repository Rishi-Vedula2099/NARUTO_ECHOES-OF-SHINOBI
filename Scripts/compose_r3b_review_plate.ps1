Add-Type -AssemblyName System.Drawing

$capturesDir = "C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\Reports\Captures\DCC03_GateR3B"
$outPath = Join-Path $capturesDir "R3B_15_MASTER_RECONSTRUCTION_REVIEW.png"
$artPath = "C:\Users\Rishi Vedula\.gemini\antigravity\brain\e7bfe4a8-64ad-419a-8219-fdb94cff68bd\R3B_15_MASTER_RECONSTRUCTION_REVIEW.png"

$f1 = Join-Path $capturesDir "R3B_01_FRONT_ORTHOGRAPHIC.png"
$f2 = Join-Path $capturesDir "R3B_12_FRONT_REFERENCE_OVERLAY.png"
$f3 = Join-Path $capturesDir "R3B_02_LEFT_PROFILE_ORTHOGRAPHIC.png"
$f4 = Join-Path $capturesDir "R3B_13_LEFT_PROFILE_REFERENCE_OVERLAY.png"
$f5 = Join-Path $capturesDir "R3B_05_LEFT_THREEQUARTER_PERSPECTIVE.png"
$f6 = Join-Path $capturesDir "R3B_07_FACE_CLOSEUP.png"
$f7 = Join-Path $capturesDir "R3B_08_HAIR_CONSTRUCTION_CLOSEUP.png"
$f8 = Join-Path $capturesDir "R3B_11_WIREFRAME_TOPOLOGY_INSPECTION.png"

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

$bgDark = [System.Drawing.Color]::FromArgb(10, 12, 16)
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
    @{ Title = "PANEL 1: FRONT AUTHORED CHARACTER CONSTRUCTION"; Sub = "Broad Sculpted Manga Locks | Fitted Headband | Youthful Chubby Cheeks | Fleece Torus Collar"; X = 15; Y = 15; Color = $brushCyan },
    @{ Title = "PANEL 2: 1:1 CANONICAL FRONT SETTEI OVERLAY"; Sub = "Pierrot Settei 2006.7.24 1:1 Aligned | Eyes, Nose, Mouth, Cheeks & Hair Contour Verified"; X = $colW + 15; Y = 15; Color = $brushYellow },
    @{ Title = "PANEL 3: LEFT TRUE PROFILE SILHOUETTE & RHYTHM"; Sub = "Triangular Anime Nose (Y=12.27) | Modeled Lips & Chin | Neck Flow & Ribbon Ties"; X = ($colW * 2) + 15; Y = 15; Color = $brushCyan },
    @{ Title = "PANEL 4: 1:1 CANONICAL PROFILE SETTEI OVERLAY"; Sub = "Pierrot Profile Settei 1:1 Aligned | Forehead Slope, Nose Tip, Lips, Chin & Occiput Matched"; X = ($colW * 3) + 15; Y = 15; Color = $brushYellow },
    @{ Title = "PANEL 5: 3/4 TURNING VOLUME INTEGRITY (STORM BENCHMARK)"; Sub = "Deep Orbital Recesses | Zygomatic Cheek Flare | Maxillary Muzzle Roundness | Hair Depth"; X = 15; Y = $rowH + 15; Color = $brushGreen },
    @{ Title = "PANEL 6: INTEGRATED ANIME FACE & EYE CAVITIES"; Sub = "Nested Almond Eyelids Over Sclera/Iris | Whiskers on Cheek Arch | Defined Brow Shelf"; X = $colW + 15; Y = $rowH + 15; Color = $brushOrange },
    @{ Title = "PANEL 7: AUTHORED ANIME HAIR LOCK ARCHITECTURE"; Sub = "Retires Needle Spikes | Broad Sculpted Wedges (W=4.5-5.8cm) with Central Spine Ridges & Bevels"; X = ($colW * 2) + 15; Y = $rowH + 15; Color = $brushCyan },
    @{ Title = "PANEL 8: PRODUCTION TOPOLOGY & WIREFRAME AUDIT"; Sub = "Deformation-Ready Quad Edge Loops | 0 Teardowns | Neck Interface PASS (16 verts @ Z=104.0cm)"; X = ($colW * 3) + 15; Y = $rowH + 15; Color = $brushGreen }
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
$bannerText = "NARUTO: ECHOES OF SHINOBI - DCC-03 GATE R3B: REFERENCE-LOCKED CHARACTER RECONSTRUCTION"
$bannerSub = "Official Studio Pierrot Settei 1:1 Reference Lock | Broad Manga Hair Locks | Youthful Genin Face | Fitted Headband | Continuous Fleece Collar"
$bFont = New-Object System.Drawing.Font("Arial", [float]13, [System.Drawing.FontStyle]::Bold)
$bsFont = New-Object System.Drawing.Font("Arial", [float]9, [System.Drawing.FontStyle]::Regular)
$bSize = $g.MeasureString($bannerText, $bFont)
$bsSize = $g.MeasureString($bannerSub, $bsFont)
$bannerBoxW = [Math]::Max($bSize.Width, $bsSize.Width) + 36
$bannerBoxH = $bSize.Height + $bsSize.Height + 14
$bannerX = ($canvasW - $bannerBoxW) / 2
$bannerY = 12

$g.FillRectangle($bgLabel, [float]$bannerX, [float]$bannerY, [float]$bannerBoxW, [float]$bannerBoxH)
$penBanner = New-Object System.Drawing.Pen ([System.Drawing.Color]::FromArgb(255, 200, 60), 2)
$g.DrawRectangle($penBanner, [float]$bannerX, [float]$bannerY, [float]$bannerBoxW, [float]$bannerBoxH)

$g.DrawString($bannerText, $bFont, $brushYellow, [float]($bannerX + 18), [float]($bannerY + 4))
$g.DrawString($bannerSub, $bsFont, $brushWhite, [float]($bannerX + 18), [float]($bannerY + 6 + $bSize.Height))

# Save Image
$bmp.Save($outPath, [System.Drawing.Imaging.ImageFormat]::Png)
Write-Host "Master Review Plate generated: $outPath (2560x1440)"

# Cleanup handles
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

# Mirror to Artifacts Directory
Copy-Item -Path $outPath -Destination $artPath -Force
Write-Host "Mirrored Master Review Plate to: $artPath"

