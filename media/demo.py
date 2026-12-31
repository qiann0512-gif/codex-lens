from PIL import Image, ImageDraw, ImageFont
import subprocess, functools
bars = [131394,0,49510,86537,65466,57027,98909,61876,0,140444,74103,38971,42601,98803,43279,170157,48805,0,114217,46569,56489,0,8765,0,113670,0,121648,168258,0,116124]
ink, mint, pale = '#102436','#29efb7','#eff3f6'
@functools.lru_cache(None)
def font(size):
    return ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc', size, index=2)
def label(x,y,s,size=31,c=ink):
    assert d.textlength(s,font=font(size))+x <= 1260, s
    d.text((x,y),s,font=font(size),fill=c,anchor='lt')
def rect(x,y,w,h,c,r=10):
    if w>0: d.rounded_rectangle((x,y,x+w,y+h),r,fill=c)
titles=['哪一天用的 Token 最多？','点开 12 月 14 日，按重复次数排序','13 次重复，哪些值得回看？','同一条查询，隔天再查也算重复','用自己的日志，生成离线报告']
notes=['先看最高的绿色柱。统计值不能直接换算成账单。','5 个会话，共 90 次调用。前两项各重复了 4 次。','相邻且不超过 60 秒归为连续。时间缺失或倒序时单列。','先看任务背景。正常轮询也会产生重复。','github.com/qiann0512-gif/codex-lens']
p=subprocess.Popen(['ffmpeg','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','20','-i','-','-an','-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart','Codex-Lens-30s.mp4'],stdin=subprocess.PIPE)
for i in range(600):
    n,t=divmod(i,120)
    k=1-(1-min(1,t/24))**3
    im=Image.new('RGB',(1280,720),ink)
    d=ImageDraw.Draw(im)
    label(64,47,'Codex Lens   /   1.3.1',28,mint)
    label(880,49,f'DEMO   ·   模拟数据     0{n+1} / 05',22,'white')
    label(64,116+int(18*(1-k)),titles[n],48,'white')
    rect(64,212,1152,365,pale,22)
    if n==0:
        label(100,249,'近 30 天    /    未缓存输入 + 输出',26)
        for j,v in enumerate(bars):
            h=max(3,int(v*k/900))
            rect(102+j*36,536-h,26,h,mint if j==15 else ink,5)
        if t>24: label(610,294,'12.14   ·   170,157',27)
    elif n==1:
        for x,s in zip([110,360,610,865],['会话','调用次数','重复次数','最大返回记录']): label(x,247,s,26)
        for j,v in enumerate([4,4,2,2,1]):
            if t<=j*6: continue
            y=304+j*50
            rect(604,y-4,34*v,35,mint)
            for x,s in zip([110,360,614,865],[f'0{j+1}','18',str(v),['13,513 B','0 B','209 B','72,442 B','4,587 B'][j]]): label(x,y,s,24)
    elif n==2:
        label(110,285,'连续重复   ·   6 次',37)
        label(670,285,'间隔重复   ·   7 次',37)
        rect(110,372,int(480*k),74,mint)
        rect(590,372,int(560*k),74,ink)
        label(110,490,'同一会话内，工具和参数相同才计入重复。',27)
    elif n==3:
        for j,s in enumerate(['周一  09:00:00','周一  09:00:08','周二  09:00:00']):
            if t<=j*15: continue
            x=106+j*365
            label(x,280,s,30)
            rect(x,347,299,75,mint if j==1 else 'white')
            label(x+26,367,'查询构建进度',29)
            label(x,472,['首次查询','连续重复','间隔重复'][j],28)
    else:
        for j,s in enumerate(['01     打开 Codex Lens.app','02     选择 sessions 文件夹，点击「扫描并打开」','03     查看峰值日期，检查重复调用']):
            if t>j*10: label(111,272+j*87,s,35)
    label(64,620,notes[n],30,mint)
    rect(0,710,(i+1)*1280//600,10,mint,0)
    p.stdin.write(im.tobytes())
p.stdin.close()
assert p.wait()==0
