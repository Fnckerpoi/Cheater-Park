/**
 * CheaterTransport 三模式（企划 §2.2）：
 * 模式1 official-direct（manifest networkHosts HTTPS 直连）、
 * 模式2 pairing-gateway（扫码配对 WSS 网关）、
 * 模式3 local-bridge（双 SDK 同机 Local WSS Bridge）。
 * task-1 骨架：仅模式协商纯函数与契约类型；连接/传输实现见 task-8。
 */

export type TransportMode = 'official-direct' | 'pairing-gateway' | 'local-bridge'

export interface TransportAvailability {
  /** 融合宿主 Local WSS Bridge 是否可达（wss://127.0.0.1:<port>）。 */
  localBridgeReachable: boolean
  /** 是否已持有有效配对载荷（扫码所得，见 pairing.ts）。 */
  pairingPayloadPresent: boolean
}

/** 优雅降级契约：模式3 优先，其次模式2，回落模式1（纯官方/iOS 核心功能可用）。 */
export function negotiateTransportMode(availability: TransportAvailability): TransportMode {
  if (availability.localBridgeReachable) return 'local-bridge'
  if (availability.pairingPayloadPresent) return 'pairing-gateway'
  return 'official-direct'
}

/** 传输会话契约骨架；connect/close/send/subscribe 由 task-8 补齐。 */
export interface TransportSession {
  readonly mode: TransportMode
}
