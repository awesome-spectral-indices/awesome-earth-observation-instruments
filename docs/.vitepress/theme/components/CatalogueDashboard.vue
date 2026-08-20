<script setup lang="ts">
import { computed, nextTick, ref } from 'vue'
import { withBase } from 'vitepress'
import instrumentData from '../../data/instruments.json'

type TabKey = 'general' | 'operational' | 'spectral' | 'data-access' | 'cross-links'
type ChartOrientation = 'horizontal' | 'vertical'

type InstrumentRecord = {
  id: string
  name: string
  acronym: string
  platform: string
  type: string
  platform_type: string
  start_date: string
  status: string
  has_bands: boolean
  has_srf: boolean
  data_access_points: string[]
  cross_links: string[]
  href: string
}

type BarDatum = {
  key: string
  label: string
  value: number
  instruments: InstrumentRecord[]
}

type DashboardChart = {
  id: string
  eyebrow: string
  title: string
  description: string
  data: BarDatum[]
  orientation?: ChartOrientation
  wide?: boolean
}

type SelectedBar = {
  chartId: string
  chartTitle: string
  label: string
  value: number
  instruments: InstrumentRecord[]
}

const instruments = instrumentData as InstrumentRecord[]
const totalInstruments = instruments.length
const activeTab = ref<TabKey>('general')
const selectedBar = ref<SelectedBar | null>(null)

const tabs: Array<{ key: TabKey; label: string; short: string }> = [
  { key: 'general', label: 'General', short: 'Composition' },
  { key: 'operational', label: 'Operational', short: 'History' },
  { key: 'spectral', label: 'Spectral', short: 'Resources' },
  { key: 'data-access', label: 'Data Access', short: 'Providers' },
  { key: 'cross-links', label: 'Cross-links', short: 'Catalogues' }
]

const palette = ['#00c8ff', '#27d7a1', '#ffbd59', '#ff715b', '#58a6ff', '#a7e35a']

const startYears = instruments
  .map((instrument) => instrument.start_date.slice(0, 4))
  .filter(Boolean)

const summaryMetrics = computed(() => [
  {
    label: 'Instruments',
    value: totalInstruments.toString(),
    note: 'catalogued records'
  },
  {
    label: 'In service',
    value: instruments
      .filter((instrument) => ['active', 'operational'].includes(instrument.status))
      .length.toString(),
    note: 'active or operational'
  },
  {
    label: 'With bands',
    value: formatPercentage(
      instruments.filter((instrument) => instrument.has_bands).length
    ),
    note: 'spectral coverage'
  },
  {
    label: 'Time span',
    value: startYears.length
      ? `${Math.min(...startYears.map(Number))}-${Math.max(...startYears.map(Number))}`
      : 'Unknown',
    note: 'instrument start years'
  }
])

