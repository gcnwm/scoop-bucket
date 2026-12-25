# Scoop bucket

Personal [Scoop](https://scoop.sh/) bucket for Windows.

## Install BBDownNext

```powershell
scoop bucket add gcnwm https://github.com/gcnwm/scoop-bucket
scoop install gcnwm/bbdownnext
bbdownnext --version
```

The [BBDownNext](https://github.com/KaiHuaDou/BBDownNext) CLI supports x64 and ARM64. Its command is `bbdownnext` so it can coexist with the original `bbdown`. Install FFmpeg with `scoop install ffmpeg` if you need to merge audio and video.

BBDownNext stores login data in its application directory. If you want to keep it across upgrades, back up `BBDown.data` from `scoop prefix bbdownnext` and restore it to the new installation. Treat this file as a credential and do not share it.

## Install MonControl

```powershell
scoop bucket add gcnwm https://github.com/gcnwm/scoop-bucket
scoop install gcnwm/moncontrol
moncontrol settings --json
```

[MonControl](https://github.com/gcnwm/moncontrol) is available for Windows x64 in two channels:

- `moncontrol`: stable releases
- `moncontrol-dev`: the rolling `dev` prerelease, with a `MonControl (Dev)` Start Menu shortcut

Each installs the desktop app and the `moncontrol` CLI. Install only one of them, because both provide the same command. To switch, uninstall the other first. Close MSI Gaming Intelligence before use.

## Updates

Once a week (Monday at 04:23 UTC), GitHub Actions checks the latest BBDownNext and MonControl releases. The MonControl manifests are also synced as soon as `gcnwm/moncontrol` publishes a stable or dev build (`sync-moncontrol` and `sync-moncontrol-dev` dispatches). It commits updated download URLs and SHA-256 hashes only when an upstream release is newer than the version in this bucket.

To install a newer version on your machine:

```powershell
scoop update
scoop update bbdownnext moncontrol
```
