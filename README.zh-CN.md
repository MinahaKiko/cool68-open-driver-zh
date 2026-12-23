# COOL 68 开放驱动应用

**简体中文** | [English](README.md)

> **关于本仓库** —— 本仓库基于原项目 [fernandoorteganu-glitch/Cool-68-open-driver--EN](https://github.com/fernandoorteganu-glitch/Cool-68-open-driver--EN)（上游 `main` 分支）进行二次开发，在完整保留原版功能的基础上增加了以下改进：
> - **简体中文本地化**：完整翻译界面与操作提示；支持在运行时切换界面语言（**设置 → 外观 → 语言**），首次启动自动跟随 Windows 显示语言，并记住你的选择。
> - **界面焕新与白天 / 黑夜主题**：默认改为白底黑字的浅色主题，并在侧边栏底部和设置页提供「白天 / 黑夜」一键切换；Windows 标题栏也会跟随当前主题切换深浅。
> - **界面布局与操作逻辑优化**：重新设计灯效、性能调校、高级按键、设置四个页面，所有内容在一屏内完整显示、无需滚动；灯效列表直接展开；性能调校改为上方整行按键热力图 + 下方三列调校面板与行程示意；设置页采用左右两栏布局；较长的说明文字自动换行；切换语言或主题时就地重建界面并停留在当前页面。
>
> 下方截图为原版深色界面；本仓库默认使用新的浅色主题。

一款面向 **达尔优 COOL 68** 霍尔效应键盘的开源桌面应用。它用来替代厂商的配置软件：灯光与单键 RGB、按键重映射、宏、霍尔效应调校（触发行程、快速触发、死区）、高级按键、配置文件、回报率，以及实时查看每个按键被按下的深度。

它直接通过 USB（HID）与键盘通信，因此**无需安装驱动，也不需要厂商软件**。

![键位映射](docs/screenshots/keymap.png)

| 灯效 | 性能调校 |
|---|---|
| ![灯效](docs/screenshots/lighting.png) | ![性能调校](docs/screenshots/performance.png) |

## 下载

从 **[Releases](../../releases)** 页面获取 **`COOL68-Open-Driver-Setup-x.y.z.exe`**，运行即可。它只为你当前用户安装（无需管理员权限），会添加开始菜单项，并附带卸载程序（Windows 设置 → 应用）。

Windows 10/11，64 位，键盘通过 USB 线缆连接。

| 平台 | 状态 |
|---|---|
| **Windows** | 现已可用 |
| **macOS** | 即将推出 |
| **Linux** | 即将推出 |

> **首次启动时 Windows SmartScreen 可能会发出警告**（“Windows 已保护你的电脑”）。安装包使用自签名证书签名，Windows 默认不信任该证书，因此发布者会显示为未知。请点击 **更多信息 → 仍要运行**。如果想校验下载文件，可将它的哈希与发布页面上的哈希进行比对：
> `Get-FileHash .\COOL68-Open-Driver-Setup-1.0.0.exe`。全部源码都在这里；详见 [docs/SIGNING.md](docs/SIGNING.md)。

## 功能一览

| 页面 | |
|---|---|
| **仪表盘** | 固件、配置文件切换、回报率（1000 / 2000 / 4000 / 8000 Hz）、Win 锁定、动态灯光预览 |
| **键位映射** | 点击按键，选择它的功能。三层（第 0 层、Fn 层、第 2 层）：按键、修饰键、多媒体、快捷键、鼠标按键、你的宏、原始数值。**恢复该层默认值** 可以撤销任何误操作 |
| **灯效** | 全部 20 种灯效按各自支持的特性分组并直接完整展开；色环、亮度/速度、多彩、侧边灯，以及单键上色画笔。预览会为每种灯效播放动画 |
| **性能调校** | 单键 **触发行程（0.1–4.0 mm）**、**快速触发**、**死区**、预设、热力图，以及 **实时视图**：按下按键，观察开关行程示意图的变化 |
| **宏** | 录制或手动输入按键序列，上传到键盘，并分配到按键上 |
| **高级按键** | 切换、点按/长按、SOCD（最后输入 / 优先 / 中性）以及多点按键 |
| **设置** | 语言（English / 简体中文）、主题（白天 / 黑夜）、休眠时间、组合键模式、自动校准、超频模式、配置文件名称 |

## 安全吗？

* 它只发送**配置命令**，从不刷写固件，因此不会把键盘变砖。
* 它只打开 USB ID 为 `372E:1083` 的设备，不会触碰任何其它设备。
* 所有设置都可以在应用中改回来。如果改键出了问题，使用 **键位映射 → 恢复该层默认值**。
* 它是**非官方**项目，与达尔优没有任何关联。使用风险由你自行承担（见 [许可证](LICENSE)）。

## 使用须知

* 同一时间只能有一个程序访问键盘的配置接口，因此如果你安装了厂商软件，请**关闭厂商应用**。本应用不需要它。
* 更改回报率会让键盘在 USB 上短暂重新出现。应用会自动重连；拔下并重新插上数据线后也会自动重连。
* **灯效预览是模拟效果**。灯效由键盘自己运行，键盘无法回报 LED 的实际状态，因此预览是按灯效在真实键盘上的效果匹配制作的。
* 拔下并重新插上键盘后，它仍会显示你设置的背光颜色，但不再*回报*该颜色，因此在重新选择颜色之前，灯效页无法显示当前颜色。
* 在这款键盘上，**多彩** 只有开/关两种状态（固定的黄色调色板）。固件没有可选调色板。
* 侧边灯的效果只有编号、没有名称；请逐一尝试。
* `Fn+Tab` 和 `Fn+\` 在固件中有定义但不起作用；应用会将它们标记为 *无功能*。
* 不支持：动态按键和“结束”类型的高级按键，以及重新校准开关。

## 界面语言与主题

应用首次启动时会跟随 Windows 显示语言：简体中文 Windows 启动后为中文，其余系统启动后为英文；主题默认为新的浅色（白底黑字）主题。你可以随时在 **设置 → 外观** 或侧边栏底部的快捷开关中切换语言（English / 简体中文）与主题（白天 / 黑夜），选择立即生效、会被记住，且切换时停留在当前页面。Windows 标题栏也会跟随当前主题切换深浅。

若只想为单次运行强制指定语言或主题，可使用 `--lang` / `--theme` 参数或 `COOL68_LANG` / `COOL68_THEME` 环境变量：

```powershell
python gui.py --lang zh_CN --theme light    # 简体中文 + 白天（默认样式）
python gui.py --lang en --theme dark        # English + 原版深色
$env:COOL68_LANG = "zh_CN"; $env:COOL68_THEME = "light"; python gui.py
```

启动时的语言优先级为：`--lang` → `COOL68_LANG` → 设置中保存的选择 → Windows 显示语言；主题优先级为：`--theme` → `COOL68_THEME` → 设置中保存的选择 → 浅色（默认）。

界面文案以 `{英文原文: 译文}` 字典的形式存放在 `app/locales/<code>.py` 中，通过 `app.i18n.tr()` 查找。词条中缺失的字符串会自动回退为英文。若要新增一种语言，请创建 `app/locales/<code>.py` 并在 `app/locales/__init__.py` 中注册；浅色与深色两套配色定义在 `app/theme.py` 的 `LIGHT` / `DARK` 中。

## 已测试环境

COOL 68，固件 `0x0124`，USB `372E:1083`，有线连接。其它共享此协议的达尔优键盘可能可以部分工作，但尚未测试，而且应用只会打开 COOL 68 的 USB ID。

## 从源码构建

```powershell
git clone https://github.com/MinahaKiko/cool68-open-driver-zh
cd cool68-open-driver-zh
python -m pip install -r requirements-dev.txt
python gui.py                 # 运行应用
python -m pytest              # 单元测试（不需要连接键盘）
python tools/hardware_selftest.py --yes     # 可选：在真实键盘上测试，会恢复所有设置
powershell -ExecutionPolicy Bypass -File scripts\build.ps1     # 在 release/ 中构建安装包（需要 Inno Setup）
```

更多内容见 [docs/BUILDING.md](docs/BUILDING.md)。USB 协议（从键盘自身的通信数据逆向分析得到）记录在 [docs/PROTOCOL.md](docs/PROTOCOL.md) 中。`cool68.py` 是一个独立的 Python 驱动，可在你自己的脚本中使用：

```python
from cool68 import Cool68
kb = Cool68()
print(kb.get_light())                       # {'mode': 16, 'brightness': 20, ...}
kb.set_key(0, 98, 0x68)                     # 第 0 层：Insert -> F13
kb.close()
```

## 参与贡献

欢迎提交 Issue 和 Pull Request，尤其是：**macOS 和 Linux 支持**、**翻译**、其它键盘/固件版本、灯效的精确外观，以及 *使用须知* 中任何你可以改进的地方。提交更改前请先运行 `python -m pytest`。

## 许可证

[MIT](LICENSE)。内置字体（Poppins、Rajdhani）采用 SIL Open Font License 授权；详见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。
