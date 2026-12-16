# The fast physics model, calibration, prediction tests, advisors

## The model

- **Pure Python stdlib** in one file: it runs unchanged in python3, pvpython and FreeCAD. It provides:
  - `solve(params) -> dict` (every station pressure, velocity and concentration, regime flags);
  - `DEFAULTS`;
  - a `PRODUCT` preset for the real assembly (its extra column heights, valve and fitting losses);
  - helpers (operating window, advisor, wear limit, planners).
- **Self-tests in `__main__`** (`python3 model.py` must print `self-test: True`):
  - analytic limits;
  - conservation (mixture density, mass);
  - trends (more back pressure → less vacuum);
  - each regime boundary;
  - each helper against a hand calculation.
- **Name every regime and give it a message:** good, weak, limited (partial intake, things fill up), backs up,
  air drawn in/cavitating, valve closed (isolated), outlet shut (dead-head), poor mixing.
- **Review every regime boundary for physical meaning.** For example, "backs up → zero intake" was wrong:
  between the safe window and true back-up, the device takes *part* of the feed. A chart of the response
  against the control variable exposes such errors at once.
- **Hidden aspects worth modelling:**
  - pump curve instead of fixed flow (affinity laws; head in m → pressure scales with fluid density);
  - valve opening vs loss coefficient (log-interpolated butterfly K(θ));
  - erosion wear (bore growth → replace limit);
  - mixing length (CoV decays over the mixing-section L/D);
  - fill/overflow times;
  - time-to-target planners using industry formulas.

## Calibration against CFD

- Fit only **identifiable** coefficients. A loss that does not change any monitored pressure under the CFD's
  boundary conditions cannot be fitted: leave it at its default and say so.
- **Reproduce the CFD's boundary conditions while fitting.** If the CFD forces the feed, the model must force
  it too (`force_feed=True`); otherwise the model switches regime and the fit is meaningless.
- Check the fit on synthetic truth first: generate "CFD" numbers from the model with known coefficients and
  confirm that the fit recovers them.
- Calibrate mixing from the CoV along the mixing section. That gives the decay length and the **intercept**
  (how much mixing happened before the section): both matter.
- Save the coefficients in `calibration.json` with provenance (source run, targets, before/after). Every front
  end loads it.
- **Expect the textbook to be wrong for real fluids.** Viscous or yield-stress fluids can raise the losses
  several times, which moves the safe operating window. Report this prominently and update the status
  messages, the advisor and the design review.

## Prediction tests (the honest check)

- Before a CFD run at a new operating point, write the calibrated model's prediction to a file and commit it.
  Compare afterwards, and report the error whichever way it goes.

## Advisors and optimisers

- Search standard sizes only (1/16 in nozzles, 1/8 in throats, catalogue pipes).
- Constrain to what can be built and run:
  - a pump pressure limit;
  - practical area ratios;
  - the same L/D when scaling;
  - wear parts sized new.
- Objective: margin to the nearest limit **capped** at "enough", then lowest power or pressure. Without the
  cap it proposes absurd designs (e.g. needing a 106 psi pump).
- Show the advisor's design as a ghost outline on the model.
