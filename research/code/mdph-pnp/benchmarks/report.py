"""Render the bundled Chinese CPU report. Release narrative is tied to this exact run."""
import base64
import csv
import io
import json
from html import escape
from pathlib import Path
from statistics import mean
import subprocess
from PIL import Image
from .analyze import LABEL, ORDER, rows

R=Path('results')
S=json.loads((R/'summary.json').read_text())
def csvrows(key):
    with (R/(key+'.csv')).open() as file:
        return list(csv.DictReader(file))
D=csvrows('deployment')
P=csvrows('paired')
labels=dict(LABEL,hybrid2='AA5 + 上限 2',aa5fixed='AA5 固定 1.6')
audit=json.loads((R/'audit.json').read_text())
assert audit['main']['rows']==1207 and audit['final_split']['rows']==208
out=[]
p=out.append
names=['剖面与实测','评测方法','加速 MRI','稀疏角 CT','计算摄影','代价与回退','本地应用','结果与边界']


def num(v,n=3):
    return '—' if v is None or v=='' else f'{float(v):.{n}f}'


def per(v):
    return '—' if v is None else num(v,1)+'%'


def tbl(head,body):
    p('<div class="scroll"><table><thead><tr>'+''.join('<th>'+escape(i)+'</th>' for i in head.split('|'))+'</tr></thead><tbody>')
    for rr in body:
        assert len(rr)==len(head.split('|')),rr
        c=' class="ours"' if 'MDPH' in str(rr[0]) else ''
        p('<tr'+c+'>'+''.join('<td>'+escape(str(i))+'</td>' for i in rr)+'</tr>')
    p('</tbody></table></div>')


def pic(file,caption):
    im=Image.open(file+'.png').convert('RGB')
    im.thumbnail((1580,1000),Image.Resampling.LANCZOS)
    buf=io.BytesIO()
    im.save(buf,'JPEG',quality=88,optimize=True,subsampling=0)
    p('<figure><img loading="lazy" alt="'+escape(caption)+'" src="data:image/jpeg;base64,'+
       base64.b64encode(buf.getvalue()).decode()+'"><figcaption>'+escape(caption)+'</figcaption></figure>')


def sec(i,h):
    if i>1:
        p('</section>')
    p(f'<section id="part{i}"><small>0{i}　/　{names[i-1]}</small><h2>{h}</h2>')


def detail(title):
    p('<details><summary>'+escape(title)+'</summary>')


def markdown(path):
    doc=subprocess.run(['pandoc','-f','markdown','-t','html5','--mathml',path],
                       check=True,text=True,capture_output=True).stdout
    p(doc.replace('<h1','<h3').replace('</h1>','</h3>').replace('<h2','<h4').replace('</h2>','</h4>'))


def fixed(tag,k=None):
    rr=[r for r in S['fixed'] if r['tag']==tag and (k is None or r['k']==k)]
    tbl('方法|NFE|有效|PSNR ↑|SSIM ↑|LPIPS ↓|测量 RMS|均时 ms',
         [[labels[r['method']]+(' *' if r['schedule']=='prefix' else ''),r['k'],f"{r['ok']}/{r['n']}",
           num(r['psnr']),num(r['ssim'],4),num(r['lpips'],4),num(r['measurement_rms'],5),num(r['elapsed_ms'],1)] for r in rr])


def deploy(key):
    rr=[r for r in D if r['dataset']==key]
    tbl('方法|NFE|有效|PSNR|SSIM|LPIPS|均时 ms|节时|平均差 dB [95%]|双达标',
        [[labels[r['method']],r['nfe'],r['ok']+'/'+r['n'],num(r['psnr']),num(r['ssim'],4),num(r['lpips'],4),
          num(r['wall_ms'],1),per(r['saved_pct']),num(r['delta_db'])+' ['+num(r['lo'])+', '+num(r['hi'])+']',r['both_ge']] for r in rr])


