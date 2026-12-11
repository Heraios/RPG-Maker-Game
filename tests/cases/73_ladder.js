// Ladder the goat: an AI ally (Acts 1-2) who won't take orders, only bribes ("Here, Goat!", paid in food).
module.exports = {
    'Ladder: his own moves, bribes not orders, and the Ghost has no hands': async (h, t) => {
        await h.battle();
        const r = await h.eval(() => {
            const A = id => $gameActors.actor(id), SK = n => $dataSkills.find(s => s && s.name === n), IT = n => $dataItems.find(i => i && i.name === n),
                  ST = n => SmokingIsle.Ailments.stateByName(n), out = {};
            $gameParty._actors = [1, 4, 3, 12, 15]; $gameParty.battleMembers().forEach(a => a.onBattleStart && a.recoverAll());
            const ghost = A(1), lasa = A(4), sib = A(3), pat = A(12), lad = A(15), enemy = $gameTroop.members()[0];
            out.pseudo = $gameParty.pseudoBattleMembers().map(a => a.name()).join(',');
            const plan = () => { lad.makeActions(); const a = lad.action(0); return a && a.item() ? a.item().name : 'guard'; };
            const free = new Set(); for (let i = 0; i < 80; i++) free.add(plan());
            out.free = [...free].sort().join(',');
            // the bribe: Lasa and Sib can offer one, the Ghost can't hold anything
            const goat = SK('Here, Goat!');
            out.hands = [lasa, sib, ghost].map(a => a.skills().includes(goat)).join('/');
            $gameParty.items().filter(SmokingIsle.PseudoMember.isTreat).forEach(i => $gameParty.loseItem(i, 99));
            out.noTreat = lasa.canUse(goat);
            $gameParty.gainItem(IT('Dried Figs'), 2);
            out.treat = lasa.canUse(goat);
            const order = (who, n, target) => { const x = new Game_Action(who); x.setSkill(SK(n).id); target.clearResult(); x.apply(target); };
            pat._siOrder = null;
            order(lasa, 'Here, Goat!', enemy);
            out.figsLeft = $gameParty.numItems(IT('Dried Figs'));
            out.patIgnores = !pat._siOrder;
            lad.makeActions(); out.bribed = lad.action(0).item().name + '@' + lad.action(0)._targetIndex;
            // a netted friend first
            lasa.addState(ST('Entangled')); order(lasa, 'Here, Goat!', enemy); lad.makeActions();
            out.chew = lad.action(0).item().name + '>' + lad.action(0).makeTargets()[0].name();
            lad.action(0).apply(lasa); out.freed = !lasa.isStateAffected(ST('Entangled'));
            // on his own he still frees a netted friend first
            sib.addState(ST('Entangled')); out.priority = plan(); sib.removeState(ST('Entangled'));
            // orders for Patience don't reach him; Heel doesn't either
            lad._siOrder = null; order(sib, "Sic 'Em!", enemy); out.sicIgnored = !lad._siOrder;
            order(sib, 'Heel, Girl!', sib); out.heelIgnored = !lad.isStateAffected(6) && pat.isStateAffected(6);
            // Climb: up high (flying), not again while there; Headbutt from up high hits twice as hard and brings him down
            lad.useItem(SK('Climb')); const climb = new Game_Action(lad); climb.setSkill(SK('Climb').id); climb.apply(lad);
            out.up = lad.isStateAffected(ST('Up High')) && SmokingIsle.Ranged.isFlying(lad);
            out.climbAgain = lad.canUse(SK('Climb'));
            const rnd = Math.random; Math.random = () => 0.5;
            const hb = new Game_Action(lad); hb.setSkill(SK('Headbutt').id);
            const high = hb.makeDamageValue(enemy, false);
            lad.removeState(ST('Up High')); const low = hb.makeDamageValue(enemy, false); Math.random = rnd;
            out.ratio = Math.round(high / low * 10) / 10;
            lad.addState(ST('Up High')); enemy.setHp(enemy.mhp); hb.apply(enemy); out.down = !lad.isStateAffected(ST('Up High'));
            // he shares Patience's gear: the same four slots, the same items
            const AR = n => $dataArmors.find(a => a && a.name === n);
            out.slots = lad.equipSlots().map((e, i) => lad.equipSlotName(i)).join(',');
            $gameParty.gainItem(AR('Silver Bell'), 1); $gameParty.gainItem(AR('Hide Booties'), 1);
            lad.changeEquip(lad.slotOfType(19), AR('Silver Bell')); lad.changeEquip(lad.slotOfType(18), AR('Hide Booties'));
            out.worn = lad.equips().filter(Boolean).map(e => e.name).join(',');
            out.canWear = lad.canEquip(AR('Medicine Pack')) && !sib.canEquip(AR('Silver Bell'));
            // he never counts toward defeat
            [ghost, lasa, sib].forEach(a => a.addState(a.deathStateId())); out.lost = $gameParty.isAllDead();
            return out;
        });
        t.eq(r.pseudo, 'Patience,Ladder', 'Ladder fights beside the party without taking a slot');
        t.eq(r.free, 'Chew,Climb,Headbutt', 'left alone: Headbutt, Chew, Climb');
        t.eq(r.hands, 'true/true/false', 'anyone with hands can bribe him; the Ghost cannot');
        t.ok(!r.noTreat && r.treat, 'no food in the bag, no bribe');
        t.eq(r.figsLeft, 1, 'a bribe costs one treat');
        t.ok(r.patIgnores, "a bribe doesn't reach Patience");
        t.eq(r.bribed, 'Headbutt@0', 'bribed: he Headbutts the enemy picked');
        t.eq(r.chew, 'Chew Free>Lasa', 'bribed with a friend netted: he chews them free first');
        t.ok(r.freed, 'Chew Free takes the net off');
        t.eq(r.priority, 'Chew Free', 'on his own, a netted friend comes first too');
        t.ok(r.sicIgnored && r.heelIgnored, "orders and Heel are Patience's; Ladder ignores them");
        t.ok(r.up && !r.climbAgain, 'Climb: up high (flying), and not again while up there');
        t.ok(r.ratio >= 1.7 && r.ratio <= 2.2, 'Headbutt from up high: about twice as hard (' + r.ratio + 'x, after defence)');
        t.ok(r.down, '...and it brings him down');
        t.ok(r.lost, "he doesn't keep the battle going on his own");
        t.eq(r.slots, 'Collar,Pack,Booties,Bell', "Patience's four slots");
        t.eq(r.worn, 'Hide Booties,Silver Bell', 'he wears her gear');
        t.ok(r.canWear, 'animal gear: Patience and Ladder only');
    },

    'map 1: after the goat lesson, Ladder follows': async (h, t) => {
        await h.page.goto(h.base + '/index.html');
        await h.page.waitForFunction(() => window.SceneManager && SceneManager._scene instanceof Scene_Title && SceneManager._sceneStarted, null, { timeout: 60000 });
        await h.page.evaluate(() => { Object.assign($dataSystem, { startMapId: 1, startX: 20, startY: 22 }); SceneManager._scene.commandNewGame(); });
        await h.page.waitForFunction(() => SceneManager._scene instanceof Scene_Map && SceneManager._sceneStarted && $gameMap.mapId() === 1, null, { timeout: 30000 });
        await h.eval(() => {
            $gameParty._actors = [1, 4]; $gameVariables.setValue(5, 30);
            $gameMap.events().forEach(e => { if (e.page() && e.page().trigger >= 3) $gameSelfSwitches.setValue([1, e.eventId(), 'A'], true); });
            $gameMap.refresh();
            $gameMap.events().find(e => e.event().name.startsWith('Ladder the goat')).start();
        });
        await h.pumpMessages(60);
        const r = await h.eval(() => {
            $gameMap.refresh();
            const ev = $gameMap.events().find(e => e.event().name.startsWith('Ladder the goat'));
            return { party: $gameParty.allMembers().map(a => a.name()).join(','), goat: SmokingIsle.Journal.knowsWord('goat'), sprite: ev.characterName() };
        });
        t.ok(r.goat, "'goat' learned");
        t.eq(r.party, '???,Lasa,Ladder', 'Ladder joins (an AI ally)');
        t.eq(r.sprite, '', "his map sprite goes: he's with you now");
    },
};
