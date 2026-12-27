# Pokémon Eclipse — build pipeline

Part 004/200: engine build and early map detail.

This repository contains the automation and small source modifications. CI checks out the public `rh-hideout/pokeemerald-expansion` engine at the pinned `expansion/1.18.0` tag, applies the changes, and builds `Pokemon-Eclipse-Part004.gba`.

The ROM build is uploaded as a GitHub Actions artifact. No original copyrighted ROM upload is required.

The initial map modifications are **not** the final Asteria world: Willowmere is currently implemented through the Littleroot Town layout and Willow Forest through the Route 101 layout. Full map, story and visual replacement remain future work.

To download: open Actions → Compile Pokemon Eclipse Part004 → successful run → Artifacts → Pokemon-Eclipse-Part004.