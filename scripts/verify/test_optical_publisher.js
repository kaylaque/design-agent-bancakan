#!/usr/bin/env node
const assert = require('assert');
const fs = require('fs');
const AsyncFunction = Object.getPrototypeOf(async function () {}).constructor;
const source = fs.readFileSync('scripts/penpot/40-publish-optical-asset.js', 'utf8');
const run = new AsyncFunction('penpot', 'penpotUtils', 'storage', source);

function fixture(componentMeta, shapes = []) {
  let uploads = 0;
  const component = componentMeta && {
    id: 'component-1', name: 'optical--knot--rev01',
    getSharedPluginData: (_, key) => componentMeta[key] || '',
    mainInstance: () => ({ id: 'main-1', fills: [], children: [{ fills: [{ fillImage: { id: 'media-1', width: 512, height: 512 } }] }] }),
  };
  const penpot = {
    currentFile: { id: 'file-1' }, currentPage: { id: 'page-1', root: {} },
    library: { local: { components: component ? [component] : [] } },
    uploadMediaData: async () => { uploads++; throw Error('unexpected upload'); },
  };
  const utils = { findShapes: (predicate) => shapes.filter(predicate) };
  const storage = { opticalPublish: { action: 'prepare', assetId: 'knot', revision: 'rev01', sha256: 'a'.repeat(64), width: 512, height: 512, fileId: 'file-1', pageId: 'page-1' } };
  return { penpot, utils, storage, uploads: () => uploads };
}
(async () => {
  const verified = fixture({ sha256: 'a'.repeat(64), status: 'verified' });
  const reused = await run(verified.penpot, verified.utils, verified.storage);
  assert.equal(reused.status, 'reused');
  assert.equal(reused.componentId, 'component-1');
  assert.equal(verified.uploads(), 0);
  const conflict = fixture({ sha256: 'b'.repeat(64), status: 'verified' });
  await assert.rejects(() => run(conflict.penpot, conflict.utils, conflict.storage), /hash/i);
  assert.equal(conflict.uploads(), 0);
  const pending = fixture(null, [{ name: 'optical--knot--rev01', getSharedPluginData: (_, key) => key === 'sha256' ? 'a'.repeat(64) : '' }]);
  await assert.rejects(() => run(pending.penpot, pending.utils, pending.storage), /pending|reconcile/i);
  assert.equal(pending.uploads(), 0);
  console.log('PASS: verified reuse, hash conflict and pending import reconciliation');
})().catch(error => { console.error(error); process.exitCode = 1; });
