const {test} = require('node:test');
const assert = require('node:assert/strict');
const ts = require('typescript');
const fs = require('node:fs');
const vm = require('node:vm');
const source = fs.readFileSync('src/auth/login-page/index.tsx', 'utf8');
const js = ts.transpileModule(source, {compilerOptions: {
  module: ts.ModuleKind.CommonJS, target: ts.ScriptTarget.ES2020,
  jsx: ts.JsxEmit.ReactJSX, jsxImportSource: '@doubao-dev/framework',
}}).outputText;
const pair = 'p'.repeat(43);
const issued = 'i'.repeat(43);
function page(response) {
  const results = [];
  const requests = [];
  let destroy;
  const jsx = (tag, props) => props;
  const sdk = {
    jsx, jsxs: jsx, useDestroy: fn => {destroy = fn;}, useRef: current => ({current}),
    useState: value => [value === '' ? pair : value, () => {}],
    login: async () => ({code: 'host-code'}),
    request: async options => {requests.push(options); return {statusCode: 200, data: {code: response}};},
    postLoginResult: async result => results.push({...result}),
    navigateBack: async () => {}, showToast: async () => {},
  };
  const exports = {};
  vm.runInNewContext(js, {exports, require: () => sdk});
  const children = exports.default().children;
  return {results, requests, destroy, submit: children.at(-2).onClick, cancel: children.at(-1).onClick};
}
test('send only the developer exchange code to the host, once', async () => {
  const p = page(issued);
  await Promise.all([p.submit(), p.submit()]);
  p.destroy();
  assert.deepEqual(p.results, [{result: true, code: issued}]);
  assert.equal(p.requests.length, 1);
  assert.deepEqual({...p.requests[0].data}, {app_id:'db_app_9kIh7uE',login_code:'host-code',pairing_code:pair});
});
test('reject echoed codes and business errors', async () => {
  for (const code of [pair, 'host-code', 40004, undefined]) {
    const p = page(code);
    await p.submit();
    p.destroy();
    assert.deepEqual(p.results, [{result:false}]);
  }
});
test('cancel or close during login sends one refusal and stops the exchange', async () => {
  for (const cancel of [true, false]) {
    const p = page(issued);
    const pending = cancel ? p.cancel() : p.submit();
    p.destroy();
    await pending;
    assert.deepEqual(p.results, [{result:false}]);
    assert.equal(p.requests.length, 0);
  }
});
