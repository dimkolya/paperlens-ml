import { $, api, tag, button, link, icon, modal, close, notify, fileURL, pages, parts } from './ui.js'

export function documentTools({ getDocs, setDocs, setBusy, removeReferences, focusQuestion }) {
  function done() {
    close()
    focusQuestion()
  }

  function about(doc) {
    const actions = tag('div', 'actions')
    actions.append(link(doc.pages ? 'Открыть PDF' : 'Скачать файл', fileURL(doc.key), 'button primary'))
    if (doc.arxiv) actions.append(link('arXiv', 'https://arxiv.org/abs/' + doc.arxiv))
    if (!doc.builtin) actions.append(button('Удалить из базы', 'quiet danger', () => remove(doc)))
    const title = doc.arxiv ? doc.title : doc.filename
    const info = [doc.authors, doc.year, doc.pages ? pages(doc.pages) : '', parts(doc.pieces)].filter(
      Boolean
    )
    modal(title, tag('p', '', info.join(', ')), actions)
  }

  function remove(doc) {
    const actions = tag('div', 'actions')
    const confirm = button('Удалить', 'button secondary danger', async () => {
      confirm.disabled = true
      setBusy(true)
      try {
        const out = await api('/api/files/' + doc.key, { method: 'DELETE' })
        setDocs(out.docs)
        removeReferences(doc.key)
        if (actions.isConnected) close()
        notify('Копия удалена из базы')
      } catch (e) {
        modal('Не удалось удалить файл', tag('p', '', e.message))
      } finally {
        setBusy(false)
      }
    })
    actions.append(button('Отмена', 'button secondary', close), confirm)
    modal(
      'Удалить из базы?',
      tag('p', 'block', doc.filename),
      tag(
        'p',
        '',
        'Исходный файл останется на диске. Из PaperLens исчезнут копия, фрагменты и связанные ответы в этой вкладке.'
      ),
      actions
    )
  }

  $('mine').onclick = () => {
    const items = getDocs()
      .filter((d) => !d.builtin)
      .map((d) => button(d.arxiv ? d.title : d.filename, 'hist', () => about(d)))
    modal('Мои документы', ...items)
  }

  $('upload').onclick = () => {
    const field = tag('input')
    field.type = 'file'
    field.multiple = true
    field.hidden = true
    field.id = 'selectFiles'
    field.accept = '.pdf,.txt,.docx,.md'
    const box = button('Выбрать файлы', 'drop', () => field.click(), 'upload')
    box.append(tag('small', '', 'или перетащи их сюда'))
    const log = tag('div', 'upload-log')
    log.setAttribute('role', 'status')
    const form = tag('form', 'import-paper'),
      ref = tag('input')
    ref.type = 'text'
    ref.id = 'paperLink'
    ref.placeholder = 'arxiv.org/abs/2212.09748'
    ref.required = true
    ref.maxLength = 110
    ref.autocomplete = 'off'
    const label = tag('label', '', 'Ссылка или номер статьи на arXiv')
    label.htmlFor = ref.id
    const submit = tag('button', 'button secondary', 'Добавить')
    submit.type = 'submit'
    const line = tag('div', 'fields')
    line.append(ref, submit)
    form.append(label, line, tag('p', 'note', 'Для загрузки с arXiv нужен интернет.'))
    const actions = tag('div', 'actions')
    let processing = false

    async function add(items) {
      if (!items.length || processing) return
      processing = true
      setBusy(true)
      box.disabled = true
      form.inert = true
      actions.replaceChildren()
      log.replaceChildren()
      let success = false
      try {
        for (const item of items) {
          const web = typeof item === 'string'
          const row = tag('p', 'upload-row', (web ? 'Загрузка статьи' : item.name) + '. Индексация…')
          log.append(row)
          try {
            let data
            if (web) {
              const reference = item.replace(/^(?:www\.)?arxiv\.org\//i, 'https://arxiv.org/')
              data = await api('/api/arxiv', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ reference }),
              })
            } else {
              if (item.size > 45 * 1024 * 1024) throw new Error('Файл больше 45 МиБ.')
              const body = new FormData()
              body.append('document', item)
              data = await api('/api/files', { method: 'POST', body })
            }
            setDocs(data.docs)
            const doc = getDocs().find((d) => d.key === data.key)
            success = true
            if (web) ref.value = ''
            const name = doc.arxiv ? doc.title : doc.filename
            row.replaceChildren(
              icon('ok'),
              document.createTextNode(
                name + '. ' + (data.created ? 'В поиске ' + parts(doc.pieces) + '.' : 'Уже в базе.')
              )
            )
          } catch (e) {
            row.className = 'upload-row problem'
            row.textContent = (web ? '' : item.name + '. ') + e.message
          }
        }
      } finally {
        processing = false
        setBusy(false)
        box.disabled = false
        form.inert = false
        field.value = ''
      }
      if (success) {
        const next = button('Задать вопрос', 'button primary', done)
        actions.append(next)
        if ($('modal').open && log.isConnected) next.focus()
      }
      if (!$('modal').open || !log.isConnected) notify(log.textContent)
    }

    field.onchange = () => add(Array.from(field.files))
    box.ondragover = (e) => {
      e.preventDefault()
      box.classList.add('over')
    }
    box.ondragleave = () => box.classList.remove('over')
    box.ondrop = (e) => {
      e.preventDefault()
      box.classList.remove('over')
      add(Array.from(e.dataTransfer.files))
    }
    form.onsubmit = (e) => {
      e.preventDefault()
      add([ref.value.trim()])
    }
    const help = tag(
      'p',
      'note',
      'PDF с текстом, DOCX, TXT или MD. До 45 МиБ на файл. Копии останутся на этом компьютере.'
    )
    modal('Добавить документ', field, box, help, form, log, actions)
  }
}
