<div align="center">

# Cheater-Park

**雷鸟 RayNeo Park 官方 SDK（rapp）开源起步工程 · 码的挂B 系列**

</div>

<p align="center">
  <a href="#这是什么">定位</a> ·
  <a href="#环境要求">环境</a> ·
  <a href="#快速开始">快速开始</a> ·
  <a href="#windows-两个已知坑本机实测">Windows 坑</a> ·
  <a href="#工程结构">结构</a> ·
  <a href="#sdk-版本口径">版本</a> ·
  <a href="#验证状态证据分层">验证状态</a> ·
  <a href="#许可">许可</a>
</p>

---

## 这是什么

Cheater-Park 是用**雷鸟官方 RayNeo Park SDK**（npm `@rayneo/rapp-pack`，命令 `rapp`）初始化的 TypeScript 眼镜应用工程：源码打包为 `.rpk`，运行在官方 **RayNeo AI App** 之上，一次开发覆盖 Android 与 iOS，**不需要 APK 重打包，也不需要定制固件**。

它是 [码的挂B · Model-Cheater](https://github.com/Fnckerpoi/Model-Cheater) 开源系列的**执行层**成员，与 [Cheater-IO](https://github.com/Fnckerpoi/Cheater-IO)（非官方 SDK / 定制固件路线）**并行**：官方已开放的能力走 Park，官方未开放的系统特权仍留在 Cheater-IO。

当前仓库内容 = **官方模板原样起步工程 + 中文落地说明**，尚未加入自研业务代码。模板自带一张镜上联系卡片示例（`src/ContactCardScene.ts`，含打招呼计数与邮箱显示切换两个按钮）。

## 环境要求

| 项 | 要求 |
| --- | --- |
| PC Node.js | `22.18+`（22.x）或 `>= 24.11`，自带 npm；不需要 Flutter / Dart / C++ / Git |
| 手机 | Android 10+，安装并登录官方 RayNeo AI App |
| 调试目标（二选一） | PC 模拟器（官方模拟器下载页）或眼镜真机 |
| 眼镜固件 | 真机调试需 `>= 1.0.7.11`，建议保持最新 |

官方开发指南：<https://open.rayneo.cn/portal/guide/index.html>；API 参考：<https://open.rayneo.cn/portal/api/index.html>。

## 快速开始

仓库地址：<https://github.com/Fnckerpoi/Cheater-Park>（公开仓库）。克隆后：

```bash
git clone https://github.com/Fnckerpoi/Cheater-Park.git
cd Cheater-Park
npm install
npm run check
npm run build      # 产物 build/Cheater-Park.rpk（dev 签名，可直接导入 RayNeo AI App）
```

从零重建同样的工程（官方流程）：

```bash
npm install -g @rayneo/rapp-pack
npm update -g @rayneo/rapp-pack
rapp init Cheater-Park --id com.cheaterio.park
cd Cheater-Park
npm install
```

`--id` 是应用唯一标识，CLI 校验规则为 `^[a-z][a-z0-9_]*(\.[a-z][a-z0-9_]*){2,7}$`（3–8 段、全小写、每段以字母开头、总长 ≤128）；目标目录必须不存在或为空。`rapp init` 的目录名同时写入 `res/strings/*.json` 的 `app_name` 作为应用显示名。

## Windows 两个已知坑（本机实测）

**1. PowerShell 执行策略挡住 npm / rapp。** 本机 `Get-ExecutionPolicy -List` 全为 `Undefined`（Windows 客户端等效 `Restricted`），直接 `npm -v` 会报 `npm.ps1 cannot be loaded because running scripts is disabled on this system`。改用 **CMD**，或显式写 `npm.cmd` / `rapp.cmd`。

**2. `rapp build` 报 `KEY_PERMISSIONS`。** 构建要给开发私钥设置 owner-only ACL，SDK 内部调用 `powershell.exe -NoProfile -NonInteractive -File signer/windowsKeyAcl.ps1`，同样被上面的策略拒绝，报错原文：

```text
[rapp:error] KEY_PERMISSIONS: Cannot protect owner-only Windows signing permissions. Windows PowerShell refused to run the permissions helper. Check Get-ExecutionPolicy -List and your organization's script-signing requirements.
```

临时解法（**只影响当前进程，不改系统设置**，本仓库的构建就是这样通过的）：

```powershell
$env:PSExecutionPolicyPreference='Bypass'
npm.cmd run build
```

持久解法（属系统设置变更，请自行决定）：`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`。

开发私钥由 SDK 生成在**用户目录** `~/.rapp/development-key.pem`，不在仓库内；`.gitignore` 已排除 `node_modules/`、`build/`、`.rapp/`。

## 工程结构

```text
Cheater-Park/
├── manifest.json      # package / version / name / lang / icon / permissions
├── package.json       # scripts: resources / lint / check / build / build:release / dev
├── package-lock.json  # 锁定实际依赖版本
├── tsconfig.json      # paths: "rapp" -> node_modules/@rayneo/rapp-pack/api/index.d.ts
├── .npmrc             # @rayneo:registry=https://registry.npmjs.org/
├── src/main.ts        # export main() -> appContext.runScene(ContactCardScene)
├── src/ContactCardScene.ts   # 官方模板示例场景
├── res/               # app_icon.svg / avatar.svg / logo.png / message.txt
│   └── strings/       # en-US.json（必需回退语言）、zh-CN.json
└── build/             # 工具生成：R.ts、中间清单、.rpk（不入库）
```

结构由工具生成，**不要手动改目录结构或重命名这些文件**。

## 应用标识与版本

- 包名 `com.cheaterio.park`，版本 `0.1.0+1`（`主.次.修订+构建号`）。发新版必须递增版本或构建号，宿主才识别为更新。
- 源码 `manifest.json` **不写** `apiLevel` / `minApiLevel` / `runtimeContract`；这些由所选 SDK 生成到 `build/intermediate/manifest.json`，最终 `.rpk` 消费该中间清单。

## SDK 版本口径

`@rayneo/rapp-pack@1.0.0`（npm 发布于 2026-12-07）的 `sdk-release.json` 实测为：

```json
{ "coreVersion": "1.0.0", "apiLevel": 1, "minApiLevel": 1, "minRuntimeVersion": "1.0.0" }
```

即 **SDK 1.0.0 打包为 API Level 1**。从 API 28 / 29 的旧版迁移时：保留应用包名与签名身份，用 SDK 1.0.0 重新构建，并在支持 API Level 1 的 Host 上验证；不要改生成清单绕过兼容检查。升级时 SDK 与配套 Host 要同一发行，重跑 `npm install` → `npm run check` → `npm run build`，不要复用旧 `.rpk`。

## 调试与发布

```bash
npm run dev                        # 热更新：浏览器/终端出配对二维码，App 的 DevTool 扫码连接
npx --no-install rapp agent setup  # 可选：开发 Skill + MCP（Codex / Claude Code / Cursor）
rapp signing init --type app-release   # 上架前：初始化项目公私钥，口令 >= 12 位
rapp build --mode release              # 签名包在 build/signed/，公钥 developer-public.spki.der 在项目根
```

- 手机侧先开**开发者模式**（个人中心底部开关）→ 出现 **DevTool** → 底部「眼镜或模拟器管理」完成**设备配对**，顶部扫码完成**工程连接**，两步都要做。
- `npm run dev` 若提示多网卡：第一个选 `1-Network`，第二个选 `2-WLAN`，其余回车。
- 完整包体验：`.rpk` 传到手机（建议 Download 目录）→ DevTool「导入 RPK」→ Park「我的」页打开。
- `npm run build` 出的是 **dev 包**，只能本地调试；上架必须走 release 签名。公钥一经上传开放平台绑定，非特殊情况不可更换。

## 验证状态（证据分层）

| 项 | 状态 | 证据 |
| --- | --- | --- |
| 工程初始化 | 已验证 | `rapp init Cheater-Park --id com.cheaterio.park` 成功生成完整模板 |
| 依赖安装 | 已验证 | `npm install`：114 packages，0 vulnerabilities |
| 类型与清单检查 | 已验证 | `npm run check` → `[rapp:check] passed` |
| dev 打包 | 已验证 | `build/Cheater-Park.rpk`，6510 字节，sha256 `f779d5a832c0866c224d4b4661734abf53a69b34e1608699ef427e1f310b0f19`，`cryptographicallyValid: true`，`trust: development` |
| 模拟器 / 眼镜真机运行 | **未验证** | 本轮未连接任何调试设备 |
| release 签名与上架 | **未验证** | 未执行 `rapp signing init` / `--mode release` |

验证环境：Windows · Node `v24.21.0` · npm `11.21.3` · `@rayneo/rapp-pack@1.0.0`。**打包成功只代表静态检查通过，不代表设备上跑通。**

## 许可

本仓库原创内容（中文说明文档与后续自研代码）采用 [Apache License 2.0](./LICENSE)。

Copyright © 2026 Fnckerpoi

**边界说明**：`src/`、`res/` 起步文件由雷鸟官方 SDK 模板生成，`@rayneo/rapp-pack` npm 包**未声明许可证**（无 `license` 字段、无 LICENSE 文件）。这些文件的版权与再分发条款以雷鸟官方为准，本仓库的 Apache-2.0 不覆盖它们；正式对外发布前建议把模板示例替换为自研场景。

## 系列

- 总入口：[Model-Cheater · 码的挂B](https://github.com/Fnckerpoi/Model-Cheater)
- 非官方 SDK / 定制路线：[Cheater-IO](https://github.com/Fnckerpoi/Cheater-IO)

<div align="center">

**记住的交给硅基，认知和判断留给自己。**

</div>
