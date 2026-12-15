# HEIDIC Manual, Part 7: Physics and ragdolls

[Contents and glossary: every word, with an example](00_contents.md) · [Part 1: Actions and wait](01_wait.md) · [Part 2: Declarations](02_declarations.md) · [Part 3: Events and you](03_events.md) · [Part 4: Keys, the mouse and the player](04_keys.md) · [Part 5: Sound](05_sound.md) · [Part 6: Animation](06_animation.md) · [Part 8: Bots](08_bots.md) · [Part 9: The game, main and include](09_game.md)

> Status (Dec 14 2026): **built** in LIME (step 7): `physics`, `my.mass`, `my.bounce`, `my.friction`, `push`, `blast`, `hit.speed`, `ragdoll`, and the checks in section 8. Demo: open HeidicDemo's `cells/physics.cell` and press F8, then shoot the crates, the grey boulder and Hild; N1 sets off a blast in the stack (the script is `scripts/physics.hd`).

So far a script moves its object itself: `my.x += 5 * dt`, `move(...)`. **Physics** is the other way: hand the object to LIME's physics (PhysX) and it falls, tumbles, bounces off walls and knocks other things over by itself. The script nudges it instead of placing it.

GameStudio did this with about 60 commands: `physX_open()`, then `pXent_settype(my, PH_RIGID, PH_BOX)`, `pXent_setelasticity`, `pXent_addvelcentral(my, vector(...))` and so on. HEIDIC keeps GameStudio's good idea (an object belongs either to the script or to physics, and you push a physics object rather than setting where it is) with fewer, plainer words:

```
action crate() {
    physics(my);                 // it falls and tumbles from now on
    my.bounce = 30;              // a little bounce
}
```

There's no `physX_open()`: physics is there whenever a script uses it.

---

## 1. Handing an object to physics: `physics`

```
physics(my);              // falls and tumbles - its own shape
physics(my, box);         // ... as a box around it
physics(my, ball);        // ... as a ball (it rolls)
physics(my, still);       // a solid that never moves: things land on it and bounce off it
physics(my, off);         // back to the script, where it is now
```

- **`physics(my);`** makes my object a body that falls, tumbles and collides, using **its own shape** (a shrink-wrap around the model, without dents).
- **A shape after the comma** is for when its own shape isn't what you want: `box` (a crate), `ball` (a barrel on its side, a boulder, a ball). The shape is only how physics sees the object; the model looks the same.
- **`still`** makes something solid for physics without moving it: a ramp, a table that crates land on. **The cell itself (floor, walls, anything not handed to physics) is already solid.** You only need `still` for an object a script also moves, like the lift.
- **`off`** hands the object back to the script, standing where physics left it. GameStudio's `pXent_settype(my, 0, 0)`.
- **`physics(you, ...)`** works too: a bullet's `on hit` can knock its target loose.
- **When Play ends**, everything physics moved is put back as it was in the editor, the same as anything a script moves.

---

## 2. Whose object is it: reading and setting

Once an object is in physics' hands:

