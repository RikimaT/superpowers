import os, numpy as np
from PIL import Image, ImageDraw, ImageFont
from moviepy import ImageClip, concatenate_videoclips
import moviepy.video.fx as vfx

W,H=1080,1920; FPS=30
OUTPUT=os.path.expanduser("~/Desktop/bridge_promo.mp4")

FONT_PATH=None
for fp in ["/Library/Fonts/Arial Unicode MS.ttf",
           "/System/Library/Fonts/Supplemental/Arial Unicode MS.ttf",
           "/System/Library/Fonts/ヒラギノ角ゴシック W3.ttc"]:
    if os.path.exists(fp):
        FONT_PATH=fp; break
if not FONT_PATH:
    print("エラー: 日本語フォントが見つかりません"); exit(1)
print(f"フォント: {FONT_PATH}")

GOLD=(255,200,50); WHITE=(255,255,255); GRAY=(200,210,230)
DARK=(10,18,38); D2=(18,10,38); D3=(10,30,20); D4=(30,20,10)

def bg(c):
    img=Image.new("RGB",(W,H),c); d=ImageDraw.Draw(img)
    for y in range(H):
        r=int(c[0]*(0.4+0.6*y/H)); g=int(c[1]*(0.4+0.6*y/H)); b=int(c[2]*(0.4+0.6*y/H))
        d.line([(0,y),(W,y)],fill=(r,g,b))
    return img

def f(s): return ImageFont.truetype(FONT_PATH,s)

def ct(d,y,t,fnt,c):
    b=d.textbbox((0,0),t,font=fnt); x=(W-(b[2]-b[0]))//2
    d.text((x+2,y+2),t,font=fnt,fill=(0,0,0)); d.text((x,y),t,font=fnt,fill=c)

def ln(d,y): d.rectangle([(80,y),(W-80,y+3)],fill=GOLD)

def mk(img,dur): return ImageClip(np.array(img)).with_duration(dur).with_effects([vfx.FadeIn(0.4)])

def s1():
    img=bg(DARK); d=ImageDraw.Draw(img)
    ct(d,480,"この地域の",f(52),GRAY); ln(d,570); ct(d,600,"一学年",f(72),WHITE)
    ct(d,720,"約100人",f(155),GOLD); ln(d,1010); ct(d,1040,"しかいない小さな町",f(52),GRAY)
    ct(d,1680,"総合学習教室 ブリッジ",f(45),GOLD); return mk(img,4.0)

def s2():
    img=bg(D2); d=ImageDraw.Draw(img)
    ct(d,200,"でも、うちの塾は",f(60),GRAY); ln(d,310)
    ct(d,350,"生徒数",f(55),WHITE); ct(d,455,"100人以上",f(135),GOLD); ln(d,710)
    ct(d,755,"その子たちの中から",f(50),GRAY)
    y=860
    for a in ["✅  灘中学校　合格","✅  神戸女学院　合格","✅  国公立医学部　合格","✅  旧帝大　合格"]:
        ct(d,y,a,f(48),WHITE); y+=78
    ln(d,1555); ct(d,1585,"一学年100人の町から",f(44),GRAY); return mk(img,13.0)

def s3():
    img=bg(D3); d=ImageDraw.Draw(img)
    ct(d,220,"なぜかって言うと",f(54),GRAY); ct(d,315,"シンプルで",f(54),GRAY); ln(d,415)
    ct(d,455,"「教えすぎない」",f(110),GOLD); ln(d,700)
    ct(d,755,"先生が答えを与えると",f(50),WHITE); ct(d,840,"↓",f(58),GOLD)
    ct(d,920,"子どもは考えるのをやめる",f(44),GRAY); ln(d,1040)
    ct(d,1090,"応援する",f(50),WHITE); ct(d,1175,"↓",f(58),GOLD)
    ct(d,1255,"子ども自身が力を出す",f(44),GOLD); ln(d,1380)
    ct(d,1430,"「指導しすぎないことで",f(44),GRAY)
    ct(d,1510,"  生徒の成長を止めない」",f(44),GRAY)
    ct(d,1615,"── 塾長 田中力磨",f(42),GOLD); return mk(img,16.0)

def s4():
    img=bg(D4); d=ImageDraw.Draw(img)
    ct(d,200,"塾長は",f(56),GRAY); ct(d,285,"こんな人です",f(56),WHITE); ln(d,395)
    ct(d,450,"📚  著書出版",f(52),GOLD)
    ct(d,530,"『10歳から伸ばす 国語「解答力」』",f(46),WHITE); ln(d,640)
    ct(d,695,"🏆  日本初 Zoomオンライン自習室",f(48),(255,100,100))
    ct(d,775,"── 2015年からスタート ──",f(42),GOLD); ln(d,855)
    ct(d,910,"🥇  算数オリンピック メダリスト輩出",f(46),(100,200,255)); return mk(img,10.0)

def s5():
    img=bg(DARK); d=ImageDraw.Draw(img)
    ln(d,280); ct(d,310,"総合学習教室",f(63),GOLD); ct(d,405,"ブリッジ",f(115),WHITE); ln(d,610)
    ct(d,655,"塾長  田中力磨",f(50),GRAY); ct(d,730,"📍 滋賀県彦根市稲枝町",f(44),GRAY); ln(d,840)
    d.rounded_rectangle([(80,880),(W-80,1070)],radius=20,fill=(255,200,50))
    ct(d,900,"体験授業",f(68),DARK); ct(d,985,"1ヶ月　無料！",f(70),DARK); ln(d,1085)
    ct(d,1135,"「こうなりたい」を",f(56),WHITE); ct(d,1220,"一緒に見つけましょう",f(56),WHITE); ln(d,1335)
    ct(d,1385,"▶ 詳細・お申込みは",f(50),GRAY); ct(d,1465,"プロフィールリンクへ",f(50),GOLD)
    return ImageClip(np.array(img)).with_duration(8.0).with_effects([vfx.FadeIn(0.5)])

print("🎬 動画生成中... (1〜2分かかります)")
final=concatenate_videoclips([s1(),s2(),s3(),s4(),s5()],method="compose")
final.write_videofile(OUTPUT,fps=FPS,codec="libx264",audio=False,preset="medium",ffmpeg_params=["-crf","23"],logger="bar")
print(f"\n✅ 完成！デスクトップに bridge_promo.mp4 が保存されました")
