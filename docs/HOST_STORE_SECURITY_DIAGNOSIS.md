# Android 原厂及融合宿主无法进入 DevTool 的同机对照

2026-12-13，华为 YAL-AL10，Android 10（API 29），RayNeo AI 1.1.0（579），眼镜固件 1.0.8.13。时间均为手机日志时间。

## 结论

DevTool 能响应点击。宿主进入 `park/rapp`，在 `CoreManager.requireCore` 加载核心时报告 `STORE_SECURITY_UNAVAILABLE: Store device key operation failed`，随后返回开发者模式。失败发生在工程配对和运行 Cheater-Park 之前。

**安卓原厂、NORMAL、GUARD 三个版本在同一手机上均复现。** 全新安装的原厂包在登录后也出现同一错误，融合改动与重签都不是触发故障的必要条件。优先核查 Android 宿主核心与当前设备环境的兼容性。日志未给出具体失败操作，尚不能归因于某项硬件特性、系统服务或账号状态。

## 对照结果

| 样本 | 证据 | 结果 |
| --- | --- | --- |
| Android GUARD | 进程 7764、21249、24983，重启后 15:33:00.687 及 15:39:38.019 复现 | 同一错误 |
| Android NORMAL | 新进程 27302，15:46:04.489 | 同一错误，界面提示「暂时无法读取应用状态，请稍后重试」 |
| iOS 原厂 | 用户反馈，未独立核对版本、账号和工程连接 | 可进入 DevTool |
| Android 原厂 | 同机全新安装 1.1.0（579），进程 31492，登录后两次主动复测 | 同一错误，均退回开发者模式 |

用户授权后用 Android 构建工具 `apksigner verify --verbose --print-certs` 复验两份融合包，v3 均通过且签名者证书一致。先核对手机基包与 GUARD 的 SHA-256，再执行 `adb install -r`，返回 `Success`。首次安装时间仍为 12:23:08，更新时间为 15:43:52。回读基包匹配 NORMAL，开发者模式保持开启。未卸载、未清数据、未更改锁屏或眼镜配对。

15:58 原厂覆盖安装返回 `INSTALL_FAILED_UPDATE_INCOMPATIBLE`，系统明确提示 `com.rayneo.venus.pub` 的签名与已安装版本不符。安装失败后及 16:04 再次读取基包，SHA-256 均与 NORMAL 一致，最后更新时间仍为 15:43:52。未卸载或清除数据。该结果只解释覆盖安装失败，无法证明 DevTool 的设备密钥错误由签名引起。

用户自行卸载 NORMAL 后，检查确认 `com.rayneo.venus.pub` 已不存在。复验原厂 APK 的包名、版本、SHA-256 和 v3 签名后全新安装成功。手机首次安装和更新时间均为 16:06:57，设备基包 SHA-256 与下表原厂样本一致。用户完成首次使用流程和登录后，在开发者模式页复测。

16:07:23 的 `ServiceSpecificException (code 7)` 记录来自 `fluttersecurestorage` 证书查询。16:09:24.005 同类告警的调用栈包含 `co.timekettle.translation.auth`。两次主动点击时没有同步的该类异常，无法将这些告警归因于 DevTool。

## 故障时间线

- GUARD 在 15:06:47.708 核心预热失败，15:06:47.744 的 `requireCore` 与 JSContext 预热均报告同一错误。
- NORMAL 在 15:46:04.336 进入 `park/rapp`。04.381 至 04.446 记录了内置 `com.rayneo.rapp.devtools` 的 `_verifyStoredFast` 和 `_verifyStored`，涉及 7 个文件、86,053 字节，未见校验异常。
- 04.489 记录以下错误，04.498 返回开发者模式。随后 `rapp devices` 显示 `device`、`glassLink`、`deployment` 均为空，`rapp simulator host_status` 返回 `DEVTOOL_OFFLINE`。
- 原厂版在 16:09:26.385 已出现 `Core prewarm failed`。16:09:33.936、16:09:50.865、16:10:34.596 和 16:11:45.106 均记录 `requireCore` 的相同错误。后两次为登录确认后主动点击，分别在 10 毫秒、9 毫秒后返回开发者模式，均看到相同提示。
- 两次原厂复测与 NORMAL 的 Flutter 构建标识、前四帧相对位置一致，说明错误在同一条上层路径报告。未取得底层密钥服务的直接失败证据。