- **Reading `my.x`, `my.y`, `my.z`, `my.pan`, `my.tilt`, `my.roll` works as always**: where physics has put it right now.
- **Setting them is a red line in Play:** `crate line 12: my is in physics' hands - push it, or physics(my, off) first`. Physics owns where it is; a script that set it too would fight it every frame.
- **`move(...)` is the same:** use `push`. (Moving the object around in the editor is fine: that's before Play.)

---

## 3. What it's made of: `my.mass`, `my.bounce`, `my.friction`

```
my.mass = 40;          // pounds
my.bounce = 60;        // 0 (a sack of flour) to 100 (a rubber ball)
my.friction = 20;      // 0 (ice) to 100 (rubber on stone)
```

- **`my.mass`** is its weight in pounds. Without it, physics works it out from the object's size, as if it were solid wood. Heavier things are harder to push and knock lighter ones aside.
- **`my.bounce`**, 0 to 100: how much of its speed it keeps when it hits something. The start is 20.
- **`my.friction`**, 0 to 100: how much it grips when it slides. The start is 50.
- **Set them before or after `physics(my)`**: either way works. They're values on the object like `my.ambient`, so `print("mass", my.mass)` reads them.

---

## 4. Pushing: `push`

```
push(my, 0, 0, 20);          // jump: 20 feet a second, straight up
push(my, 30, 0, 0);          // a shove forward, 30 feet a second
push(you, 50, 0, 10);        // in on hit: knock what hit me (or what I hit) away
```

- **`push(WHO, FORWARD, SIDEWAYS, UP);`** gives an object a kick of speed, in **feet a second**, added to what it already has.
- **The directions are its own**, like `move` (Part 3): forward is where it faces, sideways is to its right, up is its up. A crate on its side pushed "up" goes sideways. To push by the world's directions instead, add `world`: `push(my, 0, 0, 20, world);` is always straight up.
- **WHO is `my` or `you`.** Pushing something that isn't in physics' hands does nothing, with a red line in Play the first time.
- **A push happens once**, like a kick. A steady push (a rocket, wind) is a push every frame, inside a `while` with `wait(1)`.
- GameStudio had `pXent_addvelcentral`, `pXent_addvellocal`, `pXent_addforcecentral`, `pXent_addforcelocal` and `pXent_addforceglobal`. In HEIDIC, `push` covers them.

---

## 5. A blast: `blast`

```
blast(hit.x, hit.y, hit.z, 15, 60);    // at where I was hit: 15 feet across, 60 feet a second at the middle
```

- **`blast(X, Y, Z, RADIUS, SPEED);`** pushes **every** physics object within RADIUS feet of the point straight away from it.
- **The push fades with distance:** the full SPEED (feet a second) right at the point, half of it halfway out, nothing at the edge.
- **Ragdolls feel it too** (section 7): a grenade throws the guards.
- GameStudio's `pXent_addexplosion`, but for everything at once instead of one object at a time.

---

## 6. Physics and events

**`on hit` (Part 3) works for physics objects too.** When a physics object strikes something (the floor, a wall, another object), its `on hit` runs, with `you` and `hit.x/y/z` filled in as before.

```
sound thud = "thud.wav";

action crate() {
    physics(my, box);
    on hit {
        if hit.speed > 10 { play_sound(thud, my); }   // only when it lands hard
    }
    while true { wait(1); }
}
```

- **`hit.speed`** (new) is how fast the two things met, in feet a second. A crate settling on the floor would hit many times a second at a crawl; `hit.speed` tells a slam from a nudge.
- **`you` is the other object**, or nothing when it's the cell's own floor or walls (see choice 6).
- Like every `on hit`, it happens once per touch, not every frame they stay touching.

---

## 7. Ragdolls: `ragdoll`

```
action guard() {
    loop_anim("idle");
    on hit {
        stop on hit;                      // stop listening for hits: one shot is enough
        ragdoll(my, you);                 // go limp, knocked the way the bullet was going
        remove(you);
    }
    while true { wait(1); }
}
```

- **`ragdoll(my);`** makes a character go limp **from the pose it's in right now**, mid-stride or mid-stagger, and fall wherever gravity and the room take it. (Helghast's ragdoll template in AUM 92 was loved for exactly this.)
- **`ragdoll(my, you);`** also knocks it the way `you` was moving, at the point where `you` struck: a bullet's hit throws the body back, a hit on the leg spins it round.
- **Its joints bend like a body's:** knees and elbows one way, within limits. LIME builds them from the character's skeleton; there are no joints to write.
- **It stays down.** The character's animation stops while it's a ragdoll; `play_anim` on it does nothing until Play ends.
- **A ragdoll needs bones.** It works on a character with a skeleton (the kind LIME rigs and the villagers use). A model with only recorded clips, like AUM 20's guard from Part 6, has no bones for physics to swing; `ragdoll` on one is a red line in Play: `aum_enemy_1 has no skeleton - a ragdoll needs bones`.
- **When Play ends**, everyone is standing where they were in the editor.
- **A character with bones plays bone clips.** `loop_anim("idle")` on one looks for `idle.limeanim.json` in the project's `clips/<its name>/`, then in `Documents/mocap/ours/<its name>/`. That's why the demo's guard is named **Hild**: her clips are in `Documents/mocap/ours/Hild/`. Without a clip she can still go limp, but from her bind pose, so `ragdoll` on a character that isn't playing a clip is a red line too.

