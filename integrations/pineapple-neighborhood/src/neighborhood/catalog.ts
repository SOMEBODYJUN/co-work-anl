// Project the two 8.0 books onto the ground plane, in local metres.
// Stable action IDs are the join key for the art export and the interaction tests.
export type Scene = "W001" | "W002" | "W004" | "W005" | "S6-001";
export const names: Record<Scene,string> = {
  W001: "小屋", W002: "信箱门厅", W004: "楼后连廊", W005: "银杏小径", "S6-001": "转角皮球院",
};
export type Source = { id: string; title: string; x: number; y: number; verbs: string[]; actionIds: string[] };
const entry = (id: string, title: string, x: number, y: number, actions:string):Source => {
  const verbs = actions.split(" ");
  const key = id.replace(/^(OBJ7|SLOT7)\.S6-/, "S6-");
  return {id,title,x,y,verbs,actionIds:verbs.map(v=>"ACT8."+key+"."+v)};
};
export const sources: Record<Scene,Source[]> = {
  "W001": [
    entry("OBJ7.W001.front", "住户门", 2, 0, "inspect open_close traverse"),
    entry("OBJ7.W001.side", "后廊门组", 0, 3, "inspect open_close traverse"),
    entry("OBJ7.W001.mat", "擦脚毯", 1.8, 1.4, "inspect care pick_place"),
    entry("OBJ7.W001.hook", "常用绳钩", 3.1, 0.2, "inspect tether store_take"),
    entry("OBJ7.W001.closet", "雨具墙柜", 5, 0.6, "inspect store_take open_close equip"),
    entry("OBJ7.W001.shelf", "书架与散步簿", 7.4, 3, "inspect store_take read_evidence"),
    entry("OBJ7.W001.window", "推窗和窗台", 4, 6.35, "inspect observe open_close"),
    entry("OBJ7.W001.sofa", "布沙发", 6.2, 4.45, "inspect sit_rest push_pull"),
    entry("OBJ7.W001.nest", "常设睡窝", 1.2, 5.02, "inspect sit_rest push_pull pick_place"),
    entry("OBJ7.W001.bowl", "P33白釉双碗", 2.9, 5.44, "inspect care water_use pick_place"),
    entry("OBJ7.W001.light", "窝灯", 0.4, 4.93, "inspect operate"),
    entry("SLOT7.W001.hook_item", "绳实位", 3.1, 0.2, "inspect tether"),
    entry("SLOT7.W001.entry", "湿物沥架", 4, 0.64, "inspect pick_place"),
  ],
  "W002": [
    entry("OBJ7.W002.store_01", "铜信箱", 4.5, 7, "inspect store_take open_close"),
    entry("OBJ7.W002.movable_02", "活动透明片", 4.5, 7.66, "inspect push_pull"),
    entry("OBJ7.W002.door_03", "慢门", 18.5, 7, "inspect open_close traverse"),
    entry("SLOT7.W002.focus", "送笺邻人", 25.5, 8.4, "inspect talk"),
    entry("SLOT7.W002.linked_01", "受托便笺", 32.5, 7, "inspect pick_place"),
  ],
  "W004": [
    entry("OBJ7.W004.movable_01", "活动花箱", 4.5, 7, "inspect push_pull"),
    entry("OBJ7.W004.optics_02", "砖鱼", 11.5, 8.4, "inspect observe"),
    entry("OBJ7.W004.rest_03", "长凳", 18.5, 7, "inspect sit_rest"),
    entry("SLOT7.W004.focus", "公用车", 25.5, 8.4, "inspect push_pull"),
  ],
  "W005": [
    entry("OBJ7.W005.signal_01", "爪印", 4.5, 7, "inspect read_evidence"),
    entry("OBJ7.W005.rest_02", "银杏长椅", 11.5, 8.4, "inspect sit_rest"),
    entry("OBJ7.W005.contest_03", "草边空场", 18.5, 7, "inspect contest"),
    entry("SLOT7.W005.focus", "途经街猫", 25.5, 8.4, "inspect ecology"),
  ],
  "S6-001": [
    entry("OBJ7.S6-001.door", "街侧院门", 3, 0, "inspect open_close traverse"),
    entry("OBJ7.S6-001.iron", "回摆铁门与底销", 9, 11, "inspect push_pull open_close hazard"),
    entry("OBJ7.S6-001.angle", "两面夹角墙", 0, 16, "inspect practice read_evidence"),
    entry("OBJ7.S6-001.arch", "半墙与小拱", 10, 14, "inspect practice"),
    entry("OBJ7.S6-001.net", "背网取球兜", 13.5, 15, "inspect store_take push_pull"),
    entry("OBJ7.S6-001.crate", "带盖球箱", 5, 2, "inspect store_take open_close pick_place push_pull"),
    entry("OBJ7.S6-001.airlock", "缓滚双门", 18, 0, "inspect open_close traverse"),
    entry("OBJ7.S6-001.soft", "低弹软边", 21, 10, "inspect practice care"),
    entry("OBJ7.S6-001.rest", "隔离等候凳", 15, 4, "inspect sit_rest care"),
    entry("OBJ7.S6-001.chalk", "粉笔搁槽", 2, 12, "inspect read_evidence pick_place"),
    entry("SLOT7.S6-001.ball", "硬球", 6, 7, "inspect practice"),
    entry("SLOT7.S6-001.foam", "软球", 19, 9, "inspect practice"),
  ],
};
