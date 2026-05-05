<template>
  <div class="package-list">
    <PackageTourCard v-for="tour in tours" :key="tour.id" :tour="tour" />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import PackageTourCard from './PackageTourCard.vue';
import { getPackageTours } from '../api/packageTourApi';

const tours = ref([]);

onMounted(async () => {
  const response = await getPackageTours();
  tours.value = response.data;
});
</script>

<style scoped>
.package-list {
  display: flex;
  flex-wrap: wrap;
  gap: 16px;
}
</style>