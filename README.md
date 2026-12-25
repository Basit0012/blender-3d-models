# Blender 3D Models

3D models, simulations and animations I made while learning Blender. I use these skills to make and adjust props for my Unity games, such as [The Endless Hallway](https://github.com/Basit0012/Game/tree/feat/production-vertical-slice).

## Models

| | |
|---|---|
| ![Chess set](renders/chess-set.png)<br>**Chess set** · [file](models/chess-set.blend) | ![Rubik's cubes](renders/rubiks-cubes.png)<br>**Rubik's cubes** · [file](models/rubiks-cubes.blend) |
| ![Perfume bottle](renders/perfume-bottle.png)<br>**Perfume bottle** · [file](models/perfume-bottle.blend) | ![Table and chairs](renders/table-and-chairs.png)<br>**Table and chairs** · [file](models/table-and-chairs.blend) |
| ![Grenade](renders/grenade.png)<br>**Grenade** · [file](models/grenade.blend) | ![House](renders/house.png)<br>**House** · [file](models/house.blend) |
| ![Bowl and ball](renders/bowl-and-ball.png)<br>**Bowl and ball** · [file](models/bowl-and-ball.blend) | ![Choco chip cookie](renders/choco-chip-cookie.png)<br>**Choco chip cookie** · [file](models/choco-chip-cookie.blend) |
| ![Ball on steps](renders/ball-on-steps.png)<br>**Ball on steps** (animated) · [file](models/ball-on-steps.blend) | |

The first pictures of the chess set, perfume bottle, grenade, and table and chairs used studio lighting and a camera set up with help from an AI assistant.

**Second versions.** I later upgraded these models with an AI assistant, keeping my designs. The files as I first made them are in [first-versions](first-versions).

- **Chess set:** my pieces, smoothed and turned in ebony and boxwood, on a new walnut board with a brass line.
- **Perfume bottle:** real glass in my faceted shape, with perfume inside, a gold cap and a new FOG label.
- **Grenade:** the round body is cut into blocks, with worn olive paint, a bent safety lever, a pin and a brass ring.
- **House:** same walls, roof, door and chimney, now a timber-framed cottage at dusk with single shingles, lit windows and a garden.
- **Bowl and ball:** the squares became stitched cloth panels, and the bowl is glazed pottery in the same blue and yellow.
- **Choco chip cookie:** cracked dough, chocolate chunks, crumbs, a glazed blue plate and a glass of milk.

The Rubik's cubes are my model; their stickers were repainted with help from an AI assistant, so every cube has nine of each colour.

The table and chairs were rebuilt with an AI assistant: walnut table, upholstered chairs, plates, cutlery and tulips. My original is in [first-versions](first-versions).

Ball on steps was built with an AI assistant for my portfolio, as a new take on [falling-ball-physics](practice/falling-ball-physics.blend). Its movement is saved as keyframes, so it plays without baking.

## Simulation and animation practice

These are the exercises I learned each technique with. I later upgraded the practice scenes the same way as the models, with an AI assistant: the technique in each file is the one I practised, the materials, light and surroundings are new. My originals are in [first-versions](first-versions).

| File | Technique |
|---|---|
| ![Ocean](renders/ocean-waves.webp)<br>**Ocean** · [file](practice/ocean-waves.blend) · [still](renders/ocean-waves.png) | Ocean and Shrinkwrap modifiers. A rough sea at sunrise with a lifebuoy riding it. The sea fades into itself one loop earlier, so the clip repeats without a cut |
| ![Curtain](renders/cloth-curtain.webp)<br>**Curtain** · [file](practice/cloth-curtain.blend) · [still](renders/cloth-curtain.png) | Cloth simulation with wind. Same cloth and wind, now a linen curtain at a sunny window |
| ![Soft ball](renders/falling-ball-physics.webp)<br>**Soft ball** · [file](practice/falling-ball-physics.blend) · [still](renders/falling-ball-physics.png) | Soft body and collision. My jelly ball squeezes past the same four blocks, now in a studio with better light |
| ![Ball in a pool](renders/dynamic-paint.webp)<br>**Ball in a pool** · [file](practice/dynamic-paint.blend) · [still](renders/dynamic-paint.png) | Dynamic Paint and soft body. The surface I made ripple is now water in a tiled pool |
| ![Honey](renders/liquid-simulation.webp)<br>**Honey** · [file](practice/liquid-simulation.blend) · [still](renders/liquid-simulation.png) | Fluid simulation with an effector. Thick honey poured into a stone box, on the setup I practised |
| ![Water into a mug](renders/water-into-mug.webp)<br>**Water into a mug** · [file](practice/water-into-mug.blend) · [still](renders/water-into-mug.png) | Fluid simulation and collision. The same pour and collision, now into a glass mug on a wooden table |
| ![Campfire](renders/fire-simulation.webp)<br>**Campfire** · [file](practice/fire-simulation.blend) · [still](renders/fire-simulation.png) | Fluid domain and flow. The first file held a liquid that never caught fire. This one burns: fire, logs, stones and embers |
| ![Conveyor belt](renders/conveyor-animation.webp)<br>**Conveyor belt** · [file](practice/conveyor-animation.blend) · [still](renders/conveyor-animation.png) | Array and Curve modifiers, keyframes. The belt still runs on my curve; it now has ribs, a steel frame, and parcels that drop on, ride across and tip into a crate |
| ![Orbits](renders/orbit-animation.webp)<br>**Orbits** · [file](practice/orbit-animation.blend) · [still](renders/orbit-animation.png) | Keyframe animation. Planets with their own surfaces, rings and a sun, on the orbits I animated |
| ![Coloured cubes](renders/array-modifier-cube.webp)<br>**Coloured cubes** · [file](practice/array-modifier-cube.blend) · [still](renders/array-modifier-cube.png) | Array modifier. The same array of cubes, now rounded and lacquered on a dark reflecting floor |
| ![Autumn road](renders/road-with-trees.webp)<br>**Autumn road** · [file](practice/road-with-trees.blend) · [still](renders/road-with-trees.png) | Scene layout. The same road and trees at sunrise, with mist, a worn road and falling leaves |

## Animation

[Watch my Blender animation on YouTube](https://www.youtube.com/watch?v=4lvplNIqsPE)

A night street scene that I assembled, lit and animated. It includes some downloaded models.

![The burnt car, with smoke rising from it](renders/burnt-car.webp)

**The burnt car.** Another version of the same street, made with an AI assistant. The paint is burnt down to rust, embers glow inside, and the smoke climbs out of the cabin. The .blend file isn't here: it is 579 MB, and the car and street models are downloaded, so they aren't mine to share. The part that burns the car is: [burn_a_car.py](scripts/burn_a_car.py) works on any car.

    blender -b street.blend -P scripts/burn_a_car.py -- --car "Car body" --frames 120

## Known limits and next steps

- [ ] These are learning pieces, not game-ready assets yet.
- [ ] Add UV maps and baked textures: the materials are made in Blender's shader nodes, so they don't export to other programs yet.
- [ ] Make low-poly versions and export them as FBX for Unity.
- [ ] Simulation caches are not included, so bake each simulation again before playing it.

## Open the files

Use Blender 5.0 or later.

## My games

- [The Endless Hallway](https://github.com/Basit0012/Game/tree/feat/production-vertical-slice): first-person horror in Unity
- [Magma Ridge](https://github.com/Basit0012/Magma-Ridge-Off-Road-Simulator): off-road driving in Unity
- [Relic Dash](https://github.com/Basit0012/Game-Navmesh): third-person collect-and-evade in Unity

## Contact

I'm open to Unity internships and junior roles: [LinkedIn](https://www.linkedin.com/in/md-abdul-basit18/) · [basitworks144@gmail.com](mailto:basitworks144@gmail.com)
