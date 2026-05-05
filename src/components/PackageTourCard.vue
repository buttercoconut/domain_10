<template>
  <div class="package-card">
    <img :src="tour.image" alt="{{ tour.name }}" class="package-image" />
    <h3>{{ tour.name }}</h3>
    <p>{{ tour.shortDescription }}</p>
    <p class="price">{{ formatPrice(tour.price) }}</p>
    <router-link :to="{ name: 'PackageTourDetail', params: { id: tour.id } }" class="btn">자세히 보기</router-link>
  </div>
</template>

<script setup>
import { defineProps, computed } from 'vue';

const props = defineProps({
  tour: {
    type: Object,
    required: true,
  },
});

const formatPrice = (price) => {
  return new Intl.NumberFormat('ko-KR', { style: 'currency', currency: 'KRW' }).format(price);
};
</script>

<style scoped>
.package-card {
  border: 1px solid #e0e0e0;
  border-radius: 8px;
  padding: 16px;
  text-align: center;
}
.package-image {
  width: 100%;
  height: 150px;
  object-fit: cover;
  border-radius: 4px;
}
.price {
  font-weight: bold;
  margin-top: 8px;
}
.btn {
  display: inline-block;
  margin-top: 12px;
  padding: 8px 16px;
  background-color: #1976d2;
  color: white;
  border-radius: 4px;
  text-decoration: none;
}
</style>