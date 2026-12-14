// A smooth coordinate chart carries the analytic trajectories to the picture plane.
const {abs,exp,sin,sqrt,tanh,hypot,sign} = Math;

function position(field, potential, flux) {
  const side = sign(flux);
  const a = field.coreRadius;
  // Inverse of w = z + a²/z on the exterior branch. A horizontal line
  // in the potential plane is an exact constant-stream-function trajectory.
  const real = potential * potential - flux * flux - 4 * a * a;
  const imaginary = 2 * potential * flux;
  const magnitude = hypot(real, imaginary);
  const x = (potential + sign(potential) * sqrt(Math.max(0, (magnitude + real) / 2))) / 2;
  const y = (flux + side * sqrt(Math.max(0, (magnitude - real) / 2))) / 2;

  const lane = side < 0 ? 0 : 1;
  const u = x + field.shear * y;
  const lip = side < 0 ? 0.05 : -0.06;
  const basin = 1 - exp(-Math.pow(abs(u - lip) / field.basinWidths[lane], 3.4));
  const spread = field.basinSpreads[lane] * basin * (1 + 0.48 * tanh(side * u));
  let v = y * (0.67 + 0.28 * tanh((u + 0.08) * 2.2) + 0.30 * basin);
  v += side * spread * tanh(abs(y) / 0.027);
  v += 0.18 * sin(2.5 * u + 0.28) + 0.058 * sin(4.4 * u - 0.85);

  const cosine = sqrt(1 - field.tilt * field.tilt);
  return [field.origin[0] + field.scales[0] * (u*cosine + v*field.tilt),
          field.origin[1] + field.scales[1] * (-u*field.tilt + v*cosine)];
}

// Opposite signed flow on the two sides of the central streamline.
// Its planar velocity is d(position)/dt with d(potential)/dt = -tanh(6*flux).
function velocity(field, potential, flux) {
  const h = 0.0001;
  const before = position(field, potential-h, flux);
  const after  = position(field, potential+h, flux);
  const factor = -tanh(6*flux) / (2*h);
  return [(after[0]-before[0])*factor, (after[1]-before[1])*factor];
}
module.exports = {position, velocity};