def targets(rr):
    tbl('任务|方法|容差 dB|达标|NFE|参照 NFE|节省 NFE|均时 ms|参照 ms|节时',
        [[r['tag'],labels[r['method']],r['gap'],f"{r['hit']}/{r['n']}",num(r['nfe'],2),num(r['drs16_nfe'],2),
          per(r['nfe_saved_pct']),num(r['ms'],1),num(r['drs16_ms'],1),per(r['ms_saved_pct'])] for r in rr])


def stab(rr):
    tbl('方法|任务|噪声|轨迹|异常停机|停机率|完成但跌超 3 dB|两类合计|回退|通过的 α>2 步',
        [[labels[r['method']],r['tag'],r['noise'],r['n'],r['failed'],per(r['failed_pct']),r['drop3'],
          per(r['bad_or_drop_pct']),r['rollbacks'],r['validated_over2']] for r in rr])


p('''<!doctype html><html lang="zh-CN"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>MDPH-PnP · 重建质量与推理成本</title>
<style>
:root{--ink:#112e40;--green:#006854;--quiet:#536975;--border:#dce5e7}
*{box-sizing:border-box}html{background:#f3f6f5;color:var(--ink);font:16px/1.85 system-ui,"PingFang SC","Microsoft Yahei",sans-serif}body{margin:0}
a{color:var(--green)}.wrap,main{max-width:1150px;margin:auto;padding:0 28px}header{background:#102e41;color:#f9fffd;padding:46px 0 42px}
header small{color:#82e2cc}small{font:600 13px/1.55 system-ui;color:var(--green);letter-spacing:.09em}h1,h2,h3,h4{line-height:1.38;letter-spacing:-.02em}
h1{font-size:clamp(30px,4vw,48px);margin:.5em 0 .25em}h2{font-size:clamp(23px,3vw,32px);margin:9px 0 24px}h3{font-size:20px;margin:34px 0 10px}
p,li{max-width:55em}header p{font-size:18px;color:#c9dee5;margin:16px 0 32px}strong{color:var(--green)}
.tiles{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}.tiles div{border-top:1px solid #557386;padding-top:11px;font-size:14px;color:#c9dee5}
.tiles b{display:block;color:#fff;font:600 31px/1.5 system-ui;font-variant-numeric:tabular-nums}
nav{background:white;overflow:auto;box-shadow:0 1px 0 var(--border);position:sticky;top:0;z-index:2}
nav .wrap{display:flex;gap:25px}nav a{display:block;padding:13px 0;text-decoration:none;font-size:14px;white-space:nowrap}
section{scroll-margin-top:62px;background:white;padding:34px 38px;margin:22px 0;border:1px solid var(--border);border-radius:12px;min-width:0}
figure{margin:30px 0 24px}img{display:block;width:100%;height:auto}figcaption,.note{font-size:14px;color:var(--quiet);margin-top:10px}
.scroll,pre,math[display=block]{overflow:auto;max-width:100%}.scroll{margin:15px 0 25px}table{border-collapse:collapse;width:100%;font-size:14px;white-space:nowrap;font-variant-numeric:tabular-nums}
td,th{text-align:right;padding:8px 10px;border-bottom:1px solid var(--border)}td:first-child,th:first-child{text-align:left}
th{color:var(--quiet);background:#f4f7f9;font-weight:600}.ours{background:#e7f7f2;color:var(--green);font-weight:600}
aside{border-left:3px solid #da8845;background:#fff5e8;color:#633917;padding:14px 20px;margin:22px 0}
details{border-top:1px solid var(--border);padding:14px 0;overflow-wrap:anywhere}summary{cursor:pointer;color:var(--green);font-weight:600}
pre{padding:18px;background:var(--ink);color:#e9f8f5;font-size:14px;border-radius:6px}
math{font-size:1.08em}math[display=block]{display:block;padding:13px 0;text-align:center}
footer{color:var(--quiet);padding:12px 0 50px;font-size:14px}code{overflow-wrap:anywhere}
@media(max-width:700px){main,.wrap{padding:0 12px}section{padding:22px 14px}nav .wrap{gap:17px}.tiles{gap:6px}.tiles b{font-size:22px}.tiles div{font-size:12px}math{font-size:.95em}header{padding:28px 0}}
@media print{nav{display:none}section{border:0;padding:0;break-before:page}.scroll{overflow:visible}table{font-size:9px}td,th{padding:3px}figure,tr{break-inside:avoid}header{color:#112e40;background:white}header p,header small,.tiles b,.tiles div{color:#112e40}}
</style><body>
<header><div class="wrap"><small>MDPH-PnP　/　0.1.0　　 CPU 实测　·　2026.12.21</small>
<h1>少调用几次网络，能保住多少细节？</h1>
<p>同一幅观测、同一份冻结权重，只改变外层迭代。对运动去模糊、加速 MRI 和稀疏角 CT，分别核算画质、推理次数与墙钟时间。</p>
<div class="tiles"><div><b>32,904</b>主实验前向调用，含被拒绝的试探</div>
<div><b>−18.8%</b>4× MRI 达到指定 PSNR 所需调用</div>
<div><b>0 / 108</b>主实验 MDPH 异常停机数</div></div></div></header><nav><div class="wrap">''')
for i,n in enumerate(names,1):
    p(f'<a href="#part{i}">0{i}　{n}</a>')
