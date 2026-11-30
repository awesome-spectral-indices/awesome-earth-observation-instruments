import { shallowRef } from 'vue'

export type InstrumentIndexOutlineItem = {
  id: string
  label: string
  children: InstrumentIndexOutlineItem[]
}

// The search page writes the groups it currently shows and the aside outline
// reads them, so the outline follows the search and filters. VitePress's own
// outline only reads the headings once, when the page loads.
export const instrumentIndexOutline = shallowRef<InstrumentIndexOutlineItem[]>([])
