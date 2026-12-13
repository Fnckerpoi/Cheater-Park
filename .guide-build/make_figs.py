# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont
import os, sys
sys.stdout.reconfigure(encoding='utf-8')
OUT='docs/assets'
os.makedirs(OUT,exist_ok=True)
F='C:/Windows/Fonts/msyh.ttc'; FB='C:/Windows/Fonts/msyhbd.ttc'
def font(sz,bold=False): return ImageFont.truetype(FB if bold else F, sz)
INK='#303030'; SUB='#767676'; ACC='#ff3c00'; LINE='#d9d9d9'; BG='#ffffff'; SOFT='#f4f4f4'; BLUE='#1a5fb4'; GREEN='#2e7d32'
def canvas(w,h,title,sub=None):
    im=Image.new('RGB',(w,h),BG); d=ImageDraw.Draw(im)
    d.text((60,36),title,font=font(40,True),fill=INK)
    if sub: d.text((60,92),sub,font=font(22),fill=SUB)
    d.rectangle([60,128,w-60,131],fill=ACC)
    return im,d
def center(d,cx,y,text,f,fill):
    w=d.textlength(text,font=f); d.text((cx-w/2,y),text,font=f,fill=fill)
def box(d,x,y,w,h,title,lines,accent=ACC,fill=SOFT,tsize=28,lsize=21):
    d.rounded_rectangle([x,y,x+w,y+h],radius=18,fill=fill,outline=LINE,width=2)
    d.rounded_rectangle([x,y,x+w,y+8],radius=4,fill=accent)
    center(d,x+w/2,y+26,title,font(tsize,True),INK)
    yy=y+26+tsize+18
    for ln in lines:
        center(d,x+w/2,yy,ln,font(lsize),SUB if not ln.startswith('•') else INK)
        yy+=lsize+12
def arrow(d,x1,y1,x2,y2,label=None,lcolor=INK):
    d.line([x1,y1,x2,y2],fill=lcolor,width=5)
    import math
    ang=math.atan2(y2-y1,x2-x1); L2=18
    for da in (2.6,-2.6):
        d.line([x2,y2,x2-L2*math.cos(ang+da*0.4),y2-L2*math.sin(ang+da*0.4)],fill=lcolor,width=5)
    if label:
        mx=(x1+x2)/2; my=(y1+y2)/2
        f=font(20); tw=d.textlength(label,font=f)
        d.rectangle([mx-tw/2-8,my-34,mx+tw/2+8,my-4],fill=BG)
        center(d,mx,my-32,label,f,lcolor)
# ---------- fig1 系统结构 ----------
im,d=canvas(1600,720,'一张图看懂：rapp 到底跑在哪里','三台设备各管一摊：电脑写代码，手机 App 当宿主，眼镜负责显示')
box(d,60,180,440,360,'① 你的电脑（PC）',['写代码：VS Code 等编辑器','安装 Node.js 与 rapp 工具','• npm run dev 启动开发服务','可选：PC 模拟器预览画面'],accent=BLUE)
box(d,580,180,440,360,'② Android 手机',['安装官方 RayNeo AI App','rapp 像小程序一样跑在 App 里','• DevTool：配对 / 扫码 / 导入 RPK','系统能力由宿主 App 提供'],accent=ACC)
box(d,1100,180,440,360,'③ RayNeo iO 眼镜',['真正显示画面的地方','固件需达到官方要求版本','与手机完成蓝牙配对','真机调试前建议升到最新'],accent=GREEN)
arrow(d,500,360,580,360,'同一局域网',BLUE)
arrow(d,1020,360,1100,360,'蓝牙配对',GREEN)
d.text((60,580),'开发时：电脑改代码 → 热更新推给手机 App → 画面即时出现在模拟器或眼镜上。',font=font(24),fill=INK)
d.text((60,622),'发布时：打包成 .rpk 安装包装进手机 App，普通用户不需要电脑。',font=font(24),fill=INK)
im.save(OUT+'/fig1_system.png')
# ---------- fig2 四步主线 ----------
im,d=canvas(1600,600,'官方开发主线：四步跑通','来源：雷鸟官方开发指南「开发流程」，命令均为官方原文')
steps=[('第 1 步','环境准备',['Node.js ≥ 24.11','Android 10+ 手机装 App','模拟器或眼镜二选一']),('第 2 步','初始化工程',['• rapp init 名字 --id 包名','• cd 工程 && npm install','模板自带联系卡示例']),('第 3 步','准备调试设备',['App 内开启开发者模式','DevTool 里配对设备','模拟器 / 真机只能选一个']),('第 4 步','调试与体验',['• npm run dev 热更新','• npm run check + build','.rpk 导入手机看完整效果'])]
x=60
for i,(tag,title,lines) in enumerate(steps):
    box(d,x,190,340,300,title,lines,accent=ACC)
    d.ellipse([x+140,150,x+200,210],fill=ACC)
    center(d,x+170,162,str(i+1),font(34,True),'#ffffff')
    if i<3: arrow(d,x+340,340,x+380,340)
    x+=380
