/**
 * 双 SDK 企划（PARK_DUAL_SDK_PROPOSAL.md v1.1）沿用的已验证预算与红线常量。
 * task-1 骨架仅固化数值口径；协议实现见 task-8（Phase 1）。
 */

/** DSH 派发任务长度红线（企划 §3.2，沿用 Cheater-IO MAX_TASK_LENGTH）。 */
export const MAX_TASK_LENGTH = 500
/** DSH 回显答案长度红线（企划 §3.2）。 */
export const MAX_ANSWER_LENGTH = 2000
/** 网关单帧上限 128 KiB（企划 §五，低于标准 WS 1 MiB）。 */
export const MAX_FRAME_BYTES = 128 * 1024
/** Cortrix MCP 握手协议版本（企划 §4.1）。 */
export const MCP_PROTOCOL_VERSION = '2025-03-26'
/** 检索总证据字符上限（企划 §4.1）。 */
export const EVIDENCE_CHAR_CAP = 20_000
/** 单响应体积上限 1 MiB（企划 §4.1）。 */
export const MAX_RESPONSE_BYTES = 1024 * 1024
/** 检索预算（企划 §4.1）。 */
export const RETRIEVAL_BUDGET_MS = 15_000
/** 模型生成预算（企划 §4.1）。 */
export const GENERATION_BUDGET_MS = 25_000
/** 整轮总看门狗（企划 §4.1）。 */
export const ROUND_WATCHDOG_MS = 42_000
/** Tool Loop：每轮模型往返上限（企划 §4.2）。 */
export const MAX_MODEL_ROUNDS = 4
/** Tool Loop：每轮并发工具上限（企划 §4.2）。 */
export const MAX_CONCURRENT_TOOLS = 2
/** Tool Loop：总工具调用上限（企划 §4.2）。 */
export const MAX_TOTAL_TOOL_CALLS = 3
/** 分句播报：总字数上限（企划 §4.3）。 */
export const TTS_MAX_CHARS = 1800
/** 分句播报：段数上限（企划 §4.3）。 */
export const TTS_MAX_SEGMENTS = 18
/** RIFF/WAV 头字节数（企划 §4.3，纯 TS 拼头）。 */
export const WAV_HEADER_BYTES = 44
/** storage 配额：键数上限（企划 §2.1）。 */
export const STORAGE_MAX_KEYS = 256
/** storage 配额：总字节上限 128 KiB（企划 §2.1）。 */
export const STORAGE_MAX_BYTES = 128 * 1024
