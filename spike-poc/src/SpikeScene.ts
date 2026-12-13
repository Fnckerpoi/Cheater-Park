import { Column, Dimension, ForEach, Scroll, Space, Text, UIScene, type UI } from 'rapp'
import { SectionTitle, StatusLine } from '../../packages/ui-kit/src/index.ts'
import { MAX_FRAME_BYTES, negotiateTransportMode } from '../../packages/park-core/src/index.ts'
import { PROBES, PROBE_DEVICE_REQUIREMENT } from './probes'

const COLORS = { background: 0x060d0b, muted: 0xa8c8ba }

/** Phase 0 探针骨架场景：列出 P1–P5 与设备门槛；实测逻辑待 task-2…task-6。 */
export class SpikeScene extends UIScene {
  protected override buildContent(): UI {
    const mode = negotiateTransportMode({ localBridgeReachable: false, pairingPayloadPresent: false })
    return Scroll({ axis: 'vertical' }, [
      Column({}, [
        SectionTitle({ text: 'Cheater-Park · Phase 0 探针骨架' }),
        Space(6),
        StatusLine({ label: `transport=${mode} · 单帧<=${MAX_FRAME_BYTES}B`, tone: 'idle' }),
        Space(6),
        Text({ str: `兼容起点：固件 ${PROBE_DEVICE_REQUIREMENT.baselineFirmware} · ${PROBE_DEVICE_REQUIREMENT.hostApp}` }).style({ width: Dimension.percent(1.0), height: 20, fontSize: 13, textColor: COLORS.muted }),
        Text({ str: `替代：${PROBE_DEVICE_REQUIREMENT.alternative}` }).style({ width: Dimension.percent(1.0), height: 20, fontSize: 13, textColor: COLORS.muted }),
        Space(8),
        ForEach(PROBES, (probe) => {
          StatusLine({ label: `${probe.id} ${probe.title}`, tone: 'unknown' })
          Text({ str: `${probe.task} · ${probe.status} · 判据：${probe.passCriterion}` }).style({ width: Dimension.percent(1.0), height: 20, fontSize: 13, textColor: COLORS.muted })
          Space(6)
        }),
      ]).style({ width: Dimension.percent(1.0), padding: 16 }),
    ]).style({ width: Dimension.percent(1.0), height: Dimension.percent(1.0), background: COLORS.background })
  }
}
