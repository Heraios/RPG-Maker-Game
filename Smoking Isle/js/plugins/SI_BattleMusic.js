//=============================================================================
// SI_BattleMusic.js
//=============================================================================

/*:
 * @plugindesc Smoking Isle: battle music. Each fight picks its own music: bosses
 * their themes, and the rest by what they're fighting (spirits, Seafarers...).
 * @author Smoking Isle
 *
 * @param Boss Music
 * @desc Troop number and track, for boss fights.
 * @default 26 Boss_Daughter_Wells, 27 Boss_Great_Boar, 29 Boss_Lady_Woods, 30 Boss_Parl, 50 Boss_Lady_Woods
 *
 * @param Miniboss Troops
 * @desc Troop numbers for minibosses (tough fights that aren't bosses): they
 * play their area's fiercer battle theme. An enemy's <Miniboss> note does the same.
 * @default
 *
 * @param Area Tracks
 * @desc Area music that has a battle theme: Salt_Marsh plays Battle_Salt_Marsh;
 * Idekeu > Highlands shares Battle_Highlands. Night versions count too.
 * @default Salt_Marsh, Lava_Tubes, Lava_Tube_Country, Grasslands, Laurel_Forest, Alpine_Forest > Highlands, Idekeu > Highlands, Chafakeu > Highlands, Snowy_Peak, Beach > Shore, Sea_Cliffs, Volcanic_Desert, Crater_Lake
 *
 * @param Talk Versions
 * @desc Battle tracks that have a Talk version (the same name with _Talk on the
 * end). While the party talks, the music switches to it at the same spot.
 * @default Battle_Lava_Tube_Country, Miniboss_Lava_Tube_Country, Battle_Lava_Tubes, Miniboss_Lava_Tubes, Battle_Salt_Marsh, Miniboss_Salt_Marsh, Battle_Grasslands, Miniboss_Grasslands, Battle_Laurel_Forest, Miniboss_Laurel_Forest, Battle_Highlands, Miniboss_Highlands, Battle_Shore, Miniboss_Shore, Battle_Sea_Cliffs, Miniboss_Sea_Cliffs, Battle_Volcanic_Desert, Miniboss_Volcanic_Desert, Battle_Snowy_Peak, Miniboss_Snowy_Peak, Battle_Crater_Lake, Miniboss_Crater_Lake, Boss_Great_Boar, Boss_Parl, Boss_Daughter_Wells, Boss_Lady_Woods, Boss_Meneswa, Boss_Meneswa_Unmasked, Battle_Seafarers
 *
 * @param Talk Fade
 * @desc Seconds for the switch between the battle music and its Talk version.
 * @default 0.8
 *
 * @param Faction Music
 * @desc Enemies whose music beats the area's (an army, not part of a place).
 * Same form as Kind Music.
 * @default seafarer/soldier/sailor = Battle_Seafarers
 *
 * @param Kind Music
 * @desc For maps with no area battle theme. Rules in order, the first that
 * matches wins: enemy tags or names (separated by /), = and the track; rules separated by ;
 * @default builder/Owl of Ill Omen = Battle_Ancients; spirit/fae = Battle_Spirits
 *
 * @param Start On Contact
 * @desc true: the battle music (and its jingle) starts the moment the fight
 * begins, on the first flash. false: halfway through the flash, as RPG Maker does.
 * @default true
 *
 * @param Field Fade
 * @desc Seconds for the field music to fade out as the battle music starts,
 * instead of stopping dead. 0 stops it dead.
 * @default 0.25
 *
 * @param Short Victory
 * @desc Victory jingle for ordinary fights (in audio/me). Boss fights, and
 * any victory jingle an event chose, play the database's (Victory_Isle).
 * Leave empty to always use the database's.
 * @default Victory_Short
 *
 * @param Mute Start Sound
 * @desc true: no "battle start" sound effect (each battle track opens with
 * its own jingle instead). false: play the database's sound as usual.
 * @default true
 *
 * @help
 * Place after SI_Talk (it reads the enemies' Talk Type and Talk Tags).
 *
 * When a battle starts, its music is chosen like this:
 *   1. If an event chose the battle music itself (Change Battle BGM, to
 *      something other than the database's default), that plays.
 *   2. A boss fight (its troop listed in Boss Music) plays its theme.
 *   3. A map note <Battle BGM: Battle_Spirits> makes every other fight on
 *      that map play that track.
 *   4. A Faction Music rule that matches an enemy in the troop (Seafarers
 *      bring their own music wherever they fight).
 *   5. The area's battle theme: if the map's own music is in Area Tracks
 *      (Salt_Marsh, or Salt_Marsh_Night), the fight plays Battle_Salt_Marsh:
 *      the same tune and key, so the battle grows out of the place.
 *      A miniboss plays the area's fiercer version instead (Miniboss_Salt_Marsh):
 *      the same theme, a semitone higher and a little faster, the drums
 *      busier, the pattern and the calls doubled an octave up. A fight is a
 *      miniboss if its troop is in Miniboss Troops, or any enemy in it has
 *      <Miniboss> in its note box.
 *   6. Otherwise the first Kind Music rule that matches any enemy in the
 *      troop: a word matches an enemy's Talk Type or Talk Tags (spirit, fae,
 *      builder...), or appears in its name (Owl of Ill Omen).
 *   7. Nothing matched: the database's battle music (Battle_Wild).
 * Every battle track starts with its own short jingle (its play-once intro).
 *
 * The switch from the field: the moment a fight begins, the field music
 * fades out over a quarter of a second (Field Fade) while the battle track
 * starts at once (Start On Contact), so the jingle's opening hit lands on the
 * first flash. After the fight the field music comes back where it left
 * off, as usual. Ordinary fights end on the Short Victory jingle; bosses and
 * minibosses on the full one.
 * Volume and pitch are the database battle music's own.
 *
 * Talking: a battle track listed in Talk Versions has a Talk version
 * (Battle_Lava_Tube_Country_Talk): the same music with the band holding its
 * breath (the drums and brass out, the pattern still going underneath) and a
 * conversation over it. It is loaded, silent, as the fight starts. The first
 * time anyone uses Talk, the battle music fades into it at the same spot, as if
 * the band had stopped playing; it stays while the talk is peaceful, across
 * turns. When anyone is hurt (the party hits an enemy, an enemy attacks or
 * lashes out), the full music comes back in at the same spot. Bosses,
 * minibosses and the Seafarers work the same way, if their track is listed.
 * If an event changes the music mid-fight (Play BGM: Meneswa's second phase),
 * the new track's Talk version is loaded at once; an event's Fadeout BGM fades
 * the Talk version out with it.
 *
 * Script call: SmokingIsle.BattleMusic.choose()  the track the current troop
 *              would get (for checking).
 */

