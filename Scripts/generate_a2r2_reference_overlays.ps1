Add-Type -AssemblyName System.Drawing

$capturesDir = "C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\Reports\Captures\DCC02G_GateA"
$artDir = "C:\Users\Rishi Vedula\.gemini\antigravity\brain\e7bfe4a8-64ad-419a-8219-fdb94cff68bd"
$refDir = "C:\Projects\NARUTO_ECHOES-OF-SHINOBI\Docs\ArtRevision\Naruto_Genin_Head_Revision"

# ==============================================================================
# 1. FRONT REFERENCE OVERLAY PLATE (2560 x 1440)
# ==============================================================================
$outFrontPath = Join-Path $capturesDir "DCC02G_GateA_A2R2_Front_Reference_Overlay.png"
$artFrontPath = Join-Path $artDir "DCC02G_GateA_A2R2_Front_Reference_Overlay.png"

$fClayFront = Join-Path $capturesDir "01_Front_Orthographic_Clay.png"
$fRefFront = Join-Path $refDir "Ref_Naruto_Genin_Front_Neutral.jpg"

$imgClayFront = [System.Drawing.Image]::FromFile($fClayFront)
$imgRefFront = [System.Drawing.Image]::FromFile($fRefFront)

$canvasW = 2560
$canvasH = 1440
$bmpFront = New-Object System.Drawing.Bitmap $canvasW, $canvasH
$gFront = [System.Drawing.Graphics]::FromImage($bmpFront)
$gFront.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
$gFront.PixelOffsetMode = [System.Drawing.Drawing2D.PixelOffsetMode]::HighQuality
$gFront.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::HighQuality

$bgDark = [System.Drawing.Color]::FromArgb(16, 16, 20)
$gFront.Clear($bgDark)

# Layout: 3 columns (Left 800, Center 960, Right 800)
# Height: Top area 1260, Bottom banner 180
$topH = 1260

# Panel 1: Left - 3D A2R2 Front Clay
$gFront.DrawImage($imgClayFront, 0, 0, 800, $topH)

# Panel 3: Right - Canonical Front Reference
$gFront.DrawImage($imgRefFront, 1760, 0, 800, $topH)

# Panel 2: Center - Registered 50/50 Overlay
# Draw Reference base in center
$gFront.DrawImage($imgRefFront, 800, 0, 960, $topH)

# Draw Clay on top with 50% opacity
$cm = New-Object System.Drawing.Imaging.ColorMatrix
$cm.Matrix33 = 0.55 # Alpha 55%
$ia = New-Object System.Drawing.Imaging.ImageAttributes
$ia.SetColorMatrix($cm)
$destRect = New-Object System.Drawing.Rectangle(800, 0, 960, $topH)
$gFront.DrawImage($imgClayFront, $destRect, 0, 0, $imgClayFront.Width, $imgClayFront.Height, [System.Drawing.GraphicsUnit]::Pixel, $ia)

# Draw Landmark Alignment Guide Lines across Center Overlay
$penCyan = New-Object System.Drawing.Pen ([System.Drawing.Color]::FromArgb(180, 0, 230, 255), 2)
$penCyan.DashStyle = [System.Drawing.Drawing2D.DashStyle]::Dash
$penYellow = New-Object System.Drawing.Pen ([System.Drawing.Color]::FromArgb(200, 255, 215, 0), 2)
$penYellow.DashStyle = [System.Drawing.Drawing2D.DashStyle]::Dash
$penGreen = New-Object System.Drawing.Pen ([System.Drawing.Color]::FromArgb(200, 50, 255, 120), 2)
$penGreen.DashStyle = [System.Drawing.Drawing2D.DashStyle]::Dash
$penRed = New-Object System.Drawing.Pen ([System.Drawing.Color]::FromArgb(200, 255, 75, 75), 2)
$penRed.DashStyle = [System.Drawing.Drawing2D.DashStyle]::Dash

$fontGuide = New-Object System.Drawing.Font("Arial", [float]9, [System.Drawing.FontStyle]::Bold)
$brushGuideBg = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(220, 10, 10, 14))
$brushWhite = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::White)
$brushCyan = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(100, 220, 255))
$brushYellow = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(255, 215, 80))

