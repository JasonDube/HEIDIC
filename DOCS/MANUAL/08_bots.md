# HEIDIC Manual, Part 8: Bots, skills and the simulation

[Contents and glossary: every word, with an example](00_contents.md) · [Part 1: Actions and wait](01_wait.md) · [Part 2: Declarations](02_declarations.md) · [Part 3: Events and you](03_events.md) · [Part 4: Keys, the mouse and the player](04_keys.md) · [Part 5: Sound](05_sound.md) · [Part 6: Animation](06_animation.md) · [Part 7: Physics](07_physics.md) · [Part 9: The game, main and include](09_game.md)

> Status (Dec 14 2026): built. Every word in this chapter works in LIME. The demo is `cells/field.cell` in HeidicDemo.

**Bots** are Cortex's characters: the ones you make in LIME with a body of proxies, a mesh and an instinct, and place in crowds. Until now they've had their own kind of script, **skills**: small HEIDIC files that run every frame and keep a bot's feet on the ground or steer it around the others. This part joins skills to the HEIDIC you already know, so one language runs both the game and the simulation:

- **An action** (Parts 1 to 7) decides: it waits, reacts to events and changes its mind now and then. "I've been shot: run."
- **A skill** does: every frame, smoothly. "Keep my feet on the ground." "Don't walk into anyone."
- **An action uses skills.** It switches them on and off as things happen:

```
action villager() {
    use follow_terrain;                 // always: feet on the ground, lying along the slopes
    use avoid_others(range: 6);         // always: don't walk into each other
    use march(speed: 4);                // walk, 4 feet a second
    loop_anim("walk");

    on hit {
        stop on hit;
        drop avoid_others;              // panic: shove through the crowd
        use march(speed: 14);           // run
        loop_anim("run");
    }
    while true { wait(1); }
}
```

In GameStudio, `follow_terrain` would be a `while` loop in every action: `c_trace` down to the ground, set `my.z`, tilt to the slope, `wait(1)`. Here it's written once, as a skill, and each action says `use follow_terrain;`.

---

## 1. Two ways to run a cell: F8 and Go

| | **F8: Play** | **Go** (Run > Go, Alt+Space) |
|---|---|---|
| What it is | the game | the simulation: a crowd living by itself |
| The player | walks in, shoots, presses keys | none |
| What runs | `main`, and every object's action | the cell's `sim` scripts (section 6), and every bot's skills |
| Each run | different: it depends on the player | the same every time: the same cell gives the same shot |
| For | games | crowd shots for film, battles, procedural scenes, trying out skills |

- **Skills run in both.** `follow_terrain` keeps feet on the ground whether you pressed F8 or Go.
- **Actions run only in F8.** They're the game's: events, keys, `on hit`. In Go, a bot does what its Skills tab and the cell's `sim` script say.
- **Go in a window** (Run > Go in a window) runs the same thing in its own window, without the editor.

---

## 2. What a skill is: a skill file

Skills live in the project's **`skills/`** folder, one per file. LIME reads them directly: save the file and the bots change within half a second, even while Go is running.

```
// skills/march.hd - walk forward

skill march(speed: float = 4.0) {
    my.forward = speed;
}
```

- **`skill NAME(SETTING: float = START, ...) { ... }`** makes a skill. Its **settings** are numbers with a start value; a script can change them (section 3), and so can the sliders in a bot's Skills tab.
- **It runs every frame**, for every bot that uses it. There's no `wait` in a skill and no `while`: it's one look at the world and one answer, sixty times a second.
- **It reads senses**: what the bot can tell about the world right now.

