<template>
  <div class="home-page">
    <h1>패키지 여행 목록</h1>
    <div class="search-bar">
      <input v-model="search" placeholder="검색어를 입력하세요" />
      <button @click="fetchTours">검색</button>
    </div>
    <div class="tour-list">
      <PackageTourCard
        v-for="tour in tours"
        :key="tour.id"
        :tour="tour"
      />
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import PackageTourCard from '@/components/PackageTourCard.vue';
import { getPackageTours } from '@/api/package_tour_api';

const tours = ref([]);
const search = ref('');

const fetchTours = async () => {
  const data = await getPackageTours({ q: search.value });
  tours.value = data;
};

onMounted(() => {
  fetchTours();
});
</script>

<style scoped>
.home-page {
  padding: 20px;
}
.search-bar {
  margin-bottom: 20px;
}
.tour-list {
  display: flex;
  flex-wrap: wrap;
  gap: 20px;
}
</style>
