# CFD with OpenFOAM 13 in a Multipass VM

## One command per run

`run.sh config.json` does the whole run:

1. FreeCAD geometry: named-patch STLs (metres) + `geometry.json` (CAD volume, stations, areas, self-check).
2. Case generator.
3. Tar + transfer.
4. **Detached** VM run: blockMesh → surfaceFeatures → snappyHexMesh → checkMesh → setFields → decomposePar →
   `foamRun -parallel` → reconstructPar, with a `RUN_DONE` marker.
5. Copy back.
6. pvpython metrics: station table, balances, plots, slices.

Also:

- outputs are immutable per run id;
- solver launches are counted against a budget;
- `--post-only` re-posts a finished run;
- `--collect` finishes a run whose host watcher died (session ended, Mac slept).

## Geometry for CFD

- Build **one closed fluid solid** with booleans and classify its faces into named patches (inlets/outlets by
  plane, special walls by surface type, the rest `wall`). Write one STL per patch: patch names come from the
  file names.
- **Self-checks in the script:**
  - a single valid solid;
  - each inlet/outlet area equals its nominal area;
  - **probe points at mid-thickness of thin internal walls must lie outside the fluid** (catches booleans that
    cut through a nozzle wall);
  - side ports start at the wall they pierce, never on the axis.
- **Real-product passages:** include the real neck, valve liner, the open disc and its stem as obstacles.
  Truncate large slow regions (e.g. the upper part of a hopper) and apply the feed across the cut plane, to
  keep the cell count affordable.

## Physics and boundary conditions

- **Choose boundary conditions that match how the device is operated.**
  - When an operator meters a feed, prescribe it (velocity and concentration). The pressure is then the
    answer.
  - Free suction from an open funnel can drive the CFD below vapour pressure (unphysical for incompressible
    flow). Run the fast model first; it flags this in seconds.
- **Two phases of different density** (fluid + dense additive): `incompressibleDriftFlux`, `relativeVelocity
  simple`, `buoyantKEpsilon`. Here `p` and `p_rgh` are in **Pa**; in `incompressibleFluid` p is kinematic
  (m²/s²).
- **Herschel–Bulkley mixture viscosity** returns `min(mu_carrier, (tau0 + k·gammaⁿ)/gamma)`, so the carrier
  viscosity is the low-shear cap: set it high (about 1 Pa·s), not to the base-fluid value.
- **Pre-fill slow regions** with `setFields` (e.g. slurry already in the hopper). Otherwise flushing them takes
  longer than the run.
- **Monitoring:**
  - flow rate per patch;
  - transported-quantity flux per patch (`surfaceFieldValue sum` with `weightField phi`);
  - cut-plane station averages (p, U, rho, alpha);
  - mixing CoV on planes;
  - probes;
  - `fieldAverage` from an averaging start;
  - graceful stops: `stopAtClockTime` and `stopAtFile` (`touch stop`). A killed solver writes no fields.
- **Free checks before spending a launch:**
  - `foamToC -search <name>` to confirm a boundary condition or model exists;
  - `foamPostProcess -solver <module> -dict system/functions -time 0` to dry-run the function objects.

## Reliability checklist (every run)

- Mesh OK (checkMesh), and CAD volume vs mesh volume within ~1 %.
- Patch names correct.
- Mass balance and every scalar balance closed (a few % at most for transient two-phase).
- Monitored quantities flat over the averaging window.
- Cavitation margin positive.
- Run reached its end time.
- Write a **FINDINGS.md** per run: quality, the station table vs the model, what it means.
- **Distrust any station plane** that averages across physically different regions (e.g. a plane cutting both a
  nozzle bore and the chamber around it).

## Cost and speed

- Transient two-phase, ~400k cells, 4 vCPU: about 80–100 min for 1.6 s of flow (Courant-limited by the jet).
  Run few cases, and never run heavy host jobs alongside.
- **Shortlist:** baseline, real product, then **one prediction test** at a second operating point. Write the
  model's prediction to a file before launching it.
- Keep the host awake. VM runs are detached. If the VM restarts mid-mesh, delete the half case and relaunch.