p('</div></nav><main>')
sec(1,'松弛超过 2 的依据是什么？')
p('''<p>把去噪器接在物理近端之后，得到残差 r = u − w 和映射 Tz = z − r。若固定点集 S 非空闭，沿 Tz + τr 考察距离平方。单步从 τ = 1 到 1 − α。只在整段满足相应曲率下界且左导数有下界时，才有下列耗散估计。</p>
<p><strong>d²(z − αr, S) ≤ d²(z, S) − α [2(1 + η) − α(1 − κ)] ‖r‖²。</strong></p>
<p>运行时没有 S。代码用 1 + η̂ = 〈Δr, Δz〉/‖Δr‖² 试探，并用下一次网络调用检查残差。该量等于残差映射上的第二种 Barzilai–Borwein 步长。实验能检验调度是否有效，无法由相邻两步识别解集曲率。</p>''')
detail('展开推导、ADMM 变量对应、反例和非精确近端的误差界')
markdown('docs/theory.md')
p('</details><h3>把反例落实到真实网络输入</h3><p>在 Set12 开发图 01 上，自动微分找方向，再用三个扰动尺度验证输入对。设输入差 p、输出差 q。两点斜率 a = 〈p,q〉/‖p‖² 小于零反驳单调性，增益 g = ‖q‖/‖p‖ 大于 1 反驳非扩张性，a − g² 小于零反驳坚定非扩张性。三列可以来自不同方向。不同尺度取保守值，越界阈值为 0.001。</p>')
probe=[]
for key,kind in [('probes','标称'),('probe_operating','运行档'),('probe_stress','压力')]:
    for r in json.loads((R/(key+'.json')).read_text())['rows']:
        j=r['jacobian']
        c=r['conservative_pairs']
        probe.append([r['name'],kind,num(r['sigma'],5),num(j['skew_max'],5),num(j['rayleigh_min'],5),num(c['rayleigh'],5),
                      num(c['gain'],5),num(c['firm_margin'],5),'找到' if r['violations']['monotone'] else '未找到'])