const chartsByTab = computed<Record<TabKey, DashboardChart[]>>(() => ({
  general: [
    {
      id: 'instrument-types',
      eyebrow: 'Instrument design',
      title: 'Instruments by type',
      description: 'How the catalogue is distributed across sensing approaches.',
      data: countBy((instrument) => instrument.type)
    },
    {
      id: 'platform-types',
      eyebrow: 'Observation context',
      title: 'Instruments by platform type',
      description: 'The environments from which catalogue instruments observe Earth.',
      data: countBy((instrument) => instrument.platform_type)
    }
  ],
  operational: [
    {
      id: 'statuses',
      eyebrow: 'Lifecycle',
      title: 'Instruments by status',
      description: 'Current lifecycle states across missions and deployable instruments.',
      data: countBy((instrument) => instrument.status)
    },
    {
      id: 'start-years',
      eyebrow: 'Catalogue history',
      title: 'Instrument starts by year',
      description: 'The number of instruments beginning operation or availability each year.',
      data: countBy(
        (instrument) => instrument.start_date.slice(0, 4) || 'unknown',
        true
      ),
      orientation: 'vertical',
      wide: true
    }
  ],
  spectral: [
    {
      id: 'bands-coverage',
      eyebrow: 'Band metadata',
      title: 'Bands data availability',
      description: 'Records with structured spectral band definitions.',
      data: presenceData((instrument) => instrument.has_bands)
    },
    {
      id: 'srf-coverage',
      eyebrow: 'Response curves',
      title: 'SRF data availability',
      description: 'Records with downloadable spectral response functions.',
      data: presenceData((instrument) => instrument.has_srf)
    }
  ],
  'data-access': [
    {
      id: 'access-providers',
      eyebrow: 'Discovery and delivery',
      title: 'Instruments by data access point',
      description: 'Catalogue records connected to supported cloud and STAC services.',
      data: [
        providerDatum('Google Earth Engine', 'ee'),
        providerDatum('Planetary Computer', 'planetary_computer'),
        providerDatum('CDSE', 'cdse'),
        providerDatum('EOPF', 'eopf')
      ],
      wide: true
    }
  ],
  'cross-links': [
    {
      id: 'external-catalogues',
      eyebrow: 'Connected knowledge',
      title: 'Instruments in external catalogues',
      description: 'Records linked to other authoritative Earth observation indexes.',
      data: [
        crossLinkDatum('EarthData', 'earthdata'),
        crossLinkDatum('CEOS', 'ceos'),
        crossLinkDatum('IDB', 'idb')
      ],
      wide: true
    }
  ]
}))

const activeCharts = computed(() => chartsByTab.value[activeTab.value])

function countBy(
  selector: (instrument: InstrumentRecord) => string,
  chronological = false
): BarDatum[] {
  const groups = new Map<string, InstrumentRecord[]>()

  for (const instrument of instruments) {
    const key = selector(instrument) || 'unknown'
    const group = groups.get(key) ?? []
    group.push(instrument)
    groups.set(key, group)
  }

  const data = Array.from(groups, ([key, groupedInstruments]) => ({
    key,
    label: headingText(key),
    value: groupedInstruments.length,
    instruments: groupedInstruments
  }))

  return data.sort((left, right) =>
    chronological
      ? left.label.localeCompare(right.label)
      : right.value - left.value || left.label.localeCompare(right.label)
  )
}

function presenceData(selector: (instrument: InstrumentRecord) => boolean): BarDatum[] {
  const available = instruments.filter(selector)
  const unavailable = instruments.filter((instrument) => !selector(instrument))
  return [
    { key: 'available', label: 'Available', value: available.length, instruments: available },
    {
      key: 'not-available',
      label: 'Not available',
      value: unavailable.length,
      instruments: unavailable
    }
  ]
}

function providerDatum(label: string, key: string): BarDatum {
  const matchingInstruments = instruments.filter((instrument) =>
    instrument.data_access_points.includes(key)
  )
  return {
    key,
    label,
    value: matchingInstruments.length,
    instruments: matchingInstruments
  }
}

function crossLinkDatum(label: string, key: string): BarDatum {
  const matchingInstruments = instruments.filter((instrument) =>
    instrument.cross_links.includes(key)
  )
  return {
    key,
    label,
    value: matchingInstruments.length,
    instruments: matchingInstruments
  }
}

function headingText(value: string) {
  const acronyms: Record<string, string> = {
    rgb: 'RGB',
    uav: 'UAV'
  }
  const normalized = value.toLowerCase()
  if (acronyms[normalized]) return acronyms[normalized]

  return value
    .replace(/[-_]+/g, ' ')
    .replace(/\b\w/g, (character) => character.toUpperCase())
}

function chartMaximum(chart: DashboardChart) {
  return Math.max(1, ...chart.data.map((datum) => datum.value))
}

function barSize(chart: DashboardChart, value: number) {
  if (!value) return '0%'
  return `${Math.max(2, (value / chartMaximum(chart)) * 100)}%`
}

