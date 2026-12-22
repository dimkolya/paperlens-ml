import { $, tag, button, link, modal, parts, count, time, fileURL } from './ui.js'
import { references, locationLabel, quoteParts } from './citations.js'

function bibTitle(hit) {
  return hit.arxiv ? hit.title : hit.filename
}

function original(hit) {
  return link(hit.page ? 'PDF, с. ' + hit.page : 'Скачать файл', fileURL(hit.doc, hit.page))
}

function excerpt(hit, claim) {
  const block = tag('div', 'excerpt')
  const p = tag('p', 'evidence')
  const actions = tag('div', 'actions')
  if (!claim) {
    p.textContent = hit.text
  } else {
    const [left, quote, right] = quoteParts(hit.text, claim)
    const before = tag('span', 'context-text', left)
    const after = tag('span', 'context-text', right)
    before.hidden = after.hidden = true
    p.append(before, tag('mark', '', quote), after)
    if (before.textContent || after.textContent) {
      const toggle = button('Показать контекст', 'inlink', () => {
        before.hidden = after.hidden = !before.hidden
        toggle.textContent = before.hidden ? 'Показать контекст' : 'Скрыть контекст'
        toggle.setAttribute('aria-expanded', String(!before.hidden))
      })
      toggle.setAttribute('aria-expanded', 'false')
      actions.append(toggle)
    }
  }
  if (hit.url) actions.append(link('arXiv', hit.url))
  actions.append(original(hit))
  block.append(p, actions)
  return block
}

function view(hit, mentions = []) {
  const entries = mentions.length ? mentions : [{ hit }]
  modal(bibTitle(hit), ...entries.map(({ hit, claim }) => excerpt(hit, claim)))
}

function sourceRow({ number, hit, mentions }) {
  const row = tag('li', 'reference')
  row.id = 'ref-' + number
  row.append(tag('span', 'number', '[' + number + ']'))
  const entry = tag('div')
  const h3 = tag('h3')
  if (hit.url) {
    const title = tag('a', 'title', bibTitle(hit))
    title.href = hit.url
    title.target = '_blank'
    title.rel = 'noreferrer noopener'
    h3.append(title)
  } else h3.textContent = bibTitle(hit)
  entry.append(h3)
  const meta = [hit.authors, hit.year].filter(Boolean).join(', ')
  if (meta) entry.append(tag('p', 'byline', meta))
  const actions = tag('div', 'refs')
  const label =
    mentions.length > 1 ? 'Цитаты (' + mentions.length + ')' : mentions.length ? 'Цитата' : 'Фрагмент'
  const show = button(label, 'inlink', () => view(hit, mentions))
  show.setAttribute('aria-label', label + ' из ' + bibTitle(hit))
  actions.append(show)
  if (hit.url) actions.append(link('arXiv', hit.url))
  const pages = new Map((mentions.length ? mentions : [{ hit }]).map(({ hit: h }) => [h.page, h]))
  for (const h of pages.values()) actions.append(original(h))
  entry.append(actions)
  row.append(entry)
  return row
}

function inlineRef({ number, hit, claim }) {
  const b = button('[' + number + ']', 'cite', () => view(hit, [{ hit, claim }]))
  b.title = hit.short + ', ' + locationLabel(hit)
  b.setAttribute('aria-label', 'Цитата ' + number + ', ' + b.title)
  b.setAttribute('aria-haspopup', 'dialog')
  const light = (on) => $('ref-' + number)?.classList.toggle('highlight', on)
  b.onmouseenter = b.onfocus = () => light(true)
  b.onmouseleave = b.onblur = () => light(false)
  return b
}

