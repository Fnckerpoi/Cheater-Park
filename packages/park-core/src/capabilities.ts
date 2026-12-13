/**
 * 兼容能力检测与优雅降级（纯逻辑、设备无关、可单测）。
 *
 * 关键事实：SDK 未向 .rpk 暴露固件/宿主版本字符串 API（api/index.d.ts 仅有各子系统
 * capabilities() 与 appContext.leaderType）。因此兼容判定走“特性检测”而非版本号比较：
 *  - capabilities().targets[].provenance / guaranteeLevel 区分 real / simulator 与保障等级；
 *  - appContext.leaderType（'phone'|'glasses'|undefined）指示主导端；
 *  - 融合宿主 Local WSS Bridge 可达性指示模式3 是否可用。
 * 实际 capabilities() 采集在 app/spike 层（导入 rapp），把快照注入本模块判定。
 */

import type { GuaranteeLevel, Provenance, Target } from './baseline'
import { negotiateTransportMode, type TransportMode } from './transport'

/** 单个播报目标快照（SDK PlaybackTargetInfo 子集，api/index.d.ts:1503-1509）。 */
export interface PlaybackTargetSnapshot {
  target: Target
  available: boolean
  provenance: Provenance
  guaranteeLevel: GuaranteeLevel
}

/** 播放能力快照（SDK PlaybackCapabilities 子集，api/index.d.ts:1445-1452）。 */
export interface PlaybackSnapshot {
  targets: readonly PlaybackTargetSnapshot[]
  formats: readonly string[]
  maxQueuePerTarget: number
  maxMixPerTarget: number
  progress: boolean
  seek: boolean
}

/** 兼容判定输入快照：由 app/spike 层采集 SDK 能力后注入。 */
export interface CapabilitySnapshot {
  playback?: PlaybackSnapshot
  /** 融合宿主 Local WSS Bridge 是否可达（wss://127.0.0.1:<port>）。 */
  localBridgeReachable: boolean
  /** 是否持有有效配对载荷（扫码所得，见 pairing.ts）。 */
  pairingPayloadPresent: boolean
  /** appContext.leaderType（api/index.d.ts:3360/3492）。 */
  leaderType?: Target
  /**
   * 宿主运行时核心加载错误码（CoreManager.requireCore 失败时由 app 层注入）。
   * 实测阻塞：'STORE_SECURITY_UNAVAILABLE'（Store device key operation failed）会使任何
   * rApp 无法启动；存在即 fail-closed（见 docs/PARK_COMPAT_BASELINE.md §9）。
   */
  coreLoadError?: string
}

/** 宿主模式：融合宿主（Local Bridge 可达）→ fused；纯官方/iOS → official。 */
export type HostMode = 'fused' | 'official'

export function detectHostMode(snapshot: CapabilitySnapshot): HostMode {
  return snapshot.localBridgeReachable ? 'fused' : 'official'
}

/** 是否模拟器环境：任一目标 provenance==='simulator' 或 guaranteeLevel==='simulator'。 */
export function isSimulatorEnvironment(playback: PlaybackSnapshot | undefined): boolean {
  if (!playback) return false
  return playback.targets.some(t => t.provenance === 'simulator' || t.guaranteeLevel === 'simulator')
}

/** 指定目标是否真实可用（real 且 available）；模拟器/不可用返回 false。 */
export function hasRealTarget(playback: PlaybackSnapshot | undefined, target: Target): boolean {
  return !!playback?.targets.some(t => t.target === target && t.available && t.provenance === 'real')
}

/** 是否支持指定音频格式（P4：WAV/MP3/Opus 由 capabilities().formats 决定，大小写不敏感）。 */
export function supportsFormat(playback: PlaybackSnapshot | undefined, format: string): boolean {
  const want = format.toLowerCase()
  return !!playback?.formats.some(f => f.toLowerCase() === want)
}

/** 兼容决策结果。 */
export interface CompatDecision {
  hostMode: HostMode
  transport: TransportMode
  simulator: boolean
  /** 核心功能是否可用（企划 §2.2：纯官方/iOS 核心 100% 可用）。 */
  coreAvailable: boolean
  notes: string[]
}

/**
 * 综合宿主模式与传输协商给出运行决策（企划 §2.2 优雅降级契约）。
 * 模式3（融合宿主 Local Bridge）优先，其次模式2（配对网关），回落模式1（纯官方直连）。
 */
export function resolveCompatibility(snapshot: CapabilitySnapshot): CompatDecision {
  const hostMode = detectHostMode(snapshot)
  const transport = negotiateTransportMode({
    localBridgeReachable: snapshot.localBridgeReachable,
    pairingPayloadPresent: snapshot.pairingPayloadPresent,
  })
  const simulator = isSimulatorEnvironment(snapshot.playback)
  const notes: string[] = []
  // 运行时核心加载失败 → fail-closed：rApp 无法启动，核心功能不可用（实测 STORE_SECURITY_UNAVAILABLE）。
  if (snapshot.coreLoadError) {
    notes.push(`运行时核心加载失败（${snapshot.coreLoadError}）：rApp 无法启动，核心功能不可用，须宿主侧排查设备密钥/安全存储`)
    return { hostMode, transport, simulator, coreAvailable: false, notes }
  }
  notes.push(hostMode === 'fused'
    ? '融合宿主：启用模式3（本机 TTS / 共享登录态 / 有问必答联动）'
    : '纯官方宿主：回落模式1/2，核心功能可用')
  if (simulator) notes.push('模拟器环境：媒体后端能力受限，结论须真机复核')
  return { hostMode, transport, simulator, coreAvailable: true, notes }
}