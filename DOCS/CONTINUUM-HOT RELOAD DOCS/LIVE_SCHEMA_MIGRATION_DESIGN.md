# CONTINUUM: Live Schema Migration — The Design Case

**Status:** design proposal · 2026-09-19
**Supersedes:** the completion claims in `COMPONENT_HOTLOAD_STATUS.md`, `HOT_RELOAD_COMPLETE.md`, and `HOT_RELOAD_IMPLEMENTATION_STATUS.md` (see §1)
**Audience:** someone deciding whether HEIDIC is worth a second look

---

## 0. The thesis

> **HEIDIC is the language where you change the data model of a running world.**

Not a nicer C++. Not another data-oriented syntax — Jai, Odin, Zig and Beef got there first and are years ahead. One claim, narrow and checkable: *you can add, remove, rename, retype or reinterpret a component's fields while the game is running, and every entity that already exists — in memory and on disk — arrives correctly on the other side, or the compiler refuses to build.*

Everything in this document exists to make that sentence true and defensible. Every feature that doesn't serve it is a distraction, including syntax.

### Why this thesis and not another

The honest scoring of HEIDIC's current feature set against the field:

| Feature | Prior art | Verdict |
|---|---|---|
| Nicer syntax than C++ | Jai, Odin, Zig, C3, Beef | Table stakes. Zero differentiation |
| SOA layouts (`mesh_soa`) | Odin `#soa`, Jai SOA | Solved elsewhere. **Zero uses in our own codebase** |
| Shader embedding | Circle C++, Slang | Losing position |
| `FrameArena` | Zig/Odin/Jai allocators | An idiom, not a feature |
| Transpile to C++ | Haxe, Nim | Liability — errors surface in generated code |
| ECS as language syntax | Libraries only (EnTT, flecs, Bevy) | Contested but real |
| **Live schema migration** | **Almost nobody** | **The thesis** |

Hot-reloading *code* is well-trodden: Beef, Live++, Unreal Live Coding, Zig incremental. Hot-reloading *code + schema + live data* is not. That's the gap.

---

## 1. Where we actually are

The existing status docs claim 100% complete. They are wrong, and one of them contradicts itself on the same page — asserting "Migration Logic (100%)" directly above a code block reading `// TODO: Implement actual entity data migration / Currently just a placeholder`. This section replaces them.

### What genuinely works

Real, in `src/codegen.rs` and `stdlib/entity_storage.h`, not stubbed:

- `@hot` parsing for components, systems, shaders, resources (`lexer.rs:73`, `parser.rs:69–146`)
- Per-component metadata emission: version, size, field signature (`codegen.rs:832–850`)
- Version persistence across runs via `.heidic_component_versions.txt` (`codegen.rs:860–895`)
- Layout-change *detection* by comparing field signatures (`codegen.rs:907–934`)
- Migration function generation — genuinely emitted, ~70 lines of generator (`codegen.rs:1056–1129`)
- A sparse-set ECS: packed dense array, O(1) get/has, swap-with-last removal (`entity_storage.h`)
- Correct iterator-invalidation handling — entity IDs are snapshotted into a vector before the mutation loop, which is the right call and easy to get wrong

That is a real skeleton. The detection half of the problem is solved.

### Three defects

**1.1 — Old bytes are read through the new type.** The generated migration does:

```cpp
Position* old_comp_ptr = g_storage.get_component<Position>(e);
Position old_comp = *old_comp_ptr;          // NEW layout, OLD bytes
if (has_x_in_old) new_comp.x = old_comp.x;  // read at the NEW offset of x
```

The field-existence check is correct — `old_sig.find("x:f32")` does tell you whether `x` existed. But the *read* then happens at the new struct's offset for `x`. Nothing anywhere records the old **offsets**.

Consequences:

| Change | Result |
|---|---|
| Append a field at the end | Existing offsets unchanged → **works by accident** |
| Insert a field in the middle | Every later field reads from the wrong offset → silent garbage |
| Reorder fields | Same |
| Change a type (`f32`→`f64`) | Sizes and all later offsets shift → garbage |
| Remove a field | Later fields shift → garbage |

And independent of field order: `std::vector<T> dense` was allocated with the *old* `sizeof(T)`. Reading a *larger* new `T` out of it reads past each element — undefined behaviour for every element, not just the last.

**1.2 — No entity state survives the reload.** There is no serialization anywhere: zero hits for `serialize`, `persist`, `fwrite`, or `ofstream` in `entity_storage.h` or the codegen. Only the *version metadata* is persisted, to a text file.

