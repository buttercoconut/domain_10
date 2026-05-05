import { createRouter, createWebHistory } from 'vue-router';
import PackageTourList from '@/components/PackageTourList.vue';
import PackageTourDetail from '@/components/PackageTourDetail.vue';

const routes = [
  { path: '/', name: 'Home', component: PackageTourList },
  { path: '/tours/:id', name: 'TourDetail', component: PackageTourDetail, props: true },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

export default router;
