# Personic Mods

Two fan add-ons for **SRB2 Persona 1.3.6**. Use the standalone Persona game. Regular SRB2 lacks the required battle system.

- **MilkyPersona** adds Milky, an Ice mage with Thanatos, Cleave, Snack Break, Concentrate and Debilitate.
- **ExtraMusicEverywhere** expands the music rotation menu and lets you use your own local music. No songs or game files are included.

## Windows

1. Extract SRB2 Persona to a writable folder such as `C:\Games\SRB2Persona`. Run it once and quit.
2. Download this repository using **Code → Download ZIP**. Extract the folder containing `Play.cmd` directly inside the game directory. The game executable and `SRB2P-main.pk3` should be one level above `Play.cmd`.
3. Install Python 3.10 or newer. For custom music, install FFmpeg with libvorbis support on PATH. One option in PowerShell is to run the following commands and reopen the terminal.

   ```powershell
   winget install -e --id Python.Python.3.12
   winget install -e --id Gyan.FFmpeg
   ```

4. Double-click **Play.cmd**. If detection fails, drag the game executable onto Play.cmd. Use this launcher each time to load both mods. Avoid also enabling duplicate copies in Addons.
5. Put your songs directly in the new **music** folder beside Play.cmd. Relaunch and assign them in **Custom Battle Music**. Select Milky in Quick Play.

The launcher writes the controller into the game's addons directory and stores generated music and track data in `luafiles/client`. Use a portable game installation whose data directory is the game folder. The initial conversion can take a while. Keep your songs when updating the mod folder.

## Manual install

For Milky alone, copy MilkyPersona.wad into the game's addons folder and load it through Addons. No Python required. ExtraMusicEverywhere.wad alone adds the menu changes. The launcher builds the additional local audio pack.

## Linux (Flatpak)

Run SRB2 Persona once. For a fresh installation, run these commands from the extracted folder with Python 3 and FFmpeg installed.

```sh
mkdir -p ~/.var/app/org.srb2.SRB2Persona/.srb2/addons
cp MilkyPersona.wad ~/.var/app/org.srb2.SRB2Persona/.srb2/addons/
python3 ExtraMusicEverywhere.py --install
```

Start **Personic** from the application menu. This installs a user desktop entry and uses `~/.var/app/org.srb2.SRB2Persona/.srb2/music`. The installer migrates the legacy ExtraMusicEverywhere music folder if present.

## Status

Milky was battle-tested on Linux. The Windows launcher needs testing on a Windows installation. Unofficial fan project. Thanatos is from Persona 3 by Atlus. All third-party characters and marks belong to their respective owners.
