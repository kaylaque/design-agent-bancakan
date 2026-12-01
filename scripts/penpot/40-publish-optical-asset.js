// Execute one phase per Penpot call. Caller sets storage.opticalPublish with
// action, assetId, revision, sha256, width, height, fileId and pageId.
// For upload, bytes is a caller-verified Uint8Array. For verify, supply the
// exported main-instance ID and set exportReviewed only after viewing it.
const req = storage.opticalPublish;
if (!req || !['prepare', 'upload', 'construct', 'verify'].includes(req.action)) throw Error('invalid publisher action');
if (!/^[a-z0-9-]+$/.test(req.assetId) || !/^[a-z0-9-]+$/.test(req.revision) || !/^[0-9a-f]{64}$/.test(req.sha256)) throw Error('invalid asset identity');
if (!Number.isInteger(req.width) || !Number.isInteger(req.height) || req.width <= 0 || req.height <= 0) throw Error('invalid source dimensions');
if (penpot.currentFile?.id !== req.fileId || penpot.currentPage?.id !== req.pageId) throw Error('wrong active file or page');
const name = `optical--${req.assetId}--${req.revision}`;
const ns = 'bancakan-optical';
const matches = penpot.library.local.components.filter(c => c.name === name);
if (matches.length > 1) throw Error('duplicate components require reconciliation');
const component = matches[0];
const shapes = penpotUtils.findShapes(s => s.name === name, penpot.currentPage.root);
if (shapes.length > 1 && !component) throw Error('duplicate pending shapes require reconciliation');
const shape = shapes[0];
const meta = (obj, key) => obj.getSharedPluginData(ns, key);
const set = (obj, key, value) => obj.setSharedPluginData(ns, key, String(value));
const imageOf = obj => obj?.fills?.find(fill => fill.fillImage)?.fillImage ||
  obj?.children?.map(imageOf).find(Boolean);
const checkImage = image => {
  if (!image || image.width !== req.width || image.height !== req.height) throw Error('missing media or mismatched dimensions');
  return image;
};
if (component) {
  if (meta(component, 'sha256') !== req.sha256) throw Error('same revision has a different or missing hash');
  const main = component.mainInstance();
  const image = checkImage(imageOf(main));
  if (meta(component, 'status') === 'verified') return { status: 'reused', componentId: component.id, shapeId: main.id, mediaId: image.id };
  if (req.action !== 'verify') throw Error('pending component: reconcile and verify before reuse');
  if (req.exportReviewed !== true || req.exportShapeId !== main.id) throw Error('viewed export of main instance required');
  set(component, 'status', 'verified');
  return { status: 'verified', componentId: component.id, shapeId: main.id, mediaId: image.id };
}
if (shape && meta(shape, 'sha256') !== req.sha256) throw Error('same revision has a different or missing hash');
if (req.action === 'prepare') {
  if (shape) throw Error('pending shape exists: reconcile before retry');
  if (!Number.isFinite(req.x) || !Number.isFinite(req.y)) throw Error('draft position required');
  const draft = penpot.createRectangle();
  draft.name = name;
  draft.resize(req.width, req.height);
  draft.x = req.x; draft.y = req.y;
  draft.fills = [];
  set(draft, 'sha256', req.sha256);
  set(draft, 'assetId', req.assetId);
  set(draft, 'revision', req.revision);
  set(draft, 'status', 'prepared');
  return { status: 'prepared', shapeId: draft.id };
}
if (!shape) throw Error('pending shape not found; prepare first');
if (req.action === 'upload') {
  const existing = imageOf(shape);
  if (existing) return { status: 'uploaded', shapeId: shape.id, mediaId: checkImage(existing).id };
  if (meta(shape, 'uploadAttempted') === 'true') throw Error('upload pending: reconcile before retry');
  if (!(req.bytes instanceof Uint8Array) || !req.bytes.length) throw Error('caller-verified PNG bytes required');
  set(shape, 'uploadAttempted', 'true');
  const media = await penpot.uploadMediaData(name, req.bytes, 'image/png');
  checkImage(media);
  shape.fills = [{ fillOpacity: 1, fillImage: media }];
  set(shape, 'status', 'uploaded');
  return { status: 'uploaded', shapeId: shape.id, mediaId: media.id };
}
if (req.action === 'construct') {
  const image = checkImage(imageOf(shape));
  const created = penpot.library.local.createComponent([shape]);
  if (!created) throw Error('component creation failed; reconcile before retry');
  created.name = name;
  set(created, 'assetId', req.assetId);
  set(created, 'revision', req.revision);
  set(created, 'sha256', req.sha256);
  set(created, 'status', 'draft');
  return { status: 'draft', componentId: created.id, mediaId: image.id };
}
throw Error('component not found; construct first');