var Imported = Imported || {};
Imported.SI_BattleMusic = true;

var SmokingIsle = SmokingIsle || {};
SmokingIsle.BattleMusic = SmokingIsle.BattleMusic || {};

(function($) {
    'use strict';

    var params = PluginManager.parameters('SI_BattleMusic');
    $.bosses = {};
    String(params['Boss Music'] || '').split(',').forEach(function(part) {
        var m = /(\d+)\s+(\S+)/.exec(part.trim());
        if (m) $.bosses[Number(m[1])] = m[2];
    });
    var parseRules = function(text) {
        return String(text || '').split(';').map(function(rule) {
            var bits = rule.split('=');
            if (bits.length < 2) return null;
            return { words: bits[0].split('/').map(function(w) { return w.trim().toLowerCase(); }).filter(Boolean), track: bits[1].trim() };
        }).filter(Boolean);
    };
    $.rules = parseRules(params['Kind Music']);
    $.factions = parseRules(params['Faction Music']);
    $.areas = {};                                        // area track -> its battle theme
    String(params['Area Tracks'] || '').split(',').forEach(function(entry) {
        var bits = entry.split('>').map(function(x) { return x.trim(); });
        if (bits[0]) $.areas[bits[0]] = 'Battle_' + (bits[1] || bits[0]);
    });
    $.minibosses = String(params['Miniboss Troops'] || '').split(/[\s,]+/).filter(Boolean).map(Number);
    $.talkTracks = String(params['Talk Versions'] || '').split(',').map(function(s) { return s.trim(); }).filter(Boolean);
    $.talkFade = Number(params['Talk Fade'] || 0.8);
    $.talk = null;                                        // { base, name, buffer, on }: the Talk version of this fight's music
    $.muteStart = String(params['Mute Start Sound'] || 'true') === 'true';
    $.onContact = String(params['Start On Contact'] || 'true') === 'true';
    $.fieldFade = Number(params['Field Fade'] || 0);
    $.shortVictory = String(params['Short Victory'] || '').trim();

    // The area battle theme for this map's music, or null.
    $.areaTrack = function() {
        if (!$dataMap || !$dataMap.autoplayBgm || !$dataMap.bgm) return null;
        var name = String($dataMap.bgm.name || '').replace(/_Night$/, '');
        return $.areas[name] || null;
    };

    // A miniboss: its troop listed in Miniboss Troops, or an enemy with a <Miniboss> note.
    $.isMiniboss = function() {
        if ($.minibosses.indexOf($gameTroop._troopId) >= 0) return true;
        return $gameTroop.members().some(function(e) { return !!(e.enemy && e.enemy().meta && e.enemy().meta.Miniboss); });
    };

    var defaultName = function() { return ($dataSystem.battleBgm && $dataSystem.battleBgm.name) || ''; };

    // What an enemy is, for the rules: its Talk Type and Tags, and its name.
    $.words = function(enemy) {
        var data = enemy.talkData ? enemy.talkData() : null;
        var kinds = (data && data.kinds) || [];
        return { kinds: kinds.map(function(k) { return String(k).toLowerCase(); }), name: enemy.name().toLowerCase() };
    };

    $.matches = function(rule, enemies) {
        return enemies.some(function(enemy) {
            var w = $.words(enemy);
            return rule.words.some(function(word) { return w.kinds.indexOf(word) >= 0 || w.name.indexOf(word) >= 0; });
        });
    };

    // The track for the current troop (a name), following the order in the help.
    $.choose = function() {
        var chosen = $gameSystem._battleBgm;
        if (chosen && chosen.name !== defaultName()) return chosen.name;
        var boss = $.bosses[$gameTroop._troopId];
        if (boss) return boss;
        var note = /<Battle BGM:\s*([^>]+)>/i.exec(($dataMap && $dataMap.note) || '');
        if (note) return note[1].trim();
        var enemies = $gameTroop.members();
        for (var f = 0; f < $.factions.length; f++) {
            if ($.matches($.factions[f], enemies)) return $.factions[f].track;
        }
        var area = $.areaTrack();
        if (area) return $.isMiniboss() ? area.replace(/^Battle_/, 'Miniboss_') : area;
        for (var i = 0; i < $.rules.length; i++) {
            if ($.matches($.rules[i], enemies)) return $.rules[i].track;
        }
        return chosen ? chosen.name : defaultName();
    };

    var _BattleManager_playBattleBgm = BattleManager.playBattleBgm;
    BattleManager.playBattleBgm = function() {
        var base = $gameSystem.battleBgm(), name = $.choose();
        if (!name || name === base.name) _BattleManager_playBattleBgm.call(this);
        else {
            AudioManager.playBgm({ name: name, volume: base.volume, pitch: base.pitch, pan: base.pan });
            AudioManager.stopBgs();
        }
        $.prepareTalk();
    };

    //-------------------------------------------------------------------------
    // Talking: the battle track's Talk version, switched to at the same spot
    //-------------------------------------------------------------------------
    $.talkName = function(name) { return name && $.talkTracks.indexOf(name) >= 0 ? name + '_Talk' : null; };

    // When the battle track starts: load its Talk version (silent, not playing), so the switch is instant.
    $.prepareTalk = function() {
        var bgm = AudioManager._currentBgm, name = bgm && $.talkName(bgm.name);
        if ($.talk && bgm && $.talk.base === bgm.name) return;
        $.dropTalk();
        if (name) $.talk = { base: bgm.name, name: name, buffer: AudioManager.createBuffer('bgm', name), on: false };
    };

    // Someone talks: the battle music fades into its Talk version at the same spot.
    $.startTalk = function() {
        var t = $.talk, bgm = AudioManager._currentBgm, main = AudioManager._bgmBuffer;
        if (!t || t.on || !bgm || !main || bgm.name !== t.base) return;
        t.on = true;
        var go = function() {
            if (!t.on || $.talk !== t || !AudioManager._bgmBuffer) return;
            AudioManager.updateBufferParameters(t.buffer, AudioManager._bgmVolume, bgm);
            t.buffer.play(true, AudioManager._bgmBuffer.seek());
            t.buffer.fadeIn($.talkFade);
            AudioManager._bgmBuffer.fadeOut($.talkFade);
        };
        if (t.buffer.isReady()) go(); else t.buffer.addLoadListener(go);
    };

    // Someone is hurt: the full battle music comes back in at the same spot.
    $.stopTalk = function() {
        var t = $.talk, bgm = AudioManager._currentBgm, main = AudioManager._bgmBuffer;
        if (!t || !t.on) return;
        t.on = false;
        t.buffer.fadeOut($.talkFade);
        setTimeout(function() { if (!t.on) t.buffer.stop(); }, $.talkFade * 1000 + 50);
        if (main && bgm && bgm.name === t.base) main.fadeIn($.talkFade);
    };

    // The fight is over (or its music changed): the Talk version goes.
    $.dropTalk = function() {
        if ($.talk) $.talk.buffer.stop();
        $.talk = null;
    };

    // An event changes the music mid-fight (Meneswa's second phase): get the new track's Talk version ready.
    var _AudioManager_playBgm = AudioManager.playBgm;
    AudioManager.playBgm = function(bgm, pos) {
        _AudioManager_playBgm.call(this, bgm, pos);
        if ($gameParty && $gameParty.inBattle()) $.prepareTalk();
    };

    // An event fades the music out mid-fight: the Talk version, if it is playing, fades out with it.
    var _AudioManager_fadeOutBgm = AudioManager.fadeOutBgm;
    AudioManager.fadeOutBgm = function(duration) {
        var t = $.talk;
        if (t && t.on) {
            t.on = false; $.talk = null;
            t.buffer.fadeOut(duration);
            setTimeout(function() { t.buffer.stop(); }, duration * 1000 + 50);
        }
        _AudioManager_fadeOutBgm.call(this, duration);
    };

    var _Game_Action_applyTalk = Game_Action.prototype.applyTalk;
    if (_Game_Action_applyTalk) Game_Action.prototype.applyTalk = function(enemy) {
        _Game_Action_applyTalk.call(this, enemy);
        if ($gameParty.inBattle()) $.startTalk();
    };

    var _Game_Action_apply = Game_Action.prototype.apply;
    Game_Action.prototype.apply = function(target) {
        _Game_Action_apply.call(this, target);
        var subject = this.subject();
        if ($.talk && $.talk.on && subject && target.result().hpDamage > 0 && subject.isActor() !== target.isActor()) $.stopTalk();
    };

    if (SmokingIsle.Talk && SmokingIsle.Talk.lashOut) {
        var _lashOut = SmokingIsle.Talk.lashOut;
        SmokingIsle.Talk.lashOut = function() {
            var r = _lashOut.apply(this, arguments);
            $.stopTalk();
            return r;
        };
    }

    var _BattleManager_endBattle = BattleManager.endBattle;
    BattleManager.endBattle = function(result) {
        $.dropTalk();
        _BattleManager_endBattle.call(this, result);
    };

    var _BattleManager_playDefeatMe = BattleManager.playDefeatMe;
    BattleManager.playDefeatMe = function() {
        $.dropTalk();
        _BattleManager_playDefeatMe.call(this);
    };

    // Leaving the field: fade the field music out (rather than stop it dead) and start the battle track at once.
    $.fadeOutField = function(seconds) {
        var buffer = AudioManager._bgmBuffer;
        if (!buffer || !AudioManager._currentBgm || seconds <= 0) return false;
        buffer.fadeOut(seconds);
        AudioManager._bgmBuffer = null; AudioManager._currentBgm = null;     // detached: the battle track gets a fresh one
        setTimeout(function() { buffer.stop(); }, seconds * 1000 + 50);
        return true;
    };

    var _Scene_Map_stopAudioOnBattleStart = Scene_Map.prototype.stopAudioOnBattleStart;
    Scene_Map.prototype.stopAudioOnBattleStart = function() {
        var current = AudioManager._currentBgm, next = $.choose();
        var same = current && current.name === next;                          // already playing it: leave it be
        if (!same) $.fadeOutField($.fieldFade);
        _Scene_Map_stopAudioOnBattleStart.call(this);
        if ($.onContact && !same) BattleManager.playBattleBgm();
    };

    // Ordinary fights end on the short victory jingle; bosses (and an event's own choice) on the full one.
    $.victoryMe = function() {
        var me = $gameSystem.victoryMe();
        var database = $dataSystem.victoryMe && $dataSystem.victoryMe.name;
        if (!$.shortVictory || me.name !== database || $.bosses[$gameTroop._troopId] || $.isMiniboss()) return me;
        return { name: $.shortVictory, volume: me.volume, pitch: me.pitch, pan: me.pan };
    };

    var _BattleManager_playVictoryMe = BattleManager.playVictoryMe;
    BattleManager.playVictoryMe = function() {
        $.dropTalk();
        var me = $.victoryMe();
        if (me === $gameSystem.victoryMe()) return _BattleManager_playVictoryMe.call(this);
        AudioManager.playMe(me);
    };

    // The battle track's own jingle replaces the "battle start" sound effect.
    var _SoundManager_playBattleStart = SoundManager.playBattleStart;
    SoundManager.playBattleStart = function() {
        if (!$.muteStart) _SoundManager_playBattleStart.call(this);
    };
})(SmokingIsle.BattleMusic);