This is the structural problem, not a bug. A component's layout is a `struct` in the main translation unit. Changing it requires recompiling the executable, which means restarting the process, which means `g_storage` is freshly constructed. So when `check_and_migrate_hot_components()` runs, it iterates entities the **new** code created moments earlier and copies new-format data to new-format data.

**The current architecture cannot preserve entity data across a component layout change.** No amount of fixing §1.1 changes that.

**1.3 — The hot-DLL path is Windows-only.** `codegen.rs:634–643` emits `LoadLibraryA` and `GetProcAddress`. On Linux — the development and target platform — `@hot system` reload is dead code.

### Why the test appeared to pass

It didn't. The named test case never instantiated the components it declares.

`bouncing_balls.hd` declares `@hot component Position { x, y, z, size, bloat }` and then says so itself, twice:

```
// Note: Once we have entity storage, we'll use actual entities with Position/Velocity components
// For now, we use simple arrays to store ball data
...
// Note: Ball positions/velocities are managed internally in C++ for now
let ball_count: i32 = 5;
```

Two corroborating details:

- **`.heidic_component_versions.txt` reads `Position:1:...` and `Velocity:1:...`** — version 1 for both. Despite `bloat:double` sitting in the signature, the version never incremented, so no layout change was ever committed through the detection path.
- **The "5 entities" in the status doc is `ball_count = 5`**, a literal in `main()` printed near the migration logging. Not an entity count.

So the migration path has never run against a populated storage. The feature was reported complete on the strength of a test that declares components, creates no entities, and prints a number that happens to be five.

This is worth dwelling on, because it's not sloppiness — it's the default outcome when the test is written from the same mental model as the implementation. Both "worked" because neither had a concept of old data. Any real version of this feature needs adversarial tests — insert-in-middle, retype, reorder, rename — as its *first* tests, and they need to fail before anything is built.

---

## 2. What the prior art gets wrong

| System | Does | Misses |
|---|---|---|
| **Erlang/OTP `code_change/3`** | The right idea, shipped 1990s. Hot code upgrade hands you old state, you return new state. Supervised, rollback-able | State is a dynamically typed term — no layout descriptors, no data-locality control. The transform is hand-written every time with **no static check that it's total**. Nothing stops you forgetting a field |
| **Database migrations** (Rails, Alembic, Flyway) | The most mature version of this problem anywhere. Versioned, ordered, up/down, checksummed | Offline. The schema lives outside the language, so the compiler can't check that code and schema agree |
| **Unity domain reload** | Serializes what it can across a script reload | Loses everything not `[SerializeField]`. Takes seconds. DOTS versions entities but won't migrate layouts live |
| **Unreal Live Coding** | Reloads function bodies in-process, fast | **Explicitly cannot change a `UCLASS`'s member layout** — that needs a full restart. This is precisely our gap, in the biggest engine in the industry |
| **Bevy / `bevy_reflect`** | Runtime type descriptions good enough to *describe* a migration | Scene migration is a known open problem. No live layout migration |
| **Beef** | Hot code reload as a headline feature; reportedly handles some data layout change. **The closest competitor** — worth benchmarking directly before claiming novelty | Not schema-versioned, no on-disk story, no totality guarantee that I'm aware of |
| **flecs** | Runtime-typed components with size/alignment and lifecycle hooks — you *could* build migration on it | Doesn't provide it, and no compiler enforces anything |

**The gap, precisely:** nobody combines *(a)* a compiler that knows your component layouts, *(b)* runtime storage that survives a code swap, and *(c)* a static guarantee that every layout change has a total migration.

Each piece exists somewhere. The combination is the claim.

---

## 3. What live schema migration actually requires

Seven requirements. The first two are architectural and nothing works without them.

### R1 — Component data must not live in code that recompiles

This is §1.2's fix and it's the foundation. Storage becomes **type-erased**: raw byte buffers plus a runtime layout descriptor.

```c
typedef struct {
    const char* name;
    TypeTag     type;
    uint32_t    offset;
    uint32_t    size;
} FieldDesc;

typedef struct {
    const char* name;
    uint32_t    version;
    uint32_t    stride;
    uint32_t    align;
    FieldDesc*  fields;
    uint32_t    field_count;
} LayoutDesc;

typedef struct {
    uint8_t*    data;        // stride * count
    EntityId*   entities;
    uint32_t    count, capacity;
    LayoutDesc* layout;      // what these bytes mean, right now
} ColumnStorage;
```

