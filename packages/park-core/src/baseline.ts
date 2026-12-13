/**
 * 兼容基线（用户 2026-12-13 指令：设计兼容以 Strix OS 1.0.8.13 固件为起点）。
 * 版本口径以 node_modules/@rayneo/rapp-pack/sdk-release.json 实物为准。
 *
 * 重要纠正：固件代号（gqeiolgn / ixqqtdso / exyptigy）是标签而非语义版本，
 * 不可按字典序比较大小。企划 PARK_DUAL_SDK_PROPOSAL.md §2.3 明确
 * 1.0.8.13 为当前最新原厂固件，满足 Park .rpk 真机运行要求；
 * 故 gqeiolgn 是兼容起点/最低支持基线，而非“过旧不可用”。
 */

export const COMPAT_BASELINE = {
  /** 兼容起点/最低支持固件（当前最新原厂固件）。 */
  firmware: '1.0.8.13',
  firmwareNote: '代号非语义版本，禁止字典序比较；gqeiolgn 为企划 §2.3 认定的最新原厂固件',
  /** 宿主 App 基线（真机实测 com.rayneo.venus.pub 1.1.0/579）。 */
  hostApp: 'RayNeo AI 1.1.0(579)+',
  hostVersionName: '1.1.0',
  hostVersionCode: 579,
  /** SDK 实物口径（sdk-release.json）。 */
  sdkPackage: '@rayneo/rapp-pack',
  sdkVersion: '1.0.0',
  coreVersion: '1.0.0',
  apiLevel: 1,
  minApiLevel: 1,
  minRuntimeVersion: '1.0.0',
} as const

/** 运行环境来源（SDK PlaybackTargetInfo.provenance / AudioSource.provenance 同形）。 */
export type Provenance = 'real' | 'simulator' | (string & {})

/** 播报保障等级（SDK PlaybackTargetInfo.guaranteeLevel 同形，api/index.d.ts:1508）。 */
export type GuaranteeLevel = 'fail-closed' | 'simulator' | 'best-effort' | 'unverified' | (string & {})

/** 显示/播报目标（SDK PlaybackTarget 同形）。 */
export type Target = 'phone' | 'glasses'

/** 首页小部件尺寸（SDK WidgetSize 同形，api/index.d.ts:5911）。 */
export type WidgetSize = 'small' | 'standard'