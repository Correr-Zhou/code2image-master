// All driver spans and balance connectors use this one cumulative series.
function reconcile(accounts) {
  const points = [{ name: 'Budget', kind: 'total', from: 0, to: accounts.budget, amount: accounts.budget }];
  let balance = accounts.budget;
  for (const { name, delta } of accounts.drivers) {
    if (!Number.isFinite(delta)) throw new Error('Invalid driver: ' + name);
    const next = balance + delta;
    points.push({ name, kind: 'driver', from: balance, to: next, amount: delta });
    balance = next;
  }
  if (!Number.isFinite(balance) || Math.abs(accounts.actual - balance) > 0.000001)
    throw new Error('Actual operating profit must equal budget plus all signed variances.');
  points.push({ name: 'Actual', kind: 'total', from: 0, to: balance, amount: balance });
  return points;
}

function sterling(value, signed = true) {
  const prefix = value < 0 ? '−' : (signed && value > 0 ? '+' : '');
  return prefix + '£' + Math.abs(value).toLocaleString('en-GB', { maximumFractionDigits: 3 }) + 'k';
}

module.exports = { reconcile, sterling };
