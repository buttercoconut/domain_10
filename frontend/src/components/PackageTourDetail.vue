<template>
  <div>
    <h1>{{ tour.name }}</h1>
    <p>{{ tour.description }}</p>
    <p>Price: ${{ tour.price }}</p>
    <h2>Itinerary</h2>
    <ul>
      <li v-for="it in tour.itineraries" :key="it.day">
        Day {{ it.day }}: {{ it.activity }}
      </li>
    </ul>
  </div>
</template>

<script>
import { getPackageTour } from '@/api/packageTour';
export default {
  name: 'PackageTourDetail',
  data() {
    return { tour: {} };
  },
  async created() {
    const id = this.$route.params.id;
    const res = await getPackageTour(id);
    this.tour = res.data;
  },
};
</script>
