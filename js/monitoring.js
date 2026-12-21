/**
 * IoT AWS Monitoring Simulator
 * Simulates real-time telemetry from Automated Weather Stations.
 */

// Initial station observations
const awsStations = [
  {
    id: 'KJS-AWS-01',
    location: 'SVU Campus, Vidyavihar',
    region: 'Mumbai Coastal',
    temp: 34.2,
    humidity: 68,
    windSpeed: 14.5,
    solarRad: 620,
    variance: -0.1,
    status: 'Online'
  },
  {
    id: 'IMD-AWS-02',
    location: 'Shivajinagar Obs',
    region: 'Pune Central',
    temp: 38.5,
    humidity: 42,
    windSpeed: 12.0,
    solarRad: 810,
    variance: 0.2,
    status: 'Online'
  },
  {
    id: 'IMD-AWS-03',
    location: 'Pashan Meteor Dept',
    region: 'Pune Western',
    temp: 38.8,
    humidity: 41,
    windSpeed: 11.2,
    solarRad: 830,
    variance: 0.0,
    status: 'Online'
  },
  {
    id: 'KJS-AWS-04',
    location: 'Agro Research Stn',
    region: 'Nashik Valley',
    temp: 39.1,
    humidity: 35,
    windSpeed: 15.0,
    solarRad: 860,
    variance: 0.1,
    status: 'Online'
  },
  {
    id: 'IMD-AWS-05',
    location: 'Airport Observatory',
    region: 'Nagpur East',
    temp: 42.6,
    humidity: 22,
    windSpeed: 18.2,
    solarRad: 940,
    variance: -0.3,
    status: 'Online'
  },
  {
    id: 'KJS-AWS-06',
    location: 'Indira Canal Node',
    region: 'Bikaner Border',
    temp: 44.8,
    humidity: 14,
    windSpeed: 22.1,
    solarRad: 980,
    variance: 0.4,
    status: 'Online'
  }
];

document.addEventListener('DOMContentLoaded', () => {
  renderStations();
  
  // Start simulation loops
  setInterval(simulateLiveTicks, 4000);
});

/**
 * Calculates Heat Index using a simplified formula for display purposes.
 */
function calculateHeatIndex(temp, humidity) {
  // Simple heat stress estimation for Celsius
  const index = temp + (humidity * 0.12) - 1.5;
  return index.toFixed(1);
}

function createEl(tag, className, text) {
  const el = document.createElement(tag);
  if (className) el.className = className;
  if (text !== undefined) el.textContent = text;
  return el;
}

function createMetricBox(iconClass, label, valueId, valueText) {
  const box = createEl('div', 'metric-box');
  const lbl = createEl('div', 'metric-box-lbl');
  lbl.appendChild(createEl('i', iconClass));
  lbl.appendChild(createEl('span', '', label));

  const val = createEl('div', 'metric-box-val', valueText);
  val.id = valueId;

  box.appendChild(lbl);
  box.appendChild(val);
  return box;
}

/**
 * Renders the initial set of station cards safely without innerHTML sinks.
 */
function renderStations() {
  const container = document.getElementById('aws-stations-container');
  if (!container) return;

  container.replaceChildren();

  awsStations.forEach(station => {
    const heatIndex = calculateHeatIndex(station.temp, station.humidity);
    const varianceColor = station.variance >= 0 ? 'var(--accent-red)' : 'var(--accent-cyan)';
    const varianceSign = station.variance > 0 ? '+' : '';

    let glowClass = '';
    if (station.temp > 42) {
      glowClass = 'border-glow-red';
    } else if (station.temp > 39) {
      glowClass = 'border-glow-amber';
    }

    const card = createEl('div', `glass-card station-card ${glowClass}`.trim());
    card.id = `card-${station.id}`;
    card.style.transition = 'all 0.5s ease';

    const header = createEl('div', 'station-card-header');
    const info = createEl('div', 'station-info');
    const title = createEl('h3', '', station.location);
    title.id = `name-${station.id}`;
    info.appendChild(title);
    info.appendChild(createEl('span', '', `ID: ${station.id} | ${station.region}`));

    const pill = createEl('div', 'station-status-pill online');
    pill.appendChild(createEl('i', 'fa-solid fa-circle-nodes'));
    pill.appendChild(createEl('span', '', station.status));

    header.appendChild(info);
    header.appendChild(pill);

    const grid = createEl('div', 'station-metrics-grid');
    grid.appendChild(createMetricBox('fa-solid fa-temperature-three-quarters', 'Temp', `temp-${station.id}`, `${station.temp.toFixed(1)}°C`));
    grid.appendChild(createMetricBox('fa-solid fa-droplet', 'Humidity', `humidity-${station.id}`, `${station.humidity}%`));
    grid.appendChild(createMetricBox('fa-solid fa-wind', 'Wind Speed', `wind-${station.id}`, `${station.windSpeed.toFixed(1)} km/h`));
    grid.appendChild(createMetricBox('fa-solid fa-sun', 'Heat Index', `hi-${station.id}`, `${heatIndex}°C`));

    const footer = createEl('div', 'station-footer');
    const solarSpan = createEl('span', '', 'Solar Rad: ');
    const solarStrong = createEl('strong', '', `${station.solarRad} W/m²`);
    solarStrong.id = `solar-${station.id}`;
    solarSpan.appendChild(solarStrong);

    const varSpan = createEl('span', '', 'AI Dev: ');
    const varStrong = createEl('strong', '', `${varianceSign}${station.variance.toFixed(1)}°C`);
    varStrong.id = `var-${station.id}`;
    varStrong.style.color = varianceColor;
    varSpan.appendChild(varStrong);

    footer.appendChild(solarSpan);
    footer.appendChild(varSpan);

    card.appendChild(header);
    card.appendChild(grid);
    card.appendChild(footer);
    container.appendChild(card);
  });
}

