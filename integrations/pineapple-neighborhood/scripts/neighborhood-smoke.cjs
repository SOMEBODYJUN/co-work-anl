/* global console, process, window, Event, localStorage, document, URL, __filename, module, require, Buffer */
// The same inputs drive a disposable Chromium profile and the installed WebView2.
// Seed only the initial classic save or a fresh profile at bedtime. No state
// injection, simulated clock, teleport or direct calls into the running scene.
const legacyFixture = () => ({
  schemaVersion: 1, scene: "park", windowOpen: true,
  owner: { x: 650, y: 650 }, dog: { x: 600, y: 600 },
  needs: { pee: .92, poop: .75, water: .46, rest: .33 },
  deposits: [{ x: 1184, y: 647, kind: "poop" }], muted: true, volume: .37,
});
const main = "main.world[data-ready=true]";
const position = page => page.locator(main).evaluate(el => {
  const { ownerX, ownerY, dogX, dogY, clock, serial } = el.dataset;
  return [ownerX, ownerY, dogX, dogY, clock, serial].map(Number);
});
async function exercise({ open, close, capture, chat, wardrobe = false }) {
  const { default: assert } = await import("node:assert/strict");
  const { setTimeout: delay } = await import("node:timers/promises");
  const os = await import("node:os");
  const report = { actions: [], saved: [], route: [], frameIntervals: [],
    host:{platform:process.platform, arch:process.arch, release:os.release(), cpu:os.cpus()[0]?.model} };
  const errors = [];
  let page;
  const wait = (selector, timeout = 25000) => page.locator(main + selector).waitFor({ timeout });
  const focus = () => page.locator(".world-screen").focus();
  const press = async key => {
    await focus();
    await page.keyboard.press(key);
  };
  const hold = async (key, until) => {
    await focus();
    await page.keyboard.down(key);
    try { await until(); } finally { await page.keyboard.up(key); }
  };
  const attr = name => page.locator(main).getAttribute("data-" + name);
  const playFor = async seconds => {
    const until = Number(await attr("clock")) + seconds;
    await page.waitForFunction(until => Number(document.querySelector("main.world")?.dataset.clock) >= until,
      until, { timeout: 45000 });
  };
  const sample = async label => {
    // Frame callback intervals under load, not GPU present timestamps.
    const result = await page.evaluate(() => new Promise(resolve => {
      const view = document.querySelector("canvas");
      const size = { window:[window.innerWidth,window.innerHeight], buffer:[view.width,view.height],
        css:[view.clientWidth,view.clientHeight], pixelRatio:window.devicePixelRatio };
      let raf, previous, completed = false;
      const times = [];
      const finish = () => {
        if (completed) return;
        completed = true;
        window.clearTimeout(timer);
        window.cancelAnimationFrame(raf);
        times.sort((a,b) => a - b);
        const duration = times.reduce((a,b) => a + b, 0);
        resolve({ ...size, samples:times.length, medianMs:times[Math.floor(.5 * times.length)],
          p95Ms:times[Math.floor(.95 * times.length)], meanHz:duration ? 1000 * times.length / duration : 0 });
      };
      const tick = now => {
        if (previous !== undefined) times.push(now - previous);
        previous = now;
        if (times.length === 80) finish();
        else raf = window.requestAnimationFrame(tick);
      };
      const timer = window.setTimeout(finish, 12000);
      raf = window.requestAnimationFrame(tick);
    }));
    assert.ok(result.samples >= 20, "Foreground scene stopped rendering");
    report.frameIntervals.push({label, ...result});
  };
  const settle = () => wait("[data-mode=walk][data-paused=false]");
  const arrive = async scene => {
    await wait('[data-scene="' + scene + '"][data-paused=false]');
    await settle();
    const coords = await position(page);
    assert.ok(coords.every(Number.isFinite), scene + " world coordinates");
    report.route.push(scene);
    console.log("Reached", scene, coords);
  };
  const enter = async scene => {
    page = await open();
    page.on("pageerror", e => errors.push(e.message));
    await arrive(scene);
    assert.equal(await page.locator("canvas").count(), 1);
    assert.ok(await page.locator("canvas").evaluate(c => c.width > 0 && c.height > 0));
  };
  const go = async id => {
    await settle();
    if (await attr("target") === id) return;
    const guide = page.locator('button[data-guide="' + id + '"]');
    if (await guide.isVisible()) {
      await guide.click();
      report.guides = (report.guides || 0) + 1;
    } else {
      await press("m");
      await page.locator('button[data-go="' + id + '"]').click();
    }
    await wait('[data-target="' + id + '"][data-mode=walk]', 60000);
  };
  const menu = async (hold = false) => {
    await focus();
    if (hold) await page.keyboard.press("Space", { delay: 470 });
    else await page.keyboard.press("x");
    await page.locator("button[data-do]").first().waitFor();
  };
  const committed = async previous => {
    await page.waitForFunction(n =>
      Number(document.querySelector("main.world")?.dataset.serial) > n, previous, { timeout: 30000 });
    await settle();
    assert.equal(Number(await attr("serial")), previous + 1, "One input must commit exactly once");
  };
  const act = async (id, verb, variant, shot) => {
    await go(id);
    const serial = Number(await attr("serial"));
    const primary = await attr("action") === verb && await attr("variant") === (variant || "");
    if (primary) {
      await press("Space");
      report.primary = (report.primary || 0) + 1;
    } else {
      await menu();
      const button = page.locator('button[data-do="' + verb + '"][data-variant="' + (variant || "") + '"]');
      assert.equal(await button.isEnabled(), true, id + " unavailable: " + await button.textContent());
      await button.click();
    }
    if (shot) {
      // Capture the actual published canvas on the contact tick. A trip
      // through the page screenshot API can return only after recovery.
      const picture = await page.waitForFunction(() => {
        const d = document.querySelector("main.world")?.dataset;
        return d?.mode === "acting" && d.contact === "true"
          && document.querySelector("canvas").toDataURL("image/png");
      });
      await capture(page, shot, await picture.jsonValue());
      await picture.dispose();
    }
    await committed(serial);
    report.actions.push([id, verb, variant || "", serial + 1]);
  };
  const via = async (id, scene) => {
    await act(id, "traverse");
    await arrive(scene);
  };
  const checkpoint = async (scene, verify, native = false) => {
    const serial = Number(await attr("serial"));
    const [x,y] = await position(page);
    const snapshot = await close(page, native);
    const d = snapshot.neighborhood;
    assert.equal(snapshot.schemaVersion, 1);
    assert.equal(snapshot.volume, .37);
    assert.equal(snapshot.muted, true);
    for (const key of ["scene", "deposits", "windowOpen", "owner", "dog"]) {
      assert.deepEqual(snapshot[key], legacyFixture()[key], "Lost classic " + key);
    }
    assert.equal(d.scene, scene);
    assert.equal(d.serial, serial);
    assert.ok(Math.hypot(d.owner.x - x, d.owner.y - y) < .06, "Saved owner position");
    verify(d);
    report.saved.push({scene, area:d.area, serial, clock:d.clock, leash:d.leash, native});
    await enter(scene);
    const restored = await position(page);
    assert.equal(restored[5], serial, "Restore replayed a committed action");
    assert.ok(Math.hypot(restored[0] - x, restored[1] - y) < .06, "Restored owner position");
    assert.equal(await attr("leash"), d.leash);
  };
  const cancel = async id => {
    await go(id);
    const before = Number(await attr("serial"));
    await menu(id==="OBJ7.W001.window");
    await page.keyboard.press("Escape");
    await settle();
    assert.equal(Number(await attr("serial")), before, id + " committed on cancellation");
  };
  const inspectZoom = async () => {
    const canvas = page.locator("canvas");
    const bounds = await canvas.boundingBox();
    const [x, y] = await position(page);
    const center = { x:bounds.x + bounds.width/2, y:bounds.y + bounds.height/2 };
    await press("=");
    await wait('[data-zoom="1.25"]');
    await page.mouse.move(center.x, center.y);
    await page.mouse.wheel(0, -100);
    await wait('[data-zoom="1.5"]');
    await press("-");
    await wait('[data-zoom="1.25"]');
    await press("=");
    await wait('[data-zoom="1.5"]');
    await capture(page, "W001-zoom");
    // Aim at the visible cushion, then check the tooltip before clicking.
    const px = center.x + (6.2-x)*40*1.5*bounds.width/512;
    const py = center.y + ((y-4.45)*40*.74-12)*1.5*bounds.height/342;
    await page.mouse.move(px,py);
    await page.locator(".item-tip", {hasText:"布沙发"}).waitFor();
    await page.mouse.click(px,py);
    await wait('[data-target="OBJ7.W001.sofa"][data-mode=walk]');
    await press("0");
    await wait('[data-zoom="1"]');
    report.zoom = {wheel:true, keys:["=", "-", "0"], hit:"OBJ7.W001.sofa"};
  };
  const inspectContact = async () => {
    const n = Number(await attr("serial"));
    // Resolve and aim before F. Waiting for stable button geometry mid-clasp
    // can cost more than the entire wind-up on a loaded software renderer.
    const bounds = await page.getByRole("button", {name:"暂停", exact:true}).boundingBox();
    const x = bounds.x + bounds.width/2, y = bounds.y + bounds.height/2;
    await page.mouse.move(x, y);
    const pause = async (key, serial, leash) => {
      if (key) await page.keyboard.press("Escape");
      else await page.mouse.click(x, y);
      await wait("[data-paused=true]");
      const frozen = await position(page);
      await delay(840);
      assert.deepEqual(await position(page), frozen, "Input advanced while paused");
      assert.equal(frozen[5], serial);
      assert.equal(await attr("leash"), leash);
      if (await attr("contact") === "true") {
        const picture = await page.locator("canvas").evaluate(c => c.toDataURL("image/png"));
        await capture(page, "W001-clasp", picture);
      }
      await page.keyboard.press("Escape");
      await wait("[data-paused=false]");
    };
    // Escape during the wind-up. A separate renderer round trip for mode
    // polling here could cost more than the entire clasp on a busy machine.
    await focus();
    await page.keyboard.down("f");
    await page.keyboard.press("Escape");
    await page.keyboard.up("f");
    await settle();
    assert.equal(Number(await attr("serial")), n, "Cancelled clasp still committed");
    await press("f");
    await pause(false, n, "waist");
    await page.waitForFunction(() => {
      const d = document.querySelector("main.world")?.dataset;
      return d?.leash === "clipped" && d.mode === "acting" && d.contact === "true";
    });
    await pause(true, n + 1, "clipped");
    await settle();
    await pause(true, n + 1, "clipped");
    report.clasp = {cancelled:n, before:n, contact:n + 1, finished:n + 1};
  };
  const checkWardrobe = async () => {
    await enter("W001");
    // Borrow, wear, hang, redeploy, then return the same physical items.
    const closeDog = () => page.waitForFunction(() => {
      const d = document.querySelector("main.world").dataset;
      return Math.hypot(d.ownerX-d.dogX, d.ownerY-d.dogY) < .8;
    });
    const recall = async () => { await press("q"); await closeDog(); };
    const take = (item) => act("OBJ7.W001.closet", "store_take", item);
    const wear = (item) => act("OBJ7.W001.closet", "equip", item);
    const loan = (item) => act("SLOT7.W002.focus", "talk", item);
    const rack = (item) => act("SLOT7.W001.entry", "pick_place", item);
    const shot = (name) => capture(page, name);
    await shot("00-home");
    await act("OBJ7.W001.closet","open_close");
    await wear("home");
    await shot("01-homewear");
    await wear("home");
    await take("coat");
    await shot("02-coat-held");
    await wear("coat");
    await shot("03-coat");
    await take("umbrella");
    await wear("umbrella");
    await shot("04-umbrella");
    await checkpoint("W001", d=>{
      assert.equal(d.coat,"worn");assert.equal(d.umbrella,"worn");assert.equal(d.homewear,false);
    });
    await shot("05-reload-rain");
    await wear("umbrella");
    await rack("umbrella");
    await wear("coat");
    await rack("coat");
    await shot("06-hanging");
    await rack("umbrella");await take("umbrella");
    await rack("coat");await take("coat");
    await rack("towel");await shot("07-towel");await rack("towel");
    await take("water");await take("food");
    await act("OBJ7.W001.bowl","water_use","four","08-water");
    await act("OBJ7.W001.bowl","care","add","09-food");
    await take("water");await take("food");
    await take("display");
    await act("OBJ7.W001.shelf","store_take");
    await act("OBJ7.W001.shelf","read_evidence");
    await act("P41","store_take");
    await shot("10-display");
    await act("P41","store_take");
    await act("OBJ7.W001.shelf","store_take");
    await take("display");
    await go("OBJ7.W001.closet");
    await recall();
    await take("house");
    await shot("11-house");
    await act("P36","open_close");
    await act("P36","care");
    await shot("12-house-pad");
    await act("P36","open_close");
    await act("P36","pick_place");
    await take("drip");await shot("13-long-rack");
    await act("P39","store_take");
    await act("P39","store_take");
    await take("drip");
    await act("OBJ7.W001.hook","store_take");
    await recall();
    await press("f"); await wait("[data-leash=clipped]");await settle();
    await shot("14-clipped");
    await act("OBJ7.W001.front","open_close");
    await via("OBJ7.W001.front", "W002");
    await go("SLOT7.W002.focus");
    await recall();
    await loan("jersey");
    await shot("15-jersey");
    await loan("harness");
    await shot("16-harness");
    await loan("dogCoat");
    await shot("17-dog-coat");
    await loan("travel");
    await checkpoint("W002",d=>{
      assert.ok(d.jersey&&d.harness&&d.dogCoat&&d.travel&&!d.travelOpen);
      assert.ok(!d.hasBottle&&!d.hasBag&&!d.house&&!d.drip&&!d.display&&!d.displayBook&&!d.towelHung);
      assert.equal(d.coat,"closet");assert.equal(d.umbrella,"closet");assert.equal(d.food,1);assert.equal(d.water,4);
    });
    await shot("18-reload-loans");
    await via("OBJ7.W001.front","W001");
    await go("OBJ7.W001.closet");
    await recall();
    await take("travel");
    await shot("19-travel");
    await checkpoint("W001",d=>assert.ok(d.travel&&d.travelOpen));
    await shot("20-reload-travel");
    await act("P42","pick_place");
    await via("OBJ7.W001.front", "W002");
    await go("SLOT7.W002.focus");
    await recall();
    await loan("travel");
    await loan("dogCoat");
    await loan("harness");
    await loan("jersey");
    await shot("21-returned");
    await via("OBJ7.W001.front","W001");
    await act("OBJ7.W001.mat","care","","22-paw");
    await act("OBJ7.W001.mat","care");
    await rack("towel");await shot("23-wet");await rack("towel");
    await act("OBJ7.W001.closet","open_close");
    await go("OBJ7.W001.hook");
    await recall();
    await press("f"); await wait("[data-leash=waist]");await settle();
    await act("OBJ7.W001.hook","store_take");
    await checkpoint("W001", d=>{
      assert.equal(d.leash,"hook");
      for (const key of ["homewear","travel","travelOpen","dogCoat","harness","jersey","book","display","displayBook",
        "hasBottle","hasBag","house","drip","towelHung","closet"]) assert.equal(d[key],false,key);
    });
    await shot("24-restored");
    assert.deepEqual(errors, []);
    assert.equal(Number(await attr("serial")), 63);
    return { page, report };
  };
  try {
    if (wardrobe) return await checkWardrobe();
    await enter("W001");
    await capture(page, "W001-home");
    await sample("W001");
    const [x] = await position(page);
    await hold("d", () => page.waitForFunction(start =>
      Number(document.querySelector("main.world")?.dataset.ownerX) > start + .22, x));
    await press("Escape");
    await wait("[data-paused=true]");
    const stopped = await position(page);
    await page.keyboard.press("w");
    await delay(400);
    assert.deepEqual(await position(page), stopped, "Paused simulation advanced");
    await page.keyboard.press("Escape");
    await settle();
    await chat(page);
    await settle();

    await inspectZoom();
    await cancel("OBJ7.W001.window");
    await act("OBJ7.W001.light", "operate");
    await act("OBJ7.W001.closet", "open_close");
    await act("OBJ7.W001.closet", "equip", "home");
    await act("OBJ7.W001.closet", "store_take", "food");
    await act("OBJ7.W001.closet", "store_take", "water");
    await act("OBJ7.W001.bowl", "care", "add");
    await act("OBJ7.W001.bowl", "water_use", "four", "W001-pour");
    await act("OBJ7.W001.bowl", "care", "drink", "W001-drink");
    await act("OBJ7.W001.bowl", "care", "eat");
    await act("OBJ7.W001.hook", "store_take");
    await wait("[data-leash=waist]");
    await press("q");
    const closeDog = () => page.waitForFunction(() => {
      const d = document.querySelector("main.world").dataset;
      return Math.hypot(d.ownerX-d.dogX, d.ownerY-d.dogY) < .8;
    });
    await closeDog();
    await inspectContact();
    for (const expected of ["waist", "clipped"]) {
      await press("f");
      await wait("[data-leash=" + expected + "]");
      await settle();
    }
    await hold("Shift", async () => {
      await wait("[data-reel=true]");
      assert.equal(await attr("leash"), "clipped");
      await capture(page, "W001-leash");
    });
    await checkpoint("W001", d => {
      assert.equal(d.window, 2);
      assert.notEqual(d.lamp, 2);
      assert.equal(d.homewear, true);
      assert.deepEqual([d.water,d.consumed,d.bottle,d.food,d.eaten,d.bag], [3,1,5,0,1,11]);
      assert.equal(d.leash, "clipped");
    }, true);

    await act("OBJ7.W001.front", "open_close");
    await via("OBJ7.W001.front", "W002");
    await cancel("OBJ7.W002.store_01");
    await act("OBJ7.W002.movable_02", "push_pull", "right");
    await act("SLOT7.W002.focus", "talk", "greet");
    await act("SLOT7.W002.linked_01", "pick_place", "", "W002-note");
    await act("OBJ7.W002.store_01", "open_close");
    await act("OBJ7.W002.store_01", "store_take");
    await capture(page, "W002-mail");
    await sample("W002");
    await checkpoint("W002", d => {
      assert.equal(d.slide, -32);
      assert.equal(d.letter, "box");
    });
    await act("OBJ7.W002.door_03", "open_close");
    await via("OBJ7.W002.door_03", "W004");
    await cancel("OBJ7.W004.rest_03");
    await act("OBJ7.W004.movable_01", "push_pull");
    await capture(page, "W004-planter");
    await act("OBJ7.W004.optics_02", "observe");
    await capture(page, "W004-fish");
    await sample("W004");
    await checkpoint("W004", d => {
      assert.equal(d.planter, true);
      assert.equal(d.fish, true);
    }, true);
    await via("G8.W004.3", "W005");
    await cancel("OBJ7.W005.rest_02");
    await act("OBJ7.W005.signal_01", "read_evidence");
    await capture(page, "W005-tracks");
    await sample("W005");
    await press("r");
    await wait("[data-deposits='1']");
    await act("waste.0", "cleanup", "", "W005-cleanup");
    await checkpoint("W005", d => {
      assert.equal(d.prints, true);
      assert.equal(d.sealed, 1);
      assert.equal(d.waste.length, 0);
    });
    await press("g");
    await settle();
    await act("SLOT7.W005.focus", "ecology", "approach");
    await capture(page, "W005-cat");
    await act("SLOT7.W005.focus", "ecology", "invite");
    await go("OBJ7.W005.contest_03");
    await press("q");
    await closeDog();
    await press("f");
    await wait("[data-leash=waist]");
    await settle();
    await act("OBJ7.W005.contest_03", "contest");
    await wait("[data-invite=true]");
    await press("g");
    await wait("[data-mode=fight]");
    await delay(1250);
    await press("j");
    await capture(page, "W005-match");
    await press("q");
    await settle();
    await press("q");
    await closeDog();
    await press("f");
    await wait("[data-leash=clipped]");
    await settle();

    await via("G8.W005.5", "S6-001");
    await cancel("OBJ7.S6-001.airlock");
    await act("OBJ7.S6-001.door", "open_close");
    await capture(page, "S6-001-gate");
    await checkpoint("S6-001", d => assert.equal(d.streetGate, true), true);
    await act("OBJ7.S6-001.door", "open_close");
    const court = (id, verb, variant, shot) => act("OBJ7.S6-001." + id, verb, variant, shot);
    const adjustLeash = async value => {
      await press("q");
      await closeDog();
      await press("f");
      await wait("[data-leash=" + value + "]");
      await settle();
    };
    const gate = async area => {
      await court("door", "open_close");
      await court("door", "traverse");
      assert.equal(await attr("area"), area);
      await court("door", "open_close");
    };
    const doubleGate = async (side, next) => {
      await court("airlock", "open_close", side);
      await court("airlock", "traverse");
      assert.equal(await attr("area"), "lock");
      await court("airlock", "open_close", side);
      await court("airlock", "open_close", next);
      await court("airlock", "traverse");
      assert.equal(await attr("area"), next === "inner" ? "soft" : "street");
      await court("airlock", "open_close", next);
    };
    const box = async () => {
      await court("crate", "open_close");
      await court("crate", "store_take");
      await court("crate", "open_close");
    };
    await go("OBJ7.S6-001.rest");
    await adjustLeash("waist");
    await court("rest", "care");
    await gate("hard");
    await court("iron", "open_close");
    await court("iron", "push_pull");
    await box();
    await court("iron", "open_close");
    await court("angle", "practice");
    await capture(page, "S6-001-bank");
    await sample("S6-001 hard ball");
    await playFor(6);
    await court("angle", "read_evidence");
    await act("SLOT7.S6-001.ball", "practice", "pickup");
    await go("OBJ7.S6-001.net");
    await hold("d", () => page.waitForFunction(() =>
      Number(document.querySelector("main.world").dataset.ownerX) > 12.85));
    const beforeKick = Number(await attr("serial"));
    await press("j");
    await committed(beforeKick);
    await playFor(.35);
    await capture(page, "S6-001-net");
    await court("net", "push_pull");
    await court("net", "store_take");
    await court("chalk", "pick_place");
    await press("c");
    await court("chalk", "read_evidence");
    await capture(page, "S6-001-chalk");
    await court("chalk", "pick_place");
    await box();
    await checkpoint("S6-001", d => {
      assert.equal(d.area, "hard");
      assert.equal(d.hard.place, "crate");
      assert.equal(d.netted, 1);
      assert.equal(d.netPulled, false);
      assert.ok(d.waiting && d.pinned && d.readWall && d.readMark);
    });
    await gate("street");
    await court("rest", "care");
    await adjustLeash("clipped");
    await act("P.foamRack", "store_take");
    await doubleGate("outer", "inner");
    await act("SLOT7.S6-001.foam", "practice", "put");
    await adjustLeash("waist");
    await act("SLOT7.S6-001.foam", "practice", "pickup");
    await court("soft", "practice");
    await playFor(.65);
    await capture(page, "S6-001-soft");
    await sample("S6-001 foam ball");
    await press("e");
    await playFor(8);
    await adjustLeash("clipped");
    await act("SLOT7.S6-001.foam", "practice", "pickup");
    await doubleGate("inner", "outer");
    await act("P.foamRack", "store_take");
    await via("G8.W004.4", "W004");
    await act("OBJ7.W001.side", "open_close");
    await via("OBJ7.W001.side", "W001");
    await capture(page, "W001-return");
    await via("OBJ7.W001.side", "W004");
    await via("G8.W004.4", "S6-001");
    await checkpoint("S6-001", d => {
      assert.equal(d.area, "street");
      assert.equal(d.air, "closed");
      assert.equal(d.foam.place, "rack");
      assert.ok(!d.waiting && d.readMark && d.fish && d.prints && d.letter === "box");
    });
    const receipt = await attr("serial");
    const button = name => page.getByRole("button", {name, exact:true});
    await button("暂停").click();
    await button("回访经典小世界").click();
    await wait("[data-scene=park][data-paused=false]", 45000);
    assert.equal(await attr("deposits"), "1");
    await capture(page, "classic-return");
    await button("暂停").click();
    await button("去家门口五景").click();
    await arrive("S6-001");
    assert.equal(await attr("serial"), receipt, "Classic mode overwrote the new save");
    await capture(page, "S6-001-restored");
    assert.deepEqual(errors, []);
    assert.equal(Number(await attr("serial")), 90);
    return { page, report };
  } catch (error) {
    if (page && !page.isClosed()) {
      console.error("Last visible scene", await page.locator("main.world").first()
        .evaluate(el => ({ ...el.dataset, text: el.innerText.slice(0, 900) })).catch(() => ({})));
      await capture(page, "neighborhood-failure").catch(() => {});
    }
    console.error("Completed inputs", JSON.stringify(report), errors);
    throw error;
  }
}

