// Node 24. The optional second pass checks the exact project produced by prepare.py.
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFileSync, readdirSync } from "node:fs";
import { registerHooks } from "node:module";
import { resolve, join } from "node:path";
import { test } from "node:test";
import { fileURLToPath, pathToFileURL } from "node:url";
import { names, sources } from "../integrations/pineapple-neighborhood/src/neighborhood/catalog.ts";

const root = fileURLToPath(new URL("../", import.meta.url));
const input = join(root, "integrations/pineapple-neighborhood");
const json = path => JSON.parse(readFileSync(path, "utf8"));
const hash = path => createHash("sha256").update(readFileSync(path)).digest("hex");
const art = json(join(root, "docs/pineapple-city/art-phase-2-9/manifest.json"));
const scenes = ["W001", "W002", "W004", "W005", "S6-001"];

test("The playable catalog exactly matches approved target IDs, verbs and action IDs", () => {
  assert.deepEqual(Object.keys(names), scenes);
  assert.deepEqual(Object.keys(sources), scenes);
  const items = new Map(art.items.map(row => [row.id, row]));
  assert.equal(items.size, 44);
  const found = new Set(), actions = new Set();
  for (const scene of scenes) {
    const spec = art.scenes.find(x => x.id === scene);
    assert.equal(names[scene], spec.label);
    assert.equal(sources[scene].length, spec.interactive);
    assert.equal(sources[scene].flatMap(t => t.actionIds).length, spec.actions);
    for (const row of sources[scene]) {
      assert.ok(!found.has(row.id), row.id);
      found.add(row.id);
      const expected = items.get(row.id);
      assert.equal(expected.scene, scene);
      assert.equal(row.title, expected.label);
      assert.ok(expected.actionIds.length > 0, "Decoration made interactive: " + row.id);
      assert.deepEqual(row.verbs, expected.capabilities, row.id);
      assert.deepEqual(row.actionIds, expected.actionIds, row.id);
      for (const action of row.actionIds) actions.add(action);
    }
  }
  assert.deepEqual(found, new Set(art.items.filter(t => t.actionIds.length).map(t => t.id)));
  assert.equal(found.size, 38);
  assert.equal(actions.size, 103);
});