tbl('去噪器|配置|σ|非对称度|最小 J 商|两点 a|增益 g|坚定余量|负斜率',probe)
p('<p>20 组配置全部出现非扩张性和坚定非扩张性的反例，12 组发现负斜率。双精度沿原方向重放，结论一致。在主实验的 FFDNet 噪声档没有找到负斜率。非对称性本身不推出非单调。去噪器的局部反例也不能直接判定完整 PnP 映射的收敛性。</p>')
sec(2,'先把画质、成本与失败分开计数')
p('''<p>用真实公开图像合成观测。求解器只接触测量、预置参数、物理算子和迭代历史。每调用一次去噪网络消耗 1 NFE，回退也照计。求解后才计算裁剪至 [0,1] 的 PSNR、SSIM 和 SqueezeNet LPIPS。前两者越高越好，LPIPS 越低越好。无参考图时应用不显示这些分数。</p>
<p>主实验有 32 个计划。常规 DRS 共用按固定 1.6 在两张开发图上选的 λ，HQS 单独调参。HQS 使用 DPIR 的几何退火思路，网络随实验切换。下面另外给每种方法相同的 6 档搜索预算，先以两张图选参数，再对每个任务的 6 张留出图评分。</p><h3>独立调参后，8 次网络调用的平均 PSNR</h3>''')
tuned={(r['task'],r['method']):r for r in S['tuned']}
tasks=['mri4','mri8','ct30','blur','motion','sr2']
tbl('方法|MRI 4×|MRI 8×|CT 30|高斯核|运动核|超分 2×',[[labels[m]]+[num(tuned[t,m]['psnr']) for t in tasks] for m in ORDER if (tasks[0],m) in tuned])
p('<p>以上为 64×64 的计算筛查。HQS 在其中五个任务上达到最高平均 PSNR，固定 1.6 在 CT 30 上领先。小图只用于识别差异，原尺寸和独立图像的结果见下文。</p>')
detail('逐方法的参数、SSIM、LPIPS 和耗时')
tbl('任务|方法|λ 或乘子|有效|PSNR|SSIM|LPIPS|均时 ms',[[r['task'],labels[r['method']],r['lam'],r['ok'],num(r['psnr']),num(r['ssim'],4),num(r['lpips'],4),num(r['elapsed_ms'],1)] for r in S['tuned']])
p('</details><h3>首次达到参照画质需要几次调用？</h3><p>同一张图的目标取固定 1.6 在本组末次的 PSNR 减去容差。只对成功达标的相同图片计算两种方法的均值，未到达者单列。这项离线分析允许事后查看真图，不能当作部署停止规则。负节省表示多花时间或调用。第 5 节另测完全预定的预算。</p>')
targets([r for r in S['targets'] if r['method']=='mdph' and r['tag'] in ('brain4','brain8','clinical30','clinical60','photo256','transfer')])
sec(3,'4 倍欠采样有收益，8 倍时收益缩小')
p('''<p>IXI 中 10 位受试者各取一张 256×256 脑部 T1 参考切片，模拟单线圈、实值图像的变密度笛卡尔欠采样和复高斯噪声。4 倍时，若目标为固定 1.6 跑满 16 次的 PSNR 减 0.2 dB，十张图均达标，平均 13.8 次降到 11.2 次，4.28 秒降到 3.61 秒。8 倍下只省 0.5 次。下表同为 16 次预算。</p>''')
for tag,k in [('brain4',4),('brain8',8)]:
    p('<h3>笛卡尔采样 · '+str(k)+'×</h3>')
    fixed(tag,16)
    pic('figures/'+tag,'IXI 第 02 号切片。上排为参考、初值和各方法输出，下排为绝对误差。颜色上限统一为 0.2。')
p('''<p>8 倍时固定 2.5 有两张图提前停机，其余八张均较各自峰值下跌超过 3 dB。MDPH 只通过了 6 个超过 2 的提案，放宽上限的 8 步增益约为 0.0003 dB。两档采样在 16 步时均由 HQS 取得最高平均 PSNR。</p>''')
pic('figures/brain8-trace','8 倍欠采样第 02 号。曲线对应一次 16 步运行。HQS 的退火日程单列在右图，避免把不同定义的残差混在一起。')
p('<h3>径向采样不能直接套用笛卡尔闭式解</h3><p>在第 02 号图上另用非均匀傅里叶近似和 8 步热启动 CG。每档仅一例。4 倍时 MDPH 在 12 次内未达到固定 1.6 的末值减 0.5 dB。</p>')
for t in ('radial4','radial8'):
    p('<b>'+t+'</b>')
    fixed(t,12)
