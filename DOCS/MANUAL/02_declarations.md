# HEIDIC Manual, Part 2: Declarations (what goes at the top)

[Contents and glossary: every word, with an example](00_contents.md) · [Part 1: Actions and wait](01_wait.md) · [Part 8: Bots](08_bots.md) · [Part 9: The game, main and include](09_game.md)

> Status (Dec 13 2026): **built** in LIME (step 2): `var`, `var my.`, `sound`, `image`, `model`, and every check in section 7. Files declared with `sound`, `image` and `model` are found by name and checked now; loading and using them come with the parts that need them (playing sounds, drawing pictures, `create`). Demo: open HeidicDemo's `cells/coins.cell` and press F8.

A GameStudio script starts with a long list before any code runs: globals, `define`s, sounds, bitmaps, strings, function prototypes. HEIDIC keeps the useful parts of that list and drops the parts that were only there because the old language needed them.

---

## 1. What can be at the top of a file

Outside any function, a HEIDIC file can hold:

| Word | What it makes |
|---|---|
| `var NAME = VALUE;` | a **global**: one number every action can see |
| `var my.NAME = VALUE;` | a **value on every object**: each object has its own |
| `sound NAME = "file.wav";` | a sound the game uses |
| `image NAME = "file.png";` | a picture the game uses (crosshair, panel, icon) |
| `model NAME = "file.glb";` | a model the script creates during play (bullets, effects) |
| `fn NAME() { ... }` | a function (Part 1) |
| `action NAME() { ... }` | an action (Part 1) |

**Order doesn't matter, and neither does the file.** Nitro reads every script of the project before anything runs. A global made in `main.hd` can be used in `scripts/enemies.hd`, and a function can be used above the line where it's written.

---

## 2. Globals: `var NAME = VALUE;`

A global is one number shared by the whole game. Any action or function can read it and change it.

```
var score = 0;
var enemies_left = 5;

action coin() {
    ...
    score += 10;
    remove(my);
}
```

- **Each Play starts fresh.** When Play starts, every global gets the value written in its declaration.
- **Other tasks can change it while you wait.** That's the point of a global, but it also means a value read before a `wait` may be different after it.
- **`var` is only for the top of a file.** Inside a function, a local is made with `let` (Part 1). Writing `var` inside a function is a mistake, shown in red: "use let for a local". (Step 1 accepted `var` as another spelling of `let`; that ends here, so the two words never mean two things.)
- **A local can't have a global's name.** `let score = 0;` inside a function, when a global `score` exists, is a mistake, shown in red. GameStudio allowed it, and the local silently hid the global.

---

## 3. Values on objects: `var my.NAME = VALUE;`

This replaces GameStudio's `define head_pos skill1;`. GameStudio gave every entity 100 numbered slots (`skill1` to `skill100`), and `define` put a name on one of them. HEIDIC skips the numbered slots: you name the value, and every object gets its own.

```
var my.health = 100;
var my.head_pos = 0;

action enemy() {
    while my.health > 0 {
        my.head_pos = ...;
        wait(1);
    }
    remove(my);
}
```

- **Every object has it**, not only objects with an action, so a bullet can later read `you.health` on whatever it hit.
- **It starts at the declared value** when the object's cell loads, and fresh again each Play.
- **Declared means checked.** Using `my.helth` when only `my.health` was declared is a mistake, shown in red with the file and line, plus a guess: "did you mean my.health?". Without declarations, the typo would silently make a new value and the enemy would never die.
- **The built-in values can't be declared again:** `x y z pan tilt roll scale ambient visible` (Part 1). `var my.pan = 0;` is a mistake.
- *Later:* setting a different starting value per object in Attributes > Action (one guard with 100 health, the boss with 500), the way WED's entity properties set skills.

---

## 4. Files: `sound`, `image`, `model`

```
sound bullet_sound = "bullet.wav";
image crosshair = "crosshair.png";
model bullet = "bullet.glb";
```

