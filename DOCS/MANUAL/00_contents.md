# HEIDIC manual - contents and glossary

Every word of HEIDIC game script, by category. Each word has its own page: what it does, an example, and words that go with it.
New words get a page the day they're built. Status: **built** words work in LIME now; *planned* ones are designed but not built.

**Chapters:** [1. Actions and wait](01_wait.md) · [2. Declarations](02_declarations.md) · [3. Events and you](03_events.md) · [4. Keys, the mouse and the player](04_keys.md) · [5. Sound](05_sound.md) · [6. Animation](06_animation.md) · [7. Physics](07_physics.md) · [8. Bots, skills and the simulation](08_bots.md) · [9. The game, main and include](09_game.md) · [10. The land: plants, grass, wind and clouds](10_land.md)

## Program structure

How a script is laid out: where the game starts, actions, functions, locals, comments.

| Word | Written | What it means |
|---|---|---|
| [**main**](reference/main.md) | `fn main(): void { ... }` | Where the game starts. Runs once when Play starts. |
| [**main.hd**](reference/main_hd.md) | `main.hd` | The project's first script file, in the project folder. |
| [**action**](reference/action.md) | `action NAME() { ... }` | Code that belongs to an object and runs for as long as it lives. |
| [**Attributes > Action**](reference/attributes_action.md) | `Attributes > Action (in LIME)` | Where you give an object its action. |
| [**script node**](reference/script_node.md) | `Script node (in LIME's Node Graph)` | A script, shown in the Node Graph: wire it to an object to give that object its action. |
| [**fn**](reference/fn.md) | `fn NAME(): void { ... }` | Defines a function: code you can start from an action or from main. |
| [**calling a function**](reference/call.md) | `NAME();` | Starts a function, with the same my. |
| [**let**](reference/let.md) | `let NAME = VALUE;` | Makes a local number, kept across waits. |
| [**assignment**](reference/assignment.md) | `NAME = VALUE;   NAME += VALUE;   (also -=  *=  /=)` | Changes a local or a my value. |
| [**return**](reference/return.md) | `return;` | Ends this function or action here. |
| [**comments**](reference/comments.md) | `// to the end of the line      /* ... */` | Notes for people; Nitro skips them. |
| [**true false**](reference/true_false.md) | `true   false   (also on   off)` | 1 and 0. |

## The game

How a whole game holds together: the game file, main, include, the shared library, the game page (Part 9).

| Word | Written | What it means |
|---|---|---|
| [**include**](reference/include.md) | `include "FILE.hd";` | Makes another script part of the game. |
| [**game.json**](reference/game_json.md) | `game.json` | The game file: name, main script, root cell, worlds and cells. |
| [**shared library**](reference/shared_library.md) | `~/Documents/HEIDIC/lib` | Scripts every game can include. |
| [**game page**](reference/game_page.md) | `Node Graph > game` | The game drawn as a map, with you are here. |

## The land

A cell's surroundings: which plants grow there and how, the tall grass, the wind, the clouds (Part 10).

| Word | Written | What it means |
|---|---|---|
| [**plant**](reference/plant.md) | `plant NAME = "FILE.glb";` | Names a plant the game can use. Top of main.hd; grows nothing by itself. *(in CLIME - comes to LIME with the move)* |
| [**world**](reference/world.md) | `fn world(): void { ... }` | The game's settings for every cell. In main.hd; runs first, every time a cell opens. *(in CLIME - comes to LIME with the move)* |
| [**cell**](reference/cell.md) | `fn cell(): void { ... }` | This cell's own settings: what grows here, its grass, wind and clouds. In the cell's unwired script node. *(in CLIME - comes to LIME with the move)* |
| [**plant settings**](reference/plant_settings.md) | `NAME.SETTING = value;` | How a named plant grows: cover, apart, slope, below, lean, size_min, size_max, patch, first, out_to, parts, seed. *(in CLIME - comes to LIME with the move)* |
| [**grass**](reference/grass.md) | `grass.SETTING = value;` | Tall grass in patches that bends as you walk through: cover, patch, fade, low, high, thick, stiff, dry, dark, seed. *(in CLIME - comes to LIME with the move)* |
| [**wind**](reference/wind.md) | `wind.SETTING = value;` | The wind that sways the grass and flowers: strength, gusts, toward. *(in CLIME - comes to LIME with the move)* |
| [**clouds**](reference/clouds.md) | `clouds.SETTING = value;` | This cell's clouds: on, cover, height, thick, size, drift, toward, seed. *(in CLIME - comes to LIME with the move)* |

