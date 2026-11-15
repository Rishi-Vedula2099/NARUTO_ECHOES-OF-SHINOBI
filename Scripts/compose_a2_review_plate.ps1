Add-Type -AssemblyName System.Drawing

$capturesDir = "C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\Reports\Captures\DCC02G_GateA"
$outPath = Join-Path $capturesDir "DCC02G_GateA_A2_Designed_Sculpt_Plate.png"
$artifactPath = "C:\Users\Rishi Vedula\.gemini\antigravity\brain\e7bfe4a8-64ad-419a-8219-fdb94cff68bd\DCC02G_GateA_A2_Designed_Sculpt_Plate.png"

$fFront = Join-Path $capturesDir "01_Front_Orthographic_Clay.png"
$fProfile = Join-Path $capturesDir "03_Left_Profile_Clay.png"
$fThreeQ = Join-Path $capturesDir "05_Left_ThreeQuarter_Clay.png"
$fRear = Join-Path $capturesDir "02_Rear_Orthographic_Clay.png"
$fCraniumFront = Join-Path $capturesDir "09_Cranium_Silhouette_Front.png"
$fCraniumProf = Join-Path $capturesDir "10_Cranium_Silhouette_Profile.png"
$fCompFront = Join-Path $capturesDir "11_Complete_Silhouette_Front.png"
$fCompProf = Join-Path $capturesDir "12_Complete_Silhouette_Profile.png"

$imgFront = [System.Drawing.Image]::FromFile($fFront)
$imgProfile = [System.Drawing.Image]::FromFile($fProfile)
$imgThreeQ = [System.Drawing.Image]::FromFile($fThreeQ)
$imgRear = [System.Drawing.Image]::FromFile($fRear)
$imgCraniumFront = [System.Drawing.Image]::FromFile($fCraniumFront)
$imgCraniumProf = [System.Drawing.Image]::FromFile($fCraniumProf)
$imgCompFront = [System.Drawing.Image]::FromFile($fCompFront)
$imgCompProf = [System.Drawing.Image]::FromFile($fCompProf)

$canvasW = 2560
$canvasH = 1440
$bmp = New-Object System.Drawing.Bitmap $canvasW, $canvasH
$g = [System.Drawing.Graphics]::FromImage($bmp)
$g.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
$g.PixelOffsetMode = [System.Drawing.Drawing2D.PixelOffsetMode]::HighQuality
$g.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::HighQuality

$bgDark = [System.Drawing.Color]::FromArgb(20, 20, 24)
$g.Clear($bgDark)

$colW = 640
$rowH = 720

$g.DrawImage($imgFront, 0, 0, $colW, $rowH)
$g.DrawImage($imgProfile, $colW, 0, $colW, $rowH)
$g.DrawImage($imgThreeQ, ($colW * 2), 0, $colW, $rowH)
$g.DrawImage($imgRear, ($colW * 3), 0, $colW, $rowH)

$g.DrawImage($imgCraniumFront, 0, $rowH, $colW, $rowH)
$g.DrawImage($imgCraniumProf, $colW, $rowH, $colW, $rowH)
$g.DrawImage($imgCompFront, ($colW * 2), $rowH, $colW, $rowH)
$g.DrawImage($imgCompProf, ($colW * 3), $rowH, $colW, $rowH)

$penGrid = New-Object System.Drawing.Pen ([System.Drawing.Color]::FromArgb(60, 60, 70), 2)
$g.DrawLine($penGrid, 0, $rowH, $canvasW, $rowH)
for ($c = 1; $c -lt 4; $c++) {
    $x = $c * $colW
    $g.DrawLine($penGrid, $x, 0, $x, $canvasH)
}

$fontTitle = New-Object System.Drawing.Font("Arial", [float]11, [System.Drawing.FontStyle]::Bold)
$fontSub = New-Object System.Drawing.Font("Arial", [float]9, [System.Drawing.FontStyle]::Regular)
$brushWhite = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::White)
$brushCyan = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(100, 220, 255))
$brushYellow = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(255, 205, 80))
$bgLabel = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(215, 12, 12, 16))