/**
 * Simulates micro-variations in sensor outputs to mimic live streaming datasets.
 */
function simulateLiveTicks() {
  // Select 1 or 2 random stations to update
  const count = Math.floor(Math.random() * 2) + 1;
  
  for (let i = 0; i < count; i++) {
    const randomIndex = Math.floor(Math.random() * awsStations.length);
    const station = awsStations[randomIndex];

    // Micro variations
    const tempChange = (Math.random() * 0.4 - 0.2); // -0.2 to +0.2
    const humChange = Math.floor(Math.random() * 3) - 1; // -1% to +1%
    const windChange = (Math.random() * 1.0 - 0.5); // -0.5 to +0.5
    const solarChange = Math.floor(Math.random() * 11) - 5; // -5 to +5

    station.temp = Math.max(30, Math.min(48, station.temp + tempChange));
    station.humidity = Math.max(5, Math.min(95, station.humidity + humChange));
    station.windSpeed = Math.max(2, Math.min(40, station.windSpeed + windChange));
    station.solarRad = Math.max(100, Math.min(1100, station.solarRad + solarChange));
    station.variance = Math.max(-0.9, Math.min(0.9, station.variance + (Math.random() * 0.1 - 0.05)));

    // Recalculate Heat Index
    const newHI = calculateHeatIndex(station.temp, station.humidity);

    // Update DOM
    const tempEl = document.getElementById(`temp-${station.id}`);
    const humEl = document.getElementById(`humidity-${station.id}`);
    const windEl = document.getElementById(`wind-${station.id}`);
    const solarEl = document.getElementById(`solar-${station.id}`);
    const hiEl = document.getElementById(`hi-${station.id}`);
    const varEl = document.getElementById(`var-${station.id}`);
    const cardEl = document.getElementById(`card-${station.id}`);

    if (tempEl) tempEl.textContent = `${station.temp.toFixed(1)}°C`;
    if (humEl) humEl.textContent = `${station.humidity}%`;
    if (windEl) windEl.textContent = `${station.windSpeed.toFixed(1)} km/h`;
    if (solarEl) solarEl.textContent = `${station.solarRad} W/m²`;
    if (hiEl) hiEl.textContent = `${newHI}°C`;
    
    if (varEl) {
      const varianceSign = station.variance > 0 ? '+' : '';
      const varianceColor = station.variance >= 0 ? 'var(--accent-red)' : 'var(--accent-cyan)';
      varEl.textContent = `${varianceSign}${station.variance.toFixed(1)}°C`;
      varEl.style.color = varianceColor;
    }

    // Micro flashing feedback loop
    if (cardEl) {
      // Add visual glow border temporarily
      cardEl.style.borderColor = 'rgba(6, 182, 212, 0.4)';
      cardEl.style.transform = 'scale(1.01)';
      
      setTimeout(() => {
        // Reset border based on temperature thresholds
        if (station.temp > 42) {
          cardEl.style.borderColor = 'rgba(239, 68, 68, 0.4)';
        } else if (station.temp > 39) {
          cardEl.style.borderColor = 'rgba(245, 158, 11, 0.4)';
        } else {
          cardEl.style.borderColor = 'var(--border-color)';
        }
        cardEl.style.transform = 'scale(1)';
      }, 500);
    }
  }
}
