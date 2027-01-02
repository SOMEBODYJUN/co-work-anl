"""Rebuild a small, original, fictional collection for independent reading trials.

Run from a disposable test checkout. No project sources, books or libraries are read.
The original text, diagrams and their relationships are deliberately absent from job prompts.
"""
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from xml.sax.saxutils import escape
from zipfile import ZipFile, ZipInfo

import pymupdf
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfgen import canvas


MEMOIR = """第一章  西窗
白藤站的棚顶响了半夜。早上六点我撑开西窗，发现长凳下躺着一只旧布包。里面有把搪瓷勺、一块破手表和一封没拆的信。
包上的白牌写着十七，旁边烫出两粒黑点。我们站的寄存牌一律打孔，没听说拿香烟烫的。
站长翻过认领簿。十七号昨晚就叫人在东窗领走了。
他问我昨晚谁守西窗。我说是小章。那时我还不知道他姐也姓章。

第二章  一张半的票
前天下午有人带了一只白狗来问路。狗不怕汽笛，过铁网桥却扯着牵绳咬人的裤脚。
那人捏着半张客票，说她弟弟每年汛前都要来取个东西，今年让她代劳。
我给她看墙上的值班照。她指着最右边那个系红袖箍的，说小时候他最爱把家里的勺子藏在柜底。
我说小章早就调走了。这话不假，可后来她从袖里抽出一张收条，上面的签名还没干透。

第三章  夜班
西窗的钟十一点一刻就停了。值班员出去替人推车，交给我一把黄铜钥匙。
我在西窗喊了一声十七。桥底有人回了两下，像铁勺敲在铁皮壶上。站里几个人都笑，说小章又在学老渡工。
我一直没见到人影。后来我听见东头一只狗打喷嚏，紧接着有人把一块铁板推了回来。
那场雨太响。把钥匙交还的时候，值班员问我有没有下过楼，我说没有。

第四章  账房的说法
站长执意认为，两头都开着窗，穿过十字厅便能从东走到西。领了包的人想再领一次，走不了几步路。
我问他隔着雾能看清领包人吗。他说簿上是他亲手盖的章，别的全想不起来。
那本簿子中缝里有几片火柴梗。我合上它，三十七页与三十八页粘得很紧。

第五章  胶鞋
下午来了个收废铁的老头。他认得那把勺，勺背磕掉一块瓷，露出个歪歪的月牙。
他说旧桥拆了一半那年，一位章师傅常在下面接他。工人听见两响就把兜里的检查牌送下去，回头才去窗口。
他指着我鞋底的泥笑。底下铺的全是碎白石，哪来的红泥？你要是听见谁说从下面来，先看鞋。
他说的那场拆桥已经过去十二年了。

第六章  剪报
我花了一晚把两页粘住的纸揭开，里面藏着一张旧站改造前的合影。站长站在平地上，身后果真有个十字路口。
背面写着老站最后一班夜车的日子。次年二月比今年早十年。
我又去看墙上的照片，发现红袖箍旁边露出半只别人的袖子。
那封信我没有拆。有人说信封上从来没有邮票，只有一圈半月形的胶印。

第七章  清点日
来取狗绳的姑娘告诉我，她头一回到白藤站，就有人教她听到两下要向上看。她说着把半张票给了我。
我把票贴在那块表上，时间正好被缺口挡住。表针取掉以后，一截蓝色的棉线露了出来。
师傅交给我一个地址，让我去问渡口收发室，找保管夜班副册的人。那人姓章，名字里有个禾。
站长说把簿子重抄一遍就算了。我还是把两页纸都装进了信封。
"""

LETTERS = [
    ("late", "附录  人事卡", [
        "调任通知上的章平是油漆组的领班。站里人叫他阿平，也有人叫他小章。",
        "代班签收人章禾在南栈房工作，登记栏的亲属一项写着章平。表上没有列长幼。",
        "桥班使用铁牌，窗口使用纸牌。去年起，夜班副册由南栈房保管。"]),
    ("early", "上篇  桥班的回条", [
        "山里下来的人总把寄存处跟转送处搞混。前者归客站，后者是渡口的，两个地方自己编自己的号。",
        "烧出黑点的布牌跟船走。人站在桥上，东西从下面送，上下只有一只小铁斗相通。沿桥走到头才找得到下去的台阶。",
        "附图是我照着旧牌拓的。两种牌每到月底重编一次，旧牌回收，号码可以再用。"]),
    ("middle", "中篇  签收联", [
        "补抄当天的两条记录。东窗，纸牌十七，针线包一只，签收时间二十二时五十五分。因到站钟慢，以车次校准。",
        "南栈房，布牌十七，转交件一包，回执未到。交接处有一个章字，其余受潮看不清。",
        "两个数都是十七，老站长嫌麻烦，给抄成了一行。西窗那位翻的应当是新册。"]),
    ("post", "后记  谁在场", [
        "你问雨夜过后捡到的那封信，我只记得拾得人把它交到南边。我们当时从来不替陌生人拆信。",
        "有件事我写错了。有人认得那位系红袖箍的，但我没有亲眼看见他站在桥下。千万别把照片上那个人当作那天在场的证据。",
        "后来的清点表被拿来夹在改造图册里。那一本我已经交给保管员了。"]),
]

