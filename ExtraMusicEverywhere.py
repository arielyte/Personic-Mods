#!/usr/bin/env python3
"""Personic with ExtraMusicEverywhere 3.1 • CachyOS / SRB2Persona 1.3.6. No network or downloads."""
import argparse, hashlib, json, os, secrets, shutil, struct, subprocess, sys, tempfile
from pathlib import Path

LUA = r'''local slots = {
 FLOOR1="A", PVP="I", VSNQST="J", BATKAN="J", UBATL="J", CTWR="J",
 DURGE1="J", DURGE2="J", SHOP="L", REAPER="M", PERSON="N", _TITLE="N",
 VRST="P", BLCKT="T", PEAK="O", RESLTF="K", MBOSSB="H"
}
local function series(prefix,count,id)
 for i=1,count do slots[prefix..i]=id end
end
series("BLOCK",6,"C")
series("VRCH",5,"Q")
series("BATL",4,"D")
series("PADVN",4,"E")
series("EADVN",3,"F")
series("STRNG",3,"G")
series("MBOSS",3,"H")
series("BOSS",4,"J")
series("RESLT",3,"K")
local kinds = { mus_battle="D",mus_battle_pa="E",mus_battle_ea="F",
 mus_battle_s="G",mus_battle_mb="H",mus_battle_pvp="I",mus_battle_results="K" }
-- Observe the category before the game's saved mixes turn it into a song ID.
-- Leave the original selection, random sequence and battle data intact.
local pending={}
local original=MUS_PlayRandomBattleMusic
rawset(_G,"MUS_PlayRandomBattleMusic",function(key)
 local name=original(key)
 if name and kinds[key] then pending[name]={kind=kinds[key],time=leveltime} end
 return name
end)
addHook("MapLoad",function() pending={} end)
local seed=137
local seeded=false
local function random(n)
 if not seeded then
  seeded=true
  local f=io.openlocal("client/emeseed.txt","r")
  if f then
   seed=tonumber(f:read()) or seed
   f:close()
  end
 end
 -- Separate local generator. Never advance the game's RNG on a music event.
 seed=(seed*25173+13849)%65536
 return 1+((seed*n)/65536)
end
-- Use the engine's native menu states and input handling in all three menus.
-- Per-client titles and local mixes never go into the game's networked state.
local order="ACUVWXYZDEFGHIJKLMNOPQRST"
local labels={A="Entrance",C="Tartarus",D="Battle",E="PlayerAdvantage",
 F="EnemyAdvantage",G="StrongEnemy",H="MiniBoss",I="PVP",J="Boss",K="Results",
 L="Shop",M="Reaper",N="Title",O="Tartarus Peak",P="VoidLobby",Q="VoidRun",R="Tutorial",
 S="DigitalArea",T="Transition",U="Thebel",V="Arqa",W="Yabbashah",
 X="Tziah",Y="Harabah",Z="Adamah"}
local options={}
for i=1,#order do options[labels[order:sub(i,i)]]=i end
local category=CV_RegisterVar({name="emecategory",defaultvalue="Entrance",PossibleValue=options})
local function key() return order:sub(category.value,category.value) end
local lists,titles,imports,edited={},{},{},{}
local initialized=false
local settings="client/emerotation.txt"
local function initialize()
 if initialized then return end
 initialized=true
 for k in pairs(labels) do lists[k]={songs={},bag={},pos=0} end
 local f=io.openlocal("client/emetracks.txt","r")
 if f then
  local line=f:read()
  while line and #line>0 do
   local id=line:sub(1,6)
   if #id==6 and S_MusicExists(id) then
    titles[id]=line:sub(7)
    imports[#imports+1]=id
   end
   line=f:read()
  end
  f:close()
 end
 for field,k in pairs(kinds) do
  for i,s in ipairs(SAVE_localmusictable[field] or {}) do
   lists[k].songs[i]=s:upper()
  end
 end
 lists.A.songs={"FLOOR1"}
 f=io.openlocal(settings,"r")
 if f then
  local line=f:read()
  while line and #line>0 do
   local k=line:sub(1,1)
   if lists[k] and line:sub(2,2)=="=" then
    local a={}
    for s in line:sub(3):gmatch("[^,]+") do
     if #s<=6 and S_MusicExists(s) and #a<10 then a[#a+1]=s end
    end
    lists[k].songs=a
    edited[k]=true
   end
   line=f:read()
  end
  f:close()
 end
end
local function save()
 local f=io.openlocal(settings,"w")
 if not f then print("ExtraMusicEverywhere could not save rotations.") return end
 for i=1,#order do
  local k=order:sub(i,i)
  if edited[k] then f:write(k.."="..table.concat(lists[k].songs,",").."\n") end
 end
 f:close()
end
local function title(id)
 if not id then return "\x86".."----" end
 return titles[id] or SRB2P_getMusicDef(id:lower()) or id
end
local function short(s)
 if #s>25 then return s:sub(1,22).."..." end
 return s
end
local function draw(k,t,preferred)
 local b=t.bag
 if not #b then
  for i,id in ipairs(t.songs) do b[i]=id end
  for i=#b,2,-1 do
   local j=random(i)
   b[i],b[j]=b[j],b[i]
  end
  if #b>1 and b[#b]==t.name then b[1],b[#b]=b[#b],b[1] end
 end
 -- Confirming a menu choice starts that song. Consume its slot so the
 -- next automatic change continues through the rest of the shuffle.
 local take=#b
 if preferred then
  for i,id in ipairs(b) do
   if id==preferred then take=i break end
  end
 end
 t.name=table.remove(b,take)
 t.pos=0
 return t.name
end
local active,internal,preview,source
local function location(k) return k=="A" or k=="C" or k=="L" or k=="O" or k=="P" or k=="Q" or k=="R" or k=="S" or k>="U" end
local function managed(k)
 return k and #lists[k].songs>0 and edited[k]
end
addHook("MusicChange",function(old,new,flags,looping,pos)
 if internal or dedicated then return end
 local name=new:upper()
 local k=slots[name]
 if name=="0" and gamemap==4 then k="S" end
 if name=="FLOOR1" and gamemap~=1 then
  if gamemap==90 then k="R" else k=nil end
 end
 if gamemap==4 and server and server.cdungeon and type(server.cdungeon.dungeonmusic)=="string"
 and name==server.cdungeon.dungeonmusic:upper() then k="S" end
 local pick=pending[name]
 if pick and leveltime>=pick.time and leveltime-pick.time<10*TICRATE then
  k=pick.kind
  pending[name]=nil
 end
 source={key=k,name=name,looped=looping}
 active=nil
 preview=nil
 if not k then return end
 initialize()
 if k=="C" then
  source.block=({BLOCK1="U",BLOCK2="V",BLOCK3="W",BLOCK4="X",BLOCK5="Y",BLOCK6="Z"})[name]
  if managed(source.block) then k=source.block end
 end
 if not managed(k) then return end
 local t=lists[k]
 active=k
 if location(k) and t.name and t.pos>0 then return t.name,flags,false,t.pos end
 return draw(k,t),flags,false,0
end)
local function play(name,looped,position)
 internal=true
 if S_MusicName():upper()==name then S_StopMusic() end
 if name and #name>0 then S_ChangeMusic(name,looped,nil,position or 0)
 else S_StopMusic() end
 internal=false
end
local function restore()
 if not preview then return end
 local p=preview
 preview=nil
 active=p.active
 play(p.name,p.looped,p.pos)
end
addHook("ThinkFrame",function()
 if dedicated then return end
 if preview then
  local m=SYS_systemmenu
  if not m or not m.running or m.menustate~=MS_CHANGEMUSIC then restore() end
  return
 end
 if not active then return end
 local t=lists[active]
 if S_MusicName():upper()~=t.name then active=nil return end
 local p=S_GetMusicPosition()
 if p>0 then t.pos=p
 elseif t.pos>0 and not S_MusicPaused() then play(draw(active,t),false,0) end
end)
local function changed(k,preferred)
 local t=lists[k]
 edited[k]=true
 t.bag={}
 t.pos=0
 t.name=nil
 save()
 -- Apply an edit immediately only to the current playback context.
 if not source or (source.key~=k and source.block~=k) then return end
 if not active and S_MusicName():upper()~=source.name then return end
 local target=source.key
 if managed(source.block) then target=source.block end
 if active==target and k~=target then return end
 if managed(target) then
  active=target
  play(draw(target,lists[target],preferred),false,0)
 else
  active=nil
  play(source.name,source.looped,0)
 end
end
local row=1
local function selectSong(id)
 if not id or not #id or #id>6 or not S_MusicExists(id:upper()) then
  SYS_CreatePrompt("Track unavailable",PT_NOTIFICATION,nil)
  return
 end
 id=id:upper()
 local k=key()
 local t=lists[k].songs
 if not preview then
  preview={name=S_MusicName():upper(),pos=S_GetMusicPosition(),active=active,looped=not active}
 end
 play(id,true,0)
 SYS_CreatePrompt(short(title(id)).."\nAdd to "..labels[k].."?",PT_YESNO,function()
  restore()
  t[min(row,#t+1)]=id
  changed(k,id)
  SYS_SwitchMenuState(MS_CUSTOMMUSIC)
 end)
end
local function pickSong()
 local m=SYS_systemmenu
 selectSong(SYS_menus[m.menu][MS_CHANGEMUSIC].choices[m.choice][8])
end
local function catalog()
 local items={{"Custom Lump",100,24,CT_TEXTFUNCTION,selectSong,nil,"Enter a music ID without O_"}}
 local seen={}
 local function add(id,info)
  if not id then return end
  id=id:upper()
  if seen[id] or not S_MusicExists(id) then return end
  seen[id]=true
  items[#items+1]={"",100,54+(#items-1)*12,CT_FUNCTION,pickSong,nil,info or "Game music",id,short(title(id))}
 end
 for _,p in ipairs(imports) do add(p,"Local music - "..short(title(p))) end
 add("FLOOR1","Tartarus Entrance")
 for _,s in ipairs({SRB2P_getMusicList()}) do
  if type(s)=="string" then
   local _,author=SRB2P_getMusicDef(s:lower())
   add(s,author)
  end
 end
 return items
end
local choices
local function open()
 initialize()
 restore()
 if not choices then choices=catalog() end
 SYS_menus[SYS_systemmenu.menu][MS_CHANGEMUSIC].choices=choices
end
local function handle(m,c,i,e)
 local k=key()
 local a=lists[k].songs
 local last=min(#a+2,11)
 if e==KEY_ENTER and i>1 then row=min(i-1,#a+1) end
 if e==KEY_ARROWD and i>=last then m.choice=1 return true end
 if e==KEY_ARROWU and i==1 then m.choice=last return true end
 if e==KEY_ESCAPE and i>1 then
  if a[i-1] then
   table.remove(a,i-1)
   changed(k)
   S_StartSound(nil,sfx_cancel)
  else S_StartSound(nil,sfx_not) end
  return true
 end
end
local function drawTracks(v,anim,c,i)
 local a=lists[key()].songs
 v.fadeScreen(135,6)
 local w=max(0,70-anim*12)
 v.drawFill(100-w/2,0,w,300,31|V_SNAPTOTOP)
 SYS_drawGenericMenu(v,anim,c,i)
 for j=1,10 do
  V_drawString(v,100,c[j+1][3],short(title(a[j])),"NFNT",0,"center",0,31)
 end
end
local function attach()
 if not SYS_menus[SM_TITLE] then return end
for _,sm in ipairs({SM_TITLE,SM_PAUSE,SM_PAUSE_SP}) do
 local menu=SYS_menus[sm][MS_CUSTOMMUSIC]
 menu.choices[1][5]={category,1,#order}
 for _,entry in ipairs(SYS_menus[sm][MS_SOUNDOPTIONS].choices) do
  if entry[5]==MS_CUSTOMMUSIC then
   entry[1]="ExtraMusicEverywhere"
   entry[7]="Choose music for locations and battles."
  end
 end
 menu.choices[1][7]="Left / right to switch playlists. Empty uses defaults."
 menu.openfunc=open
 menu.runfunc=handle
 menu.drawfunc=drawTracks
end
end
addHook("MapLoad",attach)
addHook("ThinkFrame",function()
 if SYS_menus[SM_TITLE] and SYS_menus[SM_TITLE][MS_CUSTOMMUSIC].runfunc~=handle then attach() end
end)
'''.encode("ascii")
FORMATS = set(".mp3 .flac .wav .m4a .ogg .opus .aac .aif .aiff .wma".split())
APP = "org.srb2.SRB2Persona"
HOME = Path.home()
GAME = HOME / ".var/app" / APP / ".srb2"
LIB = GAME / "music"
DEST = GAME / "luafiles/client"
DATA = HOME / ".local/share/ExtraMusicEverywhere"
CTRL = "ExtraMusicEverywhere.wad"
AUDIO = "EMELocal.wad"

