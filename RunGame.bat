@echo off
title NARUTO: ECHOES OF SHINOBI - UNREAL ENGINE 5.8 MASTER LAUNCHER
cls
echo ================================================================================
echo                  NARUTO: ECHOES OF SHINOBI (V5.4.0)                             
echo             UNREAL ENGINE 5.8 HIGH-FIDELITY 3D VISUAL LAUNCHER                  
echo ================================================================================
echo  [VISUAL TARGET] : VISUAL_STYLE_KONOHA_STYLIZED_ANIME_3D
echo  [ART DIRECTION] : Painterly Konoha Cel-Shading + Handcrafted Stylized PBR
echo  [ENGINE]        : Unreal Engine 5.8 (DirectX 12 / SM6)
echo  [TARGET GPU]    : NVIDIA GeForce GTX 1650 (1080p 60FPS Locked)
echo  [SHADOW SYSTEM] : High-Resolution Cascaded Shadow Maps (Crisp Anime Bands)
echo  [ANTI-ALIASING] : Temporal Super Resolution (TSR) @ 1080p
echo  [PRIMARY MAP]   : /Game/Maps/GoldenTest/L_Konoha_GoldenStreet (Golden Konoha Street)
echo  [GOLDEN SLICE]  : /Game/Maps/GoldenTest/L_Konoha_GoldenStreet (Target Visual Slice)
echo ================================================================================
echo.
echo  SELECT LAUNCH MODE:
echo   [1] PLAY 3D GAME (Golden Konoha Street - EOS Stylized Anime 3D) [DEFAULT]
echo   [2] PLAY 50M GOLDEN VISUAL TEST (Standalone 50m Golden Art-Direction Slice)
echo   [3] PLAY 3D VISUAL SMOKE TEST (Standalone 50m Master Asset Testbed)
echo   [4] LAUNCH UNREAL ENGINE 5.8 LEVEL EDITOR (Interactive 3D Viewport)
echo   [5] RUN IN-ENGINE AUTOMATION TEST SUITE (9/9 Verification Gates)
echo   [6] RUN NATIVE SHINOBI SUBSYSTEMS RUNNER (C++ CLI Console)
echo   [7] EXIT
echo.
set /p CHOICE="Enter choice (1-7) [Default 1]: "
if "%CHOICE%"=="" set CHOICE=1

set UE_EXE="C:\Program Files\Epic Games\UE_5.8\Engine\Binaries\Win64\UnrealEditor.exe"
set UE_CMD="C:\Program Files\Epic Games\UE_5.8\Engine\Binaries\Win64\UnrealEditor-Cmd.exe"
set UPROJECT="%~dp0EchoesOfShinobi.uproject"

set RENDER_FLAGS=-game -windowed -ResX=1920 -ResY=1080 -d3d12 -VSync -fps=60 -log

if "%CHOICE%"=="1" (
    echo.
    echo ================================================================================
    echo  [LAUNCHING] 3D Game in Golden Konoha Street (1080p 60FPS Anime Cel-Shaded)
    echo ================================================================================
    echo  Map: /Game/Maps/GoldenTest/L_Konoha_GoldenStreet
    echo.
    echo  * Unreal Engine 5.8 is initializing DirectX 12 and compiling shaders in background.
    echo  * The game window "NARUTO: ECHOES OF SHINOBI" will appear in ~15-25 seconds.
    echo.
    echo  CONTROLS:
    echo    - W/A/S/D          : Move Character
    echo    - Mouse            : Orbit 3rd-Person Camera
    echo    - Space            : Jump / Aerial Leap
    echo    - Left Mouse Click : Normal Attack Combo
    echo    - Right Mouse Click: Chakra Charge
    echo    - Q                : Substitution Jutsu (Kawarimi)
    echo    - E                : Rasengan (Niagara VFX)
    echo    - R                : Ultimate Awakening (Vermilion Mode)
    echo    - Alt + F4 / Esc   : Exit Game
    echo ================================================================================
    echo.
    start "" %UE_EXE% %UPROJECT% /Game/Maps/GoldenTest/L_Konoha_GoldenStreet %RENDER_FLAGS%
    echo [RUNNING] Game process dispatched! You may minimize this window.
    echo.
    pause
    goto END
)

if "%CHOICE%"=="2" (
    echo.
    echo ================================================================================
    echo  [LAUNCHING] 50M Golden Visual Art-Direction Test (Anime Konoha Slice)
    echo ================================================================================
    echo  Map: /Game/Maps/GoldenTest/L_Konoha_GoldenStreet
    echo.
    echo  * Loading Golden Slice: Naruto Genin, Kakashi Boss, Teuchi NPC, Ichiraku Ramen,
    echo    Cobblestone Road, Cedar and Sakura Trees, Stone Lantern, and Rasengan VFX.
    echo  * The game window will appear in ~15-25 seconds.
    echo ================================================================================
    echo.
    start "" %UE_EXE% %UPROJECT% /Game/Maps/GoldenTest/L_Konoha_GoldenStreet %RENDER_FLAGS%
    echo [RUNNING] Golden Test process dispatched! You may minimize this window.
    echo.
    pause
    goto END
)

if "%CHOICE%"=="3" (
    echo.
    echo ================================================================================
    echo  [LAUNCHING] 3D Visual Smoke Test (50m Asset Inspection Testbed)
    echo ================================================================================
    echo  Map: /Game/Maps/VisualSmoke/L_VisualAssetSmokeTest
    echo.
    start "" %UE_EXE% %UPROJECT% /Game/Maps/VisualSmoke/L_VisualAssetSmokeTest %RENDER_FLAGS%
    echo [RUNNING] Smoke Test process dispatched!
    echo.
    pause
    goto END
)

if "%CHOICE%"=="4" (
    echo.
    echo ================================================================================
    echo  [LAUNCHING] Unreal Engine 5.8 Level Editor
    echo ================================================================================
    echo  Opening: /Game/Maps/GoldenTest/L_Konoha_GoldenStreet
    echo.
    start "" %UE_EXE% %UPROJECT%
    echo [RUNNING] Unreal Editor process dispatched!
    echo.
    pause
    goto END
)

if "%CHOICE%"=="5" (
    echo.
    echo ================================================================================
    echo  [AUTOMATION] Running In-Engine Verification Tests (9/9 Gates)...
    echo ================================================================================
    %UE_CMD% %UPROJECT% -ExecCmds="Automation RunTests EchoesOfShinobi; Quit" -log -unattended -stdout -NoPause
    echo.
    echo [AUTOMATION COMPLETE]
    pause
    goto END
)

if "%CHOICE%"=="6" (
    echo.
    echo ================================================================================
    echo  [LAUNCHING] Native Shinobi Subsystems Runner (C++ CLI Console)
    echo ================================================================================
    if exist "%~dp0EchoesOfShinobiLauncher.exe" (
        "%~dp0EchoesOfShinobiLauncher.exe"
    ) else (
        powershell -ExecutionPolicy Bypass -File "%~dp0LaunchGame.ps1" -Subsystems
    )
    goto END
)

:END
exit /b 0
