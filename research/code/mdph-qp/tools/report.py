"""Render the edited Markdown chapters with Pandoc 3 and browser-native MathML."""
from pathlib import Path
import json, re, subprocess

root=Path(__file__).resolve().parents[1]
docs=root/'docs'
parts=['00_decision','01_theory','02_factor','03_engine','04_architecture',
       '05_benchmarks','06_release','07_nonconvex','08_flow',
       'portfolio_data','external','cvxpy','native']
titles=['工程决策与证据','距离剖面与可证上界','因子与宽行消元','分裂引擎与控制器','架构、接口与风险','商业基准协议','工程质量与发布','不定风险模型','网络流消融',
        '调仓模型与因子实验','四个原生对照','CVXPY 接入','C++20 控制核']
links=''.join(f'<a href="#part-{i}"><small>{i:02}</small>{name}</a>' for i,name in enumerate(titles))
sections=[]
for i,stem in enumerate(parts):
    path=docs/(stem+'.md')
    content=path.read_text()
    result=subprocess.run(['pandoc','-f','markdown+tex_math_dollars+pipe_tables',
                           '-t','html5','--mathml','--no-highlight','--wrap=none','--id-prefix',f'part{i}-'],
                          input=content,text=True,check=True,capture_output=True)
    if result.stderr:
        raise ValueError(result.stderr)
    body=result.stdout.replace('href="../','href="')
    for j,name in enumerate(parts):
        body=body.replace(f'href="{name}.md"',f'href="#part-{j}"')
    body=re.sub(r'<table[^>]*>', '<div class="scroller"><table>', body).replace('</table>', '</table></div>')
    body=re.sub(r'(<math display="inline".*?</math>)', r'<span class="eq">\1</span>', body, flags=re.S)
    body=re.sub(r'<colgroup>.*?</colgroup>','',body,flags=re.S)
    body=re.sub(r'<h1(.*?)>0[5-8]　',r'<h1\1>',body)
    if i==0:
        digest=json.loads((root/'results/summary.json').read_text())['path']
        chart='<figure><h3>250 日滚动总用时<span>秒 · 同参数 · 越短越好</span></h3><div class="legend"><b>宽行 cert</b><b>宽行固定</b><b>OSQP</b></div>'
        for n,data in digest.items():
            chart+=f'<div class="item"><strong>{int(n):,} 资产</strong><div>'
            for v in ('border-cert','border-fixed','osqp'):
                t=data[v]['total_recorded_s']
                chart+=f'<div class="row"><i style="width:{100*t/20:.3f}%"></i>{t:.2f}</div>'
            chart+='</div></div>'
        chart+='<figcaption>同一组合路径与数值外检。3 种配置各 1,250 次求解。含首日构建，未含事后限额复查。</figcaption></figure>'
        body=body.replace('<h2 ',chart+'<h2 ',1)
    sections.append(f'<section id="part-{i}"><div class="tag">MDPH-QP &nbsp; / &nbsp; {i:02}</div>{body}</section>')
