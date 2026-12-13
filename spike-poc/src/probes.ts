/**
 * Phase 0 五大探针注册表（企划 §7.2）。
 * 兼容起点按用户 2026-12-13 指令以 Strix OS 1.0.8.13 固件为基线。
 * task-1 落地骨架与元数据；实测收据由 task-2…task-6 在真机/模拟器产出。
 */

export type ProbeStatus = 'pending-device' | 'passed' | 'failed'

export interface ProbeSpec {
  id: 'P1' | 'P2' | 'P3' | 'P4' | 'P5'
  task: 'task-2' | 'task-3' | 'task-4' | 'task-5' | 'task-6'
  title: string
  question: string
  passCriterion: string
  /** 被测 SDK API（兼容矩阵锚点）。 */
  api: string
  /** 能力不足时的降级路径（企划 §7.2 Pass/Fail 影响）。 */
  fallback: string
  status: ProbeStatus
}

export const PROBE_DEVICE_REQUIREMENT = {
  /** 兼容起点/最低支持固件（用户 2026-12-13 指令；当前最新原厂固件）。 */
  baselineFirmware: '1.0.8.13',
  firmwareNote: '固件代号非语义版本，不可字典序比较；gqeiolgn 为企划 §2.3 认定的最新原厂固件，满足 Park 真机要求',
  hostApp: '官方 RayNeo AI 1.1.0(579)+',
  sdk: '@rayneo/rapp-pack 1.0.0（coreVersion 1.0.0 / apiLevel 1 / minRuntimeVersion 1.0.0）',
  alternative: '官方 PC 模拟器（lvgl_host，coreVersion 1.0.0/apiLevel 1；媒体后端受限，结论须真机复核）',
} as const

export const PROBES: readonly ProbeSpec[] = [
  {
    id: 'P1', task: 'task-2', title: 'webSocketTrust 局域网/127.0.0.1',
    question: 'authorize 是否同时放行 wss://<lan-ip> 与 wss://127.0.0.1？单帧真实上限与重连弹窗频率？',
    passCriterion: '证书 pin / 单帧<=128KiB / 重连收据',
    api: 'webSocketTrust.authorize / WebSocketClient.connect',
    fallback: '若仅放行局域网 IP，模式3 改用本机局域网接口或由宿主桥接',
    status: 'pending-device',
  },
  {
    id: 'P2', task: 'task-3', title: 'UIWidget 尺寸/后台刷新/网络权限',
    question: 'widgets.describe 真实宽高？intervalMs 最小周期？退出后 update 能否后台触发？update 内能否用 webSocketTrust？',
    passCriterion: '尺寸 / 后台刷新 / 网络权限收据',
    api: 'widgets.describe / widgets.install({ schedule }) / UIWidget.update',
    fallback: '若 update 仅允许 networkHosts HTTPS，主页看板用轻量公网状态中继或前台 widgets.refresh',
    status: 'pending-device',
  },
  {
    id: 'P3', task: 'task-4', title: 'provideAppFunction 跨场景唤醒',
    question: '未打开 .rpk 时官方语音能否发现并调用工具？15–40 秒执行是否超时？',
    passCriterion: '跨场景唤醒 / 超时收据',
    api: 'appContext.provideAppFunction',
    fallback: '若免开 App 唤醒不可用，以应用内入口为主、宿主 android-addon 兜底全局唤醒',
    status: 'pending-device',
  },
  {
    id: 'P4', task: 'task-5', title: '沙箱 WAV 队列播报与打断',
    question: 'capabilities().formats 真实支持？连续 5 句 24kHz WAV queue 的句间停顿与 interrupt 耗时？',
    passCriterion: '队列播报 / generation 打断收据',
    api: 'audioPlayback.capabilities().formats / play({ conflict: queue|interrupt })',
    fallback: '若不支持 WAV 或队列体验差，网关侧转 MP3 降体积',
    status: 'pending-device',
  },
  {
    id: 'P5', task: 'task-6', title: 'externalLinks OAuth 回调',
    question: 'begin 自动注入 state 的参数形态？回跳 rayneo-rapp:// 时 ExternalLinkEvent.path/query 精确结构？',
    passCriterion: '回调 / state 注入 / 一次性 code 收据',
    api: 'externalLinks.begin / externalLinks.acknowledge',
    fallback: '若回调结构受限，AA Server 增轻量 HTTPS 跳转页或注册 rayneo-rapp:// 白名单',
    status: 'pending-device',
  },
]