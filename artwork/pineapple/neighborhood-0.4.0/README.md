# 0.4.0 美术生产交接

本目录是游戏内实际使用的生成原图、矩形裁片、锚点及可复现编目脚本。应用直接使用仓库中的 integrations/pineapple-neighborhood/assets，正常安装构建无需重新生成美术。

需要从原图重建时，先在本目录用Node24运行`pnpm install --frozen-lockfile`、`pnpm build`。返回仓库根目录运行`python scripts/pineapple-art-merge.py`，它合并两个原子清单，校验正式输入，复制PNG并清除旧运行图集。角色generated目录只是忽略的临时输出，不重复提交；真实生产PNG在运行资源目录。

角色和场景各自README说明原图、朝向、米制尺寸、接触时刻、前后层和复核。94张图由image_gen绘制，未取得底层模型名称/版本，不能确认Sunbrust 2.6。此处脚本只做矩形索引、无损格式整理和锚点编排，不用程序画角色或把它压成小图/少色调色板。
