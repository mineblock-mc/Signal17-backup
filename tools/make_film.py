"""Make the original bilingual silent teaching film from local artwork and type.

Optional production tool: Pillow, fontTools, rsvg-convert, ffmpeg and Noto Sans CJK SC.
The exported website does not require these tools.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
PAPER = "#faf9f4"
INK = "#182c38"
BLUE = "#244bc2"
YELLOW = "#ffcf54"
CN = "/usr/share/fonts/noto-cjk/NotoSansCJK-Regular.ttc"
W, H = 1280, 720


def build(tmp):
    ft = TTFont(ASSETS / "fonts/bricolage.woff2")
    ft.flavor = None
    ft.save(tmp / "display.ttf")
    ft = TTFont(ASSETS / "fonts/public-sans.woff2")
    ft.flavor = None
    ft.save(tmp / "body.ttf")

    def font(size, name="body"):
        if name == "cn":
            return ImageFont.truetype(CN, size, index=2)
        f = ImageFont.truetype(str(tmp / (name + ".ttf")), size)
        if name == "display":
            axes = f.get_variation_axes()
            f.set_variation_by_axes([min(a["maximum"], max(a["minimum"], 770 if a["name"] == b"Weight" else a["default"])) for a in axes])
        return f

    def svg(name, width):
        dst = tmp / (name + ".png")
        subprocess.run(["rsvg-convert", "-w", str(width), "-o", str(dst), str(ASSETS / (name + ".svg"))], check=True)
        return Image.open(dst).convert("RGBA")

    poster = svg("campaign-poster", 485)
    mark = svg("station-mark", 45)
    line_data = (ASSETS / "class-script.txt").read_text().strip().split("\n\n")[2:]
    captions = [line.splitlines()[-2:] for line in line_data]
    assert len(captions) == 5
    for i, (en, zh) in enumerate(captions):
        im = Image.new("RGB", (W, H), PAPER)
        d = ImageDraw.Draw(im)
        def text(x, y, content, size, fill=INK, name="body", maxwidth=None):
            f = font(size, name)
            if maxwidth:
                while d.textlength(content, font=f) > maxwidth and size > 14:
                    size -= 1
                    f = font(size, name)
            d.text((x,y), content, font=f, fill=fill, anchor="lt")
        im.paste(mark, (52,32), mark)
        text(110,39,"Signal 17",34,name="display")
        text(252,45,"校园信号站",21,name="cn")
        text(922,45,"Illustrated example",19)
        text(1115,44,"图解示范",20,name="cn")
        d.line((52,95,1228,95), fill="#c9cfc7", width=2)
        if i < 4:
            titles = [("An old photo", "一张旧照片"), ("Find the original", "找到通知原文"), ("Check the date", "核对适用日期"), ("Pass on the link", "分享原文链接")]
            text(64,166,titles[i][0],60,name="display",maxwidth=555)
            text(65,248,titles[i][1],38,BLUE,"cn")
            for j in range(4):
                d.rounded_rectangle((65+j*55,335,108+j*55,344),radius=4,fill=BLUE if j <= i else "#dbe0d9")
            d.rounded_rectangle((644,130,1209,466),radius=12,fill=["#f8e7ae","#d5e3f6","#d2e6da","#e4dcf0"][i])
            d.rounded_rectangle((684,158,1166,436),radius=6,outline="#263d52",width=3,fill="#fffbee")
            text(713,185,["Forwarded photo","School notice","14 March","Message to family"][i],31,BLUE,"display")
            text(715,231,["转来的照片","学校通知","3月14日","发给家人的消息"][i],21,name="cn")
            d.line((713,277,1133,277), fill="#a5b3b5", width=2)
            text(715,304,["North gate?","14 March  /  15:30","East gate","School notice attached"][i],42,name="display",maxwidth=418)
            text(715,371,["北门？　日期被裁掉了","3月14日　15:30","东门　已核对","已附学校通知原文"][i],26,name="cn")
        else:
            im.paste(poster, (725,134),poster)
            text(64,155,"Check before",72,name="display")
            text(64,236,"you share.",72,name="display")
            text(67,343,"转发前，先核实。",39,BLUE,"cn")
        d.rectangle((0,510,W,H),fill=INK)
        text(58,539,en,36,"#fff9e6",maxwidth=1150)
        text(60,603,zh,31,"#f7d982","cn",maxwidth=1149)
        d.line((59,674,1220,674),fill="#607582",width=1)
        text(60,684,"School notice check",16,"#e0e8e2")
        text(1160,683,f"{i+1} / 5",16,"#e0e8e2")
        im.save(tmp / f"s{i}.png")
        if i == 4:
            exif = Image.Exif()
            exif[270] = "Original cover rendered from Signal 17 campaign-poster.svg; tools/make_film.py."
            im.save(ASSETS / "film-cover.jpg",quality=88,optimize=True,exif=exif)
    (tmp / "scenes.ffconcat").write_text("ffconcat version 1.0\n" + "".join(f"file s{i}.png\nduration 6\n" for i in range(5)) + "file s4.png\n")
    subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-y","-f","concat","-safe","1","-i",str(tmp/"scenes.ffconcat"),
                    "-vf","fps=24,format=yuv420p","-t","30","-an","-c:v","libx264","-preset","fast","-threads","4","-crf","20",
                    "-movflags","+faststart","-metadata","title=Check before you share | 转发前，先核实。","-metadata","artist=Signal 17",
                    str(ASSETS/"campaign-film.mp4")],check=True)

if __name__ == "__main__":
    with TemporaryDirectory() as folder:
        build(Path(folder))
