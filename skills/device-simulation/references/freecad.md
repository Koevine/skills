# FreeCAD: the real product, measurements, BOM, drawings, design review

Run headless with `PYTHONDONTWRITEBYTECODE=1 /Applications/FreeCAD.app/Contents/Resources/bin/freecadcmd script.py`
(pass inputs through env vars). Deliver from the GUI: `open -a FreeCAD --args build.py`.

## Structure that works

- **One `Params` spreadsheet** holds every design variable (aliases, mm and degrees, a meaning column), plus
  derived rows that double as checks (area ratios, L/D, clearances), an **Operating point** block and a
  **Performance** block. A macro fills the Performance block from the calibrated physics model.
- **CFD fluid domain group:** parametric primitives bound by expressions (`obj.setExpression("Radius",
  "Params.D / 2")`). Ctrl+R rebuilds the passage. It is exactly the OpenFOAM geometry.
- **Product groups:** one per subassembly (inlet spool, insert, body, tube, outlet, valves, hopper/tank,
  bolting and gaskets, gauges, skid and supports), plus a hidden **Section view** group of cut copies of every
  pressure part. Build them with plain `Part.Feature` shapes from a script, and rebuild after a Params edit
  with a macro.
- **Parts library module** (`parts.py`): one builder per standard part, each from a dimension table, built
  along +z at the origin and placed with one `place(shape, origin, axis, spin)` helper.

## Accurate, visible measurements (mandatory)

- Take dimensions from the standard, never by eye:
  - pipe: ASME B36.10 schedules (OD and wall);
  - flanges: ASME B16.5 (OD, thickness, raised face, bolt circle, bolt count and size, hub);
  - studs and nuts: ASME B18.2.1/.2 (heavy hex across-flats, thickness, thread pitch);
  - gaskets: ASME B16.21;
  - valves: API 609 face-to-face;
  - gauges: EN 837 / ASME B40.100 dial sizes;
  - structural steel: C-channel and angle tables.
- **Spec property group on every part** (shown when the part is clicked):
  ```python
  for name, typ, val in (("Standard", "App::PropertyString", std), ("Material", "App::PropertyString", mat),
                         ("KeyDimensions", "App::PropertyString", "across flats 26.99 mm (1-1/16 in), thickness 15.48 mm"),
                         ("OverallSize", "App::PropertyString", f"{bb.XLength:.1f} x {bb.YLength:.1f} x {bb.ZLength:.1f} mm"),
                         ("Mass_kg", "App::PropertyFloat", round(shape.Volume * 1e-9 * density, 2))):
      if not hasattr(obj, name):
          obj.addProperty(typ, name, "Spec", "")
      setattr(obj, name, val)
  ```
  After saving, verify that the FCStd contains it: `unzip -p file.FCStd Document.xml | grep -c KeyDimensions`.
- **Stud lengths** come from the joint stack-up: both flange thicknesses with raised faces, gaskets, any
  clamped insert, two nuts, and 3 threads protruding each side. Round up to the next 1/4 in. Record each
  joint's grip and print the lengths in the BOM.

## Real-product rules learned the hard way

- **Run an automated clash check after every build:** pairwise `a.Shape.common(b.Shape).Volume` with a
  bounding-box prefilter. Treat intended overlaps (welds, threads, nuts on studs) as known. Investigate every
  other overlap. Real findings it gave:
  - nuts with no room to fit;
  - a gauge inside a flange;
  - a pipe support on a hub;
  - a flange bore leaving a step in the flow;
  - lugs hitting legs.
- **If parts won't fit, move the joints, not the flow passage.** Extend an insert with a straight barrel, or
  cast the start of a cone into the body, so the CFD domain stays valid.
- **Valve levers follow industry convention:** the lever is parallel to the disc (along the flow = open), on
  the operator side.
- Include what a real unit has: drain plug, gauge bosses, wear parts (replaceable nozzle insert, throat
  sleeve), lifting lugs, operator platform or steps, supports with U-bolts, a skid.

## BOM, drawing, design review (generate from the model, never by hand)

- **BOM:**
  - one line per purchased or fabricated item (a valve is one line, not six bodies);
  - standard, size, quantity, estimated mass from volume × density;
  - write a `BOM` spreadsheet in the document **and** a CSV.
- **Drawing (headless TechDraw):**
  - `TechDraw.projectToSVG(shape, direction)` per view, composed into your own SVG sheet (A2/A3, title block,
    third-angle views, overall dimensions, BOM table, a 1:5 section through the working part);
  - `TechDraw.writeDXFPage` for CAD users;
  - mark it NOT FOR FABRICATION.
  - **Pitfall:** each projection direction has its own 2D frame, and the SVG group carries its own
    `scale(1,-1)`. Measure the frame with a test shape that has known +x, +y and +z bars before placing views.
    The frames found were top (X,−Y), front (−Z,−X), end from +x (Z,Y) after the inner flip.
- **Design review** (spreadsheet + CSV, PASS/WARN/FAIL with an action). Fix FAILs in the product, then re-run:
  - pressure rating vs the worst case (pump dead-head with the heaviest fluid at top speed);
  - erosion velocities (jet, throat, discharge) for abrasive service;
  - powder/solids wall angles (at least 60° from horizontal);
  - manual-handling heights (lift height of about 1 m or less, else add a platform);
  - lifting points vs mass;
  - bolting access (the clash check).

## FreeCAD pitfalls

| Symptom | Fix |
|---|---|
| "Unit mismatch" in an expression | spreadsheet cells are unitless (mm implied): never mix in `1 mm` literals |
| `freecadcmd file.py` returns 0 although the script failed | grep the output for `Exception while processing file`; print a flushed RESULT line |
| Headless-saved FCStd opens with everything invisible | build or save from the GUI (`open -a FreeCAD --args build.py`) and set Visibility explicitly |
| `saveImage` gives a blank image / the Start page covers the model | do view work in `QtCore.QTimer.singleShot(2500, fn)`: close the Start page, `viewIsometric(); fitAll()` |
| Model looks sideways | FreeCAD is z-up: build vertical parts along +z |
| f-string with `\"` fails in FreeCAD's Python 3.11 | precompute the attribute string outside the f-string |
| `.FCBak` clutter | git-ignore `*.FCBak` |
| ParaView needs the product | export one STL per colour in metres, rotated to ParaView axes (x flow, y up), with the front half cut away so the flow stays visible; moving parts (valve discs, levers) as separate meshes with their pivot in a JSON manifest |