async function exerciseNight({ open, close, capture, seedNight }) {
  const { default: assert } = await import("node:assert/strict");
  // Obtain the real schema from a fresh game. Seed only the clock in a
  // second, unopened profile, then exercise it entirely with the UI.
  const day = await open();
  await day.locator(main).waitFor();
  const initial = await close(day);
  assert.equal(initial.neighborhood.scene, "W001");
  assert.equal(initial.neighborhood.serial, 0);
  initial.neighborhood.clock = 8398;
  await seedNight(initial);
  const night = await open();
  await night.locator(main + '[data-rest="nest"][data-asleep=true]').waitFor();
  await night.waitForTimeout(950);
  await capture(night,"night-nest");
  const sofa = 'OBJ7.W001.sofa';
  const rect = await night.locator("canvas").boundingBox();
  const x = rect.x + rect.width * .67, y = rect.y + rect.height * .39;
  await night.mouse.move(x,y);
  await night.locator(".item-tip",{hasText:"布沙发"}).waitFor();
  await night.mouse.click(x,y,{button:"right"});
  await night.locator(main+'[data-mode=menu][data-target="'+sofa+'"]').waitFor();
  await night.keyboard.press("Escape");
  await night.locator(main+'[data-paused=false]').waitFor();
  assert.equal((await position(night))[5],0,"Inspecting the sofa must not sit the owner");
  await night.mouse.click(x,y);
  await night.locator(main+'[data-mode=walk][data-seated=true]').waitFor();
  await capture(night,"night-seated");
  await night.keyboard.press("x");
  await night.locator('button[data-do=sit_rest][data-variant=sleep]').click();
  await night.locator(main+'[data-mode=walk][data-seated=false][data-asleep=false]').waitFor();
  await night.waitForTimeout(1000);
  await capture(night,"morning-wake");
  const saved = await close(night);
  assert.equal(saved.neighborhood.serial,2);
  assert.equal(saved.neighborhood.rest,"");
  assert.ok(saved.neighborhood.clock >= 13200 && saved.neighborhood.clock < 13260);
  assert.equal(saved.neighborhood.scene, "W001");
  assert.equal(saved.neighborhood.sleep, false);
  assert.equal(saved.neighborhood.sit, "");
  for (const key of ["owner", "dog", "scene", "deposits", "windowOpen", "muted", "volume"]) {
    assert.deepEqual(saved[key], initial[key], "Night route changed classic " + key);
  }
  return {start:initial.neighborhood.clock,finish:saved.neighborhood.clock,
    serial:saved.neighborhood.serial,rightClick:sofa};
}

