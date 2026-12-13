import { Column, Dimension, Scroll, Space, Text, UIScene, type UI } from 'rapp'
import { SectionTitle, StatusLine } from '../../../packages/ui-kit/src/index.ts'
import { MAX_ANSWER_LENGTH, MAX_TASK_LENGTH, negotiateTransportMode } from '../../../packages/park-core/src/index.ts'

const COLORS = { background: 0x060d0b, muted: 0xa8c8ba }

/** RPK-1 骨架场景（task-1）：业务实现见 task-12（Phase 3）。 */
export class AaScene extends UIScene {
  protected override buildContent(): UI {
    const mode = negotiateTransportMode({ localBridgeReachable: false, pairingPayloadPresent: false })
    return Scroll({ axis: 'vertical' }, [
      Column({}, [
        SectionTitle({ text: 'Agents-Anywhere Park · RPK-1 骨架' }),
        Space(6),
        StatusLine({ label: `transport=${mode}`, tone: 'idle' }),
        Space(6),
        Text({ str: `派发红线：任务<=${MAX_TASK_LENGTH} 字 · 回显<=${MAX_ANSWER_LENGTH} 字` }).style({ width: Dimension.percent(1.0), height: 20, fontSize: 13, textColor: COLORS.muted }),
        Text({ str: '别名路由 / per-target 锚点 / UIWidget / dsh_* 工具：待 task-12。' }).style({ width: Dimension.percent(1.0), height: 20, fontSize: 13, textColor: COLORS.muted }),
        Text({ str: '探针收据见 spike-poc（P1–P5）。' }).style({ width: Dimension.percent(1.0), height: 20, fontSize: 13, textColor: COLORS.muted }),
      ]).style({ width: Dimension.percent(1.0), padding: 16 }),
    ]).style({ width: Dimension.percent(1.0), height: Dimension.percent(1.0), background: COLORS.background })
  }
}
