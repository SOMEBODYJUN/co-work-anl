# 可搬迁研究包

build_production_package.py按运行依赖白名单打包现行A/B技能、工具和指定数据库，并从实时base发现未完成目录。原文与已提交知识直接保留在原数据库内；当前未完成研究只带实际输入、稿件和交付，不带旧packet、过去工作目录、审计、测试或重复备份。可用--quant加入已完成且能独立复算的量化目录。

```sh
python research/A_rolling/delivery/build_production_package.py --out /输出目录/Research_Run.zip \
  --database /已核对的数据库 --quant /已复核的量化包目录
```

--name指定解压根目录。PACKAGE_MANIFEST保存来源提交、实时进度及文件哈希，START_HERE提供开工入口。构建与验证在隔离位置完成，产物哈希和复算记录留在evaluation中。旧日期命名交付的验证脚本与记录保留为历史，不作为现行包的固定文件数或轮号要求。
