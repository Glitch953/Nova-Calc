# Nova Calc

A simple scientific calculator for Windows with a GUI and a terminal mode.

## Description

This is a calculator written in plain Python with no extra libraries. It handles the normal operations (`+ − × ÷`), powers, percentages, factorials, roots, trigonometry in degrees or radians, logarithms, and the constants `pi` and `e`. It also has memory buttons (`MC MR M+ M-`), an `Ans` key, and a history list you can click to reuse old calculations. For Windows there is a ready-to-run `NovaCalc.exe`

## Screenshots

![Calculator](screenshot.png)

## Getting Started


* Windows 10 or 11 (for the `.exe`)
* To run from source: Python 3.8+ (Tkinter is needed for the GUI)

### Installing

* Go to the [Releases](https://github.com/Glitch953/Scientific-Calculator/releases) page
* Download `NovaCalc.exe` from the latest release


* Terminal version:

```
python main.py --cli
```

## Help

* Windows SmartScreen warning: click "More info" then "Run anyway" (the exe is not code-signed).
* Wrong sin/cos/tan result: check the `DEG` / `RAD` button.
* `No module named 'tkinter'` on Linux: `sudo apt install python3-tk`

```
python main.py --help
```

## License

This project is licensed under the MIT License - see the LICENSE.md file for details

## Author

Ahmad Alhalawani