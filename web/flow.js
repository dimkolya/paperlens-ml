import { $, tag, button, modal, notify, parts, plural, time } from './ui.js'

const diagram = '/assets/states.svg'
const reasons = {
  outside: 'Вопрос не относится к доступным работам.',
  low_similarity: 'Найденные тексты слишком далеки от вопроса.',
  partial: 'Нашлась только часть сведений.',
  comparison: 'Нужны пример применения и сравнение методов.',
  overview: 'Ищу описания разных подходов в первоисточниках.',
  missing_evidence: 'Первичный поиск не дал прямого подтверждения.',
  memory_limit: 'Не хватает замера памяти для заданных условий.',
  citation: 'Вывод не прошёл проверку по источнику.',
  not_in_sources: 'Не удалось найти подтверждённый ответ.',
}
const verdicts = {
  enough: 'Есть прямое подтверждение.',
  partial: 'Данных пока недостаточно.',
  none: 'Нет прямого подтверждения.',
  fallback: 'Сохранён исходный порядок поиска.',
}

export function detail(event, result) {
  switch (event.state) {
    case 'plan':
      return event.translation || result.question
    case 'search':
      return (
        (event.round === 1 ? 'В первой выборке ' : 'Добавлено ') +
        parts(event.added) +
        '. ' +
        (event.searches ? 'Ищу определения в первоисточниках.' : event.query)
      )
    case 'rank': {
      const first = event.kept.slice(0, 3).map((id) => result.sources[id - 1])
      const names = first.map((h) => h.short + (h.page ? ', с. ' + h.page : ', фр. ' + h.n))
      return (
        'Отобрано ' +
        event.kept.length +
        ' из ' +
        event.candidates.length +
        '. ' +
        (event.gap === 'memory_limit' ? reasons.memory_limit : verdicts[event.verdict]) +
        (names.length ? ' В начале списка — ' + names.join(' · ') : '')
      )
    }
    case 'expand':
    case 'correct':
      return (reasons[event.reason] || '') + ' ' + event.query
    case 'draft':
      return 'Gemma формулирует ответ по выбранным фрагментам и связывает каждый тезис с цитатой.'
    case 'check':
      return event.proposed
        ? 'Подтверждено тезисов — ' +
            event.accepted +
            ' из ' +
            event.proposed +
            '. Проверены цитаты, числа и смысл.'
        : 'В черновике не осталось тезисов с подходящими цитатами.'
    case 'answer':
      return (
        plural(event.citations, ['цитата', 'цитаты', 'цитат']) +
        ' · ' +
        plural(new Set(result.claims.map((c) => result.sources[c.source - 1].doc)).size, [
          'источник',
          'источника',
          'источников',
        ]) +
        '. ' +
        result.model +
        ' и ' +
        result.embedding +
        '.'
      )
    case 'empty':
      return result.notice || reasons[event.reason]
  }
}

function highlight(svg, states) {
  const edges = new Set(states.slice(1).map((state, i) => states[i] + '-' + state))
  const last = states.at(-1)
  svg.querySelectorAll('[data-edge]').forEach((arrow) => {
    const on = edges.has(arrow.dataset.edge)
    arrow.setAttribute('stroke', on ? '#294cc5' : last ? '#c1cbd9' : '#778aa5')
    arrow.setAttribute('stroke-width', on ? 3.4 : 2)
    arrow.setAttribute('marker-end', on ? 'url(#pl-on)' : 'url(#pl-base)')
  })
  svg.querySelectorAll('[data-node]').forEach((group) => {
    const state = group.dataset.node
    const here = state === last
    const visited = states.includes(state)
    const color =
      state === 'answer'
        ? '#117256'
        : state === 'empty'
          ? '#445573'
          : state === 'correct'
            ? '#95580e'
            : '#294cc5'
    const box = group.querySelector('rect')
    box.setAttribute('stroke', visited ? color : '#a9b5c8')
    box.setAttribute('stroke-width', visited ? 2.4 : 1.5)
    box.setAttribute(
      'fill',
      here ? color : visited ? (state === 'correct' ? '#fff5dc' : '#edf2ff') : '#fff'
    )
    for (const label of group.querySelectorAll('text')) {
      label.setAttribute('fill', here ? '#fff' : visited ? '#162e70' : '#53647c')
    }
  })
}

function renderDiagram(template, portrait) {
  const svg = document.importNode(template, true)
  if (portrait) {
    svg.setAttribute('viewBox', '0 0 430 436')
    svg.querySelector('#pl-background').setAttribute('width', 430)
    svg.querySelector('#pl-notes').remove()
    for (const e of svg.querySelectorAll('[data-edge]')) e.setAttribute('d', e.dataset.narrow)
    for (const node of svg.querySelectorAll('[data-node]')) {
      const [x, y, w] = node.dataset.narrow.split(' ').map(Number)
      node.setAttribute('transform', 'translate(' + x + ' ' + y + ')')
      const box = node.querySelector('rect')
      box.setAttribute('width', w)
      box.setAttribute('height', 44)
      node.lastElementChild.remove()
      const label = node.querySelector('text')
      label.setAttribute('x', w / 2)
      label.setAttribute('y', 28)
      label.setAttribute('font-size', 18)
    }
  }
  return svg
}

