import { $, api, tag, button, modal, close, notify, count, plural } from './ui.js'
import { documentTools } from './documents.js'
import { renderAnswer } from './sources.js'
import { showGraph, syncGraph } from './flow.js'
import { plain, followUpTerms } from './citations.js'

const input = $('question')
const placeholder = input.placeholder
let docs = [],
  models = {},
  vectors = {},
  history = [],
  current = null,
  live = null,
  previous = '',
  hint = '',
  busy = false
const prompts = $('prompts').querySelectorAll('button')
let connectionError = ''

function setDocs(next) {
  docs = next
  const papers = docs.filter((d) => d.arxiv).length
  const personal = docs.length - papers
  $('mine').hidden = !docs.some((d) => !d.builtin)
  $('examples').hidden = !papers
  $('heading').textContent = papers ? 'Поиск по статьям' : 'Поиск по документам'
  const summary = []
  if (papers)
    summary.push(plural(papers, ['статья', 'статьи', 'статей']) + ' с arXiv по машинному обучению')
  if (personal) summary.push(plural(personal, ['файл', 'файла', 'файлов']))
  $('subtitle').textContent = summary.join(' и ') || 'Добавь документ, чтобы задать первый вопрос.'
  setBusy(busy)
}

function setBusy(value) {
  busy = value
  for (const id of ['edit', 'clearContext', 'history', 'mine', 'upload', 'back', 'question', 'status'])
    $(id).disabled = busy
  $('send').disabled = busy || !docs.length
  for (const action of prompts) action.disabled = busy
}

async function refresh() {
  try {
    const data = await api('/api/status')
    models = data.models
    vectors = data.vectors || {}
    setDocs(data.docs)
    connectionError = models.ready
      ? ''
      : models.running
        ? 'Запусти Setup.cmd. Не установлены модели ' + models.missing.join(', ') + '.'
        : 'Запусти Ollama, чтобы отвечать на вопросы.'
    if (!connectionError && !vectors.ready)
      connectionError = vectors.error || 'Индекс Qdrant не готов. Перезапусти PaperLens.'
  } catch (e) {
    models = {}
    vectors = {}
    connectionError = e.message
  }
  $('offline').hidden = !connectionError
  $('offline').textContent = connectionError
  $('state').textContent = connectionError ? 'Нет связи' : 'Модели'
  $('status').classList.toggle('problem', Boolean(connectionError))
}

function stats() {
  const list = tag('dl', 'search-stats')
  const rows = [
    ['Ответы и ранжирование', models.chat],
    ['Рассуждение при ответе', models.thinking ? 'Включено' : 'Недоступно'],
    ['Окно контекста', models.context && models.context.toLocaleString('ru-RU') + ' токенов'],
    ['Эмбеддинги', models.embedding],
    ['Векторная база', vectors.ready ? vectors.engine + ' ' + vectors.version : 'Нет связи'],
    ['Размерность вектора', vectors.size],
    ['Индекс', vectors.indexed ? 'HNSW' : vectors.ready ? 'Полный перебор' : '—'],
    ['Метрика', vectors.distance === 'Cosine' ? 'Косинусное сходство' : vectors.distance],
    ['В базе', count(docs.length)],
    ['Страниц PDF', docs.reduce((s, d) => s + (d.pages || 0), 0).toLocaleString('ru-RU')],
    ['Векторов в Qdrant', vectors.points?.toLocaleString('ru-RU')],
  ]
  for (const [label, value] of rows) list.append(tag('dt', '', label), tag('dd', '', value || '—'))
  const note = tag(
    'p',
    'note',
    connectionError ||
      'Обе модели работают на этом компьютере. Через три минуты простоя Ollama освобождает память.'
  )
  const actions = tag('div', 'actions')
  actions.append(button('Граф состояний', 'inlink', () => showGraph(() => current || live), 'graph'))
  if (models.running)
    actions.append(
      button('Выгрузить модели', 'button secondary', async (e) => {
        const unload = e.currentTarget
        unload.disabled = true
        try {
          const data = await api('/api/unload', { method: 'POST' })
          if (unload.isConnected && $('modal').open) close()
          notify(data.stopped.length ? 'Память освобождена' : 'Модели уже выгружены')
        } catch (error) {
          note.textContent = error.message
        } finally {
          unload.disabled = false
        }
      })
    )
  actions.append(
    button('Проверить связь', 'quiet', async () => {
      await refresh()
      if (actions.isConnected && $('modal').open) stats()
    })
  )
  modal('Модели и поиск', list, note, actions)
}
$('status').onclick = async () => {
  await refresh()
  if (!busy) stats()
}
$('graphOpen').onclick = () => showGraph(() => current || live)

