import { Column, Dimension, Scroll, Space, Text, UIScene, type UI } from 'rapp'
import { SectionTitle, StatusLine } from '../../../packages/ui-kit/src/index.ts'
import { EVIDENCE_CHAR_CAP, GENERATION_BUDGET_MS, RETRIEVAL_BUDGET_MS, ROUND_WATCHDOG_MS, TTS_MAX_SEGMENTS, negotiateTransportMode } from '../../../packages/park-core/src/index.ts'

const COLORS = { background: 0x060d0b, muted: 0xa8c8ba }

/** RPK-2 骨架场景（task-1）：业务实现见 task-11（Phase 2）。 */
export class KbScene extends UIScene {
  protected override buildContent(): UI {
    const mode = negotiateTransportMode({ localBridgeReachable: false, pairingPayloadPresent: false })
    return Scroll({ axis: 'vertical' }, [
      Column({}, [
        SectionTitle({ text: 'Cheater AI & KB · RPK-2 骨架' }),
        Space(6),
        StatusLine({ label: `transport=${mode}`, tone: 'idle' }),
        Space(6),
        Text({ str: `预算：检索<=${RETRIEVAL_BUDGET_MS / 1000}s · 生成<=${GENERATION_BUDGET_MS / 1000}s · 看门狗<=${ROUND_WATCHDOG_MS / 1000}s` }).style({ width: Dimension.percent(1.0), height: 20, fontSize: 13, textColor: COLORS.muted }),
        Text({ str: `证据上限 ${EVIDENCE_CHAR_CAP} 字符 · 播报<=${TTS_MAX_SEGMENTS} 段` }).style({ width: Dimension.percent(1.0), height: 20, fontSize: 13, textColor: COLORS.muted }),
        Text({ str: 'Cortrix MCP / 流式上镜 / 出处翻页 / knowledge_query：待 task-11。' }).style({ width: Dimension.percent(1.0), height: 20, fontSize: 13, textColor: COLORS.muted }),
      ]).style({ width: Dimension.percent(1.0), padding: 16 }),
    ]).style({ width: Dimension.percent(1.0), height: Dimension.percent(1.0), background: COLORS.background })
  }
}