async function browserSmoke() {
  const { default: assert } = await import("node:assert/strict");
  const { createRequire } = await import("node:module");
  const { mkdirSync, writeFileSync } = await import("node:fs");
  const { join } = await import("node:path");
  const { chromium } = createRequire(__filename)("playwright-core");
  const port = Number(process.argv[2] || 1420);
  assert.ok(Number.isInteger(port) && port >= 1 && port <= 65535);
  const url = "http://127.0.0.1:" + port + "/?window=world";
  const output = process.env.WORLD_TEST_IMAGES;
  if (output) mkdirSync(output, { recursive: true });
  const browser = await chromium.launch(process.env.CHROMIUM ? {executablePath:process.env.CHROMIUM} :
    process.platform === "win32" ? { channel: "msedge" } : {});
  try {
    const key = "pineapple.world.v1";
    const profile = initial => browser.newContext({viewport: {width:1000, height:680}, storageState: {
      cookies: [], origins: [{ origin: new URL(url).origin,
        localStorage: [{ name: key, value: JSON.stringify(initial) }] }],
    }});
    let context = await profile(legacyFixture());
    const capture = async (page, name, picture) => {
      if (!output) return;
      const path = join(output, name + ".png");
      if (picture) writeFileSync(path,Buffer.from(picture.split(",")[1],"base64"));
      else await page.screenshot({ path });
    };
    const open = async () => {
      const page = await context.newPage();
      page.setDefaultTimeout(25000);
      await page.goto(url);
      return page;
    };
    const close = async page => {
      await page.getByRole("button", {name:"暂停", exact:true}).click();
      await page.getByRole("button", {name:"保存并回桌面", exact:true}).click();
      await page.waitForURL("**/?window=pet");
      const saved = await page.evaluate(k => JSON.parse(localStorage.getItem(k)), key);
      await page.close();
      return saved;
    };
    const chat = async page => {
      // Actual Tauri chat focus is covered in the installed-app suite.
      await page.keyboard.down("a");
      await page.evaluate(() => window.dispatchEvent(new Event("blur")));
      await page.locator(main + "[data-paused=true]").waitFor();
      const paused = await position(page);
      await page.keyboard.up("a");
      await page.waitForTimeout(420);
      assert.deepEqual(await position(page), paused, "Blur advanced the simulation");
      await page.evaluate(() => window.dispatchEvent(new Event("focus")));
      await page.locator(main + "[data-paused=false]").waitFor();
      await page.waitForTimeout(220);
      assert.equal((await position(page))[0], paused[0], "Key retained after blur");
    };
    if (process.argv.includes("--night")) {
      const result = await exerciseNight({
        open, close, capture,
        seedNight: async initial => {
          await context.close();
          context = await profile(initial);
        },
      });
      if (output) writeFileSync(join(output,"night-report.json"),JSON.stringify(result,null,2));
      console.log("Night rest, sofa context menu and morning recovery",result);
      return;
    }
    const wardrobe = process.argv.includes("--wardrobe");
    const lastScene = wardrobe ? "W001" : "S6-001";
    const { page, report } = await exercise({open,close,capture,chat,wardrobe});
    for (const row of report.saved) row.native = false;
    await page.setViewportSize({width:640,height:420});
    await capture(page, lastScene + "-small");
    assert.ok(await page.evaluate(() => document.body.scrollWidth <= window.innerWidth));
    assert.equal((await close(page)).neighborhood.scene, lastScene);
    if (output) writeFileSync(join(output,"browser-report.json"), JSON.stringify(report, null, 2));
    console.log(wardrobe ? "Browser wardrobe round trip" : "Browser five-scene round trip", JSON.stringify(report));
  } finally { await browser.close(); }
}

module.exports = { legacyFixture, position, exercise, exerciseNight };
if (require.main === module) browserSmoke().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
