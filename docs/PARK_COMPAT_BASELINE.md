# Park 双 SDK 兼容设计：以 Strix OS 1.0.8.13 为起点

> 指令来源：用户 2026-12-13「设计兼容以 Strix OS 1.0.8.13 固件为起点」。
> 对齐基线：`PARK_DUAL_SDK_PROPOSAL.md` v1.1（Cheater-IO/docs/park-migration）× SDK 实物 `node_modules/@rayneo/rapp-pack/sdk-release.json`。
> 状态：设计稿（设备无关部分已落地代码并通过静态检查；真机/模拟器实测收据待 task-2…task-6）。

## 1. 兼容基线矩阵

| 维度 | 基线值 | 来源/实测 |
|---|---|---|
| 固件（起点/最低支持） | **Strix OS 1.0.8.13** | 真机 RayNeo iO「关于本机」实测；企划 §2.3 认定为最新原厂固件 |
| 宿主 App | 官方 RayNeo AI **1.1.0(579)+** | 本机安卓原厂、GUARD 和 NORMAL 1.1.0（579）均已复测 DevTool，核心加载失败 |
| SDK 包 | `@rayneo/rapp-pack` **1.0.0** | 实物 `sdk-release.json` |
| coreVersion / apiLevel / minApiLevel / minRuntimeVersion | **1.0.0 / 1 / 1 / 1.0.0** | 实物 `sdk-release.json` |
| PC 模拟器 | lvgl_host，coreVersion 1.0.0 / apiLevel 1 | 模拟器 `build-info.json`（与 SDK 口径一致） |

### 1.1 固件代号排序纠正（重要）
固件代号 `gqeiolgn` / `ixqqtdso` / `exyptigy` 是**标签而非语义版本**，不可按字典序比较大小。
企划 §2.3 原文：「原厂固件 `≥ 1.0.7.11`（**最新 `1.0.8.13`**）」——即 gqeiolgn 为满足 Park 真机要求的当前最新固件。
因此 **gqeiolgn 是兼容起点/最低支持基线，真机适合跑 P1–P5**；先前「gqeiolgn 字典序小于 ixqqtdso 故过旧」的判断作废。
历史固件 `exyptigy`（Cheater-IO 定制基线，对应 RayNeo AI 1.0.36/554）不在 Park 兼容起点内，仅作老环境兜底参照。

## 2. 检测机制：特性检测而非版本号比较
SDK **未向 .rpk 暴露固件/宿主版本字符串 API**（`api/index.d.ts` 仅有各子系统 `capabilities()` 与 `appContext.leaderType`）。兼容判定因此走特性检测：

| 信号 | API（api/index.d.ts 行号） | 用途 |
|---|---|---|
| 目标来源 | `PlaybackTargetInfo.provenance: 'real'\|'simulator'\|string`（1506）；`AudioSource.provenance`（1594） | 区分真机/模拟器 |
| 播报保障等级 | `PlaybackTargetInfo.guaranteeLevel: 'fail-closed'\|'simulator'\|'best-effort'\|'unverified'`（1508） | 判定能力可信度 |
| 播放能力 | `audioPlayback.capabilities(): PlaybackCapabilities`（1411/1445：formats/maxQueuePerTarget/maxMixPerTarget/progress/seek） | P4 格式与队列上限 |
| 主导端 | `appContext.leaderType: 'phone'\|'glasses'\|undefined`（3360/3492） | 双端场景路由 |
| 小部件尺寸 | `widgets.devices()`→`widgets.describe(deviceRef): Record<'small'\|'standard',{width,height}>`（5896-5902/5911） | P2 真实宽高 |
| 融合宿主桥 | Local WSS Bridge `wss://127.0.0.1:<port>` 可达性（待 P1 实测） | 模式3 判定 |

代码落点：`packages/park-core/src/baseline.ts`（基线常量 + provenance/guaranteeLevel 同形类型）、`packages/park-core/src/capabilities.ts`（快照注入 + 特性门 + 降级决策）。后续由应用层采集 `capabilities()`，将快照传入 park-core。

## 3. 优雅降级契约（企划 §2.2）
同一份 `.rpk`：
- **融合宿主**（Local Bridge 可达）→ 模式3 `local-bridge`：解锁免费本机 TTS、共享登录态、有问必答历史联动；
- **配对网关**（持有扫码配对载荷）→ 模式2 `pairing-gateway`：单条 WSS 复用隧道代理 `/api/v2/*`；
- **纯官方/iOS**（无桥无配对）计划走模式 1 `official-direct`，通过 `networkHosts` 声明的 HTTPS 服务直连。需要宿主核心可用，功能覆盖率待测。

决策函数 `resolveCompatibility(snapshot)` 返回 `{ hostMode, transport, simulator, coreAvailable, notes }`；`negotiateTransportMode` 按 模式3→2→1 协商。模拟器环境（`isSimulatorEnvironment`）额外标注「媒体后端受限，结论须真机复核」。

## 4. P1–P5 兼容矩阵（gqeiolgn 基线）
| 探针 | 被测 API | gqeiolgn 预期 | 能力不足时降级 |
|---|---|---|---|
| P1 webSocketTrust | `webSocketTrust.authorize` / `WebSocketClient.connect` | 待实测：127.0.0.1 与局域网 IP 放行性 | 仅放行局域网 IP → 模式3 用本机局域网接口或宿主桥接 |
| P2 UIWidget | `widgets.describe` / `install({schedule})` / `update` | 待实测：small/standard 宽高、最小 intervalMs、后台 update | update 仅 networkHosts HTTPS → 公网状态中继或前台 refresh |
| P3 provideAppFunction | `appContext.provideAppFunction` | 待实测：免开 App 语音唤醒、15–40s 超时 | 唤醒不可用 → 应用内入口为主 + android-addon 兜底 |
| P4 WAV 队列播报 | `audioPlayback.capabilities().formats` / `play({conflict})` | 待实测：WAV/MP3/Opus 支持、queue 停顿、interrupt 耗时 | 不支持 WAV/体验差 → 网关转 MP3 降体积 |
| P5 externalLinks OAuth | `externalLinks.begin` / `acknowledge` | 待实测：state 注入形态、rayneo-rapp:// 回调 path/query | 回调受限 → AA Server 轻量 HTTPS 跳转页或白名单 |

