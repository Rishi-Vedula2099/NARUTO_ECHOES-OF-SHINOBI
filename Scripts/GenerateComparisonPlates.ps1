Add-Type -AssemblyName System.Drawing

$baseDir = "C:\Projects\NARUTO_ECHOES-OF-SHINOBI"
$capturesDir = "$baseDir\Docs\Reports\Captures\DCC02F"
$refsDir = "$baseDir\Docs\ArtRevision\Naruto_Genin_Head_Revision\References"
$artifactDir = "C:\Users\Rishi Vedula\.gemini\antigravity\brain\e7bfe4a8-64ad-419a-8219-fdb94cff68bd"

function Create-ProfileComparison {
    $imgRefColor = [System.Drawing.Image]::FromFile("$refsDir\Ref_Profile_Color_Anime.jpg")
    $imgRefLine = [System.Drawing.Image]::FromFile("$refsDir\Ref_Profile_LineArt.jpg")
    $imgShaded = [System.Drawing.Image]::FromFile("$capturesDir\DCC02F_Head_Profile.png")
    $imgClay = [System.Drawing.Image]::FromFile("$capturesDir\DCC02F_Clay_Profile.png")

    $panelH = 680
    $headerH = 60
    $totalH = $panelH + $headerH + 20

    # Calculate widths maintaining aspect ratio
    # For renders (1920x1080), crop to center box (x: 480 to 1440, y: 80 to 1000)
    $cropW = 960
    $cropH = 920
    $renderPanelW = [int]($panelH * ($cropW / $cropH))
    
    $refColorW = [int]($panelH * ($imgRefColor.Width / $imgRefColor.Height))
    $refLineW = [int]($panelH * ($imgRefLine.Width / $imgRefLine.Height))

    $totalW = $refColorW + $renderPanelW + $renderPanelW + $refLineW + 50
    $canvas = New-Object System.Drawing.Bitmap($totalW, $totalH)
    $g = [System.Drawing.Graphics]::FromImage($canvas)
    $g.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
    $g.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::HighQuality
    $g.PixelOffsetMode = [System.Drawing.Drawing2D.PixelOffsetMode]::HighQuality

    $bgBrush = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(20, 22, 28))
    $g.FillRectangle($bgBrush, 0, 0, $totalW, $totalH)

    $font = New-Object System.Drawing.Font("Arial", 14, [System.Drawing.FontStyle]::Bold)
    $textBrush = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::White)

    $curX = 10

    # Panel 1: Ref Color
    $g.DrawString("1. CANONICAL COLOR PROFILE (Anime Reference)", $font, $textBrush, $curX, 15)
    $g.DrawImage($imgRefColor, (New-Object System.Drawing.Rectangle($curX, $headerH, $refColorW, $panelH)))
    $curX += $refColorW + 10

    # Panel 2: Shaded DCC-02F (Cropped)
    $g.DrawString("2. DCC-02F SHADED MODEL (Profile Ortho)", $font, $textBrush, $curX, 15)
    $srcRect = New-Object System.Drawing.Rectangle(480, 80, $cropW, $cropH)
    $dstRect = New-Object System.Drawing.Rectangle($curX, $headerH, $renderPanelW, $panelH)
    $g.DrawImage($imgShaded, $dstRect, $srcRect, [System.Drawing.GraphicsUnit]::Pixel)
    $curX += $renderPanelW + 10

    # Panel 3: Clay DCC-02F (Cropped)
    $g.DrawString("3. DCC-02F NEUTRAL CLAY (Sculpt)", $font, $textBrush, $curX, 15)
    $dstRectClay = New-Object System.Drawing.Rectangle($curX, $headerH, $renderPanelW, $panelH)
    $g.DrawImage($imgClay, $dstRectClay, $srcRect, [System.Drawing.GraphicsUnit]::Pixel)
    $curX += $renderPanelW + 10

    # Panel 4: Ref Line Art
    $g.DrawString("4. CANONICAL LINE ART (Pierrot Ortho)", $font, $textBrush, $curX, 15)
    $g.DrawImage($imgRefLine, (New-Object System.Drawing.Rectangle($curX, $headerH, $refLineW, $panelH)))

    $outPath = "$capturesDir\DCC02F_Comparison_Profile_Overlay.png"
    $canvas.Save($outPath, [System.Drawing.Imaging.ImageFormat]::Png)
    $canvas.Save("$artifactDir\DCC02F_Comparison_Profile_Overlay.png", [System.Drawing.Imaging.ImageFormat]::Png)
    Write-Output "Saved: $outPath"

    $imgRefColor.Dispose()
    $imgRefLine.Dispose()
    $imgShaded.Dispose()
    $imgClay.Dispose()
    $canvas.Dispose()
    $g.Dispose()
}