function formatPercentage(value: number) {
  if (!totalInstruments) return '0%'
  const percentage = (value / totalInstruments) * 100
  return `${percentage.toFixed(percentage >= 10 ? 0 : 1)}%`
}

function tooltipText(datum: BarDatum) {
  return `${datum.value} instruments | ${formatPercentage(datum.value)} of catalogue`
}

function barColor(chart: DashboardChart, datum: BarDatum, index: number) {
  if (chart.id === 'start-years') return 'var(--dashboard-year-color)'
  if (chart.id === 'statuses') {
    const statusColors: Record<string, string> = {
      operational: 'var(--dashboard-status-operational)',
      active: 'var(--dashboard-status-operational)',
      planned: 'var(--dashboard-status-planned)',
      experimental: 'var(--dashboard-status-experimental)',
      retired: 'var(--dashboard-status-retired)',
      legacy: 'var(--dashboard-status-retired)'
    }
    return statusColors[datum.key] ?? palette[index % palette.length]
  }
  return palette[index % palette.length]
}

function selectBar(chart: DashboardChart, datum: BarDatum) {
  const selection = selectedBar.value
  if (selection?.chartId === chart.id && selection.label === datum.label) {
    selectedBar.value = null
    return
  }

  selectedBar.value = {
    chartId: chart.id,
    chartTitle: chart.title,
    label: datum.label,
    value: datum.value,
    instruments: datum.instruments
  }
}

function isSelected(chart: DashboardChart, datum: BarDatum) {
  return selectedBar.value?.chartId === chart.id && selectedBar.value.label === datum.label
}

function selectTab(tab: TabKey) {
  activeTab.value = tab
  selectedBar.value = null
}

async function handleTabKeydown(event: KeyboardEvent, index: number) {
  if (!['ArrowLeft', 'ArrowRight', 'Home', 'End'].includes(event.key)) return
  event.preventDefault()

  let nextIndex = index
  if (event.key === 'ArrowRight') nextIndex = (index + 1) % tabs.length
  if (event.key === 'ArrowLeft') nextIndex = (index - 1 + tabs.length) % tabs.length
  if (event.key === 'Home') nextIndex = 0
  if (event.key === 'End') nextIndex = tabs.length - 1

  selectTab(tabs[nextIndex].key)
  await nextTick()
  document.getElementById(`dashboard-tab-${tabs[nextIndex].key}`)?.focus()
}
</script>

