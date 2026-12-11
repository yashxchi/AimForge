# 🎯 AimForge — Flick Aim Trainer

<p align="center">
  <b>A lightweight, precision-focused aim training application built with Python and Pygame.</b>
  <br>
  Train your flick accuracy. Improve your reaction time. Track your performance.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Game%20Engine-Pygame-green" />
  <img src="https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey" />
  <img src="https://img.shields.io/badge/Status-Initial%20Release-orange" />
</p>

---

## 🚀 Overview

**AimForge** is a minimal desktop aim trainer designed to help players improve their mouse aiming skills through focused flick-shot training.

The application provides a clean training environment where targets appear at random positions. Players must quickly aim and eliminate targets while maintaining accuracy.

Whether you're a casual gamer or a competitive FPS player, AimForge provides a simple way to practice and measure your aiming performance.

## ✨ Features

- 🎯 **Flick Training:** Practice quick and accurate target acquisition.
- ⏱️ **60-Second Sessions:** Complete focused training sessions.
- 📊 **Performance Tracking:** Monitor your score, hits, misses and accuracy.
- ⚡ **Reaction Time:** Measure how quickly you hit each target.
- 🖱️ **Custom Crosshair:** Minimal crosshair for focused aiming.
- 🎨 **Minimal UI:** Clean, dark-themed training interface.
- 🔄 **Quick Restart:** Start another training session instantly.
- 🖥️ **Resizable Window:** Adjust the game window to your preference.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pygame | Game engine, rendering and input |
| PyInstaller | Windows executable packaging |

## 📁 Project Structure

```text
AimForge/
│
├── main.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation

### Prerequisites

- Python 3.10 or newer
- pip package manager
- Windows, Linux or macOS

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/AimForge.git
```

### 2. Navigate to the project

```bash
cd AimForge
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Launch AimForge

```bash
python main.py
```

## 🎮 Controls

| Input | Action |
|---|---|
| Left Mouse Button | Shoot targets |
| Enter | Start / Restart training |
| Escape | End session / Exit |

## 📈 Performance Metrics

After each session, AimForge displays:

- **Final Score:** Points earned during training.
- **Hits:** Successfully eliminated targets.
- **Misses:** Unsuccessful shots.
- **Accuracy:** Percentage of successful shots.
- **Average Reaction Time:** Average time taken to hit targets.

## 📦 Build a Windows Executable

You can package AimForge into a standalone Windows executable using PyInstaller.

Install PyInstaller:

```bash
python -m pip install pyinstaller
```

Build the executable:

```bash
pyinstaller --onefile --windowed --name AimForge main.py
```

Your executable will be available inside:

```text
dist/AimForge.exe
```

## 🔮 Future Improvements

Planned features for future releases:

- Multiple target-size difficulties.
- Moving-target tracking mode.
- Grid Shot training.
- Custom sensitivity settings.
- Personal best and session history.
- Additional crosshair customization.
- More advanced performance analytics.

## 👨‍💻 Developer

**Created and developed by YASHXCHI**

Independent software development project focused on gaming tools, Python development and interactive applications.

<p align="center">
  <b>YASHXCHI</b>
  <br>
  <i>Building. Learning. Improving.</i>
</p>

---

<p align="center">
  Made with ❤️ and Python by <b>YASHXCHI</b>
</p>