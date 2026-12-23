"""Render the standalone scientific animation. No historical photos, no human animation."""

from PIL import Image, ImageDraw, ImageFont
from functools import lru_cache
from pathlib import Path
import os, subprocess, json, csv, math, sys

p = Path(__file__).resolve().parent
os.chdir(p)
target = p.parent.parent / "build"
target.mkdir(exist_ok=True)
fps = 24
secs = [7, 8, 7, 11]
ink = "#10222c"
black = "#0a1720"
dark = "#152f3d"
edge = "#38515e"
shade = "#98b1bb"
cream = "#f6f2e8"
mint = "#63e5d1"
gold = "#ffdf6a"
rust = "#fb995a"


@lru_cache(None)
def font(n, b):
    return ImageFont.truetype(
        str(
            Path(os.environ.get("DEALEY_FONTS", "C:/Windows/Fonts"))
            / ("msyhbd.ttc" if b == 1 else "consolab.ttf" if b == 2 else "msyh.ttc")
        ),
        n,
    )


def txt(x, y, s, n=30, c=cream, b=0, a="lm"):
    d.text((x, y), s, font=font(n, b), fill=c, anchor=a)


def line(x, y, X, Y, c=edge, w=2):
    d.line((x, y, X, Y), fill=c, width=w)


def point(x, y, c, r=10):
    d.ellipse((x - r - 4, y - r - 4, x + r + 4, y + r + 4), fill=ink)
    d.ellipse((x - r, y - r, x + r, y + r), fill=c)


def label(x, y, s, c):
    f = font(29, 1)
    w = f.getlength(s) + 41
    d.rounded_rectangle((x - 1, y - 29, x + w, y + 29), 9, fill=ink)
    txt(x + 19, y - 1, s, 29, c, 1)


def ray(x, y, X, Y, t, c, w=5):
    u = min(1, max(t, 0))
    a = x + u * (X - x)
    b = y + u * (Y - y)
    line(x, y, a, b, black, w + 5)
    line(x, y, a, b, c, w)
    if u > 0:
        point(a, b, c, 8)


def clamp(a):
    return min(1, max(0, a))


def tween(u):
    return 3 * clamp(u) ** 2 - 2 * clamp(u) ** 3


