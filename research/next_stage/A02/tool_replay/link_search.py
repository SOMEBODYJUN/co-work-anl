"""Check possible continuations of an explicitly reused PPT in XH-60BE24E2E8."""
from pathlib import Path
import sys
import guided
guided.QUERIES = ['国科叉 博主','国科叉 计算所 面试','Brain4AI','幻觉 项目 数学','数学问题 幻觉','国科叉 ppt','数模 面试 建模论文','建模 论文 我承担']
guided.WINDOW=8
guided.run(Path(sys.argv[1]),Path(sys.argv[3]).resolve(),Path(sys.argv[2]))
