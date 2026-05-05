<template>
  <div class="home-view">
    <h1>패키지 여행 리스트</h1>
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
import { onMounted } from 'vue'
import { useStore } from 'vuex'
import PackageTourCard from '@/components/PackageTourCard.vue'

const store = useStore()
const tours = store.getters.allTours

onMounted(() => {
  store.dispatch('fetchTours')
})
</script>

<style scoped>
.home-view {
  padding: 20px;
}
.tour-list {
  display: flex;
  flex-wrap: wrap;
}
</style>