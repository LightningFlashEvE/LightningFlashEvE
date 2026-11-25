<p align="center">
  <img src="assets/hero.svg" width="100%" alt="Wright — AI Hardware & Embedded Systems Engineer. From idea to a working system.">
</p>

<p align="center">
  <b>AI 硬件 · 嵌入式系统 · 软硬件全栈</b><br>
  AI Hardware &amp; Embedded Systems Engineer · MVP Builder
</p>

<p align="center">
  <a href="#selected-work">代表作品 / Work</a> &nbsp; · &nbsp;
  <a href="#project-index">更多项目 / Projects</a> &nbsp; · &nbsp;
  <a href="#toolkit">技术能力 / Toolkit</a>
</p>

<br>

**从电路与固件，到 AI 与应用，把想法做成完整系统。**

我专注于 AI 硬件、边缘计算与工业自动化，连接电子电路、设备通信、应用软件和部署，构建可以运行、测试和展示的产品原型。

I build AI hardware and connected systems — bringing electronics, firmware, applications, and deployment together into prototypes you can test and demonstrate.

<br>

<a id="selected-work"></a>
## 01 / Selected Work · 代表作品

### 念 · Nian — 个人语音记忆助理 / Personal Voice Memory Assistant

把日常语音整理成可检索的记忆。录音转写后形成笔记和记忆，问询时可以回查相关原文和出处。项目涵盖移动 App 与配套的 Nian-DevKit，开发套件负责设备固件与通信协议。

Nian turns everyday recordings into searchable notes and memories, with answers that link back to the relevant source material. The project includes a mobile app and Nian-DevKit for device firmware and communication protocols.

