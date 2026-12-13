# task-1 执行收据：Cheater-Park monorepo 骨架与 spike-poc

> 2026-12-13 · 初始骨架快照。后续复验与设备结论见[阶段进展](PHASE0_PROGRESS.md)。
> 依据 `Cheater-IO/docs/park-migration/PARK_DUAL_SDK_PROPOSAL.md` v1.1 §1.2/§7.1/§7.2；看板 `docs/PARK_TASK_BOARD.md` task-1。
> 四个工程检查和开发打包通过，两个共享包类型检查通过。

## 1. rapp 多应用 / monorepo 核对结论（实物取证）

- `@rayneo/rapp-pack@1.0.0` CLI（`packer/cli.mjs:151`）`check/build/resources/lint` 接受可选目录位置参数（`new AppPacker(directory)`，cli.mjs:200）；`init <dir> --id <app.id>` 生成独立工程。**无 npm workspaces / monorepo 集成**。
- 多应用 = 多个独立工程目录，各自 `npm install`、各自 `node_modules`、各自 `rapp check/build`。根 `package.json` 保持官方原样（不加 workspaces：hoist 会破坏各应用 `tsconfig` 的 `./node_modules/…` paths，TS paths 不向上查找）。
- 共享代码走相对路径 `.ts` 导入，构建时合并进各应用 `main.js`（`project-structure.md`：支持 ESM/exports，不支持 CJS；QuickJS/JSC 运行时）。**实测**：`apps/agents-anywhere`、`apps/ai-knowledge` 从 `../../../packages/{park-core,ui-kit}/src/index.ts` 导入后 check/build 全过；`ui-kit` 的 `rapp` 导入由应用 tsconfig paths 解析成功。
- 编译器约束（实测踩坑）：UI children 不能 spread 预构建数组（`...PROBES.map(...)` 被 `esm-source` 插件拒绝，报错 `UI children cannot spread a prebuilt array; use inline component calls or ForEach`）。改用 `ForEach(PROBES, probe => { … })` 后通过。`ForEach` 签名：`<T>(list: readonly T[] | ListState<T>, itemBuilder: (item: T, index: number) => void, keyGenerator?) => undefined`（api/index.d.ts:4181）。

## 2. 落地产物

| 路径 | 包名 / appId | 内容 |
| --- | --- | --- |
| `packages/park-core` | `@cheater-io/park-core` | `limits.ts`（红线/预算常量）、`transport.ts`（三模式协商纯函数+契约）、`pairing.ts`（配对载荷校验）、`index.ts`、独立 tsconfig+check 脚本 |
| `packages/ui-kit` | `@cheater-io/ui-kit` | `StatusLine.ts`（状态灯语义）、`SectionTitle.ts`、`index.ts`、tsconfig（rapp paths 指向根 SDK） |
| `apps/agents-anywhere` | `com.cheaterio.park.agents` | RPK-1 骨架场景 `AaScene.ts`（派发红线/降级占位），入口指向 AaScene |
| `apps/ai-knowledge` | `com.cheaterio.park.knowledge` | RPK-2 骨架场景 `KbScene.ts`（预算/证据上限占位），入口指向 KbScene |
| `spike-poc` | `com.cheaterio.park.spike` | `probes.ts`（P1–P5 注册表，全 `pending-device`）、`SpikeScene.ts`（ForEach 列出探针+设备门槛） |

- 三应用由 `rapp init` 官方生成（`--id` 如上），各自 `npm install` 完成；样例 `ContactCardScene.ts` 已删除、入口改指自研骨架场景、`app_name` 更名（en-US/zh-CN）。根工程未改（仍官方模板）。
- 骨架仅类型/常量/纯函数与占位场景；**完整业务实现见 task-8（park-core）/task-9（ui-kit）/task-11（RPK-2）/task-12（RPK-1）**。

## 3. 验证收据（原始命令输出）

环境：Windows · Node v24.21.0 · npm 11.21.3 · `@rayneo/rapp-pack@1.0.0`（sdk-release.json：coreVersion 1.0.0 / apiLevel 1 / minRuntimeVersion 1.0.0）。命令均在仓库根、`$env:PSExecutionPolicyPreference='Bypass'`、用 `node_modules\.bin\rapp.cmd` / `npm.cmd`。

### check（exit 0）
- `rapp check .` → `[rapp:check] passed`
- `rapp check spike-poc` → `[rapp:check] passed`（修复 ForEach 后）
- `rapp check apps/agents-anywhere` → `[rapp:check] passed`
- `rapp check apps/ai-knowledge` → `[rapp:check] passed`
- `npm.cmd run check --prefix packages/park-core` → tsc exit 0
- `npm.cmd run check --prefix packages/ui-kit` → tsc exit 0

### build（exit 0，dev 签名）
| 产物 | 字节 | sha256 | appId | version |
| --- | --- | --- | --- | --- |
| `build/Cheater-Park.rpk` | 6510 | `f779d5a832c0866c224d4b4661734abf53a69b34e1608699ef427e1f310b0f19` | com.cheaterio.park | 0.1.0+1 |
| `spike-poc/build/spike-poc.rpk` | 7368 | `fbd3c708b9519093e006df9d221723a612d4c745d876526998cfad9bada19feb` | com.cheaterio.park.spike | 0.1.0+1 |
| `apps/agents-anywhere/build/agents-anywhere.rpk` | 6498 | `d5482bf2ec968f5676417c1484dd7582394b817e65148ef730aec68ad9a87d39` | com.cheaterio.park.agents | 0.1.0+1 |
| `apps/ai-knowledge/build/ai-knowledge.rpk` | 6499 | `72837f02b174a126c55416f509ee79e186fc91dc83439dc902c338211b5998bf` | com.cheaterio.park.knowledge | 0.1.0+1 |

四包均 `resources: 6`、`signature.cryptographicallyValid: true`、`trust: development`、`signatureVersion: 2`、`appClass: normal`、`system: false`。根包哈希与 task-1 前基线一致（根工程未改）。

## 4. 设备条件结论（P1–P5 前置）

- 初始化时 ADB 只列出一台 Android 手机。眼镜及官方 PC 模拟器由手机宿主管理，ADB 清单无法确认其可用性。
- 后续已核实眼镜和 PC 模拟器环境。当前阻塞为 Android DevTool 无法加载核心，详见[同机对照](HOST_STORE_SECURITY_DIAGNOSIS.md)。
- 探针骨架已把 P1–P5 的问题/判据/设备门槛固化进 `spike-poc/src/probes.ts`，设备就绪后可直接开工。

## 5. 约束遵守

- 本节仅记录初始化阶段的操作。
- 开发私钥在 `~/.rapp/development-key.pem`（用户目录），不入库；`.gitignore` 排除 `node_modules/ build/ .rapp/`。
- 未手改 `rapp` 生成的受保护结构（manifest/package.json/tsconfig/.npmrc/build 生成物）；仅编辑自研 `src/` 场景与 `res/strings` 显示名、新增 `packages/`。
- 版本口径以 `sdk-release.json` 实物为准。

## 6. 下一步

- task-2 至 task-6 需要宿主成功配对并部署探针工程。
- task-8/task-9：把 park-core/ui-kit 从骨架补成协议库/组件库（依赖 task-7 Phase0 出口）。
- 本收据与看板 task-1 状态已回填；Super Kanban 可在 Cheater-Park 工作区扫描建卡。
