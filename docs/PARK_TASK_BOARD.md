# Cheater-Park 任务看板（双SDK企划 · 含 Cheater-IO 侧展开）

> 由 Cheater-IO 会话「看板」派发落地到 Cheater-Park 项目工作区。派发 2026-12-13；IO 侧任务已展开为可提前开工的子步骤。
> 来源企划：`Cheater-IO/docs/park-migration/PARK_DUAL_SDK_PROPOSAL.md`（v1.1）。权威状态以本会话共享看板 `team_task_list` 为准；本文件为镜像快照。

## 工作区约定
- **Cheater-Park**（`com.cheaterio.park`）：官方 Park SDK 路线（RPK-1/RPK-2/park-core/ui-kit/spike-poc）。
- **Cheater-IO**（android 分支）：网关、android-addon 融合宿主、验收。
- 本文件记录跨仓依赖。Cheater-IO 的执行状态以该项目的看板为准。

## 任务清单（20 项，按 ID 排序）

| 看板ID | 阶段 | 任务 | 工作区 | 前置依赖 | 验收要点 | 状态 |
| --- | --- | --- | --- | --- | --- | --- |
| task-1 | Phase0 准备 | Cheater-Park：monorepo 骨架与 spike-poc 探针工程初始化 | Cheater-Park | — | monorepo 骨架+spike-poc，check/build 通过 | done ·2026-12-13 四工程 check/build 全过（收据 docs/TASK_1_SKELETON_RECEIPT.md） |
| task-2 | Phase0 探针 | P1 探针：webSocketTrust 局域网/127.0.0.1 放行与帧限/重连 | Cheater-Park | task-1 | webSocketTrust pin/帧限/重连收据 | blocked · DevTool 无法启动 |
| task-3 | Phase0 探针 | P2 探针：UIWidget 首页看板尺寸/后台刷新/网络权限 | Cheater-Park | task-1 | UIWidget 尺寸/后台刷新/网络权限收据 | blocked · DevTool 无法启动 |
| task-4 | Phase0 探针 | P3 探针：provideAppFunction 跨场景唤醒与超时 | Cheater-Park | task-1 | provideAppFunction 跨场景唤醒/超时收据 | blocked · DevTool 无法启动 |
| task-5 | Phase0 探针 | P4 探针：audioPlayback 沙箱 WAV 队列播报与打断 | Cheater-Park | task-1 | WAV 队列播报/打断收据 | blocked · DevTool 无法启动 |
| task-6 | Phase0 探针 | P5 探针：externalLinks OAuth 回调与 state 注入 | Cheater-Park | task-1 | externalLinks 回调/state 收据 | blocked · DevTool 无法启动 |
| task-7 | Phase0 出口 | Phase0 汇总：五探针收据与锁定技术路线 | Cheater-Park | task-2, task-3, task-4, task-5, task-6 | 五探针 go/no-go+锁定路线 | blocked · 等待五份收据 |
| task-8 | Phase1 基座 | park-core：CheaterTransport 三模式与协议库 | Cheater-Park | task-7 | CheaterTransport 三模式+协议库，单测+联调 | pending |
| task-9 | Phase1 基座 | ui-kit：眼镜端高可读组件库 | Cheater-Park | task-7 | 眼镜端组件库，渲染 check/build | pending |
| task-10 | Phase1 联调 | Cheater-IO：Gateway × park-core 联调 + P1 真机验证 | Cheater-IO | task-7, task-17, task-8 | Gateway×park-core 联调+P1 真机验证 | pending |
| task-11 | Phase2 应用 | RPK-2：Cheater AI & KB MVP（apps/ai-knowledge） | Cheater-Park | task-8, task-9, task-10 | AI&KB MVP 端到端一条 | pending |
| task-12 | Phase3 应用 | RPK-1：Agents-Anywhere Park MVP（apps/agents-anywhere） | Cheater-Park | task-8, task-9, task-10 | AA Park MVP 派发+状态回读 | pending |
| task-13 | Phase4 真机 | Cheater-IO：融合宿主真机重打包/签名/安装 + 模式3 协同 | Cheater-IO | task-11, task-12, task-19 | 融合宿主真机重打包/签名/安装+模式3 | pending |
| task-14 | Phase4 发布 | Cheater-Park：Release 签名/双语隐私/图标自检 | Cheater-Park | task-11, task-12 | release 签名+合规清单 | pending |
| task-15 | 验收 | 双SDK协同实测验收：同机融合 + 纯官方降级 | Cheater-IO | task-13, task-14, task-20 | 同机融合+纯官方降级实测验收 | pending |
| task-16 | Phase1 基座 | Cheater-IO：Gateway 协议契约 + 骨架（设备无关·可立即开工） | Cheater-IO | — | Gateway 协议契约+骨架（设备无关） | pending ·ready |
| task-17 | Phase1 基座 | Cheater-IO：Gateway v1 实现 + 本地回环自测（设备无关） | Cheater-IO | task-16 | Gateway v1 实现+本地回环自测（设备无关） | pending |
| task-18 | Phase4 准备 | Cheater-IO：1.1.0/579 宿主静态基线 + 六处注册同步 + 反向断言（设备无关·可立即开工） | Cheater-IO | — | 宿主静态基线+六处注册+反向断言（设备无关） | pending ·ready |
| task-19 | Phase4 准备 | Cheater-IO：Local WSS Bridge + 精简融合宿主接线（静态/单测） | Cheater-IO | task-16, task-18 | Local WSS Bridge+融合宿主接线（静态/单测） | pending |
| task-20 | 验收准备 | Cheater-IO：双SDK验收清单 + 收据模板（设备无关·可立即开工） | Cheater-IO | — | 验收清单+收据模板（设备无关） | pending ·ready |