sec(4,'稀疏角 CT 上，固定 1.6 更快')
p('''<p>从 LoDoPaB-CT 参考图模拟 30 与 60 视角平行束投影，加入标准差 0.003 的高斯噪声。每组 5 位不同患者，128×128，内层每次热启动 4 步 CG。30 视角时固定 1.6 平均 7 次达到容差 0.2 dB 的目标，MDPH 需要 12.4 次。60 视角分别为 5 和 11.8 次。此任务上保持固定 1.6 更合适。</p>''')
for t in ('clinical30','clinical60'):
    p('<h3>'+t[-2:]+' 个视角 · 16 次调用</h3>')
    fixed(t,16)
pic('figures/clinical30','LoDoPaB-CT 第 02 号。使用同一初值和去噪器，固定 2.5 的细节丢失在误差图上十分明显。')
pic('figures/clinical30-trace','同一张图的调用轨迹。松弛调度会影响到达稳定画质的时间。')
p('<h3>内层误差可以测量</h3><p>在 256 像素的独立双精度测试中，九种算子的伴随配对误差均小于 9.12 × 10⁻¹⁸。下表给出近端正规方程的相对残差。λ 较大时近似步存在不可忽略的偏差。重启列固定同一右端，再做一轮相同步数的 CG。</p>')
phys=json.loads((R/'physics_audit.json').read_text())['rows']
tbl('算子|内层|λ = 4|λ = 256|λ = 256 重启|伴随误差',[[r['task'],r['cg_steps'] or '闭式']+
        [f"{t['relative_residual']:.3g}" for t in r['normal_equations']]+
        [f"{r['normal_equations'][1]['relative_after_restart']:.3g}" if r['cg_steps'] else '—',f"{r['rel_adjoint']:.3g}"] for r in phys])
