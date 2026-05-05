<template>
  <div>
    <h1>Package Tours</h1>
    <ul>
      <li v-for="tour in tours" :key="tour.id">
        <router-link :to="{ name: 'TourDetail', params: { id: tour.id } }">
          {{ tour.name }} - ${{ tour.price }}
        </router-link>
      </li>
    </ul>
  </div>
</template>

<script>
import { getPackageTours } from '@/api/packageTour';
export default {
  name: 'PackageTourList',
  data() {
    return { tours: [] };
  },
  async created() {
    const res = await getPackageTours();
    this.tours = res.data;
  },
};
</script>
