# Cheater-Park 开发进展 · 2026-12-13

**Phase 0 已完成工程骨架，设备验证仍受阻。** 两个共享包通过类型检查，四个工程均能生成开发签名包。测试手机上的原厂客户端与两种融合客户端都无法打开 DevTool，尚未完成工程配对、部署和运行验证。

## 当前可用范围

| 模块 | 已完成 | 仍待验证或实现 |
| --- | --- | --- |
| [根工程](../src/) | 保留官方联系卡示例，作为构建对照 | 模拟器和眼镜实跑 |
| [park-core](../packages/park-core/) | 兼容基线、配对载荷校验、传输选择与能力快照判定 | 宿主实际能力采集、协议实现与联调 |
| [ui-kit](../packages/ui-kit/) | 状态行和分区标题 | 真机可读性与交互 |
| [Agents Anywhere](../apps/agents-anywhere/) 和 [AI & KB](../apps/ai-knowledge/) | 各自独立的入口及占位场景 | 任务派发、状态回读与知识库问答 |
| [spike-poc](../spike-poc/src/probes.ts) | P1–P5 的问题、验收标准和降级方案 | 探针调用与设备实测，五项均为 `pending-device` |

## 本次复验

Windows，Node.js 24.24.0，npm 11.21.3，`@rayneo/rapp-pack` 1.0.0。发布包声明 Core 1.0.0、API Level 1、最低 API Level 1、最低 Runtime 1.0.0。项目以 Strix OS `1.0.8.13` 为兼容起点。

在根目录及三个应用目录分别安装依赖并执行 `npm.cmd run check`、`npm.cmd run build`。两个共享包分别执行 `npm.cmd run check`，使用根项目的 TypeScript。各应用通过相对路径引用共享源码。

| 应用 ID | 字节 | SHA-256 |
| --- | ---: | --- |
| `com.cheaterio.park` | 6510 | `f779d5a832c0866c224d4b4661734abf53a69b34e1608699ef427e1f310b0f19` |
| `com.cheaterio.park.spike` | 8078 | `188b9ad55283d2e6395446a6a924ce63b415900aacaf29aeaab9318ff7d8db49` |
| `com.cheaterio.park.agents` | 6494 | `1cba3085a3ee1505f2cee23622746976fb6c705655d6bc5ac2188ce6b15c7d55` |
| `com.cheaterio.park.knowledge` | 6499 | `ad7af77fd6d247d14efc1befa09300668cac14bc8fd2350049693b25cf05eab9` |

四个包版本均为 `0.1.0+1`，开发签名验证通过。独立计算的文件哈希均与打包输出及签名身份中的归档哈希一致。表中数值仅对应本次构建，初始值保留在 [task-1 收据](TASK_1_SKELETON_RECEIPT.md)。尚未进行发行签名或上架。

## 宿主阻塞与判断

华为 YAL-AL10（Android 10）上，RayNeo AI 1.1.0（579）的 GUARD、NORMAL 和全新安装的原厂版本均在 `CoreManager.requireCore` 报 `STORE_SECURITY_UNAVAILABLE`。原厂核心预热已出现相同错误，两次主动打开 DevTool 都退回开发者模式。故障发生在工程配对前，原厂环境也能独立复现。日志没有给出设备密钥操作失败的底层原因。

PC 模拟器负责显示，仍依赖手机加载运行时。iOS 原厂客户端可进入 DevTool 来自用户反馈，尚无配对或部署回执。详见[同机对照](HOST_STORE_SECURITY_DIAGNOSIS.md)、[厂商复现材料](RAYNEO_DEVTOOL_REPRO.md)和[兼容设计](PARK_COMPAT_BASELINE.md)。

## 继续验证的顺序

1. 确认宿主能保持 DevTool 打开。连接显示设备与工程，部署 `spike-poc`，核对部署回执及首屏。
2. 分别核验 P1 网络授权与重连、P2 小部件后台刷新、P3 跨场景唤醒、P4 音频队列与打断、P5 外部链接回调。每份记录注明宿主、固件和显示目标，音频结论须真机复核。
3. 收齐五项结果后再确定技术路线。依赖和验收口径见[任务看板](PARK_TASK_BOARD.md)，其他仓库的状态以各自记录为准。
