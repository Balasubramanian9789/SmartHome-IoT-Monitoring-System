const DEFAULT_API_BASE =
  window.localStorage.getItem("apiBase") || window.location.origin;
const apiBaseInput = document.getElementById("apiBase");
const saveApiBaseButton = document.getElementById("saveApiBase");
const apiResponseElement = document.getElementById("apiResponse");
const updatedAtElement = document.getElementById("updatedAt");

let apiBase = DEFAULT_API_BASE;
apiBaseInput.value = apiBase;

const points = {
  labels: [],
  temperature: [],
  humidity: [],
};

const trendChart = new Chart(document.getElementById("trendChart"), {
  type: "line",
  data: {
    labels: points.labels,
    datasets: [
      {
        label: "Temperature (deg C)",
        data: points.temperature,
        borderColor: "#b45309",
        backgroundColor: "rgba(180, 83, 9, 0.18)",
        tension: 0.28,
        fill: true,
      },
      {
        label: "Humidity (%)",
        data: points.humidity,
        borderColor: "#0f766e",
        backgroundColor: "rgba(15, 118, 110, 0.14)",
        tension: 0.28,
        fill: true,
      },
    ],
  },
  options: {
    responsive: true,
    maintainAspectRatio: false,
    scales: {
      x: { grid: { display: false } },
      y: { beginAtZero: false },
    },
    plugins: {
      legend: {
        labels: {
          boxWidth: 14,
          usePointStyle: true,
        },
      },
    },
  },
});

function endpoint(path) {
  return `${apiBase}${path}`;
}

function updatePill(elementId, active, customText = null) {
  const element = document.getElementById(elementId);
  element.classList.remove("ok", "warn", "alert");

  if (customText !== null) {
    element.textContent = customText;
    element.classList.add(customText.toLowerCase() === "open" ? "alert" : "ok");
    return;
  }

  element.textContent = active ? "On" : "Off";
  element.classList.add(active ? "ok" : "warn");
}

function setText(id, value, digits = 1) {
  const element = document.getElementById(id);
  if (value === null || value === undefined || Number.isNaN(Number(value))) {
    element.textContent = "--";
    return;
  }
  element.textContent = Number(value).toFixed(digits);
}

function pushChartPoint(item) {
  if (!item || !item.updated_at) {
    return;
  }

  const label = new Date(item.updated_at).toLocaleTimeString();
  points.labels.push(label);
  points.temperature.push(item.temperature ?? null);
  points.humidity.push(item.humidity ?? null);

  const maxPoints = 24;
  if (points.labels.length > maxPoints) {
    points.labels.shift();
    points.temperature.shift();
    points.humidity.shift();
  }

  trendChart.update("none");
}

async function fetchLatest() {
  const response = await fetch(endpoint("/api/latest"));
  if (!response.ok) {
    throw new Error(`Unable to load latest data: ${response.status}`);
  }
  return response.json();
}

async function refreshDashboard() {
  try {
    const latest = await fetchLatest();

    setText("temperatureValue", latest.temperature, 1);
    setText("humidityValue", latest.humidity, 1);
    updatePill("fanPill", !!latest.fan);
    updatePill("lightPill", !!latest.light);
    updatePill("motionPill", !!latest.motion);
    updatePill("doorPill", true, latest.door || "closed");

    updatedAtElement.textContent = latest.updated_at
      ? `Updated ${new Date(latest.updated_at).toLocaleString()}`
      : "Waiting for sensor feed...";

    pushChartPoint(latest);
  } catch (error) {
    updatedAtElement.textContent = error.message;
  }
}

async function postControl(device, value) {
  const response = await fetch(endpoint("/api/control"), {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ device, value }),
  });

  const data = await response.json();
  apiResponseElement.textContent = JSON.stringify(data, null, 2);
}

for (const button of document.querySelectorAll(".controls button")) {
  button.addEventListener("click", async () => {
    const { device, value } = button.dataset;
    const normalizedValue =
      value === "true" ? true : value === "false" ? false : value;
    try {
      await postControl(device, normalizedValue);
      await refreshDashboard();
    } catch (error) {
      apiResponseElement.textContent = JSON.stringify(
        { error: error.message },
        null,
        2,
      );
    }
  });
}

saveApiBaseButton.addEventListener("click", () => {
  apiBase =
    apiBaseInput.value.trim().replace(/\/$/, "") || window.location.origin;
  window.localStorage.setItem("apiBase", apiBase);
  apiResponseElement.textContent = `Using API base: ${apiBase}`;
  refreshDashboard();
});

refreshDashboard();
setInterval(refreshDashboard, 2200);
