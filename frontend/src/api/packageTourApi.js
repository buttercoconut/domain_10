export async function fetchPackageTours() {
  const response = await fetch('/api/package-tours');
  if (!response.ok) {
    throw new Error('Failed to fetch package tours');
  }
  return await response.json();
}
