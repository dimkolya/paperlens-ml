import test from 'node:test'
import assert from 'node:assert/strict'
import { plain, references, quoteParts, followUpTerms } from '../web/citations.js'

test('a follow-up keeps terms from every method in a long overview', () => {
  const sources = Array.from({ length: 7 }, (_, i) => ({ id: i + 1, short: 'Method' + i }))
  const claims = sources.map(({ id }) => ({
    source: id,
    role: 'fact',
    text: 'Здесь подробно объясняется принцип. '.repeat(5),
  }))
  const terms = followUpTerms({ mode: 'overview', sources, claims })
  assert.ok(Array.from(terms).length <= 540)
  assert.deepEqual(
    terms.split('\n'),
    sources.map((s) => s.short)
  )
  const choice = { role: 'choice', text: 'Мой выбор.' }
  const setup = { role: 'setup', text: 'Параметры.' }
  assert.equal(followUpTerms({ mode: 'advice', claims: [choice, setup] }), choice.text)
  assert.equal(followUpTerms({ mode: 'overview', claims: [] }), '')
})

test('quote boundaries match Python after and inside supplementary characters', () => {
  const source = '🦩 Model 🐱. Results.'
  const pieces = quoteParts(source, { start: 2, end: 10 })
  assert.deepEqual(pieces, ['🦩 ', 'Model 🐱.', ' Results.'])
  assert.equal(pieces.join(''), source)
})

const sources = [
  {
    id: 1,
    doc: 'a',
    n: 1,
    page: 4,
    title: 'First',
    arxiv: 'x',
    url: 'https://arxiv.org/abs/1706.03762v7',
  },
  {
    id: 2,
    doc: 'a',
    n: 3,
    page: 6,
    title: 'First',
    arxiv: 'x',
    url: 'https://arxiv.org/abs/1706.03762v7',
  },
  { id: 3, doc: 'b', n: 1, filename: 'note.txt' },
]
const example = {
  sources,
  question: 'Что сравнивают?',
  claims: [
    { text: 'Первый метод.', source: 2, quote: 'Study A.' },
    { text: 'Второй метод.', source: 3, quote: 'Study B.' },
    { text: 'Время обучения.', source: 1, quote: 'Training time.' },
  ],
}

test('one reference per document, preserving page and quote per mention', () => {
  const { papers, mentions } = references(example)
  assert.equal(papers.length, 2)
  assert.deepEqual(
    mentions.map((m) => m.number),
    [1, 2, 1]
  )
  assert.deepEqual(
    papers[0].mentions.map((m) => m.hit.page),
    [6, 4]
  )
  assert.equal(papers[0].mentions[1].claim.quote, 'Training time.')
})
test('on-screen citations and plain text use the same numbers', () => {
  const text = plain(example)
  assert.equal(text.match(/https:/g).length, 1)
  assert.ok(text.includes('Первый метод. [1, с. 6]'))
  assert.ok(text.includes('Второй метод. [2, фр. 1]'))
  assert.ok(text.includes('Время обучения. [1, с. 4]'))
  assert.ok(text.includes('[2] note.txt'))
})
test('a passage without evidence is not a citation', () => {
  assert.equal(
    plain({ ...example, claims: [], notice: 'Нет подтверждения.' }),
    'Что сравнивают?\n\nНет подтверждения.'
  )
})
test('invalid source number fails instead of assigning the wrong document', () => {
  assert.throws(() => references({ ...example, claims: [{ source: 4 }] }), /источника/)
})
