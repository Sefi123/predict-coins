// Local server (Mac): the JSON API under /api, plus the exported web app (app/dist) on every other path.
// In the cloud, api/index.js runs the same app as a Vercel function and Vercel serves the web app.
import type { NextFunction, Request, Response } from 'express';
import { existsSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

import { createApp } from './app.js';
import { kvFromEnv, Store } from './store.js';

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '../..'); // server/dist -> project folder
if (existsSync(join(ROOT, '.env'))) process.loadEnvFile(join(ROOT, '.env')); // API_TOKEN, API_PORT
const WEB = join(ROOT, 'app', 'dist');

const app = await createApp(new Store(kvFromEnv(join(ROOT, 'server', 'data', 'kv.json'))));
if (existsSync(join(WEB, 'index.html'))) {
  app.useStaticAssets(WEB);
  // Single-page app: /coin/TAO and other app routes all load index.html, the app's router takes it from there.
  app.use((req: Request, res: Response, next: NextFunction) =>
    req.method === 'GET' && !req.path.startsWith('/api') && !/\.\w+$/.test(req.path) ? res.sendFile(join(WEB, 'index.html')) : next(), // a missing file stays a 404
  );
}

const port = Number(process.env.API_PORT) || 8095;
await app.listen(port, '0.0.0.0'); // 0.0.0.0 so a phone on the same Wi-Fi can reach it during development
console.log(`API on http://localhost:${port}/api  ·  web app ${existsSync(WEB) ? 'served from app/dist' : 'not built yet'}`);
