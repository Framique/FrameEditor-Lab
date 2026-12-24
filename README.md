# Frame Editor Lab

This page has the ready-to-install Frame Editor Lab download. The app's code is in this repository only as a locked file.

Frame Editor edits podcasts filmed with one or more cameras. It lines the cameras up by sound, cuts to whoever is talking, removes long pauses and mistakes, writes Telugu captions in English letters, and exports the finished video, or an XML timeline for Premiere and DaVinci Resolve. Your videos stay on your computer.

**This is an early test version.**

## Download

| File | Computer |
|---|---|
| [FrameEditor-Lab-Mac-AppleSilicon.dmg](https://github.com/Framique/FrameEditor-Lab/releases/latest/download/FrameEditor-Lab-Mac-AppleSilicon.dmg) | Mac with an Apple chip (M1 or newer), macOS 14 or newer |
| [FrameEditor-Lab-Windows-Setup.exe](https://github.com/Framique/FrameEditor-Lab/releases/latest/download/FrameEditor-Lab-Windows-Setup.exe) | Windows 10 or 11, 64-bit |

## Install on a Mac

1. Open the `.dmg` and drag **Frame Editor** into **Applications**.
2. Open Frame Editor. The first time, macOS stops it, because the app is not registered with Apple yet. Click **Done**.
3. Open **System Settings > Privacy & Security**, scroll down and click **Open Anyway**. You only do this once.

## Install on Windows

1. Open `FrameEditor-Lab-Windows-Setup.exe`.
2. If Windows says it protected your PC, that is because the app is not registered with Microsoft yet. Click **More info**, then **Run anyway**.
3. Click through the setup. Frame Editor is then on your desktop and in the Start menu.

## Updates

Frame Editor looks for a new version when it opens. When there is one, click **Update now** at the top. It downloads the update, closes, and opens again by itself.

Have 0.1.1 or older? Install the newest version once from this page. After that, updates come by themselves.

## Good to know

The first time you open it, sign in with your Google account. You need internet for that once. The sign-in page lists what is sent: your name, email, computer type, app version and error messages. Your videos, sound, words and file names are never sent.

The first time it writes down a talk, Frame Editor downloads its Telugu speech model (about 140 MB). After that it works without internet.

Finished videos and captions are saved in the **Frame Editor** folder inside **Movies** (Mac) or **Videos** (Windows).

## Open-source parts

Frame Editor includes FFmpeg (GNU GPL version 3, [source code](https://ffmpeg.org/download.html)) and other open-source software. All licenses are in `Licenses.txt` inside the app. Mac: right-click Frame Editor, **Show Package Contents**, **Contents > Resources**. Windows: right-click the desktop icon, **Open file location**.
