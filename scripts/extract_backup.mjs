#!/usr/bin/env node
/**
 * Extract an Auteur Script library backup (`auteur-library-backup-*.json`)
 * into individual AuteurEnvelope v0.4.0 JSON files under `ScriptFlow/`.
 *
 * Uses ScriptFlow's canonical `toAuteurEnvelope()` compiler (Node >= 22.6).
 *
 * Usage:
 *   node scripts/extract_backup.mjs [backup1.json ...] [options]
 *
 * Options:
 *   --out-dir <path>         Output directory (default: ScriptFlow/vector-film-extras)
 *   --scriptflow-dir <path>  Path to ScriptFlow repo (default: ../ScriptFlow)
 *   --folder <name>          Only extract scripts matching this backup folder name
 *   --delete-backup          Delete processed backup file(s) after successful write
 *   --dry-run                Preview output paths without writing or deleting files
 */

import fs from 'node:fs';
import path from 'node:path';
import {pathToFileURL} from 'node:url';

const REPO_ROOT = path.resolve(import.meta.dirname, '..');
const DEFAULT_OUT_DIR = path.join(REPO_ROOT, 'ScriptFlow', 'vector-film-extras');
const DEFAULT_SCRIPTFLOW_DIR = process.env.SCRIPTFLOW_DIR || path.resolve(REPO_ROOT, '..', 'ScriptFlow');
const CATALOG_PATH = path.join(REPO_ROOT, 'catalog.json');

/**
 * Converts a scene title into a clean, portable, ASCII-safe kebab-case filename stem.
 * Mirrors `slugifyFilename()` in ScriptFlow's `scriptLibraryCodec.ts`.
 */
function slugifyFilename(title, fallback = 'untitled-scene') {
  const slug = String(title ?? '')
    .normalize('NFKD')
    .replace(/[\u0300-\u036f]/g, '')
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-+|-+$/g, '')
    .slice(0, 64)
    .replace(/-+$/g, '');

  return slug.length > 0 ? slug : fallback;
}

function parseArgs(argv) {
  const opts = {
    inputs: [],
    outDir: DEFAULT_OUT_DIR,
    scriptflowDir: DEFAULT_SCRIPTFLOW_DIR,
    folder: null,
    deleteBackup: false,
    dryRun: false,
  };

  for (let i = 0; i < argv.length; i += 1) {
    const arg = argv[i];
    if (arg === '--out-dir' && argv[i + 1]) {
      opts.outDir = path.resolve(argv[++i]);
    } else if (arg === '--scriptflow-dir' && argv[i + 1]) {
      opts.scriptflowDir = path.resolve(argv[++i]);
    } else if (arg === '--folder' && argv[i + 1]) {
      opts.folder = argv[++i];
    } else if (arg === '--delete-backup') {
      opts.deleteBackup = true;
    } else if (arg === '--dry-run') {
      opts.dryRun = true;
    } else if (arg === '-h' || arg === '--help') {
      console.log(
        'Usage: node scripts/extract_backup.mjs [backup.json ...] [--out-dir <dir>] [--scriptflow-dir <dir>] [--folder <name>] [--delete-backup] [--dry-run]'
      );
      process.exit(0);
    } else if (!arg.startsWith('-')) {
      opts.inputs.push(path.resolve(arg));
    } else {
      throw new Error(`Unknown argument: ${arg}`);
    }
  }

  if (opts.inputs.length === 0) {
    const sfDir = path.join(REPO_ROOT, 'ScriptFlow');
    if (fs.existsSync(sfDir)) {
      for (const name of fs.readdirSync(sfDir).sort()) {
        if (/^auteur-library-backup-.*\.json$/i.test(name)) {
          opts.inputs.push(path.join(sfDir, name));
        }
      }
    }
  }

  return opts;
}

