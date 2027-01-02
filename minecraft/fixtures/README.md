# 可恢复的菠萝测试场

`boluo-lab.zip` 是正常保存退出后生成的平坦世界开发夹具，伴随 JSON 固定 SHA-256。仅含世界数据，不含游戏本体、模组、材质、音频、启动器或账号。它保留本轮实际搭建的木屋、床碗和 DTN 菠萝，供后续云端开发复查；不是最终生存地图或用户可直接导入的整合包。

空白工作站中：

```bash
python workstation.py bootstrap
python workstation.py build
python workstation.py demo
python workstation.py restore-world minecraft/fixtures/boluo-lab.zip "Boluo Lab"
python workstation.py play
```

`demo` 补齐旧技术场景所用的 MIT examplemod、配置与资源包。恢复只接受新目录名，原示例和任何既有存档都会保留。在世界列表按第二行目录名 `Boluo Lab` 识别新副本；存档显示名称仍是原技术场景的名称。目录已存在时不要再恢复，直接接续。

菠萝属于开发身份 Dev，保留绑定、床归属和物品以便回归。真实微软账号玩家不能把它直接当成自己的宠物：正式用户包会在首次领养时绑定实际玩家，不能复制测试玩家资料。旧原版狼仅是技术对照，标签 `probe_pet`；菠萝实体为 `doggytalents:dog`，标签 `pineapple_companion`。

- 菠萝及修正版木屋：44,-60,29 附近；屋内床 44,-60,31，食盆 42,-60,29。
- 独立软窝 40,-60,29，独立食盆 38,-60,29。
- 第一次调试木屋仍保留在 30,-60,30 附近，其食盆含水问题已就地清理；重新放出的修正版在东侧。
- 旧小屋和 6 苹果抽屉、世界标记保留。正常退出再 backup；恢复到新目录，禁止覆盖本人实际游玩进度。

完整归档 CRC 已通过，36 个文件恢复到独立状态后与归档逐字节一致。`smoke --world` 专用于只有原技术世界的隔离状态；存在两个世界时它会拒绝自动选取，这时用 play 手动选本副本。