<template>
  <section class="catalogue-dashboard" aria-label="Catalogue statistics dashboard">
    <div class="dashboard-overview">
      <div class="dashboard-overview-copy">
        <span class="dashboard-kicker">Live catalogue profile</span>
        <h2>A view across the collection</h2>
        <p>
          Select a section, hover over a bar for its catalogue coverage, and
          choose it to explore the matching instruments.
        </p>
      </div>

      <div class="dashboard-metrics">
        <article v-for="metric in summaryMetrics" :key="metric.label" class="dashboard-metric">
          <span>{{ metric.label }}</span>
          <strong>{{ metric.value }}</strong>
          <small>{{ metric.note }}</small>
        </article>
      </div>
    </div>

    <div class="dashboard-toolbar">
      <div class="dashboard-tabs" role="tablist" aria-label="Dashboard sections">
        <button
          v-for="(tab, index) in tabs"
          :id="`dashboard-tab-${tab.key}`"
          :key="tab.key"
          class="dashboard-tab"
          :class="{ 'is-active': activeTab === tab.key }"
          type="button"
          role="tab"
          :aria-selected="activeTab === tab.key"
          :aria-controls="`dashboard-panel-${tab.key}`"
          :tabindex="activeTab === tab.key ? 0 : -1"
          @click="selectTab(tab.key)"
          @keydown="handleTabKeydown($event, index)"
        >
          <span>{{ tab.label }}</span>
          <small>{{ tab.short }}</small>
        </button>
      </div>
    </div>

    <div
      :id="`dashboard-panel-${activeTab}`"
      class="dashboard-panel"
      role="tabpanel"
      :aria-labelledby="`dashboard-tab-${activeTab}`"
    >
      <div class="dashboard-chart-grid">
        <article
          v-for="chart in activeCharts"
          :key="chart.id"
          class="dashboard-chart-card"
          :class="{ 'is-wide': chart.wide }"
        >
          <header class="dashboard-chart-header">
            <span>{{ chart.eyebrow }}</span>
            <h3>{{ chart.title }}</h3>
            <p>{{ chart.description }}</p>
          </header>

          <div v-if="chart.orientation !== 'vertical'" class="dashboard-horizontal-chart">
            <button
              v-for="(datum, index) in chart.data"
              :key="datum.label"
              class="dashboard-bar-row"
              :class="{ 'is-selected': isSelected(chart, datum) }"
              type="button"
              :aria-label="`${datum.label}: ${tooltipText(datum)}`"
              :style="{ '--dashboard-bar-color': barColor(chart, datum, index) }"
              @click="selectBar(chart, datum)"
            >
              <span class="dashboard-bar-label">{{ datum.label }}</span>
              <span class="dashboard-bar-track">
                <span
                  class="dashboard-bar-fill"
                  :style="{ width: barSize(chart, datum.value) }"
                />
              </span>
              <strong>{{ datum.value }}</strong>
              <span class="dashboard-tooltip" role="tooltip">{{ tooltipText(datum) }}</span>
            </button>
          </div>

          <div v-else class="dashboard-column-scroll">
            <div
              class="dashboard-column-chart"
              :style="{ '--dashboard-column-count': chart.data.length }"
            >
              <button
                v-for="(datum, index) in chart.data"
                :key="datum.label"
                class="dashboard-column"
                :class="{ 'is-selected': isSelected(chart, datum) }"
                type="button"
                :aria-label="`${datum.label}: ${tooltipText(datum)}`"
                :style="{ '--dashboard-bar-color': barColor(chart, datum, index) }"
                @click="selectBar(chart, datum)"
              >
                <strong>{{ datum.value }}</strong>
                <span class="dashboard-column-track">
                  <span
                    class="dashboard-column-fill"
                    :style="{ height: barSize(chart, datum.value) }"
                  />
                </span>
                <span>{{ datum.label }}</span>
                <span class="dashboard-tooltip" role="tooltip">{{ tooltipText(datum) }}</span>
              </button>
            </div>
          </div>
        </article>
      </div>
    </div>

    <section v-if="selectedBar" class="dashboard-selection" aria-live="polite">
      <header class="dashboard-selection-header">
        <div>
          <span>Selected group</span>
          <h3>{{ selectedBar.label }}</h3>
          <p>{{ selectedBar.value }} matching instruments from {{ selectedBar.chartTitle }}.</p>
        </div>
        <button type="button" @click="selectedBar = null">Clear selection</button>
      </header>

      <div class="dashboard-instrument-grid">
        <a
          v-for="instrument in selectedBar.instruments"
          :key="instrument.id"
          class="dashboard-instrument-link"
          :href="withBase(instrument.href)"
        >
          <code>{{ instrument.id }}</code>
          <strong>{{ instrument.acronym || instrument.name }}</strong>
          <span>{{ instrument.name }}</span>
          <small>{{ instrument.platform }}</small>
        </a>
      </div>
    </section>

    <p v-else class="dashboard-selection-hint">
      Select a bar to list its instruments.
    </p>
  </section>
</template>