INK, RED, PAPER, CYAN = '#143846', '#9c422f', '#fcf6e9', '#bcdedc'


def label(c, x, y, text, size=13, color=INK):
    c.setFont('STSong-Light', size)
    c.setFillColor(color)
    c.drawString(x, y, text)


def box(c, x, y, w, h, colour, stroke=1):
    c.setStrokeColor(INK)
    c.setFillColor(colour)
    c.rect(x, y, w, h, stroke=stroke, fill=1)


def ribbon(c, n, title):
    box(c, 0, 0, 540, 540, PAPER, 0)
    label(c, 38, 493, '白藤站  /  改造图册                              测绘留存本     ' + n, 13)
    c.line(38, 481, 501, 481)
    label(c, 38, 442, title, 25)


def tickets():
    """Two mechanical diagrams, rendered directly from original vector geometry."""
    f = BytesIO()
    c = canvas.Canvas(f, pagesize=(360, 142), invariant=1)
    box(c, 0, 0, 360, 142, PAPER, 0)
    for i, style in enumerate((CYAN, '#e9c7a6')):
        x = 15 + 174*i
        box(c, x, 32, 150, 94, style)
        c.setFillColor(INK)
        c.setFont('Helvetica-Bold', 37)
        c.drawString(x+53, 67, '17')
        label(c, x+45, 11, ('客  站', '渡  口')[i], 14)
        for dx in ((13,) if not i else (116, 136)):
            c.setFillColor(INK if i else PAPER)
            c.circle(x + dx, 112, 6, fill=1, stroke=1)
        c.setStrokeColor(RED)
        if i:
            c.line(x+9, 41, x+140, 41)
        else:
            c.line(x+9, 50, x+140, 50)
            c.line(x+9, 41, x+140, 41)
    c.showPage()
    c.save()
    with pymupdf.open(stream=f.getvalue(), filetype='pdf') as pdf:
        return pdf[0].get_pixmap(matrix=pymupdf.Matrix(2, 2)).tobytes("png")


def epub():
    f = BytesIO()
    with ZipFile(f, 'w') as z:
        def put(name, data):
            z.writestr(ZipInfo(name, (2000, 1, 1, 0, 0, 0)), data)
        put("mimetype", "application/epub+zip")
        put('META-INF/container.xml', '''<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="text/doc.opf" media-type="application/oebps-package+xml"/></rootfiles></container>''')
        manifest, spine, nav = [], [], []
        for name, title, rows in LETTERS:
            manifest.append(f'<item id="{name}" href="{name}.xhtml" media-type="application/xhtml+xml"/>')
            spine.append(f'<itemref idref="{name}"/>')
            nav.append(f'<li><a href="{name}.xhtml">{title}</a></li>')
            content = ''.join('<p>'+escape(row)+'</p>' for row in rows)
            if name == 'early':
                content += '<img src="ticket.png" alt="牌样拓图"/>'
            put(f'text/{name}.xhtml', f'''<html xmlns="http://www.w3.org/1999/xhtml" xml:lang="zh"><head><title>{title}</title></head><body>{content}</body></html>''')
        put('text/ticket.png', tickets())
        put('text/nav.xhtml', f'''<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="zh"><head><title>目录</title></head><body><nav epub:type="toc"><ol>{''.join(nav)}</ol></nav></body></html>''')
        put('text/doc.opf', f'''<package version="3.0" xmlns="http://www.idpf.org/2007/opf" unique-identifier="book"><metadata xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:identifier id="book">baiteng-notes-1</dc:identifier><dc:title>渡口收发室副册</dc:title><dc:language>zh</dc:language><meta property="dcterms:modified">2000-01-01T00:00:00Z</meta></metadata><manifest><item id="nav" properties="nav" href="nav.xhtml" media-type="application/xhtml+xml"/><item id="plate" href="ticket.png" media-type="image/png"/>{''.join(manifest)}</manifest><spine>{''.join(spine)}</spine></package>''')
    return f.getvalue()