def base(j):
    global d
    im = Image.new("RGB", (1920, 1080), ink)
    d = ImageDraw.Draw(im)
    if j < 2:
        k = ["Plaza", "Elevation"][j]
        plate = Image.open(
            "../stills/" + ("09-" if j == 0 else "10-") + k + "Plate.png"
        ).convert("RGB")
        if j == 0:
            im.paste(plate, (480, 0))
        else:
            im.paste(plate.resize((1200, 900), Image.Resampling.LANCZOS), (600, 109))
    else:
        d.rectangle((480, 0, 1920, 1080), fill=dark)
    txt(45, 64, "DALLAS   /   22 NOV 1963", 24, gold, 2)
    line(45, 105, 430, 105, edge)
    txt(45, 161, "0" + str(j + 1) + "   /   04", 26, shade, 2)
    block = [
        (
            ["迪利广场", "现场测绘"],
            ["从车辆参考点回看，", "青线指向教科书仓库", "六楼东南端。"],
            ["它采用委员会的距离", "和俯角作基准，不能", "独立验证这扇窗。"],
            "CE 884   /   CD 81",
        ),
        (
            ["能定位到", "具体窗格吗？"],
            ["同一高程基准下，", "黄点比报告的橙色", "中心低约 3.8 米。"],
            ["橙圈半径约 7 米。", "资料的精度不足以", "分辨单扇窗。"],
            "HSCA VI   /   §§ 139–141",
        ),
        (
            ["逐帧观察", "先前移，再后移"],
            ["以车身为参照。", "正值朝车头，负值", "朝车尾。"],
            ["首次前移约 12 像素。", "后脑轮廓并不等同于", "颅骨质心。"],
            "NARA   /   Z310–Z317",
        ),
        (
            ["相同初始冲量", "不同后续运动"],
            ["青线是基准情景。", "黄线改变连接特性。", "橙线另加反向冲量。"],
            ["圆点代表抽象质量。", "参数为试算值，不能", "代替人体实测。"],
            "RK4   /   Δt = 0.5 ms",
        ),
    ][j]
    for u, s in enumerate(block[0]):
        txt(44, 253 + u * 70, s, 47, cream, 1)
    for u, s in enumerate(block[1]):
        txt(44, 464 + u * 53, s, 31, cream)
    line(44, 650, 422, 650)
    for u, s in enumerate(block[2]):
        txt(44, 722 + u * 50, s, 28, shade)
    txt(44, 979, block[3], 23, mint, 0)
    txt(44, 1020, "历史复核  /  三维示意", 22, shade)
    if j == 2:
        txt(569, 92, "后脑轮廓相对 Z312 的水平位移", 42, cream, 1)
        txt(569, 163, "单位为图像像素　·　每格约 54.6 毫秒", 28, shade)
        for v in range(-30, 21, 10):
            y = 478 - 12 * v
            line(665, y, 1801, y, shade if v == 0 else edge, 3 if v == 0 else 1)
            txt(630, y, str(v), 26, shade, 2, "rm")
        for k in range(8):
            txt(699 + k * 151, 899, "Z" + str(310 + k), 28, shade, 2, "mm")
        txt(569, 994, "误差棒表示 54 组处理参数的范围，不代表置信区间。", 26, shade)
    if j == 3:
        txt(569, 86, "双质量弹簧阻尼模型", 42, cream, 1)
        txt(569, 151, "初始冲量 4.719 N·s　 /　质量 4.7 kg 与 35 kg", 28, shade)
        for k, name in enumerate(["基准", "连接较硬", "附加冲量"]):
            txt(587, 237 + k * 76, name, 26, [mint, gold, rust][k], 1)
        txt(570, 465, "第一质量块位移  /  mm", 25, shade)
        for v in [-10, 0, 10, 20, 30, 40, 50]:
            y = 818 - 6 * v
            line(679, y, 1810, y, shade if v == 0 else edge, 2)
            txt(636, y, str(v), 24, shade, 2, "rm")
        for k in range(7):
            txt(683 + k * 186, 928, str(60 * k), 24, shade, 2, "mm")
        txt(1811, 986, "模拟时间  /  ms", 26, shade, 0, "rm")
        txt(570, 986, "假设检验　·　未以像素拟合位移", 25, shade)
    return im


curves = [[] for _ in range(3)]
for row in list(
    csv.reader(open("../../data/dynamics/dynamics.csv", encoding="utf-8-sig"))
)[1:]:
    curves[int(row[0]) - 1].append(tuple(map(float, row[2:4])))
obs = list(csv.reader(open("../../data/film/trajectory.csv", encoding="utf-8-sig")))[1:]
obs = [list(map(float, r)) for r in obs if 310 <= int(r[0]) <= 317]


