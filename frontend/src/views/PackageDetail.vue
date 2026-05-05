<template>
  <div class="detail-view">
    <h1>패키지 상세 페이지</h1>
    <p>여기에 상세 정보를 표시합니다.</p>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue';
import { useRoute } from 'vue-router';

const route = useRoute();
const packageId = ref(route.params.id);
const packageData = ref(null);

onMounted(async () => {
  // TODO: fetch package data by id
});
</script>

<style scoped>
.detail-view {
  padding: 24px;
}
</style>