def album():
    f = BytesIO()
    c = canvas.Canvas(f, pagesize=(540, 540), invariant=1)
    c.setTitle("白藤站改造图册  虚构资料")
    ribbon(c, '07', '复测附记    /    雨季前')
    for j, row in enumerate([
        "新站只在旧台基上添了一段桥。旧照片上的十字路口已经看不到了。",
        "图八上北下南，纵向细点线从北栈房切向南栈房。图九按此方向展开。",
        "铺白石的旧道走南北，木桥通东西。开敞边线在图八上画虚线。",
        "方框为吊斗，圆点为值守位。锯齿纹为下行阶梯，带箭头的一端较低。",
        "图版只画现状。标高采用站内相对值。平面符号略有放大，不能直接量尺。"]):
        label(c, 38, 382-j*44, row)
    label(c, 38, 77, '附件    /    图八总平，图九剖切，表十点收记录', 13, RED)
    c.showPage()

    # Physical page 2 intentionally has no text layer or raster image.
    box(c, 0, 0, 540, 540, PAPER, 0)
    c.setLineWidth(2)
    box(c, 211, 76, 105, 388, CYAN)
    box(c, 188, 43, 151, 76, CYAN)
    box(c, 188, 420, 151, 76, CYAN)
    box(c, 344, 140, 112, 70, CYAN)
    box(c, 290, 159, 100, 32, CYAN, 0)
    box(c, 65, 223, 391, 92, '#ebc79c')
    box(c, 45, 211, 85, 116, '#ebc79c')
    box(c, 400, 211, 82, 116, '#ebc79c')
    box(c, 400, 150, 56, 81, '#ebc79c')
    for step in range(159, 230, 10):
        c.line(400, step, 456, step)
    c.setLineWidth(3)
    c.setStrokeColor(RED)
    c.line(428, 242, 428, 146)
    c.line(416, 158, 428, 146)
    c.line(440, 158, 428, 146)
    c.setStrokeColor(INK)
    c.setDash(6, 4)
    c.line(130, 315, 400, 315)
    c.line(130, 223, 400, 223)
    c.setDash([])
    box(c, 248, 252, 32, 32, '#d07550')
    c.setFillColor(RED)
    for x, y in ((86, 270), (439, 270), (267, 76)):
        c.circle(x, y, 9, fill=1)
    c.setLineWidth(1.1)
    c.setDash(3, 4)
    c.line(264, 27, 264, 511)
    c.setDash([])
    c.showPage()

    ribbon(c, '09', '纵向剖切    /    北往南')
    box(c, 41, 195, 451, 12, CYAN)
    for x in (57, 455):
        box(c, x, 207, 14, 87, INK)
    for x in (48, 446):
        box(c, x, 294, 41, 9, INK)
    box(c, 189, 326, 154, 14, '#ebc79c')
    for x in (195, 328):
        box(c, x, 340, 5, 49, INK)
    c.setStrokeColor(RED)
    c.setLineWidth(2)
    c.line(264, 389, 264, 268)
    box(c, 249, 241, 30, 28, '#d07550')
    label(c, 350, 332, '桥面  +3.0')
    label(c, 344, 171, '旧道  0.0')
    label(c, 42, 155, '北栈房')
    label(c, 446, 155, '南栈房')
    label(c, 38, 75, '斗口收窄，改作小件往来。东站台的踏步在剖切范围外。', 13, RED)
    c.showPage()

    ribbon(c, '10', '清点交接    /    夜班补录')
    for i, row in enumerate([('处所', '牌式', '记录', '补记'),
                             ('东窗', '纸', '针线一包', '已领'),
                             ('南栈房', '布', '勺、表、信', '未收回联'),
                             ('西窗', '无', '失物一件', '次晨发现')]):
        for j, value in enumerate(row):
            x = (40, 165, 248, 388, 499)
            y = 350 - 54*i
            box(c, x[j], y, x[j+1]-x[j], 54, CYAN if not i else PAPER)
            label(c, x[j]+10, y+19, value, 14)
    label(c, 40, 129, '抄录本合行处另查副册。失物移交的签字留空。', 13, RED)
    label(c, 40, 77, '图册至此为止。', 12)
    c.showPage()
    c.save()
    return f.getvalue()


def main():
    pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'))
    folder = Path('.state/production/baiteng')
    folder.mkdir(parents=True, exist_ok=True)
    manifest = []
    for code, ext, data in [('bt-journal','txt',MEMOIR.encode()),
                            ('bt-letters','epub',epub()), ('bt-album','pdf',album())]:
        path = folder / f'{code}.{ext}'
        if path.exists() and path.read_bytes() != data:
            raise SystemExit(f'{path} already differs. Keep the existing edition and use an empty checkout.')
        path.write_bytes(data)
        manifest.append(dict(id=code, path=str(path)))
        print(code, sha256(data).hexdigest())
    (folder/'books.json').write_text(json.dumps(manifest, indent=2)+'\n', encoding='utf-8')
    print(folder/'books.json')


if __name__ == '__main__':
    main()