function Create-LikenessComparison {
    $imgRefSmirk = [System.Drawing.Image]::FromFile("$refsDir\Ref_Canonical_CloseUp_Smirk.jpg")
    $imgCloseup = [System.Drawing.Image]::FromFile("$capturesDir\DCC02F_Head_Closeup.png")
    $img3Q = [System.Drawing.Image]::FromFile("$capturesDir\DCC02F_Head_ThreeQuarter.png")
    $imgClay3Q = [System.Drawing.Image]::FromFile("$capturesDir\DCC02F_Clay_ThreeQuarter.png")

    $panelH = 680
    $headerH = 60
    $totalH = $panelH + $headerH + 20

    $cropW = 960
    $cropH = 920
    $renderPanelW = [int]($panelH * ($cropW / $cropH))
    $refSmirkW = [int]($panelH * ($imgRefSmirk.Width / $imgRefSmirk.Height))

    $totalW = $refSmirkW + $renderPanelW + $renderPanelW + $renderPanelW + 50
    $canvas = New-Object System.Drawing.Bitmap($totalW, $totalH)
    $g = [System.Drawing.Graphics]::FromImage($canvas)
    $g.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
    $g.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::HighQuality
    $g.PixelOffsetMode = [System.Drawing.Drawing2D.PixelOffsetMode]::HighQuality

    $bgBrush = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(20, 22, 28))
    $g.FillRectangle($bgBrush, 0, 0, $totalW, $totalH)

    $font = New-Object System.Drawing.Font("Arial", 14, [System.Drawing.FontStyle]::Bold)
    $textBrush = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::White)

    $curX = 10

    # Panel 1: Ref Smirk
    $g.DrawString("1. CANONICAL SMIRK BENCHMARK (Ref_Canonical_CloseUp_Smirk)", $font, $textBrush, $curX, 15)
    $g.DrawImage($imgRefSmirk, (New-Object System.Drawing.Rectangle($curX, $headerH, $refSmirkW, $panelH)))
    $curX += $refSmirkW + 10

    # Panel 2: DCC-02F Closeup
    $g.DrawString("2. DCC-02F CLOSE-UP FACIAL FRAMING", $font, $textBrush, $curX, 15)
    $srcRect = New-Object System.Drawing.Rectangle(480, 80, $cropW, $cropH)
    $dstRectClose = New-Object System.Drawing.Rectangle($curX, $headerH, $renderPanelW, $panelH)
    $g.DrawImage($imgCloseup, $dstRectClose, $srcRect, [System.Drawing.GraphicsUnit]::Pixel)
    $curX += $renderPanelW + 10

    # Panel 3: DCC-02F 3/4 Shaded
    $g.DrawString("3. DCC-02F THREE-QUARTER SHADED", $font, $textBrush, $curX, 15)
    $dstRect3Q = New-Object System.Drawing.Rectangle($curX, $headerH, $renderPanelW, $panelH)
    $g.DrawImage($img3Q, $dstRect3Q, $srcRect, [System.Drawing.GraphicsUnit]::Pixel)
    $curX += $renderPanelW + 10

    # Panel 4: DCC-02F Clay 3/4
    $g.DrawString("4. DCC-02F THREE-QUARTER NEUTRAL CLAY", $font, $textBrush, $curX, 15)
    $dstRectClay3Q = New-Object System.Drawing.Rectangle($curX, $headerH, $renderPanelW, $panelH)
    $g.DrawImage($imgClay3Q, $dstRectClay3Q, $srcRect, [System.Drawing.GraphicsUnit]::Pixel)

    $outPath = "$capturesDir\DCC02F_Comparison_Likeness_Overlay.png"
    $canvas.Save($outPath, [System.Drawing.Imaging.ImageFormat]::Png)
    $canvas.Save("$artifactDir\DCC02F_Comparison_Likeness_Overlay.png", [System.Drawing.Imaging.ImageFormat]::Png)
    Write-Output "Saved: $outPath"

    $imgRefSmirk.Dispose()
    $imgCloseup.Dispose()
    $img3Q.Dispose()
    $imgClay3Q.Dispose()
    $canvas.Dispose()
    $g.Dispose()
}

Create-ProfileComparison
Create-LikenessComparison

