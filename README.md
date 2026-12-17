# Personic Mods

[**Download both mods (.zip)**](https://github.com/arielyte/Personic-Mods/archive/refs/heads/main.zip) · [Windows](#windows) · [Linux](#linux-flatpak) · [Custom music](#add-your-own-music-optional) · [Milky only](#milky-only)

- **MilkyPersona** adds Milky, an Ice mage with Thanatos, Cleave, Snack Break, Concentrate and Debilitate.
- **ExtraMusicEverywhere** lets you mix in-game tracks and your own songs in separate playlists for Tartarus, battles and more.

You need the standalone **SRB2 Persona 1.3.6** game. The mod download contains no game files or songs.

## Windows

1. **Get the game.** Download [SRB2Persona v1.3.6 (Windows)](https://toondo.itch.io/srb2-persona-demo). Right-click the ZIP and choose **Extract All**. Run the game once, then close it. Skip this step if you already play SRB2 Persona.
2. **Get both mods.** [Download Personic-Mods-main.zip](https://github.com/arielyte/Personic-Mods/archive/refs/heads/main.zip) and choose **Extract All**.
3. **Move the folder.** Find the folder that contains `Play.cmd`. Move that whole folder into the game folder, next to `SRB2P-main.pk3`.
4. **Install Python** if you don't already have Python 3.10 or newer. Open **PowerShell**, paste this command and press **Enter**.

   ```powershell
   winget install -e --id Python.Python.3.12
   ```

5. **Double-click `Play.cmd`** inside the mod folder. Use it every time you play. It loads both mods automatically, so skip the Addons menu.

**Check the install.** Look for **Milky** in **Quickplay** and **ExtraMusicEverywhere** under **Settings → Sound Options**.

<details>
<summary>Play.cmd won't start the game?</summary>

- **Check the folder depth.** If the game file is `C:\Games\SRB2Persona\SRB2P-main.pk3`, the launcher should be `C:\Games\SRB2Persona\Personic-Mods-main\Play.cmd`. If you see two nested `Personic-Mods-main` folders, move the inner one up a level.
- **Game executable not found?** Drag the game's `.exe` file onto `Play.cmd`.
- **Stuck converting music?** The first launch can take a while. If conversion fails, move the song named in the error out of the music folder and try again.

</details>

## Linux (Flatpak)

1. Install [SRB2 Persona from Flathub](https://flathub.org/apps/org.srb2.SRB2Persona). Run it once, then close it. Make sure Python 3 is installed.
2. [Download both mods](https://github.com/arielyte/Personic-Mods/archive/refs/heads/main.zip) and extract the ZIP.
3. Open a terminal in the extracted folder containing `MilkyPersona.wad` and run these three commands.

   ```sh
   mkdir -p ~/.var/app/org.srb2.SRB2Persona/.srb2/addons
   cp MilkyPersona.wad ~/.var/app/org.srb2.SRB2Persona/.srb2/addons/
   python3 ExtraMusicEverywhere.py --install
   ```

4. Open **Personic** from your applications menu each time you play. Both mods load automatically.

## Add your own music (optional)

Skip this section if you only want in-game songs.

1. Install **FFmpeg** with Vorbis support. On Linux, use your package manager. On Windows, run this in PowerShell.

   ```powershell
   winget install -e --id Gyan.FFmpeg
   ```

2. Close the game. Put one MP3 directly in the music folder to try it out. The launcher skips subfolders.

   - **Windows** — Open the `music` folder next to `Play.cmd` after your first launch.
   - **Linux** — Right-click **Personic** and choose **Open Music Folder**, or open `~/.var/app/org.srb2.SRB2Persona/.srb2/music`.

3. Restart with **Play.cmd** or **Personic**. Wait for the song to finish converting.
4. Open **Settings → Sound Options → ExtraMusicEverywhere**. On the top row, press **Left** or **Right** to choose a playlist such as **Entrance** or **Battle**.
5. Select an empty `----` slot, press **Enter**, pick your song and confirm. This keeps the existing tracks in rotation. Each playlist saves up to 10 songs.

Restart the launcher whenever you add files. On Windows, keep your `music` folder when updating the mods.

## Milky only

1. [Download MilkyPersona.wad](https://github.com/arielyte/Personic-Mods/raw/refs/heads/main/MilkyPersona.wad) and copy it into the game's `addons` folder.
2. Start SRB2 Persona normally. Open **Addons** and load `MilkyPersona.wad`.
3. Choose **Milky** in **Quickplay**. No Python or FFmpeg required.

---

Milky was tested in battle on Linux. The Windows launcher still needs testing on Windows.

Unofficial fan project. Thanatos is from Persona 3 by Atlus. All third-party characters and marks belong to their respective owners.
