import { Row, Space, Text, type UI } from 'rapp'

/** 眼镜端状态灯语义（企划 §3.3：待命/执行中/已完成/未知）。 */
export type StatusTone = 'idle' | 'running' | 'done' | 'unknown'

const TONE_COLOR: Record<StatusTone, number> = {
  idle: 0xa8c8ba,
  running: 0x9de9c6,
  done: 0x7fd4ff,
  unknown: 0xffb4a2,
}

const TONE_LABEL: Record<StatusTone, string> = {
  idle: '待命',
  running: '执行中',
  done: '已完成',
  unknown: '未知',
}

export interface StatusLineProps {
  label: string
  tone: StatusTone
  width?: number
}

/** 顶栏状态行：状态语义 + 别名/摘要，2 秒一眼可懂（骨架组件，正式文案后续走 res/strings）。 */
export function StatusLine(props: StatusLineProps): UI {
  const width = props.width ?? 480
  return Row({ align: 'center' }, [
    Text({ str: TONE_LABEL[props.tone] }).style({ width: 72, height: 22, fontSize: 14, textColor: TONE_COLOR[props.tone] }),
    Space(8),
    Text({ str: props.label }).style({ width: width - 80, height: 22, fontSize: 16, textColor: 0xf4fff9 }),
  ]).style({ width, height: 26 })
}
