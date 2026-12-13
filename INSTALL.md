# Kerosene Optimized

**v0.11.1-alpha+nve.3 · Experimental · Windows x64**

Modified by TRYINGTHINGSYO from [ACDevkit and the Kerosene contributors](https://github.com/ACDevkit/Kerosene) at `9bdbe08`.

An offline story-mode menu for GTA VI, Xbox Series build **1.0.2.1**. Keep your seat during a motorcycle or bicycle crash while retaining normal dismounts. The toggle is off by default.

Download the [Windows update](https://github.com/TRYINGTHINGSYO/Kerosene-Optimized/releases/tag/v0.11.1-alpha%2Bnve.3) and SHA256SUMS.txt. With PowerShell, compare `Get-FileHash .\Kerosene-Optimized-v0.11.1-alpha+nve.3-windows-x64.zip -Algorithm SHA256` to the matching row. Stop on any mismatch. The binaries are unsigned.

Requires an existing compatible ViceHook setup and a supported loader. Use offline story mode only. The package contains the plugin and matching Kerosene menu resources. It omits loaders, games and personal settings.

1. Close the game and loader. Back up `mods/Kerosene.asi` and the entire `mods/Kerosene` folder outside the game.
2. Extract the x64 ZIP to a new folder. Copy its `mods/Kerosene.asi` and merge the included `mods/Kerosene/` resources into that loader's mods directory. Keep existing settings.ini, saved lists, add-ons, loader files and ViceHook. Avoid third-party updaters that replace the customized plugin.
3. Launch offline. Check the version in Settings and use the configured menu key. Choose Player → Health & Abilities → No Vehicle Ejection. Turn it on only for the ride being tested.

**Rollback** Close the game. Move the updated plugin and resource folder aside and restore both backup items. If installing for the first time, remove only the newly added files. Never delete saves.
