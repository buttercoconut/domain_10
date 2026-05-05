import axios from 'axios';

const API_BASE = process.env.VUE_APP_API_BASE || 'http://localhost:8000/api';

export const getPackageTours = async (query = {}) => {
  const params = new URLSearchParams(query).toString();
  const url = `${API_BASE}/package_tours?${params}`;
  const response = await axios.get(url);
  return response.data;
};

export const getPackageTourById = async (id) => {
  const url = `${API_BASE}/package_tours/${id}`;
  const response = await axios.get(url);
  return response.data;
};

export const createBooking = async (bookingData) => {
  const url = `${API_BASE}/bookings`;
  const response = await axios.post(url, bookingData);
  return response.data;
};