test("Each published sheet matches its atlas digest, dimensions and frame count", () => {
  const atlas = json(join(input, "assets/atlas.json"));
  assert.equal(atlas.version, 2);
  assert.equal(atlas.build.partial, false, "Development art must not ship");
  assert.deepEqual(atlas.build.legacyFrames, [], "Legacy crops must not replace new source art");
  for (const {id} of art.items) assert.ok(atlas.frames[id], "Missing scene item " + id);
  assert.equal(art.characterKit.length, 20);
  for (const {itemId} of art.characterKit) {
    if (itemId) assert.ok(atlas.frames[itemId], "Missing kit item " + itemId);
  }
  const files = readdirSync(join(input, "assets")).filter(f => f.endsWith(".png"));
  assert.deepEqual(new Set(Object.keys(atlas.sheets)), new Set(files));
  const frames = Object.values(atlas.frames);
  const backgrounds = new Set();
  const plates = [...scenes, "contest"];
  assert.deepEqual(new Set(Object.keys(atlas.scenes)), new Set(plates));
  for (const scene of plates) {
    assert.ok(atlas.scenes[scene].some(plate => plate.layer === "background"), scene);
    for (const plate of atlas.scenes[scene]) {
      const {file, sourceRect, worldBounds} = plate;
      const sheet = atlas.sheets[file];
      assert.ok(sheet, file);
      const [l, b, r, t] = worldBounds;
      assert.ok([l,b,r,t].every(Number.isFinite) && r > l && t > b, scene);
      if (sourceRect) {
        const [x, y, w, h] = sourceRect;
        assert.ok(sourceRect.every(Number.isInteger));
        assert.ok(x >= 0 && y >= 0 && w > 0 && h > 0 && x+w <= sheet.width && y+h <= sheet.height, file);
      }
      backgrounds.add(file);
    }
  }
  for (const [name, sheet] of Object.entries(atlas.sheets)) {
    const path = join(input, "assets", name);
    const bytes = readFileSync(path);
    assert.equal(hash(path), sheet.sha256, name);
    assert.deepEqual([bytes.readUInt32BE(16), bytes.readUInt32BE(20)], [sheet.width, sheet.height], name);
    const refs = frames.filter(f => f.file === name);
    assert.equal(refs.length, sheet.count, name);
    assert.ok(refs.length > 0 || backgrounds.has(name), "Unused sheet " + name);
    for (const {x, y, w, h, ax, ay, worldScale} of refs) {
      assert.ok(Number.isFinite(worldScale) && worldScale > 0 && worldScale <= .1, "Invalid physical scale in " + name);
      assert.ok([x, y, w, h, ax, ay].every(Number.isInteger));
      assert.ok(x >= 0 && y >= 0 && w > 0 && h > 0 && x+w <= sheet.width && y+h <= sheet.height, name);
    }
  }
  for (const [key, clip] of Object.entries(atlas.clips)) {
    assert.ok(clip.frames.length && clip.frames.length === clip.ms.length, key);
    assert.ok(clip.frames.every(id => Object.hasOwn(atlas.frames, id)), key);
    assert.ok(clip.ms.every(duration => Number.isInteger(duration) && duration > 0), key);
  }
  for (const [key, {contactMs}] of Object.entries(atlas.contacts)) {
    const clip = atlas.clips[key];
    assert.ok(clip && contactMs >= 0 && contactMs < clip.ms.reduce((a,b) => a+b), key);
  }
  for (const [actor, anchor] of [["dog","ring"],["owner","hand"]]) {
    const headings = new Set();
    for (const dir of ["N","NE","E","SE","S","SW","W","NW"]) {
      const key = actor + ".walk." + dir;
      const walk = atlas.clips[key];
      assert.ok(walk.loop && new Set(walk.frames).size > 1, key);
      const outfits = actor === "owner" ? ["home", "P01", "P05"] : ["P19", "P24"];
      const idle = atlas.clips[actor + ".idle." + dir];
      for (const id of [...idle.frames, ...walk.frames]) {
        for (const suit of outfits) {
          const frame = atlas.frames[id + "." + suit];
          assert.ok(frame && frame.file !== atlas.frames[id].file, "Missing outfit " + id + "." + suit);
        }
      }
      for (const id of walk.frames) {
        const f = atlas.frames[id];
        const [x,y] = f[anchor];
        assert.ok(x >= 0 && y >= 0 && x <= f.w && y <= f.h, id);
      }
      const f = atlas.frames[idle.frames[0]];
      headings.add([f.file, f.x, f.y, f.w, f.h].join("/"));
    }
    assert.equal(headings.size, 8, actor + " directional source crops");
  }
});

test("Windows updater is readable by PowerShell 5.1 and the ASCII launcher pins one script", () => {
  const launcher = readFileSync(join(root, "scripts/pineapple-update.cmd"));
  const updater = readFileSync(join(root, "scripts/pineapple-windows.ps1"));
  assert.ok(launcher.every(byte => byte < 128));
  assert.equal(launcher.toString().split("__UPDATER_SHA256__").length, 2);
  assert.equal(updater.subarray(0, 3).toString("hex"), "efbbbf");
  assert.match(updater.toString(), /^\$version = '0\.4\.0'/m);
  assert.match(updater.toString(), /^\$worldVersions = @\('0\.2\.0', '0\.3\.0', \$version\)/m);
});

