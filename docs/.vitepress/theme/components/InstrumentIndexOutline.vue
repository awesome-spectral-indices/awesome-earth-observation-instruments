<script setup lang="ts">
import { getScrollOffset } from 'vitepress'
import { computed, nextTick, onMounted, onUnmounted, ref, watch } from 'vue'
import { instrumentIndexOutline } from '../instrumentIndexOutline'

// Styled after VitePress's VPDocAsideOutline so it matches the other pages.
const mounted = ref(false)
const activeId = ref('')
const container = ref<HTMLElement>()
const marker = ref<HTMLElement>()

const items = computed(() => instrumentIndexOutline.value)
const ids = computed(() =>
  items.value.flatMap((item) => [item.id, ...item.children.map((child) => child.id)])
)

function updateActive() {
  const offset = getScrollOffset() + 4
  let current = ''
  for (const id of ids.value) {
    const heading = document.getElementById(id)
    if (heading && heading.getBoundingClientRect().top <= offset) current = id
  }
  activeId.value = current
}

function updateMarker() {
  if (!marker.value || !container.value) return
  const link = container.value.querySelector<HTMLElement>(
    `a[href="#${CSS.escape(activeId.value)}"]`
  )
  if (link) {
    marker.value.style.top = `${link.offsetTop + 39}px`
    marker.value.style.opacity = '1'
  } else {
    marker.value.style.opacity = '0'
  }
}

watch(activeId, () => nextTick(updateMarker))
watch(ids, () => nextTick(() => {
  updateActive()
  updateMarker()
}))

onMounted(() => {
  mounted.value = true
  window.addEventListener('scroll', updateActive, { passive: true })
  nextTick(updateActive)
})

onUnmounted(() => {
  window.removeEventListener('scroll', updateActive)
})
</script>

<template>
  <nav
    v-if="mounted && items.length"
    ref="container"
    aria-labelledby="instrument-index-outline-label"
    class="instrument-index-outline"
  >
    <div class="content">
      <div ref="marker" class="outline-marker" />

      <div
        id="instrument-index-outline-label"
        aria-level="2"
        class="outline-title"
        role="heading"
      >
        On this page
      </div>

      <ul class="root">
        <li v-for="item in items" :key="item.id">
          <a
            class="outline-link"
            :class="{ active: activeId === item.id }"
            :href="`#${item.id}`"
            :title="item.label"
          >
            {{ item.label }}
          </a>
          <ul v-if="item.children.length" class="nested">
            <li v-for="child in item.children" :key="child.id">
              <a
                class="outline-link"
                :class="{ active: activeId === child.id }"
                :href="`#${child.id}`"
                :title="child.label"
              >
                {{ child.label }}
              </a>
            </li>
          </ul>
        </li>
      </ul>
    </div>
  </nav>
</template>

<style scoped>
.content {
  position: relative;
  border-left: 1px solid var(--vp-c-divider);
  padding-left: 16px;
  font-size: 13px;
  font-weight: 500;
}

.outline-marker {
  position: absolute;
  top: 32px;
  left: -1px;
  z-index: 0;
  opacity: 0;
  width: 2px;
  border-radius: 2px;
  height: 18px;
  background-color: var(--vp-c-brand-1);
  transition:
    top 0.25s cubic-bezier(0, 1, 0.5, 1),
    background-color 0.5s,
    opacity 0.25s;
}

.outline-title {
  line-height: 32px;
  font-size: 14px;
  font-weight: 600;
}

.root {
  position: relative;
  z-index: 1;
}

.nested {
  padding-right: 16px;
  padding-left: 16px;
}

.outline-link {
  display: block;
  line-height: 32px;
  font-size: 14px;
  font-weight: 400;
  color: var(--vp-c-text-2);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  transition: color 0.5s;
}

.outline-link:hover,
.outline-link.active {
  color: var(--vp-c-text-1);
  transition: color 0.25s;
}
</style>
