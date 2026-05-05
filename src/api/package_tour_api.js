import axios from 'axios';

const API_BASE = process.env.VUE_APP_API_BASE || 'http://localhost:8000/api';

export const getPackageTours = async (query = {}) => {
  const params = {
    page: query.page || 1,
    page_size: query.page_size || 10,
    search: query.search || '',
  };
  const response = await axios.get(`${API_BASE}/package_tours/`, { params });
  return response.data;
};

export const getPackageTourDetail = async (id) => {
  const response = await axios.get(`${API_BASE}/package_tours/${id}/`);
  return response.data;
};

export const createBooking = async (bookingData) => {
  const response = await axios.post(`${API_BASE}/bookings/`, bookingData);
  return response.data;
};

export const getUserBookings = async () => {
  const response = await axios.get(`${API_BASE}/bookings/`);
  return response.data;
};
