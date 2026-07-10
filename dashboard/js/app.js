async function loadDashboardData() {
  const [overview, modelMetrics, leadPriority, customerSegments, featureImportance, validation] = await Promise.all([
    fetch('data/overview.json').then((r) => r.json()),
    fetch('data/model_metrics.json').then((r) => r.json()),
    fetch('data/lead_priority.json').then((r) => r.json()),
    fetch('data/customer_segments.json').then((r) => r.json()),
    fetch('data/feature_importance.json').then((r) => r.json()),
    fetch('data/validation.json').then((r) => r.json()),
  ]);

  const records = await fetch('data/records.json').then((r) => r.json());
  return { overview, modelMetrics, leadPriority, customerSegments, featureImportance, validation, records };
}

function formatPct(value) {
  return `${Number(value).toFixed(2)}%`;
}

function renderKpis(overview) {
  const grid = document.getElementById('kpi-grid');
  const cards = [
    ['Total Raw Records', overview.kpis.rawRecords],
    ['Cleaned Records', overview.kpis.cleanedRecords],
    ['Overall Subscription Rate', formatPct(overview.kpis.subscriptionRatePct)],
    ['Best Model', overview.kpis.bestModel],
    ['ROC-AUC', overview.kpis.rocAuc],
    ['PR-AUC', overview.kpis.prAuc],
    ['High Priority Leads', overview.kpis.highPriorityLeads],
  ];
  grid.innerHTML = cards.map(([label, value]) => `<div class="kpi"><div class="label">${label}</div><div class="value">${value}</div></div>`).join('');
}

function renderOverview(overview) {
  renderKpis(overview);
  document.getElementById('executiveInsight').textContent = overview.executiveInsight;
  createBarChart('targetDistributionChart', ['No', 'Yes'], [overview.targetDistribution.no, overview.targetDistribution.yes], 'Records', ['#34b6ff', '#4bf2d7']);
  const modelLabels = overview.modelComparison.map((m) => m.name);
  const rocValues = overview.modelComparison.map((m) => m.rocAuc);
  const prValues = overview.modelComparison.map((m) => m.prAuc);
  const modelCtx = document.getElementById('modelComparisonChart').getContext('2d');
  destroyChart('modelComparisonChart');
  chartInstances.modelComparisonChart = new Chart(modelCtx, {
    type: 'bar',
    data: {
      labels: modelLabels,
      datasets: [
        { label: 'ROC-AUC', data: rocValues, backgroundColor: '#34b6ff' },
        { label: 'PR-AUC', data: prValues, backgroundColor: '#4bf2d7' },
      ],
    },
    options: { responsive: true, maintainAspectRatio: false, scales: { y: { beginAtZero: true, ticks: { color: '#8da0c1' } }, x: { ticks: { color: '#8da0c1' } } } },
  });

  createDoughnutChart('priorityDistributionChart', ['High', 'Medium', 'Low'], overview.priorityDistribution.map((segment) => segment.count), ['#34b6ff', '#4bf2d7', '#80a7ff']);
  createBarChart('priorityRateChart', overview.priorityDistribution.map((segment) => segment.name), overview.priorityDistribution.map((segment) => segment.historicalRatePct), 'Observed rate %', ['#34b6ff', '#4bf2d7', '#80a7ff']);
}

function renderModelPerformance(modelMetrics, featureImportance, validation) {
  const metricGrid = document.getElementById('modelMetricGrid');
  const bestModel = modelMetrics.models.find((m) => m.name === modelMetrics.bestModel);
  const metrics = [
    ['Accuracy', `${Number(bestModel.accuracy * 100).toFixed(2)}%`],
    ['Precision', `${Number(bestModel.precision * 100).toFixed(2)}%`],
    ['Recall', `${Number(bestModel.recall * 100).toFixed(2)}%`],
    ['F1', `${Number(bestModel.f1 * 100).toFixed(2)}%`],
    ['ROC-AUC', `${Number(bestModel.roc_auc * 100).toFixed(2)}%`],
    ['PR-AUC', `${Number(bestModel.pr_auc * 100).toFixed(2)}%`],
  ];
  metricGrid.innerHTML = metrics.map(([label, value]) => `<div class="kpi"><div class="label">${label}</div><div class="value">${value}</div></div>`).join('');

  const cmLabels = ['Actual No', 'Actual Yes'];
  const cmValues = [validation.confusionMatrix.actual_no, validation.confusionMatrix.actual_yes];
  createBarChart('confusionChart', cmLabels, cmValues, 'Count', ['#34b6ff', '#4bf2d7']);

  const labels = featureImportance.slice(0, 10).map((item) => item.feature);
  const values = featureImportance.slice(0, 10).map((item) => item.importance);
  createHorizontalBarChart('featureImportanceChart', labels, values, 'Importance');
}

