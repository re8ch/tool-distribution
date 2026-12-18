import { useDestroy, useRef, useState } from '@doubao-dev/framework';
import { login, navigateBack, postLoginResult, request, showToast } from '@doubao-dev/framework/api';

const token = /^[A-Za-z0-9_-]{43}$/;

export default function DoubaoLoginPage() {
  const [pairing, setPairing] = useState('');
  const [busy, setBusy] = useState(false);
  const closed = useRef(false);
  const running = useRef(false);

  async function finish(code?: string) {
    if (closed.current) return;
    closed.current = true;
    try {
      await postLoginResult(code ? { result: true, code } : { result: false });
    } catch {
      await showToast({ message: '授权结果提交失败，请重新登录。', type: 'error' });
    }
  }

  useDestroy(() => { void finish(); });

  async function connect() {
    if (closed.current || running.current || !token.test(pairing)) return;
    running.current = true;
    setBusy(true);
    setPairing('');
    try {
      const host = await login({ timeout: 30000 });
      if (closed.current) return;
      if (!host.code) throw new Error();
      const response = await request({
        url: 'https://tools.service.re8ch.com/tenant-native/doubao/auth/login',
        method: 'POST',
        header: { 'content-type': 'application/json' },
        data: { app_id: 'db_app_9kIh7uE', login_code: host.code, pairing_code: pairing },
      });
      if (closed.current) return;
      const code = (response.data as { code?: unknown } | null)?.code;
      if (response.statusCode !== 200 || typeof code !== 'string' || !token.test(code)
          || code === pairing || code === host.code) throw new Error();
      await finish(code);
    } catch {
      if (closed.current) return;
      await finish();
      await showToast({ message: '连接失败，请重新生成配对码后再试。', type: 'error' });
    }
    await navigateBack();
  }

  return (
    <view style={{ padding: '24px' }}>
      <navigation-bar title="连接 Re8ch" back={false} />
      <text>登录 auth.re8ch.com，打开「AI 工具」→「租户工具」→「豆包」，生成并复制配对码。</text>
      <text>仅使用本人生成的配对码。连接后，豆包可调用你获准使用的租户工具，包括切换组织。</text>
      <input type="password" placeholder="粘贴 5 分钟内有效的配对码" disabled={busy}
        value={pairing} onInput={(event) => setPairing(event.detail.value.trim())} />
      <button text="确认连接" type="primary" disabled={busy || !token.test(pairing)} loading={busy} onClick={connect} />
      <button text="取消" disabled={busy} onClick={async () => { await finish(); await navigateBack(); }} />
    </view>
  );
}
