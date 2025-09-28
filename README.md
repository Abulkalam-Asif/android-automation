# Punjab Anti Dengue App Automation

This project automates the Punjab Anti Dengue Android application using Appium and Python. It demonstrates how to:
- Launch the app
- Navigate the dashboard
- Click Urdu-labeled buttons
- Capture and confirm images
- Select dropdowns and radio buttons
- Save a form

## Prerequisites

- **Windows 10/11**
- **Python 3.10+**
- **Node.js (for Appium server)**
- **Android Emulator or Device**
- **Appium Server**
- **Punjab Anti Dengue app installed on device/emulator**

## Setup Instructions

### 1. Clone or Download the Project

Place all files in a folder, e.g. `android-automation`.

### 2. Install Python Dependencies

Open PowerShell in the project folder and run:
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 3. Install and Start Appium Server

Install Appium globally:
```powershell
npm install -g appium
appium driver install uiautomator2
```
Start Appium server:
```powershell
appium
```

### 4. Configure Device/Emulator
- Enable USB debugging (for physical device)
- Start Android emulator (for virtual device)
- Ensure the Punjab Anti Dengue app is installed

### 5. Configure `.env` File
Edit `.env` to match your device/emulator:
```
PLATFORM_NAME=Android
AUTOMATION_NAME=UIAutomator2
DEVICE_NAME=emulator-5554
PLATFORM_VERSION=15
```

## Running the Automation Script

Activate the virtual environment and run:
```powershell
python script.py
```

## What the Script Does

1. Launches Punjab Anti Dengue app
2. Navigates to dashboard
3. Clicks the "جنرل" (General) button
4. Clicks the "کوڑا کرکٹ" (Garbage) button
5. Clicks the "Before" camera button, captures and confirms image
6. Clicks the "After" camera button, captures and confirms image
7. Selects town (Haroonabad) and UC (15/1R)
8. Checks "Indoor" radio button
9. Clicks "SAVE" button

## Customization
- Update selectors in `script.py` if UI changes
- Change `.env` for different devices/emulators
- Add more steps for other dashboard buttons

## Troubleshooting
- Ensure Appium server is running
- Device/emulator is connected and unlocked
- App is installed and visible
- Use PowerShell for Windows commands
- If selectors fail, use UIAutomatorViewer to inspect elements

## References
- [Appium Documentation](https://appium.io/docs/en/about-appium/intro/)
- [Python Appium Client](https://github.com/appium/python-client)
- [Punjab Anti Dengue App](https://play.google.com/store/apps/details?id=com.punjab.antidengue)

---

**This project is for educational and automation demonstration purposes only.**