d.rounded_rectangle([60,520,1540,570],radius=12,fill='#fff1ec')
center(d,800,532,'热更新循环：改代码 → 保存 → 模拟器 / 眼镜即时刷新，改到满意再打包',font(24,True),ACC)
im.save(OUT+'/fig2_mainline.png')
# ---------- fig3 两种配对 ----------
im,d=canvas(1600,700,'最容易混的概念：两种「配对」都要做','官方指南特别提醒：设备配对 ≠ 工程连接，缺一步都看不到画面')
d.text((60,170),'A. 设备配对（设备就位时做一次）',font=font(28,True),fill=BLUE)
box(d,60,220,360,150,'RayNeo AI App',['DevTool 底部','「眼镜或模拟器管理」'],accent=BLUE,tsize=24,lsize=20)
arrow(d,420,295,560,295,'添加并扫码',BLUE)
box(d,560,220,360,150,'PC 模拟器 或 眼镜',['模拟器：右上角手机图标出二维码','真机：先蓝牙配对 + 固件达标'],accent=BLUE,tsize=24,lsize=20)
d.text((960,240),'· 模拟器要求 PC 与手机在同一局域网',font=font(21),fill=SUB)
d.text((960,278),'· 同一时刻只能选中一个调试目标',font=font(21),fill=SUB)
d.text((960,316),'· 配对成功后可在 App 里直接打开 rapp',font=font(21),fill=SUB)
d.line([60,410,1540,410],fill=LINE,width=2)
d.text((60,440),'B. 工程连接（每次 npm run dev 之后做）',font=font(28,True),fill=ACC)
box(d,60,490,360,150,'PC 开发服务',['npm run dev 后浏览器','自动打开配对页 + 二维码'],accent=ACC,tsize=24,lsize=20)
arrow(d,420,565,560,565,'扫码连接',ACC)
box(d,560,490,360,150,'App 显示「电脑已连接」',['之后改代码即时推送','「工程操作」可运行 / 停止 / 暂停'],accent=ACC,tsize=24,lsize=20)
d.text((960,510),'· DevTool 顶部「扫描工程二维码」',font=font(21),fill=SUB)
d.text((960,548),'· 或粘贴终端输出的配对文本再核对连接',font=font(21),fill=SUB)
d.text((960,586),'· 调试期间手机与电脑保持长连接',font=font(21),fill=SUB)
im.save(OUT+'/fig3_pairing.png')
# ---------- fig4 dev vs release ----------
im,d=canvas(1600,820,'两种包：自己玩用 dev，上架必须 release','dev 包不能上架 Park 商店；release 包需要签名，公钥绑定后不可随意更换')
box(d,530,170,540,110,'npm run check → npm run build',['先检查再打包（官方建议每次都检查）'],accent=INK,tsize=26,lsize=20)
arrow(d,700,280,420,340); arrow(d,900,280,1180,340)
d.rectangle([250,288,590,322],fill=BG)
center(d,420,292,'只是自己调试 / 本地体验？',font(22,True),BLUE)
d.rectangle([1000,288,1360,322],fill=BG)
center(d,1180,292,'要上架商店 / 分发给别人？',font(22,True),ACC)
box(d,60,350,700,330,'dev 包（开发签名）',['• 产物：build/ 目录下的 .rpk','自动使用 SDK 生成的开发私钥（在用户目录，不进仓库）','传到手机 Download 目录 → DevTool「导入 RPK」','Park「我的」页点「打开」即可体验','× 不能上架 Park 商店'],accent=BLUE,tsize=28,lsize=22)
box(d,840,350,700,330,'release 包（发布签名）',['• rapp signing init --type app-release（首次，口令 ≥ 12 位）','• rapp build --mode release（输入口令）','产物：build/signed/ 下的签名 .rpk','配对公钥：项目根目录 developer-public.spki.der','→ 包 + 公钥一起提交开放平台审核'],accent=ACC,tsize=28,lsize=22)
d.rounded_rectangle([60,710,1540,780],radius=12,fill='#fff1ec')
center(d,800,726,'注意：公钥上传平台并绑定应用后不支持随意修改；之后每个版本都必须用同一签名，',font(22,True),ACC)
center(d,800,754,'不要重置口令和公钥，否则平台验签与审核会失败。',font(22,True),ACC)
im.save(OUT+'/fig4_packages.png')
print('figures done:', os.listdir(OUT))