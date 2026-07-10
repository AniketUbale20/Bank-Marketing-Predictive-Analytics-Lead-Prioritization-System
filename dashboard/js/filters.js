let currentData = null;
let currentRows = [];

function setupFilterOptions(data) {
  const { filterOptions } = data.customerSegments;
  const fields = [
    ['jobFilter', filterOptions.jobs],
    ['monthFilter', filterOptions.months],
    ['contactFilter', filterOptions.contacts],
    ['educationFilter', filterOptions.educations],
    ['maritalFilter', filterOptions.maritals],
    ['priorityFilter', filterOptions.priorities],
  ];

  fields.forEach(([id, values]) => {
    const select = document.getElementById(id);
    if (!select) return;
    select.innerHTML = '<option value="all">All</option>' + values.map((value) => `<option value="${value}">${value}</option>`).join('');
  });
}

function getSelectedFilters() {
  return {
    job: document.getElementById('jobFilter').value,
    month: document.getElementById('monthFilter').value,
    contact: document.getElementById('contactFilter').value,
    education: document.getElementById('educationFilter').value,
    marital: document.getElementById('maritalFilter').value,
    priority: document.getElementById('priorityFilter').value,
  };
}

function filterRecords(rows, filters) {
  return rows.filter((row) => {
    const matchesJob = filters.job === 'all' || row.job === filters.job;
    const matchesMonth = filters.month === 'all' || row.month === filters.month;
    const matchesContact = filters.contact === 'all' || row.contact === filters.contact;
    const matchesEducation = filters.education === 'all' || row.education === filters.education;
    const matchesMarital = filters.marital === 'all' || row.marital === filters.marital;
    const matchesPriority = filters.priority === 'all' || row.lead_priority === filters.priority;
    return matchesJob && matchesMonth && matchesContact && matchesEducation && matchesMarital && matchesPriority;
  });
}

function attachFilterListeners() {
  ['jobFilter', 'monthFilter', 'contactFilter', 'educationFilter', 'maritalFilter', 'priorityFilter'].forEach((id) => {
    document.getElementById(id).addEventListener('change', () => {
      renderCustomerSection(currentData, currentRows);
    });
  });
}
