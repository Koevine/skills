# Deliverables, reporting and hand-off

## What the user gets

| Deliverable | Form |
|---|---|
| Live simulator | ParaView, opened for them, at a healthy operating point, Play pressed, handles visible |
| Real 3D product | FreeCAD file: Spec on click, Params sheet, Performance block, BOM sheet, DesignReview sheet, Section view group, CFD fluid domain group |
| Graphs | Operating-window chart (live). Station pressure/velocity/concentration along the device. History plots of the CFD runs (pvpython + matplotlib, PNG) |
| Spreadsheets | ParaView spreadsheet view (live). CSV: BOM, design review, station tables. **Excel**: when asked, write `.xlsx` with openpyxl in pvpython (one sheet per table, units in the headers), else CSV, which Excel opens |
| Drawing | SVG + DXF general arrangement, marked NOT FOR FABRICATION |
| CFD results | CFD viewer launcher, plus a FINDINGS.md per run |
| How-to | A short HOW_TO.md: what each control does, how to run each tool, every status message |

## Reporting style

- **Lead with the finding that changes the decision**, e.g. "with the real fluid, the device produces no
  vacuum at 12 psi; it works at 6–8 psi".
- **Say what was assumed** (illustrative pump curve, generic catalogue parts, demonstration model) and what
  would make it real (the user's actual pump curve, measured data).
- **Report your own mistakes and their fixes plainly.**
- Send renders with `SendUserFile` so a user on another device sees them.

## Hand-off bundle (when the user wants to send the work to someone else)

**Include** only the software files needed to open, run and change the simulations:
- the project scripts;
- the plugin and launchers;
- the FreeCAD file and its build scripts;
- the case generator and the VM scripts;
- the model and its `calibration.json`;
- the exported product meshes the simulator loads;
- the configs;
- the install and check scripts;
- this skill;
- a **HANDOFF.md**.

**Exclude** CFD result fields, cases, logs, renders, internal notes and git history.

HANDOFF.md must contain:
1. **Required software** with versions and install commands, so the recipient's AI can install it. First step:
   run the check script.
2. What the system is, in plain words, and the architecture (which tool does what, how data flows:
   Params → FreeCAD → product meshes → ParaView; config → CFD → calibration → model → all front ends).
3. How to open and use each simulation (real and schematic), with every control.
4. How to change things: the design (Params → rebuild), operating conditions, adding a variable (model param →
   plugin property → status/table), adding a part (parts table → build → Spec → BOM → clash check), running a
   new CFD and recalibrating.
5. **Current findings and their confidence**, and the assumptions to replace with real data.
6. Known limits and pitfalls, and suggested next steps.

**Test the bundle:**
- unzip it into an empty folder;
- run the model self-test;
- do a headless FreeCAD build;
- render a batch ParaView PNG;
- generate a CFD case without the VM.

Only then send it.

## Housekeeping

- When asked or when done, stop all background processes: solver runs in the VM (`pkill` foamRun, snappy and
  mpirun, or `touch stop` for a graceful stop with fields written), host watchers, keep-awake/caffeinate. Stop
  the VM if nothing else needs it.
- Keep a living playbook of every pitfall met. Fold it into this skill when it grows.
