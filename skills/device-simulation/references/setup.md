# Step 0: verify and install the toolchain (macOS, Apple Silicon; adapt paths elsewhere)

Run the check every session before any work. Install only what is missing.

## Check

```bash
uname -m                                                               # arm64 expected on Apple Silicon
/Applications/FreeCAD.app/Contents/Resources/bin/freecadcmd --version  # FreeCAD 1.x
ls -d /Applications/ParaView-*.app                                     # note the exact version in the name
/Applications/ParaView-6.2.0.app/Contents/bin/pvpython --version       # use the path you found
multipass version
multipass list                                                         # the CFD VM (e.g. "cfd") and its state
multipass exec cfd -- bash -c 'source /opt/openfoam13/etc/bashrc >/dev/null 2>&1; echo $WM_PROJECT_VERSION; command -v foamRun snappyHexMesh checkMesh'
df -h ~                                                                # keep >= 10 GB free
```

None of these tools is on PATH except `multipass`: always call them by absolute path.

## Install what is missing (normal system approval prompts; never handle passwords yourself)

| Tool | Install | Notes |
|---|---|---|
| FreeCAD | `brew install --cask freecad`, or the .dmg from freecad.org | Do not script inside the signed app bundle: export `PYTHONDONTWRITEBYTECODE=1` for every call |
| ParaView | `brew install --cask paraview`, or the .dmg from paraview.org | The .dmg has a licence prompt the user must accept in the GUI |
| Multipass | `brew install --cask multipass` | Needs an admin approval in the system dialog |
| Ubuntu VM | `multipass launch 24.04 --name cfd --cpus 4 --memory 6G --disk 30G` | Size to the machine; leave the host some cores |
| OpenFOAM 13 (Foundation) | inside the VM, per openfoam.org/download/13-ubuntu: add the dl.openfoam.org key and repo, then `sudo apt-get install -y openfoam13` | Pin the exact package (`openfoam13`), never `openfoam-dev`; append `. /opt/openfoam13/etc/bashrc` to `~/.bashrc` but **source it explicitly** in `multipass exec` (non-interactive shells skip `.bashrc`) |

After installing, run the check again and record the versions in the project (a short manifest), so later
sessions can tell whether anything changed.

## Smoke tests (each must pass before real work)

1. `freecadcmd` builds a box, exports an STL, and prints a flushed `RESULT {json}`.
2. `pvpython` loads a `.foam` file and saves a PNG.
3. In the VM: copy the `cavity` tutorial, run `blockMesh` + `foamRun`, and check that the log ends cleanly.
4. End to end: a laminar pipe compared against Hagen–Poiseuille (should be within ~1 %) proves the whole
   geometry → mesh → solve → post chain.

## Host hygiene

- **Long runs:** keep the Mac awake (the desktop app's keep-awake for the session, or `caffeinate -i -t <s>` in
  the background). Run solver jobs detached in the VM (`nohup setsid`) so a lost session does not kill them.
- **Moving files to and from the VM:** `COPYFILE_DISABLE=1 tar --no-xattrs -czf` + `multipass transfer`.
  Mounting `~/Desktop` is blocked by macOS privacy controls.
- **Older shells:** macOS `/bin/bash` is 3.2 (no associative arrays) and has no `timeout`
  (`perl -e 'alarm N; exec @ARGV'`).
- **Docker Desktop** takes RAM from the VM: quit it before big runs.
