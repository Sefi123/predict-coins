// HTTP API. Reads are public (the app has no sign-in); writes need the API_TOKEN that only the jobs have.
import {
  BadGatewayException,
  BadRequestException,
  Body,
  type CanActivate,
  Controller,
  type ExecutionContext,
  Get,
  Header,
  Inject,
  Injectable,
  Module,
  NotFoundException,
  Post,
  Query,
  ServiceUnavailableException,
  UseGuards,
} from '@nestjs/common';
import { createHash, timingSafeEqual } from 'node:crypto';
import type { Request } from 'express';

import { Store } from './store.js';

// The CDN answers repeat reads for 60 s, so the app polling every 30 s costs the database ~1 read a minute.
const CACHED = 'public, max-age=0, s-maxage=60, stale-while-revalidate=300';

@Injectable()
export class TokenGuard implements CanActivate {
  canActivate(ctx: ExecutionContext) {
    const token = process.env.API_TOKEN;
    if (!token) return false; // no token configured = no writes at all
    const sent = ctx.switchToHttp().getRequest<Request>().headers.authorization ?? '';
    const digest = (s: string) => createHash('sha256').update(s).digest(); // equal lengths for timingSafeEqual
    return timingSafeEqual(digest(sent), digest(`Bearer ${token}`));
  }
}

@Controller('api')
export class FeedController {
  constructor(@Inject(Store) private readonly store: Store) {}

  @Get('health')
  @Header('Cache-Control', 'no-store')
  async health() {
    return { ok: true, ...(await this.store.stats()) };
  }

  @Get('run')
  @Header('Cache-Control', CACHED)
  async run() {
    const run = await this.store.latestRun();
    if (!run) throw new NotFoundException('No run yet');
    return run;
  }

  @Get('news')
  @Header('Cache-Control', CACHED)
  news(@Query('limit') limit?: string) {
    return this.store.news(Math.min(Math.max(Number(limit) || 300, 1), 1000));
  }

  /** "Analyze now": runs the calls job in the cloud (~1 min) and returns the fresh run. Public but rate-limited. */
  @Post('analyze')
  @Header('Cache-Control', 'no-store')
  async analyze() {
    const jobs = process.env.JOBS_URL;
    const token = process.env.API_TOKEN;
    if (!jobs || !token) throw new ServiceUnavailableException('On-demand analysis is not set up on this server');
    const gate = await this.store.claimAnalyze();
    if (!gate.ok) {
      return { started: false, next_at: new Date(gate.until).toISOString(), run: await this.store.latestRun() };
    }
    try {
      const r = await fetch(`${jobs}/run_calls`, {
        method: 'POST',
        headers: { authorization: `Bearer ${token}` },
        signal: AbortSignal.timeout(280e3),
      });
      if (!r.ok) throw new Error(`jobs answered ${r.status}`);
    } catch (e) {
      // After a timeout the job may still be running, so keep the full gap; other failures may retry in 2 min.
      if ((e as Error).name !== 'TimeoutError') await this.store.failAnalyze();
      throw new BadGatewayException(`Analysis failed: ${(e as Error).message}`);
    }
    return { started: true, run: await this.store.latestRun() };
  }

  @Post('news')
  @UseGuards(TokenGuard)
  async addNews(@Body() rows: unknown) {
    if (!Array.isArray(rows) || rows.length > 2000) throw new BadRequestException('Send an array of up to 2000 headlines');
    return { added: await this.store.addNews(rows) };
  }

  @Post('runs')
  @UseGuards(TokenGuard)
  async putRun(@Body() body: { run_at?: unknown; payload?: unknown }) {
    if (typeof body?.run_at !== 'string' || !body.payload || typeof body.payload !== 'object') {
      throw new BadRequestException('Send { run_at, payload }');
    }
    try {
      await this.store.putRun(body.run_at, body.payload);
    } catch (e) {
      throw new BadRequestException((e as Error).message);
    }
    return { ok: true };
  }
}

export function apiModule(store: Store) {
  @Module({ controllers: [FeedController], providers: [{ provide: Store, useValue: store }, TokenGuard] })
  class ApiModule {}
  return ApiModule;
}
