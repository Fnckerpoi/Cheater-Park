# @cheater-io/park-core

Cheater-Park 共享核心层（**task-1 骨架**）。承载双 SDK 企划的 CheaterTransport 三模式协商、配对载荷校验与协议预算常量。

- 状态：骨架。仅类型、常量与纯函数；传输/协议实现见 task-8（Phase 1）。
- 消费方式：应用源码内相对路径导入 `packages/park-core/src/index.ts`；rapp 构建把用到的代码合并进 `main.js`（第三方/共享代码不会整包进手机）。
- 独立类型检查：仓库根执行 `npm.cmd run check --prefix packages/park-core`（复用根 `node_modules/typescript`）。
- 依据：`Cheater-IO/docs/park-migration/PARK_DUAL_SDK_PROPOSAL.md` v1.1 §2.2 / §3.2 / §4 / §五。
