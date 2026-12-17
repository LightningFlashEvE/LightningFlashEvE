<img src="assets/hero.svg" width="100%" alt="Wright · AI 全栈工程师 · 嵌入式系统、边缘计算与智能硬件">

<p align="center">
  <b>简体中文</b> / <a href="https://github.com/LightningFlashEvE/LightningFlashEvE/blob/main/README.en.md">English</a>
  · <a href="#user-content-更多项目">更多项目</a>
  · <a href="https://github.com/LightningFlashEvE/case-studies">案例</a>
</p>

我是 **Wright**，AI 全栈工程师，专注于嵌入式系统、边缘计算与智能硬件。负责 AI 智能产品的全栈研发、技术架构设计及软硬件系统集成，推动人工智能技术在实际业务场景中的产品化落地，覆盖从技术可行性验证、原型开发到产品迭代的完整研发流程。最近，我也把和多个 AI 一起维护代码库的经验整理成了一套项目模板。

<p align="center">
  <a href="https://github.com/LightningFlashEvE/AI-Engineering-Template"><img width="32%" src="assets/engineering.svg" alt="AI Engineering Template · 查看多智能体协作模板"></a>
  <a href="https://github.com/LightningFlashEvE/case-studies/blob/main/nian/architecture.md"><img width="32%" src="assets/nian.svg" alt="念 Nian · 查看语音记忆架构"></a>
  <a href="https://github.com/LightningFlashEvE/MultiPad"><img width="32%" src="assets/multipad.svg" alt="MultiPad · 查看效率键盘源码和使用说明"></a>
</p>

### [AI Engineering Template](https://github.com/LightningFlashEvE/AI-Engineering-Template) · 多智能体协作

固件和 App 可以在独立的 Git 工作树里并行开发。每个模块同一时间只让一个 AI 写代码，其他 AI 负责只读审查。合并和发布由人决定。

[接入已有项目](https://github.com/LightningFlashEvE/AI-Engineering-Template/blob/main/BOOTSTRAP.md) · [版本记录（英文）](https://github.com/LightningFlashEvE/AI-Engineering-Template/blob/main/CHANGELOG.md)

### [念 · Nian](https://github.com/LightningFlashEvE/case-studies/blob/main/nian/architecture.md) · 能回查原话的语音记忆助理

“上次说周三交材料，后来改到哪天了？”念把手机或外接设备的录音整理成可检索的笔记。遇到计划变更，可以顺着回答里的出处回到对应时间的转写原文，核对两次说法。

[系统架构](https://github.com/LightningFlashEvE/case-studies/blob/main/nian/architecture.md) · [从录音到回答](https://github.com/LightningFlashEvE/case-studies/blob/main/nian/data-flow.md) · [技术选型](https://github.com/LightningFlashEvE/case-studies/blob/main/nian/trade-offs.md) · [工程复盘](https://github.com/LightningFlashEvE/case-studies/blob/main/nian/lessons.md)

### [MultiPad](https://github.com/LightningFlashEvE/MultiPad) · 键盘里住着一只垂耳兔

平时用八个按键和三个旋钮执行快捷操作，切到养宠模式，按键可以投喂，按住大旋钮转动就能摸兔头。兔子在 STM32 上跑，推球时连灯下的影子都会跟着动。Windows 应用通过 USB 配置键盘，还能接入 AI 编排动作。

[源码与说明](https://github.com/LightningFlashEvE/MultiPad) · [下载应用与固件](https://github.com/LightningFlashEvE/MultiPad/releases/latest) · [桌宠 MCP 工具](https://github.com/LightningFlashEvE/MultiPad/blob/main/docs/pet-mcp.md)

## 更多项目

| 项目 | 做了什么 |
| --- | --- |
| [AI 自动配料](https://github.com/LightningFlashEvE/dispenser-ai) | Jetson 把语音指令转成配料任务，经人工确认和规则校验后再交给设备。 |
| [墨席 · InkSeat](https://github.com/LightningFlashEvE/case-studies/tree/main/inkseat) | 从浏览器向低功耗彩色墨水屏桌牌分发内容，核对屏幕是否已刷新。 |
| [双路采集](https://github.com/LightningFlashEvE/case-studies/tree/main/dual-camera-capture) | 对齐第一视角、俯视画面和实验标注，打包上传到 NAS 后校验文件。 |
| [拾音 · Shiyin AI](https://github.com/LightningFlashEvE/case-studies/tree/main/shiyin-ai-meeting-notes) | Windows 会议助手在本地识别说话人，调用云端服务转写和总结。 |
| [Speaking Coach](https://github.com/LightningFlashEvE/speaking-coach) | 用英语模拟面试、点单等场景，边聊边看字幕，结束后查看表达建议。 |
| [AI 智能看房](https://github.com/LightningFlashEvE/ai-driven-smart-house-hunting) | 在地图上对比房源、多个目的地的通勤范围和地铁线路。 |

<details>
<summary><b>硬件工具、工业软件与互动实验</b></summary>

- **电路与联网**　[EasyEDA 电路设计工作流](https://github.com/LightningFlashEvE/light-easyeda-circuit-skill) · [ESP32 安卓配网](https://github.com/LightningFlashEvE/esp32-provisioning-app) · [网页控制 LED](https://github.com/LightningFlashEvE/esp32-led-control)
- **仪器控制**　[高通量钙钛矿配料控制](https://github.com/LightningFlashEvE/high-throughput-perovskite-medication-system) · [固体加料称重调试](https://github.com/LightningFlashEvE/case-studies/blob/main/powder-testing/architecture.md)
- **互动实验**　[弹幕猜词](https://github.com/LightningFlashEvE/guess-danmaku-game) · [仙凡录数值平衡](https://github.com/LightningFlashEvE/xianfanlu-balance) · [修仙录](https://github.com/LightningFlashEvE/XiuxianLu) · [仙侠 RPG](https://github.com/LightningFlashEvE/XianxiaRPG)

</details>

## 技术与合作

- **硬件与固件**　原理图与 PCB、机械原型、ESP32、STM32、Nordic、C/C++、嵌入式 Linux
- **通信与控制**　BLE、Wi-Fi、UART、SPI、I²C、RS485、CAN、Modbus、MQTT
- **边缘计算与 AI 应用**　Jetson、语音识别与合成、本地大模型、MCP、Flutter、Qt、TypeScript、Python、FastAPI、Docker

欢迎交流 AI 智能产品全栈研发、软硬件系统集成、边缘计算落地与工业自动化。具体项目的问题和想法，可以直接在对应仓库提 Issue。

[全部公开仓库](https://github.com/LightningFlashEvE?tab=repositories&type=public) · [工程案例与技术取舍](https://github.com/LightningFlashEvE/case-studies)
