/**
 * WSS Pairing Gateway 配对载荷校验（企划 §五）。
 * 二维码 JSON：{ v:1, url, certificateSha256, pairToken, scope }。
 * 只做形状校验，不发起网络；webSocketTrust.authorize 实测见 task-2（P1）。
 */

export interface PairingPayload {
  v: 1
  url: string
  certificateSha256: string
  pairToken: string
  scope?: string
}

export class PairingPayloadError extends Error {
  constructor(readonly code: string, message: string) {
    super(message)
    this.name = 'PairingPayloadError'
  }
}

const SHA256_HEX = /^[0-9a-f]{64}$/

export function validatePairingPayload(value: unknown): PairingPayload {
  if (typeof value !== 'object' || value === null) {
    throw new PairingPayloadError('PAYLOAD_SHAPE', 'pairing payload must be a JSON object')
  }
  const record = value as Record<string, unknown>
  if (record.v !== 1) {
    throw new PairingPayloadError('PAYLOAD_VERSION', 'pairing payload v must be 1')
  }
  if (typeof record.url !== 'string' || !record.url.startsWith('wss://')) {
    throw new PairingPayloadError('PAYLOAD_URL', 'pairing url must start with wss://')
  }
  if (typeof record.certificateSha256 !== 'string' || !SHA256_HEX.test(record.certificateSha256)) {
    throw new PairingPayloadError('PAYLOAD_PIN', 'certificateSha256 must be 64-char lowercase hex')
  }
  if (typeof record.pairToken !== 'string' || record.pairToken.length === 0) {
    throw new PairingPayloadError('PAYLOAD_TOKEN', 'pairToken must be a non-empty string')
  }
  if (record.scope !== undefined && typeof record.scope !== 'string') {
    throw new PairingPayloadError('PAYLOAD_SCOPE', 'scope must be a string when present')
  }
  const payload: PairingPayload = {
    v: 1,
    url: record.url,
    certificateSha256: record.certificateSha256,
    pairToken: record.pairToken,
  }
  if (record.scope !== undefined) payload.scope = record.scope
  return payload
}
