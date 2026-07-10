const chartInstances = {};
const baseChartOptions = {
  responsive: true,
  maintainAspectRatio: false,
  layout: { padding: { top: 6, right: 6, bottom: 6, left: 6 } },
};

function ensureCanvas(canvasId) {
  const canvas = document.getElementById(canvasId);
  if (!canvas) return null;
  return canvas.getContext('2d');
}

function destroyChart(id) {
  if (chartInstances[id]) {
    chartInstances[id].destroy();
    delete chartInstances[id];
  }
}

function createBarChart(id, labels, values, label, color = '#34b6ff') {
  const ctx = ensureCanvas(id);
  if (!ctx) return;
  destroyChart(id);
  chartInstances[id] = new Chart(ctx, {
    type: 'bar',
    data: {
      labels,
      datasets: [{ label, data: values, backgroundColor: color, borderRadius: 8 }],
    },
    options: {
      ...baseChartOptions,
      plugins: { legend: { display: false } },
      scales: { y: { beginAtZero: true, ticks: { color: '#8da0c1' } }, x: { ticks: { color: '#8da0c1' } } },
    },
  });
}

function createHorizontalBarChart(id, labels, values, label) {
  const ctx = ensureCanvas(id);
  if (!ctx) return;
  destroyChart(id);
  chartInstances[id] = new Chart(ctx, {
    type: 'bar',
    data: {
      labels,
      datasets: [{ label, data: values, backgroundColor: ['#34b6ff', '#4bf2d7', '#71b7ff', '#98b2ff', '#5ee2c5', '#80d4ff', '#6d9eff', '#4bd4ff', '#39c0f0', '#50d6c8'], borderRadius: 8 }],
    },
    options: {
      indexAxis: 'y',
      ...baseChartOptions,
      plugins: { legend: { display: false } },
      scales: { x: { beginAtZero: true, ticks: { color: '#8da0c1' } }, y: { ticks: { color: '#8da0c1' } } },
    },
  });
}

function createDoughnutChart(id, labels, values, colors) {
  const ctx = ensureCanvas(id);
  if (!ctx) return;
  destroyChart(id);
  chartInstances[id] = new Chart(ctx, {
    type: 'doughnut',
    data: { labels, datasets: [{ data: values, backgroundColor: colors }] },
    options: { ...baseChartOptions, plugins: { legend: { position: 'bottom', labels: { color: '#8da0c1' } } } },
  });
}

function createLineChart(id, labels, values, label) {
  const ctx = ensureCanvas(id);
  if (!ctx) return;
  destroyChart(id);
  chartInstances[id] = new Chart(ctx, {
    type: 'line',
    data: { labels, datasets: [{ label, data: values, borderColor: '#34b6ff', tension: 0.35, fill: false }] },
    options: {
      ...baseChartOptions,
      plugins: { legend: { display: false } },
      scales: { y: { beginAtZero: true, ticks: { color: '#8da0c1' } }, x: { ticks: { color: '#8da0c1' } } },
    },
  });
}

function createRadarChart(id, labels, values) {
  const ctx = ensureCanvas(id);
  if (!ctx) return;
  destroyChart(id);
  chartInstances[id] = new Chart(ctx, {
    type: 'radar',
    data: { labels, datasets: [{ label: 'Score', data: values, borderColor: '#34b6ff', backgroundColor: 'rgba(52, 182, 255, 0.18)' }] },
    options: { ...baseChartOptions, plugins: { legend: { display: false } } },
  });
}
