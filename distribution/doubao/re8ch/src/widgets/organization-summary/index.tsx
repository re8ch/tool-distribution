import { useViewData } from '@doubao-dev/framework';
import { ContentCard, type ContentCardItem } from '@doubao-dev/template';

type OrganizationSummary = {
  activeOrganization?: string;
  summary?: string;
};

export default function OrganizationSummaryWidget() {
  const data = useViewData<OrganizationSummary>();
  const items: ContentCardItem[] = [
    {
      key: 'active-organization',
      title: data?.activeOrganization ?? '当前 Re8ch 组织',
      subtitle: data?.summary ?? '请在对话中查询当前组织能力。',
    },
    {
      key: 'refresh-context',
      title: '组织上下文',
      subtitle: '切换组织后请重新查询能力、Agent Directory 和动态 Skill。',
    },
  ];

  return <ContentCard items={items} />;
}
