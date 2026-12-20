@echo off
setlocal
cd /d "%~dp0"

if not exist "tests\__init__.py" (
    echo ERROR: test suite is missing from this project folder.
    echo.
    echo This is an incomplete or outdated local copy of the repository.
    echo Do not create tests\__init__.py manually: the test files themselves are missing.
    echo Download the current main branch archive:
    echo https://github.com/marty-doc/wotapi_python3.11.0/archive/refs/heads/main.zip
    echo Extract it to a new folder, then run this file again.
    exit /b 2
)

where py >nul 2>nul
if not errorlevel 1 (
    py -3.11 -m unittest discover -s tests -v
) else (
    python -m unittest discover -s tests -v
)
set "TEST_EXIT=%ERRORLEVEL%"
echo.
if "%TEST_EXIT%"=="0" (
    echo All discovered tests passed.
) else (
    echo Tests failed. Review the traceback above.
)
exit /b %TEST_EXIT%
