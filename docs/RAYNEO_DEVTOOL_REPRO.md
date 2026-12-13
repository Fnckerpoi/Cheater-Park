# RayNeo AI 安卓原厂版 1.1.0（579）打开 DevTool 后返回开发者模式

## 复现环境

- 华为 YAL-AL10。系统属性为 Android 10（API 29）、`EmotionUI_14.0.0`，安全补丁 2020-08-01。手机有安全锁屏，测试时已解锁。
- `com.rayneo.venus.pub` 1.1.0（579），卸载旧版后全新安装。原厂包 APK v3 验签通过，安装后回读基包 SHA-256 为 `2b2696bff22ff896e2f89a7b8be528ae75395943f2a101559b1a6c8bfe77fa75`。
- 发生时间为 2026-12-13，以下时间均为北京时间。

## 复现步骤

1. 登录原厂客户端，打开设置中的开发者模式，确认开关已启用。
2. 点击 DevTool。预期进入工具页面，可以继续连接开发工程。
3. 实际短暂进入 `park/rapp` 后退回开发者模式，提示「暂时无法读取应用状态，请稍后重试」。再次点击仍复现。尚未连接开发工程或加载自研应用。

## 同一进程的日志摘录

```text
16:09:26.385 [AppRuntime][CoreManager] Core prewarm failed for apiLevel=1: STORE_SECURITY_UNAVAILABLE: Store device key operation failed
16:11:45.003 [debug][AppSession] onResume: park/rapp
16:11:45.051 [AppRuntime][I][PackageManager] _verifyStoredFast appId=com.rayneo.rapp.devtools files=7 bytes=86053 ms=19
16:11:45.106 [AppRuntime][CoreManager] requireCore apiLevel=1 policy={runtimeVersion: 1.0.0, minCoreVersion: 1.0.0} candidates=[1.0.0(1-1)] error=STORE_SECURITY_UNAVAILABLE: Store device key operation failed
16:11:45.115 [debug][AppSession] onResume: 开发者模式页
```

Flutter 构建标识和栈帧相对位置如下，便于使用对应版本的符号文件定位。

```text
build_id: '7a3ef930f17b64663fa36f077ae16b5d'
#00 virt 00000000037bf853 _kDartIsolateSnapshotInstructions+0x1e28e13
#01 virt 00000000037c8197 _kDartIsolateSnapshotInstructions+0x1e31757
#02 virt 00000000037befd3 _kDartIsolateSnapshotInstructions+0x1e28593
#03 virt 00000000037bcc8f _kDartIsolateSnapshotInstructions+0x1e2624f
```

## 请协助确认

能否根据构建标识和栈帧定位设备密钥操作的具体失败步骤及底层异常？该版本对 Android 10 或设备安全能力有无额外要求？如需更多信息，请提供官方支持的脱敏诊断方式和修复建议。
