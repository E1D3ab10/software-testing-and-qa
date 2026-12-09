import { check, fail, sleep } from 'k6';
import exec from 'k6/execution';
import http from 'k6/http';
import { Gauge } from 'k6/metrics';

const BASE = 'http://127.0.0.1:3333';
const STAGE_SECONDS = 25;
const levels = (__ENV.LEVELS || '4,48,96,192,384').split(',').map(Number);
if (levels.length !== 5 || levels.some((n, i) =>
  !Number.isInteger(n) || n < 4 || n % 4 !== 0 || (i > 0 && n <= levels[i - 1]))) {
  throw new Error('LEVELS must list five increasing positive multiples of four');
}

const profileStart = new Gauge('profile_start_ms');
const slo = {
  http_req_duration: ['p(95)<150', 'p(99)<300'],
  http_req_failed: ['rate<0.01'],
  checks: ['rate>0.99'],
};
const thresholds = { ...slo };
for (let stage = 1; stage <= levels.length; stage++) {
  for (const [metric, rules] of Object.entries(slo)) {
    thresholds[`${metric}{stage:${stage}}`] = rules;
  }
}

function scenario(name, share) {
  const stages = [];
  for (const level of levels) {
    const target = level * share;
    stages.push({ duration: '0s', target }, { duration: `${STAGE_SECONDS}s`, target });
  }
  return {
    executor: 'ramping-vus',
    exec: name,
    startVUs: levels[0] * share,
    stages,
    gracefulStop: '5s',
  };
}

export const options = {
  scenarios: { readers: scenario('read', 0.75), writers: scenario('write', 0.25) },
  thresholds,
  summaryTrendStats: ['med', 'p(95)', 'p(99)'],
};

function stageNow() {
  const elapsed = Date.now() - exec.scenario.startTime;
  return 1 + Math.floor(elapsed / (STAGE_SECONDS * 1000));
}

function request(method, path, endpoint, expected, validBody, payload, token, setupRequest = false) {
  const stage = setupRequest ? 'setup' : String(stageNow());
  if (!setupRequest && Number(stage) > levels.length) return null;

  const tags = { endpoint, stage };
  const headers = { 'Content-Type': 'application/json' };
  if (token) headers.Authorization = `Token ${token}`;
  const res = http.request(method, BASE + path, payload ? JSON.stringify(payload) : null, {
    headers, tags, redirects: 0, timeout: '4s', responseCallback: http.expectedStatuses(expected),
  });
  let data;
  try {
    data = res.json();
  } catch {
    data = null;
  }
  const passed = check(res, {
    [`${endpoint}: HTTP ${expected}`]: (r) => r.status === expected,
    [`${endpoint}: response body`]: () => !!data && validBody(data),
  }, tags);
  return passed ? data : null;
}

function positiveId(n) {
  return Number.isInteger(n) && n > 0;
}

function validRating(r) {
  return r && positiveId(r.id) && positiveId(r.pizza_id) &&
    Number.isInteger(r.stars) && r.stars >= 1 && r.stars <= 5;
}

function randomInt(min, max) {
  return min + Math.floor(Math.random() * (max - min + 1));
}

export function setup() {
  const suffix = Date.now().toString(36) + randomInt(10000, 99999);
  const credentials = { username: 'k6-' + suffix, password: 'local-' + suffix };
  const user = request('POST', '/api/users', 'register', 201,
    (b) => positiveId(b.id) && b.username === credentials.username, credentials, null, true);
  if (!user) fail('QuickPizza registration failed');
  const login = request('POST', '/api/users/token/login', 'login', 200,
    (b) => typeof b.token === 'string' && b.token.length > 0, credentials, null, true);
  if (!login) fail('QuickPizza login failed');
  return { token: login.token };
}

function recordStart() {
  if (exec.scenario.iterationInTest === 0) profileStart.add(exec.scenario.startTime);
}

export function read({ token }) {
  recordStart();
  request('GET', '/api/quotes', 'quotes', 200,
    (b) => Array.isArray(b.quotes) && b.quotes.length > 0 && typeof b.quotes[0] === 'string');
  request('GET', '/api/ratings', 'ratings_read', 200,
    (b) => Array.isArray(b.ratings) && b.ratings.every(validRating), null, token);
  sleep(0.32 + Math.random() * 0.16);
}

export function write({ token }) {
  recordStart();
  const restrictions = {
    maxCaloriesPerSlice: randomInt(400, 1200),
    mustBeVegetarian: Math.random() < 0.5,
    minNumberOfToppings: 2,
    maxNumberOfToppings: randomInt(2, 6),
  };
  const body = request('POST', '/api/pizza', 'pizza', 200,
    (b) => b.pizza && positiveId(b.pizza.id) && typeof b.pizza.name === 'string',
    restrictions, token);
  if (body) {
    const rating = { pizza_id: body.pizza.id, stars: randomInt(1, 5) };
    request('POST', '/api/ratings', 'ratings_write', 201,
      (b) => validRating(b) && b.pizza_id === rating.pizza_id && b.stars === rating.stars,
      rating, token);
  }
  sleep(0.32 + Math.random() * 0.16);
}
