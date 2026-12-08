# My COPR Repository

Spec files I maintain on [Fedora COPR](https://copr.fedorainfracloud.org/coprs/boobaa/).

All of these are tools I use daily, so they get updated and tested as I use them.

A [GitHub Action](.github/workflows/check-upstream-versions.yml) checks for new upstream releases daily and opens an issue when something is outdated.

## Installation Options

### Option 1: Individual Repositories
Enable only the specific tool you need:

```bash
sudo dnf copr enable boobaa/<package>
sudo dnf install <package>
```
*Example for lazygit:*
```bash
sudo dnf copr enable boobaa/lazygit
sudo dnf install lazygit
```

### Option 2: All-in-One Repository
Enable the all-in-one repo if you want access to all packages in a single repository:

```bash
sudo dnf copr enable boobaa/allinone
sudo dnf install <package>
```

---

## Packages

| Package | Description | Version | Upstream | Dedicated COPR | All-in-One Mirror |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **ab-download-manager** | A Download Manager that speeds up your downloads | 1.11.4 | [amir1376/ab-download-manager](https://github.com/amir1376/ab-download-manager) | [boobaa/ab-download-manager](https://copr.fedorainfracloud.org/coprs/boobaa/ab-download-manager/) | [boobaa/allinone](https://copr.fedorainfracloud.org/coprs/boobaa/allinone/package/ab-download-manager/) |
| **anki-bin** | Powerful, intelligent flash cards (precompiled binary release) | 26.09.5 | [ankitects/anki](https://github.com/ankitects/anki) | [boobaa/anki-bin](https://copr.fedorainfracloud.org/coprs/boobaa/anki-bin/) | [boobaa/allinone](https://copr.fedorainfracloud.org/coprs/boobaa/allinone/package/anki-bin/) |
| **bustd** | Lightweight OOM-killer daemon | 0.1.1 | [vrmiguel/bustd](https://github.com/vrmiguel/bustd) | [boobaa/bustd](https://copr.fedorainfracloud.org/coprs/boobaa/bustd/) | [boobaa/allinone](https://copr.fedorainfracloud.org/coprs/boobaa/allinone/package/bustd/) |
| **dbdelve** | Fast, native, multi-engine database client (precompiled binary release) | 0.8.0 | [ShayanAbbas1/dbdelve](https://github.com/ShayanAbbas1/dbdelve) | [boobaa/dbdelve](https://copr.fedorainfracloud.org/coprs/boobaa/dbdelve/) | [boobaa/allinone](https://copr.fedorainfracloud.org/coprs/boobaa/allinone/package/dbdelve/) |
| **devtray** | A lightweight system tray application to manage background development services | 2.1.3 | [wdsfgd/devtray](https://github.com/wdsfgd/devtray) | [boobaa/devtray](https://copr.fedorainfracloud.org/coprs/boobaa/devtray/) | [boobaa/allinone](https://copr.fedorainfracloud.org/coprs/boobaa/allinone/package/devtray/) |
| **edit** | Simple editor inspired by the MS-DOS Editor (Microsoft Edit) | 2.0.0 | [microsoft/edit](https://github.com/microsoft/edit) | [boobaa/edit](https://copr.fedorainfracloud.org/coprs/boobaa/edit/) | [boobaa/allinone](https://copr.fedorainfracloud.org/coprs/boobaa/allinone/package/edit/) |
| **floorp** | Floorp Web Browser (precompiled binary release) | 12.21.4 | [Floorp-Projects/Floorp](https://github.com/Floorp-Projects/Floorp) | [boobaa/floorp](https://copr.fedorainfracloud.org/coprs/boobaa/floorp/) | [boobaa/allinone](https://copr.fedorainfracloud.org/coprs/boobaa/allinone/package/floorp/) |
| **git-id** | Git account switcher | 1.1.2 | [se7uh/git-id](https://github.com/se7uh/git-id) | [boobaa/git-id](https://copr.fedorainfracloud.org/coprs/boobaa/git-id/) | [boobaa/allinone](https://copr.fedorainfracloud.org/coprs/boobaa/allinone/package/git-id/) |
| **gopeed** | A fast, modern download manager for HTTP, BitTorrent, Magnet, and ed2k | 2.0.0 | [GopeedLab/gopeed](https://github.com/GopeedLab/gopeed) | [boobaa/gopeed](https://copr.fedorainfracloud.org/coprs/boobaa/gopeed/) | [boobaa/allinone](https://copr.fedorainfracloud.org/coprs/boobaa/allinone/package/gopeed/) |
| **heronite** | Fast native game launcher for Steam, Epic, GOG, emulators and more | 2.1.0 | [RafaelGoulartB/Heronite](https://github.com/RafaelGoulartB/Heronite) | [boobaa/heronite](https://copr.fedorainfracloud.org/coprs/boobaa/heronite/) | [boobaa/allinone](https://copr.fedorainfracloud.org/coprs/boobaa/allinone/package/heronite/) |
| **lazygit** | Simple terminal UI for git commands | 0.67.0 | [jesseduffield/lazygit](https://github.com/jesseduffield/lazygit) | [boobaa/lazygit](https://copr.fedorainfracloud.org/coprs/boobaa/lazygit/) | [boobaa/allinone](https://copr.fedorainfracloud.org/coprs/boobaa/allinone/package/lazygit/) |
| **luciole** | Native Wayland file manager using Noctalia rendering and controls | 1.0.0 | [noctalia-dev/luciole](https://github.com/noctalia-dev/luciole) | [boobaa/luciole](https://copr.fedorainfracloud.org/coprs/boobaa/luciole/) | [boobaa/allinone](https://copr.fedorainfracloud.org/coprs/boobaa/allinone/package/luciole/) |
| **ludusavi** | Tool for backing up your PC video game save data | 0.31.0 | [mtkennerly/ludusavi](https://github.com/mtkennerly/ludusavi) | [boobaa/ludusavi](https://copr.fedorainfracloud.org/coprs/boobaa/ludusavi/) | [boobaa/allinone](https://copr.fedorainfracloud.org/coprs/boobaa/allinone/package/ludusavi/) |
| **lsfg-vk** | Lossless Scaling Frame Generation on Linux | 2.0.0 | [PancakeTAS/lsfg-vk](https://git.lsfg-vk.dev/lsfg-vk/) | [boobaa/lsfg-vk](https://copr.fedorainfracloud.org/coprs/boobaa/lsfg-vk/) | [boobaa/allinone](https://copr.fedorainfracloud.org/coprs/boobaa/allinone/package/lsfg-vk/) |
| **misterdownloadmanager** | Download manager that speeds up downloads with several connections | 0.5.2 | [anefzaoui/misterdownloadmanager](https://github.com/anefzaoui/misterdownloadmanager) | [boobaa/misterdownloadmanager](https://copr.fedorainfracloud.org/coprs/boobaa/misterdownloadmanager/) | [boobaa/allinone](https://copr.fedorainfracloud.org/coprs/boobaa/allinone/package/misterdownloadmanager/) |
| **ouch** | Painless compression in the terminal | 0.8.3 | [ouch-org/ouch](https://github.com/ouch-org/ouch) | [boobaa/ouch](https://copr.fedorainfracloud.org/coprs/boobaa/ouch/) | [boobaa/allinone](https://copr.fedorainfracloud.org/coprs/boobaa/allinone/package/ouch/) |
| **scrcpy** | Display and control your Android device | 5.0.1 | [Genymobile/scrcpy](https://github.com/Genymobile/scrcpy) | [boobaa/scrcpy](https://copr.fedorainfracloud.org/coprs/boobaa/scrcpy/) | [boobaa/allinone](https://copr.fedorainfracloud.org/coprs/boobaa/allinone/package/scrcpy/) |
| **shrew** | A tiny, fast, keyboard-first GPU text editor (vim + Sublime) | 0.2.0 | [perunok/shrew](https://github.com/perunok/shrew) | [boobaa/shrew](https://copr.fedorainfracloud.org/coprs/boobaa/shrew/) | [boobaa/allinone](https://copr.fedorainfracloud.org/coprs/boobaa/allinone/package/shrew/) |
| **yazi** | Blazing fast terminal file manager | 26.9.1 | [sxyazi/yazi](https://github.com/sxyazi/yazi) | [boobaa/yazi](https://copr.fedorainfracloud.org/coprs/boobaa/yazi/) | [boobaa/allinone](https://copr.fedorainfracloud.org/coprs/boobaa/allinone/package/yazi/) |
| **zellij** | A terminal workspace with batteries included | 0.46.1 | [zellij-org/zellij](https://github.com/zellij-org/zellij) | [boobaa/zellij](https://copr.fedorainfracloud.org/coprs/boobaa/zellij/) | [boobaa/allinone](https://copr.fedorainfracloud.org/coprs/boobaa/allinone/package/zellij/) |
