# Astroscraper tutorial script

What the tutorial shows on screen and what Vesper says, step by step, taken from the game's code. 34 steps in four parts.

## How the tutorial is run

- Each step shows one instruction in the panel and Vesper speaks one line as it opens.
- A step either waits for the Next button or moves on by itself the moment you do the thing it asks. Every step that moves on by itself also has a Skip button.
- Vesper only speaks her tutorial lines. Her normal battle lines (waves, saboteurs, yield, seams and so on) are muted except on the four steps where the fight is the lesson: Hold the line, Bank or overdrill, Drain it and Guard your lines. Win and lose lines always play.
- The first drill is held to the script from locking on until Hold the line. See step 8.
- The map is fixed, with no nests, no hive veins and no wandering enemies beyond each vein's guards. Veins do not ripen or collapse, except the one the collapse lesson spawns.

## Part 1: The basics

### 1. Welcome to Astroscraper

**On screen:** You command the **Rig** — a mobile mining laser — and its crew. The goal of every run: drill crystal veins across the zone, growing stronger with each one, until you can crack the hidden contract vein near the Black Flame at the map's heart. This tutorial walks you through your first vein.

**Vesper says:** "Hello, Commander. I'm Vesper. I run the Rig. Let's drill your first vein together."

**Moves on when:** Next button

### 2. Look around

**On screen:** Pan the camera with `WASD` or the arrow keys (or middle-mouse drag), and scroll to zoom. On a trackpad, hold `Alt` and drag or two-finger scroll to pan. Press `H` any time to snap back to the Rig.

**Vesper says:** "Pan with W, A, S, D, and scroll to zoom. H brings you home."

**Moves on when:** the camera is panned or zoomed

### 3. Select your Troopers

**On screen:** The blue riflemen are your **Troopers** — your fighters and scouts. Drag a box around them to select them, or press `Ctrl`+`A` to select every unit at once.

**Vesper says:** "Those blue riflemen are your Troopers. Drag a box around them."

**Moves on when:** any unit is selected

### 4. Scout the vein

**On screen:** The ground is cracked all over, and veins send pulses of energy out through the cracks — follow the light back to its source to find one. There's one to the **[direction]** (highlighted). **Right-click inside it** to send your Troopers in — they'll fight off the creatures guarding it and find the exact spot to drill.

**Vesper says:** "See the pulses running through the cracks? Follow them upstream to the vein."

**Moves on when:** a unit finds the vein's mining point

**Scripted here:** The vein's guards are waiting at it from the start. They only fight once your units go in.

### 5. Dat Crystal

**On screen:** Found it! **Dat Crystal** (◆, top left) drops from enemies and from destroyed nests — the Rig or any unit scoops it up just by passing over it. Your little teal **repair drones** spend Dat to patch up whatever gets damaged near the Rig.

**Vesper says:** "Found it. Dat Crystal is what we spend. Scoop it up as you go."

**Moves on when:** Next button

## Part 2: Drilling a vein

### 6. Survey it with a Stabilizer

**On screen:** Before you commit, read the vein. Press `E` and click one of the **glowing hotspots** drifting inside it to fire a **Stabilizer** — lead it, the hotspots move, and the aiming ring shows how far it reaches. The first Stabilizer you pin on a vein **surveys** it: a panel shows its tier and how long until it ripens or collapses.

**Vesper says:** "Press E, and fire a Stabilizer into a glowing hotspot. Lead it. They drift."

**Moves on when:** the first Stabilizer is pinned on the vein

### 7. Move the Rig

**On screen:** Now bring the Rig over. Click the Rig (or press `Z`) to select it, then **right-click the glowing mining point** inside the vein. It folds its legs up, floats over slowly, and sets down again when it arrives.

**Vesper says:** "Select me, then right-click the mining point. I'm not fast, but I get there."

**Moves on when:** the Rig is on the mining point

### 8. Start drilling

**On screen:** The Rig is in position. Press `F` (or the **Begin Drilling** button under the Rig) to lock on. A needle sweeps the drill meter — press `F` again to stop it on a good band. The meter zooms in on where you hit, and the drill starts. Take your time here: in a real run the bands shrink while you wait and a strike on red ruptures the vein, but not in this lesson.

**Vesper says:** "In position. Press F to lock on, then F again to stop the needle on a good band."

**Moves on when:** the Rig locks on

**Scripted here:** From here to step 22 the drill is held: no waves, saboteurs or Quakers; the needle does not sway; a strike on red asks you to try again; the bands do not shrink; extraction stops at 12%.

### 9. Tactical pause

**On screen:** Drilling draws the enemy, but nothing will attack until you've dug in: this lesson holds the waves back. Press `Space` to **pause** the action. While it's paused you can still select units, give orders and call in builds — they all go ahead when you press `Space` again. Use it any time you need a moment to plan. Pause now.