function renderLeadPriority(leadPriority) {
  const cards = document.getElementById('leadPriorityCards');
  cards.innerHTML = leadPriority.segments.map((segment) => `<div class="kpi"><div class="label">${segment.name}</div><div class="value">${segment.count.toLocaleString()}</div><div class="label">Observed rate ${segment.historicalRatePct.toFixed(2)}%</div></div>`).join('');
  document.getElementById('thresholdExplanation').textContent = leadPriority.explanation;
  document.getElementById('recommendationList').innerHTML = leadPriority.recommendations.map((item) => `<li>${item}</li>`).join('');
}

function renderMethodology(validation) {
  document.getElementById('validationSummary').textContent = `${validation.source} • ${validation.dataset} • DOI ${validation.doi}`;
  document.getElementById('validationList').innerHTML = [
    `Rows: ${validation.rows}`,
    `Columns: ${validation.columns}`,
    `Valid target values: ${validation.validTargetValues}`,
    `Duplicate rows detected: ${validation.duplicates}`,
    `Missing NaN values: ${validation.missingValues}`,
    `Schema verification: ${validation.schemaVerification}`,
  ].map((item) => `<li>${item}</li>`).join('');
}

function renderCustomerSection(data, rows) {
  const filters = getSelectedFilters();
  const filteredRows = filterRecords(rows, filters);
  const aggregated = data.customerSegments;
  const chartData = {
    jobRates: aggregated.jobRates,
    monthRates: aggregated.monthRates,
    contactRates: aggregated.contactRates,
    previousOutcomeRates: aggregated.previousOutcomeRates,
    ageDistribution: aggregated.ageDistribution,
    campaignContacts: aggregated.campaignContacts,
  };

  if (filteredRows.length > 0) {
    const jobGroups = {};
    const monthGroups = {};
    const contactGroups = {};
    const outcomeGroups = {};
    const ageGroups = {};
    const campaignGroups = {};
    filteredRows.forEach((row) => {
      jobGroups[row.job] = (jobGroups[row.job] || 0) + 1;
      monthGroups[row.month] = (monthGroups[row.month] || 0) + 1;
      contactGroups[row.contact] = (contactGroups[row.contact] || 0) + 1;
      outcomeGroups[row.poutcome] = (outcomeGroups[row.poutcome] || 0) + 1;
      ageGroups[row.age_group] = (ageGroups[row.age_group] || 0) + 1;
      campaignGroups[row.campaign] = (campaignGroups[row.campaign] || 0) + 1;
    });

    const buildRateSeries = (grouped, key) => {
      const labels = Object.keys(grouped).sort();
      const values = labels.map((label) => {
        const subset = filteredRows.filter((row) => row[key] === label);
        return (subset.filter((row) => row.y === 'yes').length / subset.length) * 100;
      });
      return { labels, values };
    };

    const jobSeries = buildRateSeries(jobGroups, 'job');
    const monthSeries = buildRateSeries(monthGroups, 'month');
    const contactSeries = buildRateSeries(contactGroups, 'contact');
    const outcomeSeries = buildRateSeries(outcomeGroups, 'poutcome');
    const ageSeries = { labels: Object.keys(ageGroups).sort(), values: Object.values(ageGroups) };
    const campaignSeries = {
      labels: Object.keys(campaignGroups).sort().slice(0, 10),
      values: Object.keys(campaignGroups).sort().slice(0, 10).map((value) => {
        const subset = filteredRows.filter((row) => row.campaign === Number(value));
        return (subset.filter((row) => row.y === 'yes').length / subset.length) * 100;
      }),
    };

    createBarChart('jobChart', jobSeries.labels, jobSeries.values, 'Observed rate %', '#34b6ff');
    createBarChart('monthChart', monthSeries.labels, monthSeries.values, 'Observed rate %', '#4bf2d7');
    createBarChart('contactChart', contactSeries.labels, contactSeries.values, 'Observed rate %', '#80a7ff');
    createBarChart('previousOutcomeChart', outcomeSeries.labels, outcomeSeries.values, 'Observed rate %', '#5ee2c5');
    createBarChart('ageChart', ageSeries.labels, ageSeries.values, 'Records', '#71b7ff');
    createLineChart('campaignChart', campaignSeries.labels, campaignSeries.values, 'Observed rate %');
  } else {
    createBarChart('jobChart', ['No matches'], [0], 'Observed rate %', '#34b6ff');
    createBarChart('monthChart', ['No matches'], [0], 'Observed rate %', '#4bf2d7');
    createBarChart('contactChart', ['No matches'], [0], 'Observed rate %', '#80a7ff');
    createBarChart('previousOutcomeChart', ['No matches'], [0], 'Observed rate %', '#5ee2c5');
    createBarChart('ageChart', ['No matches'], [0], 'Records', '#71b7ff');
    createLineChart('campaignChart', ['No matches'], [0], 'Observed rate %');
  }
}

