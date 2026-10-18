/**
 * ==============================================================================
 * SNAPCLASS CHARTS & VISUALIZATIONS (Chart.js Integration)
 * Chalkboard Theme: White chalk labels, subtle gridlines, calm teal & blue accents
 * ==============================================================================
 */

// Store active Chart instances to avoid canvas reuse errors
const activeCharts = {
  subjectBar: null,
  trendLine: null,
  distributionDoughnut: null
};

/**
 * Destroys existing charts if already initialized on canvas.
 */
function destroyExistingCharts() {
  if (activeCharts.subjectBar) {
    activeCharts.subjectBar.destroy();
    activeCharts.subjectBar = null;
  }
  if (activeCharts.trendLine) {
    activeCharts.trendLine.destroy();
    activeCharts.trendLine = null;
  }
  if (activeCharts.distributionDoughnut) {
    activeCharts.distributionDoughnut.destroy();
    activeCharts.distributionDoughnut = null;
  }
}

/**
 * Initializes and updates all analytics charts with data from Flask API.
 * @param {Object} analyticsData - The data payload from /api/teacher/<id>/analytics
 */
function renderAnalyticsCharts(analyticsData) {
  if (!window.Chart) {
    console.warn("Chart.js library is not loaded yet.");
    return;
  }

  destroyExistingCharts();

  // Chalkboard typography & text colors
  const defaultFont = { family: "'Poppins', 'Inter', 'Segoe UI', sans-serif", size: 12 };
  const chalkTextColor = "#cfcfcf";
  const chalkGridColor = "rgba(255, 255, 255, 0.08)";

  // 1. Subject Attendance Percentage (Bar Chart) - Calm Teal (#3ddc97)
  const ctxBar = document.getElementById("chartSubjectAttendance");
  if (ctxBar && analyticsData.subject_chart) {
    activeCharts.subjectBar = new Chart(ctxBar, {
      type: "bar",
      data: {
        labels: analyticsData.subject_chart.labels.length > 0 ? analyticsData.subject_chart.labels : ["No Data"],
        datasets: [{
          label: "Attendance Rate (%)",
          data: analyticsData.subject_chart.values.length > 0 ? analyticsData.subject_chart.values : [0],
          backgroundColor: "rgba(61, 220, 151, 0.75)",
          borderColor: "#3ddc97",
          borderWidth: 2,
          borderRadius: 8,
          maxBarThickness: 45
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          legend: { display: false },
          tooltip: {
            backgroundColor: "#202020",
            titleColor: "#f5f5f5",
            bodyColor: "#cfcfcf",
            borderColor: "#3a3a3a",
            borderWidth: 1,
            callbacks: {
              label: (ctx) => ` Attendance: ${ctx.raw}%`
            }
          }
        },
        scales: {
          y: {
            beginAtZero: true,
            max: 100,
            ticks: {
              color: chalkTextColor,
              callback: (v) => `${v}%`,
              font: defaultFont
            },
            grid: { color: chalkGridColor }
          },
          x: {
            ticks: { color: chalkTextColor, font: defaultFont },
            grid: { display: false }
          }
        }
      }
    });
  }

  // 2. Attendance Timeline Trend (Line Chart) - Muted Blue (#4a90e2)
  const ctxLine = document.getElementById("chartAttendanceTrend");
  if (ctxLine && analyticsData.trend_chart) {
    activeCharts.trendLine = new Chart(ctxLine, {
      type: "line",
      data: {
        labels: analyticsData.trend_chart.labels.length > 0 ? analyticsData.trend_chart.labels : ["No Sessions"],
        datasets: [{
          label: "Daily Average (%)",
          data: analyticsData.trend_chart.values.length > 0 ? analyticsData.trend_chart.values : [0],
          borderColor: "#4a90e2",
          backgroundColor: "rgba(74, 144, 226, 0.15)",
          borderWidth: 3,
          fill: true,
          tension: 0.35,
          pointBackgroundColor: "#4a90e2",
          pointBorderColor: "#f5f5f5",
          pointRadius: 5,
          pointHoverRadius: 7
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          legend: { display: false },
          tooltip: {
            backgroundColor: "#202020",
            titleColor: "#f5f5f5",
            bodyColor: "#cfcfcf",
            borderColor: "#3a3a3a",
            borderWidth: 1,
            callbacks: {
              label: (ctx) => ` Average: ${ctx.raw}%`
            }
          }
        },
        scales: {
          y: {
            beginAtZero: true,
            max: 100,
            ticks: {
              color: chalkTextColor,
              callback: (v) => `${v}%`,
              font: defaultFont
            },
            grid: { color: chalkGridColor }
          },
          x: {
            ticks: { color: chalkTextColor, font: defaultFont },
            grid: { display: false }
          }
        }
      }
    });
  }

  // 3. Present vs Absent Ratio (Doughnut Chart)
  const ctxDoughnut = document.getElementById("chartAttendanceRatio");
  if (ctxDoughnut && analyticsData.doughnut_chart) {
    const totalP = analyticsData.doughnut_chart.values[0] || 0;
    const totalA = analyticsData.doughnut_chart.values[1] || 0;
    const hasData = totalP + totalA > 0;

    activeCharts.distributionDoughnut = new Chart(ctxDoughnut, {
      type: "doughnut",
      data: {
        labels: ["Present", "Absent"],
        datasets: [{
          data: hasData ? [totalP, totalA] : [1, 0],
          backgroundColor: hasData ? ["#3ddc97", "#e05666"] : ["#353535", "#353535"],
          borderWidth: 0,
          hoverOffset: 6
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          legend: {
            position: "bottom",
            labels: { color: chalkTextColor, font: defaultFont, boxWidth: 14 }
          },
          tooltip: {
            enabled: hasData,
            backgroundColor: "#202020",
            titleColor: "#f5f5f5",
            bodyColor: "#cfcfcf",
            borderColor: "#3a3a3a",
            borderWidth: 1,
            callbacks: {
              label: (ctx) => ` ${ctx.label}: ${ctx.raw} record(s)`
            }
          }
        },
        cutout: "65%"
      }
    });
  }
}