if (process.env.PINEAPPLE_STAGED) {
  const staged = resolve(process.env.PINEAPPLE_STAGED);
  const project = (...parts) => join(staged, ...parts);
  const sourceDir = project("src/neighborhood");
  const modulePath = name => pathToFileURL(join(sourceDir, name + ".ts")).href;

  test("The native and frontend versions, product identity and pinned upstream agree", () => {
    const pkg = json(project("package.json"));
    const conf = json(project("src-tauri/tauri.conf.json"));
    const stamp = json(project(".git/pp-adapter.json"));
    assert.equal(stamp.source, "LiYuuuuy/maodie-desktop-pet");
    assert.equal(stamp.revision, "4ce34b1ca20b10f1b20a3955a742a1c5d3381e0c");
    assert.equal(pkg.name, "maodie-desktop-pet");
    assert.equal(pkg.version, "0.4.0");
    assert.equal(conf.productName, "菠萝之王");
    assert.equal(conf.version, pkg.version);
    assert.equal(conf.identifier, "com.maodie.personal-proxy");
    for (const file of ["Cargo.toml", "Cargo.lock"]) {
      assert.match(readFileSync(project("src-tauri", file), "utf8"),
        /^name = "maodie-desktop-pet"\r?\nversion = "0\.4\.0"/m);
    }
  });

  test("All neighborhood inputs are copied byte-for-byte and every production atlas reaches dist", () => {
    const images = new Set(readdirSync(project("dist/assets"))
      .filter(x => x.endsWith(".png")).map(x => hash(project("dist/assets", x))));
    const sheets = new Set();
    for (const folder of ["assets", "src", "tests"]) {
      for (const file of readdirSync(join(input, folder), { recursive: true, withFileTypes: true })) {
        assert.ok(!file.isSymbolicLink(), file.name);
        if (!file.isFile()) continue;
        const path = join(file.parentPath, file.name);
        const relative = path.slice(join(input, folder).length + 1);
        const deployed = project(folder === "assets" ? "src/assets/neighborhood" : folder, relative);
        const bytes = hash(path);
        assert.equal(hash(deployed), bytes, relative);
        if (folder === "assets" && file.name.endsWith(".png")) {
          assert.ok(images.has(bytes), "Unbundled image: " + relative);
          sheets.add(file.name);
        }
      }
    }
    const atlas = json(join(input, "assets/atlas.json"));
    assert.ok(sheets.size > 0);
    const refs = [...Object.values(atlas.frames), ...Object.values(atlas.scenes).flat()];
    assert.deepEqual(new Set(refs.map(item => item.file)), sheets);
  });

  async function withLocalImports(run) {
    // The prepared Vite project has extensionless local imports. Resolve only its
    // own TypeScript files, keeping tests independent from the simulator's tests.
    const prefix = pathToFileURL(project("src")).href + "/";
    const hook = registerHooks({ resolve(specifier, context, next) {
      if (context.parentURL?.startsWith(prefix) && /^\.{1,2}\/[^.]+$/.test(specifier)) specifier += ".ts";
      return next(specifier, context);
    } });
    try { await run(); } finally { hook.deregister(); }
  }

  test("Every entrance has a return, and all default interaction points have legal approaches",
    () => withLocalImports(async () => {
      const { edges, navigation, targets, near, stand } = await import(modulePath("map"));
      const { fresh } = await import(modulePath("state"));
      const visited = new Set();
      assert.equal(edges.length, 6);
      for (const [id, a, b, x1, y1, x2, y2] of edges) {
        for (const [scene, exit, x, y] of [[a, b, x1, y1], [b, a, x2, y2]]) {
          const d = fresh();
          Object.assign(d, { scene, owner: { x, y, dir: 0 } });
          const floor = navigation(d), list = targets(d);
          assert.ok(floor.contains(d.owner), id + " at " + scene);
          assert.equal(list.find(t => t.id === id)?.exit, exit, id);
          visited.add(scene);
          for (const t of list.filter(t => t.id !== "P22")) {
            const p = stand(floor, t);
            const label = scene + " from " + id + " to " + t.id;
            assert.ok(p && near(floor, { ...d, owner:p }, t), label);
            const route = floor.route(d.owner, p);
            assert.ok(route.length >= 2, label);
            assert.deepEqual(route.at(-1), p, label);
            assert.ok(route.slice(1).every((q, i) => floor.visible(route[i], q)), label);
          }
        }
      }
      assert.deepEqual(visited, new Set(scenes));
    }));

  test("Importing an old save retains unfinished play and refuses an unknown extension",
    () => withLocalImports(async () => {
      const { fresh, load, hour } = await import(modulePath("state"));
      const storage = readFileSync(project("src-tauri/src/world/storage.rs"), "utf8");
      const native = storage.match(/fn with_neighborhood\(\)[\s\S]*?from_str\(r#"([\s\S]+?)"#/);
      assert.ok(native, "Native round trip must consume a complete gameplay fixture");
      assert.deepEqual(JSON.parse(native[1]), fresh(), "Frontend and Rust test saves drifted");
      const old = { schemaVersion: 1, scene: "park", owner: {x: 650, y: 650}, dog: {x: 600, y: 600},
        windowOpen: true, volume: .37, muted: true, needs: {pee: .62, poop: .75, water: .46, rest: .33},
        deposits: [{x: 1184, y: 647, kind: "poop"}] };
      const {base,d} = load(structuredClone(old));
      assert.deepEqual(base, old);
      assert.equal(d.window, 2);
      assert.equal(d.thirst, old.needs.water);
      assert.equal(d.fatigue, old.needs.rest);
      assert.equal(d.toilet, old.needs.pee);
      assert.equal(hour(d), hour({...d, clock: 4 * 3600}));
      assert.equal(hour({...d, clock: 3600}), (hour(d) + 6) % 24);
      assert.throws(() => load({...old, neighborhood:{...d, version:99}}));
    }));

  test("Each of 103 named actions has a reachable contact and an observable gameplay effect",
    () => withLocalImports(async () => {
      const { navigation, targets, near, stand } = await import(modulePath("map"));
      const { fresh, valid } = await import(modulePath("state"));
      const { choices, transact } = await import(modulePath("actions"));
      let count = 0;
      for (const item of art.items) for (const [index, verb] of item.capabilities.entries()) {
        const name = item.actionIds[index], id = item.id, key = id.split(".").at(-1);
        const d = Object.assign(fresh(), { scene:item.scene, clock:12 });
        // A legal, local fixture for this verb. Require a real stand point,
        // a UI choice and a successful transition, not merely a rejection.
        if (verb === "traverse" && item.scene !== "S6-001") {
          Object.assign(d, {leash:"clipped", front:true, side:true, slow:true, slowTimer:10});
        }
        switch (key) {
          case "mat": d.paws = 2; break;
          case "closet": d.closet = true; break;
          case "shelf": d.book = verb === "read_evidence"; break;
          case "window": d.window = 1; break;
          case "bowl": Object.assign(d, {bottle:8, water:1, hasBottle:true}); break;
          case "store_01": Object.assign(d, {mail:true, letter:"hand"}); break;
          case "linked_01": d.greeted = true; break;
          case "contest_03": d.familiar = true; Object.assign(d.cat, {x:19, y:7}); break;
        }
        if (item.scene === "S6-001") {
          if (["iron","angle","arch","crate","net","chalk","ball"].includes(key)) {
            Object.assign(d, {area:"hard", waiting:true, leash:"waist"});
            Object.assign(d.dog, {x:15, y:3.32});
            d.hard.place = "carried";
          }
          if (key === "door") Object.assign(d, {streetGate:true, waiting:true});
          if (key === "airlock") Object.assign(d, {leash:"clipped", air:"outer"});
          if (key === "iron") Object.assign(d, {pinned:false, push:verb === "hazard" ? 2 : 0});
          if (key === "angle") d.impacts = 1;
          if (key === "chalk") d.mark = true;
          if (key === "net") d.hard.place = "net";
          if (key === "crate") {
            d.crate = verb === "store_take";
            d.hard.place = verb === "pick_place" ? "ground" : "crate";
            Object.assign(d.hard, {x:7,y:6});
          }
          if (key === "foam" || key === "soft") {
            Object.assign(d, {area:"soft",leash:"waist"});
            d.foam.place = "carried";
            Object.assign(d.owner, {x:18.5,y:3.4});
          }
        }
        const floor = navigation(d);
        const t = targets(d).find(t => t.id === id);
        assert.ok(t, name);
        const p = stand(floor, t);
        assert.ok(p, name);
        Object.assign(d.owner, p);
        if (!d.waiting) {
          const location = key === "bowl" ? {x:t.x, y:t.y-.55} :
            [.38,-.38].map(offset => ({x:p.x + offset, y:p.y})).find(q => floor.contains(q));
          assert.ok(location, name);
          Object.assign(d.dog, location);
        }
        assert.ok(valid(d), name + " input invalid");
        assert.ok(near(floor, d, t), name + " not reachable");
        const choice = choices(d, t).find(c => c.verb === verb);
        assert.ok(choice, name);
        const before = structuredClone(d);
        let result;
        try { result = transact(d, t, choice); }
        catch (e) { throw new Error(name + " rejected: " + e.message); }
        assert.deepEqual(before, d, name + " changed live input");
        assert.ok(valid(result.d), name + " invalid save");
        assert.equal(result.d.last, name);
        assert.equal(result.d.serial, before.serial + 1, name);
        assert.ok(result.message.length > 0, name);
        if (verb === "inspect") {
          assert.equal(result.d.seen, id);
          assert.equal(result.d.seenAt, before.clock);
          assert.ok(result.message.includes(item.label), name);
        }
        // Even a successful toast plus serial counter does not count as an effect.
        const withoutReceipt = {...result.d, serial:before.serial, last:before.last};
        assert.notDeepEqual(withoutReceipt, before, name);
        count++;
      }
      assert.equal(count, 103);
    }));

  test("A ball resting against a wall can be picked up from reachable ground",
    () => withLocalImports(async () => {
      const { navigation, targets, near, stand } = await import(modulePath("map"));
      const { fresh, valid } = await import(modulePath("state"));
      const { court, courtStep, kick, moving } = await import(modulePath("court"));
      for (const area of ["hard", "soft"]) {
        const hard = area === "hard";
        const d = Object.assign(fresh(), { scene:"S6-001", area, waiting:hard, leash:"waist" });
        if (!hard) Object.assign(d.dog, { x:18.7, y:3.3 });
        const floor = navigation(d), b = hard ? d.hard : d.foam;
        let count = 0;
        for (let p = 0; p < 500; p++) {
          const x = hard ? 1 + p * 2.31 % 12 : 17 + p * 2.31 % 3;
          const y = hard ? 1 + p * 1.82 % 14 : 3 + p * 1.82 % 9;
          if (!floor.contains({x, y})) continue;
          Object.assign(d.owner, {x, y});
          b.place = "carried";
          const angle = p * Math.PI / 4;
          kick(d, {x:Math.round(Math.sin(angle)), y:Math.round(Math.cos(angle))}, 4);
          for (let k = 0; k < 700 && moving(b); k++) courtStep(d, 1/60);
          assert.ok(!moving(b));
          if (b.place === "net") continue; // the player retrieves this one from the net
          const t = targets(d).find(t => t.key === (hard ? "ball" : "foam"));
          const q = stand(floor, t);
          const label = area + " trial " + p + " ending at " + b.x + ", " + b.y;
          assert.ok(q && floor.route(d.owner, q).length && floor.contains(q), label);
          Object.assign(d.owner, q);
          assert.ok(near(floor, d, t), label);
          court(d, t, "practice", "pickup");
          assert.equal(b.place, "carried", label);
          assert.ok(valid(d), label);
          count++;
        }
        assert.ok(count > 400, "Too few in-bounds " + area + " trials");
      }
    }));
}
