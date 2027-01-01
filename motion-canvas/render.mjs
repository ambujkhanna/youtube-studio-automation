import {chromium} from 'playwright';
import {spawn} from 'node:child_process';
import {copyFile, mkdir, rm, stat} from 'node:fs/promises';
import path from 'node:path';
import {fileURLToPath} from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const outputArg = process.argv.indexOf('--output');
if (outputArg < 0 || !process.argv[outputArg + 1]) {
  throw new Error('Usage: npm run render -- --output <mp4-path>');
}
const target = path.resolve(process.argv[outputArg + 1]);
const generated = path.join(here, 'output', 'rag-overview.mp4');
const port = Number(process.env.MOTION_CANVAS_PORT || 4179);
const url = `http://127.0.0.1:${port}/`;
const server = spawn(process.execPath, [
  path.join(here, 'node_modules/vite/bin/vite.js'), '--host', '127.0.0.1',
  '--port', String(port), '--strictPort',
], {cwd: here, stdio: 'inherit'});
let browser;

async function waitForServer() {
  const deadline = Date.now() + 60000;
  while (Date.now() < deadline) {
    if (server.exitCode !== null) throw new Error(`Vite exited with code ${server.exitCode}`);
    try {
      const response = await fetch(url);
      if (response.ok) return;
    } catch {}
    await new Promise(resolve => setTimeout(resolve, 500));
  }
  throw new Error('Timed out waiting for the Motion Canvas editor');
}

try {
  await rm(generated, {force: true});
  await mkdir(path.dirname(target), {recursive: true});
  await waitForServer();
  browser = await chromium.launch({headless: true, args: ['--no-sandbox', '--disable-dev-shm-usage']});
  const page = await browser.newPage({viewport: {width: 1280, height: 1600}});
  const failures = [];
  page.on('pageerror', error => failures.push(error.message));
  page.on('console', message => {if (message.type() === 'error') failures.push(message.text());});
  await page.goto(url, {waitUntil: 'domcontentloaded', timeout: 60000});
  await page.waitForTimeout(700);

  const numbers = page.locator('input[type="number"]');
  await numbers.nth(2).fill('1080');
  await numbers.nth(2).press('Enter');
  await numbers.nth(3).fill('1920');
  await numbers.nth(3).press('Enter');
  await page.locator('select').nth(0).selectOption('0');
  await page.locator('select').nth(2).selectOption('0');
  await page.locator('select').nth(5).selectOption('1');

  console.log('Starting 1080x1920 Motion Canvas preview render');
  await page.locator('button').filter({hasText: 'RENDER'}).click();
  const deadline = Date.now() + 240000;
  while (Date.now() < deadline) {
    const body = await page.locator('body').innerText();
    try {
      const size = (await stat(generated)).size;
      if (!body.includes('ABORT') && size > 1000) break;
    } catch {}
    await page.waitForTimeout(1000);
  }
  const size = (await stat(generated)).size;
  if (size < 10000) throw new Error(`Render output is unexpectedly small (${size} bytes)`);
  if (failures.length) throw new Error(`Browser errors: ${failures.join('\n')}`);
  await copyFile(generated, target);
  console.log(`Motion Canvas preview saved: ${target} (${size} bytes)`);
} finally {
  if (browser) await browser.close();
  server.kill('SIGTERM');
}
