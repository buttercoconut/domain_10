<template>
  <div class="container mt-4">
    <h1 class="mb-4">패키지 여행 리스트</h1>
    <div class="row">
      <PackageTourCard
        v-for="tour in tours"
        :key="tour.id"
        :tour="tour"
      />
    </div>
    <nav aria-label="Page navigation" class="mt-4">
      <ul class="pagination justify-content-center">
        <li class="page-item" :class="{ disabled: currentPage === 1 }">
          <a class="page-link" href="#" @click.prevent="changePage(currentPage - 1)">Previous</a>
        </li>
        <li
          v-for="page in totalPages"
          :key="page"
          class="page-item"
          :class="{ active: page === currentPage }"
        >
          <a class="page-link" href="#" @click.prevent="changePage(page)" >{{ page }}</a>
        </li>
        <li class="page-item" :class="{ disabled: currentPage === totalPages }">
          <a class="page-link" href="#" @click.prevent="changePage(currentPage + 1)">Next</a>
        </li>
      </ul>
    </nav>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import PackageTourCard from '@/components/PackageTourCard.vue';
import { fetchTours } from '@/api/package_tour_api.js';

const route = useRoute();
const router = useRouter();

const tours = ref([]);
const currentPage = ref(parseInt(route.query.page) || 1);
const pageSize = 8;
const totalPages = ref(1);

const loadTours = async () => {
  const data = await fetchTours({ page: currentPage.value, pageSize });
  tours.value = data.tours;
  totalPages.value = Math.ceil(data.total / pageSize);
};

const changePage = (page) => {
  if (page < 1 || page > totalPages.value) return;
  router.push({ query: { ...route.query, page } });
};

watch(() => route.query.page, (newPage) => {
  currentPage.value = parseInt(newPage) || 1;
  loadTours();
});

onMounted(() => {
  loadTours();
});
</script>

<style scoped>
.container {
  max-width: 1200px;
}
</style>