let active = null
let template
export async function showGraph(readResult = () => null) {
  try {
    if (!template) {
      const response = await fetch(diagram)
      if (!response.ok) throw new Error()
      const doc = new DOMParser().parseFromString(await response.text(), 'image/svg+xml')
      if (doc.documentElement.localName !== 'svg') throw new Error()
      template = doc.documentElement
    }
  } catch {
    notify('Не удалось открыть схему. Проверь подключение к локальному серверу.')
    return
  }
  // A slow first SVG request can finish after the answer has arrived.
  let result = readResult()
  const graph = tag('div', 'graph')
  const head = tag('div', 'graph-title')
  const intro = tag('span', 'graph-question')
  const save = button(
    'Скачать SVG',
    'inlink',
    () => {
      const a = tag('a')
      a.href = URL.createObjectURL(
        new Blob([new XMLSerializer().serializeToString(svg)], { type: 'image/svg+xml' })
      )
      a.download = 'PaperLens.svg'
      a.click()
      setTimeout(() => URL.revokeObjectURL(a.href), 1000)
    },
    'download'
  )
  head.append(intro, save)
  const scroll = tag('div', 'graph-scroll')
  scroll.setAttribute('role', 'region')
  scroll.setAttribute('aria-label', 'Схема переходов')
  const portrait = window.matchMedia('(max-width: 910px)')
  let svg = renderDiagram(template, portrait.matches)
  scroll.append(svg)
  const controls = tag('div', 'graph-controls')
  const range = tag('input')
  range.type = 'range'
  range.min = 1
  range.step = 1
  range.setAttribute('aria-label', 'Шаг обработки вопроса')
  const before = button('Назад', 'quiet', () => step(+range.value - 1), 'arrowLeft')
  const next = button('Далее', 'quiet', () => step(+range.value + 1), 'arrowRight')
  const position = tag('span', 'graph-position')
  controls.append(before, range, next, position)
  const legend = tag('div', 'graph-info')
  legend.setAttribute('aria-live', 'polite')
  const name = tag('h3')
  const description = tag('div')
  legend.append(name, description)
  graph.append(head, scroll, controls, legend)
  function step(index) {
    const events = result.flow
    const item = events[index - 1]
    if (!item) return
    const label = svg.querySelector('[data-node="' + item.state + '"] text').textContent
    position.textContent = index + ' / ' + events.length
    range.max = events.length
    range.value = index
    range.setAttribute('aria-valuetext', 'Шаг ' + index + ' из ' + events.length + '. ' + label)
    before.disabled = index === 1
    next.disabled = index === events.length
    highlight(
      svg,
      events.slice(0, index).map((e) => e.state)
    )
    const row = [label]
    if (item.round) row.push('Поиск ' + item.round + ' из ' + result.rounds)
    if (item.ms) row.push(item.ms < 100 ? item.ms + ' мс' : time(item.ms))
    if (index === events.length) row.push('Всего ' + time(result.total_ms))
    name.textContent = row.join(' · ')
    description.textContent = detail(item, result)
  }
  range.oninput = () => step(+range.value)
  function update(data) {
    result = data
    intro.textContent = result?.previous
      ? result.previous + ' → ' + result.question
      : result?.question || 'Как PaperLens работает с вопросом'
    controls.hidden = !result?.flow
    if (result?.flow) step(result.flow.length)
    else if (result?.path) {
      highlight(svg, result.path)
      name.textContent = result.step
      description.textContent =
        'Подсвечен текущий этап. После ответа можно будет разобрать каждый переход.'
    } else {
      name.textContent = 'До трёх проходов по локальной базе'
      description.textContent =
        'Qdrant ищет близкие по смыслу фрагменты по векторам EmbeddingGemma. BM25 учитывает совпадения слов. Gemma ранжирует отрывки, подбирает уточнение и сверяет ответ с цитатами. Если подтверждения нет, поиск завершается без ответа.'
    }
  }
  function adapt() {
    svg = renderDiagram(template, portrait.matches)
    scroll.replaceChildren(svg)
    if (result?.flow) step(+range.value)
    else update(result)
  }
  portrait.addEventListener('change', adapt)
  active = { graph, update }
  $('modal').addEventListener(
    'close',
    () => {
      portrait.removeEventListener('change', adapt)
      if (active?.graph === graph) active = null
    },
    { once: true }
  )
  modal('Граф состояний', graph)
  update(result)
}

export function syncGraph(result) {
  if (active?.graph.isConnected && $('modal').open) active.update(result)
}
