# HEIDIC manual - contents and glossary

Every word of HEIDIC game script, by category. Each word has its own page: what it does, an example, and words that go with it.
New words get a page the day they're built. Status: **built** words work in LIME now; *planned* ones are designed but not built.

**Chapters:** [1. Actions and wait](01_wait.md)

## Program structure

How a script is laid out: where the game starts, actions, functions, locals, comments.

| Word | Written | What it means |
|---|---|---|
| [**main**](reference/main.md) | `fn main(): void { ... }` | Where the game starts. Runs once when Play starts. |
| [**main.hd**](reference/main_hd.md) | `main.hd` | The project's first script file, in the project folder. |
| [**action**](reference/action.md) | `action NAME() { ... }` | Code that belongs to an object and runs for as long as it lives. |
| [**Attributes > Action**](reference/attributes_action.md) | `Attributes > Action (in LIME)` | Where you give an object its action. |
| [**fn**](reference/fn.md) | `fn NAME(): void { ... }` | Defines a function: code you can start from an action or from main. |
| [**calling a function**](reference/call.md) | `NAME();` | Starts a function, with the same my. |
| [**let**](reference/let.md) | `let NAME = VALUE;` | Makes a local number, kept across waits. |
| [**assignment**](reference/assignment.md) | `NAME = VALUE;   NAME += VALUE;   (also -=  *=  /=)` | Changes a local or a my value. |
| [**return**](reference/return.md) | `return;` | Ends this function or action here. |
| [**comments**](reference/comments.md) | `// to the end of the line      /* ... */` | Notes for people; Nitro skips them. |
| [**true false**](reference/true_false.md) | `true   false   (also on   off)` | 1 and 0. |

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
| [**you**](reference/you.md) | `you` | The other object in an event: the bullet that hit me. *(planned)* |
| [**events**](reference/events.md) | `my.event = NAME;` | A function that runs when something happens to my object. *(planned)* |
| [**stop**](reference/stop.md) | `stop(OBJECT);` | Ends every task an object has. *(planned)* |
| [**only_one**](reference/only_one.md) | `only_one` | At the top of a function: only one copy of it may run. *(planned)* |

## A-Z

[abs sqrt floor](reference/abs_sqrt_floor.md) · [action](reference/action.md) · [assignment](reference/assignment.md) · [Attributes > Action](reference/attributes_action.md) · [break](reference/break.md) · [calling a function](reference/call.md) · [comments](reference/comments.md) · [dt](reference/dt.md) · [events](reference/events.md) · [fn](reference/fn.md) · [if](reference/if.md) · [let](reference/let.md) · [load_cell](reference/load_cell.md) · [main](reference/main.md) · [main.hd](reference/main_hd.md) · [min max clamp](reference/min_max_clamp.md) · [my](reference/my.md) · [my.ambient](reference/my_ambient.md) · [my.pan my.tilt my.roll](reference/my_angles.md) · [my.scale](reference/my_scale.md) · [my.visible](reference/my_visible.md) · [my.x my.y my.z](reference/my_xyz.md) · [only_one](reference/only_one.md) · [operators](reference/operators.md) · [print](reference/print.md) · [random](reference/random.md) · [remove](reference/remove.md) · [return](reference/return.md) · [sin cos atan2](reference/sin_cos_atan2.md) · [stop](reference/stop.md) · [task](reference/task.md) · [time](reference/time.md) · [true false](reference/true_false.md) · [wait](reference/wait.md) · [wait_late](reference/wait_late.md) · [wait_seconds](reference/wait_seconds.md) · [while](reference/while.md) · [you](reference/you.md)

