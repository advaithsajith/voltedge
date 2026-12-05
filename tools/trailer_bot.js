// Trailer helper, injected into the running game (needs window.__VE).
// __BOT: a simple autopilot that hunts enemies, hooks across floors, deflects bullets in slow-mo and fires Volt Strike.
// __REC(name, secs): records the game canvas + game audio and POSTs a WebM to tools/rec_server.py.
(() => {
  const V = window.__VE;
  if (window.__BOT) window.__BOT.stop();
  const B = { on: true, cd: { slash: 0, hook: 0, jump: 0, volt: 0 }, ocHold: 0, jumpHold: 0, stuck: 0, lastX: 0, last: performance.now(), voltMin: 3, hookRate: 0.6, marks: [], away: 0 };
  const clear = () => { for (const k of ['a', 'd', 'w']) V.keys[k] = false; V.mouse.r = false; };
  const aim = (wx, wy) => { V.mouse.x = wx - V.W.camX; V.mouse.y = wy; };
  function move(tx, ty, cx, cy, p, dt) {
    const dx = tx - cx, dy = ty - cy;
    if (Math.abs(dx) > 18) V.keys[dx > 0 ? 'd' : 'a'] = true;
    if (dy < -40 && p.onGround && B.cd.jump <= 0) { p.jumpBuf = 0.12; B.jumpHold = 0.3; B.cd.jump = 0.5; }
    if (dy > 50 && p.onGround && Math.abs(dx) < 140) p.dropQ = 0.15;
    if (Math.abs(p.x - B.lastX) < 0.4) B.stuck += dt; else B.stuck = 0;
    B.lastX = p.x;
    if (B.stuck > 0.45 && B.cd.jump <= 0) { p.jumpBuf = 0.12; B.jumpHold = 0.3; B.cd.jump = 0.4; }
    if (B.stuck > 1.5 && B.cd.hook <= 0) { aim(tx, ty - 60); p.hookQ = 0.15; B.cd.hook = 1; }
  }
  function brain(dt) {
    if (V.state === 'pause') V.state = 'play';
    if (V.state !== 'play') { clear(); return; }
    const W = V.W, p = W.player;
    if (!p.alive) { clear(); return; }
    const cx = p.x + p.w / 2, cy = p.y + p.h / 2;
    V.keys.a = V.keys.d = false;
    if (B.jumpHold > 0) { B.jumpHold -= dt; V.keys.w = true; } else V.keys.w = false;
    let threat = null, td = 1e9;
    for (const b of W.bullets) if (b.owner === 'enemy') {
      const d = Math.hypot(b.x - cx, b.y - cy);
      if ((b.x - cx) * b.vx + (b.y - cy) * b.vy < 0 && d < td) { td = d; threat = b; }
    }
    if (threat && td < 170) {
      V.mouse.r = true; B.ocHold = 0.45; aim(threat.x, threat.y);
      if (td < 72 && B.cd.slash <= 0) { p.slashQ = 0.15; B.cd.slash = 0.22; }
      return;
    }
    if (B.ocHold > 0) B.ocHold -= dt; else V.mouse.r = false;
    const alive = W.enemies.filter(e => e.alive);
    if (!alive.length) { const ex = W.exit.x + W.exit.w / 2, ey = W.exit.y + W.exit.h / 2; aim(ex, ey); move(ex, ey, cx, cy, p, dt); return; }
    const vis = alive.filter(e => e.x + e.w > W.camX && e.x < W.camX + 960);
    if (V.volt >= 1 && vis.length >= B.voltMin && B.cd.volt <= 0) { B.cd.volt = 2; V.press('f'); return; }
    let tgt = null, best = 1e9;
    for (const e of alive) { const d = Math.abs(e.x + e.w / 2 - cx) + Math.abs(e.y + e.h / 2 - cy) * 2.5; if (d < best) { best = d; tgt = e; } }
    const tx = tgt.x + tgt.w / 2, ty = tgt.y + tgt.h / 2, dist = Math.hypot(tx - cx, ty - cy);
    aim(tx, ty);
    // different floor and not getting closer: jump-cut onto the target's floor (timestamp logged so the edit can cut here)
    if (p.onGround && Math.abs(ty - cy) <= 40) B.away = 0; else if (!p.hook) B.away += dt;
    if (B.away > 1.4 && tgt.type !== 'T' && tgt.type !== 'Y') {
      const side = cx < tx ? -1 : 1, nx = Math.max(30, Math.min(W.worldW - 50, tgt.x + side * (170 + Math.random() * 90)));
      p.x = nx; p.y = tgt.y + tgt.h - p.h - 1; p.vx = 0; p.vy = 0; B.away = 0; B.stuck = 0;
      B.marks.push(performance.now()); return;
    }
    if (dist < 62 && B.cd.slash <= 0) { p.slashQ = 0.15; B.cd.slash = 0.3; return; }
    if (dist > 90 && dist < 330 && B.cd.hook <= 0 && Math.random() < B.hookRate) { p.hookQ = 0.15; B.cd.hook = 1.1; }
    move(tx, ty, cx, cy, p, dt);
  }
  function tick(now) {
    if (!B.on) return;
    const dt = Math.min(0.05, (now - B.last) / 1000); B.last = now;
    for (const k in B.cd) B.cd[k] -= dt;
    try { brain(dt); } catch (e) { console.error('bot', e); }
    requestAnimationFrame(tick);
  }
  B.stop = () => { B.on = false; clear(); };
  window.__BOT = B;
  // switch the game to mouse aiming
  dispatchEvent(new MouseEvent('mousemove', { clientX: 10, clientY: 10, movementX: 9, movementY: 9 }));
  requestAnimationFrame(tick);

  window.__REC = async (name, secs) => {
    const cv = document.getElementById('c'), a = V.AU.ctx;
    const dst = a.createMediaStreamDestination(); V.AU.master.connect(dst);
    const st = new MediaStream([...cv.captureStream(60).getVideoTracks(), ...dst.stream.getAudioTracks()]);
    const mr = new MediaRecorder(st, { mimeType: 'video/webm;codecs=vp9,opus', videoBitsPerSecond: 40e6, audioBitsPerSecond: 256e3 });
    const chunks = []; mr.ondataavailable = e => e.data.size && chunks.push(e.data);
    mr.start(1000); const t0 = performance.now(); B.marks = [];
    await new Promise(r => setTimeout(r, secs * 1000));
    await new Promise(r => { mr.onstop = r; mr.stop(); });
    V.AU.master.disconnect(dst);
    const blob = new Blob(chunks, { type: 'video/webm' });
    await fetch('http://127.0.0.1:5183/' + name, { method: 'POST', body: blob });
    window.__RECDONE = { name, size: blob.size, marks: B.marks.map(m => +((m - t0) / 1000).toFixed(2)) }; return window.__RECDONE;
  };
})();