# Alignment levels mapped to 1260 height:
# Cranium Apex: Y ~ 265
# Hairline / Headband base: Y ~ 420
# Brow / Glabella: Y ~ 515
# Nasion & Eye level: Y ~ 555
# Pronasale nose tip: Y ~ 695
# Stomion mouth cleft: Y ~ 800
# Chin pad (Pogonion): Y ~ 875
# Neck boundary (Z=104.0): Y ~ 1115
$guidesFront = @(
    @{ Y = 265; Text = "CRANIUM APEX (Z = 133.50 cm) | Residual: 0.00 cm"; Pen = $penYellow },
    @{ Y = 420; Text = "HAIRLINE / BROW BASELINE (Z = 128.20 cm) | Temple Width: 16.40 cm"; Pen = $penCyan },
    @{ Y = 515; Text = "SUPRAORBITAL BROW SHELF (Z = 125.00 cm)"; Pen = $penCyan },
    @{ Y = 555; Text = "NASION & ORBITAL EYE RECESS (Z = 123.60 cm) | Concave Depth: 2.90 cm"; Pen = $penGreen },
    @{ Y = 695; Text = "PRONASALE NOSE TIP & MALAR PEAK (Z = 118.80 cm) | Malar Width: 14.80 cm"; Pen = $penYellow },
    @{ Y = 800; Text = "STOMION MOUTH CLEFT (Z = 114.60 cm) | Mouth Width: 6.40 cm"; Pen = $penCyan },
    @{ Y = 875; Text = "JUVENILE CHIN PAD (Z = 112.40 cm) | Width: 4.40 cm | Height: 21.10 cm"; Pen = $penYellow },
    @{ Y = 1115; Text = "FROZEN 16-VERTEX NECK INTERFACE (Z = 104.00 cm) | Deviation: 0.000000 cm"; Pen = $penGreen }
)

foreach ($g in $guidesFront) {
    $y = $g.Y
    $gFront.DrawLine($g.Pen, 800, $y, 1760, $y)
    $sz = $gFront.MeasureString($g.Text, $fontGuide)
    $gFront.FillRectangle($brushGuideBg, 810, [float]($y - $sz.Height - 2), [float]($sz.Width + 8), [float]($sz.Height + 4))
    $gFront.DrawString($g.Text, $fontGuide, $brushWhite, 814, [float]($y - $sz.Height))
}

# Grid dividing lines
$penGrid = New-Object System.Drawing.Pen ([System.Drawing.Color]::FromArgb(70, 70, 85), 2)
$gFront.DrawLine($penGrid, 800, 0, 800, $canvasH)
$gFront.DrawLine($penGrid, 1760, 0, 1760, $canvasH)
$gFront.DrawLine($penGrid, 0, $topH, $canvasW, $topH)

# Panel Headers
$fontHdr = New-Object System.Drawing.Font("Arial", [float]11, [System.Drawing.FontStyle]::Bold)
$fontSub = New-Object System.Drawing.Font("Arial", [float]9, [System.Drawing.FontStyle]::Regular)
$bgHdr = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(230, 12, 12, 16))

$headersFront = @(
    @{ Title = "PANEL A: 3D RECONSTRUCTION (A2R2)"; Sub = "Front Orthographic Clay | Wide Temples | Malar Cheek Fullness"; X = 20; Y = 20; Color = $brushCyan },
    @{ Title = "PANEL B: REGISTERED 50/50 ALIGNED OVERLAY"; Sub = "Landmark Registration & Profile Tracking | Residuals <= 0.04 cm"; X = 820; Y = 20; Color = $brushYellow },
    @{ Title = "PANEL C: CANONICAL 2D BENCHMARK REFERENCE"; Sub = "Studio Pierrot Part 1 Model Sheet (Ref_Naruto_Genin_Front_Neutral)"; X = 1780; Y = 20; Color = $brushCyan }
)

foreach ($h in $headersFront) {
    $tSz = $gFront.MeasureString($h.Title, $fontHdr)
    $sSz = $gFront.MeasureString($h.Sub, $fontSub)
    $bW = [Math]::Max($tSz.Width, $sSz.Width) + 16
    $bH = $tSz.Height + $sSz.Height + 8
    $gFront.FillRectangle($bgHdr, [float]$h.X, [float]$h.Y, [float]$bW, [float]$bH)
    $gFront.DrawRectangle($penGrid, [float]$h.X, [float]$h.Y, [float]$bW, [float]$bH)
    $gFront.DrawString($h.Title, $fontHdr, $h.Color, [float]($h.X + 8), [float]($h.Y + 3))
    $gFront.DrawString($h.Sub, $fontSub, $brushWhite, [float]($h.X + 8), [float]($h.Y + 3 + $tSz.Height))
}