function focusQuestion() {
  input.focus({ preventScroll: true })
  $('composer').scrollIntoView({ block: 'nearest' })
}
function context(value = '', terms = '', followUp = '') {
  previous = value
  hint = terms
  $('context').hidden = !value
  $('contextText').textContent = followUp || 'Уточнение к предыдущему вопросу'
  $('contextText').title = value
  input.placeholder = value ? 'Уточни условия или задай следующий вопрос' : placeholder
}
$('clearContext').onclick = () => {
  context()
  focusQuestion()
}

function resizeInput() {
  input.rows = 2
  const lineHeight = parseFloat(getComputedStyle(input).lineHeight)
  if (lineHeight)
    input.rows = Math.max(2, Math.min(7, Math.ceil((input.scrollHeight - 1) / lineHeight)))
}

function home(focus = false, draft = '') {
  if (busy) return
  current = null
  live = null
  $('landing').hidden = false
  $('result').hidden = true
  context()
  $('inputHome').append($('composer'))
  input.value = draft
  resizeInput()
  window.scrollTo(0, 0)
  if (focus) focusQuestion()
}

function showQuestion(question, prior) {
  $('landing').hidden = true
  $('result').hidden = false
  $('inputResult').append($('composer'))
  $('inputResult').hidden = true
  $('asked').textContent = question
  $('prior').textContent = prior ? 'После вопроса «' + prior + '»' : ''
  $('prior').hidden = !prior
  $('answer').replaceChildren()
  $('sourceList').replaceChildren()
  $('sources').hidden = true
  $('trace').hidden = true
  $('responseTools').hidden = true
  $('asked').focus({ preventScroll: true })
  window.scrollTo(0, 0)
}

function showResult(r) {
  current = r
  live = null
  syncGraph(r)
  showQuestion(r.question, r.previous)
  $('pending').hidden = true
  renderAnswer(r)
  $('inputResult').hidden = false
  input.value = ''
  const subject = [r.previous, r.question].filter(Boolean).join(' ').slice(-650)
  const terms = followUpTerms(r)
  if (r.claims.length || r.previous) context(subject, terms, r.follow_up)
  else context()
  resizeInput()
}

documentTools({
  getDocs: () => docs,
  setDocs,
  setBusy,
  focusQuestion,
  removeReferences(key) {
    const touches = (r) => r.sources.some((s) => s.doc === key)
    history = history.filter((r) => !touches(r))
    if (current && touches(current)) {
      setBusy(false)
      home(true, input.value)
    }
  },
})

$('copy').onclick = async () => {
  if (!current) return
  const text = plain(current)
  try {
    await navigator.clipboard.writeText(text)
    notify('Ответ со ссылками скопирован')
  } catch {
    const field = tag('textarea')
    field.setAttribute('aria-label', 'Ответ со ссылками')
    field.readOnly = true
    field.value = text
    modal('Скопируй ответ', field)
    field.select()
  }
}
$('save').onclick = () => {
  if (!current) return
  const a = tag('a')
  a.href = URL.createObjectURL(new Blob([plain(current)], { type: 'text/plain;charset=utf-8' }))
  a.download = 'PaperLens.txt'
  a.click()
  setTimeout(() => URL.revokeObjectURL(a.href), 1000)
}