style="""
*{box-sizing:border-box}html{scroll-padding:20px}body{margin:0;color:#182d37;background:#f3f5f5;font:16px/1.78 "Noto Sans CJK SC","Microsoft YaHei",sans-serif}a{color:#057469;text-underline-offset:4px;overflow-wrap:anywhere}
nav{position:fixed;top:0;left:0;width:248px;height:100vh;padding:38px 18px;overflow:auto;background:#102c3a;color:#edf7f5}
nav a{display:block;padding:8px;border-radius:6px;color:#cfdee5;text-decoration:none;font-size:14px}nav a:hover,nav a.active{color:white;background:#1c4854}nav small{font:12px monospace;color:#79cdbb;margin-right:11px}
nav strong{font:700 23px/1.4 Arial;letter-spacing:1.2px;display:block;padding:0 8px}nav p{margin:4px 8px 26px;color:#9cb3be;font-size:12px}
main{max-width:1230px;margin-left:248px;padding:34px clamp(20px,5vw,76px)}
header{padding:30px 0}header span,.tag{letter-spacing:.16em;font:600 12px monospace;color:#137768}
header h1{font-size:clamp(28px,3.3vw,45px);line-height:1.25;margin:12px 0 16px}header p{font-size:17px;max-width:50em;color:#40545e}
section{background:white;border-radius:12px;margin:0 0 24px;border:1px solid #dde6e5;padding:clamp(18px,3.8vw,55px);overflow-wrap:anywhere}
h1,h2,h3{line-height:1.45;color:#112e3b}section h1{font-size:29px;margin:9px 0 24px}h2{margin:40px 0 16px;font-size:22px;border-top:1px solid #d6e0e1;padding-top:28px}h3{font-size:18px;margin-top:30px}p{margin:12px 0}li{margin:8px 0}
pre,code{font-family:Consolas,monospace;font-size:.9em}code{color:#116157;background:#edf6f3;padding:2px 4px;border-radius:4px}pre{overflow-x:auto;padding:20px;background:#112f3d;border-radius:8px}pre code{color:#ecf4f5;background:transparent;padding:0}
math{font-family:"STIX Two Math","Cambria Math","Latin Modern Math",math;font-size:1.03em}math[display=block]{overflow:auto;padding:12px 0;max-width:100%}
.scroller{overflow:auto;margin:18px 0}table{border-collapse:collapse;width:100%;font-size:14px;line-height:1.6;font-variant-numeric:tabular-nums}td,th{padding:11px 10px;border-bottom:1px solid #dfebe9;vertical-align:top;min-width:75px}th{background:#e6f3ef;text-align:left;color:#175950}tr:nth-child(even){background:#f6f9fa}td:first-child{min-width:112px}
figure{background:#f2f7f7;padding:24px;margin:30px 0 15px;border-radius:10px}figure h3{margin:0 0 12px}figure h3 span{display:block;font-size:13px;font-weight:400;margin-top:4px;color:#54707a}.legend{display:flex;gap:16px;font-size:13px;flex-wrap:wrap}.legend b:before{content:'';display:inline-block;width:9px;height:9px;margin-right:6px;background:#146958}
.legend b:nth-child(2):before,.row:nth-child(2) i{background:#65829c}.legend b:nth-child(3):before,.row:nth-child(3) i{background:#cc7439}.item{display:grid;grid-template-columns:100px 1fr;padding:12px 48px 12px 0;align-items:center;border-bottom:1px solid #d9e5e7}.item strong,figcaption{font-size:13px}figcaption{color:#4e636a;margin-top:12px}.row{display:flex;gap:8px;align-items:center;font:12px/1.4 monospace}.row i{height:10px;background:#146958;flex-shrink:0}
@media(max-width:900px){.eq{display:inline-block;vertical-align:middle;max-width:100%;overflow-x:auto}section{overflow-x:auto}nav{position:static;width:auto;height:auto;padding:18px}nav a{display:inline-block;font-size:12px}nav p{margin-bottom:8px}main{margin:0;padding:10px}header{padding:18px 10px}.item{grid-template-columns:76px 1fr}figure{padding:12px}body{font-size:15px}}
@media print{nav{display:none}main{margin:0;padding:0}section{break-before:page;padding:0;border:0}figure,table,pre{break-inside:avoid}body{font-size:10pt;background:white}}
"""
header="""<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>MDPH-QP · 大规模二次规划求解器</title><style>"""+style+"""</style>
<nav><strong>MDPH-QP</strong><p>架构与数值验证 · 0.1.0.dev0</p>"""+links+"""<a href="README.md">安装与复现 ↗</a></nav>
<main><header><span>NUMERICAL OPTIMIZATION &nbsp; / &nbsp; DESIGN REVIEW</span>
<h1>大规模二次规划求解器</h1><p>把距离剖面用于调仓，能减少多少次线性求解？独立考察步长、罚参数、矩阵结构和原始业务限额。</p></header>"""
script="""</main><script>
const links = [...document.querySelectorAll('nav a[href^="#"]')];
function update(){let index=0;document.querySelectorAll('section').forEach((s,i)=>{if(s.getBoundingClientRect().top<160)index=i});links.forEach((l,i)=>l.classList.toggle('active',i===index))}
update();window.addEventListener('scroll',update,{passive:true});
</script></html>"""
(root/'MDPH-QP.html').write_text('\n'.join(x.rstrip() for x in (header+''.join(sections)+script).splitlines())+'\n')
