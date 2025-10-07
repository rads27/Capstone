@echo off
REM Windows compilation script for Qt Countdown Timer

echo Compiling Qt Countdown Timer for Windows...

REM Check if qmake is in PATH
where qmake >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo Error: Qt is not installed or not in PATH!
    echo.
    echo Please install Qt from: https://www.qt.io/download
    echo Make sure to add Qt's bin directory to your PATH
    pause
    exit /b 1
)

REM Create .pro file
echo QT += core gui widgets > countdown_timer_qt.pro
echo CONFIG += c++11 >> countdown_timer_qt.pro
echo TARGET = countdown_timer_qt >> countdown_timer_qt.pro
echo TEMPLATE = app >> countdown_timer_qt.pro
echo SOURCES += countdown_timer_qt.cpp >> countdown_timer_qt.pro

REM Run qmake
qmake countdown_timer_qt.pro
if %ERRORLEVEL% NEQ 0 (
    echo qmake failed!
    pause
    exit /b 1
)

REM Compile with nmake (Visual Studio) or mingw32-make (MinGW)
if exist "C:\Program Files\Microsoft Visual Studio" (
    nmake
) else (
    mingw32-make
)

if %ERRORLEVEL% EQ 0 (
    echo.
    echo Compilation successful!
    echo Run: countdown_timer_qt.exe
) else (
    echo.
    echo Compilation failed!
)

pause
