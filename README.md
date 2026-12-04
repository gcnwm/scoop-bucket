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

## Updates

GitHub Actions checks the latest stable upstream release daily and commits updated download URLs and SHA-256 hashes to this bucket. Maintainers can also run **BBDownNext** manually from the Actions tab on the default branch.

To install a newer version on your machine:

```powershell
scoop update
scoop update bbdownnext
```
