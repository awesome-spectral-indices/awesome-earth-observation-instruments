<script setup lang="ts">
import { withBase } from 'vitepress'
</script>

<template>
  <nav class="landing-actions" aria-label="Catalogue actions">
    <div class="landing-action-row">
      <div class="landing-action-group">
        <a
          class="landing-action landing-action-primary"
          :href="withBase('/instruments/')"
          aria-label="Search instruments in the catalogue"
        >
          Search Instruments
        </a>
        <span class="landing-action-label">Explore</span>
      </div>
      <div class="landing-action-group">
        <a
          class="landing-action landing-action-secondary"
          href="https://awesome-spectral-indices.github.io/xeo/"
          aria-label="Explore the catalogue through the Python API"
        >
          Python API <span class="landing-action-symbol" aria-hidden="true">↗</span>
        </a>
        <span class="landing-action-label">Code</span>
      </div>
      <div class="landing-action-group">
        <a
          class="landing-action landing-action-secondary"
          href="https://doi.org/10.5194/isprs-archives-L-4-W1-2026-167-2026"
          aria-label="Read the catalogue paper"
        >
          Read the paper <span class="landing-action-symbol" aria-hidden="true">↗</span>
        </a>
        <span class="landing-action-label">Paper</span>
      </div>
    </div>
  </nav>
</template>