| Sense | Means |
|---|---|
| `ground` | how far the ground is above me, in feet (negative: I'm in the air) |
| `ground.ahead` | the slope ahead of me: + rising, - falling |
| `ground.across` | the slope across me: + my left side is higher |
| `near.distance` | how far the nearest other bot is, in feet (9999 if none within about 30 feet) |
| `near.direction` | where it is: 0 straight ahead, + to my left, - to my right, in degrees |

- **It sets what the bot does**, all per second:

| Set | Means |
|---|---|
| `my.forward` | feet a second forward (- backward) |
| `my.turn` | degrees a second, + to the left |
| `my.up` | feet a second up (- down) |
| `my.tilt` | degrees a second, nose up (+) or down (-) |
| `my.roll` | degrees a second, left side up (+) or down (-) |

- **Skills add up.** `march` sets `my.forward = 4` and `avoid_others` sets `my.forward = -3` when someone is right in front: the bot moves at 1 foot a second. That's how two skills share a bot without fighting over it.
- **`let`, `if` and `else`** work as in an action.
- **`fuzzy`** is a skill's special word: a smooth answer instead of a sudden one.

```
my.up = fuzzy ground in -10.0..10.0 {
    ground_below => -300.0,
    on_it        => 0.0,
    ground_above => 300.0,
};
```

It spreads the names evenly over the range (here: -10 is "ground below", 0 is "on it", 10 is "ground above") and blends their answers by where the sense is. Ground 5 feet above gives halfway between 0 and 300: rise at 150 feet a second. As it gets closer, the bot slows, and settles on the ground without bouncing. The names are only for reading; they can be anything.

**The skills a project starts with:** `follow_terrain` (stand on the ground, lie along the slopes) and `avoid_others` (turn away from the nearest bot, brake when it's in front). Part 8 adds `march` (walk forward at a speed).

---

## 3. `use` and `drop`: skills in an action

```
use follow_terrain;                    // on, with its start settings
use avoid_others(range: 6);            // on, with a setting changed
use march(speed: 14);                  // already on: just changes the setting
drop avoid_others;                     // off
follow_terrain.climb = 100;            // one setting, while it runs
print("speed", march.speed);           // reading one
```

- **`use SKILL;`** turns a skill on for `my` bot. **Settings in brackets**, by name, change those; the rest keep their start values (or whatever they were).
- **`use` on a skill already on** changes only the settings given. It doesn't start it over.
- **`drop SKILL;`** turns it off. What it was adding stops at once.
- **`SKILL.SETTING`** reads or sets one setting of a skill `my` bot is using, like a value on an object.
- **When F8 starts**, a bot with an action begins with **no skills on**: the action says which. (A bot with no action keeps its Skills tab's skills, as in Go.)
- **When Play ends**, every bot is back where it was, with its Skills tab as it was.
- GameStudio had nothing like it: each action carried its own loops. This is the one new idea in Part 8.

---

## 4. A group: actions for a crowd

Placing a bot makes a **group**: the bot is the design (body, mesh, instinct), the group is how many there are and where they stand. In the Node Graph the group is the node the bot hangs under.

- **Wire an action to the group** (a script node to the group's node, as you'd wire it to any object) and **every bot in the group gets it**, each running its own copy with `my` meaning that bot. It's GameStudio's way: a hundred guards with the action `guard` each run `guard` for themselves.
- **Copies follow the group.** Place twenty more and they have the action too; take the action off the group and they all lose it.
- **One bot can still be different:** wire its own action to it (a leader, a standard bearer). A bot's own action wins over its group's.
- **`my.group`** is the name of my bot's group, for a script that needs to know: `if my.group == "knights" { ... }`.

---

## 5. Telling a group what to do: `on GROUP`

```
use march(speed: 8) on knights;        // every knight
drop avoid_others on archers;          // every archer
knights.march.speed = 18;              // one setting, every knight
```

- **`use ... on GROUP;`** and **`drop ... on GROUP;`** do it to every bot in the group named, at once. Without `on`, it's `my`.
- **The group's name is the name of its node** in the Node Graph: `knights`, `archers`.
- **It works in an action too:** a captain's `on hit` can send the whole group running: `use march(speed: 14) on my.group;`.

---

## 6. Directing the simulation: `sim`

Go needs no player, but it can have a **director**: a script that runs the shot. It's written like an action, with the word **`sim`**:

```
// scripts/battle.hd

sim battle() {
    use follow_terrain on archers;      // everyone on the ground
    use follow_terrain on knights;
    use avoid_others on knights;
    wait_seconds(5);                    // the knights wait at the line
    use march(speed: 8) on knights;     // a walk...
    wait_seconds(3);
    use march(speed: 18) on knights;    // ...then the charge
    wait_seconds(10);
    drop march on knights;              // and they stop where they are
}
```

- **Put it on the cell:** add a script node to the cell's Node Graph and leave it **not wired to any object**. A script node without an object is the cell's own. When you press Go, every `sim` in the cell's own scripts starts.
- **A `sim` is like an action without an object:** `wait`, `wait_seconds`, `if`, `while`, `let`, variables, `print` and functions all work. There's no `my` (it has no object) and no `you`; it talks to groups with `on`.
- **Its waits count the simulation's time, not the clock's.** Go runs in steps of 1/60 of a second; `wait_seconds(5)` is 300 steps, whatever the computer is doing. That's what makes Go give the same shot every time: the charge starts at 8 seconds in every run, even if the computer stutters.
- **When it ends** (it reaches its last line), the bots carry on with whatever skills are on. Go stops when you press Go again.
- **Stop Go** and every bot is back where it was before Go.
- **F8 doesn't run `sim`.** The game has `main`. The same cell can have both: a `sim` for the crowd shot and actions for the game.
- **Nodes stay.** A bot's instinct can still be built from nodes in the Node Graph's instinct page. What the nodes set adds to what the skills set, the same way two skills add up.

---

## 7. What gets checked

When the scripts are read (red in Attributes > Action, on the script's node, and on screen in Play or Go):

- `use` or `drop` with a skill that isn't in `skills/` (with the names that are);
- a setting in brackets that the skill doesn't have (with its settings);
- `SKILL.SETTING` for a skill or setting that doesn't exist;
- a skill file with a mistake in it (red on its line, and on every script that uses it);
- `use` or `drop` without `on` in a `sim` (a sim has no `my`);
- `my` or `you` anywhere in a `sim`.

During Play or Go (red on screen, the script carries on):

- `on GROUP` with a name no group in the cell has (with the names that are, once per name);
- `use` on an object that isn't a bot (`use` is for bots; physics objects have `push`), once per object.

---

## 8. Words this part adds

| Word | Written | Means |
|---|---|---|
| skill | `skill march(speed: float = 4.0) { ... }` | a skill file: one look at the world, one answer, every frame |
| fuzzy | `my.up = fuzzy ground in -10.0..10.0 { below => -300.0, on => 0.0, above => 300.0 };` | a smooth answer, blended by where the sense is in the range |
| use | `use avoid_others(range: 6);` | turn a skill on (or change its settings) |
| drop | `drop avoid_others;` | turn a skill off |
| SKILL.SETTING | `follow_terrain.climb = 100;` | read or set one setting of a skill in use |
| on GROUP | `use march(speed: 8) on knights;` | do it to every bot in a group |
| my.group | `if my.group == "knights" { ... }` | the name of my bot's group |
| sim | `sim battle() { ... }` | a director for Go: on a script node in the cell, not wired to an object |

---

## 9. Build step 8

1. **`use`, `drop`, `SKILL.SETTING`**, calling the skills LIME already reads from `skills/` (`Skills.cpp`), on `my` bot.
2. **Actions on a group:** wiring a script node to a group's node; every bot in it runs the action; a bot's own action wins.
3. **`on GROUP`** and **`my.group`**.
4. **`sim`**: script nodes in the cell with no object are the cell's; Go starts their `sim`s; waits in simulation steps.
5. **Go back to the start** when it stops, the way Play puts everything back.
6. **`march`**, a third starting skill.
7. The checks in section 7.

**Demo:** a new cell, `cells/field.cell`, a hilly field with two groups facing each other: **knights** and **archers** (simple bots, proxies and a mesh). Press **Go**: `sim battle()` runs the shot. Everyone settles onto the hills, the knights wait, walk, then charge, steering around each other, and stop. It's the same every time you press Go. Press **F8** instead and walk among them as the player: each knight has the action `knight` (it uses `follow_terrain` and `avoid_others`, walks, and runs when you shoot it) and the archers the action `archer`. A line on screen says which you pressed and what to try.

What's in the demo, built: the knights wear the blue guard model and the archers the alien model (their proxies are hidden; a shot hits the model). The knights stand 18 strong, 3 rows of 6, 7 feet apart; the archers 12, 2 rows of 6, 90 feet across the field from them. The battle takes about 13 seconds: the knights wait 4, walk at 6 feet a second for 3, charge at 16 for 6, and stop. Go again puts everyone back where they stood, with their skills as they were.

**Also fixed while building:**
- Copies set aside by **Replace** (kept for Ctrl+Z) no longer count as bots.
- The bot you placed copies from no longer walks along as copy 1.
- Stopping **Go** puts the skills back too, not only the places.
- **Go** moves in steps of 1/60 of a second, so it's the same every time.
- Saving while Go runs saves where everyone started and their starting skills.
- The Code window colours `drop` and `sim`.

---

## 10. Choices to check

These are my picks; change any before it's built:

1. **The words `use` and `drop`**, instead of `skill follow_terrain;` or `start` / `stop`. (`stop` is taken: `stop on hit`.)
2. **Actions don't run in Go**: Go is the bots' skills and the cell's `sim`, nothing that needs a player. An action that doesn't use the player could run in Go too, if you'd rather.
3. **A bot with an action starts F8 with no skills on**; the action says which. The other way: it starts with its Skills tab's skills, and the action adds and drops.
4. **A group is named by its node's name**, written bare: `on knights`. The other way: `on group("knights")`, which reads less like English but can't be mistaken for a variable.
5. **The cell's own script is a script node with no wire**, rather than a wire to a "cell" node (there isn't one in the Node Graph yet).
6. **`sim` waits count simulation steps** (1/60 of a second), so Go is repeatable. The cost: if the computer can't keep up, Go runs slower than real time rather than skipping.
7. **Recording Go onto a timeline**, to scrub and render a shot, is left for later. It would come with LIME's Cinema shots.

---

## 11. MotionBricks mannequins as bots

> Built Dec 15 2026 (MotionBricks step 5).

The MotionBricks mannequin (Rigging > MotionBricks > Add the mannequin) is a different kind of bot: no skills and no proxies. NVIDIA's motion AI makes every step he takes, and his action just tells him where to go.

- **Who's who:** in F8, a mannequin **with an action** is a bot. The first mannequin **without** one is the player (W A S D, as in step 3). Add as many mannequins as you like.
- **Five words**, and each one waits until it's done, like `wait_anim`:

| Word | Does |
|---|---|
| [`walk_to(TARGET);`](reference/walk_to.md) | walk there |
| [`run_to(TARGET);`](reference/run_to.md) | run there (a walk for the last 26 feet) |
| [`sit_on("SEAT");`](reference/sit_on.md) | walk to a seat and sit down |
| [`stand_up();`](reference/stand_up.md) | get up from the seat |
| [`perform("CLIP");`](reference/perform.md) | do a clip made from words, start to end |

**TARGET** is an object's name in quotes, `player`, `you`, or x and z in feet.

```
action errands() {
    while true {
        walk_to("Well");       // waits till he's there
        run_to(player);
        sit_on("Bench");       // walks over, sits
        wait_seconds(5);
        stand_up();
        walk_to(40, -12);      // x, z in feet
    }
}
```

- **A clip from words** (Dec 15 2026, Kimodo step 4): `perform("a person waves hello with the right hand")` - any clip made in Rigging > MotionBricks > Make a clip from words, by its words. The AI walks him into the clip's first pose, the clip plays as made from where he stands, then the AI takes him on. Make the clips ahead of time: Kimodo takes about half a minute a clip. Demo: HeidicDemo cell **mannequins** (Ann waves once she's home).
- **Smart objects on the way play by themselves:** a low box he jumps, a wall he vaults, a bar he ducks (Rigging > MotionBricks > Smart objects). A **seat** catches him only when he's told `sit_on` it.
- **He's there** within 2 feet of a place, 3 feet of a person. A moving target (player, you) is followed until he reaches it.
- **No bumping yet:** bots pass through each other, the player and anything that isn't a smart object.
- **How many:** each bot asks the AI for his next second or so of motion now and then; the asks of all the bots go to the graphics card together, up to 16 at a time. The AI keeps up with about 200 bots at 60 frames a second on an RTX 3060; drawing them is the limit today (50 bots: about 47 frames a second).
- **Your own characters too** (Dec 15 2026, MotionBricks step 6): select a rigged character (Hild, a MakeHuman body ...) and tick Rigging > MotionBricks > Our characters > **MotionBricks moves** it. In F8 it's moved exactly as a mannequin is - the player without an action, a bot with one, the same four words - with the AI's motion fitted to its own body and height. Demo: HeidicDemo cell **hild** (you are Hild).
- **Crowds of them:** with the character selected, Rigging > MotionBricks > Our characters > **Make crowd clips**. The AI makes it an idle, a walk and a run, fitted to its body, and bakes them for crowds. Any bot whose mesh node wears that character (its file in the project's `models/`) then plays them by how fast it goes, as the knights in section 4 do. Demo: HeidicDemo cell **crowd** (the field, with the knights as Hild; shoot one and they run).
