<template>
  <div class="container mt-4">
    <h1>{{ tour.name }}</h1>
    <img :src="tour.image" alt="{{ tour.name }}" class="img-fluid mb-3" />
    <p>{{ tour.description }}</p>
    <p><strong>가격:</strong> {{ formatPrice(tour.price) }}</p>
    <router-link to="/" class="btn btn-secondary">목록으로 돌아가기</router-link>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { useRoute } from 'vue-router';
import { fetchTourById } from '@/api/package_tour_api.js';

const route = useRoute();
const tour = ref({});

const formatPrice = (price) => {
  return new Intl.NumberFormat('ko-KR', {
    style: 'currency',
    currency: 'KRW',
  }).format(price);
};

onMounted(async () => {
  const data = await fetchTourById(route.params.id);
  tour.value = data;
});
</script>

<style scoped>
.img-fluid {
  max-height: 400px;
  object-fit: cover;
}
</style>