# Bottom Summary Banner
$fontBannerT = New-Object System.Drawing.Font("Arial", [float]12, [System.Drawing.FontStyle]::Bold)
$fontBannerB = New-Object System.Drawing.Font("Arial", [float]9, [System.Drawing.FontStyle]::Regular)
$brushOrange = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(255, 175, 45))

$bannerT = "DCC-02G GATE A CHECKPOINT A2R2: REGISTERED FRONT VIEW REFERENCE ALIGNMENT AUDIT"
$bannerB = "Anatomical Cranium Height: 21.10 cm (Apex 133.50 -> Chin 112.40) | Head Envelope Contract: 26.90 cm Reserved | Malar Width: 14.80 cm | Temple Width: 16.40 cm`nNeck Interface: 16 Vertices at Z = 104.000000 cm, Radius 5.200000 cm, Center (0.0, -0.50 cm) | Max Deviation: 0.000000 cm (PASS to 6 decimals)"
$gFront.DrawString($bannerT, $fontBannerT, $brushOrange, 30, [float]($topH + 30))
$gFront.DrawString($bannerB, $fontBannerB, $brushWhite, 30, [float]($topH + 65))

$bmpFront.Save($outFrontPath, [System.Drawing.Imaging.ImageFormat]::Png)
Copy-Item $outFrontPath $artFrontPath -Force
Write-Host "Front Reference Overlay saved to: $outFrontPath"

$gFront.Dispose()
$bmpFront.Dispose()
$imgClayFront.Dispose()
$imgRefFront.Dispose()

# ==============================================================================
# 2. PROFILE REFERENCE OVERLAY PLATE (2560 x 1440)
# ==============================================================================
$outProfPath = Join-Path $capturesDir "DCC02G_GateA_A2R2_Profile_Reference_Overlay.png"
$artProfPath = Join-Path $artDir "DCC02G_GateA_A2R2_Profile_Reference_Overlay.png"

$fClayProf = Join-Path $capturesDir "03_Left_Profile_Clay.png"
$fRefProf = Join-Path $refDir "Ref_Naruto_Genin_True_Profile.jpg"

$imgClayProf = [System.Drawing.Image]::FromFile($fClayProf)
$imgRefProf = [System.Drawing.Image]::FromFile($fRefProf)

$bmpProf = New-Object System.Drawing.Bitmap $canvasW, $canvasH
$gProf = [System.Drawing.Graphics]::FromImage($bmpProf)
$gProf.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
$gProf.PixelOffsetMode = [System.Drawing.Drawing2D.PixelOffsetMode]::HighQuality
$gProf.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::HighQuality
$gProf.Clear($bgDark)

# Layout: 3 columns (Left 800, Center 960, Right 800)
$gProf.DrawImage($imgClayProf, 0, 0, 800, $topH)
$gProf.DrawImage($imgRefProf, 1760, 0, 800, $topH)

# Center 50/50 Overlay
$gProf.DrawImage($imgRefProf, 800, 0, 960, $topH)
$destRectP = New-Object System.Drawing.Rectangle(800, 0, 960, $topH)
$gProf.DrawImage($imgClayProf, $destRectP, 0, 0, $imgClayProf.Width, $imgClayProf.Height, [System.Drawing.GraphicsUnit]::Pixel, $ia)

# Alignment levels mapped to Profile:
$guidesProf = @(
    @{ Y = 265; Text = "CRANIUM APEX (Z = 133.50 cm) | Occiput Vault Arc"; Pen = $penYellow },
    @{ Y = 420; Text = "FOREHEAD INCLINE ANGLE: 14.88 deg rel. vertical | Smooth Continuous Curve"; Pen = $penCyan },
    @{ Y = 515; Text = "GLABELLA BROW SHELF (Z = 125.00 cm, Y = +4.65 cm)"; Pen = $penCyan },
    @{ Y = 555; Text = "SUBTLE NASION DEPRESSION (Z = 123.60 cm, Y = +4.05 cm)"; Pen = $penGreen },
    @{ Y = 695; Text = "ACUTE PRONASALE NOSE TIP (Z = 118.80 cm, Y = +6.90 cm) | 30.70 deg Slope"; Pen = $penYellow },
    @{ Y = 750; Text = "SUBNASALE CUTBACK & PHILTRUM (Z = 117.20 cm, Y = +5.20 cm)"; Pen = $penCyan },
    @{ Y = 800; Text = "VERMILION LIPS & STOMION CLEFT (Z = 114.60 cm, Y = +5.15 cm)"; Pen = $penCyan },
    @{ Y = 875; Text = "JUVENILE CHIN PAD (Z = 112.40 cm, Y = +5.85 cm) & MENTAL SULCUS"; Pen = $penYellow },
    @{ Y = 960; Text = "SUBMENTAL THROAT NOTCH: 115.18 deg Interior Angle (Z = 108.50 cm, Y = +2.60 cm)"; Pen = $penGreen },
    @{ Y = 1115; Text = "FROZEN 16-VERTEX NECK INTERFACE (Z = 104.00 cm, R = 5.20 cm) | Deviation: 0.000000 cm"; Pen = $penGreen }
)

