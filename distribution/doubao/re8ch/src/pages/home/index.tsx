export default function Home() {
  return (
    <view>
      <navigation-bar title="Re8ch" back={false} />
      <scroll-view scroll-orientation="vertical" enable-scroll={true}>
        <text>Re8ch</text>
        <text>连接当前组织获准的云服务、BYOC、可观测性、运行时镜像仓库和 Agent Directory。</text>
        <text>请先完成账号授权；切换组织后，应用会重新读取能力和动态 Skill。</text>
      </scroll-view>
    </view>
  );
}