[架构 / Architecture](https://github.com/LightningFlashEvE/case-studies/blob/main/nian/architecture.md) · [数据流 / Data flow](https://github.com/LightningFlashEvE/case-studies/blob/main/nian/data-flow.md) · [工程复盘 / Engineering lessons](https://github.com/LightningFlashEvE/case-studies/blob/main/nian/lessons.md)

### MultiPad · 效率键盘 / Programmable Keypad

一块带 8 个可编程按键、3 个旋钮、1 块彩屏和 2 块 OLED 的桌面键盘。工作模式支持多层快捷键和电脑性能监测，养宠模式在 STM32 固件上运行桌宠，可通过 USB 在 Windows 软件里配置和互动。

A desktop keypad with eight programmable keys, three rotary encoders, one color display, and two OLEDs. Work mode supports layered shortcuts and PC performance monitoring. Pet mode runs on the STM32 firmware and can be configured and controlled from the Windows app over USB.

[查看源码与使用说明 / Source and guide](https://github.com/LightningFlashEvE/MultiPad)

### 其他代表作品 / More Selected Work

[查看全部公开工程案例 / Browse all public case studies](https://github.com/LightningFlashEvE/case-studies)

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/LightningFlashEvE/dispenser-ai"><img src="assets/dispenser.svg" width="100%" alt="dispenser-ai — Edge AI and industrial automation"></a>
<h3><a href="https://github.com/LightningFlashEvE/dispenser-ai">AI 自动配药系统 ↗</a></h3>
<p>在 Jetson 上连接本地语音 AI、结构化任务、规则校验与设备控制。</p>
<p>Local AI meets industrial workflows, with user confirmation and rule validation before control execution.</p>
<p><code>Jetson</code> <code>Qwen</code> <code>FastAPI</code> <code>MCP</code></p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/LightningFlashEvE/case-studies/tree/main/inkseat"><img src="assets/inkseat.svg" width="100%" alt="InkSeat — Cloud-managed low-power E-Ink displays"></a>
<h3><a href="https://github.com/LightningFlashEvE/case-studies/tree/main/inkseat">InkSeat · 墨席 ↗</a></h3>
<p>低功耗彩色墨水屏桌牌，连接嵌入式固件、模板编辑器与云端服务。</p>
<p>Cloud-managed E-Ink desk signs, from embedded firmware to browser-based content design and distribution.</p>
<p><code>ESP32</code> <code>E-Ink</code> <code>IoT</code> <code>Docker</code></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/LightningFlashEvE/case-studies/tree/main/shiyin-ai-meeting-notes"><img src="assets/shiyin.svg" width="100%" alt="Shiyin AI — Meeting transcription and summaries"></a>
<h3><a href="https://github.com/LightningFlashEvE/case-studies/tree/main/shiyin-ai-meeting-notes">Shiyin AI · 拾音 ↗</a></h3>
<p>实时转写、本地发言人识别与会议总结。录音和声纹本地存储，转写与总结使用云端 API。</p>
<p>A Windows meeting app with local speaker identification and recording storage, plus cloud transcription and summaries.</p>
<p><code>Electron</code> <code>Speech AI</code> <code>LLM</code> <code>SQLite</code></p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/LightningFlashEvE/ai-driven-smart-house-hunting"><img src="assets/house.svg" width="100%" alt="AI House Hunting — Maps and intelligent listing analysis"></a>
<h3><a href="https://github.com/LightningFlashEvE/ai-driven-smart-house-hunting">AI 智能看房 ↗</a></h3>
<p>以地图为核心，整合 AI 房源分析、多位置通勤圈与地铁线路。</p>
<p>Map-based rental search with AI-assisted listing analysis, commute areas, and subway routes.</p>
<p><code>JavaScript</code> <code>Maps</code> <code>LLM</code> <code>Docker</code></p>
</td>
</tr>
</table>

<br>

<a id="project-index"></a>
## 02 / Project Index · 更多项目

### 设备采集与工业软件 · Data Acquisition & Industrial Software

| 项目 · Project | 简介 · Overview |
| :--- | :--- |
| [双路摄像头采集系统 / Dual-Camera Capture](https://github.com/LightningFlashEvE/case-studies/tree/main/dual-camera-capture) | 第一人称与俯视双路 4K 采集、同步标注、实验包与 NAS 校验上传。<br>Dual-view 4K capture, synchronized annotations, experiment packaging, and verified NAS uploads. |
| [高通量钙钛矿配药控制 / Perovskite Dispensing Control](https://github.com/LightningFlashEvE/high-throughput-perovskite-medication-system) | 面向高通量配药设备的 C++ / Qt 控制软件，包含工艺流程可视化与设备交互模块。<br>C++ / Qt software for high-throughput dispensing equipment, with workflow visualization and device interaction modules. |
| [ESP32 LED Control](https://github.com/LightningFlashEvE/esp32-led-control) | 基于 ESP-IDF 的 Wi-Fi 热点与 Web LED 控制，支持浏览器操作和状态显示。<br>An ESP-IDF Wi-Fi access point and web interface for LED control and status feedback. |

### 工程工具与互动实验 · Engineering Tools & Interactive Projects

| 项目 · Project | 简介 · Overview |
| :--- | :--- |
| [EasyEDA Circuit Skill](https://github.com/LightningFlashEvE/light-easyeda-circuit-skill) | 个人 EasyEDA 电路设计工作流 Skill。<br>A personal skill for circuit design workflows in EasyEDA. |
| [弹幕猜词 / Guess Danmaku Game](https://github.com/LightningFlashEvE/guess-danmaku-game) | 基于语义相似度的弹幕猜词直播互动游戏。<br>A livestream word-guessing game driven by semantic similarity. |
| [仙凡录数值平衡 / Xianfanlu Balance](https://github.com/LightningFlashEvE/xianfanlu-balance) | 游戏数值平衡评估项目。<br>A project for evaluating game balance and progression systems. |
| [仙侠 RPG / XianxiaRPG](https://github.com/LightningFlashEvE/XianxiaRPG) | 使用 Unity 构建的仙侠 RPG 游戏项目。<br>A xianxia role-playing game project built with Unity. |

<br>

<a id="toolkit"></a>
## 03 / Engineering Toolkit · 技术能力

**Electronics → Firmware → Connectivity → Applications & AI → Deployment**

<details>
<summary><b>展开完整技术栈 / Explore the full toolkit</b></summary>

| 方向 · Area | 技术与能力 · Technologies & Capabilities |
| :--- | :--- |
| **嵌入式与电路 · Embedded & Electronics** | ESP32 / STM32 / Nordic · C/C++ · Embedded Linux · 原理图与 PCB / Schematic & PCB design · 传感器与低功耗 / Sensors & low-power systems |
| **设备通信与控制 · Connectivity & Control** | BLE / Wi-Fi · UART / SPI / I²C · RS485 / RS232 / CAN · Modbus / MQTT / TCP/IP · 电机与执行器 / Motors & actuators |
| **AI 与边缘计算 · AI & Edge Computing** | NVIDIA Jetson · Local LLMs · ASR / TTS · Computer Vision · AI Agents · MCP Servers & Tools |
| **应用与后端 · Applications & Backend** | Python · JavaScript / TypeScript · FastAPI · Vue · Flutter · Qt · REST / WebSocket · SQLite / PostgreSQL |
| **原型与部署 · Prototyping & Deployment** | 3D 打印 / 3D printing · 机械原型 / Mechanical prototyping · PCB / SMT · 系统联调 / System integration · Docker · Linux |

</details>

<br>

## 04 / Let's Build · 合作交流

**AI 硬件 MVP · 智能设备 · 工业自动化 · 软硬件一体化原型**

从使用场景和约束出发，用完整原型验证关键假设，让各层协同工作，并通过设备反馈与清晰的状态管理支持联调。

I start with the use case, validate assumptions with integrated prototypes, and make system behavior observable through device feedback and clear states.

欢迎产品原型与技术合作交流。<br>
Open to focused collaborations on AI hardware, embedded systems, and device-connected applications.

<br>

<p align="center"><sub>WRIGHT &nbsp; / &nbsp; HARDWARE × SOFTWARE × INTELLIGENCE</sub><br><b>把系统真正跑通。 / Make it work.</b></p>