export function renderAnswer(r) {
  const { papers, mentions } = references(r)
  const content = document.createDocumentFragment()
  if (r.limitation) content.append(tag('p', 'notice', r.limitation))
  if (mentions.length) {
    for (const mention of mentions) {
      const row = tag('p', '', mention.claim.text)
      row.append(inlineRef(mention))
      content.append(row)
    }
  } else {
    content.append(tag('p', '', r.notice))
    // Similar documents are not references for an answer the model could not substantiate.
    if (!['outside', 'low_similarity'].includes(r.reason)) {
      const nearest = r.reviewed?.length ? r.reviewed.map((id) => r.sources[id - 1]) : r.sources
      for (const hit of nearest) {
        if (!papers.some((p) => p.hit.doc === hit.doc))
          papers.push({ hit, number: papers.length + 1, mentions: [] })
        if (papers.length === 2) break
      }
    }
  }
  $('answer').replaceChildren(content)
  $('sourcesTitle').textContent = mentions.length ? 'Источники' : 'Близкие по теме'
  $('sources').hidden = !papers.length
  $('sourceList').replaceChildren(...papers.map(sourceRow))
  $('responseTools').hidden = false
  $('save').hidden = $('copy').hidden = !mentions.length
  const trace = $('trace')
  trace.hidden = false
  trace.open = false
  $('traceTitle').textContent = mentions.length ? 'Как найден ответ' : 'Как прошёл поиск'
  $('elapsed').textContent = time(r.total_ms)
  $('steps').replaceChildren()
  trace.ontoggle = () => {
    if (trace.open && !$('steps').childElementCount) explain(r)
  }
}

function explain(r) {
  const steps = $('steps')
  const stats = tag('dl', 'search-stats')
  function item(name, value) {
    stats.append(tag('dt', '', name), tag('dd', '', value))
  }
  item('База', count(r.documents) + ', ' + parts(r.pool))
  item('Поиск', r.vector_db + ' и BM25')
  item('Эмбеддинги', r.embedding)
  item('Кандидатов на первом проходе', r.candidate_count.toLocaleString('ru-RU'))
  if (r.reviewed) item('После ранжирования', parts(r.reviewed.length) + ' из ' + r.sources.length)
  item('Проходов поиска', String(r.rounds))
  item('Ранжирование и ответ', r.model)
  if (r.usage?.calls) {
    const { thinking_calls: thinking, max_prompt: prompt, max_total: total, context } = r.usage
    item('Рассуждение Gemma', thinking ? 'Использовано' : 'Не использовано')
    if (r.usage.truncated) {
      item('Прервано по лимиту генерации', String(r.usage.truncated))
    }
    item('Самый длинный вход', prompt.toLocaleString('ru-RU') + ' токенов')
    item(
      'Вход и генерация за один вызов',
      'До ' + total.toLocaleString('ru-RU') + ' из ' + context.toLocaleString('ru-RU') + ' токенов'
    )
  }
  steps.append(stats)
  const searches = [
    r.english,
    ...(r.queries || []),
    ...r.flow.filter((x) => x.state === 'search').map((x) => x.query),
    r.refinement,
  ].filter(Boolean)
  if (searches.length) {
    steps.append(tag('h3', '', 'Поисковые запросы'))
    const queries = tag('ul')
    for (const q of new Set(searches)) queries.append(tag('li', '', q))
    steps.append(queries)
  }
  const reason = {
    outside: 'Вопрос не относится к тематике найденных работ.',
    low_similarity:
      'Сходство ниже порога ' + r.threshold.toLocaleString('ru-RU') + '. Модель не составляла ответ.',
    not_in_sources: 'В найденных отрывках нет достаточных оснований для ответа.',
    citation: 'Проверка ссылок или чисел не прошла.',
  }[r.reason]
  if (reason) steps.append(tag('p', '', reason))
  steps.append(
    tag('h3', '', 'Найденные фрагменты'),
    tag(
      'p',
      'note',
      (r.reviewed?.length ? 'Сначала идут фрагменты, которые отобрала Gemma. ' : '') +
        'Справа указано сходство с запросом. Оно не оценивает достоверность ответа.'
    )
  )
  const rows = tag('div', 'candidates')
  const sort = [...new Set([...(r.reviewed || []), ...r.sources.map((h) => h.id)])]
  for (const id of sort) {
    const h = r.sources[id - 1]
    const refs = r.claims.filter((c) => c.source === h.id).map((claim) => ({ hit: h, claim }))
    const open = button(h.short + ', ' + locationLabel(h), 'candidate', () => view(h, refs))
    open.append(tag('span', '', h.cosine.toFixed(3).replace('.', ',')))
    rows.append(open)
  }
  steps.append(rows)
}