p('<aside>这是对真实影像施加模拟退化的研究实验。有限 λ 的近端只是在数据与迭代状态间做权衡。无论测量残差多小，都不能排除成像算子零空间中的虚假细节。这里没有病灶检出、真实低剂量采集或临床安全结论。</aside>')
sec(5,'运动去模糊最有希望，强基线仍有优势')
p('''<p>将 17 像素、30° 运动模糊施加到灰度照片，加入标准差 0.01 的高斯噪声。对三组预定预算测试，模型都为冻结 FFDNet，关闭中间图保存，一图一轮乱序。节时和 PSNR 差均以 16 次固定 1.6 为参照。区间为按图配对重采样 5,000 次得到的均值差百分位区间。双达标列数出 PSNR 与 SSIM 同时不低于参照的图片。</p>
<h3>Set12 · 10 张 256×256 照片</h3>''')
deploy('deployment')
p('<p>直接从 16 次改为 12 次，MDPH 的网络调用减少四分之一，墙钟时间减少 22.3%，平均 PSNR 下降 0.065 dB。HQS 乘子从主表的 1 增至 4，平均 PSNR 从 26.95 提高到 29.37 dB。因此小网格下超过 HQS 的结果不够稳健。AA5 在此表的 LPIPS 最低。</p>')
pic('figures/photo256','Set12 的 03.png 主实验，所有方法均用 16 次。图中 HQS 使用初始网格选出的乘子 1，上表另测了乘子 4。')
p('<h3>CBSD68 · 先做迁移，再换图复验</h3><p>第一批 20 张 128×128 图的参数来自 Set12。混合版用 12 次得到 27.515 dB，固定 1.6 用 16 次得到 27.421 dB。由此产生两个新问题。少到 11 次还能保持画质吗？若限制 α ≤ 2，又会损失多少？</p>')
detail('第一批 0002–0021 的 12 和 16 次完整结果')
fixed('transfer',12)
fixed('transfer',16)
p('</details><h3>第二批 0022–0041 · 11 次对 16 次</h3>')
deploy('confirm')
p('<p>混合版用 11 次，平均省时 28.9%，PSNR 差 −0.014 dB，SSIM 上升 0.0010，14 张图双达标。与同预算上限 2 的混合版比，放宽上限使平均 PSNR 增加 0.046 dB。此组没有发生回退，无法把这一差距归因于熔断。</p><h3>第三批 0042–0067 · 12 次对 16 次</h3>')
deploy('final_split')
p('<p>第三批在第二批完成后将预算改回 12 次，增加同预算的固定 1.6 Anderson 对照。两批使用不同的图片，不能用跨批差值估计多一步的收益。两组均保留，以免事后只报告最好的结果。</p>')
p('<h3>去噪器换成 DRUNet、DnCNN 和扩散模型</h3><p>在 128×128 的一张 Set12 图片上，用 DRUNet 做高斯去模糊。16 次时 AA5 达到 27.574 dB，MDPH 为 27.512 dB。40 像素长程试验和 DnCNN 两张照片的结果在最后一节逐档提供。</p>')
fixed('natural',16)
pic('figures/natural','DRUNet · 16 次调用。每个算法在第 02 号照片上使用同一网络。')
p('<p>扩散先验用 DDPM 的噪声预测生成一次干净图像估计。CIFAR-10 权重用于 32 像素长程实验。另用原生 256×256 的 CelebA-HQ EMA 权重做五步高斯去模糊，灰度复制到三个通道。这一例没有调参，训练域也与待复原图像不同。</p>')
dd=json.loads((R/'diffusion256.json').read_text())
tbl('256 像素扩散先验|NFE|PSNR|SSIM|LPIPS|总秒数',[[labels[r['method']],r['nfe'],num(r['psnr']),num(r['ssim'],4),num(r['lpips'],4),num(r['elapsed_ms']/1e3,2)] for r in dd['trials']])
pic('figures/ddpm256','相同五次网络调用，HQS 的三项指标均领先。计时为单次顺序执行，无法据此估计长期吞吐。')
p('<h3>训练时加入谱约束有多大影响？</h3><p>采用 Ryu 等人的四层 SimpleCNN 普通与 RealSN 配对检查点，两张照片、同一求解规则。普通模型在 8 次时较好，50 次时落后。不同架构的比较不能隔离谱归一化的效果。</p>')
tbl('先验|算法|NFE|PSNR|SSIM|LPIPS',[[r['prior'],labels[r['method']],r['k'],num(r['psnr']),num(r['ssim'],4),num(r['lpips'],4)] for r in S['fixed'] if r['tag'].startswith('sn-') and r['k'] in (8,50)])
pic('figures/sr2','2× 超分，64 像素，50 次。此处是低分辨率筛查，两张图片不足以估计真实设备上的节省比例。')
sec(6,'究竟是混合、超松弛，还是回退起作用？')
p('''<p>最后 26 张图上，混合版将 16 次固定 1.6 的 733 ms 降至 12 次的 556 ms，平均 PSNR 高 0.030 dB。差值区间跨零，不能据此声称普遍提高了画质。与同为 12 次的固定 1.6 Anderson 比，平均高 0.037 dB。只把混合版的上限从 2 放到 2.8，平均多 0.020 dB。这个增量虽小，两批复验中方向一致。</p>''')
pic('figures/holdout','每根柱对应一张图。平均值附近的波动不代表每一张图都能保住原有画质。两幅图的纵轴独立。')
tbl('比较对象|批次|PSNR 胜出|ΔdB|配对 95% 区间|ΔSSIM|ΔLPIPS|Δms',
    [[labels[r['baseline']],r['split'],r['wins_db']+'/'+r['n'],num(r['db']),num(r['lo'])+' ～ '+num(r['hi']),
      num(r['ssim'],4),num(r['lpips'],4),num(r['delta_ms'],1)] for r in csvrows('hybrid')])