## Declarations

What goes at the top of a file: globals, values on objects, files the game uses (Part 2).

| Word | Written | What it means |
|---|---|---|
| [**var**](reference/var.md) | `var NAME = VALUE;` | A global number, shared by the whole game. |
| [**var my.**](reference/var_my.md) | `var my.NAME = VALUE;` | A value every object has its own copy of. |
| [**sound**](reference/sound.md) | `sound NAME = "file.wav";` | A sound the game uses. |
| [**image**](reference/image.md) | `image NAME = "file.png";` | A picture the game uses (crosshair, panel, icon). |
| [**model**](reference/model.md) | `model NAME = "file.glb";` | A model the script creates during play (bullets, effects). |

## Flow

Loops and choices.

| Word | Written | What it means |
|---|---|---|
| [**while**](reference/while.md) | `while CONDITION { ... }` | Repeats the block as long as the condition is true. |
| [**if**](reference/if.md) | `if CONDITION { ... } else if CONDITION { ... } else { ... }` | Runs a block only when the condition is true. |
| [**break**](reference/break.md) | `break;` | Leaves the loop it's in. |

## Waiting and tasks

The scheduler: how hundreds of actions run side by side, one frame at a time.

| Word | Written | What it means |
|---|---|---|
| [**wait**](reference/wait.md) | `wait(FRAMES);` | Pauses this task for some frames; everyone else runs meanwhile. |
| [**wait_seconds**](reference/wait_seconds.md) | `wait_seconds(SECONDS);` | Pauses this task for some seconds. |
| [**wait_late**](reference/wait_late.md) | `wait_late();` | Waits one frame, then runs after everyone else. |
| [**task**](reference/task.md) | `task (a word, not a command)` | One running copy of an action or function. |

## My object

Reading and changing the object an action belongs to.

| Word | Written | What it means |
|---|---|---|
| [**my**](reference/my.md) | `my` | The object this action belongs to. |
| [**my.x my.y my.z**](reference/my_xyz.md) | `my.x   my.y   my.z` | Where my object is, in feet. y is up. |
| [**my.pan my.tilt my.roll**](reference/my_angles.md) | `my.pan   my.tilt   my.roll` | Which way my object faces, in degrees. |
| [**my.scale**](reference/my_scale.md) | `my.scale` | How big my object is: 1 = as made. |
| [**my.ambient**](reference/my_ambient.md) | `my.ambient` | How bright my object looks: 0 normal, 100 twice as bright, -100 black. |
| [**my.visible**](reference/my_visible.md) | `my.visible` | 1 shown, 0 hidden. |
| [**remove**](reference/remove.md) | `remove(my);` | Takes my object out of the game; all its tasks end. |

## Events

Things that happen to an object from outside - being hit, running into a wall - and the other object, you (Part 3).