## 当前可立即开工（设备无关）
- **task-1** Cheater-Park 骨架 + spike-poc — ✅ 已完成（2026-12-13，四工程 check/build 全过；收据 `docs/TASK_1_SKELETON_RECEIPT.md`）
- **task-16** Cheater-IO Gateway 协议契约 + 骨架
- **task-18** Cheater-IO 1.1.0/579 宿主静态基线 + 六处注册 + 反向断言
- **task-20** Cheater-IO 双SDK验收清单 + 收据模板

## 兼容基线设计（2026-12-13，用户指令：以 gqeiolgn 固件为起点）
- 交付：`docs/PARK_COMPAT_BASELINE.md`（兼容设计）+ `packages/park-core/src/baseline.ts`、`capabilities.ts`（特性检测与降级纯逻辑）+ `spike-poc/src/probes.ts` 重铸（基线 gqeiolgn + 每探针 api/fallback）。
- **固件口径纠正**：代号非语义版本，不可字典序比较；企划 §2.3 认定 **gqeiolgn 为最新原厂固件**，满足 Park 真机要求 → 真机适合跑 P1–P5，gqeiolgn 是兼容起点（先前「gqeiolgn 过旧」判断作废）。
- **检测机制**：SDK 无固件/宿主版本字符串 API，走特性检测——`capabilities().targets[].provenance/guaranteeLevel`（real/simulator）、`appContext.leaderType`、Local Bridge 可达性。
- **设备事实**：真机 RayNeo iO 固件 gqeiolgn / 宿主 1.1.0(579)；模拟器 lvgl_host coreVersion 1.0.0/apiLevel 1（媒体后端受限，P4 须真机复核）。
- **静态验证**。park-core tsc、spike-poc check/build、apps×2 和根工程 check 均通过。当前探针包 8078 字节，SHA-256 前缀 `188b9ad5`。
- **task-2 至 task-7 运行阻塞**。安卓原厂 1.1.0（579）全新安装登录后与 GUARD、NORMAL 同机复现 `STORE_SECURITY_UNAVAILABLE`。原厂核心预热和 DevTool 入口均失败。iOS 原厂可打开入口为用户反馈。尚未取得工程部署或探针回执，见 [同机对照记录](HOST_STORE_SECURITY_DIAGNOSIS.md)。

## Cheater-IO 侧展开说明
- 原 task-10/13/15 收窄为「联调/真机/实测验收」段；新增 task-16/17（网关协议→实现）、task-18/19（宿主静态基线→桥接）、task-20（验收清单）。
- 依赖：task-17←16；task-19←16,18；task-10←7,17,8；task-13←11,12,19；task-15←13,14,20。
- 设备无关子步骤（16/18/20）可立即开工；真机/联调段仍需 Phase0 探针、Park 应用与设备/构建环境。

## 执行约束（通用）
1. 不提交/不推送除非用户另行授权；密钥与含密钥脚本不入库。
2. Windows：`npm.cmd`/`rapp.cmd` + 进程级 `$env:PSExecutionPolicyPreference=Bypass`；git 用 GitHubDesktop 内置 `git.exe`。
3. 版本口径以 `node_modules/@rayneo/rapp-pack/sdk-release.json` 实物为准：`coreVersion 1.0.0 / apiLevel 1 / minRuntimeVersion 1.0.0`。
4. 不手改 `rapp` 生成的受保护结构；仅上架才 release 签名。
5. Super Kanban 卡片由会话派生：要在看板 Cheater-Park 工作区见卡，需在 Cheater-Park 根目录 DSH 会话执行工作后扫描（owner-only，代理侧不绕过）。
