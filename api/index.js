// Vercel function: every /api/* request (except /api/jobs/*) runs the Nest app from server/.
import { createApp } from '../server/dist/app.js';
import { kvFromEnv, Store } from '../server/dist/store.js';

const ready = (async () => {
  const app = await createApp(new Store(kvFromEnv('/tmp/kv.json'))); // Upstash in production; /tmp only if unset
  await app.init();
  return app.getHttpAdapter().getInstance(); // the Express app: a plain (req, res) handler
})();

export default async function handler(req, res) {
  (await ready)(req, res);
}
