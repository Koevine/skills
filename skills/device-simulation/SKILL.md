---
name: device-simulation
description: >
  Build an interactive, engineering-grade simulation of a real physical device (anything with pipes, nozzles,
  valves, pumps, tanks, mixers, flanges, fasteners, frames: fluid or mechanical) using free desktop tools:
  FreeCAD (real 3D product, measurements, BOM, drawings), ParaView (live simulator with sliders, draggable
  controls, charts and tables, plus CFD result viewing), OpenFOAM in an Ubuntu VM (high-fidelity CFD), and a
  small Python physics model calibrated by the CFD. Use whenever the user wants to simulate, design, size,
  test "what if" variables, or visualise how a device behaves, or wants a 3D model of a product with real
  parts, or a CFD study, even if they name only one of these tools.
---

# Real-device simulation with FreeCAD + ParaView + OpenFOAM

The goal is a deliverable the user can **open and play with**, built from **real parts with correct
measurements**, where every number on screen comes from physics that has been **checked against a
higher-fidelity simulation**. This file is the workflow and the rules. The `references/` files hold the
proven recipes and the pitfalls that each cost hours once:

| File | Read it when |
|---|---|
| `references/setup.md` | Step 0: verifying or installing the tools |
| `references/freecad.md` | Building the 3D product, measurements, BOM, drawings, design review |
| `references/paraview.md` | Building the live simulator, charts, tables, draggable controls, the CFD viewer |
| `references/cfd-openfoam.md` | Geometry → mesh → solve → post in the VM; boundary conditions; run reliability |
| `references/model-and-calibration.md` | The fast physics model, calibration against CFD, prediction tests, advisors |
| `references/deliverables.md` | What to hand over: graphs, spreadsheets, CSV/Excel, report, zip, checklists |

## Which tool does what

| Tool | Job | Never use it for |
|---|---|---|
| **FreeCAD** (`freecadcmd` headless, GUI to deliver) | The **3D real product**: standard parts at catalogue dimensions, assembly, clash check, a parametric spreadsheet of design variables, BOM, drawings, design review. It also produces the CFD fluid domain (the empty space inside the product). | live physics |
| **ParaView** (`pvpython` batch, GUI to deliver) | The **simulation people interact with**: a Python plugin with sliders, draggable 3D handles, an animated flow, a live status and planning panel, a spreadsheet of every reading, charts. It is also the **CFD results viewer**. All plotting is done here (it ships numpy/matplotlib). | building CAD |
| **OpenFOAM 13** (in a Multipass Ubuntu VM) | **Ground truth**: 3D CFD of the real passage. Slow (minutes to hours per run), so run few, well-chosen cases. | interactive use |
| **Python fast model** (stdlib only, runs in python3, pvpython and FreeCAD) | **Instant physics** behind every slider: an algebraic/1-D model whose loss and mixing coefficients are **calibrated from the CFD**. | replacing CFD for new geometry classes without re-checking |

Work through the CLIs. Use computer-use or GUI clicking only to verify what the user will see or to
demonstrate it. Never click when a scripted path exists.

## Workflow

0. **Check the tools, install what is missing** (`references/setup.md`). Run the check first, every session.
   Install through the normal system prompts (Homebrew casks, `multipass`, apt in the VM). **Never ask for
   or type passwords**, and never bypass security dialogs. Ask before changing system settings or deleting
   anything.
1. **Understand the device and list the variables.** Write down every variable that can change the result,
   in five groups:
   - geometry (diameters, lengths, angles);
   - operating (flows, pressures, speeds, valve positions);
   - fluids/materials (density, viscosity, rheology, temperature);
   - wear and ageing (erosion, fouling);
   - installation (line length, elevation, back pressure, tank size).

   Add every variable the user asked for. Then add the ones they did not ask for but that change the answer
   (pump curve instead of fixed flow, valve opening, component wear, fluid grade). Each one becomes a slider,
   a handle or a spreadsheet cell.
2. **Build the real product in FreeCAD** from standard parts at published dimensions (`references/freecad.md`):
   - pipe schedule tables, ASME/ISO flange tables, fastener tables, valve face-to-face standards, gauge sizes;
   - real joints (gaskets, studs, nuts with stud lengths from the stack-up), supports, frame, lifting points,
     operator access.

   Then:
   - attach a **Spec property group to every part** (standard, material, key dimensions, overall size, mass)
     so clicking a nut shows its across-flats and thickness;
   - run the **automated clash check**;
   - keep the internal flow passage identical to the CFD domain.
3. **Keep both versions, real and schematic, always.**
   - The **real** version is the assembled product with its actual neck, valves, fittings and losses.
   - The **schematic** (non-real) version is the idealised passage, used for understanding and quick design
     sweeps.

   Both exist in FreeCAD (product groups plus a "CFD fluid domain" group) and in ParaView (a `Real Product`
   toggle that switches the geometry **and** the physics constants together).
4. **Write the fast physics model** with self-tests (analytic limits, conservation, trends, regime
   boundaries). Every regime the device can be in needs a name and a status message (e.g. good / weak /
   limited / backs up / cavitating / valve closed / dead-headed).
