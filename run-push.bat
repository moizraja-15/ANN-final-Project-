@echo off
setlocal enabledelayedexpansion

echo.
echo ========================================
echo  Pushing to GitHub
echo ========================================
echo.

cd /d c:\Users\Minicabees\Downloads\pdd-project

if errorlevel 1 (
    echo ERROR: Failed to change directory
    pause
    exit /b 1
)

echo [*] Current directory: %CD%
echo.

echo [*] Updating README.md...
echo # ANN-final-Project- >> README.md
echo [OK] README.md updated

echo.
echo [*] Initializing git repository...
git init
echo.

echo [*] Adding README.md...
git add README.md
echo.

echo [*] Creating first commit...
git commit -m "first commit"
echo.

echo [*] Renaming branch to main...
git branch -M main
echo.

echo [*] Adding remote origin...
git remote add origin https://github.com/moizraja-15/ANN-final-Project-.git
echo.

echo [*] Pushing to GitHub...
echo.
echo [INFO] Authenticating with GitHub - follow the browser or terminal prompts
echo.
git push -u origin main

echo.
echo ========================================
if errorlevel 0 (
    echo [SUCCESS] Push complete!
) else (
    echo [ERROR] Push failed
)
echo ========================================
echo.
echo Repository: https://github.com/moizraja-15/ANN-final-Project-
echo.
pause