function seedCatalogTitles(titleByRelPath) {
  if (!fs.existsSync(CATALOG_PATH) || titleByRelPath.size === 0) return;
  const catalog = JSON.parse(fs.readFileSync(CATALOG_PATH, 'utf8'));
  const scripts = (catalog.scripts && typeof catalog.scripts === 'object') ? catalog.scripts : {};

  let changed = false;
  for (const [relPath, title] of titleByRelPath.entries()) {
    if (!scripts[relPath]) {
      scripts[relPath] = {title, clip_url: ''};
      changed = true;
    } else if (!scripts[relPath].title) {
      scripts[relPath].title = title;
      changed = true;
    }
  }

  if (changed) {
    catalog.scripts = scripts;
    fs.writeFileSync(CATALOG_PATH, `${JSON.stringify(catalog, null, 2)}\n`, 'utf8');
  }
}

async function main() {
  const opts = parseArgs(process.argv.slice(2));
  if (opts.inputs.length === 0) {
    console.log('No backup files provided or found under ScriptFlow/auteur-library-backup-*.json.');
    return;
  }

  const irPath = path.join(opts.scriptflowDir, 'src', 'core', 'ir.ts');
  if (!fs.existsSync(irPath)) {
    throw new Error(`ScriptFlow compiler not found at ${irPath}. Pass --scriptflow-dir <path>.`);
  }

  const {toAuteurEnvelope} = await import(pathToFileURL(irPath).href);
  if (!opts.dryRun) {
    fs.mkdirSync(opts.outDir, {recursive: true});
  }

  const seededTitles = new Map();
  let totalExtracted = 0;

  for (const backupPath of opts.inputs) {
    if (!fs.existsSync(backupPath)) {
      throw new Error(`Backup file not found: ${backupPath}`);
    }

    const payload = JSON.parse(fs.readFileSync(backupPath, 'utf8'));
    if (payload?.format !== 'auteur-script-library-backup' || !Array.isArray(payload.scripts)) {
      throw new Error(`Invalid Auteur library backup format: ${backupPath}`);
    }

    console.log(`Processing ${path.basename(backupPath)} (${payload.scripts.length} script(s))...`);

    for (const record of payload.scripts) {
      if (opts.folder && String(record.folder ?? '').trim() !== opts.folder) {
        continue;
      }

      const title = String(record.title ?? '').trim();
      const rawText = String(record.rawText ?? '');
      if (!title || !rawText.trim()) {
        console.warn(`  [SKIP] Empty title or rawText for record ${record.id ?? '<unknown>'}`);
        continue;
      }

      const slug = slugifyFilename(title);
      const outPath = path.join(opts.outDir, `${slug}.json`);
      const relPath = path.relative(REPO_ROOT, outPath).replace(/\\/g, '/');
      const envelope = toAuteurEnvelope(rawText);

      if (opts.dryRun) {
        console.log(
          `  [DRY-RUN] ${title} -> ${relPath} (hash=${envelope.snapshotHash}, blocks=${envelope.document.stagingMacroBlocks.length}, beats=${envelope.document.executionMacroBlock.macroStates.length})`
        );
      } else {
        fs.writeFileSync(outPath, `${JSON.stringify(envelope, null, 2)}\n`, 'utf8');
        seededTitles.set(relPath, title);
        console.log(
          `  [OK] ${title} -> ${relPath} (hash=${envelope.snapshotHash}, diagnostics=${envelope.derived.diagnostics.length})`
        );
      }
      totalExtracted += 1;
    }

    if (opts.deleteBackup) {
      if (opts.dryRun) {
        console.log(`  [DRY-RUN] Would delete backup: ${backupPath}`);
      } else {
        fs.unlinkSync(backupPath);
        console.log(`  [DELETED] ${path.basename(backupPath)}`);
      }
    }
  }

  if (!opts.dryRun) {
    seedCatalogTitles(seededTitles);
  }

  console.log(`Done. Extracted ${totalExtracted} blueprint(s).`);
}

main().catch((err) => {
  console.error(`Error: ${err instanceof Error ? err.message : String(err)}`);
  process.exit(1);
});