The generated code still gets typed views — `Position*` into the buffer — so authored code is unchanged and pays nothing. But the *storage* no longer has a compile-time type, so a recompile of the game logic doesn't invalidate it.

This is how flecs works and how every database engine works. It's the price of admission and it is not optional.

The world then lives somewhere that outlives a reload. Two viable homes:

- **A never-recompiled runtime module.** The world lives in `libeden_world.so`, which defines no component types. Game logic reloads around it.
- **A shared memory segment or separate process.** Survives a full crash, not just a reload. Higher ceiling, more work, and it makes the whole engine's threading story harder.

Start with the first.

### R2 — Both layouts must be describable at once

Migration needs the *old* `LayoutDesc`, not a string. Today we keep `field_signature` — enough to answer "did `x` exist," not "where was it."

So the compiler must emit a **versioned layout history** and keep it. Not the previous signature: the full descriptor chain, `v1…vN`, committed to the repo as a generated artifact, the way database migration files are.

That history is the schema of your game. It should be reviewable in a diff.

### R3 — Read old bytes through the old layout

With R2, §1.1's fix is direct:

```c
const FieldDesc* f = layout_find(old_layout, "x");
float x = f ? *(float*)(old_bytes + f->offset) : 0.0f;
```

Never `*(Position*)old_bytes`. The new type is not a valid lens on old memory, ever.

### R4 — Every change must have a total migration, and the compiler must prove it

This is where it stops being a library and becomes a language. Enumerate what can change and what each case needs:

| Change | Derivable by compiler? | Needs |
|---|---|---|
| Field added | Only with a declared default | Default **in the type declaration** |
| Field removed | Yes — discard | Nothing |
| Field reordered | Yes — match by name | Nothing |
| Type widened (`f32`→`f64`, `i32`→`i64`) | Yes — lossless | Nothing |
| Type narrowed (`f64`→`f32`, `i64`→`i32`) | No — lossy | Explicit block |
| Type changed incompatibly (`f32`→`string`) | No | Explicit block |
| **Field renamed** | **No — looks identical to remove+add** | `@renamed_from` |
| **Semantics changed** (metres→feet) | **No — name and type identical** | Explicit version bump + block |

The last two are the dangerous ones because they are **invisible to name-and-type matching**, which is all the current implementation does. A rename silently destroys data. A unit change silently corrupts it — and note we already found exactly that unit bug live in EDEN, where the Grove docs say metres and the entity-script API says feet.

The rule that makes this a guarantee:

> **If a layout change is not derivable, the compiler refuses to build until the author writes the migration.**

Not a warning. A build failure. A warning makes this a convention; an error makes it a property of the language.

### R5 — Migration is atomic

Migrate into a **new column**, swap the pointer on success, discard on failure. Never mutate in place.

The current code does `remove_component` then `add_component` per entity in a loop, so a failure halfway leaves a world where some entities are v3 and some are v4 — worse than a crash, because it's silent and it persists. Column-swap makes migration all-or-nothing for free, and it makes rollback trivial: keep the old buffer until frame end.

### R6 — The same descriptors migrate disk

This is the multiplier, and it's the part nobody has.

A `LayoutDesc` chain plus per-version migration functions is exactly what you need to load an *old saved level* into a new binary. The same machinery, pointed at a file instead of a buffer.

Unity can't do this. Unreal can't do this. Bevy lists it as unsolved. And it's the difference between "a neat hot-reload trick" and "I changed my component and my six months of saved test levels still open."

Given EDEN's filesystem-as-world premise, where levels are the user's actual data, this is arguably more valuable than the live case.

### R7 — Observable, dry-runnable, reversible

- Log every migration: component, `vN→vM`, entity count, per-field action taken.
- `--migrate-dry-run` reports what *would* happen with no writes.
- Keep old buffers until end of frame so a bad migration can be rolled back rather than debugged.
- Make the migration report a first-class editor view, not stdout.

---

## 4. The language surface

What HEIDIC has to add. Roughly this shape:

```heidic
@hot component Position {
    x: f32 = 0.0,
    y: f32 = 0.0,
    z: f32 = 0.0,
    size: f32 = 0.2,                 // default lives in the type, not the migration
    @renamed_from("bloat")
    swell: f32 = 0.0,                // rename declared, so data follows
}

// Only required for changes the compiler cannot derive.
migrate Position v3 -> v4 {
    swell = old.bloat * 2.0          // was a ratio, now a multiplier
}
```

Three changes, each earning its place:

