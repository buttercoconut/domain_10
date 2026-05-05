<template>
  <div class="package-tour">
    <h1>Package Tours</h1>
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
import PackageTourCard from '../components/PackageTourCard.vue';
import { fetchPackageTours } from '../api/package_tour_api';

const tours = ref([]);

onMounted(async () => {
  tours.value = await fetchPackageTours();
});
</script>

<style scoped>
.package-tour {
  padding: 1rem;
}
.tour-list {
  display: flex;
  flex-wrap: wrap;
  gap: 1rem;
}
</style>
