# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
INK=RGBColor(0x30,0x30,0x30); ACC=RGBColor(0xff,0x3c,0x00); SUB=RGBColor(0x76,0x76,0x76)
doc=Document()
sec=doc.sections[0]
sec.page_width=Cm(21); sec.page_height=Cm(29.7)
sec.left_margin=Cm(2); sec.right_margin=Cm(2); sec.top_margin=Cm(2); sec.bottom_margin=Cm(2)
def cjk(style,name='Microsoft YaHei'):
    style.font.name=name
    rpr=style.element.get_or_add_rPr()
    rf=rpr.find(qn('w:rFonts'))
    if rf is None:
        rf=OxmlElement('w:rFonts'); rpr.append(rf)
    rf.set(qn('w:eastAsia'),name)
st=doc.styles['Normal']; st.font.size=Pt(10.5); st.font.color.rgb=INK; cjk(st)
st.paragraph_format.space_after=Pt(6); st.paragraph_format.line_spacing=1.25
for hn,sz in [('Heading 1',16),('Heading 2',13),('Heading 3',11.5)]:
    h=doc.styles[hn]; h.font.size=Pt(sz); h.font.bold=True; h.font.color.rgb=INK; cjk(h)
    h.paragraph_format.space_before=Pt(14); h.paragraph_format.space_after=Pt(6)
for sn in ['List Bullet','List Number']:
    cjk(doc.styles[sn]); doc.styles[sn].font.size=Pt(10.5)
def p(text,bold=False,color=None,size=None):
    par=doc.add_paragraph(); r=par.add_run(text); r.bold=bold
    if color: r.font.color.rgb=color
    if size: r.font.size=Pt(size)
    return par
def bullet(text): doc.add_paragraph(text,style='List Bullet')
def code(text):
    for ln in text.split('\n'):
        par=doc.add_paragraph(); par.paragraph_format.space_after=Pt(2); par.paragraph_format.left_indent=Cm(0.4)
        shd=OxmlElement('w:shd'); shd.set(qn('w:val'),'clear'); shd.set(qn('w:fill'),'F4F4F4')
        par._p.get_or_add_pPr().append(shd)
        r=par.add_run(ln); r.font.name='Consolas'; r.font.size=Pt(9.5)
        r._element.get_or_add_rPr().append(OxmlElement('w:rFonts'))
        rf=r._element.rPr.find(qn('w:rFonts')); rf.set(qn('w:eastAsia'),'Microsoft YaHei'); rf.set(qn('w:ascii'),'Consolas'); rf.set(qn('w:hAnsi'),'Consolas')
def shade(cell,fill):
    shd=OxmlElement('w:shd'); shd.set(qn('w:val'),'clear'); shd.set(qn('w:fill'),fill)
    cell._tc.get_or_add_tcPr().append(shd)
def table(headers,rows,widths=None):
    t=doc.add_table(rows=1+len(rows),cols=len(headers)); t.style='Table Grid'; t.alignment=WD_TABLE_ALIGNMENT.CENTER
    for j,h in enumerate(headers):
        c=t.rows[0].cells[j]; c.text=''; r=c.paragraphs[0].add_run(h); r.bold=True; r.font.size=Pt(10)
        shade(c,'FFF1EC')
    for i,row in enumerate(rows):
        for j,v in enumerate(row):
            c=t.rows[i+1].cells[j]; c.text=''; r=c.paragraphs[0].add_run(v); r.font.size=Pt(9.5)
            if i%2==1: shade(c,'FAFAFA')
    for row in t.rows:
        trpr=row._tr.get_or_add_trPr(); trpr.append(OxmlElement('w:cantSplit'))
    t.rows[0]._tr.get_or_add_trPr().append(OxmlElement('w:tblHeader'))
    if widths:
        for j,w in enumerate(widths):
            for row in t.rows: row.cells[j].width=Cm(w)
    doc.add_paragraph().paragraph_format.space_after=Pt(2)
    return t
def fig(path,caption):
    par=doc.add_paragraph(); par.alignment=WD_ALIGN_PARAGRAPH.CENTER
    par.add_run().add_picture(path,width=Cm(16.8))
    cp=doc.add_paragraph(); cp.alignment=WD_ALIGN_PARAGRAPH.CENTER
    r=cp.add_run(caption); r.font.size=Pt(9); r.font.color.rgb=SUB
