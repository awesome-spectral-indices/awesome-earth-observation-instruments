import { defineConfig } from 'vitepress'

// https://vitepress.dev/reference/site-config
export default defineConfig({
  title: "AEOI",
  description: "Awesome Earth Observation Instruments",
  base: '/awesome-earth-observation-instruments/',
  themeConfig: {
    // https://vitepress.dev/reference/default-theme-config
    nav: [
      { text: 'Home', link: '/' },
      { text: 'Search Instruments', link: '/instruments/' },
      { text: 'Schema', link: '/schema' },
      { text: 'Python API', link: 'https://awesome-spectral-indices.github.io/xeo/' },
      {
        text: 'More',
        items: [
          { text: 'Dashboard', link: '/dashboard' },
          { text: 'Events', link: '/events' },
          { text: 'Contributing', link: '/contributing' },
          { text: 'Changelog', link: '/changelog' },
          { text: 'How to cite', link: '/publications' },
          { text: 'Funding', link: '/funding' },
        ],
      },      
    ],

    socialLinks: [
      { icon: 'github', link: 'https://github.com/awesome-spectral-indices/awesome-earth-observation-instruments' }
    ],

    search: {
      provider: 'local'
    },

    footer: {
      message: 'Released under the MIT License.',
      copyright: 'Copyright © 2026-present David Montero Loaiza'
    }

  }
})
