# Desktop Commander — first verified remote execution
Date: 2026-12-01. Status: confirmed read-only round trip.

## Provenance
Wayne: INFINITY, Desktop Commander 0.3.4, Windows PowerShell.
Garth: ChatGPT, openai-mcp client 1.0.0.
Host log received 07:23:23, completed 07:23:26 (host clock, timezone not independently verified). PID 3160. Transport broadcast_v1; MQTT transport disabled; mobile handoff enabled; async fallback disabled. Dispatch online; last seen age 49906 ms.
Client device discovery independently reported Infinity online. One discovery call and one execution call observed; billable quota delta not measured.

## Command
```powershell
$p = Join-Path $env:USERPROFILE 'Downloads'; Write-Output $p; Get-ChildItem -LiteralPath $p -File -Recurse -Force -ErrorAction Continue | Sort-Object Length -Descending | Select-Object -First 5 FullName,Length | ConvertTo-Json -Compress
```
Requested timeout: 3000 ms. Recursive, includes hidden files. No file mutation requested.

## Corroborated output
Both host log supplied by operator and client result report the following exact byte lengths. Personal filenames, username, nested application directory and opaque call/device/instance identifiers are redacted for repository publication; original evidence remains in conversation.
```json
[
 {"FullName":"<Downloads>/[video].mp4","Length":172646170},
 {"FullName":"<Downloads>/[installer].exe","Length":20627968},
 {"FullName":"<Downloads>/Thumbs.db","Length":1373184},
 {"FullName":"<Downloads>/[nested directory]/Thumbs.db","Length":1351680},
 {"FullName":"<Downloads>/[photo].jpg","Length":1128458}
]
```
Total: 197127460 bytes (approximately 188 MiB).
Process 3160 finished execution. No explicit numeric exit code supplied.

## Nonfatal warnings
PowerShell profile.ps1 line 22: Set-PSReadLineOption -PredictionSource History: predictive suggestion feature cannot be enabled because console output does not support virtual terminal processing or is redirected (ArgumentException).
Line 26: Set-PSReadLineOption -PredictionViewStyle ListView: handle is invalid (IOException).
Warnings did not prevent JSON output or process completion. Consider a no-profile shell or conditional interactive-only PSReadLine settings in a separate approved test; no profile changes made.

## Conclusions and limits
Confirmed: cloud ChatGPT can dispatch a read-only command to INFINITY and retrieve structured results; host/client evidence agrees. Approximately three seconds between host log timestamps, not a precise latency benchmark. Not verified: G: workspace, local MCP path, unattended scheduling, quota accounting, broader access boundaries, or resilience. Next: restricted workspace and repeatable read-only health-report round trip with correlation ID, timestamps and independent observation. No installation or configuration changes performed in this experiment.
