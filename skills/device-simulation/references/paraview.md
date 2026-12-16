# ParaView: the live simulator, charts, tables, draggable controls, CFD viewer

Batch: `PYTHONDONTWRITEBYTECODE=1 <ParaView.app>/Contents/bin/pvpython script.py --png out.png`.
GUI: `open -a <ParaView.app> --env VAR=… --args --script=/abs/launch.py` (the same script does both).

## Simulator = a Python plugin source (`paraview.util.vtkAlgorithm`)

- **Class and properties:**
  - `@smproxy.source` class with `@smproperty.doublevector/intvector` + `@smdomain.doublerange` for each
    variable;
  - **the Python property name comes from the *label***, with spaces and symbols dropped: "Throat L/D" →
    `ThroatLD`, "Nozzle Wear mm" → `NozzleWearmm`. Setting the wrong name raises "does not allow addition of
    new attributes".
- **Outputs:**
  - port 0: a `vtkMultiBlockDataSet` (named blocks: flow surface coloured by pressure, solid parts, particles,
    labels, fill levels, moving parts, the advisor's ghost outline);
  - port 1: a `vtkTable` of every reading with units;
  - port 2: a `vtkTable` for the chart.
- **Animation:**
  - report `TIME_STEPS` in `RequestInformation`;
  - particle positions must be a pure function of time (seamless loop, deterministic).
- **Status text:**
  - field-data string arrays, shown with `PythonAnnotation(Expression="summary.GetValue(0)")`;
  - **live state** top-left, **planning** (safe window, advisor, wear limit, time/quantity planner) top-right;
  - keep lines short, because GUI panes are narrower than batch PNGs.
- **Draggable physical controls:**
  - declare a 3-vector property;
  - attach `<PropertyGroup label="..." panel_widget="InteractiveHandle"><Property function="WorldPosition" name="Grip"/></PropertyGroup>`
    through `@smproperty.xml` on a dummy method;
  - in the setter, map the dragged point to the physical setting (valve opening = angle about the stem with
    atan2; 90° of swing = open → closed);
  - redraw the lever and disc rotated about the pivot, and show the handles at launch with
    `paraview.simple.ShowInteractiveWidgets(proxy=src)`;
  - use the same widget for a **probe** that reports pressure, velocity and concentration at any point.
- **The real product in the scene:** load the FreeCAD-exported STLs inside the plugin, colour them with an
  `rgb` unsigned-char array (`MapScalars = 0`), and output them as a block, so a `Real Product` toggle switches
  geometry **and** physics together. Draw the flow surface at 0.97× radius so it shows in front of the steel's
  inner wall.

## Performance (measure, don't guess)

- Profile in pvpython: time `UpdatePipeline(time=t)` for a frame and for a property change.
- **Targets:** under 0.1 s per change and under 0.05 s per frame.
- **Cache per setting:**
  - geometry, labels and tables;
  - particle path tables;
  - the operating curve.

  Only particle positions should change per frame.
- **Make optimisers cheap:** reject a candidate with one solve, test a capped margin with 2 extra solves, and
  bisect only when needed.
- On a pump curve:
  - use a fast root-finder (Illinois / regula falsi, about 6 solves);
  - rank candidates at fixed flow, then re-check a short list on the curve, and say it is near-optimal.

## Charts and tables

- **Operating-window chart:** `XYChartView`. The x axis is the control variable. Plot the response line, the
  limit lines (dashed) and a "you are here" marker.
  - A single valid point between NaNs is **not drawn**: use 3 points.
  - A white marker on the white background is invisible.
  - `SeriesPlotCorner=[name,"1"]` puts a series on the right axis.
- **Spreadsheet view:** port 1 table. Set `HiddenColumnLabels` for clutter.
- **Layout:** split left|right first, then top|bottom. Splitting an already split cell errors ("already
  split").
- **Batch layout PNGs** may render the SpreadSheetView empty. Verify the real GUI with a background
  screenshot.

## Cosmetics that matter

- **Camera:**
  - the first `Render()` resets the camera, so set yours afterwards;
  - fit from bounds and the pane's aspect ratio (`ResetCamera` fits a sphere and wastes wide views);
  - in the GUI, fit **after** the layout split, using `view.ViewSize`.
- **Colour ranges:** `ColorBy()` rescales the LUT. Set the range and `AutomaticRescaleRangeMode="Never"`
  **after** it.
- **Fonts:** batch screenshot fonts scale with resolution. Use a smaller batch font size and a larger GUI one.
- **Labels:** 3D text (`vtkVectorText`) placed clear of flanges and gauges, with leader lines for probes.

## CFD viewer (OpenFOAM results)

- **Reader:** `OpenFOAMReader`.
  - Set `Createcelltopointfiltereddata = 1` (cell data only by default in PV 6).
  - Use the mean fields (`pMean`, `UMean`, `alphaMean.<phase>`) after the averaging start.
- **Calculator:** ExprTk needs dotted names quoted: `'"alpha.solids"*4200'`.
- **Views:**
  - top: mid-plane slice coloured by pressure with streamlines (seed both inlets, `IntegrationDirection
    FORWARD`);
  - bottom: a derived quantity (density, concentration);
  - right: the station table;
  - linked cameras.

## Launching for the user

- **Restarting ParaView:** quit it, poll `pgrep`, and if a modal dialog (the Welcome window) blocks the quit,
  `pkill -TERM`. Then `open -a`.
- **Find the newest install:** `ls -d /Applications/ParaView*.app | sort -V | tail -1`. Never hard-code a
  version.
- **Before showing:**
  - default to a healthy operating point;
  - press Play;
  - do not touch the window while the user presents.
