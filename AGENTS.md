## 项目概述
AP（AudioPrecision）自动化测试控制项目，用于音频分析仪、电源和手机设备的自动化控制与测试。

## 技术栈
- **语言**：Python
- **核心依赖**：
  - `pyvisa` - 仪器（电源）控制
  - `pythonnet` - 调用 .NET DLL（AudioPrecision.API）
  - `yaml` - 配置文件解析
- **运行环境**：Windows（涉及 .NET DLL 和 USB 仪器控制）

## 目录结构
```
AP/
├── AP/                          # 核心控制模块
│   ├── ap.py                    # AudioPrecision 主控制脚本
│   ├── ap copy.py               # 备用脚本
│   ├── IT6722A.py               # IT6722A 电源控制
│   ├── adb_test.py              # ADB 手机控制器
│   ├── AudioPrecision.API.dll   # AP 动态链接库
│   └── AudioPrecision.API2.dll  # AP 动态链接库
```

## 关键入口 / 核心模块
- `AP/AP/ap.py` - AudioPrecision 音频分析仪主入口
- `AP/AP/IT6722A.py` - IT6722A 可编程电源控制
- `AP/AP/adb_test.py` - Android 设备 ADB 控制

## 运行与预览
- 项目为命令行脚本，无 Web 界面
- 直接运行 Python 脚本：`python AP/AP/ap.py`
- 依赖环境：Windows + Python + USB 连接的 AP 仪器和电源设备

## 用户偏好与长期约束
- 使用 pythonnet 3.x，需显式调用 `load()` 初始化
- DLL 路径通过 `get_dll_path()` 动态获取
- 电源地址需根据实际设备修改

## 常见问题和预防
- pythonnet 导入需先调用 `load()`，否则 clr 模块不可用
- 仪器设备需物理连接并正确配置 VISA 地址
- 部分脚本依赖 Windows 特定库（如 winsound）