**Vesper says:** "A wave's on its way. Space pauses the action, and you can still give orders."

**Moves on when:** the game is paused once

### 10. Build a Turret

**On screen:** Dig in — you can do all of this while paused. Open the **Build** menu (`B`) and pick **Turret** — or just press `T` — then click inside the Rig's ring to launch a **Turret**. The Rig's fabricators hold a small free stock of each thing it can make; once a stock runs out, each one costs Dat Crystal.

**Vesper says:** "Press T, and drop a Turret inside my ring."

**Moves on when:** a Turret is launched

### 11. Lay a wall

**On screen:** **Walls** stop enemies (your own units walk straight through). Press `Q`, then **click and drag** inside the Rig's ring to draw a wall across the way the enemy will come — the price shows by your cursor. Its two end posts fly out from the Rig and slats rise between them.

**Vesper says:** "Q for walls. Click and drag across their approach."

**Moves on when:** one wall exists

### 12. Chain it

**On screen:** **Click the end** of your wall, then click again where the next stretch should run to — it joins straight on, no need to hold the button. A wall can start from a Turret too, and a Turret placed near a wall's end snaps onto it. When you're done, **right-click** (or `Esc`) to leave wall mode.

**Vesper says:** "Click the end of the wall to keep it going."

**Moves on when:** two walls exist

### 13. Formations

**On screen:** Now your units. Select some (`Ctrl`+`A` for all of them) and **right-click and drag**: the drag is their front line. They spread out along it facing square to it — the longer the drag, the wider apart. In a mixed group, **Paladins** take the front rank and lock their shields into one band of light, with Troopers behind.

**Vesper says:** "Right-drag with units selected to set a front line."

**Moves on when:** a formation is dragged

### 14. Man the wall

**On screen:** Unpause (`Space`) so your walls finish rising. Then select some Troopers and **right-click a wall**: they line up behind it in one rank, taking 25% less damage and shooting 15% further. Hover a wall with units selected to see how many it holds.

**Vesper says:** "Unpause, then right-click a wall with Troopers selected. They'll take cover behind it."

**Moves on when:** a unit is manning a wall

### 15. Hold position

**On screen:** Press `X` with units selected to put them on **Hold**: they plant where they stand and won't chase. Held units standing side by side fire up to 30% faster — and they stay on Hold when you move them somewhere new.

**Vesper says:** "X puts units on Hold. Side by side, they fire faster."

**Moves on when:** a unit is on Hold

### 16. Pin all three

**On screen:** Now pin the vein's **other two hotspots** with Stabilizers (`E`). Pinned Stabilizers hold the drill needle steady — and with all three in, they form a triangle and the **steering pad** in the drill console lights up. (Missed and out of stock? Right-click the Stabilizer button to buy another for Dat.)

**Vesper says:** "Pin the other two hotspots. Three Stabilizers make a steering triangle."

**Moves on when:** three Stabilizers are pinned

### 17. Steer the needle

**On screen:** Drag the gold **weight** on the steering pad. Push it **east** and the needle drifts right along the strip; **west**, left — use it to hold the needle on the best band. The wider the Stabilizers' triangle, the further you can push. It takes a couple of seconds to bite, so steer early.

**Vesper says:** "Drag the gold weight on the pad to steer the needle."

**Moves on when:** a Stabilizer is strained by steering

### 18. The price of steering

**On screen:** Leaning on the weight **loads** the Stabilizers you lean toward — watch its card in the console turn LOADED, then STRAINED, and see the **rings of light** running in to it on the map. That's where the enemy goes: part of every wave and the saboteurs head straight for the Stabilizer you lean on hardest. Lose it and the needle jerks the other way. Cover it, and don't lean harder than you need.

**Vesper says:** "Careful. Leaning loads those Stabilizers, and the enemy notices."

**Moves on when:** Next button

### 19. Watch the yield

**On screen:** The tier you're being paid sits **over the Rig** while it drills, so you can keep fighting and still see it. If the needle wanders onto a lower band it turns **amber** — like **▼ RARE → COMMON** — with a double beep and an amber glow round the console. The pay follows where the needle has spent the last few seconds, so a quick brush costs nothing; steer it back before it settles there.

**Vesper says:** "Your pay grade floats over me while we drill. If it turns amber, steer back before it settles."

**Moves on when:** Next button

### 20. Call in support

**On screen:** Call-downs are one-shot strikes from orbit. Press `C` (or the **Call-down** button), pick one, and click where it should land: anywhere near the Rig or a live Relay, or **anywhere a unit or a Probe can see**. You've been given a free **Orbital Lance** and **Stasis Field**, and a small raid is walking in now — drop one on it. (In a run you start with two charges each of the two call-downs in your **Loadout**, picked on the main menu; once they're used, a call costs Dat.)

