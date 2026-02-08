@echo off
setlocal

rem Shortcut to run MPI scripts using the mpi-run command (if installed) or run_mpi.py
rem Usage: scripts\run_mpi.bat <script_path> [num_processes]

set SCRIPT=%~1
set NP=%~2

if "%SCRIPT%"=="" (
    echo Usage: %~0 [script_path] [num_processes]
    echo Example: %~0 examples\mpi_hello.py 4
    exit /b 1
)

where mpi-run >nul 2>nul
if %ERRORLEVEL% EQU 0 (
    if "%NP%"=="" (
        mpi-run "%SCRIPT%"
    ) else (
        mpi-run "%SCRIPT%" -n %NP%
    )
) else (
    echo [!] mpi-run not found in PATH, falling back to python run_mpi.py
    if "%NP%"=="" (
        python "%~dp0..\run_mpi.py" "%SCRIPT%"
    ) else (
        python "%~dp0..\run_mpi.py" "%SCRIPT%" -n %NP%
    )
)

endlocal
