# 原独立使用试验的接续复现

本阶段由 /root/a_connection_continue 执行。先读 AGENTS、READER_ENTRY、CONTEXT、01 主文、READING_REVIEW、四操作、READING_CONTRACT、EXPERIMENT、RESUMPTION_AND_PUBLICATION、README_TOOLS、tool_user 查询锁及运行代码。开始阅读前未计时，首个系统时间记录 2026-12-12 16:23:08 UTC。问题来源、首读与第一次工具操作均属 /root/a_remaining_and_tool_user，本次看到已锁问题和已有判断后接续。原结果不改。全库程序建索引，模型只打开 --mask future 核验通过的结果。对照同一冻结库中按整串哈希划出的旧批与模拟新增，非外部新到达。

实际从本研究目录执行下列命令。重演时需可取到 git 旧对象 3924c6236cb81e674ad3ebf30db026818dfa99f0，使用空白 W，另给空白日志目录（或在副本中移走 logs/connection_continue 再建空目录），不覆盖保存结果。实际安装时标准输出与错误写入 W/install.log。

    W=../../../../a-search-continue
    mkdir -p "$W" outputs/connection_continue logs/connection_continue
    python -m venv --system-site-packages "$W/v"
    "$W/v/bin/python" -m pip install --disable-pip-version-check --only-binary=:all: recordlinkage==0.16 pytest==8.4.2 jellyfish==1.2.1 --report "$W/install.json" > "$W/install.log" 2>&1
    PYTHONDONTWRITEBYTECODE=1 "$W/v/bin/python" outputs/connection_continue/replay.py "$W" replay > "$W/replay.log"

后续参数按 logs/connection_continue/argv.jsonl，将第一项定位到本目录脚本。replay.py 保留旧源码真实 SHA，并复用旧使用者工具中的全库遮罩包装保护。每条命中核来源、串归属、原文 SHA、切片、遮罩，另对全部串的正文与评论 ID/SHA 对账，三个问题原始证句也核对。6 份文件、30 个问题×批次×通道组合，重放与旧版保存结果相同（排除计时及缓存复用字段），旧批局部遮罩漏 2 的问题重现，实际返回未泄漏。只算检索重现，不能由缓存下载推知已完成阅读。全量索引统计参与排序，旧批资料先后并非现实日期。
