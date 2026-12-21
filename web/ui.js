const $ = (id) => document.getElementById(id)
function tag(name, cls = '', text) {
  const x = document.createElement(name)
  if (cls) x.className = cls
  if (text !== undefined) x.textContent = text
  return x
}
const paths = {
  plus: 'M12 5v14M5 12h14',
  cross: 'M6 6l12 12M6 18 18 6',
  edit: 'M16 4l4 4M4 20l5-1L21 7a2 2 0 0 0 0-3l-1-1a2 2 0 0 0-3 0L5 15z',
  upload: 'M4 15v4a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-4M7 8l5-5 5 5M12 3v12',
  download: 'M4 16v3a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-3M7 10l5 5 5-5M12 15V3',
  history: 'M3 5v5h5m-5 0a9 9 0 1 1 1 7M12 7v5l3 2',
  server: 'M4 3h16v7H4zM4 14h16v7H4zM7 6.5h1M7 17.5h1',
  graph: 'M6 4h12v5H6zM2 16h7v5H2zm13 0h7v5h-7zM12 9v3.5M5.5 16v-3.5h13V16',
  arrowRight: 'M4 12h16m-7-7 7 7-7 7',
  arrowLeft: 'M20 12H4m7-7-7 7 7 7',
  book: 'M12 6C8 3 6 3.5 2 4.5v14c4-1 6-1.5 10 1.5 4-3 6-2.5 10-1.5v-14c-4-1-6-1.5-10 1.5v14',
  copy: 'M9 8h10a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H9a2 2 0 0 1-2-2V10a2 2 0 0 1 2-2ZM16 5V4a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v10a2 2 0 0 0 2 2',
  external: 'M14 3h7v7M21 3 11 13M10 5H5a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-5',
  ok: 'M4 12l5 5L20 6',
}
const ns = 'http://www.w3.org/2000/svg'
function vector(name, props) {
  const e = document.createElementNS(ns, name)
  for (const [k, v] of Object.entries(props)) e.setAttribute(k, v)
  return e
}
function icon(name) {
  const svg = vector('svg', { viewBox: '0 0 24 24', class: 'icon', 'aria-hidden': 'true' })
  svg.append(vector('path', { d: paths[name] }))
  return svg
}
document.querySelectorAll('[data-icon]').forEach((x) => x.prepend(icon(x.dataset.icon)))
function button(label, cls, handler, symbol) {
  const b = tag('button', cls, label)
  b.type = 'button'
  if (symbol) b.prepend(icon(symbol))
  b.addEventListener('click', handler)
  return b
}
function link(label, url, cls = 'inlink') {
  const a = tag('a', cls, label)
  a.href = url
  a.target = '_blank'
  a.rel = 'noopener noreferrer'
  a.append(icon('external'))
  return a
}
let noticeTimer
function notify(msg) {
  clearTimeout(noticeTimer)
  $('toast').hidden = false
  $('toast').textContent = msg
  noticeTimer = setTimeout(() => ($('toast').hidden = true), 4200)
}
function modal(title, ...items) {
  $('modalHeading').textContent = title
  $('modalBody').replaceChildren(...items)
  if (!$('modal').open) $('modal').showModal()
  $('modal').scrollTop = 0
  $('modalHeading').focus({ preventScroll: true })
}
const close = () => $('modal').close()
$('closeModal').onclick = close
$('modal').addEventListener('click', (e) => {
  if (e.target !== $('modal')) return
  const r = e.target.getBoundingClientRect()
  if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom) close()
})
async function api(url, opts = {}) {
  let resp
  try {
    resp = await fetch(url, { ...opts, headers: { 'X-PaperLens': '1', ...opts.headers } })
  } catch {
    throw new Error('Сервер недоступен. Проверь, что Start.cmd запущен.')
  }
  let body
  try {
    body = await resp.json()
  } catch {
    throw new Error('Нет ответа приложения. Проверь окно Start.cmd.')
  }
  if (!resp.ok) throw new Error(body.error || 'Запрос не выполнен. Попробуй ещё раз.')
  return body
}
function plural(n, forms) {
  const x = n % 100,
    y = n % 10
  return n + ' ' + forms[x >= 11 && x <= 14 ? 2 : y === 1 ? 0 : y >= 2 && y <= 4 ? 1 : 2]
}
const count = (n) => plural(n, ['документ', 'документа', 'документов'])
const pages = (n) => plural(n, ['страница', 'страницы', 'страниц'])
const parts = (n) => plural(n, ['фрагмент', 'фрагмента', 'фрагментов'])

const fileURL = (key, page) => '/api/files/' + key + (page ? '#page=' + page : '')
const time = (ms) =>
  (ms / 1000).toLocaleString('ru-RU', { minimumFractionDigits: 1, maximumFractionDigits: 1 }) + ' с'
export {
  $,
  tag,
  button,
  link,
  icon,
  notify,
  modal,
  close,
  api,
  plural,
  count,
  pages,
  parts,
  fileURL,
  time,
}