- **Only the file name, no folder.** Nitro looks in the project: `sounds/` for sounds, `images/` for pictures, `models/` for models, then the project folder itself. The game works on any computer, as with `load_cell`.
- **Loaded before Play starts**, before `main` runs. The first shot doesn't stutter while its sound loads.
- **They're the game's packing list.** When the finished game is made, these are the files that go with it.
- **A missing file** is a red line naming it. The game still runs: the sound is silent, the picture empty.
- **The name is what the script uses:** `play_sound(bullet_sound);`, `create(bullet, ...)`. Those words come with the chapters that need them.
- **Cells aren't declared.** `load_cell("damage")` finds the cell by name, and a cell brings its own models with it.
- **Old GameStudio files:** `.pcx` pictures become `.png`, and `.mdl` models become `.glb` (with `mdl2lime`). Sounds in `.wav` work as they are.

---

## 5. No prototypes

GameStudio needed this:

```
function compute_shot_pos();   // "this exists, it's further down"
```

WDL read the file from top to bottom, so it had to be told about a function before its first use. **HEIDIC doesn't need it.** The whole project is read first, so a function can be called from anywhere. This already works in step 1.

---

## 6. A habit, not a rule: the usual order

Nitro accepts any order. People read files more easily when they all look alike, so the usual order is:

1. a comment saying what the file is;
2. globals (`var`);
3. values on objects (`var my.`);
4. files (`sound`, `image`, `model`);
5. `fn main()`, if this is `main.hd`;
6. actions and functions.

The top of AUM 20's damage script, in HEIDIC:

```
// damage.hd - head, belly or leg shot: the guard reacts to where he's hit (AUM 20)

var player_speed = 15;          // feet a second

var my.head_pos = 0;            // heights of the guard's key points, each frame (feet)
var my.middle_pos = 0;
var my.leg_pos = 0;

sound bullet_sound = "bullet.wav";
image crosshair = "crosshair.png";
model bullet = "bullet.glb";

fn main(): void {
    load_cell("damage");
}

action player_moves() { ... }
action enemy() { ... }
```

Compared with the GameStudio original:

- **Gone:** `video_mode` and `video_depth`, because LIME sets the screen.
- **Gone:** the `string` for the level file, because `load_cell` takes the name.
- **Gone:** the four function prototypes.

---

## 7. What gets checked when the scripts are read

Mistakes are shown in red in Attributes > Action and on screen in Play, each with its file and line:

- two globals, or two values on objects, with the same name (even in different files);
- `var` inside a function (use `let`);
- a local with a global's name;
- `my.NAME` used but never declared (with a "did you mean" guess);
- declaring a built-in value such as `my.pan`;
- a `sound`, `image` or `model` file that isn't in the project.

---

## 8. Words this part adds

| Word | Written | Means |
|---|---|---|
| var | `var NAME = VALUE;` | a global number, shared by the whole game |
| var my. | `var my.NAME = VALUE;` | a value every object has its own copy of |
| sound | `sound NAME = "file.wav";` | a sound the game uses, loaded before Play |
| image | `image NAME = "file.png";` | a picture the game uses, loaded before Play |
| model | `model NAME = "file.glb";` | a model the script creates, loaded before Play |

Each word gets its page in the reference (marked *planned* until built).

---

## 9. Build step 2

1. Globals with `var`, reset each Play.
2. Values on objects with `var my.`, with the typo check and the "did you mean" guess.
3. `sound`, `image` and `model` declarations: found by name, loaded before Play, missing files reported.
4. The new checks in section 7.

**Demo:** a "coin" cell. Boxes with `var my.value` worth different points remove themselves one by one and add to a global `score`. `print` shows the score climbing. A deliberate typo shows the "did you mean" line.

Playing the sound and drawing the picture come with the next steps (events and the screen), where the damage tutorial needs them.