def render(j, t, img):
    global d
    im = img.copy()
    d = ImageDraw.Draw(im)
    if j == 0:
        x, y = 1241, 776
        ray(x, y, 1246, 306, tween((t - 0.55) / 2.9), mint, 6)
        point(x, y, mint, 10)
        label(1290, 800, "车辆参考位置", mint)
        if t > 0.9:
            point(1005, 733, gold, 9)
            label(718, 727, "扎普鲁德机位", gold)
        if t > 3.3:
            label(1286, 297, "六楼东南端", mint)
        if t > 4.2:
            label(1286, 521, "复测斜距 80.86 m", cream)
    elif j == 1:
        px, py = 1430.14, 320.3
        r = 285.17
        a = 360 * tween((t - 0.7) / 2.7)
        d.arc((px - r, py - r, px + r, py + r), -90, -90 + a, fill=ink, width=10)
        d.arc(
            (px - r + 2, py - r + 2, px + r - 2, py + r - 2),
            -90,
            -90 + a,
            fill=rust,
            width=6,
        )
        for i, (x, y, Y, name, c) in enumerate(
            [
                (1430, 320, 273, "报告标示中心", rust),
                (1408, 473, 475, "统一起点后投影", gold),
                (1502, 493, 640, "六楼窗边复测点", mint),
            ]
        ):
            if t > i * 1.6 + 0.25:
                line(x, y, 1111, Y, ink, 8)
                line(x, y, 1111, Y, c, 4)
                line(886, Y, 1112, Y, ink, 8)
                line(886, Y, 1112, Y, c, 4)
                point(x, y, c)
                label(661, Y, name, c)
        if t > 4.8:
            label(1190, 897, "圈内含多扇窗　·　非概率区域", cream)
    elif j == 2:
        idx = clamp((t - 0.4) / 4.95) * 7
        for k, (z, v, lo, md, hi) in enumerate(obs):
            x = 699 + 151 * k
            y = 478 - 12 * v
            if idx >= k:
                for u in (lo, hi):
                    line(x - 10, 478 - 12 * u, x + 10, 478 - 12 * u, shade, 3)
                line(x, 478 - 12 * lo, x, 478 - 12 * hi, shade, 3)
                if k < 7:
                    u = clamp(idx - k)
                    v2 = obs[k + 1][1]
                    line(x, y, x + 151 * u, y - 12 * (v2 - v) * u, mint, 5)
                point(x, y, gold if k == 3 else mint, 10)
                txt(
                    x,
                    478 - 12 * hi - 37,
                    ("%+d" % v) if v != 0 else "0",
                    27,
                    cream,
                    2,
                    "mm",
                )
        if idx >= 7:
            txt(1340, 168, "Z313 → Z317　−38 px", 26, gold, 1)
    else:
        idx = round(720 * clamp((t - 0.5) / 9.4))
        for k, c in enumerate([mint, gold, rust]):
            v, z = curves[k][idx]
            y = 237 + 76 * k
            x0 = 814 + z * 6800
            x1 = 1200 + v * 6800
            d.rounded_rectangle((x0 - 37, y - 21, x0 + 38, y + 21), 6, fill=shade)
            vs = (
                [(x0 + 37, y)]
                + [
                    (x0 + 37 + (x1 - x0 - 54) * (i + 1) / 18, y + (-1) ** i * 11)
                    for i in range(17)
                ]
                + [(x1 - 18, y)]
            )
            d.line(vs, c, 3)
            point(x1, y, c, 19)
            txt(1790, y, "%+.1f mm" % (v * 1000), 28, c, 2, "rm")
            coords = [
                (683 + n * 1.55, 818 - q[0] * 6000)
                for n, q in enumerate(curves[k][: idx + 1])
            ]
            if len(coords) > 1:
                d.line(coords, fill=c, width=5)
            point(*coords[-1], c, 7)
        txt(1770, 91, ("%03d ms" % (idx / 2)), 32, gold, 2, "rm")
    line(0, 1076, 1920, 1076, edge, 7)
    line(0, 1076, 1920 * (sum(secs[:j]) + t) / sum(secs), 1076, gold, 7)
    return im


if __name__ == "__main__":
    if "--test" in sys.argv:
        for j, n in enumerate(secs):
            render(j, n - 0.15, base(j)).resize(
                (960, 540), Image.Resampling.LANCZOS
            ).save(target / ("clip" + str(j) + ".png"))
    else:
        with subprocess.Popen(
            [
                "ffmpeg",
                "-nostdin",
                "-y",
                "-loglevel",
                "error",
                "-f",
                "rawvideo",
                "-vcodec",
                "rawvideo",
                "-pix_fmt",
                "rgb24",
                "-s",
                "1920x1080",
                "-r",
                "24",
                "-i",
                "-",
                "-c:v",
                "libx264",
                "-threads",
                "4",
                "-crf",
                "16",
                "-preset",
                "veryfast",
                "-pix_fmt",
                "yuv420p",
                "-movflags",
                "+faststart",
                "-an",
                str(target / "direction-study.zh.mp4"),
            ],
            stdin=subprocess.PIPE,
        ) as f:
            for j, dur in enumerate(secs):
                bg = base(j)
                for i in range(fps * dur):
                    f.stdin.write(render(j, i / fps, bg).tobytes())
                print("Done", j, flush=True)
            f.stdin.close()
            assert f.wait() == 0
