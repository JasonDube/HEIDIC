# HEIDIC Manual, Part 10: The land - plants, grass, wind and clouds

[Contents and glossary: every word, with an example](00_contents.md) · [Part 1: Actions and wait](01_wait.md) · [Part 2: Declarations](02_declarations.md) · [Part 3: Events and you](03_events.md) · [Part 4: Keys, the mouse and the player](04_keys.md) · [Part 5: Sound](05_sound.md) · [Part 6: Animation](06_animation.md) · [Part 7: Physics](07_physics.md) · [Part 8: Bots, skills and the simulation](08_bots.md) · [Part 9: The game, main and include](09_game.md)

> Status (Dec 16 2026): built in CLIME; it comes to LIME with the move. The demo is the **Forest hills** module (`modules/terrain/forest_hills`): 2000 ft of hills, cedars, privet, pink and purple flowers to the horizon, tall grass in patches, wind and clouds - all of it set by two scripts.

A cell's surroundings - which plants grow on its land and how, the tall grass, the wind, the clouds - are written in HEIDIC, like everything else in the game. The **script is the one true record**: the Vegetation panel shows what the script says, and a change in the panel is written into the script.

Three places, one job each:

| Where | What it says |
|---|---|
| **main.hd**, at the top: `plant cedar = "cedar.glb";` | the plants the game can use - each a word for a model. Naming a plant grows nothing. |
| **main.hd**, `fn world()` | what's the same in every cell of the game (it runs first) |
| **the cell's own script**, `fn cell()` | what grows *here* and how, this cell's grass, wind and clouds |

Another cell can grow something else entirely: a desert cell's `fn cell` grows cactus and dry grass and never mentions the pink flowers. A cell is a small place or a whole biome - each says what's true of it.

---

## 1. The cell's own script

A cell's own script is a **script node in the cell's Node Graph that isn't wired to any object** (Part 8: a script node with no wire is the cell's own). Its file lives with the game's other scripts, in `scripts/`. Forest hills' is the `forest_hills` node - `scripts/forest_hills.hd`. Double-click the node and it opens in Windows > Code.

```
fn cell(): void {
    cedar.cover = 8;        // cedar stands over 8% of the land
    cedar.apart = 16;       // 16 ft apart at least
    cedar.slope = 25;       // never on slopes steeper than 25 degrees

    pink.cover = 91;
    pink.out_to = 1000;     // drawn out to 1000 ft
    pink.parts = on;        // parts as you walk through

    grass.cover = 30;       // tall grass in patches over 30% of the land
    grass.patch = 90;       // about 90 ft across

    wind.strength = 50;
    clouds.on = on;
    clouds.cover = 45;
}
```

- **When it runs:** when the cell opens, after the game's `fn world`, and again **every time you save** either script. The field changes in front of you - no restart.
- **A cell with no script yet:** the first change you make in the Vegetation panel makes one - a script node named after the cell, with `fn cell` in it. Or make it the usual way: the **Script** tile on the scene page, rename the node to the cell's name, leave it unwired, and write `fn cell()` in it.
- **A mistake** (a misspelt word, a missing `;`) turns the node red with its line number, the message says what's wrong - `grass has no cvoer - it has cover, patch, fade ... did you mean grass.cover?` - and **the cell keeps what it had**.

## 2. The plants

Name each plant once, at the top of `main.hd`, so every cell knows it:

```
plant cedar  = "cedar.glb";
plant privet = "bush_privet_01.glb";
plant pink   = "grass_flower_pink.glb";
```

The file is looked for in the game's `models/` folder, then the game folder, then LIME's own plants (`assets/plants`). A plant only grows in a cell whose script gives it a `cover` above 0.

Then, in `fn cell` (or `fn world` for every cell), its settings - **NAME.SETTING = value;**

