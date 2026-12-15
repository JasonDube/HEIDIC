# HEIDIC Manual, Part 3: Events and `you`

[Contents and glossary: every word, with an example](00_contents.md) · [Part 1: Actions and wait](01_wait.md) · [Part 2: Declarations](02_declarations.md) · [Part 4: Keys, the mouse and the player](04_keys.md) · [Part 5: Sound](05_sound.md) · [Part 6: Animation](06_animation.md) · [Part 7: Physics](07_physics.md) · [Part 8: Bots](08_bots.md) · [Part 9: The game, main and include](09_game.md)

> Status (Dec 13 2026): **built** in LIME (step 3): `on hit`, `on blocked`, `stop on`, `you`, `hit.x/y/z`, `move`, `create`, `my.passable`, and the checks in section 9. Demos: open HeidicDemo's `cells/turret.cell` and press F8 (the script is `scripts/turret.hd`); and `cells/pickup.cell` (`scripts/pickup.hd`): walk through the coins and up to the post.

An action runs its own code: it turns, it waits, it walks. An **event** is something that happens *to* it from outside: a bullet hits it, or it walks into a wall. In GameStudio you switched each kind of event on with an `enable_` flag and named one function to run for all of them (`my.event = compute_shot_pos;`). In HEIDIC you write what should happen right inside the action, in an **`on` block**.

---

## 1. An `on` block

```
var my.health = 100;

action guard() {
    on hit {
        my.health -= 25;
    }
    while my.health > 0 {
        wait(1);
    }
    remove(my);
}
```

- **`on hit { ... }` means "whenever something hits me, do this."** The block doesn't run when the action reaches it; it runs each time the event happens.
- **Reaching the block is what switches it on.** From then on, until the action ends, every hit runs it. There's no `enable_` flag to forget: no block, no reaction. Put `on` blocks at the top of the action, so they're on from the start.
- **It belongs to its object.** Ten guards with this action each react to their own hits, with their own `my`.
- **When the action ends, its `on` blocks end with it.** A removed object reacts to nothing.

---

## 2. A block runs beside the action

When the event happens, the block starts as its own **task** (Part 1), with the same `my`, next to the action. The action doesn't stop and wait for it.

- **The block can `wait`.** It can play the "hit in the head" stagger over a second while the action's own loop keeps going.
- **It has its own locals.** A `let` inside the block is new each time the block runs.
- **One at a time.** While the block is still running from the last hit, new hits are skipped. A burst of bullets doesn't start ten staggers at once. To count every hit, keep the block short (no `wait`), and do the slow part somewhere else.
- **Once per touch.** Two objects pressed together are one hit, when they first touch, not one hit every frame they stay touching.

---

## 3. `you`: the other object

Inside an `on` block, **`you` is the other object**: the bullet that hit me, or the guard I walked into. It reads the same way `my` does.

```
on hit {
    my.health -= you.damage;     // the bullet's own value (var my.damage = 25; at the top)
    remove(you);                 // the bullet is used up
}
```

- **`you.x`, `you.pan`, `you.health`:** any built-in value, or any value declared with `var my.` (Part 2).
- **Changing `you` works too:** `you.visible = false;`, `remove(you);`.
- **After `remove(you)`, `you` can still be read** in the rest of the block: its last place, its values. That's why GameStudio's `vec_set(bullet_pos, you.pos)` ("store the bullet's coords before they get lost") isn't needed.
- **Outside an `on` block, `you` has one other meaning:** in an action started by `create` (section 6), `you` is the object that created it, for example the gun that fired the bullet.
- **In `main` there's no `you`**: using it there is a mistake, shown in red. Anywhere else with no `you` at that moment (an action that wasn't created), the task stops with a red line saying so.

---

## 4. `hit`: where it happened

Inside `on hit`, **`hit.x`, `hit.y`, `hit.z`** are the point where the two objects touched (feet, as `my.x/y/z`). GameStudio's damage script copied the bullet's position for this; here it's kept for you.

```
on hit {
    let height = hit.y - my.y;      // how far up from my feet
    if height > 5.5 { print("head"); }
    else if height > 3 { print("body"); }
    else { print("legs"); }
}
```

---

## 5. The events in this part

