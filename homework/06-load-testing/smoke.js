import { check, sleep } from 'k6';
import http from 'k6/http';

export default function () {
  const res = http.get('http://127.0.0.1:3333/api/quotes', { redirects: 0 });
  check(res, {
    'quotes: HTTP 200': (r) => r.status === 200,
    'quotes: non-empty array': (r) => {
      try {
        const quotes = r.json('quotes');
        return Array.isArray(quotes) && quotes.length > 0;
      } catch {
        return false;
      }
    },
  });
  sleep(0.4);
}
