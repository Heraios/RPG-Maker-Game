// Map 7, the greening: the way up to town, every find in reach, 'smoke' (Spiritual Writhe) and the scripted 'home'.
const start = async (h, x, y) => {
    await h.page.goto(h.base + '/index.html');
    await h.page.waitForFunction(() => window.SceneManager && SceneManager._scene instanceof Scene_Title && SceneManager._sceneStarted, null, { timeout: 60000 });
    await h.page.evaluate(([x, y]) => { Object.assign($dataSystem, { startMapId: 7, startX: x, startY: y }); SceneManager._scene.commandNewGame(); }, [x, y]);
    await h.page.waitForFunction(() => SceneManager._scene instanceof Scene_Map && SceneManager._sceneStarted && $gameMap.mapId() === 7, null, { timeout: 30000 });
    await h.eval(() => { $gameParty._actors = [1, 4]; $gameVariables.setValue(5, 30); $gameMap.refresh(); });
};
module.exports = {
    'the greening: the way up to town, and every find in reach': async (h, t) => {
        await start(h, 20, 28);
        const r = await h.eval(() => {
            const W = $gameMap.width(), H = $gameMap.height(), seen = new Set(['20,28']), q = [[20, 28]];
            while (q.length) {
                const [x, y] = q.shift();
                [[2, 0, 1], [4, -1, 0], [6, 1, 0], [8, 0, -1]].forEach(([d, dx, dy]) => {
                    const k = (x + dx) + ',' + (y + dy);
                    if (seen.has(k)) return;
                    $gamePlayer.locate(x, y);
                    if ($gamePlayer.canPass(x, y, d)) { seen.add(k); q.push([x + dx, y + dy]); }
                });
            }
            const near = e => [[0, 0], [0, 1], [0, -1], [1, 0], [-1, 0]].some(([dx, dy]) => seen.has((e.x + dx) + ',' + (e.y + dy)));
            const things = $gameMap.events().filter(e => /^(Gather:|The |Smoke|First View|Wanderer)/.test(e.event().name));
            return { north: [19, 20, 21, 22].some(x => seen.has(x + ',0')), unreachable: things.filter(e => !near(e)).map(e => e.event().name).join(', '), n: things.length };
        });
        t.ok(r.north, 'from the channels to the north exit, on foot');
        t.eq(r.unreachable, '', 'every lesson, gathering spot and the lizard can be reached (' + r.n + ')');
    },

    "the greening: 'smoke' teaches Spiritual Writhe; the first view teaches 'home', once": async (h, t) => {
        await start(h, 20, 28);
        await h.eval(() => $gameMap.events().find(e => e.event().name.startsWith('Smoke Above')).start());
        await h.pumpMessages(80);
        await h.eval(() => { window.__said = []; const add = Game_Message.prototype.add; Game_Message.prototype.add = function(s) { window.__said.push(s); return add.call(this, s); }; });
        await h.eval(() => $gameMap.events().find(e => e.event().name.startsWith('First View')).start());
        await h.pumpMessages(80);
        const r = await h.eval(() => ({ smoke: SmokingIsle.Journal.knowsWord('smoke'), writhe: $gameActors.actor(1).isLearnedSkill(586),
            home: SmokingIsle.Journal.knowsWord('home'), said: window.__said.join(' | '), bgm: (AudioManager._currentBgm || {}).name }));
        t.ok(r.smoke && r.writhe, "'smoke', and the Ghost learns Spiritual Writhe");
        t.ok(r.home, "'home' learned at the first view");
        t.ok(/home/.test(r.said) && /singing/.test(r.said), 'Lasa names it, and hears the singing');
        t.eq(r.bgm, 'Grief', 'the lament drifts in');
        await h.eval(() => { window.__said = []; $gameMap.events().filter(e => e.event().name.startsWith('First View'))[2].start(); });
        await h.pumpMessages(20);
        t.eq(await h.eval(() => window.__said.length), 0, 'the other tiles of the gap stay quiet afterwards');
    },
};
