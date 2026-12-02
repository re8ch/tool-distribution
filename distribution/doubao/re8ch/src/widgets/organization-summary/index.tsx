import { useViewData } from '@byted-doubao-apps/framework';

type OrganizationSummary = {
  activeOrganization?: string;
  summary?: string;
};

export default function OrganizationSummaryWidget() {
  const data = useViewData<OrganizationSummary>();

  return (
    <section aria-label="Re8ch 组织摘要">
      <h2>{data?.activeOrganization ?? '当前 Re8ch 组织'}</h2>
      <p>{data?.summary ?? '请在对话中查询当前组织能力。'}</p>
      <small>组织切换后请重新查询能力、Agent Directory 和动态 Skill。</small>
    </section>
  );
}