<style scoped>
.catalogue-dashboard {
  --dashboard-border: color-mix(in srgb, var(--vp-c-divider) 78%, transparent);
  --dashboard-year-color: #0084b8;
  --dashboard-status-operational: #1a7f37;
  --dashboard-status-planned: #8250df;
  --dashboard-status-experimental: #bf8700;
  --dashboard-status-retired: #cf222e;
  margin-top: 2rem;
  color: var(--vp-c-text-1);
}

:global(.dark) .catalogue-dashboard {
  --dashboard-year-color: #53dcff;
  --dashboard-status-operational: #7ee787;
  --dashboard-status-planned: #d2a8ff;
  --dashboard-status-experimental: #f2cc60;
  --dashboard-status-retired: #ffa198;
}

.dashboard-overview {
  position: relative;
  overflow: hidden;
  padding: clamp(1.35rem, 3vw, 2.2rem);
  border: 1px solid var(--dashboard-border);
  border-radius: 24px;
  background:
    radial-gradient(circle at 90% 0%, rgba(0, 200, 255, 0.2), transparent 32%),
    linear-gradient(135deg, color-mix(in srgb, var(--vp-c-bg-soft) 94%, #002a35), var(--vp-c-bg));
}

.dashboard-overview-copy {
  position: relative;
  z-index: 1;
  max-width: 720px;
}

.dashboard-kicker,
.dashboard-chart-header > span {
  color: #00a8d6;
  font-size: 0.7rem;
  font-weight: 800;
  letter-spacing: 0.13em;
  text-transform: uppercase;
}

.dark .dashboard-kicker,
.dark .dashboard-chart-header > span {
  color: #53dcff;
}

.dashboard-overview h2 {
  margin: 0.35rem 0 0.65rem;
  border: 0;
  font-size: clamp(1.5rem, 3vw, 2.35rem);
  line-height: 1.05;
}

.dashboard-overview p,
.dashboard-chart-header p {
  margin: 0;
  color: var(--vp-c-text-2);
  line-height: 1.55;
}

.dashboard-metrics {
  position: relative;
  z-index: 1;
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 0.75rem;
  margin-top: 1.5rem;
}

.dashboard-metric {
  display: flex;
  min-width: 0;
  flex-direction: column;
  justify-content: center;
  padding: 1rem;
  border: 1px solid rgba(0, 200, 255, 0.16);
  border-radius: 16px;
  background: color-mix(in srgb, var(--vp-c-bg) 78%, transparent);
  backdrop-filter: blur(10px);
}

.dashboard-metric span {
  color: var(--vp-c-text-2);
  font-size: 0.68rem;
  font-weight: 800;
  letter-spacing: 0.08em;
  text-transform: uppercase;
}

.dashboard-metric strong {
  margin: 0.2rem 0;
  color: var(--vp-c-text-1);
  font-size: clamp(1.35rem, 2.4vw, 2rem);
  line-height: 1;
}

.dashboard-metric small {
  overflow: hidden;
  color: var(--vp-c-text-3);
  font-size: 0.68rem;
  text-overflow: ellipsis;
}

.dashboard-toolbar {
  margin: 1.5rem 0 1rem;
}

.dashboard-tabs {
  display: flex;
  min-width: 0;
  gap: 0.35rem;
  overflow-x: auto;
  padding: 0.3rem;
  border: 1px solid var(--dashboard-border);
  border-radius: 16px;
  background: var(--vp-c-bg-soft);
  scrollbar-width: thin;
}

.dashboard-tab {
  border: 0;
  color: var(--vp-c-text-2);
  cursor: pointer;
  font-family: inherit;
}

.dashboard-tab {
  display: flex;
  flex: 0 0 auto;
  min-width: 112px;
  flex-direction: column;
  padding: 0.65rem 0.85rem;
  border-radius: 11px;
  background: transparent;
  text-align: left;
  transition: background-color 160ms ease, color 160ms ease, box-shadow 160ms ease;
}

.dashboard-tab span {
  font-size: 0.82rem;
  font-weight: 800;
}

.dashboard-tab small {
  color: var(--vp-c-text-3);
  font-size: 0.66rem;
}

.dashboard-tab:hover,
.dashboard-tab:focus-visible {
  color: var(--vp-c-text-1);
  outline: none;
  background: color-mix(in srgb, #00c8ff 9%, transparent);
}

.dashboard-tab.is-active {
  color: #002b36;
  background: #53dcff;
  box-shadow: 0 0 22px rgba(0, 200, 255, 0.22);
}

.dashboard-tab.is-active small {
  color: rgba(0, 43, 54, 0.68);
}

.dashboard-panel {
  animation: dashboard-panel-in 240ms ease both;
}

.dashboard-chart-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 1rem;
}

.dashboard-chart-card {
  min-width: 0;
  padding: clamp(1.15rem, 2.5vw, 1.6rem);
  border: 1px solid var(--dashboard-border);
  border-radius: 20px;
  background: var(--vp-c-bg-soft);
}

.dashboard-chart-card.is-wide {
  grid-column: 1 / -1;
}

.dashboard-chart-header h3 {
  margin: 0.2rem 0 0.35rem;
  border: 0;
  font-size: 1.15rem;
}

.dashboard-chart-header p {
  min-height: 3rem;
  font-size: 0.83rem;
}

.dashboard-horizontal-chart {
  display: grid;
  gap: 0.65rem;
  margin-top: 1.25rem;
}

.dashboard-bar-row {
  position: relative;
  display: grid;
  grid-template-columns: minmax(94px, 0.32fr) minmax(120px, 1fr) 48px;
  align-items: center;
  gap: 0.75rem;
  width: 100%;
  padding: 0.25rem;
  border: 1px solid transparent;
  border-radius: 8px;
  background: transparent;
  color: var(--vp-c-text-1);
  cursor: pointer;
  font-family: inherit;
  text-align: left;
}

.dashboard-bar-row:hover,
.dashboard-bar-row:focus-visible {
  outline: none;
  background: color-mix(in srgb, #00c8ff 7%, transparent);
}

.dashboard-bar-row.is-selected {
  border-color: var(--dashboard-bar-color);
  background: color-mix(in srgb, var(--dashboard-bar-color) 7%, transparent);
  box-shadow:
    0 0 0 1px color-mix(in srgb, var(--dashboard-bar-color) 36%, transparent),
    0 0 16px color-mix(in srgb, var(--dashboard-bar-color) 32%, transparent);
}

.dashboard-bar-label {
  overflow: hidden;
  font-size: 0.76rem;
  font-weight: 700;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.dashboard-bar-track {
  height: 12px;
  overflow: hidden;
  border-radius: 999px;
  background: color-mix(in srgb, var(--vp-c-text-1) 8%, transparent);
}

.dashboard-bar-fill,
.dashboard-column-fill {
  display: block;
  border-radius: inherit;
  background: var(--dashboard-bar-color);
  box-shadow: 0 0 14px color-mix(in srgb, var(--dashboard-bar-color) 42%, transparent);
  animation: dashboard-bar-in 480ms cubic-bezier(0.2, 0.8, 0.2, 1) both;
}

.dashboard-bar-fill {
  height: 100%;
  transform-origin: left;
}

.dashboard-bar-row strong,
.dashboard-column strong {
  color: var(--vp-c-text-1);
  font-size: 0.75rem;
  font-variant-numeric: tabular-nums;
  text-align: right;
}

.dashboard-column-scroll {
  overflow-x: auto;
  margin-top: 1.25rem;
  padding-bottom: 0.5rem;
  scrollbar-color: #00c8ff transparent;
}

.dashboard-column-chart {
  display: grid;
  min-width: 820px;
  grid-template-columns: repeat(var(--dashboard-column-count), minmax(28px, 1fr));
  gap: 0.5rem;
  height: 245px;
}

.dashboard-column {
  position: relative;
  display: grid;
  min-width: 0;
  grid-template-rows: 24px 1fr 24px;
  gap: 0.35rem;
  padding: 0.25rem 0.15rem;
  border: 1px solid transparent;
  border-radius: 8px;
  background: transparent;
  color: var(--vp-c-text-2);
  cursor: pointer;
  font-family: inherit;
  font-size: 0.65rem;
  text-align: center;
}

.dashboard-column:hover,
.dashboard-column:focus-visible {
  outline: none;
  background: color-mix(in srgb, #00c8ff 7%, transparent);
}

.dashboard-column.is-selected {
  border-color: var(--dashboard-bar-color);
  background: color-mix(in srgb, var(--dashboard-bar-color) 7%, transparent);
  box-shadow:
    0 0 0 1px color-mix(in srgb, var(--dashboard-bar-color) 36%, transparent),
    0 0 16px color-mix(in srgb, var(--dashboard-bar-color) 32%, transparent);
}

.dashboard-column-track {
  position: relative;
  display: flex;
  align-items: flex-end;
  overflow: hidden;
  border-radius: 7px 7px 3px 3px;
  background: color-mix(in srgb, var(--vp-c-text-1) 6%, transparent);
}

.dashboard-column-fill {
  width: 100%;
  transform-origin: bottom;
  animation-name: dashboard-column-in;
}

.dashboard-tooltip {
  position: absolute;
  z-index: 5;
  right: 0.25rem;
  bottom: calc(100% + 0.45rem);
  width: max-content;
  max-width: 240px;
  padding: 0.42rem 0.58rem;
  border: 1px solid var(--dashboard-border);
  border-radius: 8px;
  background: var(--vp-c-bg-elv);
  box-shadow: var(--vp-shadow-3);
  color: var(--vp-c-text-1);
  font-size: 0.7rem;
  font-weight: 700;
  line-height: 1.25;
  opacity: 0;
  pointer-events: none;
  text-align: left;
  transform: translateY(4px);
  transition: opacity 140ms ease, transform 140ms ease;
}

.dashboard-bar-row:hover .dashboard-tooltip,
.dashboard-bar-row:focus-visible .dashboard-tooltip,
.dashboard-column:hover .dashboard-tooltip,
.dashboard-column:focus-visible .dashboard-tooltip {
  opacity: 1;
  transform: translateY(0);
}

.dashboard-column .dashboard-tooltip {
  right: 50%;
  bottom: auto;
  top: 1.7rem;
  transform: translate(50%, 4px);
}

.dashboard-column:hover .dashboard-tooltip,
.dashboard-column:focus-visible .dashboard-tooltip {
  transform: translate(50%, 0);
}

.dashboard-selection {
  margin: 1rem 0 0;
  padding: clamp(1rem, 2.5vw, 1.5rem);
  border: 1px solid rgba(0, 200, 255, 0.28);
  border-radius: 18px;
  background: color-mix(in srgb, #00c8ff 5%, var(--vp-c-bg-soft));
}

.dashboard-selection-header {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 1rem;
  margin-bottom: 1rem;
}

.dashboard-selection-header span {
  color: #00a8d6;
  font-size: 0.68rem;
  font-weight: 800;
  letter-spacing: 0.1em;
  text-transform: uppercase;
}

.dashboard-selection-header h3 {
  margin: 0.1rem 0 0.2rem;
  border: 0;
  font-size: 1.2rem;
}

.dashboard-selection-header p {
  margin: 0;
  color: var(--vp-c-text-2);
  font-size: 0.78rem;
}

.dashboard-selection-header button {
  flex: 0 0 auto;
  padding: 0.45rem 0.7rem;
  border: 1px solid var(--dashboard-border);
  border-radius: 999px;
  background: var(--vp-c-bg);
  color: var(--vp-c-text-2);
  cursor: pointer;
  font-family: inherit;
  font-size: 0.7rem;
  font-weight: 700;
}

.dashboard-selection-header button:hover,
.dashboard-selection-header button:focus-visible {
  border-color: #00c8ff;
  outline: none;
  color: var(--vp-c-text-1);
  box-shadow: 0 0 12px rgba(0, 200, 255, 0.16);
}

.dashboard-instrument-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 0.65rem;
  max-height: 520px;
  overflow-y: auto;
  padding-right: 0.25rem;
  scrollbar-color: #00c8ff transparent;
}

.dashboard-instrument-link {
  display: grid;
  min-width: 0;
  padding: 0.85rem;
  border: 1px solid var(--dashboard-border);
  border-radius: 12px;
  background: var(--vp-c-bg);
  color: var(--vp-c-text-1);
  text-decoration: none;
  transition: border-color 150ms ease, box-shadow 150ms ease, transform 150ms ease;
}

.dashboard-instrument-link:hover,
.dashboard-instrument-link:focus-visible {
  border-color: #00c8ff;
  outline: none;
  box-shadow: 0 0 15px rgba(0, 200, 255, 0.17);
  transform: translateY(-1px);
}

.dashboard-instrument-link code {
  overflow: hidden;
  padding: 0;
  background: transparent;
  color: #0084b8;
  font-size: 0.68rem;
  text-overflow: ellipsis;
  white-space: nowrap;
}

:global(.dark) .dashboard-instrument-link code,
:global(.dark) .dashboard-selection-header span {
  color: #53dcff;
}

.dashboard-instrument-link strong {
  margin: 0.22rem 0 0.1rem;
  overflow: hidden;
  font-size: 0.86rem;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.dashboard-instrument-link span,
.dashboard-instrument-link small {
  overflow: hidden;
  color: var(--vp-c-text-2);
  font-size: 0.7rem;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.dashboard-instrument-link small {
  margin-top: 0.3rem;
  color: var(--vp-c-text-3);
}

.dashboard-selection-hint {
  min-height: 2.8rem;
  margin: 1rem 0 0;
  padding: 0.75rem 1rem;
  border: 1px dashed var(--dashboard-border);
  border-radius: 12px;
  color: var(--vp-c-text-3);
  font-size: 0.78rem;
}

@keyframes dashboard-panel-in {
  from { opacity: 0; transform: translateY(6px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes dashboard-bar-in {
  from { opacity: 0; transform: scaleX(0); }
  to { opacity: 1; transform: scaleX(1); }
}

@keyframes dashboard-column-in {
  from { opacity: 0; transform: scaleY(0); }
  to { opacity: 1; transform: scaleY(1); }
}

@media (max-width: 960px) {
  .dashboard-metrics {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }

  .dashboard-instrument-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

@media (max-width: 700px) {
  .dashboard-chart-grid {
    grid-template-columns: 1fr;
  }

  .dashboard-chart-card.is-wide {
    grid-column: auto;
  }

  .dashboard-bar-row {
    grid-template-columns: minmax(90px, 0.45fr) minmax(90px, 1fr) 42px;
    gap: 0.5rem;
  }

  .dashboard-instrument-grid {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 480px) {
  .dashboard-overview {
    padding: 1.1rem;
    border-radius: 18px;
  }

  .dashboard-metrics {
    grid-template-columns: 1fr 1fr;
  }

  .dashboard-metric {
    padding: 0.8rem;
  }

  .dashboard-tab {
    min-width: 100px;
  }

  .dashboard-bar-row {
    grid-template-columns: 88px minmax(64px, 1fr) 38px;
  }

  .dashboard-selection-header {
    align-items: stretch;
    flex-direction: column;
  }

  .dashboard-selection-header button {
    width: fit-content;
  }
}

@media (prefers-reduced-motion: reduce) {
  .dashboard-panel,
  .dashboard-bar-fill,
  .dashboard-column-fill {
    animation: none;
  }
}
</style>
