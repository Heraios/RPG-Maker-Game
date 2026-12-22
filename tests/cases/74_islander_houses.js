// Islander houses: tileset 4 "Islander Town" (art/isle_houses.py, lore.md "Houses").
module.exports = {
    'Islander Town tileset: its sheets load and the new tiles block': async (h, t) => {
        await h.newGame();
        const r = await h.page.evaluate(async () => {
            const ts = $dataTilesets[4];
            const load = n => new Promise(res => { const b = ImageManager.loadTileset(n); b.addLoadListener(() => res(b.width + 'x' + b.height)); });
            const f = ts.flags, out = { name: ts.name, names: ts.tilesetNames.join(','), a3: await load('Isle-A3'), e: await load('Isle-E') };
            out.wall = [0, 5, 10, 15].every(m => (f[768 + m] & 0x0F) === 0x0F);
            out.ends = [16, 17, 18, 19, 40, 43].every(i => (f[768 + i] & 0x0F) === 0x0F);
            out.empty = (f[768 + 100] & 0x10) === 0x10;
            out.a3flags = [50, 58, 62, 63].every(k => f[2048 + k * 48] === $dataTilesets[1].flags[2048 + k * 48]);
            out.used = $dataMapInfos.filter(Boolean).length;
            return out;
        });
        t.eq(r.name, 'Islander Town', 'tileset 4 is Islander Town');
        t.eq(r.names, 'Ext-A1,Ext-A2,Isle-A3,Ext-A4,Ext-A5,Ext-B,Ext-C,Int-B,Isle-E', 'Exterior with Isle-A3 and Isle-E');
        t.eq(r.a3 + ' ' + r.e, '768x384 768x768', 'both sheets load at full size');
        t.ok(r.wall && r.ends, 'the low wall and the paenga ends block');
        t.ok(r.empty, 'empty E cells pass under (drawn above, as stock)');
        t.ok(r.a3flags, 'the recoloured roofs and walls keep Exterior\'s flags');
    },
};