def atomic(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.is_file() and path.read_bytes() == data:
        return
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as out:
        out.write(data)
    os.replace(out.name, path)

def controller():
    return struct.pack("<4sii", b"PWAD",1,12+len(LUA))+LUA+struct.pack("<ii8s",12,len(LUA),b"LUA_EME")

APPS=HOME/".local/share/applications"
OLD=HOME/"Music/ExtraMusicEverywhere"
BACKUP=DATA/"before-personic"
SCRIPT=DATA/"ExtraMusicEverywhere.py"

def prepare():
    BACKUP.mkdir(parents=True,exist_ok=True)
    # Move the existing folder intact. Keep its familiar path as an alias.
    if OLD.exists() and not OLD.is_dir():
        raise ValueError(f"Expected a folder at {OLD}")
    if OLD.is_dir() and not OLD.is_symlink():
        if LIB.is_dir() and not LIB.is_symlink() and not any(LIB.iterdir()):
            LIB.rmdir()
        if LIB.exists() or LIB.is_symlink():
            raise ValueError(f"Both {LIB} and {OLD} exist. Merge the folders before installing.")
        OLD.rename(LIB)
        try:
            OLD.symlink_to(LIB,target_is_directory=True)
        except OSError:
            LIB.rename(OLD)
            raise
    elif OLD.is_symlink() and OLD.resolve()!=LIB.resolve():
        raise ValueError(f"Existing shortcut {OLD} points elsewhere. No files moved.")
    LIB.mkdir(parents=True,exist_ok=True)
    if not OLD.exists() and not OLD.is_symlink():
        OLD.parent.mkdir(parents=True,exist_ok=True)
        OLD.symlink_to(LIB,target_is_directory=True)
    for f in [SCRIPT,APPS/(APP+".desktop"),APPS/"ExtraMusicEverywhere.desktop",GAME/"addons"/CTRL]:
        backup=BACKUP/f.name
        if f.is_file() and not backup.exists(): shutil.copy2(f,backup)

def install():
    atomic(SCRIPT,Path(__file__).read_bytes())
    entry="""[Desktop Entry]
Type=Application
Name=Personic
Comment=SRB2 Persona with Milky and local music
Icon=org.srb2.SRB2Persona
Categories=Game;
Terminal=false
StartupNotify=true
Exec=/usr/bin/python3 "{}"
Actions=Music;

[Desktop Action Music]
Name=Open Music Folder
Exec=/usr/bin/xdg-open "{}"
""".format(SCRIPT,LIB)
    atomic(APPS/(APP+".desktop"),entry.encode())
    duplicate=APPS/"ExtraMusicEverywhere.desktop"
    if duplicate.is_file() and str(SCRIPT) in duplicate.read_text():
        duplicate.replace(BACKUP/"ExtraMusicEverywhere.desktop")
    old=GAME/"ExtraMusicEverywhere"
    if old.is_dir() and not old.is_symlink() and not (BACKUP/"game-pack").exists():
        if {p.name for p in old.iterdir()} <= {CTRL,AUDIO,"cache.json"}:
            old.rename(BACKUP/"game-pack")
    print("Installed Personic. Music folder:",LIB)

def tracks(folder):
    if not folder.is_dir(): return []
    return sorted((p for p in folder.iterdir() if p.is_file() and p.suffix.lower() in FORMATS
                   and not p.name.startswith(".")), key=lambda p:(p.name.casefold(),p.name))

def track_id(name):
    digest=hashlib.sha256(name.encode()).digest()
    return "J"+"".join("0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"[b%36] for b in digest[:5])

def scan():
    rows=[]
    used=set()
    LIB.mkdir(parents=True,exist_ok=True)
    for p in tracks(LIB):
        st=p.stat()
        key=hashlib.sha256(json.dumps([1,str(p),st.st_mtime_ns,st.st_size]).encode()).hexdigest()
        song=track_id(p.name)
        if song in used: raise ValueError("Duplicate track key. Rename "+str(p))
        used.add(song)
        rows.append(("O_"+song,p,key))
    print(len(rows),"local tracks in",LIB)
    return rows

def convert(src,target):
    print("Converting",src.name,flush=True)
    cmd=["ffmpeg","-nostdin","-v","error","-y","-protocol_whitelist","file",
         "-i",str(src),"-map","0:a:0","-map_metadata","-1","-vn","-ar","44100","-ac","2",
         "-c:a","libvorbis","-q:a","5","-f","ogg",str(target)]
    r=subprocess.run(cmd,stderr=subprocess.PIPE,text=True,errors="replace")
    if r.returncode or not target.is_file() or target.stat().st_size<1000:
        raise ValueError(f"Cannot convert {src}. {r.stderr.strip()}")

def write_titles(rows):
    import unicodedata
    lines=[]
    for tag,p,key in rows:
        title=unicodedata.normalize("NFKD",p.stem).encode("ascii","ignore").decode()
        title="".join(c if c.isprintable() else " " for c in title).strip() or tag[2:]
        lines.append(tag[2:]+title[:70]+chr(10))
    target=DEST/"luafiles" if DEST.name=="Build" else GAME/"luafiles"
    atomic(target/"client/emetracks.txt","".join(lines).encode())
    if DEST.name=="Build":
        atomic(target/"client/emeseed.txt",(str(secrets.randbelow(65536))+chr(10)).encode())

def build():
    DEST.mkdir(parents=True,exist_ok=True)
    ctrl_dir=DEST if DEST.name=="Build" else GAME/"addons"
    atomic(ctrl_dir/CTRL,controller())
    rows=scan()
    pack=DEST/AUDIO
    index=DEST/"eme-cache.json"
    try:
        info=json.loads(index.read_text())
        if info["stamp"]!=[pack.stat().st_size,pack.stat().st_mtime_ns]: info={}
    except (OSError,ValueError,KeyError,TypeError): info={}
    signature=[(tag+key) for tag,src,key in rows]
    if not rows:
        write_titles(rows)
        print("No tracks. The original music will play.")
        return False
    if info.get("order")==signature:
        write_titles(rows)
        print("Reusing local soundtrack.")
        return True
    # Copy existing encoded tracks from the previous archive. Only one extra
    # temporary song is needed and the last good pack survives conversion errors.
    with tempfile.TemporaryDirectory(dir=DEST) as tmp:
        temp=Path(tmp)/AUDIO
        offsets={}
        directory=bytearray()
        with temp.open("wb") as dest:
            dest.write(bytes(12))
            for tag,src,key in rows:
                begin=dest.tell()
                prior=info.get("offsets",{}).get(key)
                if prior:
                    start,size=prior
                    with pack.open("rb") as old:
                        old.seek(start)
                        while size>0:
                            chunk=old.read(min(1048576,size))
                            if not chunk: raise ValueError("Incomplete music cache")
                            dest.write(chunk)
                            size-=len(chunk)
                else:
                    song=Path(tmp)/"track.ogg"
                    convert(src,song)
                    with song.open("rb") as inp: shutil.copyfileobj(inp,dest,1048576)
                if dest.tell()+len(rows)*16>=2**31:
                    raise ValueError("Local music WAD exceeds 2 GiB. Use fewer tracks.")
                size=dest.tell()-begin
                offsets[key]=[begin,size]
                directory.extend(struct.pack("<ii8s",begin,size,tag.encode("ascii")))
            end=dest.tell()
            dest.write(directory)
            dest.seek(0)
            dest.write(struct.pack("<4sii",b"PWAD",len(rows),end))
        os.replace(temp,pack)
        atomic(index,json.dumps(dict(stamp=[pack.stat().st_size,pack.stat().st_mtime_ns],
            order=signature,offsets=offsets)).encode())
    write_titles(rows)
    return True

def main():
    global LIB, DEST
    ap=argparse.ArgumentParser(description=__doc__)
    mode=ap.add_mutually_exclusive_group()
    mode.add_argument("--install",action="store_true",help="consolidate the Personic launcher and music folder")
    mode.add_argument("--build",action="store_true",help="update music without starting the game")
    mode.add_argument("--portable",action="store_true",help="build a standalone music pack in the current directory, including on Windows")
    args=ap.parse_args()
    if args.portable:
        LIB=Path.cwd()/"ExtraMusicEverywhere"
        DEST=Path.cwd()/"Build"
        if build():
            print("Load your personal",DEST/AUDIO,"before joining.")
        else:
            print("Add tracks inside",LIB,"then run --portable again.")
        return
    import fcntl
    if not GAME.is_dir(): raise ValueError("Start SRB2 Persona Flatpak once first.")
    DATA.mkdir(parents=True,exist_ok=True)
    with (DATA/"build.lock").open("a") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        if not args.install and not LIB.exists() and OLD.is_dir():
            raise ValueError("Run this script with --install first.")
        if args.install: prepare()
        music=build()
        if args.install: install()
        if args.build or args.install: return
        atomic(GAME/"luafiles/client/emeseed.txt",(str(secrets.randbelow(65536))+"\n").encode())
    gamepath=HOME/".srb2"
    files=[]
    if (GAME/"addons/MilkyPersona.wad").is_file(): files.append(gamepath/"addons/MilkyPersona.wad")
    files.append(gamepath/"addons"/CTRL)
    if music: files.append(gamepath/"luafiles/client"/AUDIO)
    command=["flatpak","run",APP]
    if files: command+=["-file",*map(str,files)]
    sys.stdout.flush()
    os.execvp("flatpak",command)

if __name__=="__main__":
    try: main()
    except (ValueError,OSError) as exc:
        print(exc,file=sys.stderr)
        if shutil.which("notify-send"):
            subprocess.run(["notify-send","ExtraMusicEverywhere",str(exc)[:450]],check=False)
        sys.exit(1)
