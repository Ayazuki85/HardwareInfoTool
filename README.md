# 硬件信息工具箱

Windows 硬件信息显示工具，采用 PyQt5 图形界面，可实时查看计算机硬件配置信息。

![界面预览](example.png)

## 系统要求

- Windows 10/11 操作系统
- Python 3.8+

## 安装与使用

1. 下载 `dist/HardwareInfoTool.exe`
2. 双击运行即可，无需安装任何环境

## 项目结构

```
HardwareInfoTool/
├── hardware_info.py    # 硬件检测逻辑（CLI）
├── hardware_gui.py     # PyQt5 图形界面
├── build.spec          # PyInstaller 打包配置
├── AGENTS.md           # 开发指南
├── README.md           # 用户文档
├── example.png         # 界面截图
├── ico.svg             # SVG 图标
├── icon.ico            # 程序图标
├── build/              # 构建临时文件（已忽略）
└── dist/               # 编译输出的可执行文件（已忽略）
```

## 技术实现

### 硬件检测方案

| 硬件类型 | 检测方式       | 说明                                           |
| ---- | ---------- | -------------------------------------------- |
| CPU  | WMI        | Win32_Processor                              |
| GPU  | NVML + WMI | 优先使用 pynvml 获取显存                             |
| 内存   | WMI        | Win32_PhysicalMemory                         |
| 磁盘   | WMI        | Win32_DiskDrive                              |
| 显示器  | WMI + 注册表  | Win32_VideoController + 注册表                  |
| 声卡   | WMI        | Win32_SoundDevice                            |
| 网卡   | WMI        | Win32_NetworkAdapter                         |
| 系统版本 | 注册表        | SOFTWARE\Microsoft\Windows NT\CurrentVersion |

## 界面设计

- **背景** - 蓝色渐变 (#1E88E5 → #42A5F5)
- **标题字体** - 28px 黑体 (SimHei)
- **内容字体** - 17px 宋体 (SimSun) / Times New Roman
- **布局** - 滚动列表，支持多行显示

## 许可证

MIT License

## 致谢

感谢以下开源项目：

- [PyQt5](https://www.riverbankcomputing.com/software/pyqt/)
- [python-wmi](https://github.com/tjguk/wmi)
- [pynvml](https://github.com/gpuopenlibraries/pynvml)
- [opencode](https://github.com/anomalyco/opencode)


