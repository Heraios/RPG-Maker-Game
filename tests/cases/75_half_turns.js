// Half turns, starting states and Ion Wind (SI_ElementalStates): making extra turns less rare.
module.exports = {
    'half turns: a first-tier clear or a critical hit; a second-tier clear is still a full extra turn': async (h, t) => {
        await h.battle();
        const r = await h.eval(() => {
            const sib = $gameActors.actor(3), E = SmokingIsle.ElementalStates;
            const e = new Game_Enemy(11, 0, 0); $gameTroop._enemies.push(e); e.addParam(0, 500); e.setHp(e.mhp);
            const cast = (id, crit) => {
                e.clearResult(); sib._siExtraTurn = sib._siHalfTurn = false;
                const a = new Game_Action(sib); a.setSkill(id);
                if (crit !== undefined) { a.itemCri = () => crit ? 1 : 0; a.itemHit = () => 1; a.itemEva = () => 0; }
                a.apply(e); return (sib._siExtraTurn ? 'extra' : sib._siHalfTurn ? 'half' : 'none');
            };
            const out = {};
            e.clearStates(); e.addState(72); out.base = cast(416, false);                 // water on Smoldering
            e.clearStates(); e.addState(73); out.upgraded = cast(416, false);             // water on Enflamed
            e.clearStates(); out.nothing = cast(416, false);
            e.clearStates(); out.crit = cast(74, true);                                   // a critical Quick Jab
            e.clearStates(); out.noCrit = cast(74, false);
            // the cost at the turn's end
            const end = (flag, cost) => {
                BattleManager._ctbActive = sib; sib[flag] = true; BattleManager._ctbCost = cost;
                const orig = BattleManager._logWindow.push; BattleManager._logWindow.push = () => {};
                let seen; const set = sib.setCtbDistance; sib.setCtbDistance = c => { seen = c; };
                BattleManager.endTurn(); sib.setCtbDistance = set; BattleManager._logWindow.push = orig;
                return seen;
            };
            out.costs = [end('_siHalfTurn', 100), end('_siHalfTurn', 60), end('_siExtraTurn', 100), end('_siHalfTurn', 0)].join(',');
            out.flagsCleared = !sib._siHalfTurn && !sib._siExtraTurn;
            // Spirit Surge: base states only -> half; a second tier -> extra
            const A = SmokingIsle.Ailments;
            e.clearStates(); e.addState(74); out.surgeBase = A.spiritSurge(e);
            e.clearStates(); e.addState(75); out.surgeUp = A.spiritSurge(e);
            // enemies score a first-tier clear
            const T = SmokingIsle.Tactics; e.clearStates(); e.addState(72);
            out.tacticBase = T.elementValue($dataSkills[416], e).value; out.halfW = T.W.halfTurn;
            return out;
        });
        t.eq(r.base, 'half', 'water washing off Smoldering (first tier): a half turn');
        t.eq(r.upgraded, 'extra', 'water washing off Enflamed (second tier): an extra turn, as before');
        t.eq(r.nothing, 'none', 'just inflicting Wet: nothing');
        t.eq(r.crit + '/' + r.noCrit, 'half/none', 'a critical hit: a half turn');
        t.eq(r.costs, '50,30,0,0', 'a half turn halves the action\'s cost; an extra turn costs nothing');
        t.ok(r.flagsCleared, 'the flags clear at the end of the turn');
        t.eq(r.surgeBase + '/' + r.surgeUp, '1/2', 'Spirit Surge: base states only give a half turn, a second tier an extra');
        t.ok(r.tacticBase >= r.halfW, 'enemy tactics value a first-tier clear');
    },

    'starting states: <Enemy States:> on the map, <Start States:> on the enemy': async (h, t) => {
        await h.battle();
        const r = await h.eval(() => {
            const E = SmokingIsle.ElementalStates, e = $gameTroop.members()[0], out = {};
            out.parse = JSON.stringify(E.parseStarts('wet, smoldering 30%, nonsense'));
            const note = $dataMap ? $dataMap.note : null; if (!$dataMap) window.$dataMap = { note: '' };
            $dataMap.note = '<Enemy States: disoriented>';
            const enemyNote = e.enemy().note; e.enemy().note = enemyNote + '<Start States: wet>';
            e.clearStates(); BattleManager.startBattle();
            out.both = e.states().map(s => s.name).filter(n => n === 'Wet' || n === 'Disoriented').sort().join(',');
            $dataMap.note = '<Enemy States: disoriented 0%>'; e.enemy().note = enemyNote; e.clearStates(); BattleManager.startBattle();
            out.zero = e.isStateAffected(78);
            $dataMap.note = note === null ? '' : note;
            const map = id => JSON.parse(require('fs').readFileSync('data/Map00' + id + '.json')).note;
            return out;
        });
        t.eq(r.parse, '[{"name":"wet","chance":100},{"name":"smoldering","chance":30}]', 'the note parses; unknown names are skipped');
        t.eq(r.both, 'Disoriented,Wet', 'map and enemy starting states both apply');
        t.eq(r.zero, false, 'a 0% chance never applies');
        const fs = require('fs'), path = require('path');
        const note = id => JSON.parse(fs.readFileSync(path.join(__dirname, '../../Smoking Isle/data/Map00' + id + '.json'))).note;
        t.eq(note(2) + ' ' + note(3), '<Enemy States: disoriented 30%> <Enemy States: disoriented 30%>', 'lava-country fights start some enemies dazed by the fumes');
    },

    'Ion Wind: voltaic air; states last 4 turns': async (h, t) => {
        await h.battle();
        const r = await h.eval(() => {
            const sib = $gameActors.actor(3), sk = $dataSkills[362];
            const e = new Game_Enemy(11, 0, 0); $gameTroop._enemies.push(e); e.addParam(0, 500); e.setHp(e.mhp);
            const learns = [2, 3, 5, 6, 7, 13].every(c => $dataClasses[c].learnings.some(l => l.skillId === 362));
            const cast = () => { e.clearResult(); sib._siExtraTurn = sib._siHalfTurn = false; const a = new Game_Action(sib); a.setSkill(362); a.apply(e); };
            e.clearStates(); cast(); const plain = e.states().map(s => s.name).join(',');
            e.clearStates(); e.addState(75); cast(); const sodden = e.states().map(s => s.name).sort().join(',') + (sib._siExtraTurn ? '+EXTRA' : '');
            return { name: sk.name, note: sk.note.replace(/\n/g, ' '), learns, plain, sodden, hp: e.hp === e.mhp,
                     turns: [72, 73, 74, 75, 76, 77, 78, 79].map(i => $dataStates[i].maxTurns).join('') };
        });
        t.eq(r.name, 'Ion Wind', 'skill 362 is Ion Wind');
        t.eq(r.note, '<Requires Move: voltaic> <Charge Cost: 1> <Elemental: air>', 'a voltaic technique, air in the cycle, 1 charge');
        t.ok(r.learns, 'every class with Fire Wire can learn it');
        t.eq(r.plain, 'Disoriented', 'it leaves a target Disoriented');
        t.eq(r.sodden, 'Chilled,Disoriented+EXTRA', 'it blows Sodden off into Chilled: an extra turn');
        t.ok(r.hp, 'it does no damage');
        t.eq(r.turns, '44444444', 'the base and second-tier states last 4 turns');
    },
};
