# Basketball Life Sim (Early Years Only: Ages 4–12)

A modular, console-based basketball life simulation focused only on childhood development.

## Scope

This project intentionally includes **only**:
- A `Player` childhood model
- Random yearly childhood events (ages 4–12)
- Hidden trait progression
- Age-12 summary of projected development

This project intentionally excludes:
- High school systems
- Full season/team simulation
- Box scores or game engines
- UI frameworks

## What Changed

This repository was initialized with a complete early-life simulation implementation:

- Added `player.py`:
  - `Player` data model with visible fields (`name`, `age`, `enjoyment`)
  - Hidden attributes for genetics, physical development, skill bias, and personality traits
  - Methods for yearly passive growth, growth spurts, projected height range, playstyle, and personality summary

- Added `events.py`:
  - Modular event system with `Event` and `Choice` classes
  - Event builder (`build_events`) returning reusable event definitions
  - Random yearly event selection (`random_year_events`) with 1–3 events/year
  - Growth spurt trigger logic (`maybe_growth_spurt`)

- Added `main.py`:
  - Text-based loop from age 4 through age 12
  - User choice handling for each event
  - Application of hidden effects and yearly progression
  - Final age-12 summary output without exposing hidden numeric stats

## How to Run

```bash
python main.py
```

## Architecture

- `main.py`: Orchestrates gameplay loop and I/O
- `player.py`: Holds hidden state and derived summary methods
- `events.py`: Defines content (events/choices) and random event selection

This separation keeps the system easy to expand into later life stages.

---

## How to Add Features Safely (Without Breaking the Game)

### 1) Add a new event

Edit `events.py` and add a new `Event(...)` inside `build_events()`.

Each event should include:
- `title`
- `description`
- `choices` (2–4 `Choice(...)` entries)

Each `Choice.effect` should:
- Modify at least two hidden attributes (trade-off design)
- Optionally adjust enjoyment with `p.adjust_enjoyment(...)`
- Avoid revealing hidden internals to the player

**Safety checklist**
- Keep all effects within the existing hidden fields on `Player`
- Call helper `_skill(p, "<area>", value)` for skill bias changes
- Ensure no choice is strictly dominant; include at least one downside

### 2) Add a new hidden trait

1. Add field to `Player` in `player.py`
2. Clamp it in `Player.clamp_hidden()`
3. Update any summary logic that should consider it:
   - `personality_summary()`
   - `strengths_and_weaknesses()` in `main.py` (if relevant)
4. Update one or more events in `events.py` to affect it

**Safety checklist**
- Provide bounded ranges to avoid runaway values
- Integrate trait into at least one yearly or event pathway

### 3) Add more years or a later stage

- Keep early-stage loop contract stable (`main.py` currently loops 4–12)
- Create a separate module (example: `middle_school.py`) and hand off at age 13
- Do not overload `main.py` with all future systems; keep stage boundaries explicit

### 4) Adjust balancing

Use small increments (`±0.05` to `±0.35`) in event effects.

If outcomes feel too similar:
- Increase trade-off magnitude slightly
- Add more event variety
- Keep randomness moderate so player choice still matters

If outcomes feel too chaotic:
- Reduce modifier deltas
- Tighten clamps in `clamp_hidden()`
- Limit extreme event stacking

---

## How to Remove Features Safely

### Remove an event
- Delete that `Event(...)` from `build_events()` in `events.py`
- Confirm at least a few events remain so yearly random sampling still has content

### Remove a hidden trait
- Remove trait from `Player`
- Remove clamps and all event references to it
- Remove summary references (if present)

### Remove a skill bias category
- Update `SKILL_AREAS` and default `skill_bias` dictionary in `player.py`
- Remove or replace references in `events.py` and `main.py`
- Adjust playstyle/summary logic to avoid missing keys

**Important:** If you remove a field but miss one reference, runtime errors will occur. Use static checks after edits.

---

## Maintenance Checklist

After any change:

1. Run:
   ```bash
   python -m py_compile main.py player.py events.py
   ```
2. Run a quick simulation:
   ```bash
   python main.py
   ```
3. Verify:
   - Game still progresses from age 4 to 12
   - Hidden stats are never printed directly
   - Final summary prints all required sections

## Design Intent

The design emphasizes:

**simple childhood choices → hidden trait shifts → meaningful long-term differences**

Repeated runs should create noticeably different profiles through both random events and trade-off choices.
