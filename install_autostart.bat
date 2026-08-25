@echo off
REM Enregistre demarrer.bat comme tache planifiee Windows,
REM demarree automatiquement a chaque ouverture de session.
schtasks /create /tn "KalamScienceServer" /tr "\"C:\Windows\System32\cmd.exe\" /c \"\"C:\Users\pc\veille-kalam-science\demarrer.bat\"\"" /sc onlogon /rl limited /f
if %errorlevel% neq 0 (
  echo.
  echo Echec. Essaie de relancer ce fichier en clic droit -^> "Executer en tant qu'administrateur".
  pause
  exit /b 1
)
echo.
echo Tache planifiee creee : KalamScienceServer (demarrage a l'ouverture de session^).
pause