**Vesper says:** "I've got two call-downs for you. Press C, pick one, and drop it on the next wave."

**Moves on when:** a call-down is used

**Scripted here:** Gives one Orbital Lance and one Stasis Field, and sends in a small raid (six Echoes) from one side.

### 21. Tap the seam

**On screen:** Partway through the drill a thin cyan **seam** opens on the meter, off to one side, and an arrow on the steering pad points to it. Steer the needle into it and keep it there **8 seconds** in all before it closes, and the vein pays a **second reward**. A **red sliver** opens inside the seam and widens the longer it's open, and it's red like any other — so get in early and steer round it. Getting there means leaning hard — the Stabilizers you lean on strain and draw the enemy — and the needle leaves your band while it's out there, so bring it back afterwards.

**Vesper says:** "See that cyan seam? Steer into it and hold for four seconds, but keep off the red sliver inside it. Then come back to your band."

**Moves on when:** the seam is tapped or closes

**Scripted here:** The seam opens now and stays open for at least 75 seconds. Extraction may run on to 55%.

### 22. Hold the line

**On screen:** That's everything. From here the drill runs for real and the waves come on their own. Waves pour out of the nests around the vein. A **rumble and red markers** at the screen edge warn you where the next one is coming from, and every few waves a **great wave** comes. Each wave brings a swarm of small swarmers that pile up against your walls. **Right-click an enemy** to focus your units on it. Deploy more Troopers, or **Marksmen** for long-range shots that pierce a line of enemies (both cost Dat). If the needle slips into the red an alarm sounds: steer it back out within a few seconds or the vein ruptures. Hold out until the vein is drained.

**Vesper says:** "Now hold the line until the vein runs dry."

**Moves on when:** the vein is drained (or the overdrill offer comes up)

**Scripted here:** The script lets go: the first real wave is 10 seconds out with its warning, and saboteurs, Quakers, needle sway and ruptures are back on. Vesper's normal battle lines are allowed again.

### 23. Bank or overdrill

**On screen:** The vein is tapped out. Press `F` to **bank** it, or `O` to **overdrill**: for 20 seconds red closes in from both ends of the meter, the needle bucks harder and a wave comes straight away. Hold the needle clear and the vein pays **another reward**; let it rupture and you lose everything it would have paid. Do nothing and it banks itself after a few seconds.

**Vesper says:** "Vein's tapped. F banks it. O overdrills, if you're feeling brave."

**Moves on when:** the vein is banked or the overdrill ends

**Scripted here:** Vesper's normal battle lines are allowed.

### 24. Pick a reward

**On screen:** Vein drained! Every drained vein lets you pick one upgrade card for the rest of the run — or sell it for Dat. Choose one now. If you tapped the seam or held an overdrill, a **Bonus Reward** pick follows. Don't like the cards? **Reroll** them for Dat — it costs more each time.

**Vesper says:** "Vein drained. Pick an upgrade, or sell it for Dat. Rerolls cost more each time."

**Moves on when:** every reward is picked

## Part 3: Veins over time

### 25. A vein about to collapse

**On screen:** Veins ripen, peak, then go **unstable and collapse** — and the best tier is the shortest window. One just went unstable to the **[direction]** (highlighted). Get within range and fire a Stabilizer at one of its hotspots **now**: every Stabilizer pinned holds a vein together 10 seconds longer, and its survey shows the countdown. (Your Stabilizer stock has been topped up for this.)

**Vesper says:** "That vein is going unstable. Get in range and pin a hotspot. Quickly."

**Moves on when:** a Stabilizer is pinned on the unstable vein

**Scripted here:** Tops up the Stabilizer stock and spawns a vein that is already unstable, with 45 seconds plus the travel time on its clock. If it collapses first, another takes its place.

### 26. Mine it in time

**On screen:** Bought some time! Now bring the Rig onto its mining point and lock on (`F`) before the countdown runs out — locking on freezes its ripening, so it can't collapse under you. Pin more Stabilizers if you need longer.

**Vesper says:** "Bought us time. Get me onto the mining point and lock on."

**Moves on when:** the Rig locks on to that vein

### 27. Drain it

**On screen:** Locked on — that vein's safe now. Drain it as before; you'll pick another reward at the end.

**Vesper says:** "Locked on. It can't collapse under us now."

**Moves on when:** that vein is drained (or lost)

**Scripted here:** A normal drill on normal rules: waves, saboteurs and Quakers come on their own clocks. Vesper's normal battle lines are allowed.

## Part 4: The deep zone

### 28. Into the Dense Field

**On screen:** We've moved the Rig to the edge of the **Dense Field** — the rift-choked ring closer to the Black Flame. Two things change out here. The violet **rift** is everywhere: Troopers can wade through it (slowly), but the Rig can only walk the grey corridors. And the Rim's free wireless link is gone — **every unit needs a cable** back to the Rig.

