# Import the Chocolatey Profile that contains the necessary code to enable
# tab-completions to function for `choco`.
# Be aware that if you are missing these lines from your profile, tab completion
# for `choco` will not function.
# See https://ch0.co/tab-completion for details.
$ChocolateyProfile = "$env:ChocolateyInstall\helpers\chocolateyProfile.psm1"
if (Test-Path($ChocolateyProfile)) {
  Import-Module "$ChocolateyProfile"
}

#fnm
fnm env --use-on-cd | Out-String | Invoke-Expression

#Modules
# PSReadLine
Set-PSReadLineOption -PredictionSource History
Set-PSReadLineOption -BellStyle None

# Ctrl+u: apagar do cursor até o início da linha (como no bash/zsh)
Set-PSReadLineKeyHandler -Chord 'Ctrl+u' -Function BackwardDeleteInput

# Fzf
Import-Module PSFzf
# replace 'Ctrl+t' and 'Ctrl+r' with your preferred bindings:
Set-PsFzfOption -PSReadlineChordProvider 'Ctrl+t' -PSReadlineChordReverseHistory 'Ctrl+r'


#Zoxide
# For zoxide v0.8.0+
if (Get-Command zoxide -ErrorAction SilentlyContinue) {
   Invoke-Expression (& {
       $hook = if ($PSVersionTable.PSVersion.Major -lt 6) { 'prompt' } else { 'pwd' }
       (zoxide init --hook $hook powershell | Out-String)
   })
}

function t{exit}

# Eza
if (Get-Command eza -ErrorAction SilentlyContinue) {
    Remove-Alias ls -ErrorAction SilentlyContinue

    function ls  { eza --icons --classify=auto @args }
    function l  { eza -l --icons --classify=auto @args }
    function ll  { eza -l --icons --classify=auto @args }
    function la  { eza -a --icons --classify=auto @args }
    function lla { eza -la --icons --classify=auto @args }
    function lt  { eza --tree --icons --classify=auto @args }
}

#Aliases
function normal_pwd{
  Write-Host $pwd.Path
}
Set-Alias pwd normal_pwd
#Neovim alias config, in this case, since nv is a constant its required to force
Remove-Item -Force Alias:nv
Set-alias nv nvim
# end
Set-alias c clear
Set-alias clipcopy clip.exe


#aliases to git binaries
Set-alias head "C:\Program Files\Git\usr\bin\head.exe"
Set-alias tail "C:\Program Files\Git\usr\bin\tail.exe"
Set-alias grep "C:\Program Files\Git\usr\bin\grep.exe"
Set-alias sed "C:\Program Files\Git\usr\bin\sed.exe"
Set-alias awk "C:\Program Files\Git\usr\bin\gawk.exe"
Set-alias touch "C:\Program Files\Git\usr\bin\touch.exe"
Set-alias less "C:\Program Files\Git\usr\bin\less.exe"
Set-alias find "C:\Program Files\Git\usr\bin\find.exe"
Set-alias rm "C:\Program Files\Git\usr\bin\rm.exe"
Set-alias rmdir "C:\Program Files\Git\usr\bin\rmdir.exe"
Set-alias column "C:\Program Files\Git\usr\bin\column.exe"
 
#{{Functions}}
function which ($command){
  Get-Command -Name $command -ErrorAction SilentlyContinue |
    Select-Object -ExpandProperty Path -ErrorAction SilentlyContinue
}

function vif(){
  nvim -o $(fzf --layout=reverse --height=50% --read0 --print0 --exit-0)
}

function vid {
   nvim . 
}


function copyfile($file){
  Get-content $file | clip.exe
}

#alias ..=cd .., just like in zsh
function ..{ Set-Location ..}

#git functions
Set-alias g git
function gaa{git add .}
function gau {git add -u}
function gpl {git pull}
function gs {git status}

# need special treatment, both constants
Remove-Item -Force Alias:gp
function gp {git push origin HEAD}
Remove-Item -Force Alias:gcm
function gcm($message){git commit -m "$message"}

#Oh my Posh
oh-my-posh init pwsh --config ~/Developer/remote/windows_setup/hunk.toml | Invoke-Expression