| Setting | What it means | Unit | If not set |
|---|---|---|---|
| `cover` | the share of the land its stands cover | percent | 0 (doesn't grow) |
| `apart` | no other plant closer than this | feet | 0 (packed in) |
| `slope` | never on ground steeper than this | degrees | 30 |
| `below` | only below this share of the hills' height | percent | 100 |
| `lean` | how much it leans with the slope | percent | 0 (straight up) |
| `size_min`, `size_max` | its size, of the model's own | percent | 80, 120 |
| `patch` | its stands are about this many feet across | feet | 80 |
| `first` | who claims a spot first - the higher number wins | a number | 100 |
| `out_to` | drawn out to this far | feet | 0 (the usual distance) |
| `parts` | bends away from your feet as you walk through | on / off | off |
| `seed` | another pattern of stands | a number | from its name |

**cover is a real share of the land.** `cedar.cover = 20` puts cedar stands over a fifth of the land. Slope, height and `apart` then thin out what grows inside them - cedars 16 ft apart in a stand don't fill it.

**first** settles who gets a spot two plants both want: the trees (`first = 300`) claim theirs, then the bushes (200) fit round them, then the flowers.

## 3. The grass

Tall grass that bends as you walk through it, in patches. **grass.SETTING = value;**

| Setting | What it means | Unit | If not set |
|---|---|---|---|
| `cover` | the share of the land with grass (0: none) | percent | 0 |
| `patch` | patches about this many feet across | feet | 92 |
| `fade` | each patch thins out over its last few feet | feet | 6 |
| `low`, `high` | the shortest and tallest blades | feet | 4, 6 |
| `thick` | blades per square foot (more = more to draw) | a number | 28 |
| `stiff` | 100 stands straight up; 0 droops | percent | 80 |
| `dry` | towards straw-coloured | percent | 0 |
| `dark` | a deeper green | percent | 0 |
| `seed` | another pattern of patches | a number | 1 |

## 4. The wind

It sways the grass and the flowers. **wind.SETTING = value;**

| Setting | What it means | Unit | If not set |
|---|---|---|---|
| `strength` | 0 = still, 100 = a gale | 0-100 | 50 |
| `gusts` | comes and goes in gusts (off: a steady push) | on / off | on |
| `toward` | the way it blows, round from north | degrees | 30 |

## 5. The clouds

**clouds.SETTING = value;** - any clouds line turns them on, unless it's `clouds.on = off;`.

| Setting | What it means | Unit |
|---|---|---|
| `on` | clouds in this cell's sky | on / off |
| `cover` | how much of the sky | percent |
| `height` | their bottoms, this high up | feet |
| `thick` | how deep they are | feet |
| `size` | bigger or smaller clouds | a number (1 = usual) |
| `drift` | how fast they drift | mph |
| `toward` | the way they drift | degrees |
| `seed` | another sky | a number |

## 6. What fn world and fn cell can do

They're plain functions that run as the cell opens, **before anything moves**: settings, variables, `if`, `while`, maths, `print`, and calls to other plain functions all work.

```
fn cell(): void {
    let hilly = 1;
    if hilly {
        cedar.slope = 35;
    }
    pink.cover = 40 + 20 * hilly;
}
```

What doesn't: `wait`, objects (`my`), keys, sounds, the player - those belong to actions and `fn main`. Using one gives a red line: *fn cell runs as the cell opens, before anything moves*.

## 7. During Play

The same lines work in any action or in `fn main` while the game runs, and take effect at once:

```
action storm_comes() {
    wait_seconds(30);
    wind.strength = 90;
    clouds.cover = 95;
}
```

When Play ends the cell goes back to what its scripts say.

## 8. The Vegetation panel

Windows > Gradient Preview > **Vegetation** shows the scripts' settings: every plant the game names (a box: grows here or not, and a fold-out of its settings), the grass, the wind and the clouds. Hover any control and it shows the script line it stands for.

- **Change a slider** (let go of it) or tick a box: the line is written into the cell's `fn cell` - changed where it is, its comment kept, or added beside that plant's other lines. Saving the script is what changes the cell, so the panel and the script can never disagree.
- **Change the script** and save: the sliders move to match.
- A setting that comes from `fn world` shows too; changing it in the panel writes it into this cell's `fn cell`, so only this cell changes.

## 9. Try it

1. Open Forest hills (Windows > Games, Forest hills, Open).
2. Node Graph, scene page: double-click the **forest_hills** script node. Its `fn cell` opens.
3. Change `grass.cover = 30;` to `grass.cover = 70;` and save. The grass spreads over most of the hills.
4. Windows > Gradient Preview, Vegetation, open **cedar** and drag **cover** to 20. Watch the script: the line now says `cedar.cover = 20;`.
5. Write `grass.cvoer = 10;` and save: the node turns red, the message says what's wrong, and the field stays as it was.

## Words in this part

| Word | Written | What it does |
|---|---|---|
| plant | `plant cedar = "cedar.glb";` | names a plant the game can use (top of main.hd) |
| fn world | `fn world(): void { ... }` | the game's settings for every cell; runs first |
| fn cell | `fn cell(): void { ... }` | this cell's own settings, in its unwired script node |
| plant settings | `cedar.cover = 8;` | how a plant grows here |
| grass | `grass.cover = 30;` | tall grass in patches |
| wind | `wind.strength = 50;` | the wind |
| clouds | `clouds.cover = 45;` | the clouds |
