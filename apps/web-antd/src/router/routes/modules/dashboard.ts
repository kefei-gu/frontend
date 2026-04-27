import type { RouteRecordRaw } from 'vue-router';

import { $t } from '#/locales';

const routes: RouteRecordRaw[] = [
  {
    meta: {
      icon: 'lucide:layout-dashboard',
      order: -1,
      title: $t('page.dashboard.title'),
    },
    name: 'Dashboard',
    path: '/dashboard',
    children: [
      {
        name: 'Overview',
        path: '/overview',
        component: () => import('#/views/dashboard/overview/index.vue'),
        meta: {
          affixTab: true,
          icon: 'lucide:activity',
          title: $t('page.dashboard.overview'),
        },
      },
      {
        name: 'GrowthSimulation',
        path: '/simulation',
        component: () => import('#/views/dashboard/simulation/index.vue'),
        meta: {
          icon: 'lucide:flask-conical',
          title: $t('page.dashboard.simulation'),
        },
      },
      {
        name: 'Comparison',
        path: '/comparison',
        component: () => import('#/views/dashboard/comparison/index.vue'),
        meta: {
          icon: 'lucide:git-compare-arrows',
          title: $t('page.dashboard.comparison'),
        },
      },
      {
        name: 'History',
        path: '/history',
        component: () => import('#/views/dashboard/history/index.vue'),
        meta: {
          icon: 'lucide:history',
          title: $t('page.dashboard.history'),
        },
      },
    ],
  },
];

export default routes;
