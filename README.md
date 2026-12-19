# Personic Mods

Two add-ons for **SRB2 Persona 1.3.6**. You can use either one or both.

| MilkyPersona | ExtraMusicEverywhere |
| :---: | :---: |
| <img src="docs/milky-select.png" height="216" alt="Milky on the character select screen with her stats and Ice mage description"> | <img src="docs/entrance.png" height="216" alt="The Entrance playlist with Tartarus Entrance and Heaven"> |
| Play as Milky, an Ice mage with Thanatos and a double jump. | Pick separate songs for the Tartarus entrance, battles and more. |

<p align="center">
  <img src="docs/MilkyPersona-Showcase.gif" width="576" alt="Milky runs, double jumps, uses Snowpaw Slash and summons Thanatos before the All-Out Attack">
  <br>
  <em>MilkyPersona · Animated sprite showcase</em>
</p>

## Install in 3 steps

Start with **SRB2 Persona** ([Windows](https://toondo.itch.io/srb2-persona-demo) · [Linux](https://flathub.org/apps/org.srb2.SRB2Persona)). Open the game once, then close it.

1. **Download the mods you want.** Click [MilkyPersona.wad](https://github.com/arielyte/Personic-Mods/raw/refs/heads/main/MilkyPersona.wad) and [ExtraMusicEverywhere.wad](https://github.com/arielyte/Personic-Mods/raw/refs/heads/main/ExtraMusicEverywhere.wad). Leave the files as they are.
2. **Move the downloaded files into `addons`.** Use the path below for your computer. If the folder is missing, create one named `addons`.
3. **Start the game.** Open **Addons** and browse to the `addons` folder if needed. Select each file and confirm. Repeat this step each time you start the game.

### Where do the files go?

**Windows** — Open the game folder that contains `SRB2P-main.pk3`, then open `addons`. For example, `C:\Games\SRB2Persona\addons`. Your game folder may have a different name.

**Linux Flatpak** — Open your file manager, press **Ctrl + L**, paste `~/.var/app/org.srb2.SRB2Persona/.srb2/addons` and press **Enter**.

![Folder example for Windows and Linux showing the two WAD files directly inside addons](docs/folders.svg)

### Try it out

- **Milky** — Open **Quickplay** and choose **Milky**.
- **Music** — Go to **Settings → Sound Options → ExtraMusicEverywhere**. On the top row, press **Left** or **Right** to choose a playlist. Select an empty `----` slot, press **Enter**, pick a song and confirm.

The steps above use the game's own music. To add MP3s like *Heaven* in the screenshot, use the optional launcher below. Songs are not included.

## Add your own music or load both mods automatically

[Download the launcher and both mods (.zip)](https://github.com/arielyte/Personic-Mods/archive/refs/heads/main.zip). Close the game and choose your system below. The launcher loads both mods for you, so skip the Addons menu.

<details>
<summary><strong>Windows — set up Play.cmd</strong></summary>

The launcher has been tested successfully on Windows.

1. Right-click the ZIP and choose **Extract All**. Open the extracted folders until you see `Play.cmd` (Windows may show just **Play**).
2. Move the **whole folder containing Play.cmd** into the game folder, beside `SRB2P-main.pk3`. Keep all the files together.
3. Install Python 3.10 or newer if needed. Open **PowerShell**, paste the following line and press **Enter**.

   ```powershell
   winget install -e --id Python.Python.3.12
   ```

4. For your own music, install FFmpeg in PowerShell too.

   ```powershell
   winget install -e --id Gyan.FFmpeg
   ```

5. Double-click **Play.cmd** once, then close the game. Put your MP3s directly in the new **music** folder beside **Play.cmd**.
6. Open **Play.cmd** each time you play. If it can't find the game, drag the game's `.exe` file onto **Play.cmd**.

**Example folder layout**

- 📁 `C:\Games\SRB2Persona\`
  - 📄 `SRB2P-main.pk3`
  - 📁 `Personic-Mods-main`
    - ▶️ `Play.cmd` — start here
    - 📄 `Personic.py`
    - 📄 `ExtraMusicEverywhere.py`
    - 📄 `MilkyPersona.wad`
    - 📄 `ExtraMusicEverywhere.wad`
    - 📁 `music` — keep this folder when updating
      - 🎵 `Heaven.mp3`

</details>

<details>
<summary><strong>Linux Flatpak — set up Personic</strong></summary>

1. Install Python 3 and, for your own music, FFmpeg using your software manager.
2. Extract the ZIP and open the folder containing `MilkyPersona.wad`. Right-click an empty space and choose **Open Terminal Here**.
3. Paste these three lines and press **Enter**.

   ```sh
   mkdir -p ~/.var/app/org.srb2.SRB2Persona/.srb2/addons
   cp MilkyPersona.wad ~/.var/app/org.srb2.SRB2Persona/.srb2/addons/
   python3 ExtraMusicEverywhere.py --install
   ```

4. Right-click **Personic** in the applications menu and choose **Open Music Folder**. Put your MP3s directly in `~/.var/app/org.srb2.SRB2Persona/.srb2/music`.
5. Open **Personic** each time you play.

</details>

**After adding songs**, restart the launcher and wait for conversion to finish. Follow [Try it out](#try-it-out) to pick your songs. Extract music ZIPs first and keep songs out of subfolders. Each playlist holds up to 10 tracks.

---

This is an unofficial fan project. Thanatos is from Persona 3 by Atlus. All third-party characters and marks belong to their respective owners.