```text
[AppRuntime][CoreManager] requireCore apiLevel=1 policy={runtimeVersion: 1.0.0, minCoreVersion: 1.0.0} candidates=[1.0.0(1-1)] error=STORE_SECURITY_UNAVAILABLE: Store device key operation failed
```

## 两条排查路径

1. 系统侧。锁屏策略为 `secure=true`，用户 `RUNNING_UNLOCKED`，`deviceLocked=0`。设备未声明 StrongBox，不能据此推断软件或硬件密钥库不可用。系统安全补丁为 2020-08-01。15:33:00、15:39:37–38、15:46:03–05 的可读日志未见同时发生的 Keystore、Keymaster 或插件缺失异常。13:48 的密钥服务记录与失败窗口不重合，不能归属本次点击。
2. 集成侧。Cheater-IO 的 `android-addon/host-build.mjs` 中 `planHookWrites` 涉及语音回调、Activity 恢复、事件转发及 OTA。`SecretStore.java` 为插件单独存储凭据。所查源码未见直接操作宿主设备密钥的逻辑，仍不能排除间接影响。`I/flutter` 只表明日志由 Flutter 输出。

## APK 复核

| 样本 | APK SHA-256 | arm64 主库 SHA-256 |
| --- | --- | --- |
| GUARD | `42e65ec7a58fca3f607af82fa3da6d6d47793f15e264c21c87225bf0e97be689` | `9865f9a662c62d2aa280d1b12ee11658b0de5703a7370625a3bf2611c75bd644` |
| NORMAL | `3681f81685f4cbb9fac3d5daa3a1d4b02e4260c7d3d725bf26cb26bb62c9fc09` | `1288efec374f77bf7740c36de1652d18d4e9ed57d3bbe8478af139120bf3d786` |
| Android 原厂 | `2b2696bff22ff896e2f89a7b8be528ae75395943f2a101559b1a6c8bfe77fa75` | `1288efec374f77bf7740c36de1652d18d4e9ed57d3bbe8478af139120bf3d786` |

按 ZIP 文件路径逐项对比解压内容 SHA-256，排除目录和 `META-INF/`，签名另验。原厂 10,304 项，NORMAL 10,338 项，GUARD 10,339 项。

- NORMAL 保留全部原厂路径，新增 34 项（包括 `classes8.dex`）。原有条目仅 `AndroidManifest.xml`、`classes3.dex`、`classes5.dex` 内容变化。所有原厂原生库和 Park 配置内容相同。清单差异涉及插件组件、TTS 查询、网络和蓝牙等声明。
- GUARD 相对 NORMAL 多一个 OTA 标记文件，公共路径中仅 `lib/arm64-v8a/libapp.so` 内容不同。三份主库均为 67,437,488 字节。
- 原厂 v3 验证通过，签名证书与融合包不同。签名差异本身无法证明宿主拒绝了重签包。

## 下一步如何区分原因

优先请厂商按时间、版本和错误码核对核心设备密钥操作的底层错误。SDK 随包说明 `packer/agent/skill/references/resources-and-debugging.md` 第 63 行明确内置应用和普通本地开发包无需 Store 注册。没有设备未注册提示，不建议删除密钥或重置注册。

保留当前原厂环境。优先由厂商对照构建标识解析错误栈，核实设备密钥操作及系统兼容要求。重新打包、清除数据或更换显示目标均无已验证的修复依据。已准备[原厂复现材料](RAYNEO_DEVTOOL_REPRO.md)，未对外发送。

P1–P5 尚无运行收据。恢复标准为 DevTool 保持打开、工程配对成功并有部署回执，再逐项取证。
