import test from 'node:test'
import assert from 'node:assert/strict'
import { plain, references } from '../web/citations.js'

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
