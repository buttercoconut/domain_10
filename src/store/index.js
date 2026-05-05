import { createStore } from 'vuex';
import { getPackageTours, getPackageTourDetail } from '../api/package_tour_api';

export default createStore({
  state: {
    packageTours: [],
    selectedTour: null,
    loading: false,
  },
  mutations: {
    setPackageTours(state, tours) {
      state.packageTours = tours;
    },
    setSelectedTour(state, tour) {
      state.selectedTour = tour;
    },
    setLoading(state, flag) {
      state.loading = flag;
    },
  },
  actions: {
    async fetchPackageTours({ commit }, query) {
      commit('setLoading', true);
      const data = await getPackageTours(query);
      commit('setPackageTours', data.results);
      commit('setLoading', false);
    },
    async fetchPackageTourDetail({ commit }, id) {
      commit('setLoading', true);
      const tour = await getPackageTourDetail(id);
      commit('setSelectedTour', tour);
      commit('setLoading', false);
    },
  },
  getters: {
    tours(state) {
      return state.packageTours;
    },
    tour(state) {
      return state.selectedTour;
    },
    isLoading(state) {
      return state.loading;
    },
  },
});