p('<p>上表均为混合版减比较对象。AA5 的标准混合因子是 1。AA5 固定 1.6 另作同预算比较。相同先验下，16 次 HQS 仍比 12 次混合版高 0.441 dB，16 次 AA5 高 0.045 dB。对成本敏感且有固定推理上限的任务可以试用混合版。</p>')
p('<h3>过大的固定松弛会怎样</h3>')
pic('figures/motion10-trace','64 像素运动模糊。固定 2.5 的残差增长且画质崩落。α 子图展示候选步，最末提案未被下一次调用验证。')
pic('figures/srstress-trace','2× 超分，观测噪声 0.04。残差图中的 × 表示实际付费后被拒绝的试探。')
p('<p>主矩阵把无法恢复的非有限值、残差超过初始基准 100 倍列为异常停机。另列到达预算却从峰值跌去超过 3 dB 的病例。不同方法覆盖不同计划，轨迹有重复图像。这里展示工程日志量，不能当作总体风险率。</p>')
totals=[]
for m in ORDER:
    rs=[r for r in S['stability'] if r['method']==m]
    total={k:sum(r[k] for r in rs) for k in ('n','failed','drop3','calls','validated_over2','rollbacks')}
    totals.append([labels[m],total['n'],total['calls'],total['failed'],per(100*total['failed']/total['n']),
                   total['drop3'],total['rollbacks'],total['validated_over2']])
tbl('方法|轨迹|调用|异常停机|停机率|另跌超 3 dB|回退|通过的 α>2 步',totals)
p('''<p>固定 2.5 在 71 条中有 8 条异常停机，另有 40 条画质崩落。相同的 71 个条件在 MDPH 与固定 1.6 下均未出现这两类异常。关闭回退的 42 条轨迹也无异常停机。高噪声 SR 的 2 条轨迹各触发一次回退，50 步均值比关闭回退高约 0.056 dB。没有证据表明仅靠回退消除了所有失败。</p>
<h3>不保存快照，重复五轮</h3><p>同一张 96 像素运动模糊照片，15 次调用，每轮改变执行顺序。更新包含状态构造和备份，不含公共的残差范数计算。比例使用累计更新时间除以累计网络时间。RSS 为同一进程运行后采样，不能当作各方法的峰值增量。</p>''')
tbl('方法|PSNR|中位总时 ms|每次网络 ms|每次更新 ms|更新 / 网络|RSS MiB',[[labels[r['method']],num(r['psnr']),num(r['median_ms'],1),num(r['avg_net_ms']),num(r['avg_update_ms']),per(r['update_pct']),num(r['rss_after_mib'],1)] for r in S['timing']])
p('''<p>MDPH 更新约占网络时间的 0.60%，融合版约 2.02%。64 像素的 motion10 中，MDPH 达到 1.05%，因此不能把 1% 预算当作跨平台保证。单精度 256² 图每张 0.25 MiB，MDPH 主要附加历史和备份至多四张。AA3 与 AA5 的主要历史分别为六张、十张，另有当前图和 Gram 计算临时空间。保留每步输出会另增内存。</p>''')
sec(7,'本地运行和核验')
p('''<p>项目根目录执行以下命令。首次联网下载预训练权重和指定样本，后续复用缓存。无权重时可以先选双边滤波。网页只监听本机，支持上传实测模糊图、复数 k 空间或参考图，查看三组重建并下载数值输出。</p>
<pre>python -m pip install ".[app,bench,diffusion,test]"
python -m benchmarks.data --cache .cache --families mri ct
mdph-recon web --cache .cache</pre>''')
pic('docs/app-ixi-preview','浏览器实测。IXI 开发切片用于界面演示，默认参数与正式表格分开。')
p('''<p>Windows 可双击 tools/launch.cmd。macOS 或 Linux 运行 sh tools/launch.sh。完整命令、实测输入格式和示例见 docs/app.md。相同算法内核同时供 Python、命令行和页面调用。</p>
<pre>python tools/check_package.py
python -m pytest -q
python -m benchmarks.suite --preset quick --out quick
python -m benchmarks.suite --preset cpu --out repeat
python -m benchmarks.suite --preset gpu --out gpu --dry-run</pre>
<p>去掉最后的 --dry-run 才会正式运行 CUDA 测试。此包提供真实 CPU 记录，GPU 仅检查命令生成。Codespaces 实例未连通并已关停。没有对 GPU 吞吐或费用的测量。</p>''')
sec(8,'验收结论与完整结果')
p('''<p><strong>最值得继续评估的是预算受限的运动去模糊。</strong> 在最后一批 CBSD68 图像上，12 次混合版比 16 次固定 1.6 少 25% 调用，平均省时 24.1%，17/26 张图同时保住 PSNR 与 SSIM。对画质优先的任务，保留调优 HQS 和 AA5。对稀疏角 CT，固定 1.6 应继续作为默认比较对象。</p>
<aside>25%–50% 的通用等画质省时目标尚未证实。零异常停机仅描述指定试验。真实影像、模拟观测、CPU 推理这三个条件必须一起说明。项目不提供无条件收敛、医学无伪影或临床安全保证。</aside>
<h3>核对计数</h3>''')
tbl('实验|原始行|调用|已验证超 2|回退|异常停机',[[n,r['rows'],r['calls'],r.get('validated_over2',0),r.get('rejected',0),r.get('diverged',0)+r.get('nonfinite',0)] for n,r in audit.items()])
p('''<p>主实验按计划核查每一条件及预算。校验计数不含预热、独立网络探针、主计划选参和作废轨迹。初版混合算法在第 10 次后停止更新残差窗口，回放发现三处决策偏差。修正后重跑涉及的 12 条混合轨迹，原始旧行另存 superseded.jsonl，不进入汇总。</p>
<h3>分任务查表</h3><p>展开任意任务查看所有预算与有效分母、异常和回退、两档首次达标时间。HQS 带 * 代表长退火日程的前缀。横向滑动可读全列。原始记录与矢量图见压缩包内 results 和 figures。</p>''')
for tag in sorted({r['tag'] for r in S['fixed']}):
    rr=next(r for r in S['fixed'] if r['tag']==tag)
    detail(f"{tag}　·　{rr['task']}　/　{rr['prior']}　/　{rr['size']} px　/　噪声 {rr['noise']}")
    fixed(tag)
    stab([r for r in S['stability'] if r['tag']==tag])
    targets([r for r in S['targets'] if r['tag']==tag])
    p('</details>')