---

## 8. What gets checked

When the scripts are read (red in Attributes > Action, on the script's node, and on screen in Play):

- `physics` with a word it doesn't know after the comma (with the list: box, ball, still, off);
- `push` without three numbers;
- `blast` without five numbers;
- `my.bounce` or `my.friction` set to a number outside 0 to 100, or `my.mass` to 0 or less;
- any of these with `my` in `main`, which has no object.

During Play (red on screen, the task carries on):

- setting `my.x` (and the rest) or calling `move` on an object in physics' hands, once per object;
- pushing something that isn't in physics' hands;
- `ragdoll` on a model without a skeleton.

---

## 9. Words this part adds

| Word | Written | Means |
|---|---|---|
| physics | `physics(my);`  `physics(my, box);`  `physics(my, off);` | hand an object to physics (its own shape, box, ball, still) or back to the script |
| my.mass | `my.mass = 40;` | its weight in pounds |
| my.bounce | `my.bounce = 60;` | 0 to 100: how much speed it keeps when it hits something |
| my.friction | `my.friction = 20;` | 0 to 100: how much it grips when it slides |
| push | `push(my, 0, 0, 20);` | a kick of speed in feet a second: forward, sideways, up (its own, or `world`) |
| blast | `blast(hit.x, hit.y, hit.z, 15, 60);` | push every physics object near a point away from it |
| hit.speed | `if hit.speed > 10 { ... }` | in `on hit`: how fast the two things met, feet a second |
| ragdoll | `ragdoll(my);`  `ragdoll(my, you);` | go limp from the pose it's in, maybe knocked by you |

---

## 10. Build step 7

1. `physics`, `my.mass`, `my.bounce`, `my.friction`, through LIME's PhysX bodies (`world/Physics.cpp`).
2. `push` and `blast`.
3. `on hit` for physics objects, with `hit.speed`.
4. `ragdoll`, through LIME's ragdolls (`world/Ragdoll.cpp`), starting from the character's pose with the push of what hit it.
5. Everything back as it was when Play ends.
6. The checks in section 8.

**Demo (built):** `cells/physics.cell`, Part 4's room with a stack of six crates and a grey boulder. Each bullet makes a small blast where it strikes (`gun.hd`), so a shot knocks a crate off the stack; a hard hit prints `crash!` with `hit.speed`; N1 sets off a big blast in the middle of the stack. A line on screen says so when Play starts. Behind the stack stands Hild (a LIME character with bones), breathing in her idle clip; shoot her and she goes limp, falling the way the bullet was going. Stop Play and everything is back where it was.

---

## 11. Choices to check

These are my picks; change any before it's built:

1. **One word, `physics`, with the shape after the comma**, instead of GameStudio's type and hull numbers. Its own shape when none is given.
2. **Setting `my.x` on a physics object is a red line**, not a teleport, the way GameStudio kept the two apart.
3. **Pounds and feet a second** for mass and push, and 0 to 100 for bounce and friction, like GameStudio's own scale.
4. **`push` uses the object's own directions, like `move`**, with `world` for the world's.
5. **No joints in this part** (hinge, ball, rope: doors, chains, a swinging sign). LIME has them; they'd be their own part.
6. **For `on hit` from the cell's own floor and walls, `you` is nothing.** A script that uses `you` there needs a way to ask: `if you { ... }`. That could come with this part.
7. **No character controller** (GameStudio's `PH_CHAR`): the player already walks with LIME's own walk, and bots have Cortex.
8. **Getting up** from a ragdoll (LIME can blend a fallen character back into a get-up clip) is left for later, unless you want `get_up(my);` here.
