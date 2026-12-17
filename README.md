# Valoyobiki (NeoForge 1.21.1 + Create 6.0.x)

Adds one item, **Valoyobiki / Валоёбики** - side cutters with a silver head and red rubber grips (tan worn upper
grip, as in the reference video). In every display context (inventory, hands, dropped, item frame, head slot)
it is drawn as a real 3D model: the head and one handle stay put while the other handle orbits the pivot screw
continuously (one turn per 2.4 s).

## Versions
| Component   | Version |
|-------------|---------|
| Minecraft   | 1.21.1 |
| NeoForge    | 21.1.219 or newer 21.1.x |
| Create      | 6.0.10 (any 6.0.x) |
| Java        | 21 |
| JEI / EMI   | optional; Create's own recipe categories (Sequenced Assembly, Pressing, Deploying) show the whole chain |

> Why not 1.21.11: the Create team has skipped Minecraft 1.21.2-1.21.11 (see wiki.createmod.net/users/development-status),
> so there is no Create to build against there.

## Build
```
./gradlew build          # jar: build/libs/valoyobiki-1.0.0.jar
./gradlew runClient      # test instance (Create + JEI are pulled in automatically)
```
Needs internet access to maven.neoforged.net, maven.createmod.net, maven.ithundxr.dev, maven.blamejared.com and services.gradle.org.

## Install
Put `valoyobiki-1.0.0.jar` and Create 6.0.x (plus its required Ponder / Flywheel / Registrate, all bundled in the normal Create jar) into `mods/` on NeoForge 1.21.1.

## Production line (all real Create recipes)
1. Iron ingot -> Mechanical Press -> Iron Sheet (existing Create recipe).
2. Put an Iron Sheet on a Depot / belt and run **Sequenced Assembly** `valoyobiki:sequenced_assembly/valoyobiki`, 2 loops of:
   Deployer: iron sheet -> Press -> Deployer: slime ball (rubber) -> Deployer: red dye -> Deployer: iron nugget (pivot rivet) -> Press.
3. The finished Valoyobiki leaves the belt; funnels/chutes/tunnels move it into chests like any other item.
Total per item: 3 iron sheets, 2 slime balls, 2 red dye, 2 iron nuggets.
Fallback crafting table recipe (more expensive on purpose): `III / SIS / R R` (I iron ingot, S slime ball, R red dye).

`valoyobiki:incomplete_valoyobiki` is the hidden transitional item Create requires for any sequenced assembly.
It is not craftable and not in the creative menu.

## Tuning the look
`tools/generate_assets.py` regenerates the textures and the three part models. Hand/inventory/ground transforms are in
`assets/valoyobiki/models/item/valoyobiki.json` (reload with F3+T). Speed: `PERIOD_MS` in `ValoyobikiRenderer`.
