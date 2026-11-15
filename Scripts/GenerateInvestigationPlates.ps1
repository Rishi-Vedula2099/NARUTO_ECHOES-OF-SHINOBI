Add-Type -AssemblyName System.Drawing

$baseDir = "C:\Projects\NARUTO_ECHOES-OF-SHINOBI"
$invDir = "$baseDir\Docs\Reports\Captures\DCC02F_Investigation"
$artifactDir = "C:\Users\Rishi Vedula\.gemini\antigravity\brain\e7bfe4a8-64ad-419a-8219-fdb94cff68bd"

function Create-4UpGrid {
    param(
        [string]$title,
        [string[]]$imgPaths,
        [string[]]$labels,
        [string]$outFilename
    )

    $panelH = 540
    $panelW = 540
    $headerH = 50
    $footerH = 40

    $totalW = ($panelW * 4) + 50
    $totalH = $panelH + $headerH + $footerH

    $canvas = New-Object System.Drawing.Bitmap($totalW, $totalH)
    $g = [System.Drawing.Graphics]::FromImage($canvas)
    $g.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
    $g.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::HighQuality

    $bgBrush = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(18, 20, 24))
    $g.FillRectangle($bgBrush, 0, 0, $totalW, $totalH)

    $titleFont = New-Object System.Drawing.Font("Arial", 16, [System.Drawing.FontStyle]::Bold)
    $labelFont = New-Object System.Drawing.Font("Arial", 12, [System.Drawing.FontStyle]::Bold)
    $textBrush = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::White)
    $subBrush = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(200, 200, 200))

    $g.DrawString($title, $titleFont, $textBrush, 20, 15)

    $cropX = 540
    $cropY = 90
    $cropW = 840
    $cropH = 840

    for ($i = 0; $i -lt 4; $i++) {
        $curX = 10 + ($i * ($panelW + 10))
        $curY = $headerH

        $img = [System.Drawing.Image]::FromFile($imgPaths[$i])
        $srcRect = New-Object System.Drawing.Rectangle($cropX, $cropY, $cropW, $cropH)
        $dstRect = New-Object System.Drawing.Rectangle($curX, $curY, $panelW, $panelH)

        $g.DrawImage($img, $dstRect, $srcRect, [System.Drawing.GraphicsUnit]::Pixel)
        $g.DrawString($labels[$i], $labelFont, $subBrush, $curX + 10, $curY + $panelH + 10)
        $img.Dispose()
    }

    $outPath = "$invDir\$outFilename"
    $canvas.Save($outPath, [System.Drawing.Imaging.ImageFormat]::Png)
    $canvas.Save("$artifactDir\$outFilename", [System.Drawing.Imaging.ImageFormat]::Png)
    Write-Output "Saved: $outPath"

    $canvas.Dispose()
    $g.Dispose()
}

# 1. Bald Head Grid (Layers 1 & 2)
Create-4UpGrid `
    "DCC-02F INVESTIGATION: BALD HEAD SCULPT (LAYER 1: CRANIUM & LAYER 2: FACIAL ANATOMY)" `
    @("$invDir\Inv_Bald_Head_Front.png", "$invDir\Inv_Bald_Head_Profile_Left.png", "$invDir\Inv_Bald_Head_ThreeQuarter_Left.png", "$invDir\Inv_Bald_Head_Rear.png") `
    @("A. Front Orthographic (Planar Rings)", "B. Left Profile (Forehead/Nose/Chin)", "C. Left 3/4 (Cheek/Orbital Flow)", "D. Rear Cranium (Occiput Curve)") `
    "Inv_Plate_Bald_Head_Layers12.png"

# 2. Hair Only Grid (Layer 3)
Create-4UpGrid `
    "DCC-02F INVESTIGATION: HAIR MESH ONLY (LAYER 3: 20 DISCONNECTED 4-SIDED WEDGES AUDIT)" `
    @("$invDir\Inv_Hair_Only_Front.png", "$invDir\Inv_Hair_Only_Profile.png", "$invDir\Inv_Hair_Only_ThreeQuarter.png", "$invDir\Inv_Hair_Only_Rear.png") `
    @("A. Hair Front (Radial Spikes)", "B. Hair Profile (Disconnected Tufts)", "C. Hair 3/4 (Wedge Pyramid Geometry)", "D. Hair Rear (Flat Scalp Shell & Wedges)") `
    "Inv_Plate_Hair_Only_Layer3.png"

# 3. Silhouette Comparison (Front & Rear)
$canvasSil = New-Object System.Drawing.Bitmap(1120, 640)
$gSil = [System.Drawing.Graphics]::FromImage($canvasSil)
$bgBrush = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(240, 240, 240)) # Light background for black silhouette
$gSil.FillRectangle($bgBrush, 0, 0, 1120, 640)

$titleFont = New-Object System.Drawing.Font("Arial", 15, [System.Drawing.FontStyle]::Bold)
$textBrushDark = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::Black)
$gSil.DrawString("DCC-02F INVESTIGATION: BLACK SILHOUETTE READABILITY TEST", $titleFont, $textBrushDark, 20, 15)

$imgSilF = [System.Drawing.Image]::FromFile("$invDir\Inv_Silhouette_Front.png")
$imgSilR = [System.Drawing.Image]::FromFile("$invDir\Inv_Silhouette_Rear.png")

$srcRect = New-Object System.Drawing.Rectangle(480, 40, 960, 960)
$dstF = New-Object System.Drawing.Rectangle(20, 50, 520, 520)
$dstR = New-Object System.Drawing.Rectangle(560, 50, 520, 520)

$gSil.DrawImage($imgSilF, $dstF, $srcRect, [System.Drawing.GraphicsUnit]::Pixel)
$gSil.DrawImage($imgSilR, $dstR, $srcRect, [System.Drawing.GraphicsUnit]::Pixel)

$labelFont = New-Object System.Drawing.Font("Arial", 12, [System.Drawing.FontStyle]::Bold)
$gSil.DrawString("1. FRONT SILHOUETTE (Thin Needle Spikes vs. Diamond Envelope)", $labelFont, $textBrushDark, 30, 590)
$gSil.DrawString("2. REAR SILHOUETTE (Weak Occipital Crown & Radial Convergences)", $labelFont, $textBrushDark, 570, 590)

$outSil = "$invDir\Inv_Plate_Silhouettes.png"
$canvasSil.Save($outSil, [System.Drawing.Imaging.ImageFormat]::Png)
$canvasSil.Save("$artifactDir\Inv_Plate_Silhouettes.png", [System.Drawing.Imaging.ImageFormat]::Png)
Write-Output "Saved: $outSil"

$imgSilF.Dispose()
$imgSilR.Dispose()
$canvasSil.Dispose()
$gSil.Dispose()

