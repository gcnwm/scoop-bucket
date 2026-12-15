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

## Install MonControl (Dev)

```powershell
scoop bucket add gcnwm https://github.com/gcnwm/scoop-bucket
scoop install gcnwm/moncontrol-dev
moncontrol settings --json
```

[MonControl](https://github.com/gcnwm/moncontrol) (`moncontrol-dev`) tracks the rolling `dev` prerelease for Windows x64, kept separate from any future stable `moncontrol` manifest. It installs both the desktop app (`MonControl (Dev)` Start Menu shortcut) and the `moncontrol` CLI. Close MSI Gaming Intelligence before use.

## Updates

Once a week (Monday at 04:23 UTC), GitHub Actions checks BBDownNext's latest stable release and MonControl's rolling `dev` prerelease. `moncontrol-dev` is also synced immediately via `repository_dispatch` (`sync-moncontrol-dev`) when `gcnwm/moncontrol` publishes a new `dev` build. It commits updated download URLs and SHA-256 hashes only when an upstream release is newer than the version in this bucket.

To install a newer version on your machine:

```powershell
scoop update
scoop update bbdownnext moncontrol-dev
```