$panels = @(
    @{ Title = "PANEL 1: FRONT CLAY"; Sub = "Temples (17cm) | Cheek Width | Mandibular Taper"; X = 15; Y = 15; Color = $brushCyan },
    @{ Title = "PANEL 2: LEFT PROFILE CLAY"; Sub = "13.5 deg Forehead | 38 deg Nose | Lips | 115 deg Notch"; X = $colW + 15; Y = 15; Color = $brushCyan },
    @{ Title = "PANEL 3: 3/4 PERSPECTIVE CLAY"; Sub = "Malar Cheek Volume | Eye Socket Recess | 3D Turn"; X = ($colW * 2) + 15; Y = 15; Color = $brushCyan },
    @{ Title = "PANEL 4: REAR CLAY"; Sub = "Parietal Vault | Occiput Fullness (-8.9cm) | Nape"; X = ($colW * 3) + 15; Y = 15; Color = $brushCyan },
    @{ Title = "PANEL 5: CRANIUM SILHOUETTE (FRONT)"; Sub = "Ears Hidden | Pure Cranial Envelope and Temple Width"; X = 15; Y = $rowH + 15; Color = $brushYellow },
    @{ Title = "PANEL 6: CRANIUM SILHOUETTE (PROFILE)"; Sub = "Ears Hidden | Forehead, Nose, Chin and Occiput Contour"; X = $colW + 15; Y = $rowH + 15; Color = $brushYellow },
    @{ Title = "PANEL 7: COMPLETE SILHOUETTE (FRONT)"; Sub = "Ears Included | Overall Anime Front Silhouette"; X = ($colW * 2) + 15; Y = $rowH + 15; Color = $brushYellow },
    @{ Title = "PANEL 8: COMPLETE SILHOUETTE (PROFILE)"; Sub = "Ears Included | Full Facial Rhythm and Ear Staging"; X = ($colW * 3) + 15; Y = $rowH + 15; Color = $brushYellow }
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

$bannerText = "NARUTO: ECHOES OF SHINOBI - DCC-02G GATE A (CHECKPOINT A2: DESIGNED PRIMARY SCULPT)"
$bannerSub = "Cranium and Facial Wedge Articulation | Frozen 16-Vertex Neck Contract (Z=104.0, R=5.2) | Workbench Cavity"
$bFont = New-Object System.Drawing.Font("Arial", [float]13, [System.Drawing.FontStyle]::Bold)
$bsFont = New-Object System.Drawing.Font("Arial", [float]9, [System.Drawing.FontStyle]::Regular)
$bSize = $g.MeasureString($bannerText, $bFont)
$bsSize = $g.MeasureString($bannerSub, $bsFont)
$bannerW = [Math]::Max($bSize.Width, $bsSize.Width) + 30
$bannerH = $bSize.Height + $bsSize.Height + 12
$bannerX = ($canvasW - $bannerW) / 2
$bannerY = 690

$bannerBg = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(235, 10, 10, 14))
$g.FillRectangle($bannerBg, [float]$bannerX, [float]$bannerY, [float]$bannerW, [float]$bannerH)
$g.DrawRectangle($penGrid, [float]$bannerX, [float]$bannerY, [float]$bannerW, [float]$bannerH)

$g.DrawString($bannerText, $bFont, $brushWhite, [float]($bannerX + 15), [float]($bannerY + 4))
$g.DrawString($bannerSub, $bsFont, $brushCyan, [float]($bannerX + 15), [float]($bannerY + 4 + $bSize.Height))

$bmp.Save($outPath, [System.Drawing.Imaging.ImageFormat]::Png)
Write-Host "Created composite review plate successfully at: $outPath"

$imgFront.Dispose()
$imgProfile.Dispose()
$imgThreeQ.Dispose()
$imgRear.Dispose()
$imgCraniumFront.Dispose()
$imgCraniumProf.Dispose()
$imgCompFront.Dispose()
$imgCompProf.Dispose()
$bmp.Dispose()
$g.Dispose()

Copy-Item -Path $outPath -Destination $artifactPath -Force
Write-Host "Mirrored to artifacts directory: $artifactPath"