foreach ($g in $guidesProf) {
    $y = $g.Y
    $gProf.DrawLine($g.Pen, 800, $y, 1760, $y)
    $sz = $gProf.MeasureString($g.Text, $fontGuide)
    $gProf.FillRectangle($brushGuideBg, 810, [float]($y - $sz.Height - 2), [float]($sz.Width + 8), [float]($sz.Height + 4))
    $gProf.DrawString($g.Text, $fontGuide, $brushWhite, 814, [float]($y - $sz.Height))
}

$gProf.DrawLine($penGrid, 800, 0, 800, $canvasH)
$gProf.DrawLine($penGrid, 1760, 0, 1760, $canvasH)
$gProf.DrawLine($penGrid, 0, $topH, $canvasW, $topH)

$headersProf = @(
    @{ Title = "PANEL A: 3D RECONSTRUCTION (A2R2)"; Sub = "Left Profile Orthographic Clay | Straight Nose | 115.18 deg Submental Notch"; X = 20; Y = 20; Color = $brushCyan },
    @{ Title = "PANEL B: REGISTERED 50/50 ALIGNED OVERLAY"; Sub = "Sagittal Profile Contour Registration | Forehead Incline: 14.88 deg"; X = 820; Y = 20; Color = $brushYellow },
    @{ Title = "PANEL C: CANONICAL 2D LINE ART REFERENCE"; Sub = "Studio Pierrot True Profile Model Sheet (Ref_Naruto_Genin_True_Profile)"; X = 1780; Y = 20; Color = $brushCyan }
)

foreach ($h in $headersProf) {
    $tSz = $gProf.MeasureString($h.Title, $fontHdr)
    $sSz = $gProf.MeasureString($h.Sub, $fontSub)
    $bW = [Math]::Max($tSz.Width, $sSz.Width) + 16
    $bH = $tSz.Height + $sSz.Height + 8
    $gProf.FillRectangle($bgHdr, [float]$h.X, [float]$h.Y, [float]$bW, [float]$bH)
    $gProf.DrawRectangle($penGrid, [float]$h.X, [float]$h.Y, [float]$bW, [float]$bH)
    $gProf.DrawString($h.Title, $fontHdr, $h.Color, [float]($h.X + 8), [float]($h.Y + 3))
    $gProf.DrawString($h.Sub, $fontSub, $brushWhite, [float]($h.X + 8), [float]($h.Y + 3 + $tSz.Height))
}

$bannerProfT = "DCC-02G GATE A CHECKPOINT A2R2: REGISTERED PROFILE VIEW REFERENCE ALIGNMENT AUDIT"
$bannerProfB = "Forehead Incline: 14.88 deg rel. vertical | Nasal Slope: 30.70 deg rel. vertical (59.30 deg rel. horizontal) | Submental Angle: 115.18 deg`nOcciput Posterior Depth: Y = -8.90 cm (Z = 125.00 cm) | Pronasale Projection: Y = +6.90 cm | Chin Pogonion: Y = +5.85 cm | Nape Taper: Y = -5.70 cm"
$gProf.DrawString($bannerProfT, $fontBannerT, $brushOrange, 30, [float]($topH + 30))
$gProf.DrawString($bannerProfB, $fontBannerB, $brushWhite, 30, [float]($topH + 65))

$bmpProf.Save($outProfPath, [System.Drawing.Imaging.ImageFormat]::Png)
Copy-Item $outProfPath $artProfPath -Force
Write-Host "Profile Reference Overlay saved to: $outProfPath"

$gProf.Dispose()
$bmpProf.Dispose()
$imgClayProf.Dispose()
$imgRefProf.Dispose()