| Event | Happens when | `you` is |
|---|---|---|
| `on hit` | something moving runs into me, or I move into something | the other object |
| `on blocked` | I move into the cell itself: the floor, a wall, the terrain | nothing (there's no other object) |
| `on hit` | the player walks into me (or through me, if I'm passable) | the player |

- **Only `move` makes hits.** An object moved by setting `my.x` directly jumps there without touching anything on the way, as in GameStudio. Use `move` when it should collide.
- **Both sides get `hit`.** When the bullet runs into the guard, the bullet's `on hit` runs (you = the guard), and the guard's `on hit` runs (you = the bullet).
- **The player counts too.** Walking into an object with an action gives it `on hit`, with `you` as the player (`you.x/y/z` = where the player stands). A solid object stops the player and that counts as touching; a passable one (`my.passable = true;`) is walked through, which makes a pickup:

```
action pickup_coin() {
    my.passable = true;       // walked through, not bumped into
    on hit {
        coins_picked += 1;
        remove(my);
    }
}
```

  Once per touch: walk away and back for the next one. A script can read the player but can't move or remove it yet.
- **Later parts add more:** being clicked, being seen by another object, a key pressed. They're all `on` blocks the same way.

**How step 3 decides, in LIME:**
- **A thing or the cell?** An object with an action, or one made by `create`, is a *thing*: running into it is `hit`. Every other object (the floor, walls, rocks, anything with no action) is part of the *cell*: running into it is `blocked`.
- **Bodies are boxes.** Each object's body is the box around its shape, turned with it. Close enough for bullets and crates; a bumpy terrain counts as its whole box, so for now it's better left without `move` across it.
- **Already touching doesn't block.** Something a mover is already inside when it starts (the floor a guard stands on) doesn't stop it, so it can always move out.
- **Hidden objects have no body**, and neither do removed ones.

---

## 6. Moving and making objects

The damage tutorial needs two more words to make hits happen.

### `move(forward, sideways, up);`

Moves my object by those distances in feet, along the way it faces (`my.pan`, and `my.tilt` too: a tilted bullet flies up). Forward is the way a model file faces; sideways is to its right. It stops at the first thing in the way, and that stop is what fires `on hit` (or `on blocked`).

```
action bullet_fly() {
    while true {
        move(60 * dt, 0, 0);    // 60 feet a second, straight ahead
        wait(1);
    }
}
```

- **It returns how far it got**, in feet. Less than asked means something was in the way.
- **`my.passable = true;`** makes an object others move straight through: no hits. The player walks through it too, and that still gives it `on hit` (a pickup). (Ghosts, triggers, coins.)
- **An object never hits the object that created it**, so a bullet doesn't hit the gun on its first frame. (GameStudio's bullet skipped collisions for its first frame to get the same effect.)

### `create(MODEL, x, y, z, ACTION);`

Makes a new object from a declared model (Part 2: `model bullet = "bullet.glb";`) at that place, and starts its action straight away.

```
create(bullet, my.x, my.y + 5, my.z, bullet_fly);
```

- **It faces the way its creator faces**, so a bullet flies where the gun points.
- **In its action, `you` is the creator.**
- **Created objects belong to Play only.** When Play ends they're gone; the cell isn't changed.

---

## 7. Switching an event off: `stop on`

```
on hit {
    stop on hit;         // react to the first bullet only
    print("got me");
}
```

- **`stop on hit;`** switches my `on hit` off. Later hits do nothing (GameStudio's `my.event = null;`).
- **Reaching the `on hit` block again** (in a loop, say) switches it back on.

---

## 8. AUM 20's damage script in HEIDIC

How the event part of the guard and the bullet would read:

```
var my.health = 100;
var my.damage = 0;

model bullet = "bullet.glb";

action enemy() {
    on hit {
        stop on hit;                          // one bullet is enough
        let height = hit.y - my.y;
        if height > 5.5 { print("head shot"); }
        else if height > 3 { print("body shot"); }
        else { print("leg shot"); }
        remove(you);                          // the bullet is used up
    }
    while true { wait(1); }                   // standing - the stand animation goes here
}

action bullet_fly() {
    my.damage = 25;
    on hit { remove(my); }                    // it hit something with a body
    on blocked { remove(my); }                // it hit a wall
    let flown = 0;
    while flown < 250 {                       // gone after 250 feet
        flown += move(300 * dt, 0, 0);
        wait(1);
    }
    remove(my);
}
```

- **Gone from the original:** the three `enable_` flags, the `my.event =` lines, the copy of the bullet's position, the first-frame trick, `skill5` used as a "hit" flag.
- **Coming in later parts:** the player's gun firing on a key or mouse click (keys and the mouse), and the head, body and leg animations (animation).

---

## 9. What gets checked when the scripts are read

Mistakes are shown in red in Attributes > Action, on the script's node in the Node Graph, and on screen in Play:

- an `on` block outside an action;
- an event name HEIDIC doesn't know (`on hti`, with a "did you mean hit?" guess);
- `you` in `main` (section 3);
- `hit.x/y/z` outside an `on hit` block;
- `create` with a model that wasn't declared, or an action that doesn't exist.

---

## 10. Words this part adds

| Word | Written | Means |
|---|---|---|
| on | `on EVENT { ... }` | whenever EVENT happens to my object, run this |
| hit | `on hit { ... }` | something ran into me, or I ran into it |
| blocked | `on blocked { ... }` | I ran into the cell: floor, wall, terrain |
| you | `you.NAME` | the other object (in an `on` block), or my creator |
| hit.x hit.y hit.z | `hit.y` | where the hit happened, in feet |
| stop on | `stop on EVENT;` | switch my `on` block for EVENT off |
| move | `move(forward, sideways, up)` | move, stopping at things in the way; returns feet moved |
| my.passable | `my.passable = true;` | others move through me with no hit |
| create | `create(MODEL, x, y, z, ACTION);` | make an object during Play and start its action |

---

## 11. Build step 3

1. Collision for `move`: objects' boxes and the cell's floor and walls (the same ones Play's walk uses).
2. `on hit`, `on blocked`, `stop on`, as tasks beside the action, one at a time, once per touch.
3. `you` and `hit.x/y/z`.
4. `create` and `my.passable` (`model` from Part 2 is built first; Part 2 comes before this step).
5. The checks in section 9.

**Demo:** a turret cell. A turret `create`s a bullet every 2 seconds. Bullets fly at three guards standing at different distances. Each guard prints where it was hit and falls over (its `my.roll` turned) on the third hit. Bullets that miss stop at the back wall.