detail('独立预算对照 · 同预算及提前结束的配对差值')
tbl('任务|参照|MDPH / 参照 NFE|有效|ΔPSNR|95% 区间|ΔSSIM|ΔLPIPS|双达标|节时',
    [[r['tag'],labels[r['baseline']],r['mdph_nfe']+' / '+r['base_nfe'],r['ok']+'/'+r['n'],num(r['psnr']),
     num(r['lo'])+' ～ '+num(r['hi']) if r['lo'] else '—',num(r['ssim'],4),num(r['lpips'],4),r['both_ge'],per(r['ms_saved_pct'])] for r in P])
p('</details></section><footer><b>数据、方法与许可</b><br>IXI Project · EPSRC GR/S21533/02 · <a href="https://brain-development.org/ixi-dataset/">IXI</a>，切片、缩放和重建改编图按 <a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA 3.0</a> 提供。Leuschner 等，<a href="https://doi.org/10.5281/zenodo.3384092">LoDoPaB-CT</a>，重采样和投影图按 <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a> 提供。照片来自 <a href="https://github.com/cszn/KAIR/tree/master/testsets/set12">KAIR Set12</a> 与 <a href="https://github.com/clausmichele/CBSD68-dataset">CBSD68</a>。各自权利归原权利人。<br>模型与评估可参照 <a href="https://github.com/cszn/DPIR">DPIR</a>、<a href="https://proceedings.mlr.press/v97/ryu19a.html">RealSN</a>、<a href="https://github.com/yuanzhi-zhu/DiffPIR">DiffPIR</a> 和 <a href="https://github.com/richzhang/PerceptualSimilarity">LPIPS</a>。所有报告图片内嵌，阅读不需要联网。原始权重与数据库按需下载。</footer></main></body></html>')
Path('MDPH-PnP.html').write_text('\n'.join(out),encoding='utf8')