async function init() {
  const dashboardData = await loadDashboardData();
  currentData = dashboardData;
  currentRows = dashboardData.records;
  setupFilterOptions(dashboardData);
  attachFilterListeners();
  renderOverview(dashboardData.overview);
  renderModelPerformance(dashboardData.modelMetrics, dashboardData.featureImportance, dashboardData.validation);
  renderLeadPriority(dashboardData.leadPriority);
  renderMethodology(dashboardData.validation);
  renderCustomerSection(dashboardData, dashboardData.records);
}
function showPage(pageId) {
    document.querySelectorAll('.dashboard-page').forEach(page => {
        page.classList.remove('active');
    });

    document.querySelectorAll('.nav-btn').forEach(button => {
        button.classList.remove('active');
    });

    const selectedPage = document.getElementById(pageId);
    if (selectedPage) {
        selectedPage.classList.add('active');
    }

    const selectedButton = document.querySelector(
        `[data-page="${pageId}"]`
    );

    if (selectedButton) {
        selectedButton.classList.add('active');
    }

    window.scrollTo({
        top: 0,
        behavior: 'smooth'
    });
}
/* =====================================================
   DASHBOARD TAB NAVIGATION
===================================================== */

document.addEventListener("DOMContentLoaded", function () {
  const navLinks = document.querySelectorAll(".nav-pill a");
  const sections = document.querySelectorAll("main > .section");

  function showDashboardPage(sectionId) {
    sections.forEach(function (section) {
      section.classList.remove("active");
    });

    navLinks.forEach(function (link) {
      link.classList.remove("active");
    });

    const targetSection = document.getElementById(sectionId);

    const targetLink = document.querySelector(
      '.nav-pill a[href="#' + sectionId + '"]'
    );

    if (!targetSection) {
      console.warn("Dashboard section not found:", sectionId);
      return;
    }

    targetSection.classList.add("active");

    if (targetLink) {
      targetLink.classList.add("active");
    }

    /*
      Hidden Chart.js canvases may calculate incorrect dimensions.
      Resize all chart instances after making a page visible.
    */

    setTimeout(function () {
      if (
        typeof Chart !== "undefined" &&
        Chart.instances
      ) {
        Object.values(Chart.instances).forEach(function (chart) {
          if (chart && typeof chart.resize === "function") {
            chart.resize();
          }
        });
      }
    }, 100);

    window.scrollTo({
      top: 0,
      behavior: "smooth"
    });
  }

  navLinks.forEach(function (link) {
    link.addEventListener("click", function (event) {
      event.preventDefault();

      const sectionId = this
        .getAttribute("href")
        .replace("#", "");

      showDashboardPage(sectionId);

      history.replaceState(null, "", "#" + sectionId);
    });
  });

  /*
    Open URL hash page if valid.
    Otherwise open Overview.
  */

  const initialHash = window.location.hash.replace("#", "");

  if (initialHash && document.getElementById(initialHash)) {
    showDashboardPage(initialHash);
  } else {
    showDashboardPage("overview");
  }
});

init().catch((error) => console.error(error));
