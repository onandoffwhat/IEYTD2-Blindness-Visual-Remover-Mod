# IEYTD2 Blindness Visual Remover Mod

Okay, basically, this mod allows you to walk around without getting blinded in I Expect You to Die 2. Very simple, it disables objects that end with _BlindVolumes and the object PlayerBlindnessVisual.

This only is for the PCVR version of IEYTD2 (works both for Steam and Meta Horizon)
## Installation

Head on over to the [MelonLoader releases page](https://github.com/LavaGang/MelonLoader/releases/latest) and download the installer for your OS.

Search for and select I Expect You to Die 2 from the list. If it doesn't come up, it's probably because you have the Meta Horizon Link version, in which case, add the game manually and try the path `C:\Program Files\Meta Horizon\Software\Software\schell-games-phoenix` 

On the next page, make sure the MelonLoader version is set to 0.5.7 otherwise it **will not work**. If it is not, change it with the dropdown.

Now, install MelonLoader. Once that is complete, you need to generate the files for the mod to work. This is super easy, just launch the game. Once you get past the MelonLoader loading screen, close the game.

Grab this mod's DLL file from the [releases page](https://github.com/onandoffwhat/IEYTD2-Blindness-Visual-Remover-Mod/releases/tag/latest)

Open the game's folder (Steam: right click on the game then Manage → Browse Local Files, for Meta Horizon Link see the path above) and place this mod's DLL file in the Mods folder.

Start the game and that's it!

**Having problems? Open an Issue and I'll try to help you!**

## Uninstalling

Run the MelonLoader installer .exe file again, choose I Expect You to Die 2, click Uninstall.

## Compilation
This is for advanced users only. If your looking to just use this mod, see above.

- Install MelonLoader and launch the game once
- Clone the repository
- Run `build.py --game-dir` add the game directory after game-dir

Your files are now in the dist folder