## 5. 真机 vs 模拟器证据分层
- 模拟器（lvgl_host）`provenance='simulator'`、`guaranteeLevel='simulator'`；其 Windows Flutter 原生媒体后端**未实现相机/视频解码/麦克风采集**（模拟器 README），故 P4 播报/采集类结论**必须真机复核**，模拟器仅证 UI/逻辑/网络放行。
- 真机 gqeiolgn `provenance='real'`；保障等级以 `capabilities()` 实测为准（fail-closed/best-effort/unverified）。
- 收据须记录 provenance/guaranteeLevel 与固件/宿主版本前提；条件变化即重验。

## 6. 验证状态
- **已验证（静态）**：park-core `baseline.ts`/`capabilities.ts` 独立 tsc 通过；spike-poc `probes.ts` 重铸后 `rapp check`/`rapp build` 通过（见收据）。
- **已验证（设备事实）**：真机固件 gqeiolgn、宿主 1.1.0/579、模拟器 coreVersion 1.0.0/apiLevel 1。
- **未验证（开放项）**：P1–P5 全部实测收据；融合宿主 Local Bridge 可达性（P1）。
- **设备阻塞**。本机安卓原厂版与两种融合包在加载核心时均报 `STORE_SECURITY_UNAVAILABLE`，当前无法通过 DevTool 配对。详见 [同机对照记录](HOST_STORE_SECURITY_DIAGNOSIS.md)。

## 7. 约束
不提交/不推送除非用户另行授权；密钥不入库；不手改 rapp 受保护结构；版本口径以 `sdk-release.json` 实物为准。
## 8. 静态验证收据（2026-12-13）
- park-core 独立 tsc：`node ../../node_modules/typescript/bin/tsc --noEmit -p tsconfig.json` → **exit 0**（baseline.ts/capabilities.ts 通过）。
- spike-poc `rapp check` → **[rapp:check] passed / exit 0**；`rapp build` → **exit 0**，dev 签名 cryptographicallyValid:true / trust:development / signatureVersion:2 / appClass:normal / resources:6。
- 回归：apps/agents-anywhere、apps/ai-knowledge、根工程 `rapp check` 均 **[rapp:check] passed / exit 0**（index.ts 增量导出无回归）。
- spike-poc 产物 `spike-poc/build/spike-poc.rpk`：appId com.cheaterio.park.spike，version 0.1.0+1，**8078 字节**，sha256/archiveSha256 `188b9ad55283d2e6395446a6a924ce63b415900aacaf29aeaab9318ff7d8db49`（纳入 §9 核心加载 fail-closed 分支后复检；前一版 8076 字节/`3690467b…` 已被取代）。
- 增量：`capabilities.ts` 增 `CapabilitySnapshot.coreLoadError` 与 `resolveCompatibility` fail-closed 分支（`coreLoadError` 存在 → `coreAvailable:false`）；park-core 独立 tsc 与 spike-poc check/build 复检均 **exit 0**。
- 设备事实：真机 RayNeo iO 固件 1.0.8.13 / 宿主 com.rayneo.venus.pub 1.1.0(579)；模拟器 lvgl_host coreVersion 1.0.0/apiLevel 1。
- 环境：Windows，进程级 `$env:PSExecutionPolicyPreference='Bypass'` + `rapp.cmd`/`node`。

## 9. 设备运行时阻塞：STORE_SECURITY_UNAVAILABLE（2026-12-13 实测）
- 进入 DevTool 后，宿主短暂打开 `park/rapp` 并返回开发者模式，界面提示「暂时无法读取应用状态，请稍后重试」。
- GUARD 的首轮宿主日志（PID 7764）
  ```
  [AppRuntime][I][PackageManager] _verifyStoredFast appId=com.rayneo.rapp.devtools files=7 bytes=86053 ms=17
  [AppRuntime][CoreManager] requireCore apiLevel=1 policy={runtimeVersion: 1.0.0, minCoreVersion: 1.0.0} candidates=[1.0.0(1-1)] error=STORE_SECURITY_UNAVAILABLE: Store device key operation failed
  ```
- 内置 DevTool 的包检查有记录，随后 `CoreManager.requireCore` 报设备密钥操作失败。当前日志未披露具体操作或底层异常。
- 本机 Android 宿主未能完成工程连接。PC 模拟器提供显示，仍依赖手机宿主。其他 rApp 尚未逐个实测。
- 全新安装原厂版并登录后仍复现，设备上的原厂基包哈希已核实。16:09:26.385 核心预热已失败。随后两次主动点击均在加载核心时报同错。融合改动和重签并非必要条件，底层原因待厂商确认。
- **兼容设计含义**：`resolveCompatibility` 的 `coreAvailable` 必须把「核心加载失败/STORE_SECURITY_UNAVAILABLE」纳入不可用分支并 fail-closed；探针取证前置条件除固件/宿主版本外，还须「运行时核心可加载（设备密钥可用）」。
- 用户反馈原厂 iOS 可进入 DevTool。该观察只覆盖入口，尚未验证工程部署和 P1–P5。
