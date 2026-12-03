# Hyprland Monitor Configuration Generator

A lightweight Python tool to dynamically generate monitor configurations for [Hyprland](https://hyprland.org/) on Arch Linux (or any other Linux distribution running Hyprland).

---

## 📋 Prerequisites

Make sure you have the following requirements met on your system:

* **OS:** Arch Linux (or compatible Linux distribution)
* **Window Manager:** Hyprland
* **Python:** Python 3.x with standard libraries (`json`, `subprocess`, `os`)

---

## 🛠️ Installation & Setup

### 1. Download Script
Place `generator.py` anywhere in your system (preferably inside `~/.config/hypr/`).

### 2. Configure Path (Optional)
Open `generator.py` and set the target location for your generated monitor configuration file:

```python
OUTPUT = os.path.expanduser("~/.config/hypr/monitors.lua")
```

---

## Hyprland Integration

Hyprland uses standard `.lua` files. To integrate the generated configuration:

1. Create file monitors.lua trough "touch monitors.lua" in ~/.config/hypr 
2. Open your main Hyprland configuration file: `~/.config/hypr/hyprland.lua`
3. Add the following line to include the generated monitor settings:


```ini
package.path = os.getenv("HOME") .. "/.config/hypr/?.lua;" .. package.path
require("monitors")
```

---

## 🚀 Usage

Run the Python script to fetch the current setup via `hyprctl` and write the output:

```bash
python3 generator.py
```

### Automatic Execution (Optional)
To automatically regenerate your monitor settings every time Hyprland starts, add this line to your `~/.config/hypr/hyprland.lua`:

```ini
hl.exec_cmd("python3 ~/.config/hypr/generator.py")

```

---

## 🔍 How it Works

1. Queries current connected monitors using `hyprctl monitors -j`.
2. Parses resolution, refresh rate, position offset, and scaling factor.
3. Formats parameters into valid Hyprland monitor syntax.
4. Outputs the final result to OUTPUT (monitors.lua)
