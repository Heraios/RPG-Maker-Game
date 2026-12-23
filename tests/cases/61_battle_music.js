// Battle music (SI_BattleMusic): bosses play their themes; other fights by what the party is fighting.
const fs = require('fs'), path = require('path');

module.exports = {
    'battle music': async (h, t) => {
        await h.newGame();
        const r = await h.eval(() => {
            const M = SmokingIsle.BattleMusic, out = {};
            const pick = id => { $gameTroop.setup(id); return M.choose(); };
            out.troops = {};
            [1, 8, 9, 11, 14, 22, 39, 40, 26, 27, 29, 30].forEach(id => { out.troops[id] = pick(id); });
            // a map note changes the ordinary fights, not the bosses
            const note = $dataMap.note;
            $dataMap.note = '<Battle BGM: Battle_Spirits>';
            out.noteWild = pick(1); out.noteBoss = pick(30);
            $dataMap.note = note;
            // an area with its own battle theme: the map's music decides (day or night); Seafarers and bosses still win
            const auto = $dataMap.autoplayBgm, bgm = $dataMap.bgm;
            $dataMap.autoplayBgm = true; $dataMap.bgm = { name: 'Salt_Marsh', volume: 90, pitch: 100, pan: 0 };
            out.area = [1, 39, 14, 30].map(pick).join(' ');
            $dataMap.bgm = { name: 'Salt_Marsh_Night', volume: 90, pitch: 100, pan: 0 }; out.areaNight = pick(63);
            $dataMap.bgm = { name: 'Lava_Tubes', volume: 90, pitch: 100, pan: 0 }; out.tubes = pick(8) + ' ' + pick(20);
            $dataMap.bgm = { name: 'Lava_Tube_Country_Night', volume: 90, pitch: 100, pan: 0 }; out.country = pick(1);
            $dataMap.bgm = { name: 'Grasslands_Night', volume: 90, pitch: 100, pan: 0 }; out.grass = pick(7);
            $dataMap.bgm = { name: 'Laurel_Forest', volume: 90, pitch: 100, pan: 0 }; out.laurel = pick(2) + ' ' + pick(9);
            out.highlands = ['Alpine_Forest', 'Idekeu_Night', 'Chafakeu'].map(n => { $dataMap.bgm = { name: n, volume: 90, pitch: 100, pan: 0 }; return pick(17); }).join(' ');
            out.own = ['Sea_Cliffs', 'Volcanic_Desert_Night', 'Snowy_Peak', 'Crater_Lake'].map(n => { $dataMap.bgm = { name: n, volume: 90, pitch: 100, pan: 0 }; return pick(17); }).join(' ');
            $dataMap.bgm = { name: 'Beach', volume: 90, pitch: 100, pan: 0 }; out.shore = pick(6) + ' ' + pick(14);
            $dataMap.bgm = { name: 'Zonfahare', volume: 90, pitch: 100, pan: 0 }; out.noArea = pick(39);
            $dataMap.autoplayBgm = auto; $dataMap.bgm = bgm;
            let swoosh = 0; const keepSe = AudioManager.playStaticSe; AudioManager.playStaticSe = () => { swoosh++; };
            SoundManager.playBattleStart(); AudioManager.playStaticSe = keepSe; out.swoosh = swoosh;
            // leaving the field: the field music fades (not a dead stop), the battle track starts at once
            const auto2 = $dataMap.autoplayBgm, bgm2 = $dataMap.bgm, AM = AudioManager, log = [];
            $dataMap.autoplayBgm = true; $dataMap.bgm = { name: 'Salt_Marsh', volume: 90, pitch: 100, pan: 0 };
            $gameTroop.setup(1);
            const keepPlay = AM.playBgm, keepStop = AM.stopBgm;
            AM._bgmBuffer = { fadeOut: s => log.push('fade ' + s), stop: () => log.push('stopped'), seek: () => 12.5, isPlaying: () => true };
            AM._currentBgm = { name: 'Salt_Marsh', volume: 90, pitch: 100, pan: 0 };
            AM.playBgm = bgm => { log.push('play ' + bgm.name); };
            AM.stopBgm = function() { if (this._bgmBuffer) log.push('dead stop'); this._bgmBuffer = null; this._currentBgm = null; };
            Scene_Map.prototype.stopAudioOnBattleStart.call({});
            AM.playBgm = keepPlay; AM.stopBgm = keepStop; AM._bgmBuffer = null; AM._currentBgm = null;
            out.contact = log.join(', ');
            $dataMap.autoplayBgm = auto2; $dataMap.bgm = bgm2;
            // ordinary fights end on the short victory, bosses (and an event's choice) on the full one
            $gameTroop.setup(1); out.winWild = M.victoryMe().name;
            $gameTroop.setup(27); out.winBoss = M.victoryMe().name;
            $gameSystem.setVictoryMe({ name: 'Item_Isle', volume: 90, pitch: 100, pan: 0 });
            $gameTroop.setup(1); out.winEvent = M.victoryMe().name;
            $gameSystem.setVictoryMe($dataSystem.victoryMe);
            out.shortVictory = M.shortVictory;
            // an event's own choice wins
            $gameSystem.setBattleBgm({ name: 'Grief', volume: 90, pitch: 100, pan: 0 });
            out.event = pick(30);
            $gameSystem.setBattleBgm($dataSystem.battleBgm);
            // and it really plays (at the database's volume)
            const keep = AudioManager.playBgm; let played = null;
            AudioManager.playBgm = bgm => { played = bgm.name + ' ' + bgm.volume; };
            $gameTroop.setup(39); BattleManager.playBattleBgm();
            AudioManager.playBgm = keep;
            out.played = played; out.volume = $dataSystem.battleBgm.volume;
            out.tracks = Object.values(M.bosses).concat(M.rules.map(x => x.track), M.factions.map(x => x.track), Object.values(M.areas), [$dataSystem.battleBgm.name]);
            return out;
        });
        const T = r.troops;
        t.eq(T[1], 'Battle_Wild', 'wild boars: Battle_Wild');
        t.eq(T[8], 'Battle_Spirits', 'the Children of the Caves (fae): Battle_Spirits');
        t.eq(T[9], 'Battle_Spirits', 'forest imps: Battle_Spirits');
        t.eq(T[22], 'Battle_Spirits', 'restless bones (spirits): Battle_Spirits');
        t.eq(T[11], 'Battle_Ancients', 'the Owls of Ill Omen: Battle_Ancients');
        t.eq(T[39], 'Battle_Ancients', 'Marsh Hags (Builder remnants): Battle_Ancients');
        t.eq(T[40], 'Battle_Ancients', 'Stonemen: Battle_Ancients');
        t.eq(T[14], 'Battle_Seafarers', 'Seafarer marines: Battle_Seafarers');
        t.eq(T[26], 'Boss_Daughter_Wells', 'boss: the Daughter of the Wells');
        t.eq(T[27], 'Boss_Great_Boar', 'boss: the Great Boar');
        t.eq(T[29], 'Boss_Lady_Woods', 'boss: the Lady of the Woods');
        t.eq(T[30], 'Boss_Parl', 'boss: Parl');
        t.eq(r.noteWild + '/' + r.noteBoss, 'Battle_Spirits/Boss_Parl', 'a <Battle BGM> map note changes ordinary fights, not bosses');
        t.eq(r.event, 'Grief', 'music an event chose for the battle wins');
        t.eq(r.played, 'Battle_Ancients ' + r.volume, 'the battle really plays it, at the database volume');
        t.eq(r.area, 'Battle_Salt_Marsh Battle_Salt_Marsh Battle_Seafarers Boss_Parl', 'in the salt marsh: boars and Hags fight to the marsh\'s battle theme; marines and bosses keep theirs');
        t.eq(r.areaNight, 'Battle_Salt_Marsh', 'the night version of the area counts too');
        t.eq(r.tubes, 'Battle_Lava_Tubes Battle_Lava_Tubes', 'in the lava tubes, the Children of the Caves and the bats alike fight to the tubes\' theme');
        t.eq(r.country, 'Battle_Lava_Tube_Country', 'the lava-tube country has its own (by night too)');
        t.eq(r.grass, 'Battle_Grasslands', 'the grasslands (by night too): Battle_Grasslands');
        t.eq(r.laurel, 'Battle_Laurel_Forest Battle_Laurel_Forest', 'the laurel forest: boars and imps alike fight to Battle_Laurel_Forest');
        t.eq(r.highlands, 'Battle_Highlands Battle_Highlands Battle_Highlands', 'the alpine forest, Idekeu (at night too) and Chafakeu share Battle_Highlands');
        t.eq(r.own, 'Battle_Sea_Cliffs Battle_Volcanic_Desert Battle_Snowy_Peak Battle_Crater_Lake', 'the cliffs, the desert (at night too), the peak and the crater lake each have their own');
        t.eq(r.shore, 'Battle_Shore Battle_Seafarers', 'the beach: Battle_Shore (Seafarer marines still bring their own)');
        t.eq(r.noArea, 'Battle_Ancients', 'a map with no area battle theme falls back to the enemy kind');
        t.eq(r.swoosh, 0, 'the battle-start sound effect is muted (the track\'s jingle replaces it)');
        t.eq(r.contact, 'fade 0.25, play Battle_Salt_Marsh', 'the field music fades over a quarter second and the battle track starts at once');
        t.eq(r.winWild + ' / ' + r.winBoss, 'Victory_Short / Victory_Isle', 'ordinary fights end on the short victory jingle, bosses on the full one');
        t.eq(r.winEvent, 'Item_Isle', 'a victory jingle an event chose wins');
        t.ok(['.ogg', '.m4a'].every(x => fs.existsSync(path.join(__dirname, '..', '..', 'Smoking Isle', 'audio', 'me', r.shortVictory + x))), 'the short victory jingle is in audio/me');
        const bgm = path.join(__dirname, '..', '..', 'Smoking Isle', 'audio', 'bgm');
        const missing = [...new Set(r.tracks)].filter(n => !['.ogg', '.m4a'].every(x => fs.existsSync(path.join(bgm, n + x))));
        t.eq(missing.join(', '), '', 'every battle track is in audio/bgm (.ogg and .m4a)');
    },
    'minibosses play their area\'s fiercer battle theme': async (h, t) => {
        await h.newGame();
        const r = await h.eval(() => {
            const M = SmokingIsle.BattleMusic, out = {};
            const pick = id => { $gameTroop.setup(id); return M.choose(); };
            const auto = $dataMap.autoplayBgm, bgm = $dataMap.bgm, keepList = M.minibosses;
            $dataMap.autoplayBgm = true; $dataMap.bgm = { name: 'Sea_Cliffs_Night', volume: 90, pitch: 100, pan: 0 };
            out.ordinary = pick(1);
            M.minibosses = [1]; out.listed = pick(1) + ' ' + M.victoryMe().name;
            M.minibosses = [];
            const enemy = $dataEnemies[$dataTroops[1].members[0].enemyId], meta = enemy.meta;
            enemy.meta = Object.assign({}, meta, { Miniboss: true });
            out.noted = pick(1);
            $dataMap.bgm = { name: 'Alpine_Forest', volume: 90, pitch: 100, pan: 0 }; out.shared = pick(1);
            $dataMap.bgm = { name: 'Zonfahare', volume: 90, pitch: 100, pan: 0 }; out.noArea = pick(1);
            enemy.meta = meta;
            $gameTroop.setup(1); out.after = M.victoryMe().name + ' ' + M.isMiniboss();
            M.minibosses = keepList; $dataMap.autoplayBgm = auto; $dataMap.bgm = bgm;
            out.areas = Object.keys(M.areas).map(k => M.areas[k]).filter((v, i, a) => a.indexOf(v) === i);
            return out;
        });
        t.eq(r.ordinary, 'Battle_Sea_Cliffs', 'an ordinary fight on the cliffs (at night) plays the cliffs\' battle theme');
        t.eq(r.listed, 'Miniboss_Sea_Cliffs Victory_Isle', 'a troop in Miniboss Troops plays the fiercer version, and ends on the full victory jingle');
        t.eq(r.noted, 'Miniboss_Sea_Cliffs', 'so does a troop with a <Miniboss> enemy');
        t.eq(r.shared, 'Miniboss_Highlands', 'an area that shares a battle theme shares its miniboss version too');
        t.eq(r.noArea, 'Battle_Wild', 'with no area battle theme, a miniboss plays the usual music');
        t.eq(r.after, 'Victory_Short false', 'ordinary fights still end on the short jingle');
        const bgmDir = path.join(__dirname, '..', '..', 'Smoking Isle', 'audio', 'bgm');
        const missing = [];
        r.areas.forEach(n => [n, n.replace(/^Battle_/, 'Miniboss_')].forEach(m => ['.ogg', '.m4a'].forEach(x => { if (!fs.existsSync(path.join(bgmDir, m + x))) missing.push(m + x); })));
        t.eq(missing.join(', '), '', 'every area battle theme and its miniboss version is in audio/bgm (.ogg and .m4a)');
    },
    'talking switches to the Talk version at the same spot': async (h, t) => {
        await h.newGame();
        const r = await h.eval(() => {
            const M = SmokingIsle.BattleMusic, AM = AudioManager, out = {}, log = [];
            const fake = tag => ({ tag, ready: true, isReady() { return this.ready; }, seek: () => 42.5,
                play: (loop, at) => log.push(tag + ' play ' + at), fadeIn: d => log.push(tag + ' in ' + d),
                fadeOut: d => log.push(tag + ' out ' + d), stop: () => log.push(tag + ' stop'),
                addLoadListener(f) { this.wait = f; } });
            const keep = { create: AM.createBuffer, buf: AM._bgmBuffer, cur: AM._currentBgm, params: AM.updateBufferParameters };
            AM.createBuffer = (folder, name) => { log.push('load ' + name); return fake('talk'); };
            AM.updateBufferParameters = () => {};
            AM._bgmBuffer = fake('main');
            AM._currentBgm = { name: 'Battle_Lava_Tube_Country', volume: 90, pitch: 100, pan: 0 };
            M.prepareTalk(); out.prepared = log.splice(0).join(', ');
            M.startTalk(); M.startTalk(); out.start = log.splice(0).join(', ');
            M.stopTalk(); out.stop = log.splice(0).join(', ');
            M.startTalk(); log.splice(0);
            M.dropTalk(); out.drop = log.splice(0).join(', ') + ' ' + M.talk;
            AM._currentBgm = { name: 'Battle_Wild', volume: 90, pitch: 100, pan: 0 };
            M.prepareTalk(); M.startTalk(); out.none = log.splice(0).join(', ') + ' ' + M.talk;
            AM._currentBgm = { name: 'Miniboss_Lava_Tube_Country', volume: 90, pitch: 100, pan: 0 };
            M.prepareTalk(); M.talk.buffer.ready = false; M.startTalk(); out.waiting = log.splice(0).join(', ');
            M.talk.buffer.ready = true; M.talk.buffer.wait(); out.loaded = log.splice(0).join(', ');
            out.lash = SmokingIsle.Talk.lashOut.toString().indexOf('stopTalk') >= 0;
            M.dropTalk(); log.splice(0);
            // an event changing the music mid-fight (Meneswa's second phase): the new track's Talk version is loaded;
            // an event fading the music out takes a playing Talk version with it
            const inBattle = $gameParty.inBattle; $gameParty.inBattle = () => true;
            AM._currentBgm = { name: 'Boss_Meneswa', volume: 90, pitch: 100, pan: 0 }; M.prepareTalk(); M.startTalk(); log.splice(0);
            AM.fadeOutBgm(2); out.fade = log.splice(0).join(', ') + ' ' + M.talk;
            AM.playBgm({ name: 'Boss_Meneswa_Unmasked', volume: 90, pitch: 100, pan: 0 }); out.changed = log.filter(l => /^load/.test(l)).join(', ');
            out.changedTalk = M.talk && M.talk.name;
            $gameParty.inBattle = inBattle; M.dropTalk(); log.splice(0);
            AM.createBuffer = keep.create; AM._bgmBuffer = keep.buf; AM._currentBgm = keep.cur; AM.updateBufferParameters = keep.params;
            out.tracks = M.talkTracks.map(n => n + '_Talk');
            const areas = Object.keys(M.areas).map(k => M.areas[k]).filter((v, i, a) => a.indexOf(v) === i);
            out.noTalk = areas.concat(areas.map(n => n.replace(/^Battle_/, 'Miniboss_'))).filter(n => M.talkTracks.indexOf(n) < 0).join(', ');
            const bosses = Object.keys(M.bosses).map(k => M.bosses[k]).filter(n => /^(Boss_|Battle_)/.test(n));
            out.bossNoTalk = bosses.filter((v, i, a) => a.indexOf(v) === i && M.talkTracks.indexOf(v) < 0).join(', ');
            return out;
        });
        t.eq(r.prepared, 'load Battle_Lava_Tube_Country_Talk', 'the Talk version is loaded (silent) as the fight starts');
        t.eq(r.start, 'talk play 42.5, talk in 0.8, main out 0.8', 'talking fades into the Talk version at the same spot, once');
        t.eq(r.stop, 'talk out 0.8, main in 0.8', 'when someone is hurt, the full music fades back in');
        t.eq(r.drop, 'talk stop null', 'the end of the fight drops the Talk version');
        t.eq(r.none, ' null', 'a battle track with no Talk version just keeps playing');
        t.eq(r.waiting, 'load Miniboss_Lava_Tube_Country_Talk', 'a Talk version still loading waits...');
        t.eq(r.loaded, 'talk play 42.5, talk in 0.8, main out 0.8', '...and switches in as soon as it is ready');
        t.ok(r.lash, 'an enemy lashing out brings the full music back');
        t.eq(r.fade, 'talk out 2, main out 2 null', "an event's Fadeout BGM fades the Talk version out too");
        t.eq(r.changed, 'load Boss_Meneswa_Unmasked, load Boss_Meneswa_Unmasked_Talk', "an event's Play BGM mid-fight loads the new track's Talk version");
        t.eq(r.changedTalk, 'Boss_Meneswa_Unmasked_Talk', '...ready for the next talk');
        t.eq(r.noTalk, '', 'every area battle theme and its miniboss version has a Talk version');
        t.eq(r.bossNoTalk, '', 'every boss theme (and the Seafarers\' battle theme) has a Talk version');
        const bgmDir = path.join(__dirname, '..', '..', 'Smoking Isle', 'audio', 'bgm');
        const missing = [];
        r.tracks.forEach(n => ['.ogg', '.m4a'].forEach(x => { if (!fs.existsSync(path.join(bgmDir, n + x))) missing.push(n + x); }));
        t.eq(missing.join(', '), '', 'every Talk version is in audio/bgm (.ogg and .m4a)');
    },
};
