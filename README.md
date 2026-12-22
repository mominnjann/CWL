<div align="center">

## <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#4ade80" stroke-width="2" stroke-linecap="round" style="vertical-align:-4px"><rect x="2" y="3" width="20" height="18" rx="3" fill="#1e1e1e"/><path d="M7 9l3 3-3 3m5 0h5"/></svg> Command Line Web Launcher

A lightweight CLI application for creating
standalone web applications on Linux.

![Platform](https://img.shields.io/badge/Platform-Linux-orange)
![Python](https://img.shields.io/badge/Python-3.8+-blue)
![Version](https://img.shields.io/badge/Version-1.0.0-green)
![License](https://img.shields.io/badge/License-MIT-yellow)
![Bash](https://img.shields.io/badge/Bash-4EAA25?style=for-the-badge&logo=gnubash&logoColor=white)
![Chromium](https://img.shields.io/badge/Chromium-4285F4?style=for-the-badge&logo=googlechrome&logoColor=white)

</div>

## 📌 About

CWL is a command-line utility that allows users
to create and manage standalone web applications.

## 🎯 For Whom?

For those who suck at opening their favourite websites again and again in their regular browser. CWL satisfies you by allowing you to create web launchers directly from your terminal, giving your favourite websites an app-like experience. Pin them to your desktop dock, access them whenever you want, and enjoy a simple, free, and convenient way of using the web.

## ✨ Features

- Create web application launchers.
- Manage installed applications.
- Access your websites directly from Docks.
- App Like Experience.
- Saves Time and Easy Accessibility.
- No need to open browser again and again.

## 📸 Preview

<div align="center">
<img src="./images/preview.png" width="200" alt="Application Preview">
<img src="./images/cmd.png" width="200" alt="Application Preview">
</div>

## 🖥️ Tech Used
- PY SCRIPTING[.py]
- BASH Scripting[.sh]
- freeDesktop Extension[.Desktop]
- Modules [configparser, os, request, urllib, pathlib, shuttil, argparse,setuptools]
- Chrome Browser

## ⚙️ INSTALLATION
```bash
$ git clone https://github.com/mominnjann/CWL 
$ cd CWL/src
$ chmod +x *.sh
$ sudo bash install_chrome.sh  #For Installing Chrome
$ sudo bash build.sh # For building apt
Done ! You have successfully installed CWL. Use CWL --help for usage details

# To Delete The CWL from system Use
$ sudo apt remove CWL
```
## 💻 Usage

```bash
cwl create Google https://google.com
cwl list
cwl delete Google
```

## 📋 Requirements

| Requirement | Version |
|---|---|
| Python | 3.8+ |
| OS | Linux |
| Browser | Chrome |

## 💻 Compatibility

- **Debian-based:** Debian, Ubuntu, Mint, Kali, Pop!_OS.
- **Arch-based:** Arch, Manjaro, EndeavourOS.
- **Fedora-based:** Fedora, Nobara.
- **openSUSE:** Tumbleweed, Leap.

**Note:** `.deb` installer is currently supported on Debian-based distributions.

## 📝 Task List

* ✅ CLI Support
* ✅ Terminal Argument Support
* ✅ Web Icon Integration
* ⬜ GUI Support


## 🤝 Contributing

Contributions are welcome!

1. Fork the repository.
2. Create a new branch.
3. Make your changes.
4. Submit a pull request.

## 📜 [License](./src/DEBIAN/copyright)

This project is licensed under the MIT License.