1. **Field defaults in the declaration.** Today defaults are hardcoded per type in the generator (`get_default_value_for_type` → `0`, `0.0f`, `false`, `""`). A default of `0.0` for `size` is wrong — it makes every existing entity invisible. Only the author knows the right value, and the declaration is the only place it belongs.
2. **`@renamed_from`.** Turns the single most dangerous silent-data-loss case into a declared one.
3. **`migrate C vA -> vB { }` blocks**, with `old.*` bound to the previous layout. Required by the compiler exactly when derivation fails.

Note what's *not* here: no new syntax for anything except migration. That's deliberate. The thesis is the feature; the syntax should get out of the way.

---

## 5. The guarantee

Stated as something falsifiable:

> **For every component marked `@hot`, and every pair of consecutive versions `vN`, `vN+1`, there exists a total function migrating any valid `vN` instance to a valid `vN+1` instance — derived by the compiler where possible, written by the author where not, and the program does not build until it exists.**

That is a sentence a language designer will engage with, because it's a claim that can be checked and attacked. "A nicer C++ for games" is not.

Corollaries worth stating:

- A `@hot` component **cannot** be changed without either a derivable migration or an explicit one. No escape hatch, no `--force`.
- Migration is total, so it cannot fail at runtime on well-typed data. Runtime failure is then a bug in the compiler or the runtime, not in user code.
- Because migrations are ordered and versioned, `v1 → v9` composes from the chain. Old levels open. Always.

---

## 6. Build order

| Wave | Work | Why first |
|---|---|---|
| **W0** | Delete the false completion claims from the three status docs. Write the adversarial tests: insert-in-middle, retype, reorder, rename. **Watch them fail.** | The current tests can't distinguish a no-op from success (§1) |
| **W1** | Type-erased `ColumnStorage` + `LayoutDesc`, world in a never-recompiled module. Port `bouncing_balls`. Prove entity data survives a rebuild at all | R1. Nothing works before this |
| **W2** | Compiler emits the versioned layout history as a committed artifact. Migration reads old bytes at old offsets | R2, R3. This is where the adversarial tests start passing |
| **W3** | Field defaults in declarations; derivability analysis; **compile error** on non-derivable change; `migrate` blocks; `@renamed_from` | R4. This is where it becomes a language feature |
| **W4** | Column-swap atomicity, rollback, dry-run, migration report in the editor | R5, R7 |
| **W5** | Point the same descriptors at the level format. Old saves open in new binaries | R6. The multiplier |
| **W6** | Replace `LoadLibraryA`/`GetProcAddress` with `dlopen`/`dlsym` so any of this runs on the actual platform | §1.3. Could be done any time; trivial and currently blocking nothing else because nothing else works yet |

W1–W3 is the credible minimum. Below that there is no thesis, just detection.

---

## 7. What would make this fail

Stated plainly, because a design doc without failure modes is marketing.

- **Beef already does enough of it.** The closest competitor and the one that could invalidate the novelty claim outright. **Benchmark it before writing W1** — add a field mid-struct to a live Beef object and see what happens. If it handles it, the thesis needs narrowing to the on-disk half (R6), which is still a real gap.
- **Type-erased storage costs too much.** An indirection through `LayoutDesc` on hot iteration paths could cost real performance. Mitigation: generated typed views over columns, so authored inner loops still see a plain `Position*`. Needs measuring, not assuming.
- **Nobody wants it.** Possible. Most developers restart the game and shrug. The counter-argument is that they restart because they've never had the alternative — which is exactly what people said about hot-reloading code before Live++.
- **It only pays off at scale we don't have.** Migration matters when you have a lot of live state and a lot of saved levels. In a small project, restarting is genuinely cheaper. This feature earns its keep on a big world — which EDEN, with a filesystem-shaped world, actually is.
- **Transpiling to C++ caps it.** Layout control through a C++ backend means fighting the C++ ABI, `alignas`, and padding rules. Workable, but if the layout engine gets ambitious this is where the C++ backend stops being free. Worth knowing; not worth pre-solving.

---

## 8. Summary

HEIDIC as currently presented would not get a second look, because what's visible is the syntax and the syntax is its weakest part.

The migration skeleton is real — parsing, metadata, versioning, detection, codegen, and a working sparse-set ECS. What's missing is precisely the part that makes the thesis true: storage that outlives a recompile, layout history rather than layout strings, and a compiler that refuses to build a change it can't migrate.

That's maybe three focused waves of work, most of it in the runtime rather than the compiler. What comes out the other side is a defensible sentence:

**The language where you change the data model of a running world — and your old levels still open.**

Nobody has that. It's worth building.
