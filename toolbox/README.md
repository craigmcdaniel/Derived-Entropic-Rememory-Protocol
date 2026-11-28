# Personal scripting toolbox

## Workflow
1. Preserve the gold template. Copy and rename it before editing.
2. Open the copy in your editor. Find CHANGE or INSERT comments.
3. Python: keep imports and helper functions outside main; indent executable code inside main. PowerShell: keep param() first and put executable code inside try.
4. Preserve original course examples separately. Adapt existing entry points rather than nesting them blindly.
5. Run from the toolbox directory with `python reference.py` or `pwsh -NoProfile -File ./reference.ps1` (Windows PowerShell: `powershell -NoProfile -File .\reference.ps1`). Do not dot-source these templates: they contain exit statements.
6. Check exit status: PowerShell `$LASTEXITCODE`; Bash `echo $?`.

## Template index
| Template | Purpose |
|---|---|
| reference | General script scaffold |
| file_read | Read lines from a text file |
| file_write | Create a new text file without overwriting |
| loop | Iterate over a list |
| function | Define and call a reusable function |
| json_read | Parse and display JSON |
| logging | Timestamped progress messages |
| arguments | Noninteractive command-line parameters |
| path_check | Validate an input file |

Each template has a .py and .ps1 version. Sample paths are relative to the working directory. The file_write example intentionally fails if output.txt exists. No third-party packages required. Python syntax checked; PowerShell runtime validation depends on availability. These are proposed templates, not existing repository gold scripts.

