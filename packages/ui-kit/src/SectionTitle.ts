import { Text, type UI } from 'rapp'

export interface SectionTitleProps {
  text: string
  width?: number
}

/** 区块标题：眼镜端高可读（骨架组件）。 */
export function SectionTitle(props: SectionTitleProps): UI {
  return Text({ str: props.text }).style({ width: props.width ?? 480, height: 30, fontSize: 22, textColor: 0x9de9c6 })
}
