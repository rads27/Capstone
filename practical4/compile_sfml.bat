@echo off
echo ==========================================
echo   Countdown Timer - SFML Compilation
echo ==========================================
echo.

REM Check if SFML is installed
if not exist "C:\SFML" (
    echo X SFML not found!
    echo.
    echo Please install SFML first:
    echo.
    echo 1. Download SFML from: https://www.sfml-dev.org/download.php
    echo    - Get the version matching your compiler (MinGW or Visual Studio)
    echo 2. Extract to C:\SFML
    echo 3. Add C:\SFML\bin to your PATH environment variable
    echo.
    echo For MinGW users:
    echo   - Download "GCC MinGW" version
    echo   - Extract to C:\SFML
    echo.
    echo For Visual Studio users:
    echo   - Download the version matching your VS (2019, 2022, etc.)
    echo   - Extract to C:\SFML
    echo.
    pause
    exit /b 1
)

echo [OK] SFML found at C:\SFML
echo.
echo Compiling countdown_timer_sfml.cpp...
echo.

REM Try MinGW compilation
g++ --version >nul 2>&1
if %errorlevel% equ 0 (
    echo Using MinGW g++...
    g++ countdown_timer_sfml.cpp -o countdown_timer_sfml.exe ^
        -IC:\SFML\include ^
        -LC:\SFML\lib ^
        -lsfml-graphics -lsfml-window -lsfml-system ^
        -std=c++11
    
    if %errorlevel% equ 0 (
        echo.
        echo [SUCCESS] Compilation successful!
        echo.
        echo Run the timer with:
        echo   countdown_timer_sfml.exe
        echo.
    ) else (
        echo.
        echo [FAILED] Compilation failed!
        echo Check that SFML is properly installed and paths are correct.
        pause
        exit /b 1
    )
) else (
    echo MinGW not found. Please install MinGW-w64.
    echo Download from: https://sourceforge.net/projects/mingw-w64/
    pause
    exit /b 1
)

pause
