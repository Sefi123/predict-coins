// The Nest app, shared by the Mac server (main.ts) and the Vercel function (api/index.js).
import 'reflect-metadata';
import { NestFactory } from '@nestjs/core';
import type { NestExpressApplication } from '@nestjs/platform-express';
import type { NextFunction, Request, Response } from 'express';

import { apiModule } from './api.js';
import type { Store } from './store.js';

export async function createApp(store: Store) {
  const app = await NestFactory.create<NestExpressApplication>(apiModule(store), {
    cors: { origin: true, methods: ['GET'] }, // browsers only read; the token-protected writes come from the jobs
    logger: ['error', 'warn'],
  });
  app.useBodyParser('json', { limit: '4mb' }); // Vercel caps request bodies at 4.5 MB
  app.disable('x-powered-by');
  app.use((_req: Request, res: Response, next: NextFunction) => {
    res.setHeader('X-Content-Type-Options', 'nosniff');
    res.setHeader('Referrer-Policy', 'no-referrer');
    next();
  });
  return app;
}
