# @cheater-io/ui-kit

Cheater-Park 眼镜端高可读共享组件库（**task-1 骨架**）。

- 现有组件：`StatusLine`（状态灯语义 + 摘要）、`SectionTitle`（区块标题）。完整组件库见 task-9（Phase 1）。
- 消费方式：应用源码内相对路径导入 `packages/ui-kit/src/index.ts`；组件依赖 `rapp`，由应用工程的 tsconfig paths 与 rapp 编译器统一解析。
- 独立类型检查：仓库根执行 `npm.cmd run check --prefix packages/ui-kit`（rapp 类型指向根 `node_modules/@rayneo/rapp-pack`）。
- 设计约束：2 秒一眼可懂、低交互成本（企划 §3.3 / 官方 7 维质量分级）。