# ================= 封面 =================
t=doc.add_paragraph(); t.alignment=WD_ALIGN_PARAGRAPH.CENTER; t.paragraph_format.space_before=Pt(90)
r=t.add_run('雷鸟 RayNeo AI 眼镜 SDK'); r.font.size=Pt(26); r.bold=True; r.font.color.rgb=ACC
t2=doc.add_paragraph(); t2.alignment=WD_ALIGN_PARAGRAPH.CENTER
r=t2.add_run('零基础入门图解'); r.font.size=Pt(26); r.bold=True
t3=doc.add_paragraph(); t3.alignment=WD_ALIGN_PARAGRAPH.CENTER
r=t3.add_run('从装环境到打出第一个 .rpk 安装包'); r.font.size=Pt(13); r.font.color.rgb=SUB
t4=doc.add_paragraph(); t4.alignment=WD_ALIGN_PARAGRAPH.CENTER; t4.paragraph_format.space_before=Pt(30)
r=t4.add_run('整理日期：2026-12-13\n依据：雷鸟官方开发指南全文 + 本机 Cheater-Park 工程实测'); r.font.size=Pt(10.5); r.font.color.rgb=SUB
p('')
p('本手册面向完全没有接触过雷鸟开发的读者：先用一张图搞懂 rapp 跑在哪里，再按官方四步主线把环境、工程、设备、调试一次跑通，最后给出 Windows 实测坑位与上架概览。所有命令均引自官方指南原文；标注「本机实测」的内容来自真实执行记录。',size=10.5)
doc.add_page_break()
# ================= 1 =================
doc.add_heading('1　一分钟看懂：你在开发什么',level=1)
p('雷鸟把眼镜上的小应用叫做 rapp。可以类比微信小程序：代码用 TypeScript 写，运行在手机上的官方 RayNeo AI App（宿主）里，画面显示在眼镜上；打包出来的安装文件叫 .rpk，装进手机 App 就能运行。你不需要给眼镜刷系统，也不需要懂 Android 原生开发。')
table(['术语','一句话解释'],[
['rapp','跑在 RayNeo AI App 里的「小程序」，用 TypeScript 写界面与逻辑'],
['rpk / .rpk','rapp 的安装包文件，导入手机 App 即可运行'],
['SDK（@rayneo/rapp-pack）','官方开发工具包，提供 rapp 命令行：init / dev / check / build / signing'],
['DevTool','RayNeo AI App 里的开发者工具页：配对设备、扫码连电脑、导入 RPK'],
['Park','眼镜端的应用入口与商店；「我的」页可打开已导入的 rapp'],
['RayNeo AI App','手机上的官方宿主 App，是 rapp 的运行环境'],
],widths=[4.5,12.3])
fig('docs/assets/fig1_system.png','图 1　三台设备各管一摊：电脑写代码，手机 App 当宿主，眼镜负责显示')
# ================= 2 =================
doc.add_heading('2　开始前要备齐什么',level=1)
table(['项目','官方要求','怎么自查 / 获取'],[
['电脑','Windows 或 macOS','本手册坑位以 Windows 11 实测为准'],
['Node.js','≥ 24.11','终端执行 node -v 自查；到 nodejs.org 安装新版'],
['Android 手机','Android ≥ 10，安装官方 RayNeo AI App','系统设置里看 Android 版本；App 从官方渠道安装'],
['调试显示设备','二选一：PC 模拟器 或 真机眼镜','模拟器下载：open.rayneo.cn/emulator/（简化版 / 美化版，Windows 与 macOS arm64）'],
['真机固件','≥ 1.0.7.11（官方页面原文版本串）','眼镜设置里查固件版本；真机调试前先升级到最新'],
],widths=[3.2,6.0,7.6])
p('安装官方命令行工具（全局装一次即可）：')
code('npm install -g @rayneo/rapp-pack')
p('以后升级用：')
code('npm update -g @rayneo/rapp-pack')
p('版本口径提示：官方指南要求 Node.js ≥ 24.11；本仓库模板 package.json 的 engines 另外允许 ^22.18.0。新手跟官方指南走最稳。',color=SUB,size=9.5)
# ================= 3 =================
doc.add_heading('3　官方四步主线',level=1)
fig('docs/assets/fig2_mainline.png','图 2　官方开发指南的四步主线：环境准备 → 初始化工程 → 准备调试设备 → 调试与体验')
doc.add_heading('3.1　第一步：环境准备',level=2)
p('对照第 2 节表格逐项打勾。成功标志：node -v 输出不低于 24.11；终端输入 rapp 能看到命令帮助。没有眼镜也能学——用 PC 模拟器即可。')
doc.add_heading('3.2　第二步：初始化工程',level=2)
code('rapp init HelloWorld --id com.example.hellorapp\ncd HelloWorld\nnpm install')
p('--id 是应用包名：小写字母开头、点分 3–8 段（官方规则）；目标目录必须不存在或为空。本仓库 Cheater-Park 就是用同一官方模板生成的（包名 com.cheaterio.park）。模板自带一个「联系卡」示例场景，第 4 节拿它做第一次修改练习。')
table(['文件 / 目录','作用'],[
['manifest.json','应用身份证：包名、版本号（形如 0.1.0+1）、入口'],
['package.json','npm 脚本：dev / check / build / build:release 等'],
['src/','你的 TypeScript 场景代码（示例：ContactCardScene.ts）'],
['res/','图片与多语言文案（strings/zh-CN.json 等）'],
],widths=[4.5,12.3])
doc.add_heading('3.3　第三步：准备调试设备',level=2)
p('先开开发者模式：RayNeo AI App → 个人中心 → 页面底部「开发者模式」开关 → 出现 DevTool 入口。然后完成「设备配对」。注意官方特别提醒：设备配对 ≠ 工程连接，是两件事，都要做（图 3）。')
fig('docs/assets/fig3_pairing.png','图 3　两种「配对」：A 设备配对做一次；B 工程连接每次 npm run dev 后做')
p('选项 A：PC 模拟器（没有眼镜也能学）。下载安装并启动模拟器 → 点右上角手机图标出二维码 → 在 App DevTool 底部「眼镜或模拟器管理」里添加并扫码。要求 PC 与手机在同一局域网；同一时刻只能选中一个调试目标。')
p('选项 B：真机眼镜。先与手机完成蓝牙配对，固件升到不低于官方要求版本，再在 DevTool 里完成配对。')
doc.add_heading('3.4　第四步：调试与体验',level=2)
p('热更新开发：')
code('npm run dev')
p('电脑有多块网卡时会让你选网络：选 1-Network、2-WLAN，其余直接回车（官方指南原文）。随后浏览器自动打开配对页；用 DevTool 顶部「扫描工程二维码」扫它，或把终端输出的配对文本粘贴进 DevTool，看到「电脑已连接」即成功。之后改代码保存，模拟器 / 眼镜即时刷新。')
p('检查与打包：')
code('npm run check\nnpm run build')
p('产物是 build/ 目录下的 .rpk（dev 包）。完整体验路径：把 .rpk 传到手机 Download 目录 → DevTool「导入 RPK」→ Park「我的」页点「打开」。')
p('注意：dev 包只能本地体验，不能上架商店（见第 6 节）。',bold=True,color=ACC)
# ================= 4 =================
doc.add_heading('4　第一次动手：改一行字（本机工程锚点）',level=1)
p('以本仓库为例（与官方模板同构）：打开 src/ContactCardScene.ts 第 4 行：')
code("const contact = {name: '张小明', title: 'Product Designer', email: 'xiaoming@example.com'}")
p('把 name / title 改成你自己的信息；或者改 res/strings/zh-CN.json 里的 contact_greeting（示例默认文案「让好想法，从这里开始。」）。保存后回到 npm run dev 连接着的模拟器 / 眼镜，画面即时变化——这就是热更新。')
p('练习目标：体会「改代码 → 保存 → 即时看到」的循环。这一步不需要重新打包。')
# ================= 5 =================
doc.add_heading('5　Windows 两个实测坑（本机实测）',level=1)
table(['症状','原因','解法'],[
['npm / rapp 命令报：npm.ps1 cannot be loaded because running scripts is disabled on this system','PowerShell 执行策略为 Restricted，禁止运行脚本','改用 CMD；或显式调用 npm.cmd / rapp.cmd'],
['rapp build 报：[rapp:error] KEY_PERMISSIONS: Cannot protect owner-only Windows signing permissions.','SDK 内部调用 powershell -File signer/windowsKeyAcl.ps1 给私钥设权限，被执行策略拦截','进程级放行（不改系统策略），见下方命令'],
],widths=[6.0,5.4,5.4])
code("$env:PSExecutionPolicyPreference = 'Bypass'\nnpm.cmd run build")
p('该设置只影响当前终端窗口，关掉即恢复，不属于系统级变更。开发私钥位于 ~/.rapp/development-key.pem，属密钥材料：不要提交进仓库，不要写进文档。')
# ================= 6 =================
doc.add_heading('6　dev 包 vs release 包',level=1)
fig('docs/assets/fig4_packages.png','图 4　自己玩用 dev 包；上架 / 分发必须 release 签名包')
table(['','dev 包','release 包'],[
['用途','自己调试、本地体验','上架 Park 商店、分发给别人'],
['命令','npm run build','首次：rapp signing init --type app-release\n之后：rapp build --mode release'],
['签名','SDK 自动生成的开发私钥','你自己的发布签名（口令 ≥ 12 位）'],
['产物','build/*.rpk','build/signed/*.rpk + 项目根目录 developer-public.spki.der'],
['能否上架','不能','能（还需开放平台审核）'],
],widths=[2.6,6.0,8.2])
p('首次签名命令会要求设置不低于 12 位的口令并生成 .der 公钥；之后每次 release 构建输入同一口令。')
p('公钥上传开放平台并绑定应用后不支持随意修改；后续每个版本都必须用同一签名。不要重置口令和公钥，否则平台验签与审核会失败。',bold=True,color=ACC)
# ================= 7 =================
doc.add_heading('7　常见报错速查',level=1)
table(['现象','先查什么'],[
['npm.ps1 … running scripts is disabled','第 5 节坑 1：换 CMD 或 npm.cmd / rapp.cmd'],
['KEY_PERMISSIONS','第 5 节坑 2：进程级 Bypass 后重试'],
['扫码后连不上 / 一直转圈','PC 与手机是否同一局域网；dev 启动时网络是否选对（1-Network、2-WLAN）；防火墙是否放行 Node'],
['模拟器里看不到画面','设备配对与工程连接是两步，都要做（图 3）；同一时刻只能一个调试目标'],
['rapp init 失败','目录已存在且非空？--id 是否符合小写点分 3–8 段规则？'],
['真机无画面','固件是否达标；开发者模式是否开启；蓝牙配对是否完成'],
['找不到 build 产物','dev 在 build/；release 在 build/signed/'],
],widths=[6.0,10.8])
# ================= 8 =================
doc.add_heading('8　进阶：上架四步与质量分级（概览）',level=1)
p('学会开发后再看官方指南的「上架流程」页签，主线四步：')
table(['步骤','要点'],[
['1　打出 release 包','第 6 节签名流程'],
['2　对照标准备材料','中英双包；store.png 256×256；3 张详情图 338×210；开发者故事 1–50 字；privacy.md'],
['3　平台提审','开放平台注册 + App 帐号认证 + 新建应用提交审核'],
['4　质量分级','七维度：形态适配 / 一眼可懂 / 交互成本 / 任务闭环 / 恢复力 / 视觉完成度 / 能力诚实；结果分合格 / 良好 / 精选，分级不影响能否上架'],
],widths=[4.2,12.6])
p('眼镜端界面设计基准：官方示例 GlassesScene 尺寸 540×220。')
# ================= 9 =================
doc.add_heading('9　来源与核验说明',level=1)
bullet('官方指南：https://open.rayneo.cn/portal/guide/index.html（2026-12-13 抓取全文，含开发与上架两页签）；模拟器下载：https://open.rayneo.cn/emulator/。')
bullet('命令与版本要求均引自官方指南原文；固件版本串 1.0.7.11 为页面原文，若官方更新以最新页面为准。')
bullet('标注「本机实测」的坑位与练习锚点来自 Windows 11 + 本仓库 Cheater-Park（官方 rapp 模板生成，npm run check 通过）的真实记录。')
bullet('本手册为原创整理；SDK、模板与示例代码版权归雷鸟官方，使用与再分发以官方条款为准。')
bullet('配套文件：docs/雷鸟SDK开发主线流程图.html、docs/雷鸟SDK入门门槛速览.html（浏览器直接打开）；图源 docs/assets/fig1–fig4。')
doc.save('docs/雷鸟SDK零基础入门图解.docx')
print('docx saved')