5. **Run CFD on the shortlist only** (`references/cfd-openfoam.md`):
   - a baseline;
   - the real-product passage;
   - one **prediction test** at a second operating point. Write the model's prediction to a file **before**
     the run.

   Check mass balance, the balance of every transported quantity, mesh quality, stability over the averaging
   window, and that the boundary conditions match how the device is really operated.
6. **Calibrate the fast model to the CFD** (fit only identifiable coefficients, reproduce the CFD's boundary
   conditions while fitting). Then **report honestly where the model was wrong**. Calibration can overturn
   the textbook answer. Say so, and update every front end.
7. **Build the ParaView simulator** (`references/paraview.md`):
   - the real product mesh exported from FreeCAD, cut away so the flow is visible;
   - the flow coloured by pressure, with animated particles;
   - station labels with values;
   - draggable handles for physical controls (valve levers, a probe that reads values at any point);
   - sliders for every variable;
   - a live status panel and a planning panel (safe operating window, advisor, wear limit, time/quantity
     planner);
   - a spreadsheet of every reading and an operating-window chart.

   Profile it: one slider change must take **< 0.1 s**, one animation frame **< 0.05 s**.
8. **Add the engineering layer in FreeCAD:**
   - the design variables and an operating point in a spreadsheet, plus a macro that writes the calibrated
     model's performance next to the dimensions;
   - a BOM generated from the model;
   - a general-arrangement drawing (views, overall dimensions, BOM table, a section through the working
     part);
   - an **automated design review**: pressure rating vs worst case, erosion velocities, material/powder flow
     angles, ergonomics (lifting heights, reach), lifting points, bolting access. Fix in the product whatever
     the review fails.
9. **Hand over** (`references/deliverables.md`): open the simulator for the user, send screenshots, write the
   how-to and the hand-off report, and zip the software files (not the bulky result data) when asked.

## Non-negotiable rules

- **Accurate measurements from real standards.** Never invent a dimension that a standard defines. Cite the
  standard in the part's Spec property and in the BOM. Proprietary vendor geometry is off-limits unless the
  user supplies it. Generic catalogue dimensions are fine.
- **Measurements must be visible:**
  - in the 3D model (Spec properties on click, dimensions on drawings);
  - in the simulator (station labels, probe readout, spreadsheet with units).

  Every number carries a unit.
- **Real and schematic versions both exist**, with one switch that changes geometry and physics together.
- **Every variable the user mentions is adjustable**, plus the hidden ones that matter. Physical controls (a
  valve, a lever, a gate) should be **draggable on the model**, not only sliders.
- **One control per quantity.** If a handle sets a valve, remove the slider for it: plugin-side changes do not
  update ParaView's panel, so two controls would disagree.
- **Graphs and spreadsheets are part of the product:**
  - an operating-window chart with "you are here";
  - station tables;
  - CSV exports (BOM, design review, station data);
  - Excel `.xlsx` when the user asks for Excel. Write it with openpyxl in pvpython, or give CSV, which Excel
    opens.
- **Never present a model or CFD result you have not checked.** Converged? Balanced? The right regime? Record
  predictions before the CFD that tests them. Mark the deliverables "demonstration, not validated against a
  physical device" until measured data exists, and never claim fabrication approval (drawings say NOT FOR
  FABRICATION).
- **After every change, look at the result.**
  - Render a PNG (batch).
  - Look at it.
  - Check the real GUI with one background screenshot.
  - Fix overlaps, cropping, illegible text, wrong orientation and wrong physics before moving on.

  After every scripted edit, re-run the self-test (see the pitfalls list in the references).
- **Ask before:** installing anything new beyond the toolchain, deleting files, changing system settings,
  sending anything externally. Stop background processes when the user asks or the work is done.

## Variable checklist (start from this, then add the device's own)

| Group | Typical variables |
|---|---|
| Geometry | every diameter, length, angle and clearance; a nozzle/throat or orifice area ratio; L/D of mixing or settling sections |
| Operating | flow (or a **pump curve and speed**, so flow becomes a result), inlet pressure, back pressure (line lift + friction), valve openings |
| Fluids | density, viscosity or a rheology model (Bingham / Herschel–Bulkley for slurries and muds), additive density and loading, temperature |
| Wear and ageing | erosion of nozzles and orifices (bore growth → replace limit), fouling, seal leakage |
| Installation | line length and elevation, tank size, feed rate limits, operator-handled quantities (sacks, bags) |
| Outputs to show | pressures at each station, vacuum, velocities, mixed concentration or density, mixing uniformity, cavitation margin, required pump pressure/power, safe operating window, time to reach a target |

## Definition of done

- Tools verified.
- FreeCAD: real-product assembly (Spec on every part, clash-free, BOM, drawing, design review) plus the
  schematic/CFD domain.
- CFD: baseline, real product and a prediction test, each with a findings note.
- Fast model calibrated, with self-tests passing.
- ParaView simulator:
  - real/schematic toggle;
  - sliders for all variables;
  - draggable controls and a probe;
  - status and planning panels;
  - table and chart;
  - < 0.1 s per change.
- CFD viewer.
- How-to, hand-off report and playbook updated. User shown the result.
