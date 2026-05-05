<template>
  <div class="home-view">
    <h1>패키지 여행 목록</h1>
    <div v-if="isLoading">로딩 중...</div>
    <div v-else>
      <PackageTourCard
        v-for="tour in tours"
        :key="tour.id"
        :packageTour="tour"
        @view="viewTour"
      />
    </div>
  </div>
</template>

<script setup>
import { computed, onMounted } from 'vue';
import { useStore } from 'vuex';
import PackageTourCard from '../components/PackageTourCard.vue';

const store = useStore();
const tours = computed(() => store.getters.tours);
const isLoading = computed(() => store.getters.isLoading);

const viewTour = (id) => {
  // 간단히 상세 페이지로 이동 (라우터가 없으므로 콘솔 로그)
  console.log('상세 보기:', id);
};

onMounted(() => {
  store.dispatch('fetchPackageTours', { page: 1, page_size: 10 });
});
</script>

<style scoped>
.home-view {
  padding: 1rem;
}
</style>