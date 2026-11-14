import subprocess
import os

def run_command(command: str) -> None:
    print(f"Running: {command}")
    try:
        subprocess.run(command, check=True, shell=True, text=True)
    except subprocess.CalledProcessError as e:
        print(f"Error occurred while running '{command}': {e}")

def main():
    if os.name != 'nt':
        print("Warning: This script is intended to run on Windows.")

    packages = [
        ["winget", "install", "--id", "9NKSQGP7F2NH", "-e"],
        ["winget", "install", "Microsoft.PowerShell", "--source", "winget"],
        ["winget", "install", "Microsoft.PowerToys", "--source", "winget"],
        ["winget", "install", "-e","--id" , "ArminOsaj.AutoDarkMode"],
        ["winget", "install", "Raycast", "--source", "msstore"],
        ["winget", "install", "--id", "7zip.7zip", "--exact", "--source", "winget"],
        ["winget", "install", "--id", "sharkdp.bat", "--exact", "--source", "winget"],
        ["winget", "install", "--id", "Espanso.Espanso", "--exact", "--source", "winget"],
        ["winget", "install", "--id", "voidtools.Everything", "--exact", "--source", "winget"],
        ["winget", "install", "--id", "eza-community.eza", "--exact", "--source", "winget"],
        ["winget", "install", "--id", "sharkdp.fd", "--exact", "--source", "winget"],
        ["winget", "install", "--id", "AdrienAllard.FileConverter", "--exact", "--source", "winget"],
        ["winget", "install", "--id", "Mozilla.Firefox", "--exact", "--source", "winget"],
        ["winget", "install", "--id", "Schniz.fnm", "--exact", "--source", "winget"],
        ["winget", "install", "--id", "junegunn.fzf", "--exact", "--source", "winget"],
        ["winget", "install", "--id", "Git.Git", "--exact", "--source", "winget"],
        ["winget", "install", "--id", "Google.Chrome", "--exact", "--source", "winget"],
        ["winget", "install", "--id", "LocalSend.LocalSend", "--exact", "--source", "winget"],
        ["winget", "install", "--id", "ezwinports.make", "--exact", "--source", "winget"],
        ["winget", "install", "--id", "BrechtSanders.WinLibs.POSIX.UCRT", "--exact", "--source", "winget"],
        ["winget", "install", "--id", "Neovim.Neovim", "--exact", "--source", "winget"],
        ["winget", "install", "--id", "Notepad++.Notepad++", "--exact", "--source", "winget"],
        ["winget", "install", "--id", "JanDeDobbeleer.OhMyPosh", "--exact", "--source", "winget"],
        ["winget", "install", "--id", "KDE.Okular", "--exact", "--source", "winget"],
        ["winget", "install", "--id", "Python.Python.3.15", "--exact", "--source", "winget"],
        ["winget", "install", "--id", "qBittorrent.qBittorrent", "--exact", "--source", "winget"],
        ["winget", "install", "--id", "SoftwareOK.Q-Dir", "--exact", "--source", "winget"],
        ["winget", "install", "--id", "BurntSushi.ripgrep.MSVC", "--exact", "--source", "winget"],
        ["winget", "install", "--id", "Starship.Starship", "--exact", "--source", "winget"],
        ["winget", "install", "--id", "dbrgn.tealdeer", "--exact", "--source", "winget"],
        ["winget", "install", "--id", "Telegram.TelegramDesktop", "--exact", "--source", "winget"],
        ["winget", "install", "--id", "Hashicorp.Vagrant", "--exact", "--source", "winget"],
        ["winget", "install", "--id", "vim.vim", "--exact", "--source", "winget"],
        ["winget", "install", "--id", "VideoLAN.VLC", "--exact", "--source", "winget"],
        ["winget", "install", "--id", "Microsoft.VisualStudioCode", "--exact", "--source", "winget"],
        ["winget", "install", "--id", "wez.wezterm", "--exact", "--source", "winget"],
        ["winget", "install", "--id", "GNU.Wget2", "--exact", "--source", "winget"],
        ["winget", "install", "--id", "RamenSoftware.Windhawk", "--exact", "--source", "winget"],
        ["winget", "install", "--id", "ajeetdsouza.zoxide", "--exact", "--source", "winget"],
    ]

    for package in packages:
        print(f"Running: {' '.join(package)}")
        run_command(' '.join(package))

    print("Setup completed successfully!")

if __name__ == "__main__":
    main()