| Word | Written | What it means |
|---|---|---|
| [**on**](reference/on.md) | `on EVENT { ... }` | Whenever EVENT happens to my object, run this. |
| [**hit**](reference/hit.md) | `on hit { ... }` | Something ran into me, or I ran into it. |
| [**blocked**](reference/blocked.md) | `on blocked { ... }` | I ran into the cell itself: the floor, a wall, the terrain. |
| [**you**](reference/you.md) | `you.NAME` | The other object: the one that hit me, or (in a created object's action) my creator. |
| [**hit.x hit.y hit.z**](reference/hit_xyz.md) | `hit.x  hit.y  hit.z` | Where the hit happened, in feet. |
| [**stop on**](reference/stop_on.md) | `stop on EVENT;` | Switch my on block for EVENT off. |
| [**move**](reference/move.md) | `move(forward, sideways, up)` | Move my object, stopping at whatever is in the way; returns the feet moved. |
| [**my.passable**](reference/my_passable.md) | `my.passable = true;` | Others move straight through me, with no hit. The player walks through me too. |
| [**create**](reference/create.md) | `create(MODEL, x, y, z, ACTION);` | Make an object during Play and start its action. |

## Keys, mouse and player

What the person playing does - keys, mouse buttons, clicking on things - and where they are (Part 4).

| Word | Written | What it means |
|---|---|---|
| [**key.**](reference/key.md) | `key.NAME` | True (1) while that key or mouse button is held. |
| [**on key**](reference/on_key.md) | `on key NAME { ... }` | Runs once each time that key (or mouse button) goes down. |
| [**click**](reference/click.md) | `on click { ... }` | The player clicked on my object. |
| [**mouse.move_x mouse.move_y**](reference/mouse_move.md) | `mouse.move_x   mouse.move_y` | How far the mouse moved this frame, in screen dots. |
| [**player**](reference/player.md) | `player.x  player.y  player.z  player.pan  player.tilt` | The person playing: where they stand and which way they look. |
| [**distance**](reference/distance.md) | `distance(A, B)` | How far apart two of my, you and player are, in feet. Either order: the same number. |

## Sound

Playing the sounds declared with sound: once, from an object, over and over (Part 5).

| Word | Written | What it means |
|---|---|---|
| [**play_sound**](reference/play_sound.md) | `play_sound(NAME);   play_sound(NAME, my);   play_sound(NAME, my, 50);` | Play a sound once: heard everywhere, or coming from an object. Volume 0-100. |
| [**loop_sound**](reference/loop_sound.md) | `loop_sound(NAME, my);` | Play a sound over and over, until stopped. |
| [**stop_sound**](reference/stop_sound.md) | `stop_sound(NAME, my);` | Stop a loop. |

## Animation

Playing a model's clips - walk, idle, a stagger - on its object (Part 6).

| Word | Written | What it means |
|---|---|---|
| [**play_anim**](reference/play_anim.md) | `play_anim("NAME");   play_anim("NAME", SPEED);` | Play one of my model's clips once, then hold its last frame. |
| [**loop_anim**](reference/loop_anim.md) | `loop_anim("NAME");   loop_anim("NAME", SPEED);` | Play a clip over and over, until another starts. |
| [**wait_anim**](reference/wait_anim.md) | `wait_anim();` | Wait until my clip has played to its end. |
| [**animate**](reference/animate.md) | `animate("NAME", PERCENT);` | Show a clip at that point: 0 the first frame, 100 the last. |

## Physics

Objects that fall, tumble and bounce by themselves, pushes and blasts, ragdolls (Part 7).

| Word | Written | What it means |
|---|---|---|
| [**physics**](reference/physics.md) | `physics(my);   physics(my, box | ball | still | off);` | Hand an object to physics: it falls, tumbles and collides by itself - or back to the script with off. |
| [**my.mass**](reference/my_mass.md) | `my.mass = POUNDS;` | An object's weight for physics, in pounds. |
| [**my.bounce**](reference/my_bounce.md) | `my.bounce = 0 ... 100;` | How much speed it keeps when it hits something. |
| [**my.friction**](reference/my_friction.md) | `my.friction = 0 ... 100;` | How much it grips when it slides. |
| [**push**](reference/push.md) | `push(my | you, FORWARD, SIDEWAYS, UP);   push(..., world);` | Give a physics object a kick of speed, in feet a second. |
| [**blast**](reference/blast.md) | `blast(X, Y, Z, RADIUS, SPEED);` | Push every physics object near a point straight away from it. |
| [**hit.speed**](reference/hit_speed.md) | `hit.speed` | In on hit: how fast the two things met, in feet a second. |
| [**ragdoll**](reference/ragdoll.md) | `ragdoll(my);   ragdoll(my, you);` | Go limp from the pose it's in right now, and fall. |

## Bots

Cortex's bots: skills that run every frame, actions for crowds, and directing Go (Part 8).

| Word | Written | What it means |
|---|---|---|
| [**skill**](reference/skill.md) | `skill NAME(SETTING: float = START, ...) { ... }` | A skill file in skills/: one look at the world and one answer, every frame, for every bot that uses it. |
| [**fuzzy**](reference/fuzzy.md) | `fuzzy SENSE in LO..HI { NAME => VALUE, ... }` | A smooth answer: the names are spread evenly over the range and their values blended by where the sense is. |
| [**use**](reference/use.md) | `use SKILL;   use SKILL(SETTING: VALUE, ...);   use ... on GROUP;` | Turn a skill on for my bot (or a group), or change the settings of one already on. |
| [**drop**](reference/drop.md) | `drop SKILL;   drop SKILL on GROUP;` | Turn a skill off. What it was adding stops at once. |
| [**SKILL.SETTING**](reference/SKILL_SETTING.md) | `SKILL.SETTING` | Read or set one setting of a skill my bot is using. |
| [**on GROUP**](reference/on_GROUP.md) | `use ... on GROUP;   drop ... on GROUP;` | Do it to every bot in a group at once. |
| [**my.group**](reference/my_group.md) | `my.group` | The name of my bot's group. |
| [**sim**](reference/sim.md) | `sim NAME() { ... }` | A director for Go: written like an action, on a script node in the cell that isn't wired to any object. |

## Mannequins

The MotionBricks mannequin as a bot: the AI makes his every step; send him somewhere, sit him down (Part 8, section 11).

| Word | Written | What it means |
|---|---|---|
| [**walk_to**](reference/walk_to.md) | `walk_to(TARGET);` | Walk there, and wait until he's there. |
| [**run_to**](reference/run_to.md) | `run_to(TARGET);` | Run there, and wait until he's there. |
| [**sit_on**](reference/sit_on.md) | `sit_on("SEAT");` | Walk to a seat and sit down; waits until he's sat. |
| [**stand_up**](reference/stand_up.md) | `stand_up();` | Stand up from the seat; waits until he's on his feet. |
| [**perform**](reference/perform.md) | `perform("CLIP");` | Do one of the mannequin's clips, start to end; waits until he's done. |

## Cells

Places: loading a cell.

| Word | Written | What it means |
|---|---|---|
| [**load_cell**](reference/load_cell.md) | `load_cell("NAME");` | Opens a cell of the project by its name. |

## Time

How long a frame took, how long Play has run.

| Word | Written | What it means |
|---|---|---|
| [**dt**](reference/dt.md) | `dt` | Seconds the last frame took. |
| [**time**](reference/time.md) | `time` | Seconds since Play began. |

## Maths

Numbers, operators and maths functions.

| Word | Written | What it means |
|---|---|---|
| [**operators**](reference/operators.md) | `+  -  *  /  %     <  >  <=  >=  ==  !=     &&  ||  !` | Arithmetic, comparisons, and/or/not. |
| [**sin cos atan2**](reference/sin_cos_atan2.md) | `sin(DEGREES)   cos(DEGREES)   atan2(Y, X)` | Trigonometry in degrees. |
| [**abs sqrt floor**](reference/abs_sqrt_floor.md) | `abs(X)   sqrt(X)   floor(X)` | Size without sign, square root, round down. |
| [**min max clamp**](reference/min_max_clamp.md) | `min(A, B)   max(A, B)   clamp(X, LO, HI)` | The smaller, the bigger, kept between two values. |
| [**random**](reference/random.md) | `random(N)` | A random number from 0 up to N. |

## Debugging

Seeing what a script is doing.

| Word | Written | What it means |
|---|---|---|
| [**print**](reference/print.md) | `print("WORDS");   print("WORDS", VALUE);` | Shows words (and a value) on screen in Play. |

## Coming next

Words in the design that aren't built yet.

| Word | Written | What it means |
|---|---|---|
| [**stop**](reference/stop.md) | `stop(OBJECT);` | Ends every task an object has. *(planned)* |
| [**only_one**](reference/only_one.md) | `only_one` | At the top of a function: only one copy of it may run. *(planned)* |

## A-Z

[abs sqrt floor](reference/abs_sqrt_floor.md) · [action](reference/action.md) · [animate](reference/animate.md) · [assignment](reference/assignment.md) · [Attributes > Action](reference/attributes_action.md) · [blast](reference/blast.md) · [blocked](reference/blocked.md) · [break](reference/break.md) · [calling a function](reference/call.md) · [cell](reference/cell.md) · [click](reference/click.md) · [clouds](reference/clouds.md) · [comments](reference/comments.md) · [create](reference/create.md) · [distance](reference/distance.md) · [drop](reference/drop.md) · [dt](reference/dt.md) · [fn](reference/fn.md) · [fuzzy](reference/fuzzy.md) · [game page](reference/game_page.md) · [game.json](reference/game_json.md) · [grass](reference/grass.md) · [hit](reference/hit.md) · [hit.speed](reference/hit_speed.md) · [hit.x hit.y hit.z](reference/hit_xyz.md) · [if](reference/if.md) · [image](reference/image.md) · [include](reference/include.md) · [key.](reference/key.md) · [let](reference/let.md) · [load_cell](reference/load_cell.md) · [loop_anim](reference/loop_anim.md) · [loop_sound](reference/loop_sound.md) · [main](reference/main.md) · [main.hd](reference/main_hd.md) · [min max clamp](reference/min_max_clamp.md) · [model](reference/model.md) · [mouse.move_x mouse.move_y](reference/mouse_move.md) · [move](reference/move.md) · [my](reference/my.md) · [my.ambient](reference/my_ambient.md) · [my.bounce](reference/my_bounce.md) · [my.friction](reference/my_friction.md) · [my.group](reference/my_group.md) · [my.mass](reference/my_mass.md) · [my.pan my.tilt my.roll](reference/my_angles.md) · [my.passable](reference/my_passable.md) · [my.scale](reference/my_scale.md) · [my.visible](reference/my_visible.md) · [my.x my.y my.z](reference/my_xyz.md) · [on](reference/on.md) · [on GROUP](reference/on_GROUP.md) · [on key](reference/on_key.md) · [only_one](reference/only_one.md) · [operators](reference/operators.md) · [perform](reference/perform.md) · [physics](reference/physics.md) · [plant](reference/plant.md) · [plant settings](reference/plant_settings.md) · [play_anim](reference/play_anim.md) · [play_sound](reference/play_sound.md) · [player](reference/player.md) · [print](reference/print.md) · [push](reference/push.md) · [ragdoll](reference/ragdoll.md) · [random](reference/random.md) · [remove](reference/remove.md) · [return](reference/return.md) · [run_to](reference/run_to.md) · [script node](reference/script_node.md) · [shared library](reference/shared_library.md) · [sim](reference/sim.md) · [sin cos atan2](reference/sin_cos_atan2.md) · [sit_on](reference/sit_on.md) · [skill](reference/skill.md) · [SKILL.SETTING](reference/SKILL_SETTING.md) · [sound](reference/sound.md) · [stand_up](reference/stand_up.md) · [stop](reference/stop.md) · [stop on](reference/stop_on.md) · [stop_sound](reference/stop_sound.md) · [task](reference/task.md) · [time](reference/time.md) · [true false](reference/true_false.md) · [use](reference/use.md) · [var](reference/var.md) · [var my.](reference/var_my.md) · [wait](reference/wait.md) · [wait_anim](reference/wait_anim.md) · [wait_late](reference/wait_late.md) · [wait_seconds](reference/wait_seconds.md) · [walk_to](reference/walk_to.md) · [while](reference/while.md) · [wind](reference/wind.md) · [world](reference/world.md) · [you](reference/you.md)

