# AGENTS.md - Development Guidelines

## Project Overview
Windows hardware information tool with PyQt5 GUI. Displays CPU, GPU, RAM, disk, monitor, audio, and network info.

## Environment Setup

```bash
# 1. Activate environment (REQUIRED before any command)
conda activate myenv2

# 2. Install dependencies (first time only)
pip install wmi psutil pyqt5 pynvml pyinstaller
```

**Important**: All commands must run in the activated `myenv2` terminal.

## Commands

### Run Application
```bash
python hardware_gui.py      # GUI application
python hardware_info.py     # CLI hardware info (prints to console)
```

### Build Executable
```bash
rm -rf build dist
pyinstaller --clean build.spec
# Output: dist/HardwareInfoTool.exe
```

### Testing
- No formal test framework; testing is manual via CLI/GUI
- To test individual components, run `hardware_info.py` and verify output
- For VRAM testing, inspect `get_gpu_info()` in `hardware_info.py`
- Verify UI rendering by running `hardware_gui.py`

## Code Style Guidelines

### Imports
- Standard library first (platform, datetime, winreg)
- Third-party second (wmi, psutil, PyQt5, pynvml)
- Use absolute imports; no relative imports
- Group PyQt5 imports with parentheses for multi-line

```python
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout)
from PyQt5.QtCore import Qt, QTimer
```

### Naming Conventions
- **Classes**: PascalCase (`HardwareInfo`, `HardwareWindow`)
- **Functions/Methods**: snake_case (`get_gpu_info`, `refresh_info`)
- **Variables**: snake_case (`gpu_list`, `vram_gb`)
- **Constants**: UPPER_SNAKE_CASE
- **Private**: Leading underscore (`_internal_helper`)

### Function Structure
```python
def get_gpu_info(self):
    """获取显卡信息"""  # Chinese docstring
    gpu_list = []
    # Implementation...
    return "\n".join(gpu_list) if gpu_list else "未知"
```
- Chinese docstrings describing purpose
- try-except blocks for hardware detection
- Return fallback values ("未知") on failure

### Error Handling
- Wrap hardware detection in try-except blocks
- Never crash on hardware query failures
- Return meaningful fallback values
- Log errors silently (user-facing app)

```python
try:
    from pynvml import nvmlInit, nvmlDeviceGetCount
    nvmlInit()
    # ... hardware queries
except:
    pass  # Fallback to alternative methods
```

### Type Hints
- Use type hints for parameters and return values
- Keep simple; avoid over-engineering
- Handle Union types for hardware values that may vary

### String Formatting
- Use f-strings for interpolation
- Use Chinese for UI text and labels
- Use `\n` for multi-item listings (not ` / `)

### PyQt5 Styling
- Use QSS (Qt Style Sheets) for styling
- Define styles in stylesheet strings on widgets
- Use transparent backgrounds for overlay widgets
- Font families: SimHei (titles), SimSun (content), Times New Roman

```python
self.setStyleSheet("""
    QLabel#titleLabel {
        color: #FFFFFF;
        font-size: 28px;
        font-family: "SimHei", "Microsoft YaHei";
    }
""")
```

## File Structure
```
HardwareInfoTool/
├── hardware_info.py    # Hardware detection logic (CLI)
├── hardware_gui.py     # PyQt5 GUI application
├── build.spec          # PyInstaller configuration
├── AGENTS.md           # Development guidelines
├── README.md           # User documentation
├── example.png         # UI screenshot
├── ico.svg             # SVG icon
├── icon.ico            # Application icon
├── build/              # Build artifacts (gitignore)
└── dist/               # Compiled executables (gitignore)
```

## Key Patterns

### Hardware Detection Fallback
1. Primary: pynvml for NVIDIA GPUs
2. Fallback: WMI queries
3. Final fallback: Return "未知"

### Multi-item Display
```python
return "\n".join(item_list)  # Good
return " / ".join(item_list)  # Avoid
```

### Memory Calculations
```python
vram_gb = int(total_ram) // (1024**3)
```

### String Encoding
```python
name = nvmlDeviceGetName(handle)
if isinstance(name, bytes):
    name = name.decode('utf-8')
```

## UI Requirements
- Blue gradient background (#1E88E5 to #42A5F5)
- Title: 28px SimHei, white
- Content: 17px SimSun/Times New Roman, white
- Scrollable detail section

## Testing Checklist
- [ ] GPU shows VRAM size (e.g., "RTX 3050 (4GB)")
- [ ] Monitor shows resolution/refresh rate (e.g., "1920x1080@60Hz")
- [ ] System shows edition in Chinese (e.g., "Windows 10 专业版")
- [ ] Multi-item fields use newlines (disk, audio, network)
- [ ] No white background boxes (transparent only)
- [ ] All text readable on blue gradient

## Common Issues

**VRAM not showing**: Ensure pynvml is installed and NVIDIA driver is active

**Chinese text garbled**: Check file encoding is UTF-8

**Build fails**: Use `--clean --no-capture-output` flags

**Monitor shows generic**: Registry access may require admin privileges

## Commit Guidelines
- Format: `[SCOPE] description` where SCOPE is [GUI], [HW], or [BUILD]
- Example: `[HW] Add AMD/Intel VRAM detection via WMI`
- NEVER commit changes unless explicitly asked by user

## Git Safety
- NEVER update git config
- NEVER run destructive commands (push --force, hard reset)
- NEVER skip hooks (--no-verify, --no-gpg-sign)
- NEVER force push to main/master
- Avoid git commit --amend; use NEW commit if hook fails
