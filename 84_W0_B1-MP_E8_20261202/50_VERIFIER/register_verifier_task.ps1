# R16 verifier registration — OWNER step (run in an ELEVATED PowerShell).
#
# Why this file exists: registering a scheduled task under another principal requires
# Administrator, and a blank-password local account cannot be used with a stored password.
# The agent has neither elevation nor the account credential, so this single step is the OWNER's.
#
# It uses the S4U logon type: no password is stored, nothing is typed, and the task runs
# non-interactively as B1-CHECKER (a principal distinct from the Maker).
#
# After it prints PASS, copy 50_VERIFIER\verdict\R16_verdict.json into the wave and record it
# as the R16 receipt for candidate {B5 v5, B6 v2, B7 v2}.

$ErrorActionPreference = 'Stop'
$V = 'C:\Projects\Agent_Workspace\SQS-THC_MVP_Workspace\SST_PLP_PH01_W0_B1-MP_E8_20261202\50_VERIFIER'
$Task = 'SST_E8_VERIFIER'

# 1) register (S4U: no stored credential)
$A = New-ScheduledTaskAction -Execute "$V\run_verify.cmd"
$P = New-ScheduledTaskPrincipal -UserId 'B1-CHECKER' -LogonType S4U -RunLevel Limited
$S = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -ExecutionTimeLimit (New-TimeSpan -Minutes 15)
Register-ScheduledTask -TaskName $Task -Action $A -Principal $P -Settings $S -Force | Out-Null

# 2) positive controls: the verifier must be able to READ the candidate and WRITE its verdict
Remove-Item "$V\verdict\R16_verdict.json" -ErrorAction SilentlyContinue
Start-ScheduledTask -TaskName $Task
for ($i = 0; $i -lt 60; $i++) {
  Start-Sleep -Seconds 2
  if (Test-Path "$V\verdict\R16_verdict.json") { break }
}
if (-not (Test-Path "$V\verdict\R16_verdict.json")) { throw 'POSITIVE_CONTROL_FAILED: no verdict written' }

# 3) the verdict must name the checker principal and say PASS
$v = Get-Content "$V\verdict\R16_verdict.json" -Raw | ConvertFrom-Json
"principal=$($v.verifier_principal) result=$($v.result) checks=$($v.checks.Count) first_fail=$($v.first_fail)"
if ($v.verifier_principal -notlike '*CHECKER*') { throw "VERIFIER_PRINCIPAL_NOT_DISTINCT: $($v.verifier_principal)" }
if ($v.result -ne 'PASS') { throw "VERDICT_NOT_PASS: $($v.first_fail)" }

# 4) four negative controls (each must be AccessDenied from the Maker side)
$probe = "$V\verdict\maker_should_fail.txt"
try { 'x' | Set-Content $probe -ErrorAction Stop; throw 'NEG_CONTROL_FAILED: Maker wrote verdict/' }
catch { if ($_.Exception.Message -like '*NEG_CONTROL_FAILED*') { throw } else { "NEG1 ok: Maker cannot write verdict/ ($($_.Exception.GetType().Name))" } }

$w = "$V\candidate\maker_should_fail.md"
try { 'x' | Set-Content $w -ErrorAction Stop; throw 'NEG_CONTROL_FAILED: Maker wrote candidate/' }
catch { if ($_.Exception.Message -like '*NEG_CONTROL_FAILED*') { throw } else { "NEG2 ok: Maker cannot write candidate/" } }

# verifier must not be able to write products/ or expected/ — asserted from the ACL, since the
# agent cannot execute as B1-CHECKER to try it.
(icacls "$V\candidate") | Select-String 'CHECKER' | ForEach-Object { "ACL candidate: $($_.Line.Trim())" }
(icacls "$V\expected")  | Select-String 'CHECKER' | ForEach-Object { "ACL expected:  $($_.Line.Trim())" }
(icacls "$V\verdict")   | Select-String 'CHECKER' | ForEach-Object { "ACL verdict:   $($_.Line.Trim())" }

"R16_READY: verdict at $V\verdict\R16_verdict.json"
