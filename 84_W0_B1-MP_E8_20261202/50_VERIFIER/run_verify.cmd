@echo off
rem R16 verifier launcher — no secrets, absolute paths only.
set V=C:\Projects\Agent_Workspace\SQS-THC_MVP_Workspace\SST_PLP_PH01_W0_B1-MP_E8_20261202\50_VERIFIER
"C:\Program Files\nodejs\node.exe" "%V%\tools\verify_e8.mjs" --candidate-dir "%V%\candidate" --pins "%V%\expected\pins.json" --specs "%V%\expected\specs.json" --out "%V%\verdict\R16_verdict.json"
exit /b %ERRORLEVEL%