**Vesper says:** "Welcome to the Dense Field. Rift everywhere. I can't walk on it, but the Troopers can wade."

**Moves on when:** Next button

**Scripted here:** Moves the Rig and Troopers to a corridor in the Dense Field, clears enemies within 1,400, places a wreck about 780 out, and tops up Relays.

### 29. Every unit runs a cable

**On screen:** Select your Troopers (drag a box round them, or `Ctrl`+`A` for every unit) and **right-click the marked spot** out in the rift. Watch the line they trail behind them — that's their cable, paid out from the Rig as they go.

**Vesper says:** "Send the Troopers to the marker, and watch their cables pay out."

**Moves on when:** a unit has paid out more than 150 of cable

### 30. The end of the line

**On screen:** There's a **wreck** worth salvaging further out (marked). Send the Troopers on to it. A cable only reaches **400** — when it runs out they stop dead and can't go further.

**Vesper says:** "Cables only reach so far. Push on toward the wreck, and you'll see."

**Moves on when:** a unit's cable runs out (or the wreck is salvaged)

### 31. Relays carry the line

**On screen:** A **Relay** is a new anchor out in the field. Press `R` and launch one **toward the wreck, near the edge of the Rig's ring**. It runs its own cable back to the Rig, and every unit re-runs its cable from whichever anchor is nearest — so your Troopers can push on from there.

**Vesper says:** "Press R, and launch a Relay toward the wreck. It carries the line further."

**Moves on when:** a linked Relay stands away from the Rig

### 32. Chain them out

**On screen:** Still short? A Relay has a **launch ring** of its own, so you can lob the next one from it — Relays link to each other up to 400 apart, as long as the chain leads back to the Rig. String another out toward the wreck, then send your Troopers onto it to **salvage** it.

**Vesper says:** "Chain another Relay out, then send them on to the wreck."

**Moves on when:** the wreck is salvaged

### 33. Guard your lines

**On screen:** Enemies can't cut your cables, but they can **destroy a Relay**, and every unit hanging from it loses its line (so does one that walks too far out). A unit whose cable is lost keeps fighting, but its **Sanity** (the violet bar) drains, and at zero it turns on you; bring it back near the Rig or a live Relay and it reconnects. A Relay that's destroyed goes dark, and so does any Turret it was powering. Raiders are heading your way now — **fight them off**.

**Vesper says:** "Raiders incoming. Lose a Relay and the units on it lose their nerve. Protect it."

**Moves on when:** the four raiders are dead (or 60 seconds pass)

**Scripted here:** Sends four raiders across the Relay line. Vesper's normal battle lines are allowed.

### 34. That's the loop

**On screen:** Scout a vein, drill it, defend it, take an upgrade, push deeper. Veins nearer the Black Flame pay far more but are guarded far harder. Drain three and the hidden **contract vein** reveals itself — drain that to win the run. Crystal you bring home buys permanent upgrades between runs.

**Vesper says:** "Scout, drill, defend, upgrade, push deeper. You're ready, Commander."

**Moves on when:** Finish tutorial / Keep playing buttons
## Where the voice and the text disagree

Vesper's lines are recorded clips, so these need a new recording to fix. The on-screen text is right in each case.

- **21. Tap the seam:** Vesper says "hold for four seconds". The game and the text say 8 seconds.
- **9. Tactical pause:** Vesper says "A wave's on its way". The text now says the lesson holds the waves back until you've dug in. Her line still makes sense, but it promises a wave that doesn't come until step 22.
- **20. Call in support:** Vesper says "drop it on the next wave". The text now says a small raid is walking in. Close enough, but "this raid" would match better.

## Changed in this pass

- Steps 8 to 21 used to run on the game's own clocks: the first wave came 17 seconds after locking on, saboteurs and Quakers followed, the needle swayed and could rupture the vein, the seam opened by itself, and the vein could finish draining before the lessons did. All of that is now held until step 22.
- Step 8 text: added that the bands don't shrink and a red strike doesn't rupture in the lesson.
- Step 9 text: the first sentence used to read "The first wave is on its way."
- Step 20: sends in a small raid to use the call-down on. The text used to say "try one on the next wave."
- Step 21: the seam opens when the step does.
- Step 22 text: added an opening sentence saying the drill now runs for real.
- Step 25: the collapsing vein has 45 seconds plus travel time on its clock. It was 22.
- Vesper's battle lines are muted outside steps 22, 23, 27 and 33.

## Still not scripted

- **Step 27, Drain it:** a normal drill, with waves, saboteurs and Quakers on their own clocks.
- **Unit voices:** your units still speak when ordered or hurt. Only Vesper is limited to the script.
- **Step 4, Scout the vein:** the fight with the vein's guards plays out however it goes.