async function ask(value) {
  if (busy) return
  const q = value.trim()
  if (q.length < 3) {
    notify('Напиши хотя бы три символа.')
    focusQuestion()
    return
  }
  // Enter can arrive while the initial library status is still in flight.
  if (connectionError || !docs.length) {
    setBusy(true)
    try {
      await refresh()
    } finally {
      setBusy(false)
    }
    if (connectionError) {
      stats()
      return
    }
  }
  if (!docs.length) {
    $('upload').click()
    return
  }
  const ticket = crypto.randomUUID()
  const request = { question: q, previous, hint, ticket }
  showQuestion(q, previous)
  setBusy(true)
  current = null
  const pending = $('pending')
  live = { question: q, step: 'Разбираю вопрос…', path: ['plan'] }
  $('responseTools').hidden = false
  $('save').hidden = $('copy').hidden = true
  pending.hidden = false
  pending.textContent = 'Поиск по документам…'
  let active = true
  const poll = setInterval(async () => {
    try {
      const data = await api('/api/progress/' + ticket)
      if (active && data.step && data.path.length >= (live?.path.length || 0)) {
        live = { ...data, question: q }
        pending.textContent = (data.round > 1 ? 'Поиск ' + data.round + ' · ' : '') + data.step
        syncGraph(live)
      }
    } catch {
      // The response to /ask reports connection errors. A failed progress poll is harmless.
    }
  }, 850)
  try {
    const result = await api('/api/ask', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(request),
    })
    result.priorTerms = request.hint
    showResult(result)
    history.unshift(result)
    history.length = Math.min(25, history.length)
  } catch (e) {
    pending.hidden = true
    if ($('modal').open) close()
    live = null
    $('responseTools').hidden = true
    $('answer').replaceChildren(
      tag('p', 'problem', e.message),
      button('Повторить запрос', 'button secondary', () => ask(q))
    )
    $('inputResult').hidden = false
    input.value = q
    resizeInput()
  } finally {
    active = false
    clearInterval(poll)
    setBusy(false)
  }
}

$('history').onclick = () => {
  const items = history.map((r) =>
    button(r.question, 'hist', () => {
      close()
      showResult(r)
    })
  )
  if (history.length)
    items.push(
      button('Очистить историю', 'inlink', () => {
        history = []
        close()
      })
    )
  else items.push(tag('p', '', 'В этой вкладке пока нет ответов.'))
  items.push(tag('p', 'note', 'Вопросы и ответы хранятся до перезагрузки вкладки.'))
  modal('История вопросов', ...items)
}
$('back').onclick = () => home(true)
$('edit').onclick = () => {
  const prev = current ? current.previous : previous
  const terms = current ? current.priorTerms : hint
  home(false, $('asked').textContent)
  if (prev) context(prev, terms)
  focusQuestion()
  input.setSelectionRange(input.value.length, input.value.length)
}
$('logo').onclick = (e) => {
  e.preventDefault()
  home()
}
$('composer').onsubmit = (e) => {
  e.preventDefault()
  ask(input.value)
}
input.oninput = resizeInput
input.onkeydown = (e) => {
  if (e.key === 'Enter' && !e.shiftKey && !e.isComposing) {
    e.preventDefault()
    ask(input.value)
  }
}
function fromHash() {
  const target = location.hash
  if (target !== '#graph' && target !== '#index') return
  window.history.replaceState(null, '', location.pathname + location.search)
  if (target === '#graph') showGraph(() => current || live)
  else $('status').click()
}
window.addEventListener('hashchange', fromHash)
for (const prompt of prompts) prompt.onclick = () => ask(prompt.textContent.replace(/\s+/g, ' '))
if (location.hash === '#index') fromHash()
else {
  fromHash()
  refresh()
}
